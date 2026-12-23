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
- Extracted both homepage inline CSS blocks into `assets/css/home.css` and `assets/css/home-overrides.css`, preserving their original cascade positions. The homepage HTML is now about 40.9 KB (roughly 36.6% smaller than the 64.5 KB source snapshot), and the stylesheets can be cached independently.
- Extracted the Physics Practice Set page's 13.8 KB inline stylesheet into `resources/physics-practice-set/practice-set.css`. Its HTML dropped from about 18.2 KB to 4.4 KB (roughly 75.7% smaller), and its styles can now be cached independently.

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

## Stylesheet loading order

The homepage intentionally loads its extracted legacy and override styles around the shared foundation in this order:
1. `assets/css/home.css` — extracted original homepage presentation rules.
2. `assets/css/tokens.css`
3. `assets/css/base.css`
4. `assets/css/components.css`
5. `assets/css/responsive.css`
6. `assets/css/pages.css`
7. `assets/css/home-overrides.css` — homepage-specific 2.0 layout overrides.

## Automated quality checks

- `.github/workflows/site-validation.yml` checks all seven HTML pages for one H1, one main landmark, skip navigation, duplicate IDs, image alt attributes, broken local references and missing in-page anchors.
- `.github/workflows/lighthouse-audit.yml` runs Lighthouse against the pull-request source served locally in GitHub Actions, across all seven HTML pages in both mobile and desktop modes (14 audits per run). It audits Performance, Accessibility, Best Practices and SEO, then uploads the HTML and JSON reports as a workflow artifact for 14 days.
- Lighthouse scores are not hard-coded as pass/fail thresholds yet. The first report should establish a measured baseline before targets are selected.

## Implementation safeguards

- Existing homepage and resource content has been retained.
- Existing favicon, logo, founder and leadership assets remain in place.
- The website remains compatible with static GitHub Pages hosting.
- No backend or frontend framework was introduced.
- The working branch is `psc-website-2.0-phase-1`; the default `main` branch has not been changed.

## Remaining final QA

- Review the first mobile and desktop Lighthouse reports and address material findings.
- Perform rendered visual review and real-device checks for desktop, tablet and mobile layouts. Source-level checks do not replace visual testing.
- Review and, if quality can be preserved, optimise the existing large PDF and social preview image.
- Keep the pull request unmerged until the final QA review and explicit production approval.
