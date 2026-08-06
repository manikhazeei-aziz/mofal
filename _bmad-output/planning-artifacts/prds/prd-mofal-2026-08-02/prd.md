---
title: The Kiln's Eye PRD
status: final
created: 2026-08-02
updated: 2026-08-06
---

# PRD: The Kiln's Eye

## 0. Document Purpose
This document defines the functional requirements for "The Kiln's Eye," a direct-to-consumer pottery showcase. It serves as a production-ready blueprint for a solo developer to build Phase 1 without ambiguity, while ensuring the data architecture cleanly supports Phase 2 (e-commerce). It builds directly upon the foundational Product Brief and Brainstorming artifacts.

## 1. Vision
A pottery website that inverts standard e-commerce by making the making process itself the product. Instead of a catalog of finished goods, the site is structured as a chronological journal of kiln firings. The return of time to the object is achieved through explicit presentation of process, scarcity, and failure—making the craft feel emotionally real before asking the user to make a purchase.

## 2. Target User

### 2.1 Jobs To Be Done
- **Emotional:** To feel connected to the physical reality of craft and the specific time it takes to make something.
- **Functional (Phase 1):** To browse, appreciate, and understand the potter's work and style.
- **Functional (Phase 2):** To seamlessly purchase one-of-a-kind pieces.

### 2.2 Key User Journeys

- **UJ-1. Sarah discovers the kiln and un-makes a mug.**
  - **Persona + context:** Sarah, 34, a designer who appreciates slow craft, clicks a contextless link. She expects a standard e-commerce shop.
  - **Entry state:** Unauthenticated, first-time visitor on desktop, landing on root URL.
  - **Path:** She lands in near-darkness; a glowing spy-hole pulses with live text. She scrolls, dilating the aperture into the Kiln Log. She scrolls past several firings, pausing on a desaturated "lost" piece obituary. She clicks a flagship mug. A cinematic "Becoming" autoplays with mapped sensory audio. She hovers over a thumb-dip detail, then discovers the timeline scrubber, dragging it backward against simulated resistance to un-make the mug back to raw clay.
  - **Climax:** She sits with the raw clay, savoring the experience of controlling time, completely removed from a "should I buy this" headspace.
  - **Resolution:** She returns to the Kiln Log to read the rest of the firing's stories.

- **UJ-2. Sarah returns to check for new firings.**
  - **Persona + context:** Sarah returns two weeks later via a bookmark.
  - **Entry state:** Returning visitor on desktop.
  - **Path:** The full dark-mode entrance is skipped; she sees a low-emphasis spy-hole icon and quiet text. The page is already resolved to the Kiln Log. She notices updated journal notes and sees that `status: "sold"` pieces are visibly tagged but retain their full color, keeping them present as stories.
  - **Climax:** She realizes the site treats sold items as history, not out-of-stock inventory, increasing the perceived value of remaining items.

- **UJ-3. Marcus needs a specific gift quickly.**
  - **Persona + context:** Marcus arrives needing to find a bowl for a gift this week.
  - **Entry state:** First-time or returning visitor, high functional intent.
  - **Path:** He spots the "Browse by Type" toggle and clicks it. The view shifts from journal to a flat, newest-first catalog of bowls. Lost pieces are hidden. He finds a bowl and clicks it, triggering the exact same Unfiring experience.
  - **Climax:** He gets the emotional resonance of the piece without having to dig through the chronological journal to find what he wants.

- **UJ-4. Priya hunts for an archived piece.**
  - **Persona + context:** Priya, a collector, looks for a specific ash-glazed piece from last winter.
  - **Entry state:** Returning visitor navigating deep archive.
  - **Path:** She scrolls past recent firings and uses a sticky vertical index (year/season) to jump directly to last winter. The log anchors her there without hard pagination, allowing her to find the piece and its journal entry.

