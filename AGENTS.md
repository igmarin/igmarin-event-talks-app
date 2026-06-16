# Agents Collaboration Protocol

This document outlines how autonomous agents (e.g., Antigravity subagents) should interact with this repository.

## Multi-Agent Guidelines
1. **Research First**: Before making significant changes to the UI or the feed parser, agents should research the Atom feed structure to ensure compatibility.
2. **Atomic Commits**: Agents should commit changes in small, logical increments. Use descriptive commit messages.
3. **No Unnecessary Abstractions**: Do not over-engineer the application. Agents should avoid creating complex class hierarchies or introducing unnecessary design patterns for a project of this scale.
4. **Validation**: Any changes to `app.py` should be validated by running the Flask server and confirming that the `/api/notes` endpoint returns valid JSON without throwing 500 errors.

## Recommended Tools
- **Code Editing**: Use specific file editing tools instead of raw `sed` or `echo`.
- **Execution**: Run `python app.py` locally and use `curl` to verify endpoint health when making backend changes.
