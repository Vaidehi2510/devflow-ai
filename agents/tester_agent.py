import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def generate_tests(saved_files: list) -> dict:
    results = []

    for filepath in saved_files:
        # Read the code file from disk
        with open(filepath, "r") as f:
            code = f.read()

        filename = os.path.basename(filepath)
        test_filename = f"test_{filename}"

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="""You are a software testing agent. Given code, write Python unit tests using unittest.
Return ONLY the raw Python test code. No JSON, no markdown, no code fences. Just the Python code.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Write tests for this file: {filename}\n\nCode:\n{code}"
                }
            ]
        )

        raw_code = message.content[0].text.strip()
        print("RAW:", raw_code[:100])  # print first 100 chars only

        # We build the dict ourselves — no JSON parsing needed
        results.append({
            "filename": test_filename,
            "code": raw_code
        })

    return {"test_files": results}


def save_test_files(test_files: list, output_dir: str = "generated/tests") -> list:
    os.makedirs(output_dir, exist_ok=True)
    saved_paths = []
    for file in test_files:
        filepath = os.path.join(output_dir, file["filename"])
        with open(filepath, "w") as f:
            f.write(file["code"])
        saved_paths.append(filepath)
        print(f"Saved: {filepath}")
    return saved_paths


if __name__ == "__main__":
    test_files = ["generated/login_button.py"]
    result = generate_tests(test_files)
    paths = save_test_files(result["test_files"])
    print("Test files saved:", paths)
