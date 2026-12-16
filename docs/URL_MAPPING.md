# Existing URL map

16 December 2026. All seven distinct public HTML destinations returned HTTP 200. Both project detail links resolved to the same URL. No other internal page links were found in those documents. This covers linked pages, not unlinked routes or historical URLs.

| ID | Existing page and title | Visitor question | Proposed retained path |
| --- | --- | --- | --- |
| home | [NirmanEdge - Home](https://nirmanedge.bd/) | Who is NirmanEdge? | `/` |
| about | [NirmanEdge - About Us](https://nirmanedge.bd/about) | Who advises and works with the firm? | `/about` |
| services | [NirmanEdge - Services](https://nirmanedge.bd/services) | What can I commission? | `/services` |
| projects | [NirmanEdge - Projects](https://nirmanedge.bd/project) | Which projects are documented? | `/project` |
| why | [NirmanEdge - Why Us](https://nirmanedge.bd/why-us) | What evidence supports the claims? | `/why-us` |
| contact | [NirmanEdge - Contact Us](https://nirmanedge.bd/contact-us) | How can I reach the office? | `/contact-us` |
| kamal | [NirmanEdge - Projects](https://nirmanedge.bd/project/kamal-palace) | What was proposed for Kamal Palace? | `/project/kamal-palace` |

## Migration decisions

- Preserve existing paths where equivalent, approved content exists. All seven listed paths now have named Django routes. No redirects, canonical changes or routing changes were applied.
- The home and project index cards link to Kamal Palace. Label the proposal on both cards and on the detail page. Give the detail page a distinct title such as **Kamal Palace (proposed) | NirmanEdge**. Keep its URL separate from the index.
- The common navigation leads back to Projects and Contact from the detail page. Services has no verified relationship to the proposal. Provide a direct route from services to contact until that relationship is documented.
- Hold Why Us for evidence. If it is consolidated later, map it only to a genuinely equivalent approved section. Avoid redirecting unrelated retired pages to Home.
- Contact links include email and WhatsApp. See the [contact inventory](CONTENT_INVENTORY.md#contact). These are external actions, outside internal redirect handling.
- Before release reconcile the owner URL export, canonical host and slash policy. Check retained URLs, unique titles, canonical references, sitemap eligibility and any approved one-hop redirects in staging.


## Implemented paths

The combined site preserves all seven observed paths without trailing slashes. New routes include /services/<slug>, /team, /advisor, /blog and /blog/<slug>. Service slugs come from the ten owner-specified titles. Unknown details return 404. Concept routes are registered only in debug development settings and require a loopback request. Production does not resolve them. Why Us explains available services without repeating unsupported performance claims.


## Backend additions

The original seven paths remain in place. POST /contact-us stores a general enquiry. GET or POST /contact-us/consultation displays or submits a consultation request. Both redirect back after success. Project and blog query parameters are documented in [backend operations](BACKEND.md).

## Search release

All seven canonical paths are retained. GET and HEAD slash variants of the six non-root audited paths now redirect permanently in one hop. Both forms of the Kamal Palace legacy address follow a renamed published seed entry. Unpublished proposals return 404. See the [SEO guide](SEO_GUIDE.md).
