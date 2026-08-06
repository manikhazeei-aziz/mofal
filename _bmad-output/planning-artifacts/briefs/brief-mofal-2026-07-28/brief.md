---
title: The Kiln's Eye (Pottery Website)
status: draft
created: 2026-07-28
updated: 2026-07-28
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
- Archive handling: Loads 5-6 recent firings. 
- [ASSUMPTION] A subtle, sticky timeline spine on the side of the screen allows users to jump to past years/seasons without heavy pagination.
- **Treatment of Lost Pieces:** Placed in the grid alongside survivors, but rendered as a muted, desaturated (near-greyscale) still of their last known stage. Includes a single short maker's note (e.g., "Cracked in the cooling"). Reads as part of the story, not a UI error state.

### The Product Page: "The Unfiring"
- **First visit:** Autoplays the "Becoming" (raw clay to finished piece) uninterrupted.
- **Subsequent interaction:** User scrubs backward/forward to "unmake" or "make" the piece.
- **Sensory layers:** 
  - Simulated haptic resistance (backward scroll feels heavier).
  - Contextual soundscapes (wheel hum, kiln click, silence at finished rest).
  - Human fingerprint callouts on hover.
- **Mobile handling:** [ASSUMPTION] Vertical scrolling will be hijacked to scrub the timeline, keeping the image pinned, to avoid native horizontal swipe gesture conflicts. A fallback 5-dot tap target is present.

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
- This ensures Phase 2 is a UI bolt-on, not a data rewrite.

## 6. Out of Scope (Phase 1)
- Cart / checkout flow
- Live pricing, SKUs, inventory management logic
- Payment processing
- Deep Search (Type toggle handles this for now)

## 7. Open Technical Questions
- **Tech Stack & CMS:** [ASSUMPTION] To keep Phase 1 lean and aligned with the "batch" nature of unloading a kiln, we will use a static site generator (like Next.js or Astro) fed by local Markdown/JSON files. We will NOT stand up a headless CMS (Sanity/Contentful) yet.
