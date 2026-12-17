# NirmanEdge design system

The owner selected A's cinematic presentation with C's interactive blueprint on 16 December 2026. This supersedes the earlier C-only choice. The [design comparison](DESIGN_CONCEPTS.md) remains available for reference.

## Reading order

Open with an architectural study, the company identity and a direct route to services. Continue through the practice statement, service index and drawing, the proposal, the four principles, the people, the advisor, the client reasons and the guides. Give each interior page a specific heading and a clear route to the next decision. Keep the proposal status next to its name. The [content inventory](CONTENT_INVENTORY.md) governs publication.

## Visual language

Treat each page as a spread with a clear reading order. Colour and geometry come from the company logo: sky blue and near-black ink on white. One typeface carries the site, wider in headings and normal in text. Reserve the dark field for services, the proposal and the principles. The cover pairs a picture with a fine drawing. Every later section is led by one or the other, and large blocks of solid blue are not used. The [review](DESIGN_REVIEW.md) explains how the interior layouts differ.

| Element | Specification |
| --- | --- |
| Paper, ink and dark field | #FFFFFF, #00061E and #071127 |
| Signal and contrast | #28AAE1 for marks and controls with dark text, #0A6A99 for text on light ground, #8FD6F6 on navy |
| Type | Local Archivo variable, 112 percent width for headings. Ubuntu Bold appears in the logo only. Retain Bengali system fallbacks and avoid forcing Latin tracking onto Bangla. |
| Measure | Body 1–1.25 rem. Cover 3.2–6.6 rem on desktop and 1.85–5 rem on smaller screens. The owner asked for small type below the cover: page titles to 2.85 rem, section headings to 2 rem, item headings 1–1.125 rem and text 0.875–1.0625 rem. Keep the summary around 36 characters per line. |
| Grid | 5.55vw gutters expanding beyond 1664 px of content, section padding 3.5–8 rem and gaps 1.5–6 rem |
| Feedback | 180 ms controls, manual 650 ms crossfade after decoding and one 1.52 s proposal reveal |

Build assets/main.css as a single stylesheet. Foundation holds global defaults, cover handles the opening composition, editorial contains the interior layouts and brand sets the identity and cover. sections, loaded last, holds everything below the cover. Keep contact and navigation actions recognisable with text and visible focus. Never convey status through colour alone.

## Cover

The desktop drawing and rendering share a 2:1 artboard. Keep the silhouette registered when cropping. Below 901 px, stack the copy and the image with controls in reach. The comparison starts at 54 percent of its track on Cantilever. Keep its native range, SVG and divider aligned. Arrow keys adjust it, Escape returns focus to the disclosure, and without script the rendering remains visible. The other studies retain their original imagery. assets/studies.js inserts secondary image templates on request and preserves the current study during loading. Changing the lead slide in admin takes precedence over the default pairing.

## Responsive components

- In templates/parts, brand, intro, image, study, project, articles, index and drawing components accept view context. Page templates inherit base.html. The two error pages use a smaller shell without data or script dependencies.
- A compact navigation disclosure replaces the horizontal links at 900 px. Escape restores focus. Without scripts a native disclosure provides the links. Main content comes before the repeated contact invitation and footer.
- At 900 px most split sections stack. Gallery, editorial and project columns stack by 640 px. Preserve proposal image proportions. Use responsive WebP widths of 560 for phone gallery previews, 640, 1024 and source width. See [asset register](ASSET_INVENTORY.md).
- The service sheet links each cell to its service and filters by need. All ten cells show without JavaScript. The figures come from assets/figures.py, which writes templates/parts/figures. A service added in the administration uses the structural frame. Keep filtering independent of the SVG. All drawing markers support Enter and Space. Illustrations must never be presented as project drawings.
- The native image dialog supports Escape, previous and next buttons and arrow keys. With no script, ordinary image links open full-size views. Respect reduced motion throughout.
- Keep visible form labels and linked errors. A successful submission redirects to an acknowledgement. A requested consultation date awaits confirmation. Keep personal data out of success messages. Keep phone and email links available independently.

## Motion

The logo has four pieces and the practice names four principles. Each principle shows the logo with one more piece, in CSS alone. Highlighted lines in a service figure redraw on hover. The closing drawing uses a CSS scroll timeline and appears complete where that is unsupported or motion is reduced.

The featured Kamal Palace corner view uses a decorative perspective trace aligned to the 640 × 800 derivative of p5. The lines describe visible edges only. Keep the proposed label. An uploaded replacement or different cover automatically omits this overlay. The separate four-storey services model is illustrative.

Keep the image in normal flow. Trace construction guides, frame, glazing and balconies, then wipe away the drawing. Keyboard focus completes the reveal immediately. Use the existing native scroll position with no pinning. The process connector follows reading progress and the study image moves within a clipped frame by at most two percent in each direction.

The build emits main.js and motion.js. The latter includes GSAP and ScrollTrigger and loads near eligible sections on desktops over 900 CSS pixels. Reduced motion, reported data saving and mobile layouts skip that download on initial load. CSS keeps headings readable during entry. Native service disclosures and gallery links work independently of scripts. Use tests/motion.mjs with the local Django server and inspect the ignored .qa/motion captures after changing artwork or timing.

## Implementation boundaries

The [Django backend](BACKEND.md) supplies filtered, ordered querysets and prefetched media. Content modules provide initial seed records only. Keep team records grouped by discipline. Supply gallery and article images with dimensions, alt text, captions and three responsive URLs. Preserve public slugs. Keep draft visibility and direct access tests in the suite.

Run the [local verification commands](../README.md) after changes and record visual checks in the [QA report](QA_REPORT.md). Target WCAG 2.2 AA and include physical keyboard, zoom, screen reader and real-device checks before release.