# Demonstration workspace

The local preview adds a fictional collection alongside the approved site. The two use the same SQLite database and different tables. The default development setting is off. The production settings always inherit DEMO_MODE=False and DEBUG=False, independent of the environment switch.

## Run locally in PowerShell

From the project directory, with the normal website already populated, use a separate terminal for each server. The process setting lasts for that terminal. Keep the servers on loopback.

```powershell
$env:DEMO_MODE='False'
.venv\Scripts\python.exe manage.py migrate
npm.cmd run build
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

```powershell
$env:DEMO_MODE='True'
.venv\Scripts\python.exe manage.py seed_demo_content
.venv\Scripts\python.exe manage.py audit_demo_content
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8017
```

Open [normal mode](http://127.0.0.1:8000/) and [preview mode](http://127.0.0.1:8017/). The dark preview strip identifies the mode. Never forward this development port through a public proxy or tunnel. Anyone with access to the local preview can view visible samples. Stop the process with Ctrl+C. Running the normal server leaves all demo data intact.

## Preview tour

- [Portfolio](http://127.0.0.1:8017/project) opens with the real Kamal Palace proposal. Scroll to the fictional collection for twelve three-view studies. Open [Brick Veil House](http://127.0.0.1:8017/demo/brick-veil-house/) and use the gallery controls, arrow keys and Escape.
- [Team](http://127.0.0.1:8017/team#sample-team) separates the eight published staff from nine fictional portraits. The department filter applies to fictional profiles.
- [Structural Design](http://127.0.0.1:8017/services/structural-design) shows one of ten proposed service supplements. Each has a review caption, scope, benefits, process, possible deliverables and two questions.
- [Journal](http://127.0.0.1:8017/blog) adds six illustrative articles. Keyword searches on the portfolio and journal include a separate preview section. Authentic category, status, tag and pagination choices stay scoped to authentic records.
- The four manually selected homepage studies retain their AI captions. No invented testimonials, client logos, counters or business results are included.
- The normal contact forms remain connected to the local database. Avoid entering customer data during a demonstration. Phone, email and WhatsApp links are genuine.

## Admin and safeguards

Use [Demonstration content](http://127.0.0.1:8017/admin/demo/sample/) with a local superuser or explicitly authorised staff. The sidebar collection separates demo entries from the ordinary admin sections. Filter by kind, category, visibility or featured status. Visible in demo means published in the preview only. Unchecked entries are drafts. The ordinary admin sections retain their own publication filters. See [replacement instructions](CONTENT_REPLACEMENT_GUIDE.md).

The sample model itself defines origin. There is no switch to promote a fictional record. Demo media uses a guarded Django view outside static and public media. Private uploads reside under ignored private-media/demo. A draft hides the entry and its artwork. Demo routes are absent under production settings. The preview restricts hosts and remote addresses to loopback, sends no-store and noindex headers, omits structured data and leaves the ordinary sitemap and dashboard counts unchanged. It adds no public API.

## Maintenance

The seed reads demo/service.json and demo/other.json. It uses stable slugs, adds only missing records and leaves all edits, including drafts, untouched. It requires the existing service catalogue. Run the audit after changes to check records, covers, linked services and both image sizes. The removal command scopes deletion to demonstration records and their relationship rows. Back up edited demo records first. Physical files remain for separate review.

```powershell
.venv\Scripts\python.exe manage.py audit_demo_content
.venv\Scripts\python.exe manage.py remove_demo_content --dry-run
```

Only when intentionally discarding **all demo edits**, replace `--dry-run` with `--confirm`. Running without a choice fails. Production rejects seeding and confirmed removal.

For the dual-server browser review, run `node tests/demo.mjs` with both servers active and the supplied catalogue. The expected 23 and 50 paths reflect this snapshot. With DEMO_MODE=True, run `.venv\Scripts\python.exe manage.py test demo` for isolated admin upload tests. Return to DEMO_MODE=False for the normal browser suite.
