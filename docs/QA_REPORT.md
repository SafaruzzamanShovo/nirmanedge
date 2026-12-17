# QA report | 2026-12-17

## Sections below the cover | 17 December 2026

- All 50 tests passed, 46 in the standard run and the 4 browser tests separately in Chrome. The seven demo tests passed with DEMO_MODE=True.
- Cover and header screenshots before and after matched exactly at 1920, 1440, 1024 and 390 px.
- The matrix test found a skipped heading level on Services. Corrected, and all 14 widths passed.
- The motion and preview tests follow the new service sheet and open the building model on Services.
- axe reported no violations on 12 pages at 1440 and 390 px.
- Lighthouse, physical devices, screen readers and other browser engines were not tested.

## Identity redesign and live content | 17 December 2026

- Build, Django check and migration drift check passed. All 50 tests passed, 46 in the standard run and the 4 browser tests separately in Chrome. The seven demo tests passed with DEMO_MODE=True.
- The first matrix run found the cover headline clipped at 320 and 2560 px, and a hidden heading on Why us. Both were corrected and all 14 widths from 320 to 2560 px passed.
- The motion test expected the Why us image near the top of the page. It now scrolls to the image first and passed three runs.
- axe checked 12 pages at 1440 and 390 px. An unlabelled closing section was corrected. Some loads appeared unstyled because the development server refused connections when all pages opened at once. Three at a time, every page reported no violations.
- New tests cover the import of live content, preservation of administrator edits and unpublished principles and reasons. The local database was backed up before the import. A second import changed no records.
- Lighthouse was not rerun after this redesign. Physical devices, screen readers and engines other than Chrome remain untested.

## Pre-release corrections | 17 December 2026

- Minified build, Django check and migration drift check passed. The production settings check reported the same security.W005 and W021.
- All 47 tests passed across parallel runs, 43 without a browser and 4 with Chrome. The seven demo tests also passed with DEMO_MODE=True. New tests cover distinct visitors behind a proxy, forged and malformed X-Forwarded-For values, the header being ignored by default and the project metadata.
- The motion test first failed in the parallel run and in two of three runs alone. It compared the study image position before the next animation frame. It now waits for the image to move and passed five consecutive runs. No animation source changed.
- The proxy setting was tested with synthetic headers only. No real proxy was used.

## Final presentation review | 17 December 2026

The [internal review](FINAL_DESIGN_REVIEW.md) scores the work and lists the remaining release checks. The interactive viewer in .qa/review.html compares public and demo captures at 1440 and 390 px. Keep it beside the four jury-before and jury-final directories. Review files remain local and ignored.

- Minified frontend build, Django system check, migration drift check and static collection passed. Deployment settings reported security.W005 and W021. Subdomain coverage and preload policy remain unresolved.
- All 45 tests passed in 155.047 seconds with RUN_BROWSER_TESTS=1. Seven demo tests passed separately in demo mode, including synthetic admin editing. The normal suite includes permissions, forms, mail isolation, publication, 322 public renders across 14 sizes, 40 internal GETs and automated accessibility checks. Expected 403 and 429 responses are intentional.
- Chrome 159 with Playwright opened all 23 public and 50 demo routes at 1440 and 390 px, before and after the work. Final sweep decoded 17 public and 158 demo image instances per size with no failed image or page requests, horizontal overflow or script errors. Visual inspection covered comparison sheets, selected full-size pages, the 320 px counter, service filtering, mobile menu, form and enlarged views.
- Tested range input with arrow keys, Escape and emulated touch. A simulated horizontal drag moved the initial 54 to 16. A left swipe advanced Kamal Palace to 2 of 5 and the demonstration house to 2 of 3. Verified keyboard focus after choosing a service route, reduced motion, JavaScript disabled and existing gallery controls. The proposal trace recorded eleven layouts totalling 1.06 ms and no observed shifts.
- Demo-mode test client query counts for page HTML were 8 on home, 7 on portfolio, 6 on team, 7 on Brick Veil House, 7 on journal and 8 on MEP Design. Media requests are separate.
- The first simulated mobile homepage run returned 89 performance and 410 ms total blocking time. A long style/layout task was attributed to the model script. Reserved its aspect ratio and enabled browser deferral for the offscreen model. Follow-up performance was 99, TBT 40 ms. Final measurements below are a separate run with the gallery adjustments included.

