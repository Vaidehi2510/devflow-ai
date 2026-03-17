import json
from agents.planner_agent import plan_issue
from agents.coder_agent import generate_code, save_generated_files
from agents.tester_agent import generate_tests, save_test_files
from agents.security_agent import scan_for_vulnerabilities, save_security_report

def run_pipeline(issue_title: str, issue_description: str = ""):
    print("\n DEVFLOW AI — AUTONOMOUS PIPELINE")
    print("=" * 40)

    # Step 1: Planner
    print("\n[1/4] Planning...")
    plan = plan_issue(issue_title, issue_description)
    print(f"Tasks created: {len(plan['tasks'])}")

    # Step 2: Coder
    print("\n[2/4] Generating code...")
    code_result = generate_code(plan["tasks"])
    saved_files = save_generated_files(code_result["files"])
    print(f"Files created: {len(saved_files)}")

    # Step 3: Tester
    print("\n[3/4] Writing tests...")
    test_result = generate_tests(saved_files)
    test_files = save_test_files(test_result["test_files"])
    print(f"Test files created: {len(test_files)}")

    # Step 4: Security
    print("\n[4/4] Scanning for vulnerabilities...")
    security_result = scan_for_vulnerabilities(saved_files)
    save_security_report(security_result)

    # Summary
    print("\n" + "=" * 40)
    print("PIPELINE COMPLETE")
    print(f"Issue: {issue_title}")
    print(f"Code files: {len(saved_files)}")
    print(f"Test files: {len(test_files)}")
    risk = security_result["security_report"][0]["risk_level"]
    print(f"Security risk: {risk}")
    print("=" * 40)

if __name__ == "__main__":
    run_pipeline(
        issue_title="Add a login button to the homepage",
        issue_description="Users need a way to navigate to the login page."
    )
