---
status: final
updated: 2026-08-02
---

# EXPERIENCE: The Kiln's Eye

## Foundation
**Form-factor:** Web-first, responsive multi-surface. 
**UI System:** Custom HTML/CSS with raw DOM interaction (no heavy UI frameworks to keep the payload lean, matching the static-site architecture assumption). Visual identity and tokens are driven entirely by `{DESIGN.md}`.

## Information Architecture
The site actively resists standard category-first shopping, prioritizing chronological narrative.
1. **The Entrance:** A cinematic gatekeeper.
2. **The Kiln Log (Primary):** Vertical chronological feed of firings (e.g., Firing No. 17, No. 16) and their associated pieces (survivors and casualties).
3. **The Unfiring (Product Page):** The deepest interaction layer, focused on a single piece's timeline.
4. **Browse by Type (Secondary):** A functional escape hatch toggled from the Kiln Log, rendering a flat grid of survivors by category (Bowls, Mugs) for intent-driven users.

## Voice and Tone
First-person, present-tense, understated, and clipped. 
- **Tone:** Like studio shorthand. Honest, unsentimental, and grounded. 
- **Example (Entrance):** "Firing No. 17 is underway."
- **Example (Lost Piece):** "Cracked in the cooling."
- **Anti-pattern:** "Check out these beautiful new mugs!" or "Oops, something went wrong!" No exclamation points.

## Component Patterns
- **Timeline Scrubber (The Unfiring):** 
  - **Desktop:** Horizontal drag slider.
  - **Mobile:** Hijacked vertical scroll. [ASSUMPTION: The piece image pins `position: sticky` while vertical scrolling moves the timeline backward/forward, avoiding native horizontal swipe-to-go-back gestures on iOS/Android].
  - **Fallback:** 5-dot tap target underneath the scrubber for accessibility.
- **Fingerprint Call-outs:** 
  - On hover (desktop) or tap (mobile), a small tooltip reveals a clipped studio note about a specific physical detail (e.g., "Thumb drag.").

## State Patterns
- **Entrance Dilation:** Mechanical/optical easing (`cubic-bezier(0.25, 1, 0.5, 1)`) triggered by scroll. The glowing dot expands exponentially.
- **Loading State:** Text-based "Waiting for the kiln..." with a linear progress bar.
- **Unfiring Autoplay:** On initial product page load, the system autoplays the sequence (raw -> finished) exactly once before unlocking the manual scrubber.

## Interaction Primitives
- **Haptic Resistance:** Simulated by non-linear mapping of mouse movement to scrubber value on desktop (pulling *backward* scales down delta to feel "heavier"). On mobile, scroll-scrubbing is 1:1 symmetric to avoid fighting native momentum and rubber-banding.
- **Audio Mapping:** [OPEN: Audio mapping deferred to implementation, not mocked in HTML]. Timeline scrubbing triggers crossfading audio layers (e.g., wheel hum at stage 1, kiln click at stage 3, silence at stage 4).
- **Cursor Affordance:** Hovering over the Unfiring scrubber changes the cursor to `grab` (and `grabbing` while active) to communicate physicality.

## Accessibility Floor
- **Visual Contrast:** High contrast enforced by the soot/bone backgrounds in `{DESIGN.md}`.
- **Motion:** The cinematic dilation and autoplay must respect `prefers-reduced-motion` media queries, snapping immediately to the final state if enabled.
- **Controls:** The scrubber must be fully operable via keyboard arrows (left/right). The fallback 5-dot tap target must be navigable via `Tab`.

## Key Flows
- **The Dilation:** User lands in dark mode -> scrolls -> aperture physically widens -> background crossfades to bone -> Kiln Log is revealed.
- **The Unfiring:** User clicks a piece -> page loads bone background -> "Waiting for the kiln" linear loader -> Autoplay "Becoming" sequence with audio -> Scrubber unlocks -> User drags scrubber backward against simulated resistance -> Image crossfades to raw clay.
- **The Functional Bypass:** User opens Kiln Log -> clicks "Browse by Type" -> Chronological groups dissolve into a standard grid -> User clicks a piece -> Enters standard Unfiring flow.
