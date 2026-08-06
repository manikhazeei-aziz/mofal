---
name: The Kiln's Eye
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: SSG with Interactive Islands (Astro + Vanilla JS)
scope: The Kiln's Eye pottery showcase website
status: final
created: 2026-08-02
updated: 2026-08-06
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
    C -.->|authors URLs referencing| F
    D -->|pageview + custom events| G[Plausible Analytics]
```

### AD-1 — Astro + Vanilla JS for the Frontend
- **Binds:** Frontend architecture, all UI components.
- **Prevents:** Heavy runtime JS frameworks (React) and unnecessary SPA routing overhead.
- **Rule:** Use Astro for routing and static content (Kiln Log). Use Vanilla JS (with GSAP if needed) for isolated interactive widgets (Dilation, Unfiring). Escalate a widget from Vanilla JS to Svelte only when it crosses an objective threshold: more than 3 pieces of interdependent reactive state, or state that must be read/derived by more than one DOM subtree within the same widget (e.g., scrubber position driving both image crossfade opacity and audio gain simultaneously). Below that threshold, Vanilla JS is mandatory — this is not a per-widget judgment call. [ADOPTED]

### AD-2 — Decap CMS for Content Authoring
- **Binds:** Data management and authoring pipeline.
- **Prevents:** The developer becoming a bottleneck for content updates; vendor lock-in of a headless cloud CMS.
- **Rule:** Content must be managed via Decap CMS, writing structured Markdown/JSON directly to the Git repository. The CMS schema must model `stage_media` as a repeatable array field, not flat numbered fields. [ADOPTED]

### AD-2b — Season Derivation Is Computed, Never Authored
- **Binds:** Kiln Log archive index (PRD FR-16).
- **Prevents:** A parallel, easily-out-of-sync `season` field being hand-entered in the CMS alongside `date`.
- **Rule:** "Season" is never a CMS field. It is derived at build time in `src/lib/season.ts` from `Firing.date` using meteorological-season boundaries (Dec–Feb Winter, Mar–May Spring, Jun–Aug Summer, Sep–Nov Autumn), Northern Hemisphere mapping. The sticky year/season index (FR-16) is generated from this derived value, grouped and sorted server-side at build time — not computed per-render in the browser. [ADOPTED]

### AD-3 — Cloudinary for Media Delivery
- **Binds:** Media pipeline.
- **Prevents:** Git LFS bloat, poor crossfade performance, disjointed authoring workflows, and shipping full-resolution images to small viewports.
- **Rule:** Use Cloudinary via Decap CMS native integration. Media URLs in the CMS point to Cloudinary. The Unfiring player must explicitly preload the current piece's `stage_media` images on page load to ensure pop-free crossfading, but must avoid eager sitewide preloading across grid views. All Cloudinary URLs must use `f_auto,q_auto` automatic format/quality transforms, and grid/thumbnail images must use width-based `srcset` (Cloudinary's `w_auto` or explicit breakpoint widths) rather than serving one fixed resolution to every viewport. [ADOPTED]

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

### AD-7 — Plausible for Privacy-Respecting Analytics
- **Binds:** Instrumentation for PRD FR-20 / SM-1 / SM-2 / SM-C1.
- **Prevents:** Success metrics being permanently unmeasurable; adopting a cookie-based/consent-banner-requiring analytics stack that would contradict the site's minimal, ad-free character.
- **Rule:** Use Plausible Analytics — a single small async script, no cookies, no personal-data collection, GDPR-compliant without a consent banner. It is the one exception to "no third-party client JS beyond interactive islands" (AD-1); this exception is explicit and singular, not a precedent for adding further scripts. Plausible's custom-events API is used to fire the FR-20 events (entrance-scroll-through, post-autoplay scrubber-engagement); page-level time-on-site is Plausible's native behavior. The Content-Security-Policy (AD-9) must explicitly allowlist `plausible.io`. [ADOPTED]

### AD-8 — Build & Secrets Hygiene
- **Binds:** Netlify build configuration, local dev environment.
- **Prevents:** "Works on my machine, breaks on Netlify" build failures from unpinned tooling; Cloudinary/Plausible/Netlify Identity credentials being committed alongside static content in the same git repo Decap CMS writes to.
- **Rule:** Node version is pinned via a committed `.nvmrc` (Node 20 LTS) and mirrored in `netlify.toml`'s `[build.environment] NODE_VERSION`. All API keys, cloud names, and site IDs (Cloudinary, Plausible, Netlify Identity) are read from Netlify environment variables at build/runtime — never hardcoded in source, never committed in `.env` files tracked by git. [ADOPTED]

### AD-9 — Baseline Security Headers via Netlify
- **Binds:** All served pages.
- **Prevents:** Unrestricted third-party script/frame injection given the site embeds Cloudinary, Plausible, Netlify Identity, and (Phase 2) Snipcart.
- **Rule:** Define security headers in `netlify.toml` (`[[headers]]`), including a Content-Security-Policy that allowlists only the known third-party origins (Cloudinary CDN, `plausible.io`, Netlify Identity, and Snipcart's CDN once Phase 2 activates), plus standard hardening headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`). The exact CSP directive string is deferred to implementation (see Deferred) since it must be assembled against final asset hostnames, but the requirement to have one is not deferred. [ADOPTED]

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Naming (entities, files, interfaces, events) | Astro components use PascalCase (e.g., `KilnLog.astro`). Vanilla JS modules use camelCase. CSS Custom Properties match DESIGN.md exactly. |
| Data & formats (ids, dates, error shapes, envelopes) | Firings use strict chronological string IDs; Dates use ISO 8601; `status` values must strictly adhere to PRD (`"available"`, `"sold"`, `"lost"`, `"archive"`). |
| Media Loading | Explicit `<link rel="preload">` tags or JS `Image` objects used for the current page's `stage_media`. Lazy loading (`loading="lazy"`) for all grid images. All Cloudinary URLs use `f_auto,q_auto` and width-based `srcset` (AD-3). |
| Motion & Animation | All interactive surfaces (Dilation, Unfiring, crossfades) must explicitly check `prefers-reduced-motion` and snap immediately to their final state if enabled, bypassing all animations and simulated physical resistance. |
| JS Events | Custom DOM events dispatched by widgets use a `kiln:` namespace prefix and kebab-case (e.g., `kiln:scrubber-engaged`, `kiln:autoplay-complete`) — these are also the event names hooked into Plausible custom-event tracking (AD-7), so widget code and analytics code share one vocabulary. |
| CSS Class Naming | Scoped Astro `<style>` blocks make global class collisions structurally impossible, so no BEM/utility convention is imposed; class names inside a component are plain, descriptive, lowercase-hyphenated (e.g., `.stage-dot`, `.mute-button`). |
| Error Handling & Logging | No server-side logging exists (static site). Client-side failures (media load errors, Plausible script blocked by an ad-blocker) must fail silently to the visitor per the in-character error copy in DESIGN.md/EXPERIENCE.md — never a raw `console.error`-only failure with no user-visible state, and never a thrown exception that blocks the rest of the page from rendering. |

