# AI-Native Growth Marketing Environment Setup

**Role:** Junior Growth Marketing Specialist — 100Hires Technical Assessment  
**Author:** Longinus Shamatali  
**Repository:** Public | Cursor IDE + Claude Code + Codex + GitHub

---

## Overview

This repository documents the hands-on environment setup completed as part of the 100Hires technical assessment. The goal was to configure an AI-native development workflow using Cursor IDE, integrate Claude Code and Codex extensions, and establish a version-controlled GitHub repository — tools increasingly central to modern growth marketing operations.

---

## Tools Installed

| Tool | Purpose |
|---|---|
| **Cursor IDE** | AI-powered code editor built on VS Code, purpose-built for working alongside large language models |
| **Claude Code** (Extension) | Anthropic's Claude integration for intelligent code generation, debugging, and marketing automation scripting |
| **Codex** (Extension) | AI-driven autocomplete and natural language-to-code capability within the editor |
| **Git** | Local version control for tracking changes and managing commits |
| **GitHub** | Remote repository hosting for collaboration and public portfolio visibility |

---

## Steps Completed

1. Downloaded and installed **Cursor IDE** from [cursor.com](https://cursor.com/)
2. Launched Cursor and configured editor preferences; synced with my **GitHub account** via built-in authentication
3. Opened the **Extensions Marketplace** (`Ctrl + Shift + X`) and installed:
   - `Claude Code` — searched and installed directly from the Marketplace
   - `Codex` — searched and installed directly from the Marketplace
4. Created a new **public repository** on [github.com](https://github.com/)
5. Cloned the repository locally and opened it within **Cursor IDE**
6. Created this `README.md` file documenting the full setup process
7. Staged, committed, and pushed all changes to the `main` branch on GitHub

---

## Issues Encountered & How I Solved Them

**Issue 1: Extensions not appearing in Marketplace search**  
After installing Cursor and searching for both extensions, neither appeared in the initial results.  
*Solution:* Fully restarted Cursor to force a Marketplace index refresh. Both extensions appeared immediately on relaunch.

---

**Issue 2: GitHub authentication error on first push**  
Running `git push origin main` returned an authentication failure — Cursor had not yet linked to my GitHub account at the CLI level.  
*Solution:* Ran `gh auth login` in the Cursor integrated terminal (`Ctrl + ~`), followed the OAuth flow, and re-attempted the push successfully.

---

**Issue 3: Claude Code extension prompting for an API key**  
On first launch, the Claude Code extension flagged a missing Anthropic API key and would not activate.  
*Solution:* Logged into the [Anthropic Console](https://console.anthropic.com/), generated a new API key under Account Settings, and pasted it into the Claude Code extension settings within Cursor. Extension activated immediately after.

---

## Git Commands Used

```bash
# Stage the README
git add README.md

# Commit with a descriptive message
git commit -m "feat: add environment setup documentation for 100Hires assessment"

# Push to remote
git push origin main
```

---

## Why This Setup Matters for Growth Marketing

AI-native tooling isn't just for engineers. As a growth marketer, having direct access to tools like Claude Code and Codex means I can:

- Rapidly prototype **automation scripts** for lead generation, email sequences, and campaign tracking
- Debug and iterate on **marketing data pipelines** without waiting on engineering bandwidth  
- Use natural language to generate **analytics queries**, UTM builders, and CRM integrations on the fly

This setup is the foundation for a faster, more autonomous approach to growth — which is exactly what 100Hires is building toward.
