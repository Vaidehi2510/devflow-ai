import json
from agents.planner_agent import plan_issue
from agents.coder_agent import generate_code, save_generated_files
from agents.tester_agent import generate_tests, save_test_files
from agents.security_agent import scan_for_vulnerabilities, save_security_report
from agents.remediation_agent import remediate_vulnerabilities
from agents.deploy_agent import deploy


def get_highest_risk(security_result: dict) -> str:
    """Returns highest risk level across all scanned files."""
    levels = {"low": 0, "medium": 1, "high": 2}
    highest = "low"
    for report in security_result["security_report"]:
        if levels.get(report["risk_level"], 0) > levels[highest]:
            highest = report["risk_level"]
    return highest


def run_pipeline(issue_title: str, issue_description: str = ""):
    print("\n DEVFLOW AI — AUTONOMOUS PIPELINE")
    print("=" * 40)

    # Step 1: Planner
    print("\n[1/6] Planning...")
    plan = plan_issue(issue_title, issue_description)
    print(f"Tasks created: {len(plan['tasks'])}")

    # Step 2: Coder
    print("\n[2/6] Generating code...")
    code_result = generate_code(plan["tasks"])
    saved_files = save_generated_files(code_result["files"])
    print(f"Files created: {len(saved_files)}")

    # Step 3: Tester
    print("\n[3/6] Writing tests...")
    test_result = generate_tests(saved_files)
    save_test_files(test_result["test_files"])

    # Step 4: Security scan
    print("\n[4/6] Scanning for vulnerabilities...")
    security_result = scan_for_vulnerabilities(saved_files)
    save_security_report(security_result)
    risk = get_highest_risk(security_result)
    print(f"Risk level: {risk}")

    # Step 5: Remediation if needed
    if risk in ("medium", "high"):
        print("\n[5/6] Remediating vulnerabilities...")
        saved_files = remediate_vulnerabilities(saved_files, security_result)

        print("      Re-running tests on patched files...")
        test_result = generate_tests(saved_files)
        save_test_files(test_result["test_files"])

        print("      Re-scanning patched files...")
        security_result = scan_for_vulnerabilities(saved_files)
        save_security_report(security_result)
        risk = get_highest_risk(security_result)
        print(f"      Risk after remediation: {risk}")
    else:
        print("\n[5/6] No vulnerabilities found — skipping remediation.")

    # Step 6: Deploy
    print("\n[6/6] Deploying...")
    if risk == "low":
        print("      Risk is low — merging to main.")
        mr_url = deploy(issue_title, saved_files, target_branch="main", auto_merge=True)
    else:
        print("      Risk still medium/high — flagging for human review.")
        mr_url = deploy(issue_title, saved_files, target_branch="main", auto_merge=False)

    print("\n" + "=" * 40)
    print("PIPELINE COMPLETE")
    print(f"Issue: {issue_title}")
    print(f"Final risk: {risk}")
    print(f"MR: {mr_url}")
    print("=" * 40)


if __name__ == "__main__":
    run_pipeline(
        issue_title="Add a login button to the homepage",
        issue_description="Users need a way to navigate to the login page."
    )