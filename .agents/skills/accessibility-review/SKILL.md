---
name: accessibility-review
description: Audit NirmanEdge public templates and interactions against WCAG 2.2 AA using manual and automated checks.
---

# Accessibility Review

1. Choose a full task such as opening navigation, finding a project and correcting an enquiry error. Record browser, assistive technology and viewport. Use synthetic data.
2. Traverse with Tab, Shift+Tab, Enter, Space and Escape as applicable. Verify skip link, visible focus, dismissal, return focus and absence of traps under sticky headers.
3. Inspect landmarks, heading hierarchy, names and states. Check drawing descriptions and decorative alt values. Submit invalid data and verify field association, error announcement and retained values with a screen reader where available.
4. Measure contrast, target sizes, reflow and reduced motion using docs/DESIGN_SYSTEM.md. Supplement with a local scanner if available. Log criterion, reproduction, impact, fix and retest in docs/QA_REPORT.md. Mark untested combinations explicitly.
