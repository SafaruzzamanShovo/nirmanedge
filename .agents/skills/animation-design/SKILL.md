---
name: animation-design
description: Specify or refine NirmanEdge interface motion, transitions and reduced-motion behavior.
---

# Animation Design

1. Identify the state change motion explains. For a navigation disclosure, update expanded state and focus behavior independently of the visual transition.
2. Start with visible content and stable layout. Add optional opacity or small transform transitions using docs/DESIGN_SYSTEM.md. Avoid scroll hijacking, autoplay loops, layout animation and delayed access to the main heading.
3. Under prefers-reduced-motion remove travel, smooth scrolling and stagger delays. Ensure closing panels cannot retain keyboard focus or intercept clicks.
4. Test rapid reversal, keyboard activation, disabled JavaScript and both motion preferences. Inspect a performance trace for repeated layout work. Pass when the final state, focus and accessible state always agree.
