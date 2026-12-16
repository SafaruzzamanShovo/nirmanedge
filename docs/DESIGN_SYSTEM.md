# NirmanEdge design system

The owner selected A's cinematic presentation with C's interactive blueprint on 16 December 2026. This supersedes the earlier C-only choice. The [design comparison](DESIGN_CONCEPTS.md) remains available for reference.

## Reading order

Open with an architectural study, the company identity and a direct route to services. Move from the scope of the practice to the service index and drawing, the proposal and editorial guides. Give each interior page a specific heading and a clear route to the next decision. Keep the proposal status next to its name. The [content inventory](CONTENT_INVENTORY.md) governs publication.

## Tokens

| Element | Specification |
| --- | --- |
| Paper and ink | #F8F8F4 background with #102439 text |
| Drawing field | #081B30, 36 px grid, white headings, #79F8E8 notes |
| Warm accent | #FF8946 for short rules and emphasis, dark ink on filled controls |
| Typography | Locally hosted Manrope for editorial text, Space Grotesk for annotations, Georgia italic for emphasis |
| Scale | Body 1–1.25 rem, display 2.25–5.45 rem, cover up to 10.4 rem. Fluid clamp rules in assets/main.css |
| Rhythm | 4 px increments for small details. Section spacing 3.5–8 rem. Grid gaps 1.5–6 rem. 5vw outer gutter with 1512 px maximum content width |
| Movement | 180 ms feedback, 460 ms heading entrance, 650 ms manual cover fade and one 1.52 s proposal reveal. No autoplay carousel |

Use orange on dark fields and dark text on paper. Never rely on colour alone to convey a selection. Keep the overlay behind cover text. Check new crops on narrow screens and light slides. Test keyboard focus using both the blue outline and white surround.

## Responsive components

- In templates/parts, brand, intro, image, study, project, articles, index and drawing components accept view context. Page templates inherit base.html. The two error pages use a smaller shell without data or script dependencies.
- A compact navigation disclosure replaces the horizontal links at 900 px. Escape restores focus. Without scripts the links remain visible. Main content comes before the repeated contact invitation and footer.
- At 900 px most split sections stack. Gallery, editorial and project columns stack by 640 px. Preserve proposal image proportions. Use responsive WebP widths of 640, 1024 and source width. See [asset register](ASSET_INVENTORY.md).
- Filter service rows by design, review or site. Native disclosure elements retain detail links without JavaScript. Keep filtering independent of the SVG. All drawing markers support Enter and Space. Illustrations must never be presented as project drawings.
- The native image dialog supports Escape, previous and next buttons and arrow keys. With no script, ordinary image links open full-size views. Respect reduced motion throughout.
- Keep visible form labels and linked errors. A successful submission redirects to an acknowledgement. A requested consultation date awaits confirmation. Keep personal data out of success messages. Keep phone and email links available independently.

## Motion

The featured Kamal Palace corner view uses a decorative perspective trace aligned to the 640 ? 800 derivative of p5. The lines describe visible edges only. Keep the proposed label. An uploaded replacement or different cover automatically omits this overlay. The separate four-storey services model is illustrative.

Keep the image in normal flow. Trace construction guides, frame, glazing and balconies, then wipe away the drawing. Keyboard focus completes the reveal immediately. Use the existing native scroll position with no pinning. The process connector follows reading progress and the study image moves within a clipped frame by at most two percent in each direction.

The build emits main.js and motion.js. The latter includes GSAP and ScrollTrigger and loads near eligible sections on desktops over 900 CSS pixels. Reduced motion, reported data saving and mobile layouts skip that download on initial load. CSS keeps headings readable during entry. Native service disclosures and gallery links work independently of scripts. Use tests/motion.mjs with the local Django server and inspect the ignored .qa/motion captures after changing artwork or timing.

## Implementation boundaries

The [Django backend](BACKEND.md) supplies filtered, ordered querysets and prefetched media. Content modules provide initial seed records only. Keep team records grouped by discipline. Supply gallery and article images with dimensions, alt text, captions and three responsive URLs. Preserve public slugs. Keep draft visibility and direct access tests in the suite.

Run the [local verification commands](../README.md) after changes and record visual checks in the [QA report](QA_REPORT.md). Target WCAG 2.2 AA and include physical keyboard, zoom, screen reader and real-device checks before release.