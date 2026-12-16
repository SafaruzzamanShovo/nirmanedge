---
name: django-development
description: Implement or review NirmanEdge Django models, public views, forms, templates and migrations after development begins.
---

# Django Development

1. Read docs/ARCHITECTURE.md, dependency pins, settings and adjacent tests. Confirm the interpreter before using manage.py. If scaffolding is absent, report the prerequisite unless creation is in scope.
2. Trace one request through named route, view, queryset or form, template and response. Use the same public queryset for lists and direct lookups. Return 404 for unpublished objects. Limit related queries where measured.
3. Allowlist form fields, enforce constraints in the database and redirect after successful POST. Keep side effects outside failed transactions. Inspect generated migrations for data loss and provide a forward path for existing rows.
4. Test draft, scheduled and published records, invalid input, CSRF and redirects. Run check, makemigrations --check --dry-run and test with the selected interpreter. Record failures and query regressions in docs/QA_REPORT.md.
