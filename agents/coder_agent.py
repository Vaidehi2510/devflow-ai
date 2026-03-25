import anthropic
import json
import os
import requests
from dotenv import load_dotenv
from agents.cost_tracker import track

load_dotenv()

client = anthropic.Anthropic()

def fetch_repo_context(gitlab_token: str, username: str, max_files: int = 5) -> str:
    project_id = f"{username}%2Fdevflow-ai"
    url = f"https://gitlab.com/api/v4/projects/{project_id}/repository/tree"
    headers = {"PRIVATE-TOKEN": gitlab_token}

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return ""

    files = [f for f in response.json() if f["type"] == "blob" and f["name"].endswith(".py")][:max_files]

    context = ""
    for file in files:
        file_url = f"https://gitlab.com/api/v4/projects/{project_id}/repository/files/{file['path']}/raw?ref=main"
        content = requests.get(file_url, headers=headers).text
        context += f"\n# File: {file['name']}\n{content[:500]}\n"

    return context


def generate_code(tasks: list, language: str = "python", use_repo_context: bool = True) -> dict:
    results = []

    lang_instructions = {
        "python": "Write clean Python 3 code.",
        "javascript": "Write modern JavaScript (ES6+) code.",
        "go": "Write clean Go code with proper error handling."
    }
    instruction = lang_instructions.get(language, lang_instructions["python"])

    context = ""
    if use_repo_context:
        gitlab_token = os.getenv("GITLAB_TOKEN")
        username = os.getenv("GITLAB_USERNAME")
        if gitlab_token and username:
            context = fetch_repo_context(gitlab_token, username)
            if context:
                print("Repo context loaded.")

    for task in tasks:
        content = f"Task ID: {task['id']}\nTask: {task['title']}\nDetails: {task['description']}\n\nWrite a single file only."
        if context:
            content += f"\n\nExisting codebase context (match this style):\n{context}"

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1024,
            system=f"""You are a software coding agent. {instruction}
Return ONLY the raw code. No JSON, no markdown, no code fences.
Keep it simple and contained in a single file.""",
            messages=[
                {
                    "role": "user",
                    "content": content
                }
            ]
        )

        track(message.usage.input_tokens, message.usage.output_tokens)

        raw_code = message.content[0].text.strip()
        extensions = {"python": ".py", "javascript": ".js", "go": ".go"}
        ext = extensions.get(language, ".py")
        filename = f"task_{task['id']}{ext}"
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