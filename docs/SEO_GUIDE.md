# NirmanEdge search and performance guide

## Publication controls

The canonical origin is https://nirmanedge.bd. Django builds absolute URLs from this fixed setting and named routes. Keep development and staging private. Restrict staging at the host or reverse proxy to authorized users. The application defaults to noindex, nofollow through response headers and HTML metadata. These signals do not protect confidential content. Robots.txt allows crawlers to read those signals. Non-public environments omit the sitemap advertisement. Debug mode exposes a local XML preview, while staging with DEBUG off returns 404 for the sitemap.

Only at an authorized public release set the production process variable `DJANGO_ALLOW_INDEXING=True`. The request host must also match the canonical origin. Check that the proxy passes the correct host and scheme. Check the homepage and a detail page for a single canonical and absence of noindex on the public host. Confirm alternate hosts and staging retain noindex. Verify HTTPS and enforce the chosen origin at the edge. No launch, listing update or submission is part of this implementation.

## Search intent and local relevance

These are editorial hypotheses based on qualitative research on 16 December 2026. No traffic, ranking or demand estimates were used. The [BAIUST testing and consultancy page](https://baiust.ac.bd/testing-consultancy/) separates site investigation, design and supervision. [Cumilla City Corporation's engineering department](https://cocc.portal.gov.bd/pages/static-pages/6922dbb0933eb65569e0bd9c) describes plan applications and supporting documents. A [Bangladesh MEP design example](https://dda-bd.com/services/mep-engineering-dhaka/) illustrates the coordination question behind the acronym. These sources inform visitor questions only. They establish no relationship with NirmanEdge.

| Visitor question | Primary route | Editorial direction |
| --- | --- | --- |
| Where can I discuss a building in Cumilla? | / and /contact-us | Identify the practice and offer the verified local office and direct channels. |
| What does structural design in Bangladesh involve? | /services/structural-design | Explain concrete and steel design and ask about spans and intended use. Avoid implying national coverage. |
| Can someone plan my building in Cumilla? | /services/architectural-design | Discuss layouts, elevations and the site brief. |
| What should I prepare for soil investigation? | /services/soil-investigation | Explain boreholes, soil testing and site access. |
| Who can help with building plan approval? | /services/plan-approval | Distinguish application assistance from the authority's decision. Avoid guarantees. |
| Who coordinates contractors during construction? | /services/construction-management | Cover supervision, quality checks and schedules. |
| What does MEP design cover? | /services/mep-design | Spell out mechanical, electrical and plumbing systems and ask about equipment. |
| Is a project built or proposed? | /project and /project/kamal-palace | Preserve stage and location in visible text. Keep Kamal Palace proposed. |

Use About, Team and Advisor for identity and roles. Use Why us for process and Blog for educational questions. Link to relevant services in context. Avoid duplicate city landing pages, unsupported credentials and repeated keyword lists.

## Editing and validation

- Follow the [administrator guide](ADMIN_GUIDE.md) and [approved inventory](CONTENT_INVENTORY.md). Site settings supply the homepage overrides and business identity. Each service, project, advisor and article accepts an SEO title and meta description. Use distinct, short summaries supported by visible text. Leave overrides blank to use the automatic fallback. Static index summaries live in core/seo.py.
- Keep one visible H1. Use H2 for sections and H3 for entries within a section. Give informative images concise, view-specific alternative text. Omit sales claims and keywords unrelated to the view.
- Keep the business name, address, primary phone and email consistent between Site settings, the visible contact page, JSON-LD and any owner-managed business profile. The approved WhatsApp and additional numbers remain on Contact. Verify changes with the owner. No coordinates, hours, ratings or service radius are inferred.
- Inspect LocalBusiness on Home, About and Contact and BreadcrumbList on interior pages. Test the JSON after any editorial change. Never expose inquiry data or unapproved client fields. Open Graph and Twitter cards use the local 1200 × 630 brand JPEG or the first public project image. Regenerate the brand card with `node tests/share.mjs` after approved identity changes.
- Preserve the [existing paths](URL_MAPPING.md). Slash variants of known non-root legacy pages redirect with 301. The original proposal path follows its seeded project if its slug changes. Keep other slugs stable. Document and test an explicit one-hop mapping before renaming a published page. Unrelated or withdrawn details must return 404.
- The XML sitemap lists the canonical entry pages and public details only. Drafts, future items, hidden parents, private routes and filters are omitted. Unfiltered list pages beyond page one have their own numbered canonicals and links. Search, filters and prefilled forms carry noindex. Never put personal data in URL parameters.

## Performance and verification

Run `npm.cmd run build` before `python manage.py collectstatic --noinput` using the release settings. Production WhiteNoise serves compressed, content-hashed CSS and JS with immutable caching. Keep local variable fonts and avoid adding remote widgets. The optional GSAP bundle loads near relevant desktop sections. Only the first hero image is requested on initial display. Gallery previews use small WebP files on narrow screens and retain full-size image links. For admin uploads prepare appropriately compressed derivatives before uploading. Uploaded media uses its own dimensions and file URL without automatic transcoding.

Run `python manage.py test core.test_seo` and the [full suite](BACKEND.md). Confirm that every sitemap destination returns 200, self-canonicalizes and has a distinct title and description. Check social images and JSON-LD. Validate query counts on populated project lists and details. Retest on a local seeded database with DEBUG off, hashed static assets, no real submissions and a temporary loopback origin for the public indexing check.

Use Lighthouse 13.8.0 with Chrome, default mobile simulation and the performance, accessibility, best-practices and seo categories. Audit /, /services/structural-design and /project/kamal-palace. Save reports outside Git in .qa. Compare transferred bytes, largest contentful paint, layout shift and blocking time as well as scores. See [measured results](QA_REPORT.md). Repeat after deployment only with authorization. Field experience depends on network, infrastructure and device conditions.