## Stack

| Name | Version |
| --- | --- |
| Node | 20 LTS (pinned via `.nvmrc`, AD-8) |
| Astro | ^4.0 |
| Decap CMS | ^3.0 |
| GSAP (Optional) | ^3.12 |
| Plausible Analytics | (hosted, script v2) |
| Snipcart (Phase 2) | v3.0 |

## Structural Seed

```text
/
  .nvmrc               # Pins Node 20 LTS (AD-8)
  netlify.toml         # Build env vars, Node version, security headers/CSP (AD-8, AD-9)
  public/
    admin/
      config.yml       # Decap CMS configuration (defining the repeatable stage_media,
                        # enforcing min-length-2 and callouts.note max-80-chars, FR-17/NFR-4)
      index.html       # Decap CMS entry
  src/
    components/        # Astro components (KilnLog, PieceCard)
      widgets/         # Vanilla JS / Svelte interactive islands (UnfiringScrubber)
    content/           # Decap CMS managed Markdown/JSON collections
      firings/
      pieces/
    lib/               # Shared cross-cutting logic, no UI:
      season.ts         #   date -> season derivation (AD-2b)
      returningVisitor.ts #   localStorage flag read/write (PRD FR-10)
      reducedMotion.ts  #   prefers-reduced-motion helper shared by every widget (AD-1 Motion convention)
    pages/             # Astro file-based routing
    styles/
      tokens.css       # Global design tokens mapping to DESIGN.md
```

## Testing & CI Stance

Phase 1 has no automated test suite. Given a single developer, a static build with no backend, and a UI whose correctness is largely visual/motion-based (poorly suited to unit tests), quality is gated by: Netlify Deploy Previews on every PR/branch push (manual visual QA against DESIGN.md/EXPERIENCE.md before merging to `main`), a Lighthouse CI check in the Netlify build wired to the NFR-1 budget (LCP < 2.5s, CLS < 0.1) as a hard gate, and manual verification of the FR-7a mobile scroll-scrubber on real iOS Safari + Chrome Android devices before each release (NFR-3). This is a deliberate Phase 1 scope decision, not an oversight — revisit if a second developer joins or Phase 2's cart logic introduces real business logic worth unit-testing.

## Deferred

| Decision | Reason |
| --- | --- |
| E-commerce Cart Implementation Details | Snipcart boundary is defined (AD-4), but specific cart styling and tax/shipping logic is deferred until Phase 2 initiation. |
| Exact sound-to-stage audio mapping | Which specific recording plays at which `stage_media` index is a content/creative decision (EXPERIENCE.md), not an architectural one. The requirement for audio + a mute control (FR-19) is settled; the specific mapping is not. |
| Exact CSP directive string (AD-9) | The security-headers requirement is settled; the literal `Content-Security-Policy` value must be assembled against final third-party asset hostnames (exact Cloudinary delivery subdomain, Plausible script origin, Netlify Identity origin) once those are provisioned. |
| Favicon / Open Graph asset export (DESIGN.md) | The creative direction (spy-hole motif on soot background) is settled; the actual exported crop/file is an asset-production task, not a build-blocking decision. |
| Southern-Hemisphere season mapping | AD-2b assumes Northern Hemisphere meteorological seasons. Deferred: confirm actual studio location before shipping FR-16; flip the mapping in `src/lib/season.ts` if wrong — it's a single, isolated function. |