## 3. Glossary
- **Firing** — The top-level chronological batch object. Firings contain multiple Pieces and have their own journal narrative.
- **Piece** — A single distinct physical object born from a Firing.
- **The Unfiring** — The product page experience characterized by an autoplaying visual progression ("Becoming") followed by a visitor-controlled timeline scrubber ("Unmaking").
- **Flagship Piece** — A high-tier Piece that receives the full 5-stage Unfiring media treatment.
- **Lost Piece** — A Piece that failed *in the kiln* (e.g., cracked in the firing or cooling). Retained in the Kiln Log with `status: "lost"` to provide narrative stakes, but has no dedicated product page. **Important distinction:** this status applies only to kiln casualties. Pieces rejected on craft judgment (didn't make the cut) are never entered into the system at all — they have no record, no status, and never surface anywhere on the site. `status: "lost"` is not a general-purpose "rejected" flag.
- **Archived Piece** — A finished Piece (never a kiln casualty) that the potter has voluntarily withdrawn from sale — kept, gifted, or otherwise taken off the market. Distinct from `"lost"` (kiln failure) and unrelated to how old its Firing is. Renders identically to `"sold"` (full color, still linked to its Unfiring page) except for tag text. See FR-18.
- **Stage** — One entry in a Piece's `stage_media` array. The five possible values and their plain-language meaning: `earth` (raw clay), `wheel` (mid-throw), `bisque` (trimmed/bisque), `glaze` (glazed), `finished` (finished). Flagship pieces use all five; standard-tier pieces use only `earth` and `finished`.
- **Callout** — A single fingerprint/detail annotation anchored to a point on a Piece's finished-stage image, authored per-piece via the `callouts` field (see §5).

## 4. Features

### 4.1 The Kiln's Eye Entrance
**Description:** The cinematic homepage entrance for first-time visitors, built around the metaphor of looking into a hot kiln. Realizes UJ-1, UJ-2.

**Functional Requirements:**
- **FR-1:** System must render a full-viewport dark mode entrance with a pulsing visual element and live text of the most recent Firing ID for first-time visitors.
- **FR-2:** System must smoothly transition (dilate) from the dark mode entrance to the light mode Kiln Log triggered by a scroll event, without a hard page load.
- **FR-10:** System must detect returning-visitor state via a `localStorage` flag (key `kilnseye_visited`, set on first successful entrance dilation) and skip the full-viewport entrance, rendering a compact, low-emphasis entry point instead. The flag has no expiry — once set, the entrance stays skipped until the visitor clears site data on that device/browser. No cookies or server-side tracking are used.

### 4.2 The Kiln Log & Archive
**Description:** The default browsing experience, presenting products grouped by chronological Firing batches like a maker's journal. Realizes UJ-1, UJ-2, UJ-4.

**Functional Requirements:**
- **FR-3:** System must query and display `Firings` chronologically by date descending, rendering the journal text and a grid of child `Pieces` for each.
- **FR-4:** System must render pieces with `status: "lost"` inline within their parent Firing grid, applying a desaturated visual filter and displaying only a single line of text (no link to a product page).
- **FR-11:** System must render `status: "sold"` pieces visibly in the grid with a distinct visual tag (see DESIGN.md `STATUS: SOLD`), without desaturating the image (differentiating from "lost" treatment).
- **FR-15:** System must render the 5 most recent Firings on initial load, then paginate/lazy-load older Firings 5 at a time on demand via an explicit "Load earlier firings" action, not infinite scroll.
- **FR-16:** System must render a persistent, sticky navigational index (by year/season) allowing direct jump-anchoring into the archive without sequential pagination. "Season" is a computed label, not an authored field — derived at build/render time from `Firing.date` using meteorological seasons (Dec–Feb Winter, Mar–May Spring, Jun–Aug Summer, Sep–Nov Autumn; Northern Hemisphere mapping, since the reference studio is Northern Hemisphere).
- **FR-18:** System must render `status: "archive"` pieces identically to `status: "sold"` pieces (full color, linked to their Unfiring page, present in both the Kiln Log and Browse by Type) except with a distinct tag reading `STATUS: ARCHIVE` in place of `STATUS: SOLD`.

### 4.3 Browse by Type
**Description:** A secondary, functional browsing view bypassing the Firing journal structure for users with specific intent. Realizes UJ-3.

**Functional Requirements:**
- **FR-12:** System must provide a toggle that switches the primary view from chronological Firing grouping to a flat type-filtered grid of Pieces, sorted newest first.
- **FR-13:** Pieces with `status: "lost"` must be excluded from the Browse by Type view.
- **FR-14:** The Unfiring product page routing behavior must be identical regardless of entry path (Kiln Log vs. Browse by Type).

### 4.4 The Unfiring (Product Page)
**Description:** The core emotional interactive experience of the product page, granting the user control over the piece's timeline. Realizes UJ-1, UJ-3.

**Functional Requirements:**
- **FR-5:** System must auto-play a sequential visual transition through a Piece's `stage_media` array exactly once upon initial page load, accompanied by stage-mapped audio, muted by default with an explicit, always-visible control to enable/disable audio (see FR-19).
- **FR-6:** System must reveal a manual timeline scrubber only *after* the initial auto-play completes.
- **FR-7:** System must map scrubber position to both visual stage crossfades and stage-mapped audio, applying simulated kinetic resistance when scrubbing backward (timeline descending).
- **FR-7a:** On desktop, the scrubber must be a horizontal drag control. On mobile, the scrubber must use vertical scroll mapped to timeline position, with the image pinned/sticky during the interaction, specifically to avoid conflict with native horizontal swipe-back gesture navigation. All devices must additionally render a stage-selector with exactly one dot per entry in the Piece's `stage_media` array (2 to 5+ dots — never a fixed count of five) as an accessible fallback/companion control.
- **FR-8:** System must apply a slow automatic forward-drift to the timeline when the scrubber is released at the "raw clay" (index 0) position.
- **FR-9:** System must render distinct, absolute-positioned hover targets over the finished piece image that reveal short textual notes (Fingerprint Call-outs), sourced from the Piece's `callouts` field. Each callout target must also be reachable via `Tab` and reveal its note on keyboard focus, matching the hover-revealed state (WCAG 2.1.1 Keyboard).
- **FR-19:** System must provide a persistent, visible audio mute/unmute control on the Unfiring page whenever stage-mapped audio is playing or would play, satisfying WCAG 1.4.2 (Audio Control). Audio must default to muted; the visual autoplay (FR-5) and scrubber (FR-7) function identically whether audio is muted or not.
- **FR-17:** The Unfiring player must support variable-length `stage_media` arrays and crossfade gracefully between whatever stages are present — whether a piece is missing a capture (graceful degradation) or is standard-tier by design (2-stage: raw clay → finished). No fixed 5-stage assumption may be hardcoded. `stage_media` must contain at least 2 entries (a Piece cannot be published with 0 or 1 stage — there is nothing to "unfire" with a single image); this is enforced at the CMS/content-schema level, not just the player.

### 4.5 Instrumentation
**Description:** Non-visible plumbing required to make the Success Metrics (§8) measurable. Realizes no user journey directly, but every UJ's outcome is only knowable through it.

**Functional Requirements:**
- **FR-20:** System must emit analytics events sufficient to compute SM-1 (entrance-scroll-through), SM-2 (post-autoplay scrubber-engagement), and SM-C1 (session time-on-site), via the privacy-respecting, cookie-free analytics mechanism named in Architecture AD-7.

## 5. Data Model

**Firing is the top-level object, not Piece.** This mirrors how the potter actually works, drives the Kiln Log and Browse by Type from the same underlying data, and leaves e-commerce fields present but dormant until Phase 2 — no rebuild required to turn on selling.

```
Firing
 ├─ id, number ("No. 17"), date, glaze_notes, journal_entry (text)
 └─ pieces: [Piece]

Piece
 ├─ id, firing_id (parent ref)
 ├─ type (mug / bowl / vase / seconds)
 ├─ stage_media: [ { stage: "earth"|"wheel"|"bisque"|"glaze"|"finished", url } ]
 │    — variable length, minimum 2, maximum 5; 5 entries for flagship, 2 (earth, finished)
 │      for standard, fewer than 5 (but never fewer than 2) if a capture was missed. See FR-17.
 ├─ callouts: [ { x: <0-100>, y: <0-100>, note: <string, max 80 chars> } ]
 │    — variable length, may be empty; positions are percentages of the finished-stage
 │      image's width/height, anchoring the Fingerprint Call-out hit targets. See FR-9.
 ├─ dimensions (string, e.g. "6in H x 4in W"), glaze_name (string), notes (text, optional)
 ├─ tier: "flagship" | "standard"
 ├─ price: null              (Phase 2 field, unused in Phase 1)
 ├─ sku: null                (Phase 2 field, unused in Phase 1)
 ├─ inventory_count: null    (Phase 2 field, unused in Phase 1)
 └─ status: "available" | "sold" | "lost" | "archive"
```

**Field notes:**
- `tier` drives which pieces get the full 5-stage Unfiring treatment vs. the lightweight 2-stage version — a content decision, not a technical constraint (FR-17 handles both identically).
- `status: "lost"` is reserved for kiln casualties only (see Glossary). Craft-judgment rejects are never instantiated as a Piece record.
- `status: "sold"` pieces remain fully visible and fully colored in the Kiln Log (FR-11) — sold is a marker of history, not availability.
- `status: "archive"` is a maker-initiated withdrawal, unrelated to Firing age — see Glossary and FR-18. Renders like `"sold"` except for tag text.
- "Season" (FR-16) is never stored on `Firing` — it is computed from `Firing.date` at build/render time (see FR-16 for the meteorological-season mapping and Architecture AD-2b for implementation ownership).
- Phase 2 activation = populate `price` / `sku` / `inventory_count` and add a cart component that reads `status` + `inventory_count`. The Kiln Log and Unfiring layers never need to know a cart exists.

## 6. Non-Goals (Explicit)
- Providing a standard "shop all" infinite scroll grid as the default homepage.
- Removing or hiding sold items from the Kiln Log (sold pieces are history).
- Creating dedicated product pages for "lost" pieces.

## 7. MVP Scope

### 7.1 In Scope
- Static site data schema implementation (Firings and Pieces).
- The Kiln's Eye animation.
- The Kiln Log and deep archive.
- Browse by Type filtering.
- The Unfiring interactive player and audio mapping.

### 7.2 Out of Scope for MVP
- Cart / checkout flow (Phase 2).
- Live pricing, SKUs, inventory management logic (Phase 2).
- Payment processing (Phase 2).
- Search bar (Type toggle + archive index serve this need for now).

## 8. Success Metrics
- **SM-1:** Scroll-through rate on the Kiln's Eye entrance (validates the curiosity trigger of FR-1).
- **SM-2:** Scrubber engagement rate post-autoplay on the Unfiring page (validates FR-6 and FR-7).
- **SM-C1:** Time on site. (We want this to be deliberate and slow; do not optimize for speed-to-checkout in Phase 1).
- Instrumentation for these metrics is required by FR-20 (§4.5) — without it, SM-1/SM-2/SM-C1 are unmeasurable and this section is aspirational only.

## 9. Non-Functional Requirements
- **NFR-1 (Performance):** Largest Contentful Paint under 2.5s and Cumulative Layout Shift under 0.1 on a throttled mobile profile (Lighthouse "Mobile" preset), given the site is media-heavy. Responsive image delivery (Architecture AD-3) is the primary lever.
- **NFR-2 (Accessibility):** WCAG 2.1 Level AA conformance across the Kiln Log, Browse by Type, and Unfiring surfaces, including the audio control (FR-19), keyboard-operable scrubber and callouts (FR-7a, FR-9), and `prefers-reduced-motion` handling (already required by Architecture Consistency Conventions).
- **NFR-3 (Browser/Device support):** Latest two major versions of Chrome, Safari (desktop + iOS), Firefox, and Edge. The mobile scroll-hijacked scrubber (FR-7a) must be manually verified on iOS Safari and Chrome for Android each release, since scroll-hijacking is a known cross-browser fragility point.
- **NFR-4 (Content validation):** The Decap CMS schema must enforce the `stage_media` minimum-length-2 rule (FR-17) and the `callouts.note` 80-character cap at the CMS layer, not only in the rendered player, so invalid content can never be committed.

## 10. Open Questions
- None currently blocking Phase 1 UI/UX design build, now that archive-status behavior (FR-18), audio control (FR-19), the N-dot selector (FR-7a), returning-visitor storage (FR-10), season derivation (FR-16), and minimum `stage_media` length (FR-17) have been resolved as of 2026-08-06.

## 11. Assumptions Index
- [ASSUMPTION: We will use a static site generator fed by local Markdown/JSON files to keep things lean.]
- [ASSUMPTION: Season labels (FR-16) use Northern Hemisphere meteorological-season boundaries. Revisit if the studio's actual location is Southern Hemisphere.]

**Resolved / removed from this index:**
- Mobile scroll-jacking behavior was not an inferred assumption — it was an explicit design decision from the original brainstorm. Promoted to FR-7a (Section 4.4).
- Studio capture equipment (tripod, Bluetooth/voice triggers) has been removed from the PRD — it's a content-production/ops concern, not a system requirement, and doesn't belong in a document scoped to software behavior.