| Lighthouse 13.8 mobile | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT | Transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Home | 99 | 100 | 100 | 100 | 2.0 s | 0 | 30 ms | 282 KiB |
| Structural Design | 99 | 100 | 100 | 100 | 0.8 s | 0 | 130 ms | 73 KiB |
| Kamal Palace | 100 | 100 | 100 | 100 | 1.8 s | 0 | 30 ms | 290 KiB |

Local loopback with isolated SQLite, debug off, compressed manifest storage and demo disabled. Reports are .qa/jury-lh-home.html, .qa/jury-lh-services.html and .qa/jury-lh-project.html. Scores vary by run. Real-user performance including INP, physical phone testing, assistive technology, non-Chromium engines and production infrastructure were unverified. No production actions were taken.

## Demonstration collection | 17 December 2026

- Built minified CSS and JavaScript, reviewed and applied demo.0001 and team.0002 locally. Django check passed with no migration drift. Production settings returned the same two HSTS warnings (security.W005 and W021).
- Normal mode with RUN_BROWSER_TESTS=1 passed 45 tests in 168.032 s including the existing 322-render matrix and 40 internal GETs. With DEMO_MODE=True the seven demo tests also passed, including the added synthetic admin image replacement, denied staff access, repeat seeding, draft image access, guarded removal, and production exclusion. Confirmed deletion ran solely in the isolated test database.
- Local seeding added 37 entries. The next run added zero. The audit verified 61 pictures. Dry-run removal made no changes. One draft access test returned 404 as intended.
- The first new sitemap assertion used a non-indexable host and encountered the expected staging 404. Configured the test to use an indexable test host. Resolved a missing preview route in the test environment by using the local startup flag for URL registration. Production always sets this flag false. Fixed gallery spacing, restricted lightbox bindings to captioned links and balanced three-item related rows.
- Final tests/demo.mjs run decoded images on 23 normal and 50 preview pages at 1440, 390 and 320 px (219 renders). Each width recorded 17 and 158 image instances respectively. No failed decodes, overflow, unexpected demo routes, page errors or HTTP failures. Exercised the department filter, FAQ disclosure, linked service, gallery wrap and keyboard dismissal. Desktop and phone captures in .qa/populated-public and .qa/populated-demo. Reviewed comparative sheets, individual mobile details and the generated asset sheet. Earlier captures in .qa/after show the prior design.
- Six additional demo pages at 390 px and device scale 2 returned zero axe violations in the selected WCAG A/AA rules. A local resource timing sample 700 ms after load recorded initial encoded image weights of 220 KiB on Projects, 211 KiB on Team, 333 KiB on Brick Veil House, 55 KiB on MEP Design, 22 KiB on the fictional architecture profile and 216 KiB on Journal. Lazy images can load later. These are loopback samples. No new Lighthouse, production network, field or real-device measurements.
- Fullscreen AI artwork has finite detail. No real staff, client, project completion or engineering suitability can be inferred from generated imagery. See [demo guide](DEMO_CONTENT_GUIDE.md).

## Premium redesign | 16 December 2026

Local working tree on premium-redesign following checkpoint df3d24c. See [design review](DESIGN_REVIEW.md) for the baseline critique and artwork decisions.

### Verification

