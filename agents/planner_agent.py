import anthropic
import json
from dotenv import load_dotenv
from agents.cost_tracker import track

load_dotenv()

client = anthropic.Anthropic()

def plan_issue(issue_title: str, issue_description: str = "") -> dict:
    issue_text = f"Title: {issue_title}"
    if issue_description:
        issue_text += f"\nDescription: {issue_description}"

    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=512,
        system="""You are a software planning agent. Break the given GitLab issue into exactly 3 coding tasks.
Respond in JSON only, no markdown, no code fences.
Format: {"tasks": [{"id": 1, "title": "...", "description": "..."}]}""",
        messages=[
            {
                "role": "user",
                "content": issue_text
            }
        ]
    )

    track(message.usage.input_tokens, message.usage.output_tokens)

    raw = message.content[0].text.strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    result = json.loads(raw)
    return result


if __name__ == "__main__":
    test_result = plan_issue(
        issue_title="Add a login button to the homepage",
        issue_description="Users need a way to navigate to the login page from the homepage."
    )
    print(json.dumps(test_result, indent=2))