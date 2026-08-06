---
id: SPEC-mofal
updated: 2026-08-06
companions: 
  - ../../planning-artifacts/prds/prd-mofal-2026-08-02/prd.md
  - ../../planning-artifacts/ux-designs/ux-mofal-2026-08-02/EXPERIENCE.md
  - ../../planning-artifacts/ux-designs/ux-mofal-2026-08-02/DESIGN.md
  - ../../planning-artifacts/architecture/architecture-mofal-2026-08-02/ARCHITECTURE-SPINE.md
sources: []
---

> **Canonical contract.** This SPEC and the files in `companions:` are the complete, preservation-validated contract for what to build, test, and validate. Source documents listed in frontmatter are for traceability only — consult them only if you need narrative rationale or prose color this contract intentionally omits.

# The Kiln's Eye

## Why

A vision to realize — we want to create a pottery website that inverts standard e-commerce by making the making process itself the product. The site is structured as a chronological journal of kiln firings, presenting process, scarcity, and failure to make the craft feel emotionally real before asking the user to make a purchase.

## Capabilities

- **CAP-1**
  - **intent:** First-time users experience a cinematic entrance transitioning to the Kiln Log (FR-1, FR-2).
  - **success:** Landing on the root URL triggers a full-viewport dark mode entrance that transitions smoothly to the light mode Kiln Log upon scrolling.
- **CAP-2**
  - **intent:** Returning users skip the cinematic entrance and land on a compact Kiln Log entry point (FR-10).
  - **success:** Visitors with a prior visit flag see a low-emphasis entry point instead of the full entrance.
- **CAP-3**
  - **intent:** Users browse items grouped chronologically by Firing, viewing survivor, "sold", "archive", and "lost" pieces inline (FR-3, FR-4, FR-11, FR-18).
  - **success:** The Kiln Log displays Firings descending by date; lost pieces are desaturated and unlinked; sold pieces are marked `STATUS: SOLD` but retain color and their link; archived pieces are marked `STATUS: ARCHIVE`, otherwise rendering identically to sold (full color, still linked).
- **CAP-4**
  - **intent:** Users can toggle a "Browse by Type" view to see a flat grid of newest-first pieces excluding only lost ones (sold and archived pieces remain included), with routing to Unfiring remaining identical (FR-12, FR-13, FR-14, FR-18).
  - **success:** Toggling the view hides the chronological groupings and replaces them with a filtered list of non-lost pieces (available, sold, and archived all included); clicking a piece here opens the exact same Unfiring product page.
- **CAP-5**
  - **intent:** Users can load older firings via explicit pagination (FR-15, 5 Firings per load) and jump directly to older archives via a computed year/season index without sequential pagination (FR-16).
  - **success:** The Kiln Log shows the 5 most recent Firings on load; the user can click "Load earlier firings" to fetch 5 more at a time, or click a year/season link (season computed from `Firing.date`, Northern Hemisphere meteorological mapping) to anchor directly to older entries.
- **CAP-6**
  - **intent:** Users interact with "The Unfiring" scrubber to traverse a piece's variable-length (2 to 5+, minimum 2) creation stages visually and aurally (FR-5, FR-6, FR-7, FR-17), with auto-drift at the raw-clay state (FR-8), a stage-count-matched dot selector rendered on all devices as an accessible fallback (FR-7a), and a persistent audio mute control (FR-19).
  - **success:** The product page gracefully crossfades any number of stages (2 to 5+, never fewer than 2) during autoplay or manual scrubbing (desktop drag ≥768px, mobile scroll <768px) mapping to visual crossfades and muted-by-default audio layers with haptic resistance; a dot selector with exactly one dot per stage is always available as a fallback control; a persistent mute/unmute control is visible at all times; releasing the main scrubber at the raw clay state triggers a slow forward-drift. The exact sound-to-stage assignment is content-authored and deferred (see Deferred) — the mute control and audio's existence are not.
- **CAP-7**
  - **intent:** Users view fingerprint callouts with detailed studio notes, authored per-piece via the `callouts` field, on finished pieces (FR-9).
  - **success:** Hovering, tapping, or keyboard-focusing (`Tab` + `:focus-visible`) designated areas on the piece reveals absolute-positioned tooltips with notes, identically across all three input paths.

