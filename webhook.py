from flask import Flask, request, jsonify, Response, send_file
import json
import os
import time
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "devflow-secret-123")


@app.route("/")
def dashboard():
    return send_file("dashboard.html")


@app.route("/history")
def history():
    from agents.history_tracker import load_history
    return jsonify(load_history())


@app.route("/run", methods=["POST"])
def run():
    data = request.json
    issue_title = data.get("issue_title", "")
    language = data.get("language", "python")

    def stream():
        import sys
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from agents.planner_agent import plan_issue
        from agents.coder_agent import generate_code, save_generated_files
        from agents.tester_agent import generate_tests, save_test_files
        from agents.security_agent import scan_for_vulnerabilities, save_security_report
        from agents.remediation_agent import remediate_vulnerabilities
        from agents.optimizer_agent import analyze_optimization
        from agents.deploy_agent import deploy, post_pipeline_summary
        from agents.cost_tracker import get_cost, reset
        from agents.history_tracker import save_run
        from pipeline import get_highest_risk

        reset()
        start = time.time()

        def send(event, **kwargs):
            payload = {"event": event, "message": kwargs.pop("message", event), **kwargs}
            return f"data:{json.dumps(payload)}\n\n"

        yield send("plan_start", message="Planning issue...")
        plan = plan_issue(issue_title)
        yield send("plan_done", message=f"Created {len(plan['tasks'])} tasks", count=len(plan['tasks']))

        yield send("code_start", message=f"Generating {language} code...")
        code_result = generate_code(plan["tasks"], language=language)
        saved_files = save_generated_files(code_result["files"])
        yield send("code_done", message=f"Generated {len(saved_files)} files", count=len(saved_files))

        yield send("test_start", message="Writing tests...")
        test_result = generate_tests(saved_files)
        test_files = save_test_files(test_result["test_files"])
        yield send("test_done", message=f"Wrote {len(test_files)} test files", count=len(test_files))

        yield send("security_start", message="Scanning for vulnerabilities...")
        security_result = scan_for_vulnerabilities(saved_files)
        if not security_result:
            security_result = {"security_report": [{"filename": "unknown", "risk_level": "low", "findings": []}]}
        save_security_report(security_result)
        risk = get_highest_risk(security_result)
        yield send("security_done", message=f"Risk level: {risk}", risk=risk)

        remediated = 0
        optimization_report = None

        if risk in ("medium", "high"):
            yield send("remediate_start", message="Remediating vulnerabilities...")
            remediated = sum(1 for r in security_result["security_report"] if r["findings"])

            original_files = {}
            for filepath in saved_files:
                with open(filepath, "r") as f:
                    original_files[filepath] = f.read()

            saved_files = remediate_vulnerabilities(saved_files, security_result)
            test_result = generate_tests(saved_files)
            save_test_files(test_result["test_files"])
            security_result = scan_for_vulnerabilities(saved_files)
            if not security_result:
                security_result = {"security_report": [{"filename": "unknown", "risk_level": "low", "findings": []}]}
            save_security_report(security_result)
            risk = get_highest_risk(security_result)
            yield send("remediate_done", message=f"Patched {remediated} files", count=remediated)

            yield send("optimize_start", message="Analyzing optimization...")
            optimization_report = analyze_optimization(original_files, saved_files)
            yield send("optimize_done",
                message=f"Optimization score: {optimization_report['overall_score']}%",
                score=optimization_report['overall_score'],
                fixed=optimization_report['total_issues_fixed'],
                remaining=optimization_report['total_issues_remaining'],
                files=optimization_report['files']
            )
        else:
            yield send("remediate_skip", message="No vulnerabilities found")
            yield send("optimize_skip", message="No optimization needed")

        yield send("deploy_start", message="Deploying to GitLab...")
        auto_merge = risk == "low"
        mr_url = deploy(issue_title, saved_files, auto_merge=auto_merge)
        duration = round(time.time() - start)

        if mr_url:
            mr_iid = mr_url.split("/")[-1]
            cost_data = get_cost()
            post_pipeline_summary(mr_iid, {
                "tasks": len(plan['tasks']),
                "files": len(saved_files),
                "tests": len(test_files),
                "risk": risk,
                "remediated": remediated,
                "duration": duration
            })
            save_run(issue_title, language, len(saved_files), risk, mr_url, duration,
                     cost_data["input_tokens"] + cost_data["output_tokens"])

            yield send("deploy_done",
                message=f"MR opened: {mr_url}",
                mr_url=mr_url,
                flagged=not auto_merge,
                tasks=len(plan['tasks']),
                files=len(saved_files),
                duration=duration,
                input_tokens=cost_data["input_tokens"],
                output_tokens=cost_data["output_tokens"],
                cost=cost_data["total_cost"]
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

    labels = [l.get("title", "") for l in data.get("labels", [])]
    if "devflow" not in labels:
        print(f"Skipping — no devflow label")
        return jsonify({"message": "No devflow label — skipped"}), 200

    title = issue.get("title", "")
    description = issue.get("description", "")
    print(f"Webhook triggered: {title}")
    return jsonify({"message": "Pipeline triggered", "issue": title}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=False)