- npm run build passed. Django system checks passed, migration drift check found no changes and static collection completed.
- All 38 tests passed in 72.806 seconds using the virtual environment with RUN_BROWSER_TESTS=1 and manage.py test --noinput. Synthetic data covered publication, forms, CSRF, rate limits, admin operations and permissions. Expected rejection logs were present.
- Chrome 159 via Playwright rendered 23 public pages at 14 sizes for 322 combinations. Widths included 320, 360, 375, 390, 430, 768, 844 landscape, 901, 1024, 1280, 1366, 1440, 1920 and 2560 px. Checked 40 internal GETs. No final matrix failures. The suite includes keyboard navigation, mobile menu, gallery, service controls, reduced motion and script fallback checks.
- The public matrix ran axe on 23 routes plus an invalid submission at both 390 and 1440 px. Automated checks cannot certify conformance. Desktop and phone screenshots were captured for all sitemap pages, with visual review of the cover, representative interior layouts and interaction states.
- Fixed mid-word navigation wrapping at 901 px, improved form ordering and kept the previous study visible while the next one decodes. Added regression tests for navigation and the drawing switch.
- Django production settings check returned security.W005 and security.W021. Confirm HTTPS coverage across all subdomains and the domain owner's preload decision before changing HSTS policy.

### Local performance

Lighthouse 13.8.0, simulated mobile, loopback server with debug disabled, isolated seed data and hashed WhiteNoise assets. One final measurement per route. Reports are in .qa/lh-home.html, .qa/lh-services.html and .qa/lh-project.html.

| Page | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT | Transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Home | 99 | 100 | 100 | 100 | 2.0 s | 0 | 80 ms | 343 KiB |
| Structural Design | 100 | 100 | 100 | 100 | 0.8 s | 0 | 0 ms | 71 KiB |
| Kamal Palace | 100 | 100 | 100 | 100 | 1.8 s | 0 | 0 ms | 287 KiB |

The first redesigned project run missed the 2.5 s target at 2.6 s and 514 KiB. Rechecked after introducing 560 px phone previews. The opening image adds weight compared with the earlier homepage. Local runs can vary.

In a separate Chrome Event Timing probe on the development server, the first desktop building toggle went from 216 to 32 ms after simplifying the repeated SVG glazing fill. The largest recorded click or tap durations across nine actions per viewport were 80 ms at 1440 px and 112 ms at 390 px. This sample covers drawing view, study navigation, disclosure, model and filter actions. The proposal reveal trace reported eight layouts totalling 0.656 ms and no recorded shifts.

### Unverified

No field data, including real-user INP. No live deployment, external delivery, production database, physical device, assistive technology, full zoom audit or cross-engine certification. Field performance, real network conditions and additional Bangla content need separate review. No customer messages sent.

## Pre-redesign release review | 16 December 2026

**Local result**

38 Django tests passed in 66.18 seconds with browser testing enabled. Production settings reported two outstanding warnings. This review covers a local working tree with no committed baseline. No production access, external submissions or customer communication occurred.

### Passed tests

- Ran npm.cmd run build, Django check, makemigrations --check --dry-run, migrate --plan, static collection and manage.py test using the existing Python 3.13 environment. No model drift or pending local migrations. The test runner applied migrations to a temporary SQLite database. Outbound notifications were disabled. Expected denial, rate-limit and CSRF tests generated warning logs.
- Playwright with Chrome 159.0.8154.59 visited all 23 seeded sitemap pages at each viewport below with reduced motion enabled. The dashboard was separately opened with a synthetic Administrator session at every requested size. The matrix checked HTTP status, one H1, heading order, document overflow, selected text and control clipping, image decoding and alt attribute presence. All 40 distinct internal GET targets found in rendered public links returned 200 without redirects. The final matrix logged no page exceptions or console errors. External contact links were not opened.
- Tested skip navigation, mobile menu opening, Tab, Escape and focus return, service disclosure and filtering, contact preselection, invalid fields and synthetic success, gallery wraparound, arrow keys, dismissal and focus restoration. Exercised rapid model reversal, marker activation, parallax, timeline, reduced motion switching and script-free navigation, service disclosures and gallery links.
- Verified role boundaries, direct access denial, publication scheduling, invalid bulk rollback, filtering and pagination, read and unread changes and private inbox fields. Browser tests created a synthetic project category through the related actions control, checked slug generation, inspected five image previews, saved an inline order edit and reopened it. Query assertions covered the filtered project list and detail.