## Constraints

- Use Astro for routing and static content; use Vanilla JS for isolated interactive widgets, escalating to Svelte only past the objective complexity threshold in AD-1 (AD-1).
- Content must be managed via Decap CMS, writing structured Markdown/JSON directly to the Git repository (AD-2). CMS schema must enforce `stage_media` minimum length 2 and `callouts.note` max 80 characters (NFR-4).
- "Season" (FR-16) is computed at build time from `Firing.date`, never authored as a CMS field (AD-2b).
- Media delivered via Cloudinary with explicit preloading for Unfiring stages, `f_auto,q_auto`, and width-based `srcset` for all grid/thumbnail images (AD-3).
- Commerce boundary in Phase 2 must use Snipcart reading HTML data attributes (AD-4).
- Define a single global `tokens.css` mapping 1:1 with DESIGN.md, using Astro scoped `<style>` blocks for components (AD-5). Text (Muted) is `#666666`, not `#767676`, to satisfy WCAG AA contrast.
- Respect `prefers-reduced-motion`; disable transitions immediately if enabled.
- Deploy to Netlify, utilizing a zero-backend operational envelope, Node 20 LTS pinned via `.nvmrc`, secrets read only from Netlify environment variables (AD-6, AD-8).
- Instrument SM-1/SM-2/SM-C1 via Plausible Analytics custom events under the `kiln:` event-name namespace; this is the sole exception to "no third-party client JS beyond interactive islands" (AD-7, FR-20).
- Apply a Content-Security-Policy and baseline security headers via `netlify.toml`, allowlisting only Cloudinary, Plausible, Netlify Identity, and (Phase 2) Snipcart origins (AD-9).
- Single responsive breakpoint at `768px` separates mobile (vertical scroll-scrub) from desktop (horizontal drag-scrub) Unfiring behavior (FR-7a).
- Returning-visitor detection uses a `localStorage` flag (`kilnseye_visited`) with no expiry — no cookies, no server-side tracking (FR-10).
- Autoplaying stage-mapped audio defaults to muted with a persistent, keyboard-operable mute/unmute control at all times (FR-19, WCAG 1.4.2).

## Non-goals

- Providing a standard "shop all" infinite scroll grid as the default homepage.
- Removing or hiding sold or archived items from the Kiln Log.
- Creating dedicated product pages for "lost" pieces.
- Implementing the cart/checkout flow, pricing, SKUs, inventory management, or payment processing in this phase (Phase 1).
- Implementing a free-text search bar; the Type toggle and archive index serve this need for Phase 1.
- Building an automated test suite (Phase 1 quality gate is Deploy Previews + Lighthouse CI + manual device QA; see Architecture Testing & CI Stance).

## Deferred

These are explicitly open, not silently missing — do not treat their absence from Capabilities/Constraints above as an oversight:

- **Exact sound-to-stage audio mapping.** Which recording plays at which `stage_media` index is a content/creative decision made during production, not a build-blocking one. The requirement that audio exists, defaults to muted, and has a persistent mute control (FR-19, CAP-6) is settled and not part of this deferral.
- **Exact CSP directive string (AD-9).** The requirement for a Content-Security-Policy is settled; its literal value depends on final third-party asset hostnames provisioned during setup.
- **Favicon / Open Graph asset export.** Creative direction (spy-hole motif, soot background) is settled in DESIGN.md; the exported file is an asset-production task.
- **Southern-Hemisphere season mapping.** AD-2b assumes Northern Hemisphere. Flip if the studio's actual location requires it — isolated to one function (`src/lib/season.ts`).
- **Cart styling and tax/shipping logic (Phase 2).** The Snipcart boundary (AD-4) is settled; implementation detail is deferred until Phase 2 initiation.

## Success signal

- The Kiln's Eye entrance scroll-through rate validates curiosity, and the Unfiring page scrubber engagement rate validates the interactive timeline experience. Time on site increases due to deliberate and slow pacing. These signals are only observable because FR-20 wires Plausible custom events to entrance-scroll, post-autoplay scrubber-engagement, and session duration (AD-7) — without that instrumentation this section is unmeasurable.
