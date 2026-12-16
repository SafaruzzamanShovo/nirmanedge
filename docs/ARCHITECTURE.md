# Application architecture

The Django config project serves templates with one relational database. Core handles page composition and routing. Services, projects, team and blog own their ORM records and public views. Inquiries owns two private submission models, validation, shared rate limits and notifications. See [backend operations](BACKEND.md). A single release keeps public visibility rules and staff editing consistent. Introduce an API or background worker only for a concrete integration or workload.

## Boundaries

| Area | Responsibility |
| --- | --- |
| Project configuration | Settings by environment, root routes and application entry point |
| Public pages | Shared templates, navigation, approved company content and contact options |
| Portfolio | Services, projects, media credits and public querysets when content exists |
| Enquiries | Optional validated submissions and restricted staff handling |
| Django admin | Role-based editing and controlled publication |

A public GET resolves a named route, reads eligible records through a shared queryset and renders escaped HTML. Apply the same publication status and time filter to lists, detail pages, related links and sitemaps. Keep previews permission-checked and outside public caches.

For both contact forms, validate a CSRF-protected POST, apply abuse controls, persist only agreed fields and redirect after success. Trigger optional notifications after commit. Test retry and failure behavior without external delivery. Keep enquiry data out of analytics and logs.

## Persistence

- Use SQLite locally and PostgreSQL in production. Test migrations and constraints on the selected release engine.
- Use stable primary keys and unique public slugs per route scope. Preserve old paths through reviewed redirects. Use explicit relationships and protect referenced evidence from accidental deletion.
- Prefer empty strings for optional text and null for unknown dates. Use decimals and explicit units for measurements. Store aware UTC timestamps. Index frequent visibility and ordering queries after checking query plans.
- Commit migrations with model changes. Separate large backfills from destructive schema changes. Test fresh creation and upgrades from representative synthetic data.
- Separate versioned static assets from uploaded media. Restrict formats and sizes, validate uploads and keep private originals outside public storage. Serve only cleared derivatives.

## Decisions still open

Resolve editorial roles, localization, hosting, media persistence and enquiry retention before relying on them. See [project plan](PROJECT_PLAN.md) and [deployment](DEPLOYMENT.md).