| CSS viewport | Public pages passed | Dashboard and focus check |
| --- | ---: | --- |
| 1920 x 1080 | 23 | Passed |
| 1440 x 900 | 23 | Passed |
| 1366 x 768 | 23 | Passed |
| 1024 x 768 | 23 | Passed |
| 768 x 1024 | 23 | Passed |
| 430 x 932 | 23 | Passed |
| 390 x 844 | 23 | Passed |
| 375 x 812 | 23 | Passed |
| 360 x 800 | 23 | Passed |

### Accessibility and visual inspection

Ran axe-core 4.14.1 with WCAG A and AA tags through 2.2 at 1440 x 900 and 390 x 844 across every seeded public route, invalid consultation state and dashboard. No automated violations were reported in those states. The public scanner left some contrast and label-to-name comparisons for manual judgement. Fixed palette calculations gave 14.79 to 1 for ink on paper, 13.56 to 1 for aqua on navy, 7.93 to 1 for error text on paper and 5.78 to 1 for input borders against white. Photo overlays vary. Automated checks do not establish full WCAG compliance.

Inspected desktop, tablet and phone captures including the 1440 contact columns and hero, 1024 navigation, 768 hero, 360 and 375 hero wraps, 390 menu, services, team, proposal and invalid form, and 360 dashboard. The headline and CTA retained separation from the slide controls. Service rows aligned and the proposal stage remained readable. The first error-link capture exposed a missing label in the viewport. The retest showed both the label and blue focus outline. Screenshots for all nine sizes and JSON evidence are in the ignored .qa/matrix directory. Dashboard captures are .qa/admin-WIDTH.png. Visual review sampled these captures and did not cover every possible data or interaction state.

### Failed checks and corrections

| Observation | Change and verification |
| --- | --- |
| An error summary link moved the field label above the viewport. | Added form control scroll margin. Playwright now checks label bounds after following the link at both scan widths. |
| Chrome blocked five registrations of an unload handler in related-object editing. | The licensed local override of Unfold 0.112.0 uses pagehide. Recheck static/admin/js/admin/RelatedObjectLookups.js against upstream when upgrading. The admin console assertion passed. |
| Related actions used a pointer-only div. The first test incorrectly expected a separate browser window. | Added keyboard semantics, expanded state and focus handling to existing triggers. The test uses the actual iframe and checks Enter, Escape, Space and a saved selection. |
| A focus check timed out before menu display. A later full run had one intermittent admin failure that did not reproduce alone. | Synchronize focus with the visible menu and wait for navigation and the modal to finish. Full suite rerun passed. The intermittent failure's precise cause was not isolated. |
| A standalone full-size gallery image prompted a browser request to a missing favicon. | Added a fallback redirect to the existing SVG and checked the final MIME type and status. |

### Performance measurements

Lighthouse 13.8.0, simulated mobile, one fresh run per route. Used Chrome 159, a loopback-only seeded server, DEBUG off, local indexing simulation and compressed manifest WhiteNoise files. HTML and JSON reports are .qa/lh-home, .qa/lh-services and .qa/lh-project with the respective extensions.

| Route | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT | Transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| / | 100 | 100 | 100 | 100 | 0.9 s | 0 | 20 ms | 366 KiB |
| /services/structural-design | 100 | 100 | 100 | 100 | 0.8 s | 0 | 20 ms | 66 KiB |
| /project/kamal-palace | 97 | 100 | 100 | 100 | 2.6 s | 0 | 0 ms | 511 KiB |

