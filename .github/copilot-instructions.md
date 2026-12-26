# GitHub Copilot instructions — django-drf-starter

Follow the repository's root `AGENTS.md` as the primary project contract. These instructions reinforce it.

## Project goal
Build a reusable, modular Django + Django REST Framework starter that reduces repetitive project setup without becoming an over-engineered framework or a prebuilt business application.

## Established constraints
- Use Python, Django, and Django REST Framework.
- Manage dependencies with `pip` and `requirements.txt`.
- Docker support is required. The original requirement said "both", but the exact meaning is unresolved; inspect existing files or ask rather than guessing.
- Prefer a modular, maintainable architecture.
- Preserve the existing repository structure and implementation unless a change is justified.

## Implementation rules
- Inspect files and Git status before editing.
- Follow existing naming, settings, app, and API conventions.
- Keep configuration separate from application/domain code.
- Keep business logic out of views and serializers when a dedicated service/domain module is warranted.
- Avoid speculative abstractions and unnecessary dependencies.
- Never add a feature simply because it is common in other starter templates.
- Keep secrets out of source control and use environment variables for deployment-specific configuration.
- Update tests and documentation when behavior or setup changes.
- Do not claim tests or commands succeeded unless you ran them.

## Scope caution
Authentication and metrics/monitoring have been discussed, but their final inclusion and default status are not settled by the current project contract. Inspect the code and ask before making a scope-defining decision.

## Collaboration
Make small, reviewable changes. If a missing architectural decision would materially affect the implementation, ask one focused question before proceeding. At the end, summarize changed files, rationale, executed checks, and unresolved items. Do not commit or push unless asked.
