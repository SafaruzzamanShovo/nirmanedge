# NirmanEdge contributor guide

NirmanEdge Engineering Consultants is an engineering consultancy in Cumilla, Bangladesh. The owner identifies https://nirmanedge.bd/ as the existing site. Build an original, internationally competitive experience that helps visitors understand capabilities, evaluate evidence and make informed enquiries.

## Scope and preservation

- Inspect the workspace, applicable instructions, Git status, existing targets and dependencies before editing. Preserve unrelated work and existing environments. Never reset or stage unrelated changes.
- This phase is configuration and documentation only. Await an implementation request before scaffolding Django, installing packages or building UI. Leave the live site, DNS and external services untouched.
- Prefer free and open-source tools. No purchases, subscriptions, paid APIs, premium templates, billable resources or unverified third-party skills. Check redistribution rights even for free assets.
- Keep secrets, environment files, customer records, dumps and private media out of Git, reports, logs and screenshots. Check variable presence without displaying values.

## Editorial authority

Consult [the inventory](docs/CONTENT_INVENTORY.md) before writing copy or metadata. Preserve verified spelling, units, attribution and context. Record conflicting evidence separately and resolve it with the owner before replacing a verified entry. Exclude pending claims from public output, including alt text and structured data. Never invent clients, services, credentials, testimonials, metrics or projects.

## Engineering conventions for future implementation

- Target Python 3.13 on Windows in an isolated environment. Verify the interpreter and pin a maintained compatible Django version and dependencies at implementation. Use Django templates, semantic HTML, CSS and progressively enhanced JavaScript.
- Follow [architecture](docs/ARCHITECTURE.md). Organize by domain. Keep views thin, validation in forms and models, visibility rules in querysets and multi-record writes in atomic services.
- Follow PEP 8, descriptive snake_case names and type hints on shared interfaces. Use named URLs, template inheritance, automatic escaping and CSRF protection. Avoid unsafe HTML, inline scripts and unnecessary dependencies.
- Use reviewed migrations. Define uniqueness, indexes, nullability and deletion behavior explicitly. Store aware timestamps in UTC and display company time in Asia/Dhaka. Use synthetic fixtures.

## Experience

- Follow [design guidance](docs/DESIGN_SYSTEM.md). Prioritize readable engineering evidence, original composition and approved imagery. Preserve drawing proportions. Avoid decorative dashboards and invented statistics.
- Start at 320 CSS px. Let content determine layout changes. Test touch, keyboard, zoom, long names, missing images and landscape. Keep source order meaningful without hover or animation.
- Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). Require visible unobscured focus, skip navigation, labelled controls, useful errors and equivalent text for meaningful visuals. Respect reduced motion.

## Verification and delivery

- Read applicable SKILL.md files under .agents/skills. Check documentation links and skill metadata after edits.
- For application changes run Django checks, migration drift detection and affected tests. Run the full suite before release. Cover anonymous and staff permissions, unpublished data and valid and invalid submissions. Verify UI changes in browsers and manually by keyboard.
- Follow [deployment](docs/DEPLOYMENT.md) for isolated rehearsal and recovery. Require explicit authorization for future production actions.
- After each milestone update [progress](docs/PROGRESS.md) with date, completed work, decisions, remaining work and known issues. Record checks, failures and skipped tests in [QA](docs/QA_REPORT.md). Review the final change list.