One desktop Chrome trace of the proposal reveal recorded 11 layouts totalling 0.881 ms, longest 0.144 ms and no unexpected layout shifts. This is a lab sample. The project image remains the slowest measured first view.

### Deployment findings and unverified functionality

Ran manage.py check --deploy --settings=config.production with a fresh process-only secret, explicit host and trusted origin, loopback PostgreSQL configuration, secure cookies and delivery disabled. Production static collection dry run completed. The Django client verified an HTTP to HTTPS 301 on the expected host without contacting that domain. No Django check errors. **security.W005 and security.W021 remain open** because subdomain-wide HSTS and preload are disabled. Verify HTTPS for all applicable subdomains and establish a preload decision before changing either. No warnings were silenced.

Unverified items include live PostgreSQL connectivity, backups and rollback, Cloudinary, SMTP and WhatsApp delivery, reverse proxy and TLS configuration, live traffic and production field metrics, physical devices, screen readers, full browser zoom, other browser engines and unrestricted administrator content combinations. No production readiness or conformance certification is implied.

### Repeat locally

Run npm.cmd ci and npm.cmd run build. Set RUN_BROWSER_TESTS=1 and run .venv\Scripts\python.exe manage.py test with Chrome installed. The matrix only runs against the temporary Django test server. Keep credentials and captures outside Git. See [deployment](DEPLOYMENT.md) for isolated production checks and the [SEO guide](SEO_GUIDE.md) for Lighthouse settings.

## Earlier milestone records


## Baseline

| Check | Observed result |
| --- | --- |
| Workspace | D:\NirmanEdge initially contained only .git and .venv, 20 and 894 files respectively |
| Windows | NT 10.0.26300.0, Windows PowerShell 5.1.26100.10248 |
| Git | 2.55.0.windows.5, master, no commits or remotes |
| Tools | VS Code 1.148.0 x64, Codex CLI 0.178.0-alpha.5, Node v24.21.0, npm 12.2.1 |
| Python | Launcher listed only 3.14.7, matching .venv and pyvenv.cfg. Requested 3.13 was not detected |
| Packages | pip 26.2.1 only, pip check passed, Django absent, SQLite runtime 3.50.4 |
| Other commands | psql and docker were absent from the inspected PATH |

Sandbox access initially blocked interpreter and editor checks. Version checks succeeded outside it. The Python launcher reported an automatic install manager update to 26.5. Removed the debug.log generated by the failed VS Code check. No project dependencies were installed.

## Configuration checks

Passed a local inventory comparison against Git's untracked file list with 19 expected files and no extras. All 20 relative Markdown links resolved. All files decoded as UTF-8 and passed whitespace checks. Verified all ten skills against the simple two-field YAML subset used here, including folder and name agreement, description length, delimiters and four numbered workflow steps. This structural check does not exercise Codex routing.

## Coverage limits

The bundled skill validator requires PyYAML, unavailable in the checked Python environments. Skill execution and discovery in a fresh Codex session remain untested. No application, migrations, browser, accessibility, performance or deployment tests apply yet. No live website checks were run.

For future tests record revision, environment, route, input, expected and actual behavior, severity, evidence location and retest outcome. Include Chromium, Firefox and WebKit where available. Track missing device or assistive technology coverage separately.

## 2026-12-16 | Local scaffold on Windows

Uncommitted working tree. Python 3.13.17, Django 5.2.20, Node 24.21.0.
The sandbox failed to start, so approved commands ran outside it. npm blocked
two dependency install scripts. Native binaries worked in both watch and
minified builds. pip check, Django check, migration drift, all 18 built-in
migrations and four tests passed. Covered homepage assets, admin login redirect,
staff denial and 404. No domain records or enquiry submissions exist yet.

