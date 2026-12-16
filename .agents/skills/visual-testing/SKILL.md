---
name: visual-testing
description: Capture and compare deterministic local browser views of NirmanEdge pages for responsive or visual regressions.
---

# Visual Testing

1. Confirm a local target, synthetic fixtures and the viewport matrix in docs/DESIGN_SYSTEM.md. Use an available local browser or existing automation. Keep remote services and real enquiries out of captures.
2. Fix browser version, pixel ratio, data and motion preference. Wait for fonts and image decoding. Capture normal, expanded navigation, long title, missing media, keyboard focus and invalid form states.
3. Compare like-for-like screenshots at full size. Inspect baseline alignment, crop, clipping, overlap, layout shift and focus. Reproduce differences manually before changing a baseline. Check motion separately with animations enabled.
4. Record route, state, browser, dimensions, expected and actual results and safe evidence paths in docs/QA_REPORT.md. If no app runs, mark captures pending. Never report a visual pass from source inspection.
