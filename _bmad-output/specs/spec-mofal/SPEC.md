---
id: SPEC-mofal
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
  - **intent:** Users browse items grouped chronologically by Firing, viewing survivor and "lost" pieces inline (FR-3, FR-4, FR-11).
  - **success:** The Kiln Log displays Firings descending by date; lost pieces are desaturated and unlinked, sold pieces are marked but retain color.
- **CAP-4**
  - **intent:** Users can toggle a "Browse by Type" view to see a flat grid of newest-first available pieces, excluding lost ones, with routing to Unfiring remaining identical (FR-12, FR-13, FR-14).
  - **success:** Toggling the view hides the chronological groupings and replaces them with a filtered list of non-lost pieces; clicking a piece here opens the exact same Unfiring product page.
- **CAP-5**
  - **intent:** Users can load older firings via explicit pagination (FR-15) and jump directly to older archives via year/season index without sequential pagination (FR-16).
  - **success:** The user can click "Load earlier firings" to fetch the next batch, or click a year/season link to anchor directly to older entries.
- **CAP-6**
  - **intent:** Users interact with "The Unfiring" scrubber to traverse a piece's variable-length creation stages visually and aurally (FR-5, FR-6, FR-7, FR-17), with auto-drift at the raw-clay state (FR-8) and a five-dot stage-selector rendered on all devices as an accessible fallback (FR-7a).
  - **success:** The product page gracefully crossfades any number of stages (2 to 5+) during autoplay or manual scrubbing (desktop drag, mobile scroll) mapping to visual crossfades and audio layers with haptic resistance; a five-dot selector is always available as a fallback control; releasing the main scrubber at the raw clay state triggers a slow forward-drift.
- **CAP-7**
  - **intent:** Users view fingerprint callouts with detailed studio notes on finished pieces (FR-9).
  - **success:** Hovering/tapping designated areas on the piece reveals absolute-positioned tooltips with notes.

## Constraints

- Use Astro for routing and static content; use Vanilla JS (or Svelte) for isolated interactive widgets (AD-1).
- Content must be managed via Decap CMS, writing structured Markdown/JSON directly to the Git repository (AD-2).
- Media delivered via Cloudinary with explicit preloading for Unfiring stages (AD-3).
- Commerce boundary in Phase 2 must use Snipcart reading HTML data attributes (AD-4).
- Define a single global `tokens.css` mapping 1:1 with DESIGN.md, using Astro scoped `<style>` blocks for components (AD-5).
- Respect `prefers-reduced-motion`; disable transitions immediately if enabled.
- Deploy to Netlify, utilizing a zero-backend operational envelope (AD-6).

## Non-goals

- Providing a standard "shop all" infinite scroll grid as the default homepage.
- Removing or hiding sold items from the Kiln Log.
- Creating dedicated product pages for "lost" pieces.
- Implementing the cart/checkout flow, pricing, SKUs, inventory management, or payment processing in this phase (Phase 1).
- Implementing a free-text search bar; the Type toggle and archive index serve this need for Phase 1.

## Success signal

- The Kiln's Eye entrance scroll-through rate validates curiosity, and the Unfiring page scrubber engagement rate validates the interactive timeline experience. Time on site increases due to deliberate and slow pacing.