Chrome 159.0.8154.59 on / initially hid the Tailwind success text. Corrected
the cascade layer and retested with JavaScript enabled and disabled. The
expected status appeared with no horizontal overflow at 320, 390, 768, 1024
and 1440 by 900 and at 844 by 390. Local captures in .qa/.preview-320.png
and .qa/.preview-1440.png. Automated Tab focus checked on /admin/login/.
Manual keyboard, zoom, assistive technology, touch and other browsers pending.

Production check with synthetic runtime variables reported W005 and W021.
Subdomain HSTS and preload remain off pending HTTPS review. Static collection
passed with Unfold taking precedence for three admin scripts. Local production
client returned 301 for HTTP, 200 for HTTPS and 404 for a missing page.
Cloudinary backend instantiated offline. No remote media operations, PostgreSQL
connection, Linux Gunicorn run, deployment, backup or recovery rehearsal.

## 2026-12-16 | Public content audit

The sandbox failed to start. Approved local checks and read-only public
requests succeeded. Seven HTML pages returned 200. Both project links led
to the same proposal. Compared page titles, staff and service names, phone
numbers, email, address, WhatsApp link and per-page image URL sets against
HTML. Initial literal comparisons missed whitespace, advisor markup and the
normalized WhatsApp number. Retesting with collapsed text and source hrefs
matched. An initial sibling-folder assumption failed validation. Corrected
all eight paths to their nested locations and checked zero files recursively.

Parsed 64 JSON records with unique IDs, resolved sources and relationships,
hold status and a single proposed project. Checked relative documentation
links and ten local skill headers. No live contact actions, image reuse,
credential checks with issuers or client verification. Django and frontend
tests skipped for this documentation and data-only change. No import run.

## 2026-12-16 | Design concepts A, B and C

All three routes returned 200 locally. Django system check, migration drift,
six tests and npm run build passed. Tests cover the production and remote
client 404s. No migration was required. Chrome 159.0.8154.59 via Playwright
checked widths 320, 390, 768, 800, 801, 844, 1024 and 1440, including 844 x
390 landscape. No horizontal overflow detected. Exercised keyboard focus,
mobile menu and Escape, service disclosure, gallery controls, index sorting,
SVG markers and material toggling. Also checked navigation and headings with
JS and PNGs disabled at 320. Reduced motion was used for captures.

