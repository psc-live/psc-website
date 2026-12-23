# PSC Website 2.0 — Implementation Notes

## Project scope

This branch implements the approved PSC Website 2.0 blueprint for the main PSC website. The AI Science Assistant is explicitly outside this upgrade.

## Completed implementation

### Phase 1 — Foundation
- Shared design tokens for PSC navy, cyan, typography, spacing, radii, shadows and content widths.
- Accessible base styles, visible keyboard focus, skip-link utility and reduced-motion support.
- Reusable layout and component primitives.
- Responsive grid and spacing rules.

### Phase 2 — Homepage
- Updated primary navigation and hero calls to action.
- Added the four PSC ecosystem pillars: Learn, Experiment, Discover and Connect.
- Added prominent PSC Virtual Laboratory and Scientific Tools Directory feature sections.
- Added Research & Innovation and Science for Everyone sections.
- Preserved the existing courses, video series, practice resource, About, Founder, leadership and Contact content.
- Added canonical metadata and Organization/WebSite structured data.

### Phase 3 — Inner pages
- Added Learn, Research & Innovation, Science for Everyone, About and Contact pages.
- Migrated all five open courses, fifteen video series and the Physics Practice Set link to the Learn page.
- Preserved the existing mission, vision, founder and leadership content.
- Preserved the existing contact email, enquiry form and social links.
- Added consistent page navigation, footers, page titles, descriptions and canonical URLs.

### Phase 4 — SEO and accessibility foundations
- Added page-specific Open Graph and Twitter metadata.
- Added WebPage structured data to inner pages.
- Updated sitemap.xml to include the new pages.
- Added skip-to-content links and semantic main landmarks across all seven HTML pages, including the Physics Practice Set page.
- Confirmed one H1 per HTML page, no duplicate IDs and no missing in-page anchor targets.
- Confirmed all image elements have alt attributes.
- Adjusted the cyan text/link token to meet WCAG AA contrast on light surfaces and strengthened keyboard-focus visibility.
- Added lazy loading and asynchronous decoding to profile images.
- Extracted both homepage inline CSS blocks into `assets/css/home.css` and `assets/css/home-overrides.css`, preserving their original cascade positions. This reduces homepage HTML from about 64.5 KB to 40.9 KB (roughly 36.6%) and lets browsers cache the stylesheets independently.

## Stylesheet loading order

1. `assets/css/tokens.css`
2. `assets/css/base.css`
3. `assets/css/components.css`
4. `assets/css/responsive.css`
5. `assets/css/pages.css`

## Implementation safeguards

- Existing homepage and resource content has been retained.
- Existing favicon, logo, founder and leadership assets remain in place.
- The website remains compatible with static GitHub Pages hosting.
- No backend, framework or third-party runtime dependency was introduced.
- The working branch is `psc-website-2.0-phase-1`; the default `main` branch has not been changed.

## Remaining final QA

A GitHub Actions validation workflow now checks all seven HTML pages for one H1, one main landmark, skip navigation, duplicate IDs, image alt attributes, broken local files and missing in-page anchors. The workflow passed on the current implementation. A live rendered browser review, real-device testing and Lighthouse/PageSpeed measurement have not yet been performed on this branch. The existing large PDF and social preview image have not yet been recompressed. Complete these checks before merging to the production branch.
