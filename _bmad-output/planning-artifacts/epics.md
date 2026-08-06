---
stepsCompleted: [step-01-validate-prerequisites, step-02-design-epics, step-03-create-stories, step-04-final-validation]
inputDocuments:
  - _bmad-output/planning-artifacts/prds/prd-mofal-2026-08-02/prd.md
  - _bmad-output/planning-artifacts/architecture/architecture-mofal-2026-08-02/ARCHITECTURE-SPINE.md
  - _bmad-output/planning-artifacts/ux-designs/ux-mofal-2026-08-02/DESIGN.md
  - _bmad-output/planning-artifacts/ux-designs/ux-mofal-2026-08-02/EXPERIENCE.md
---

# The Kiln's Eye - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for The Kiln's Eye, decomposing the requirements from the PRD, UX Design (DESIGN.md + EXPERIENCE.md), and Architecture Spine into implementable stories.

## Requirements Inventory

### Functional Requirements

FR-1: System must render a full-viewport dark mode entrance with a pulsing visual element and live text of the most recent Firing ID for first-time visitors.
FR-2: System must smoothly transition (dilate) from the dark mode entrance to the light mode Kiln Log triggered by a scroll event, without a hard page load.
FR-3: System must query and display Firings chronologically by date descending, rendering the journal text and a grid of child Pieces for each.
FR-4: System must render pieces with status: "lost" inline within their parent Firing grid, applying a desaturated visual filter and displaying only a single line of text (no link to a product page).
FR-5: System must auto-play a sequential visual transition through a Piece's stage_media array exactly once upon initial page load, accompanied by stage-mapped audio, muted by default with an explicit, always-visible control to enable/disable audio (see FR-19).
FR-6: System must reveal a manual timeline scrubber only after the initial auto-play completes.
FR-7: System must map scrubber position to both visual stage crossfades and stage-mapped audio, applying simulated kinetic resistance when scrubbing backward (timeline descending).
FR-7a: On desktop, the scrubber must be a horizontal drag control. On mobile, the scrubber must use vertical scroll mapped to timeline position, with the image pinned/sticky during the interaction, specifically to avoid conflict with native horizontal swipe-back gesture navigation. All devices must additionally render a stage-selector with exactly one dot per entry in the Piece's stage_media array (2 to 5+ dots — never a fixed count of five) as an accessible fallback/companion control.
FR-8: System must apply a slow automatic forward-drift to the timeline when the scrubber is released at the "raw clay" (index 0) position.
FR-9: System must render distinct, absolute-positioned hover targets over the finished piece image that reveal short textual notes (Fingerprint Call-outs), sourced from the Piece's callouts field. Each callout target must also be reachable via Tab and reveal its note on keyboard focus, matching the hover-revealed state (WCAG 2.1.1 Keyboard).
FR-10: System must detect returning-visitor state via a localStorage flag (key kilnseye_visited, set on first successful entrance dilation) and skip the full-viewport entrance, rendering a compact, low-emphasis entry point instead. The flag has no expiry. No cookies or server-side tracking are used.
FR-11: System must render status: "sold" pieces visibly in the grid with a distinct visual tag, without desaturating the image (differentiating from "lost" treatment).
FR-12: System must provide a toggle that switches the primary view from chronological Firing grouping to a flat type-filtered grid of Pieces, sorted newest first.
FR-13: Pieces with status: "lost" must be excluded from the Browse by Type view.
FR-14: The Unfiring product page routing behavior must be identical regardless of entry path (Kiln Log vs. Browse by Type).
FR-15: System must render the 5 most recent Firings on initial load, then paginate/lazy-load older Firings 5 at a time on demand via an explicit "Load earlier firings" action, not infinite scroll.
FR-16: System must render a persistent, sticky navigational index (by year/season) allowing direct jump-anchoring into the archive without sequential pagination. "Season" is a computed label derived at build/render time from Firing.date using meteorological seasons (Northern Hemisphere mapping).
FR-17: The Unfiring player must support variable-length stage_media arrays and crossfade gracefully between whatever stages are present. No fixed 5-stage assumption may be hardcoded. stage_media must contain at least 2 entries; this is enforced at the CMS/content-schema level, not just the player.
FR-18: System must render status: "archive" pieces identically to status: "sold" pieces (full color, linked to their Unfiring page, present in both the Kiln Log and Browse by Type) except with a distinct tag reading STATUS: ARCHIVE in place of STATUS: SOLD.
FR-19: System must provide a persistent, visible audio mute/unmute control on the Unfiring page whenever stage-mapped audio is playing or would play, satisfying WCAG 1.4.2 (Audio Control). Audio must default to muted; the visual autoplay (FR-5) and scrubber (FR-7) function identically whether audio is muted or not.
FR-20: System must emit analytics events sufficient to compute SM-1 (entrance-scroll-through), SM-2 (post-autoplay scrubber-engagement), and SM-C1 (session time-on-site), via the privacy-respecting, cookie-free analytics mechanism named in Architecture AD-7.