Reviewed initial and revised desktop and mobile views and full-page overviews.
Loosened tight headline spacing, moved the glazing label clear of the model
and refined the service and project layouts. See [evidence paths](DESIGN_CONCEPTS.md#repeat-the-comparison).
Chrome emulation only. Manual hardware keyboard, assistive technology, real
devices, browser zoom and cross-browser verification remain pending. Direct
research limitations are recorded in the design notes. No external messages
were sent.

## 2026-12-16 | Concept C selection

The local Concept C route returned HTTP 200. Chrome exercised the roof marker and switched to the material view and back. Documentation only. Django tests were not rerun.

## 2026-12-16 | Combined frontend

Django check, migration drift, ten tests, npm build and static collection
passed. Covered all ten service URLs, article records, unknown slugs, CSRF,
invalid and valid synthetic drafts, escaping and error templates. An initial
500 test passed a null request. Corrected it to use RequestFactory and reran.
Production settings with synthetic process variables served representative
HTTPS pages, returned 404 and 500 responses and excluded all three prototype
routes. No production database or delivery service was used.

Chrome 159.0.8154.59 via Playwright covered the twelve regular page types
at 320, 390, 768, 844 landscape, 900, 901, 1024 and 1440 CSS px. No document
overflow or browser errors on the final run. Captured desktop, tablet and
mobile views in .qa/site/ including the dialog and both error pages. Inspected
the layouts and increased the source width for portrait hero crops. Darkened
bright study backgrounds. Checked the navigation disclosure, Escape, service
filters, SVG keyboard controls, draft validation, gallery arrow keys and focus
return. Fixed a browser test race by waiting for the mobile destination.
Rechecked the three loopback prototypes. Disabled scripts and blocked WebP
on four representative 320 px routes. The first asset contact sheet timed
out with local file URLs. In-memory image review succeeded. An automated
approval rejection prevented adding extra project details. Only the approved
proposal summary was used.

No physical keyboard, device lab, screen reader, Safari or Firefox run.
No mail was sent. Release infrastructure remains outside this frontend review.


## 2026-12-16 | ORM and submissions

Reviewed migration plans for all six apps. Only new tables, indexes and constraints were added. Local SQLite migration, Django checks, migration drift and frontend build passed. Seeding created 45 records then zero on repeat. Automated tests exercised edited slugs, text, publication and relations, image rejection and valid uploads, hidden parents, scheduled content, project privacy, search and paging. A filtered project page used five queries and project detail used four on the seeded test database.

The first run of the old frontend tests failed because they disallowed database queries and expected an email draft. Updated them to use a seeded test database and assert persistence and redirects. Checked invalid requests, CSRF, spam, rate limits, preferred dates, in-memory notifications, staff permissions and editor restrictions. Browser tests used an isolated live test server with synthetic submissions only. The admin groups were created without accounts. No live email or database service was used.

Chrome 159 via Playwright exercised 320, 390, 768, 844 landscape, 900, 901, 1024 and 1440 CSS px. Inspected mobile forms and filtered portfolio layout. Hero captures at 390, 768 and 1440 matched the approved baseline by hash. Evidence in .qa/backend/ and .qa/site/ is excluded from Git. No physical-device, screen reader, PostgreSQL concurrency, cloud media or SMTP delivery tests. The opt-in browser suite is described in [backend operations](BACKEND.md).

## 2026-12-16 | Admin verification

Django checks, migration drift and applied migration checks passed. Repeated setup_roles without creating duplicate groups. The production frontend build and local static collection completed. Unfold supplies overrides at three Django admin JavaScript paths. Django selected the first installed app for those paths.

Ran all 30 tests with RUN_BROWSER_TESTS=1 on temporary SQLite, including seven admin integration tests and Chrome public and staff workflows. All passed with no skips. Intentional permission denials, CSRF rejection and rate limits generated expected warnings. Covered access by role and mixed grants, dashboard counts and drill-downs, filters, pagination, visibility, scheduling, invalid batch rollback, private inbox changes and inline validation.

Inspected local synthetic dashboard captures at 1440, 768, 390 and 320 CSS pixels. Adjusted tablet action wrapping. Chrome verified width, keyboard focus between links, generated slugs, five image previews and a saved gallery order change. Screenshots are ignored under .qa. No real inbox data or staff session was used. Physical devices, manual assistive technology, PostgreSQL and production were outside this local run.

## 2026-12-16 | Motion verification

The minified build, local static collection, Django checks and migration drift check passed. All 31 tests passed, including Playwright in Chrome 159.0.8154.59. Existing public checks covered 320, 390, 768, 844 landscape, 900, 901, 1024 and 1440 pixels. Motion tests used 1440 ? 900 and touch emulation at 390 ? 844. Checked rapid cover and gallery navigation, focus return, marker activation, repeated model reversal, hover previews, initials, timeline progress, study transforms, preference changes and mobile navigation. Without JavaScript the menu, service disclosures, static drawing, proposal and full image links worked. Chrome requested a missing /favicon.ico on the standalone image during the script-free check.

Initial inspection found unfilled repeated SVG floors and a moving preview origin. Moved material variables onto SVG paths and fixed the preview position. Reserved hero control space and preloaded local type after a variable initial layout shift. The final homepage observer recorded no unexpected layout shifts. Chrome tracing during the proposal sequence recorded 11 layouts totalling 0.942 ms, longest 0.16 ms. These are local observations only. The main script measured 3.3 KB minified and the optional desktop bundle 114.7 KB before compression.

Reviewed local captures under .qa/motion and the mobile homepage. No approved portraits were present, so the browser exercised initials. Physical devices, other engines, screen readers, manual zoom and real-world performance remain unverified.

## 2026-12-16 | Search and performance

Python 3.13.17 and Django 5.2.20 checks, migration drift detection, frontend build and static collection passed. All 37 tests passed with Chrome enabled. Six new SEO tests parsed the XML, checked all 23 seeded destinations for unique titles and descriptions, inspected canonical and social URLs, parsed JSON-LD, tested escaping and verified draft, future, parent, staging and redirect behavior. The first run caught an unnamed redirect route in the index policy. The corrected suite passed. Existing query assertions passed at five queries for filtered paginated projects and four for project detail. A hashed CSS response included public immutable caching.

Lighthouse 13.8.0, Chrome 159, simulated mobile, one final run per page against a loopback-only seeded SQLite server with debug disabled, public indexing emulated locally and compressed manifest WhiteNoise assets. Scores are lab observations. No real production, PostgreSQL, Search Console or field measurements were taken.

| Page | Performance | Accessibility | Best practices | SEO | LCP | CLS | TBT | Transfer |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| / | 100 | 100 | 100 | 100 | 0.9 s | 0 | 20 ms | 366 KiB |
| /services/structural-design | 100 | 100 | 100 | 100 | 0.8 s | 0 | 0 ms | 66 KiB |
| /project/kamal-palace | 97 | 100 | 100 | 100 | 2.6 s | 0 | 0 ms | 511 KiB |

The first project run scored 85 with 4.4 s LCP and 1,107 KiB. Smaller WebP previews reduced transfer. An intermediate homepage run scored 77 with 0.564 CLS due to an initially expanded mobile menu. A native collapsed fallback fixed the shift. The initial homepage transfer was 630 KiB. Check the remaining project image delivery opportunity on real networks. The local reports are .qa/lh-home.html, .qa/lh-services.html and .qa/lh-project.html. Windows blocked the local PowerShell script file, so the same Lighthouse CLI measurements ran directly. No execution policy was changed.

## 2026-12-17 | Cinematic design across the site

Django checks and migration drift passed. 51 unit tests passed with the four browser tests skipped there and run separately. All seven demo tests passed. The four Chrome suites passed: 14 viewports across 23 public pages, public workflows, motion and administration. Axe reported no violations on 12 pages at 1440 and 390 pixels.

The suites caught two defects that were fixed and retested: service links whose accessible name omitted their visible text, and hidden link text that widened the homepage below 901 pixels. The motion suite now checks that the cover sweep ends at the slider's position and that the headline stays dark.

The WhatsApp link was checked for its address and message only. No message was sent. Physical phones, other browsers, screen readers and Lighthouse were not run on this design.

## 2026-12-17 | Easier editing and Vercel preparation

62 unit tests passed with the four browser tests skipped there and run separately. All seven demo tests passed. The suite before the final sign-in test, 61 tests, also passed on a temporary local PostgreSQL server. That run first failed because a demo test closed a file response by hand and dropped its connection, which SQLite hides. The test was corrected.

A rehearsal with config.vercel and that PostgreSQL server ran setup_site twice, collected static files and answered public pages, sign-in and the dashboard. Plain HTTP redirected and an unknown host was refused. Cloudinary storage loaded with placeholder credentials and built addresses only. The deployment check reported the two accepted HSTS notices.

In Chrome, three 9.7 MB photos were reduced to 1.9 MB in total and added to a project in one save. Axe found no violations on nine admin screens at 1280 and 390 pixels apart from small sort icons, which were then enlarged.

Nothing was deployed. A real Vercel build, Neon, Cloudinary uploads, outgoing email and physical phones remain unverified.

The four Chrome suites passed: viewports, public workflows, motion and administration. With five suites running together the public one once timed out on a screenshot, and it passed when rerun with one other. The administration suite now opens a folded photo row with the keyboard and adds a row.
