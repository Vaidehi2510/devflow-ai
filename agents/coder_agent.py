import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def generate_code(tasks: list) -> dict:
    results = []

    for task in tasks:
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system="""You are a software coding agent. Given a coding task, write clean working Python code.
Return ONLY the raw Python code. No JSON, no markdown, no code fences. Just the Python code.
Keep it simple and contained in a single file.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Task ID: {task['id']}\nTask: {task['title']}\nDetails: {task['description']}\n\nWrite a single Python file only."
                }
            ]
        )

        raw_code = message.content[0].text.strip()
        filename = f"task_{task['id']}.py"
        print(f"RAW (first 100 chars): {raw_code[:100]}")

        results.append({
            "id": task["id"],
            "filename": filename,
            "code": raw_code
        })

    return {"files": results}


def save_generated_files(files: list, output_dir: str = "generated") -> list:
    os.makedirs(output_dir, exist_ok=True)
    saved_paths = []
    for file in files:
        filepath = os.path.join(output_dir, file["filename"])
        with open(filepath, "w") as f:
            f.write(file["code"])
        saved_paths.append(filepath)
        print(f"Saved: {filepath}")
    return saved_paths


if __name__ == "__main__":
    test_tasks = [
        {"id": 1, "title": "Create login button component", "description": "Build a reusable button with styling and click handler."},
    ]

    result = generate_code(test_tasks)
    paths = save_generated_files(result["files"])
    print("Files saved:", paths)
