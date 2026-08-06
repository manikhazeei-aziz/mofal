---
name: The Kiln's Eye
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: SSG with Interactive Islands (Astro + Vanilla JS)
scope: The Kiln's Eye pottery showcase website
status: final
created: 2026-08-02
updated: 2026-08-02
binds: []
sources: [prd-mofal-2026-08-02/prd.md, ux-mofal-2026-08-02/DESIGN.md, ux-mofal-2026-08-02/EXPERIENCE.md]
companions: []
---

# Architecture Spine — The Kiln's Eye

## Design Paradigm

**SSG with Interactive Islands (Astro + Vanilla JS)**
A lean payload paradigm delivering a static, fast-loading shell for content while preserving the ability to embed rich, self-contained interactive experiences. The backend is entirely static data stored in version control, bypassing database lookups and rendering overhead. The frontend limits JavaScript strictly to isolated animation and interaction logic, avoiding a heavy application runtime.

## Invariants & Rules

```mermaid
graph TD
    A[Astro Pages / Routing] --> B[Astro Components]
    A --> C[Decap CMS Content Collections]
    B --> D[Vanilla JS / Svelte Interactive Islands]
    B --> E[Global CSS Tokens]
    D --> E
    D --> F[Cloudinary Media CDN]
    C --> F
```

### AD-1 — Astro + Vanilla JS for the Frontend
- **Binds:** Frontend architecture, all UI components.
- **Prevents:** Heavy runtime JS frameworks (React) and unnecessary SPA routing overhead.
- **Rule:** Use Astro for routing and static content (Kiln Log). Use Vanilla JS (with GSAP if needed) for isolated interactive widgets (Dilation, Unfiring). If widget state becomes unmanageable, use Svelte for that specific island only. [ADOPTED]

### AD-2 — Decap CMS for Content Authoring
- **Binds:** Data management and authoring pipeline.
- **Prevents:** The developer becoming a bottleneck for content updates; vendor lock-in of a headless cloud CMS.
- **Rule:** Content must be managed via Decap CMS, writing structured Markdown/JSON directly to the Git repository. The CMS schema must model `stage_media` as a repeatable array field, not flat numbered fields. [ADOPTED]

### AD-3 — Cloudinary for Media Delivery
- **Binds:** Media pipeline.
- **Prevents:** Git LFS bloat, poor crossfade performance, and disjointed authoring workflows.
- **Rule:** Use Cloudinary via Decap CMS native integration. Media URLs in the CMS point to Cloudinary. The Unfiring player must explicitly preload the current piece's `stage_media` images on page load to ensure pop-free crossfading, but must avoid eager sitewide preloading across grid views. [ADOPTED]

### AD-4 — Snipcart for the Commerce Boundary (Phase 2)
- **Binds:** Phase 2 e-commerce architecture.
- **Prevents:** Duplicating the product catalog into a third-party backend (e.g., Shopify) and breaking the single-source-of-truth static data model.
- **Rule:** E-commerce integration must read strictly from the existing static Piece schema via HTML `data-item-*` attributes conditionally rendered by Astro. No backend sync or secondary catalog is permitted. [ADOPTED]

### AD-5 — Global CSS Tokens + Astro Scoped CSS
- **Binds:** Styling architecture.
- **Prevents:** Tailwind build-step bloat and global CSS specificity conflicts.
- **Rule:** Define a single global `tokens.css` using CSS custom properties that map 1:1 with `DESIGN.md` (e.g., `--color-soot`, `--ease-dilation`). Components must use Astro native scoped `<style>` blocks to consume these tokens. Interactive JS widgets must read these same CSS variables instead of hardcoding magic numbers. [ADOPTED]

### AD-6 — Deploy to Netlify
- **Binds:** Hosting and environment.
- **Prevents:** Needlessly maintaining custom OAuth sidecars for CMS auth.
- **Rule:** Use Netlify to leverage its native Identity/Git Gateway for Decap CMS, maintaining a fully serverless, zero-backend operational envelope. [ADOPTED]

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Naming (entities, files, interfaces, events) | Astro components use PascalCase (e.g., `KilnLog.astro`). Vanilla JS modules use camelCase. CSS Custom Properties match DESIGN.md exactly. |
| Data & formats (ids, dates, error shapes, envelopes) | Firings use strict chronological string IDs; Dates use ISO 8601; `status` values must strictly adhere to PRD (`"available"`, `"sold"`, `"lost"`, `"archive"`). |
| Media Loading | Explicit `<link rel="preload">` tags or JS `Image` objects used for the current page's `stage_media`. Lazy loading (`loading="lazy"`) for all grid images. |
| Motion & Animation | All interactive surfaces (Dilation, Unfiring, crossfades) must explicitly check `prefers-reduced-motion` and snap immediately to their final state if enabled, bypassing all animations and simulated physical resistance. |

## Stack

| Name | Version |
| --- | --- |
| Astro | ^4.0 |
| Decap CMS | ^3.0 |
| GSAP (Optional) | ^3.12 |
| Snipcart (Phase 2) | v3.0 |

## Structural Seed

```text
/
  public/
    admin/
      config.yml       # Decap CMS configuration (defining the repeatable stage_media)
      index.html       # Decap CMS entry
  src/
    components/        # Astro components (KilnLog, PieceCard)
      widgets/         # Vanilla JS / Svelte interactive islands (UnfiringScrubber)
    content/           # Decap CMS managed Markdown/JSON collections
      firings/
      pieces/
    pages/             # Astro file-based routing
    styles/
      tokens.css       # Global design tokens mapping to DESIGN.md
```

## Deferred

| Decision | Reason |
| --- | --- |
| E-commerce Cart Implementation Details | Snipcart boundary is defined (AD-4), but specific cart styling and tax/shipping logic is deferred until Phase 2 initiation. |
