import anthropic
import json
import os
from dotenv import load_dotenv
from agents.cost_tracker import track

load_dotenv()

client = anthropic.Anthropic()

def remediate_vulnerabilities(saved_files: list, security_report: dict) -> list:
    findings_map = {}
    for report in security_report["security_report"]:
        if report["findings"]:
            findings_map[report["filename"]] = report["findings"]

    patched_files = []

    for filepath in saved_files:
        filename = os.path.basename(filepath)

        if filename not in findings_map:
            patched_files.append(filepath)
            continue

        with open(filepath, "r") as f:
            original_code = f.read()

        findings = findings_map[filename]
        findings_text = json.dumps(findings, indent=2)

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="""You are a security remediation agent. Fix ONLY the security issues listed.
Do not change what the code does — only patch the vulnerabilities.
Return ONLY the fixed code. No markdown, no explanation, no code fences.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Fix these security issues:\n\nISSUES:\n{findings_text}\n\nCODE:\n{original_code}"
                }
            ]
        )

        track(message.usage.input_tokens, message.usage.output_tokens)

        patched_code = message.content[0].text.strip()

        with open(filepath, "w") as f:
            f.write(patched_code)

        print(f"Patched: {filepath}")
        patched_files.append(filepath)

    return patched_files


if __name__ == "__main__":
    test_report = {
        "security_report": [
            {
                "filename": "task_1.py",
                "risk_level": "medium",
                "findings": [
                    {"issue": "No error handling for API calls", "line": "8", "fix": "Wrap in try-except"}
                ]
            }
        ]
    }
    files = ["generated/task_1.py"]
    patched = remediate_vulnerabilities(files, test_report)
    print("Patched files:", patched)