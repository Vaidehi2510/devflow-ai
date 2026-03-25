import anthropic
import os
from dotenv import load_dotenv
from agents.cost_tracker import track

load_dotenv()

client = anthropic.Anthropic()

def generate_tests(saved_files: list) -> dict:
    results = []

    for filepath in saved_files:
        with open(filepath, "r") as f:
            code = f.read()

        filename = os.path.basename(filepath)
        test_filename = f"test_{filename}"

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="""You are a software testing agent. Given code, write unit tests.
Return ONLY the raw test code. No JSON, no markdown, no code fences. Just the code.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Write tests for this file: {filename}\n\nCode:\n{code}"
                }
            ]
        )

        track(message.usage.input_tokens, message.usage.output_tokens)

        raw_code = message.content[0].text.strip()
        print("RAW:", raw_code[:100])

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