### NonFunctional Requirements

NFR-1 (Performance): Largest Contentful Paint under 2.5s and Cumulative Layout Shift under 0.1 on a throttled mobile profile (Lighthouse "Mobile" preset). Responsive image delivery (Architecture AD-3) is the primary lever.
NFR-2 (Accessibility): WCAG 2.1 Level AA conformance across the Kiln Log, Browse by Type, and Unfiring surfaces, including the audio control (FR-19), keyboard-operable scrubber and callouts (FR-7a, FR-9), and prefers-reduced-motion handling.
NFR-3 (Browser/Device support): Latest two major versions of Chrome, Safari (desktop + iOS), Firefox, and Edge. The mobile scroll-hijacked scrubber (FR-7a) must be manually verified on iOS Safari and Chrome for Android each release.
NFR-4 (Content validation): The Decap CMS schema must enforce the stage_media minimum-length-2 rule (FR-17) and the callouts.note 80-character cap at the CMS layer, not only in the rendered player, so invalid content can never be committed.

### Additional Requirements

- Frontend paradigm is SSG with Interactive Islands: Astro for routing/static content, Vanilla JS (GSAP optional) for isolated interactive widgets (Dilation, Unfiring). Escalate a widget to Svelte only when it crosses an objective threshold (>3 pieces of interdependent reactive state, or state read/derived by more than one DOM subtree) — below that, Vanilla JS is mandatory (AD-1).
- Content authored via Decap CMS writing structured Markdown/JSON directly to the Git repo; stage_media modeled as a repeatable array field, not flat numbered fields (AD-2).
- "Season" is never a CMS field — derived at build time in src/lib/season.ts from Firing.date using meteorological-season boundaries, generated/sorted server-side at build time (AD-2b, supports FR-16).
- Media delivered via Cloudinary through Decap CMS native integration. Unfiring player must explicitly preload the current piece's stage_media images on page load (pop-free crossfading) but avoid eager sitewide preloading across grid views. All Cloudinary URLs must use f_auto,q_auto transforms; grid/thumbnail images must use width-based srcset (AD-3).
- Phase 2 e-commerce (Snipcart) must read strictly from the existing static Piece schema via HTML data-item-* attributes conditionally rendered by Astro — no backend sync or secondary catalog (AD-4). Not in Phase 1 build scope, but data model (price/sku/inventory_count fields, present-but-null) must not block this.
- Single global tokens.css defines CSS custom properties mapping 1:1 with DESIGN.md; components use Astro native scoped <style> blocks; interactive JS widgets must read the same CSS variables instead of hardcoding magic numbers (AD-5).
- Deploy to Netlify, using native Identity/Git Gateway for Decap CMS auth (AD-6).
- Plausible Analytics: single small async script, no cookies, custom-events API fires FR-20 events (entrance-scroll-through, post-autoplay scrubber-engagement); page-level time-on-site is native. CSP must explicitly allowlist plausible.io (AD-7).
- Node version pinned via committed .nvmrc (Node 20 LTS), mirrored in netlify.toml [build.environment] NODE_VERSION. All API keys/cloud names/site IDs read from Netlify environment variables at build/runtime — never hardcoded or committed (AD-8).
- Security headers defined in netlify.toml [[headers]], including a CSP allowlisting only known third-party origins (Cloudinary CDN, plausible.io, Netlify Identity, Snipcart CDN once Phase 2 activates), plus X-Content-Type-Options: nosniff, X-Frame-Options: DENY, Referrer-Policy: strict-origin-when-cross-origin. Exact CSP directive string is deferred to implementation but the requirement to have one is not (AD-9).
- Custom DOM events dispatched by widgets use a kiln: namespace prefix and kebab-case (e.g., kiln:scrubber-engaged, kiln:autoplay-complete) — these double as the Plausible custom-event names (AD-7 linkage).
- Client-side failures (media load errors, Plausible script blocked) must fail silently to the visitor per in-character error copy — never a raw console.error-only failure or a thrown exception blocking page render.
- Phase 1 has no automated test suite. Quality is gated by: Netlify Deploy Previews on every PR/branch push (manual visual QA against DESIGN.md/EXPERIENCE.md before merge to main), a Lighthouse CI check in the Netlify build wired to the NFR-1 budget as a hard gate, and manual verification of the FR-7a mobile scroll-scrubber on real iOS Safari + Chrome Android devices before each release.
- Structural seed defines the expected repo layout: public/admin/ (Decap CMS config + entry), src/components/ (Astro components) and src/components/widgets/ (Vanilla JS/Svelte interactive islands), src/content/firings/ and src/content/pieces/ (Decap-managed collections), src/lib/season.ts, src/lib/returningVisitor.ts, src/lib/reducedMotion.ts (shared cross-cutting logic, no UI), src/pages/ (Astro routing), src/styles/tokens.css.
- No starter/greenfield template is specified in Architecture — the project scaffolds a fresh Astro project per the Stack table (Astro ^4.0, Decap CMS ^3.0, GSAP ^3.12 optional, Plausible hosted script v2).

