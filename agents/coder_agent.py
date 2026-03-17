import anthropic
import json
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
Respond in JSON only, no markdown, no code fences.
The code field must be a single line with \\n for newlines and escaped quotes.
Format: {"id": 1, "filename": "example.py", "code": "line1\\nline2\\nline3"}""",
            messages=[
                {
                    "role": "user",
                    "content": f"Task ID: {task['id']}\nTask: {task['title']}\nDetails: {task['description']}"
                }
            ]
        )

        raw = message.content[0].text.strip()
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        
        # Debug: print raw response
        print("RAW:", raw)
        
        results.append(json.loads(raw))

    return {"files": results}
import os

def save_generated_files(files: list, output_dir: str = "generated") -> list:
    """
    Saves generated code to actual files on disk.
    Returns list of file paths created.
    """
    # Create output directory if it doesn't exist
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
    print(json.dumps(result, indent=2))
    print("Files saved:", paths)
