# Three design studies | 16 December 2026

**The final frontend combines A and C.** The earlier C-only choice was superseded by the combined brief. A and B remain available for comparison. All three are local previews. Use the Django development server from the [setup guide](../README.md). Each preview needs debug mode and a loopback client. Production returns 404. The combined frontend now occupies the homepage.

| Preview | First impression | Try this | Trade-off |
| --- | --- | --- | --- |
| [A / Cinematic architecture](http://127.0.0.1:8000/concept-a/) | A blue-hour exterior, Manrope and italic serif type | Switch between dusk and concrete, then open a service beside the façade study | Needs licensed photography with quiet areas for text at both crops |
| [B / Minimalist Swiss engineering](http://127.0.0.1:8000/concept-b/) | A monochrome masthead, narrow annotation column and numbered sections | Follow the project index and reorder the service list alphabetically | The hierarchy depends on concise headings and consistent naming |
| [C / Interactive blueprint](http://127.0.0.1:8000/concept-c/) | A gridded drawing sheet with Space Grotesk and monospaced notes | Select roof, glazing or floor slab. Reveal the material view and return to the drawing | The illustrative model requires a separate technical review before any project-specific use |

## Research and decisions

- The [Foster + Partners agency study](https://ketchupdigital.com/portfolio/foster-plus-partners/) describes building layouts around an image library. The first-party browser request encountered verification. A tests how much of an image survives portrait cropping.
- [Zaha Hadid Architects](https://www.zha.com/) uses a brief opening statement. The text was accessible through web research while the direct browser encountered verification. Give the short headline room and separate navigation from the introduction.
- [Arup](https://www.arup.com/) distinguishes markets, services and projects. [AECOM](https://aecom.com/) puts work and expertise in a wider corporate hierarchy. Give a prospective client direct access to services and project evidence without a corporate megamenu.
- [BIG](https://big.dk/) organizes a large archive by discipline. For one documented proposal, B puts the project first and reserves sorting for the longer service list.
- [Snøhetta](https://www.snohetta.com/) gives people, process and projects separate routes. Let visitors reach the team without opening a case study. Its [award review](https://websitedesignawards.com/site/snohetta) also highlights restrained typography.
- [FGM Architects](https://www.fgmarchitects.com/), recognized in the [WebAward architecture archive](https://www.webaward.org/category/Architecture/best-architecture-websites.html), separates expertise, projects and contact. Each prototype keeps the path from services to contact short. The Awwwards category request timed out.

## Editorial boundaries

Use the [inventory](CONTENT_INVENTORY.md) and [open issues](CONTENT_ISSUES.md) for review. The name and city come from the brief. Services, names, roles, contact details and the proposed project are curated from the audited website. Headlines, explanations and the rationale for choosing the practice are draft copy. The external project link opens the existing page and the contact action opens an email draft.

The abstract N mark, illustrated building and generated studies are temporary. They depict no verified company project. No customer record, staff likeness, award, credential or business statistic was added. See the [asset register](ASSET_INVENTORY.md). Do not deploy these design studies as approved content.

## Repeat the comparison

Run `node tests/concepts.mjs` with Chrome installed and Django listening on port 8000. Local evidence is ignored by Git. For each letter a, b and c, see `.qa/<letter>-1440.png`, `.qa/<letter>-390.png` and the matching `-full.png` files. The additional C captures ending in `-built.png` show the material view.