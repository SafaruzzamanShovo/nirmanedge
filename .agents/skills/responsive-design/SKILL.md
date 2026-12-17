---
name: responsive-design
description: Adapt NirmanEdge navigation, project media, tables and forms across viewport sizes, zoom and input modes.
---

# Responsive Design

1. Start at 320 CSS px with a single reading order. Expand until text, image detail and actions fit comfortably before introducing columns. Record the content constraint behind each breakpoint.
2. Allow long company names and URLs to wrap. Let grid children shrink. Use intrinsic media dimensions and responsive sources. Keep essential drawing labels inside the frame.
3. Give genuinely two-dimensional tables a named, keyboard-scrollable region. Never hide page overflow to mask clipping. Keep form errors near controls and the submit action reachable with an on-screen keyboard.
4. Test widths from docs/DESIGN_SYSTEM.md and immediately around each breakpoint. Check landscape, 200% text and 400% zoom at 1280 px. Reject document-wide horizontal scroll, hidden focus and hover-only actions.

5. Inspect the narrowest desktop header with fonts loaded. Check individual link line boxes for mid-word breaks and collisions even when document width is stable. Test the adjacent mobile menu with and without JavaScript.
