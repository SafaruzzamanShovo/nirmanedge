# Design review | 16 December 2026

## Direction

The earlier cinematic treatment gave the site atmosphere but the opening scene competed with the practice name. Repeated dark sections and similar introductions made it hard to tell whether the next section was evidence, an explanation or a way to get in touch. One proposed project needs careful attribution. An expansive portfolio grid would exaggerate the size of the published record.

The redesign connects a paper-coloured architectural study to the actual disciplines and keeps commissioned work in a separate, clearly captioned section. A reader can move from a question to a relevant service, see the proposal or contact the office without waiting for animation.

## Reference study

The separation of people, process and projects at [Snøhetta](https://www.snohetta.com/) and the service and project taxonomy at [Arup](https://www.arup.com/) informed the navigation. [BIG](https://big.dk/), [SOM](https://www.som.com/), [ZHA](https://www.zha.com/), [OMA](https://www.oma.com/projects) and [Heatherwick Studio](https://heatherwick.com/projects/buildings/) informed the choice to foreground project identity and category. [AECOM](https://aecom.com/) and [Turner & Townsend](https://www.turnerandtownsend.com/) provided a comparison for organising consultancy services.

Additional references included [Pentagram](https://www.pentagram.com/), [Related](https://www.related.com/), [Vitsœ](https://www.vitsoe.com/gb) and [Hermès](https://www.hermes.com/us/en/) for image hierarchy and restrained product presentation. The [Awwwards architecture collection](https://www.awwwards.com/websites/architecture/), [CSS Design Awards](https://www.cssdesignawards.com/) and [SiteInspire](https://www.siteinspire.com/) informed the range of formats considered.

Research was limited to accessible page content and search excerpts for restricted sites. Direct access to Foster + Partners failed. External motion, breakpoints and performance were not independently validated. Artwork, code and layouts were developed locally.

## Page decisions

| Area | Critique and response |
| --- | --- |
| Home | The first screen needed to say what the practice does. Use a light, off-centre rendering, a short service summary and two direct routes. Let the reader switch to a tracing and change studies manually. |
| About and Approach | Repeating the same introductory pattern obscured the difference between identity and method. Pair practice text with the courtyard and give the process its own numbered sequence. Unpublished values stay hidden. |
| Services and ten details | Long lists made comparisons difficult. Combine filters with native disclosures. Match each subject to a distinct schematic, keeping technical claims within published material. |
| Portfolio and case study | Give the single proposal space and keep filters secondary. Separate year, location and status from prose. Preserve the proportions of the five views and allow full-size keyboard browsing. |
| Team and advisor | Empty portrait space implied broken media. Add initials and a department index. Defer missing credentials and portraits until approved. |
| Contact | Separate an enquiry from a scheduling request with direct links and visible guidance. Keep the office contact details available throughout. |
| Journal and articles | Replace repetitive calls to action with a reading sequence, editorial list and section navigation. |
| Empty states and errors | Offer a clear way back to relevant content. Keep error rendering independent of database content. |
| Administration | Distinguish draft and future updates in the dashboard while retaining existing role checks. |

## Iteration

1. Captured the original sitemap pages at 1440 and 390 px under .qa/before.
2. Compared the new opening, interior compositions and mobile treatment in .qa/round2.
3. Reviewed .qa/critique for caption contrast, heading wraps, crowded controls and contact reading order. Revised the layouts and separated secondary image decoding from navigation.
4. Added a 901 px header regression check. Simplified the model glazing after measuring the first interaction and added smaller phone previews after the project missed the LCP goal.
5. Captured final pages in .qa/after. See the [QA record](QA_REPORT.md) for scope and limitations. Screenshots and local audit files are ignored by Git.