import anthropic
import json
import os
from dotenv import load_dotenv
from agents.cost_tracker import track

load_dotenv()

client = anthropic.Anthropic()

def analyze_optimization(original_files: dict, patched_files: list) -> dict:
    results = []
    total_issues_fixed = 0
    total_issues_remaining = 0

    for filepath in patched_files:
        filename = os.path.basename(filepath)

        if filepath not in original_files:
            continue

        original_code = original_files[filepath]

        with open(filepath, "r") as f:
            patched_code = f.read()

        if original_code == patched_code:
            results.append({
                "filename": filename,
                "score": 100,
                "issues_fixed": 0,
                "issues_remaining": 0,
                "improvements": [],
                "summary": "No changes needed"
            })
            continue

        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=512,
            system="""You are a code optimization analyst. Compare original and patched code.
Return JSON only, no markdown, no code fences.
Format: {"filename": "...", "score": 85, "issues_fixed": 3, "issues_remaining": 1, "improvements": ["Fixed XSS vulnerability", "Added input validation"], "summary": "One line summary"}
Score 0-100: 100 = all issues fixed, 0 = nothing fixed.""",
            messages=[
                {
                    "role": "user",
                    "content": f"Compare these versions of {filename}:\n\nORIGINAL:\n{original_code[:800]}\n\nPATCHED:\n{patched_code[:800]}"
                }
            ]
        )

        track(message.usage.input_tokens, message.usage.output_tokens)

        raw = message.content[0].text.strip()
        raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        start = raw.find("{")
        end = raw.rfind("}") + 1
        if start != -1 and end != 0:
            raw = raw[start:end]

        try:
            result = json.loads(raw)
            results.append(result)
            total_issues_fixed += result.get("issues_fixed", 0)
            total_issues_remaining += result.get("issues_remaining", 0)
        except:
            results.append({
                "filename": filename,
                "score": 50,
                "issues_fixed": 0,
                "issues_remaining": 0,
                "improvements": [],
                "summary": "Analysis unavailable"
            })

    total = total_issues_fixed + total_issues_remaining
    overall_score = round((total_issues_fixed / total) * 100) if total > 0 else 100

    return {
        "overall_score": overall_score,
        "total_issues_fixed": total_issues_fixed,
        "total_issues_remaining": total_issues_remaining,
        "files": results
    }