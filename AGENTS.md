# AGENTS.md — django-drf-starter

## 1. Project purpose

This repository is a reusable starter/template for building backend applications with **Django + Django REST Framework (DRF)**.

The goal is to avoid repeating the same initial setup every time a new Django API project is created. The template should provide a solid, understandable, maintainable baseline that can be reused across personal and future projects.

This is a starter, not a complete business application and not a framework of its own. Keep the baseline useful without forcing every possible feature or architectural pattern onto every project.

## 2. Decisions already established

Treat these as current project decisions unless the maintainer explicitly changes them:

- **Framework:** Django with Django REST Framework.
- **Language:** Python.
- **Dependency management:** standard `pip` dependencies declared in `requirements.txt`.
- **Containers:** Docker support is part of the template. The original decision was to include "both" Docker options; the exact meaning/configuration must be confirmed from the existing repository and conversation before changing or expanding it. Do not silently reinterpret this decision.
- **Architecture:** modular architecture. Keep responsibilities separated and make the project easy to extend.
- **Project identity:** `django-drf-starter`.

The project has been initialized and work has been taking place on the `main` branch. Do not assume that every future change must be made directly on `main`; follow the maintainer's current Git workflow.

## 3. Architectural direction

Prefer a modular, explicit structure over a monolithic application.

General expectations:

- Separate project configuration from domain/application code.
- Organize Django apps by responsibility.
- Keep views, serializers, models, services, permissions, and other concerns separated when that separation improves clarity.
- Avoid putting business logic in views or serializers when it belongs in a service/domain layer.
- Keep modules cohesive and avoid unnecessary cross-app coupling.
- Use Django and DRF conventions where they are sufficient; do not introduce abstractions without a concrete benefit.
- Make the structure understandable to a developer starting a new project from the template.

Do not impose a complex architecture (for example, repositories, use cases, dependency injection containers, or generic base classes) merely for the sake of abstraction. Introduce such patterns only when they solve a real, recurring problem.

## 4. Core vs. optional functionality

A key design concern is deciding what belongs in the default starter and what should remain optional.

Do not automatically include every commonly useful module. Prefer a small, reliable core and clearly isolated optional capabilities.

Authentication and metrics/monitoring have been discussed as possible modules, but their final inclusion and default status have **not yet been conclusively established** in the available project decisions.

Before implementing or changing these modules:

1. Inspect the current repository to see what already exists.
2. Preserve existing work and conventions.
3. Distinguish framework-level configuration from a complete feature module.
4. If the decision affects the starter's scope, ask the maintainer rather than assuming.

When a feature is optional, make it possible to add or remove it without restructuring unrelated parts of the project. Document any required settings, dependencies, URL registration, middleware, and environment variables.

## 5. Dependencies

- Keep dependencies explicit in `requirements.txt`.
- Use `pip` as the expected installation workflow.
- Do not introduce Poetry, Pipenv, uv, or another dependency manager unless explicitly requested.
- Add a dependency only when the project actually needs it.
- Avoid unnecessary packages that duplicate Django/DRF functionality.
- Keep dependency versions consistent with the repository's current Python and Django compatibility.
- When changing dependencies, update the relevant documentation and container setup if needed.

The initial dependency set included Django, DRF-related packages, and authentication-related packages. Always inspect the current `requirements.txt` before making dependency assumptions; the list in a previous conversation may be outdated.

## 6. Docker and environment configuration

Docker support is an explicit requirement.

- Inspect the existing Docker files before modifying them.
- Keep local development setup straightforward.
- Do not hardcode secrets, credentials, or machine-specific paths.
- Read configurable values from environment variables.
- Provide safe example values in `.env.example` where appropriate; never commit a real `.env`.
- Ensure documentation explains how to build and run the project.
- Keep the non-Docker setup documented as well, unless the maintainer decides otherwise.

The phrase "Docker both" was part of the original requirements, but the exact pair of Docker deliverables/modes is not specified in this contract. Confirm the intended interpretation from the repository or ask before introducing a new Docker strategy.

## 7. Configuration and security

- Keep secrets out of source control.
- Separate development-oriented defaults from production configuration.
- Use environment variables for secrets and deployment-specific settings.
- Do not disable security protections merely to make local development easier.
- Configure CORS, CSRF, allowed hosts, debug mode, database connections, and authentication deliberately.
- Do not expose sensitive settings in logs or API responses.
- Prefer secure defaults and document any setting that must change in production.

Do not claim the template is production-ready unless the relevant deployment, security, database, and operational concerns have actually been addressed and tested.

## 8. API and Django conventions

- Use DRF serializers for input validation and representation.
- Use appropriate HTTP methods and status codes.
- Keep API response behavior consistent across endpoints.
- Use pagination, filtering, permissions, and throttling where they provide value; do not enable arbitrary complexity by default.
- Avoid leaking internal exception details.
- Keep URL routing organized and predictable.
- Prefer explicit permissions over relying on accidental defaults.
- Add tests for important API behavior and permission boundaries.

Do not introduce a custom response envelope, global exception format, versioning scheme, or authentication policy without checking whether the repository already defines one or asking the maintainer.

## 9. Quality expectations

Every implementation should aim for:

- Readability over cleverness.
- Small, cohesive modules.
- Explicit configuration.
- Minimal duplication without premature abstraction.
- Useful documentation.
- Automated tests for meaningful behavior.
- Consistent naming and formatting.
- No dead code, unused dependencies, or unexplained configuration.

When changing code:

1. Inspect the surrounding structure and existing conventions first.
2. Make the smallest coherent change.
3. Update tests and documentation as appropriate.
4. Run relevant tests and checks when the environment permits.
5. Report what was changed and what was not verified.

Never claim tests passed unless they were actually run and passed.

## 10. How an AI agent should work in this repository

Before making changes:

1. Read this file and the Copilot instructions, if present.
2. Inspect the repository tree and relevant files.
3. Check the current Git status; do not overwrite or discard user changes.
4. Identify existing implementation before proposing a replacement.
5. Separate established decisions from assumptions.

While working:

- Do not redesign the architecture without a concrete reason.
- Do not add features just because they are common in other starter templates.
- Do not silently change dependencies, environment variable names, app boundaries, or API conventions.
- Prefer incremental, reviewable changes.
- Explain important trade-offs briefly.
- Ask one focused question when a missing decision materially changes the implementation.

After working:

- Summarize files changed and the reason for each change.
- List commands/tests executed and their actual outcomes.
- Mention remaining decisions, limitations, or manual steps.
- Do not make commits, push branches, or publish releases unless explicitly requested.

## 11. Current open decisions

These are intentionally unresolved in this contract. Inspect the repository and ask the maintainer when a decision is needed:

- Which exact Docker deliverables or modes were meant by "Docker both"?
- Should authentication be included in the default generated project, provided as an optional module, or documented as an integration?
- Should metrics/monitoring be included at all, and if so, which scope and implementation?
- What database should be the default for development and production?
- What exact app/project directory layout has already been implemented?
- What testing, linting, formatting, and CI tools should be part of the baseline?
- What deployment target, if any, should the template optimize for?

Do not turn these open questions into assumed requirements.

## 12. Guiding principle

Build a practical Django + DRF starting point that saves setup time while remaining easy to understand, customize, and extend.

**A good default is intentionally small, modular, secure, and documented—not a collection of every feature a backend might eventually need.**
