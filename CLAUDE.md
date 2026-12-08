# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Workflow: changes go to Tom as pull requests

Tom is the developer for this project. He prefers that changes are sent to him as pull requests so that he can approve, test, merge and push them to production himself.

- Make every change on a new branch created from an up-to-date `main`, never directly on `main`.
- Open a pull request against `main` for Tom to review.
- Do not merge pull requests and do not deploy or push to production. Tom does this.
- In the PR description, explain what changed and why, and flag anything Tom needs to check or configure before deploying (for example environment variables or settings on the production server).
