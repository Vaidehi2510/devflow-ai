# DevFlow AI — Agent Configuration

## Overview
DevFlow AI is an autonomous SDLC pipeline that converts GitLab issues into
merged MRs automatically using a chain of 7 specialized AI agents.

## Agents

### Planner Agent
- **Purpose:** Breaks a GitLab issue into 3 structured coding tasks
- **Input:** Issue title and description
- **Output:** JSON task list with titles and descriptions
- **Model:** Claude Haiku

### Coder Agent
- **Purpose:** Generates implementation code for each task
- **Input:** Task list from Planner, existing repo context
- **Output:** Code files in Python, JavaScript, or Go
- **Model:** Claude Haiku

### Tester Agent
- **Purpose:** Writes unit tests for generated code
- **Input:** Generated code files
- **Output:** Test files
- **Model:** Claude Haiku

### Security Agent
- **Purpose:** Scans code for vulnerabilities
- **Checks:** XSS, SQL injection, hardcoded secrets, missing validation
- **Input:** Generated code files
- **Output:** Security report with risk level and findings
- **Model:** Claude Haiku

### Remediation Agent
- **Purpose:** Auto-patches security vulnerabilities
- **Input:** Vulnerable code + security report
- **Output:** Patched code files
- **Model:** Claude Haiku

### Optimizer Agent
- **Purpose:** Scores security improvement after remediation
- **Input:** Original code + patched code
- **Output:** Per-file improvement scores and fix descriptions
- **Model:** Claude Haiku

### Deploy Agent
- **Purpose:** Opens MR on GitLab with pipeline summary
- **Input:** All generated files + pipeline metadata
- **Output:** GitLab MR with summary comment
- **Decision:** Risk low = merge to main, Risk high = flag for review

## Pipeline Flow
```
Issue → Planner → Coder → Tester → Security → Remediation → Optimizer → Deploy
```

## Trigger
Issues labeled `devflow` automatically trigger the full pipeline.

## Security Policy
- Low risk: auto-merge to main
- Medium/High risk: one remediation attempt, then flag for human review
- Never auto-merge known vulnerabilities to main