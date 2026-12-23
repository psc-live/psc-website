# PSC Website 2.0 — Foundation

This branch contains the first implementation foundation for the approved PSC Website 2.0 blueprint.

## Scope of Phase 1

- Establish shared design tokens for PSC navy, cyan, typography, spacing, radii, shadows and content widths.
- Add accessible base styles, including visible keyboard focus, a skip-link utility and reduced-motion support.
- Add reusable, PSC-prefixed layout and component primitives.
- Add responsive grid and spacing rules.

## Stylesheet loading order

When the homepage is migrated in a later phase, load stylesheets in this order:

1. `assets/css/tokens.css`
2. `assets/css/base.css`
3. `assets/css/components.css`
4. `assets/css/responsive.css`

## Implementation safeguards

- Existing homepage and resource pages are intentionally unchanged in this phase.
- No existing content, assets, links or deployment configuration are removed.
- The new styles use the `psc-` class namespace to reduce collision risk with the current website.
- The site remains compatible with static GitHub Pages hosting.
- AI Science Assistant is outside the scope of this website upgrade.

## Next phase

Phase 2 will apply the foundation to the homepage and implement the approved homepage information architecture.
