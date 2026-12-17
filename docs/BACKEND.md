# Django backend

## First run and verification

Use the existing Python 3.13 environment and the build instructions in the [README](../README.md). From the workspace root in PowerShell run the following after installing the pinned requirements.

~~~powershell
.\.venv\Scripts\python.exe manage.py migrate --plan
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_nirmanedge
.\.venv\Scripts\python.exe manage.py setup_roles
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test
~~~

Set `$env:RUN_BROWSER_TESTS='1'` before running the suite to exercise Playwright with installed Chrome. The browser test creates a temporary Django server using the test database. The standalone preview script checks invalid entries but skips successful submissions unless run by that isolated test. Never target a live host. Use `manage.py createsuperuser` interactively for an authorized operator. No default passwords or user accounts are supplied.

## Editorial data

The six application migrations create the content, contact and rate limit tables. The [inventory](CONTENT_INVENTORY.md) and [rights register](ASSET_INVENTORY.md) govern seed inputs. The curated Python snapshots and bundled images are bootstrap data. Changing them does not update an existing database.

- The atomic seed command looks up an immutable per-model seed key. It creates missing rows only, skips occupied slugs, and sets tag links only when creating an article. This preserves later titles, slugs, relations, visibility and media edits. Unpublish an unwanted seed record. Deleting it lets the next run recreate it.
- The approved homepage, three labelled architectural studies, ten services, one proposed project, five gallery assets, people, process explanations and two editorial guides are included. The four value headings start in draft. Project year is separate from construction status. No client name, unconfirmed project scope, service association or academic qualification is seeded.
- Site settings are a singleton. Keep the settings published to render the contact channels. The first eligible advisor by position is shown. Article bodies accept plain text. A blank line separates sections and a section with multiple lines uses its first line as the heading. Django escapes the content.
- Set publication, start time and position in the admin. A draft or future publication is omitted from public views. Hidden parent departments and categories hide their members and entries. Project images, linked services and tags have independent visibility. Use the public querysets on every new route. Avoid bulk updates that bypass model validation.
- Uploaded media takes precedence over the bundled fallback. Use JPEG, PNG or WebP stills up to 8 MiB and 24 million pixels. Provide publication rights and alternative text. Only upload pre-cleared public derivatives without private metadata. A media URL can remain reachable after unpublishing. Remove withdrawn derivatives from storage and caches separately following an approved removal plan.

## Access

See the [administrator guide](ADMIN_GUIDE.md) for the Administrator, Content Manager, Project Manager and Inquiry Manager roles. The Unfold dashboard in core/dashboard.py filters each section by model permission. Bulk editorial changes run validation and audit logging inside a single transaction. The inbox read flag is shared and independent from workflow status. Existing submissions start unread.

The role command creates missing groups without changing existing grants or assigning users. Assign staff accounts deliberately. Editors can add and change drafts. Publishers also have the publication permission, published-record editing and deletion. Inquiry handlers can review and update submission status. Staff list screens omit names, addresses and message contents. Only the individual detail page displays these fields. No staff group receives user administration permissions. Review any later manual changes to grants.

## Contact workflow

POST to /contact-us or /contact-us/consultation with a CSRF token. The service is optional. A preferred date is required for a consultation and must be today or later in Asia/Dhaka. A request is not a booking. Successful submissions redirect to the same page and display a one-time acknowledgement. Both forms write to private tables. There is no public submission lookup.

The forms reject a filled honeypot, excessive URL patterns, invalid fields and unpublished service selections. Five valid submissions per 15-minute fixed period are allowed per sender address and per source IP across both forms. The counters use keyed hashes and are removed on subsequent submissions after expiry. A blocked attempt returns 429. The server reads REMOTE_ADDR, or the last X-Forwarded-For entry when DJANGO_TRUST_PROXY is enabled. Configure it as described in [deployment](DEPLOYMENT.md) or distinct users may share one limit. Review the privacy notice, retention period, operator access, backup protection and abuse limits before accepting live enquiries.

Notifications are disabled when INQUIRY_NOTIFY_TO is empty. Set that single staff destination and the SMTP runtime variables listed in .env.example for an authorized deployment. Production uses TLS. Development uses the in-memory backend. A post-commit callback sends only the record type and ID. A transport failure does not roll back the stored request. Staff should monitor the admin inbox directly. No external delivery was enabled by setup.

## Routes and query shape

Use q, category and status on /project. Status accepts proposed, ongoing or completed. On /blog use q, category and tag. Taxonomy filters take slugs. Both lists paginate six records per page and preserve filters. The service index filters the full list in the browser. The project list prefetches public gallery rows, and detail adds a filtered service prefetch. Public project search excludes client fields. See [QA](QA_REPORT.md) for query counts and browser checks.

## Live website content

`python manage.py import_site_content` updates a database created before 17 December 2026. It fills blank fields, replaces text still equal to the earlier seed, and leaves administrator edits alone. It is safe to repeat. New databases get the same copy from seed_nirmanedge. Edit the client reasons under Website, Client reasons in the administration.
