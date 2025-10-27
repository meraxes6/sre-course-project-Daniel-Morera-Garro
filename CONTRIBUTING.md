
---

## `CONTRIBUTING.md`

```markdown
# Contributing Guide

Thanks for considering a contribution!

## Development Workflow
1. Fork the repository and create a feature branch.
2. Keep changes small and focused.
3. Run locally with Colima following the README.
4. Add/Update tests (if applicable) and docs.
5. Submit a pull request with a clear description and screenshots.

## Commit Convention
- Use conventional commits when possible, e.g., `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`

## Code Style
- Python: follow PEP 8; keep functions small and well-documented.
- Kubernetes: prefer clear labels/annotations; keep manifests DRY.

## PR Checklist
- [ ] Code builds locally
- [ ] README updated
- [ ] Screenshots added/updated
- [ ] Alerts tested (trigger and resolve)

## Security
- Do not commit secrets. Use environment variables or external secret managers.

