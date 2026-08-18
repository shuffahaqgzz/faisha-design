# ITS FAISHA™ — Responsive and Pixel-Parity Contract

## 1. Parity model

- **Source viewport:** reproduce visual hierarchy, spacing relationships, section order, imagery treatment and component density as closely as possible to the original PNG.
- **360 / 768 / 1024 / 1440:** use responsive reflow, not uniform scaling.
- **No silent redesign:** any material deviation must record source, deviation, reason, owner and approval requirement.

## 2. Required breakpoints

| Width | Grid intent | Required checks |
|---:|---|---|
| 360 | Mobile / 4-column intent | One primary focus; no horizontal scroll; full-width choice cards; safe sticky CTA; 44px targets. |
| 768 | Tablet / 8-column intent | Drawer or compact navigation; stress ID/EN wrapping; accessible overlay behavior. |
| 1024 | Small desktop / 12-column intent | Primary navigation available; sidebars only when reading order remains linear. |
| 1440 | Large desktop / 12-column intent | Preserve premium whitespace; max content width; source-view hierarchy and image focal point. |

## 3. Reflow rules

- Desktop asymmetric editorial layout may become linear stacks on mobile.
- Self-Alignment Pyramid becomes a vertical stepper on smaller screens.
- Product grids may use two columns only when price, stock and actions remain readable.
- Filters become an accessible bottom sheet on mobile.
- Account side navigation becomes a full-height drawer.
- Long result sections use summary-first progressive disclosure.
- Checkout remains single-column on mobile; total remains visible.
- Carousel is never the only way to understand required content.

## 4. Stress and accessibility

- Body text is never below 16px on mobile.
- Text must reflow at 200% without loss of content/function.
- Status cannot rely on color only.
- Focus, keyboard order, Escape, focus return and reduced-motion behavior are annotated.
- Every image has an owner for alt/decorative classification.
- No text is baked into production UI imagery.
