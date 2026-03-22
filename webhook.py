from flask import Flask, request, jsonify
import hmac
import hashlib
import os
from dotenv import load_dotenv
from pipeline import run_pipeline

load_dotenv()

app = Flask(__name__)
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "your-secret-here")

def verify_signature(data: bytes, signature: str) -> bool:
    expected = hmac.new(
        WEBHOOK_SECRET.encode(),
        data,
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(f"sha256={expected}", signature)

@app.route("/webhook", methods=["POST"])
def gitlab_webhook():
    # Verify it's actually from GitLab
    signature = request.headers.get("X-Gitlab-Token", "")
    if signature != WEBHOOK_SECRET:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json

    # Only trigger on issue creation
    if data.get("object_kind") != "issue":
        return jsonify({"message": "Not an issue event"}), 200

    issue = data.get("object_attributes", {})
    if issue.get("action") != "open":
        return jsonify({"message": "Not a new issue"}), 200

    title = issue.get("title", "")
    description = issue.get("description", "")

    print(f"New issue received: {title}")

    # Run the full pipeline
    run_pipeline(issue_title=title, issue_description=description)

    return jsonify({"message": "Pipeline triggered", "issue": title}), 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)
