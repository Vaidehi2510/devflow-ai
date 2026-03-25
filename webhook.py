from flask import Flask, request, jsonify, Response, send_file
import os
import time
import json
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "devflow-secret-123")

@app.route("/")
def dashboard():
    return send_file("dashboard.html")

@app.route("/run", methods=["POST"])
def run():
    data = request.json
    issue_title = data.get("issue_title", "")

    def stream():
        import sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from agents.planner_agent import plan_issue
        from agents.coder_agent import generate_code, save_generated_files
        from agents.tester_agent import generate_tests, save_test_files
        from agents.security_agent import scan_for_vulnerabilities, save_security_report
        from agents.remediation_agent import remediate_vulnerabilities
        from agents.deploy_agent import deploy, post_pipeline_summary
        from pipeline import get_highest_risk

        start = time.time()

        def send(event, **kwargs):
            payload = {"event": event, "message": kwargs.pop("message", event), **kwargs}
            return f"data:{json.dumps(payload)}\n\n"

        yield send("plan_start", message="Planning issue...")
        plan = plan_issue(issue_title)
        yield send("plan_done", message=f"Created {len(plan['tasks'])} tasks", count=len(plan['tasks']))

        yield send("code_start", message="Generating code...")
        code_result = generate_code(plan["tasks"])
        saved_files = save_generated_files(code_result["files"])
        yield send("code_done", message=f"Generated {len(saved_files)} files", count=len(saved_files))

        yield send("test_start", message="Writing tests...")
        test_result = generate_tests(saved_files)
        test_files = save_test_files(test_result["test_files"])
        yield send("test_done", message=f"Wrote {len(test_files)} test files", count=len(test_files))

        yield send("security_start", message="Scanning for vulnerabilities...")
        security_result = scan_for_vulnerabilities(saved_files)
        save_security_report(security_result)
        risk = get_highest_risk(security_result)
        yield send("security_done", message=f"Risk level: {risk}", risk=risk)

        remediated = 0
        if risk in ("medium", "high"):
            yield send("remediate_start", message="Remediating vulnerabilities...")
            remediated = sum(1 for r in security_result["security_report"] if r["findings"])
            saved_files = remediate_vulnerabilities(saved_files, security_result)
            test_result = generate_tests(saved_files)
            save_test_files(test_result["test_files"])
            security_result = scan_for_vulnerabilities(saved_files)
            save_security_report(security_result)
            risk = get_highest_risk(security_result)
            yield send("remediate_done", message=f"Patched {remediated} files", count=remediated)
        else:
            yield send("remediate_skip", message="No vulnerabilities found")

        yield send("deploy_start", message="Deploying to GitLab...")
        auto_merge = risk == "low"
        mr_url = deploy(issue_title, saved_files, auto_merge=auto_merge)
        duration = round(time.time() - start)

        if mr_url:
            mr_iid = mr_url.split("/")[-1]
            post_pipeline_summary(mr_iid, {
                "tasks": len(plan['tasks']),
                "files": len(saved_files),
                "tests": len(test_files),
                "risk": risk,
                "remediated": remediated,
                "duration": duration
            })

        yield send("deploy_done",
            message=f"MR opened: {mr_url}",
            mr_url=mr_url,
            flagged=not auto_merge,
            tasks=len(plan['tasks']),
            files=len(saved_files),
            duration=duration
        )

    return Response(stream(), mimetype="text/event-stream")


@app.route("/webhook", methods=["POST"])
def gitlab_webhook():
    signature = request.headers.get("X-Gitlab-Token", "")
    if signature != WEBHOOK_SECRET:
        return jsonify({"error": "Unauthorized"}), 401
    data = request.json
    if data.get("object_kind") != "issue":
        return jsonify({"message": "Not an issue event"}), 200
    issue = data.get("object_attributes", {})
    if issue.get("action") != "open":
        return jsonify({"message": "Not a new issue"}), 200
    title = issue.get("title", "")
    description = issue.get("description", "")
    print(f"Webhook triggered: {title}")
    return jsonify({"message": "Pipeline triggered", "issue": title}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=False)