### UX Design Requirements

UX-DR1: Implement the global color token set: soot #050505 (dark-mode/entrance background), bone #f4f1ea (light-mode/journal background), ember #ff5e00 (accent, used sparingly — entrance spyhole, active scrubber states, SOLD tag), text primary #1a1a1a, text muted #666666 (WCAG AA-corrected, ~5.1:1 on bone). No pure white or pure black anywhere in the UI.
UX-DR2: Implement the "lost" piece visual state as a 100% CSS greyscale desaturation filter applied to the piece thumbnail — no red/error color treatment.
UX-DR3: Implement the typography pairing: a quiet serif (e.g., Lora, Playfair Display) for journal entries, body text, and log narrative; a condensed/industrial sans-serif (e.g., Oswald, Roboto Condensed) for UI labels, firing numbers, status tags, and navigation.
UX-DR4: Implement the Dilation transition — a full-viewport scroll-triggered transition that scales the center spyhole upward exponentially until it fills the screen, cross-fading the background from soot to bone, using easing cubic-bezier(0.25, 1, 0.5, 1).
UX-DR5: Implement the asymmetric Kiln Log grid layout — flagship pieces get full-bleed prominence, secondary/standard pieces sit in tighter adjacent columns — with high negative-space padding (4–6rem) around journal text.
UX-DR6: Enforce flat UI / minimal elevation system-wide: no drop shadows for depth; depth communicated only via scale (dilation) and opacity (crossfades).
UX-DR7: Implement Fingerprint Call-out hit targets as absolute-positioned subtle rings with zero shadow, thin border only; the ring + tooltip must render identically on keyboard :focus-visible as on hover/tap (single control, two input paths).
UX-DR8: Enforce sharp-edged shapes system-wide (0px or 2px border-radius) for buttons, tags, and image containers; the only circular (50% border-radius) elements permitted are the entrance glowing ember/spyhole and the timeline scrubber thumb.
UX-DR9: Build the Timeline Scrubber component — horizontal track with thin muted-grey line and ember thumb (desktop drag); stage-selector dots beneath it (one per stage_media entry, 2 to 5+, never a fixed count of five) using ember-fill-when-active / grey-outline-when-inactive treatment, matching the thumb styling.
UX-DR10: Build the Audio Control component — a single small icon-button (speaker/mute glyph), 2px border-radius, fixed in a corner of the Unfiring player, with exactly two states (muted/outline glyph default, unmuted/filled glyph with ember accent). No volume slider.
UX-DR11: Build the Loading State — "Waiting for the kiln..." text with a minimal linear (not circular) progress bar tracking left to right.
UX-DR12: Build the Error State — if stage_media fails to load, replace the loader with in-character copy "Lost in the transfer. Reload to try again." — no red error color, no icon, no generic retry-spinner loop.
UX-DR13: Build the Status Tag component — clipped, sharp-corner, uppercase sans-serif pill-boxes: STATUS: SOLD (ember border), STATUS: LOST (grey border), STATUS: ARCHIVE (ash-grey #666666 border).
UX-DR14: Implement the favicon and Open Graph/social-share image using the glowing spy-hole motif on the deep-soot (#050505) background, matching the entrance's first impression.
UX-DR15: Implement the single responsive breakpoint at 768px governing both the Unfiring scrubber mode switch (horizontal drag ≥768px vs. vertical scroll-scrub <768px) and the Kiln Log grid layout (asymmetric multi-column ≥768px vs. single/tight-column <768px). No intermediate tablet layout — tablets get the desktop treatment.
UX-DR16: Implement mobile scrubber interaction as vertical scroll hijacking with the piece image pinned via position: sticky during the interaction, 1:1 symmetric mapping (no resistance curve) to avoid fighting native scroll momentum/rubber-banding — distinct from desktop's non-linear backward-resistance mapping.
UX-DR17: Implement desktop scrubber haptic resistance via non-linear mapping of mouse movement to scrubber value (pulling backward scales down delta), plus cursor affordance changing to grab (idle) / grabbing (active) over the scrubber.
UX-DR18: Enforce site-wide voice and tone: first-person, present-tense, understated, clipped "studio shorthand" copy (e.g., "Firing No. 17 is underway.", "Cracked in the cooling.") — no marketing adjectives, no exclamation points — applied consistently to entrance text, lost-piece captions, loading state, and error state copy.
UX-DR19: Enforce that no transition (dilation, crossfade, scrubber response) is ever instantaneous/snappy — every motion must read as a physical process, not a responsive-UI micro-interaction.
UX-DR20: Implement the Accessibility Floor across all interactive surfaces: WCAG AA 4.5:1 minimum text contrast; prefers-reduced-motion snaps dilation/autoplay/crossfades immediately to final state; scrubber fully operable via keyboard left/right arrows; fallback stage dots Tab-navigable; Fingerprint Call-outs Tab-reachable with :focus-visible tooltip parity to hover/tap; audio defaults muted with a persistent keyboard-and-screen-reader-operable mute/unmute control.

### FR Coverage Map

FR-1: Epic 1 - Full-viewport dark mode entrance with pulsing element and live Firing text
FR-2: Epic 1 - Scroll-triggered dilation transition from entrance to Kiln Log
FR-10: Epic 1 - Returning-visitor localStorage detection, skip to compact entry point
FR-20 (entrance-scroll-through): Epic 1 - Plausible custom event on dilation completion
FR-3: Epic 2 - Chronological Firing query/render with journal text and Piece grid
FR-4: Epic 2 - "Lost" piece inline desaturated single-line rendering
FR-11: Epic 2 - "Sold" piece visible full-color tag rendering
FR-12: Epic 2 - Browse by Type toggle to flat type-filtered grid
FR-13: Epic 2 - Exclude "lost" pieces from Browse by Type
FR-14: Epic 2 - Identical Unfiring routing regardless of entry path
FR-15: Epic 2 - 5-most-recent-Firings initial load + "Load earlier firings" pagination
FR-16: Epic 2 - Sticky year/season navigational index
FR-18: Epic 2 - "Archive" piece rendering identical to "sold" except tag text
FR-5: Epic 3 - Sequential stage_media autoplay with stage-mapped audio, muted default
FR-6: Epic 3 - Manual scrubber revealed only after autoplay completes
FR-7: Epic 3 - Scrubber position mapped to crossfade + audio, backward resistance
FR-7a: Epic 3 - Desktop horizontal drag / mobile vertical scroll-scrub + N-dot fallback
FR-8: Epic 3 - Automatic forward-drift when released at raw-clay position
FR-9: Epic 3 - Fingerprint Call-out hover/keyboard-focus hit targets
FR-17: Epic 1 (CMS enforcement) / Epic 3 (player graceful degradation) - Variable-length stage_media, minimum 2 entries
FR-19: Epic 3 - Persistent audio mute/unmute control
FR-20 (scrubber-engagement): Epic 3 - Plausible custom event on post-autoplay scrubber interaction

## Epic List

### Epic 1: The Kiln's Eye Entrance
Establishes the project foundation (Astro scaffold, global design tokens, Decap CMS content schema for Firings/Pieces, Plausible analytics wiring) and delivers the cinematic first-time entrance: a full-viewport dark-mode spyhole that dilates into the Kiln Log on scroll, with returning visitors skipping straight to a compact entry point.
**FRs covered:** FR-1, FR-2, FR-10, FR-20 (entrance-scroll-through)

### Epic 2: The Kiln Log & Browse by Type
Delivers the primary browsing experience: a chronological journal of Firings and their Pieces (with lost/sold/archive states rendered distinctly), deep-archive navigation via a sticky year/season index and paginated loading, plus a Browse by Type toggle for intent-driven visitors — sharing the same grid/PieceCard rendering as the Kiln Log.
**FRs covered:** FR-3, FR-4, FR-11, FR-12, FR-13, FR-14, FR-15, FR-16, FR-18

### Epic 3: The Unfiring
Delivers the core emotional interaction: the product page's autoplaying "Becoming" sequence, the visitor-controlled timeline scrubber (desktop drag / mobile scroll-scrub with N-dot fallback), forward-drift at rest, Fingerprint Call-outs, and the persistent audio control — with engagement instrumentation.
**FRs covered:** FR-5, FR-6, FR-7, FR-7a, FR-8, FR-9, FR-19, FR-20 (scrubber-engagement)

## Epic 1: The Kiln's Eye Entrance

Establishes the project foundation (Astro scaffold, global design tokens, Decap CMS content schema for Firings/Pieces, Plausible analytics wiring) and delivers the cinematic first-time entrance: a full-viewport dark-mode spyhole that dilates into the Kiln Log on scroll, with returning visitors skipping straight to a compact entry point.

### Story 1.1: Establish Project Scaffold & Design Tokens

As a developer,
I want the Astro project scaffolded with pinned tooling and global design tokens,
So that all subsequent UI work has a consistent, on-brand foundation.

**Acceptance Criteria:**

**Given** a fresh repo
**When** the project is scaffolded
**Then** it uses Astro ^4.0, Node 20 LTS pinned via `.nvmrc` mirrored in `netlify.toml`, and Decap CMS ^3.0 is installed with `public/admin/config.yml` and `index.html` present

**Given** `tokens.css`
**When** any component reads a CSS custom property
**Then** colors (`--color-soot #050505`, `--color-bone #f4f1ea`, `--color-ember #ff5e00`, `--color-text #1a1a1a`, `--color-text-muted #666666`) and font stacks (serif body, condensed sans UI) match DESIGN.md exactly

**Given** the site is deployed
**When** headers are inspected
**Then** `netlify.toml` defines baseline security headers (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`) per AD-9 (a placeholder CSP is acceptable at this stage, finalized later per Architecture Deferred)

**And** no pure white (`#ffffff`) or pure black is used anywhere in the token set

**Given** the site layout
**When** a page is loaded or a link is shared
**Then** a favicon and Open Graph/social-share image using the glowing spy-hole motif on the deep-soot (`#050505`) background are wired via `<link rel="icon">` and OG meta tags, using a placeholder asset if the final exported crop isn't yet available (UX-DR14; asset export itself is deferred per Architecture, not the wiring)

### Story 1.2: Model Firing & Piece Content in Decap CMS

As the potter (content author),
I want to create Firings and Pieces through Decap CMS with enforced content rules,
So that I can author content without ever committing invalid data.

**Acceptance Criteria:**

**Given** the Decap CMS schema
**When** I create a Piece
**Then** `stage_media` is a repeatable array field requiring a minimum of 2 entries, rejecting save with fewer (FR-17, NFR-4)

**Given** the Decap CMS schema
**When** I add a callout to a Piece
**Then** the `note` field enforces an 80-character maximum (NFR-4)

**Given** the Piece schema
**When** I set `status`
**Then** only `"available"`, `"sold"`, `"lost"`, `"archive"` are valid enum values

**Given** the Firing schema
**When** I create a Firing
**Then** it captures `id`, `number`, `date` (ISO 8601), `glaze_notes`, `journal_entry`, and nests child Pieces by `firing_id` reference

**And** `price`/`sku`/`inventory_count` fields exist on Piece but are nullable/unused (Phase 2 dormant fields)

### Story 1.3: Render the Cinematic Entrance

As a first-time visitor,
I want to land on a full-viewport dark-mode entrance with a live glimpse of the current firing,
So that I feel the site's atmosphere before browsing.

**Acceptance Criteria:**

**Given** a first-time visitor with no `kilnseye_visited` flag
**When** they load the root URL
**Then** a full-viewport soot-background (`#050505`) entrance renders with a pulsing glowing spyhole element (FR-1)

**Given** the entrance
**When** it renders
**Then** it displays live text of the most recent Firing's ID/number in studio-shorthand voice (e.g., "Firing No. 17 is underway.") sourced from the Firing content collection (FR-1, UX-DR18)

**Given** `prefers-reduced-motion` is enabled
**When** the entrance renders
**Then** the pulse animation is suppressed/snapped to a static state (UX-DR20)

**And** the spyhole is the only 50%-border-radius circular element on the page (UX-DR8)

### Story 1.4: Dilate from Entrance into the Kiln Log

As a first-time visitor,
I want scrolling to smoothly expand the spyhole into the full Kiln Log,
So that the transition feels like a physical, unhurried process rather than a page load.

**Acceptance Criteria:**

**Given** the entrance is displayed
**When** the visitor scrolls
**Then** the center spyhole scales up exponentially and the background cross-fades from soot to bone using easing `cubic-bezier(0.25, 1, 0.5, 1)`, with no hard page load/navigation (FR-2, UX-DR4)

**Given** the dilation completes
**When** it finishes
**Then** a `kilnseye_visited` flag is written to localStorage (no expiry, no cookies) and a `kiln:`-namespaced Plausible custom event fires for entrance-scroll-through (FR-10, FR-20, AD-7)

**Given** `prefers-reduced-motion` is enabled
**When** the visitor scrolls
**Then** the dilation snaps immediately to the resolved Kiln Log state, bypassing the animated transition (UX-DR20)

**And** the transition never reads as instantaneous/snappy when reduced-motion is off (UX-DR19)

### Story 1.5: Skip the Entrance for Returning Visitors

As a returning visitor,
I want to bypass the full cinematic entrance,
So that I can get straight back to browsing without repeating an experience I've already had.

**Acceptance Criteria:**

**Given** `kilnseye_visited` is set in localStorage
**When** the visitor loads the root URL
**Then** the full-viewport entrance is skipped and a compact, low-emphasis spy-hole icon with quiet text renders instead, with the Kiln Log already resolved beneath it (FR-10)

**Given** the returning-visitor state
**When** the page renders
**Then** no dilation animation plays and no entrance-scroll-through event fires

**And** the localStorage flag has no expiry — it persists until the visitor clears site data on that device/browser

## Epic 2: The Kiln Log & Browse by Type

Delivers the primary browsing experience: a chronological journal of Firings and their Pieces (with lost/sold/archive states rendered distinctly), deep-archive navigation via a sticky year/season index and paginated loading, plus a Browse by Type toggle for intent-driven visitors — sharing the same grid/PieceCard rendering as the Kiln Log.

### Story 2.1: Render the Kiln Log Grid

As a visitor,
I want to see Firings listed chronologically with their journal text and pieces,
So that I can browse the maker's work as a narrative rather than a catalog.

**Acceptance Criteria:**

**Given** the Kiln Log page
**When** it loads
**Then** it queries and renders Firings by `date` descending, each showing its `journal_entry` text and a grid of child Pieces (FR-3)

**Given** the grid
**When** it renders at `768px` and above
**Then** it uses the asymmetric layout — flagship pieces full-bleed, standard pieces in tighter columns — with 4–6rem padding around journal text (UX-DR5, UX-DR15)

**Given** the grid
**When** it renders below `768px`
**Then** it collapses to a single/tight-column layout (UX-DR15)

**Given** a Piece image
**When** the grid renders
**Then** it is `loading="lazy"`, served via Cloudinary with `f_auto,q_auto` and a width-based `srcset`, and includes descriptive `alt` text (AD-3, NFR-1, NFR-2)

### Story 2.2: Distinguish Lost, Sold, and Archive Pieces in the Grid

As a visitor,
I want lost, sold, and archived pieces to look and read differently from available ones,
So that I understand each piece's story at a glance.

**Acceptance Criteria:**

**Given** a Piece with `status: "lost"`
**When** it renders in the Firing grid
**Then** it shows a 100%-desaturated image and a single line of text only, with no link to a product page (FR-4, UX-DR2)

**Given** a Piece with `status: "sold"`
**When** it renders
**Then** it shows full color plus a `STATUS: SOLD` tag with ember border (FR-11, UX-DR13)

**Given** a Piece with `status: "archive"`
**When** it renders
**Then** it renders identically to `"sold"` (full color, linked to its Unfiring page) except with a `STATUS: ARCHIVE` tag in ash-grey `#666666` border instead of ember (FR-18, UX-DR13)

### Story 2.3: Paginate Older Firings

As a visitor,
I want to load older firings on demand,
So that I can go deeper into the archive without an overwhelming initial page load.

**Acceptance Criteria:**

**Given** the Kiln Log
**When** it first loads
**Then** exactly the 5 most recent Firings render (FR-15)

**Given** more than 5 Firings exist
**When** the visitor triggers an explicit "Load earlier firings" action
**Then** the next 5 older Firings load and append — never via infinite scroll (FR-15)

**Given** fewer than 5 remaining Firings exist
**When** the last page loads
**Then** the "Load earlier firings" action is hidden/disabled rather than showing an empty-result state

**And** the "Load earlier firings" action is a real, keyboard-focusable, `Enter`/`Space`-activatable control (NFR-2)

### Story 2.4: Jump the Archive via Sticky Year/Season Index

As a returning collector,
I want a sticky year/season index,
So that I can jump directly into a specific part of the archive without scrolling through everything sequentially.

**Acceptance Criteria:**

**Given** Firings spanning multiple years/seasons
**When** the Kiln Log renders
**Then** a persistent sticky index groups Firings by year and season, computed at build time via `src/lib/season.ts` from `Firing.date` using Northern Hemisphere meteorological boundaries — never a CMS-authored field (FR-16, AD-2b)

**Given** the sticky index
**When** a visitor clicks a year/season entry
**Then** the view anchors directly to that point in the archive without sequential pagination gating access to it

**And** every index entry is a real, keyboard-focusable, `Tab`-reachable link (NFR-2)

### Story 2.5: Browse by Type

As a visitor with a specific piece type in mind,
I want to switch to a flat, type-filtered grid,
So that I can find what I need without digging through the chronological journal.

**Acceptance Criteria:**

**Given** the Kiln Log
**When** the visitor activates the "Browse by Type" toggle
**Then** the view switches from Firing-grouped to a flat grid of Pieces sorted newest first, filterable by type (FR-12)

**Given** Browse by Type
**When** it renders
**Then** Pieces with `status: "lost"` are excluded entirely (FR-13)

**Given** a Piece clicked from Browse by Type
**When** its Unfiring page opens
**Then** the routing and page behavior are identical to a Piece clicked from the Kiln Log (FR-14)

## Epic 3: The Unfiring

Delivers the core emotional interaction: the product page's autoplaying "Becoming" sequence, the visitor-controlled timeline scrubber (desktop drag / mobile scroll-scrub with N-dot fallback), forward-drift at rest, Fingerprint Call-outs, and the persistent audio control — with engagement instrumentation.

### Story 3.1: Load the Unfiring Page and Autoplay "Becoming"

As a visitor,
I want the product page to autoplay a sequence from raw clay to finished piece,
So that I experience the piece's transformation before I control it myself.

**Acceptance Criteria:**

**Given** an Unfiring page URL
**When** it loads
**Then** a "Waiting for the kiln..." linear progress bar shows while `stage_media` images preload (no eager sitewide preload elsewhere) (AD-3, UX-DR11)

**Given** `stage_media` fails to load
**When** the load error occurs
**Then** the loader is replaced with "Lost in the transfer. Reload to try again." — no red color, no icon (UX-DR12)

**Given** the page finishes loading
**When** it renders
**Then** it auto-plays a sequential crossfade through the Piece's `stage_media` array exactly once, supporting any array length ≥2 with no hardcoded 5-stage assumption (FR-5, FR-17)

**Given** `prefers-reduced-motion` is enabled
**When** autoplay would run
**Then** it snaps immediately to the final stage instead of animating (UX-DR20, NFR-2)

### Story 3.2: Reveal the Manual Timeline Scrubber After Autoplay

As a visitor,
I want the scrubber to appear only once the autoplay finishes,
So that I first experience the intended sequence before taking control.

**Acceptance Criteria:**

**Given** autoplay is in progress
**When** the page is in that state
**Then** no scrubber control is visible or interactive (FR-6)

**Given** autoplay completes
**When** it finishes
**Then** the scrubber (track + ember thumb) and its stage-selector dots become visible, with exactly one dot per `stage_media` entry (2 to 5+, never a fixed count of five) (FR-6, FR-7a, UX-DR9)

### Story 3.3: Scrub the Timeline on Desktop and Mobile

As a visitor,
I want to drag or scroll to move the timeline myself,
So that I can control the pace at which the piece un-makes itself.

**Implementation note:** This widget's scrubber position simultaneously drives image crossfade opacity and audio gain across more than one DOM subtree — the exact case AD-1 names as crossing the Vanilla-JS→Svelte escalation threshold. Build this widget in Svelte, not Vanilla JS.

**Acceptance Criteria:**

**Given** desktop (≥768px)
**When** the visitor drags the scrubber
**Then** position maps to visual crossfade + stage-mapped audio, with backward drag using non-linear resistance (delta scaled down) and the cursor showing `grab`/`grabbing` (FR-7, UX-DR15, UX-DR17)

**Given** mobile (<768px)
**When** the visitor scrolls vertically over the player
**Then** the timeline maps 1:1 symmetrically to scroll position, the piece image stays pinned via `position: sticky`, and native horizontal swipe-back gestures are not triggered (FR-7a, UX-DR15, UX-DR16)

**Given** any device
**When** the visitor uses the stage-selector dots or keyboard left/right arrows
**Then** the timeline moves to the corresponding stage identically to drag/scroll input (FR-7a, NFR-2)

**Given** `prefers-reduced-motion` is enabled
**When** scrubbing occurs
**Then** crossfades snap immediately rather than animating, while scrubber position control itself remains functional (UX-DR20)

### Story 3.4: Drift Forward When Released at Raw Clay

As a visitor,
I want the timeline to slowly creep forward on its own when I let go at the very start,
So that the piece doesn't just sit inert in its rawest state.

**Acceptance Criteria:**

**Given** the scrubber is released at index 0 (raw clay)
**When** no further input occurs
**Then** the timeline automatically drifts forward slowly until the visitor interacts again (FR-8)

**Given** the scrubber is released anywhere other than index 0
**When** it stops
**Then** no automatic drift occurs

### Story 3.5: Reveal Fingerprint Call-outs and Provide Audio Control

As a visitor,
I want to hover or tab over specific details on the finished piece and control whether sound plays,
So that I can explore the physical texture of the piece on my own terms.

**Acceptance Criteria:**

**Given** the finished-stage image
**When** it renders
**Then** each entry in the Piece's `callouts` field renders as an absolute-positioned hit target (percentage `x`/`y` of image dimensions), styled as a thin-border ring with zero shadow (FR-9, UX-DR7)

**Given** a callout target
**When** hovered (desktop) or tapped (mobile)
**Then** its note tooltip reveals; **when** reached via `Tab` and focused, the identical tooltip reveals on `:focus-visible` (FR-9, UX-DR7, NFR-2)

**Given** the Unfiring page
**When** it renders (independent of scrubber/autoplay state)
**Then** a persistent icon-button audio control is visible from first paint, defaulting to muted (outline glyph), toggling to unmuted (filled glyph, ember accent) on click/tap, with autoplay (FR-5) and scrubbing (FR-7) functioning identically regardless of mute state (FR-19, UX-DR10)

### Story 3.6: Emit Scrubber-Engagement Analytics

As the site owner,
I want to know when visitors actually engage with the scrubber after autoplay,
So that I can measure SM-2.

**Acceptance Criteria:**

**Given** autoplay has completed
**When** the visitor performs their first manual scrubber interaction (drag, scroll, dot click, or arrow key) on that page view
**Then** a `kiln:`-namespaced Plausible custom event fires exactly once for that page view (FR-20, AD-7)

**Given** the visitor never interacts with the scrubber after autoplay
**When** they leave the page
**Then** no scrubber-engagement event fires
