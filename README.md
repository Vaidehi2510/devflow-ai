# ⚡ DevFlow AI

> Autonomous SDLC Pipeline — From GitLab Issue to Merged MR in seconds.

DevFlow AI watches your GitLab repository for new issues and automatically
plans, codes, tests, scans, remediates, optimizes, and deploys — zero human
steps required.

## The Problem

Developers spend only 20% of their time writing code. The other 80% is
planning, testing, security reviews, and deployment. DevFlow AI automates
that 80%.

## What It Does

When a GitLab issue is created with the `devflow` label, the pipeline triggers
automatically:

| Step | Agent | What happens |
|---|---|---|
| 1 | Planner | Breaks issue into 3 structured coding tasks |
| 2 | Coder | Generates code in Python, JavaScript, or Go |
| 3 | Tester | Writes unit tests for all generated code |
| 4 | Security | Scans for XSS, injection, hardcoded secrets |
| 5 | Remediation | Auto-patches vulnerabilities |
| 6 | Optimizer | Scores security improvement per file |
| 7 | Deploy | Opens MR on GitLab with full summary |

If vulnerabilities can't be fully remediated, the MR is flagged for human
review and never auto-merged into main.

## Features

- **Multi-language support** — Python, JavaScript, Go
- **Real-time dashboard** — watch each agent run live
- **Security remediation** — auto-patches vulnerabilities without changing core logic
- **Optimization scoring** — shows % improvement per file with specific fixes
- **Cost tracking** — tracks tokens and estimated API cost per run
- **Pipeline history** — logs every run with issue, language, risk, cost, MR link
- **Repo context awareness** — reads existing code before generating new code
- **Smart label filtering** — only triggers on issues labeled `devflow`
- **MR summary comment** — posts full pipeline report directly on the GitLab MR
- **Human review flagging** — high-risk code goes to separate branch, never auto-merged

## Tech Stack

- **AI:** Anthropic Claude Haiku via GitLab Duo Agent Platform
- **Backend:** Python, Flask
- **Integration:** GitLab API, GitLab Webhooks
- **Dashboard:** HTML, JavaScript, Server-Sent Events

## Setup

### 1. Clone the repo
```bash
git clone https://gitlab.com/learner7375212/devflow-ai.git
cd devflow-ai
```

### 2. Install dependencies
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure environment
Create a `.env` file:
```
ANTHROPIC_API_KEY=your-anthropic-key
GITLAB_TOKEN=your-gitlab-token
GITLAB_USERNAME=your-gitlab-username 
WEBHOOK_SECRET=devflow-secret-123
```

### 4. Run the dashboard
```bash
python webhook.py
```

Open `http://127.0.0.1:5000`

### 5. Connect GitLab webhook (optional)
- Go to your repo → Settings → Webhooks
- URL: `https://your-ngrok-url/webhook`
- Secret token: `devflow-secret-123`
- Check: Work item events
- Save

### 6. Create a GitLab issue with label `devflow`
The pipeline triggers automatically.

## Agent Architecture
```
GitLab Issue (labeled: devflow)
        ↓
  Planner Agent ──── breaks into 3 tasks
        ↓
   Coder Agent ───── generates code (Python/JS/Go)
        ↓
  Tester Agent ───── writes unit tests
        ↓
 Security Agent ──── scans for vulnerabilities
        ↓
Remediation Agent ── patches issues automatically
        ↓
 Optimizer Agent ──── scores security improvement
        ↓
  Deploy Agent ────── opens MR on GitLab
        ↓
  Risk = low?
  ├── YES → merge to main automatically
  └── NO  → separate branch, flagged for human review
```

## Dashboard

The real-time dashboard shows every agent running live with color-coded
status, security risk badges, optimization scores, cost breakdown, and
full pipeline history.

## Prize Tracks

- GitLab Grand Prize ($15K)
- GitLab + Anthropic ($10K) — powered by Claude
- Most Technically Impressive ($5K)

## License

MIT — see LICENSE file.