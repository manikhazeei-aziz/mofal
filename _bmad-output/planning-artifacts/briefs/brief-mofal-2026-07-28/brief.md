---
title: The Kiln's Eye (Pottery Website)
status: final
created: 2026-07-28
updated: 2026-08-06
---

# Product Brief: The Kiln's Eye

## 1. Concept & Philosophy
A pottery website that inverts standard e-commerce by making **the making process itself the product**. Instead of a catalog of finished goods, the site is structured as a chronological journal of kiln firings.
**Guiding philosophy:** "The return of time to the object." Scarcity, process, and failure must feel emotionally real.

## 2. Signature Elements (The Moat)
1. **Organization by Firing**: The primary structural spine of the site. Not by category.
2. **Failed/Lost Pieces**: First-class citizens in the journal. Crucially, only pieces "lost in the fire" (kiln casualties) are shown to provide dramatic narrative stakes. Pieces that "didn't make the cut" due to craft judgment remain private.
3. **Visitor-controlled Reversibility**: The "Unfiring" interaction. Scrubbing back through the object's history.

## 3. The User Experience
### Entrance: "The Kiln's Eye"
- Homepage loads in near-darkness with a glowing spy-hole and text: *"Firing No. [current] is underway."*
- [ASSUMPTION] Visual tone: High-contrast, cinematic dark mode. Deep blacks that allow the orange heat of the kiln and the natural earth tones of the clay to provide the sole focal points of color.
- Scroll/click widens the aperture, transitioning to a calmer, neutral background for the log.
- Skip link available for returning visitors.

### Browsing: "The Kiln Log"
- Vertical, chronological journal of kiln firings (e.g., "Firing No. 17").
- Secondary, understated "Browse by Type" toggle.
- Archive handling: Loads 5 recent firings initially; each "Load earlier firings" action fetches 5 more.
- [ASSUMPTION] A subtle, sticky timeline spine on the side of the screen allows users to jump to past years/seasons without heavy pagination. "Season" is a computed label (meteorological seasons derived from `Firing.date`, Northern Hemisphere mapping — see PRD Data Model field notes and Architecture AD-2b), not a separate authored field.
- **Treatment of Lost Pieces:** Placed in the grid alongside survivors, but rendered as a muted, desaturated (near-greyscale) still of their last known stage. Includes a single short maker's note (e.g., "Cracked in the cooling"). Reads as part of the story, not a UI error state.

### The Product Page: "The Unfiring"
- **First visit:** Autoplays the "Becoming" (raw clay to finished piece) uninterrupted.
- **Subsequent interaction:** User scrubs backward/forward to "unmake" or "make" the piece.
- **Sensory layers:** 
  - Simulated haptic resistance (backward scroll feels heavier).
  - Contextual soundscapes (wheel hum, kiln click, silence at finished rest).
  - Human fingerprint callouts on hover (authored per-piece as a `callouts` list — see PRD §5 Data Model).
- **Mobile handling:** [ASSUMPTION] Vertical scrolling will be hijacked to scrub the timeline, keeping the image pinned, to avoid native horizontal swipe gesture conflicts. A fallback dot tap target is present, one dot per available stage (2 to 5+, matching `stage_media` length — never a fixed count).

## 4. Content Pipeline & Reality
- **Studio Capture:** [ASSUMPTION] To avoid wet-hands friction, use a Bluetooth remote/voice-triggered phone on a tripod, or a cheap motion-activated action cam for active throwing stages.
- **Camera Rigs:** [ASSUMPTION] Plan for 1-2 fixed tripod positions depending on studio layout (e.g., wheel vs. glazing station) so you never reposition gear mid-process.
- 5 ideal capture checkpoints (~10 seconds each): raw clay, mid-throw, trimmed/bisque, glazed, finished.
- **Graceful Degradation:** Capture is not mandatory. `stage_media` is a variable-length list. If a piece misses a stage, the Unfiring scrubber simply crossfades between the available stages gracefully.
- **Tiered content:** 1-2 flagship pieces per firing get the full multi-stage treatment. Remaining pieces get a 2-stage (raw to finished) version. Tier is a deliberate choice, not a punishment for missed shots.
- Editing is batched once per firing unload.

## 5. Data Architecture
**Firing is the top-level object.** The schema explicitly leaves empty seats for Phase 2 e-commerce fields (`price`, `sku`, `inventory`).
- `status` field drives visibility states: `"available"`, `"sold"`, `"lost"`, `"archive"`.
- `"archive"` is a maker-initiated withdrawal: a finished piece (never a kiln casualty) that the potter has chosen to retire from sale — kept, gifted, or otherwise taken off the market. It is not triggered by age or by pagination; a piece stays `"available"` indefinitely regardless of how far back its Firing sits in the log. Archived pieces read and display exactly like `"sold"` pieces (full color, still linked to their Unfiring page) except for the tag text itself. See PRD §5 Field notes and §4.2/§4.3 FRs for exact rendering rules.
- This ensures Phase 2 is a UI bolt-on, not a data rewrite.

## 6. Out of Scope (Phase 1)
- Cart / checkout flow
- Live pricing, SKUs, inventory management logic
- Payment processing
- Deep Search (Type toggle handles this for now)

## 7. Open Technical Questions
- **Tech Stack & CMS:** Resolved — see `ARCHITECTURE-SPINE.md` AD-1/AD-2. Astro (SSG) with Decap CMS writing structured Markdown/JSON directly to the Git repository. No headless CMS (Sanity/Contentful) is used.
