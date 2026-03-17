import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def scan_for_vulnerabilities(saved_files: list) -> dict:
    """
    Scans generated code files for security vulnerabilities.
    Returns a security report.
    """
    all_findings = []

    for filepath in saved_files:
        with open(filepath, "r") as f:
            code = f.read()

        filename = os.path.basename(filepath)

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="""You are a security scanning agent. Analyze code for vulnerabilities.
Check for: hardcoded secrets, SQL injection, XSS, insecure imports, missing input validation.
Respond in JSON only, no markdown, no code fences.
Format: {"filename": "example.py", "risk_level": "low|medium|high", "findings": [{"issue": "...", "line": "...", "fix": "..."}]}
If no issues found, return empty findings list.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Scan this file: {filename}\n\nCode:\n{code}"
                }
            ]
        )

        raw = message.content[0].text.strip()
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        print("RAW:", raw)
        all_findings.append(json.loads(raw))

    return {"security_report": all_findings}


def save_security_report(report: dict, output_dir: str = "generated") -> str:
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, "security_report.json")
    with open(filepath, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Security report saved: {filepath}")
    return filepath


if __name__ == "__main__":
    files_to_scan = ["generated/login_button.py"]
    result = scan_for_vulnerabilities(files_to_scan)
    path = save_security_report(result)
    print(json.dumps(result, indent=2))
