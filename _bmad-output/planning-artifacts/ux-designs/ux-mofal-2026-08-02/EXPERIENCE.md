---
status: final
updated: 2026-08-06
---

# EXPERIENCE: The Kiln's Eye

## Foundation
**Form-factor:** Web-first, responsive multi-surface. 
**UI System:** Custom HTML/CSS with raw DOM interaction (no heavy UI frameworks to keep the payload lean, matching the static-site architecture assumption). Visual identity and tokens are driven entirely by `{DESIGN.md}`.
**Breakpoint:** A single breakpoint at `768px` separates the two Unfiring scrubber modes (FR-7a) and the Kiln Log grid layout: below `768px` is "mobile" (vertical scroll-scrubbing, single/tight-column grid); `768px` and above is "desktop" (horizontal drag-scrubbing, asymmetric multi-column grid). No intermediate tablet-specific layout is designed for Phase 1 — tablets get the desktop treatment.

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
  - **Desktop (≥768px):** Horizontal drag slider.
  - **Mobile (<768px):** Hijacked vertical scroll. [ASSUMPTION: The piece image pins `position: sticky` while vertical scrolling moves the timeline backward/forward, avoiding native horizontal swipe-to-go-back gestures on iOS/Android].
  - **Fallback:** A dot tap target underneath the scrubber for accessibility, with exactly one dot per `stage_media` entry (2 to 5+ — never a fixed count of five; a standard-tier Piece shows 2 dots, a flagship shows 5).
- **Audio Control:** A fixed icon-button (mute/unmute) always present on the Unfiring page from first paint, independent of scrubber/autoplay state. Audio starts muted; tapping/clicking toggles it. This is the only control on the page that is never hidden or deferred.
- **Fingerprint Call-outs:** 
  - On hover (desktop) or tap (mobile), a small tooltip reveals a clipped studio note about a specific physical detail (e.g., "Thumb drag."). Each callout target is also a `Tab`-reachable focusable element; `:focus-visible` reveals the same tooltip as hover/tap (see Accessibility Floor).

## State Patterns
- **Entrance Dilation:** Mechanical/optical easing (`cubic-bezier(0.25, 1, 0.5, 1)`) triggered by scroll. The glowing dot expands exponentially.
- **Loading State:** Text-based "Waiting for the kiln..." with a linear progress bar.
- **Error State:** If `stage_media` fails to load (CDN timeout, network failure), replace the loader with in-character copy ("Lost in the transfer. Reload to try again.") per DESIGN.md — no generic red error banner, no retry spinner loop.
- **Unfiring Autoplay:** On initial product page load, the system autoplays the sequence (raw -> finished) exactly once, muted by default, before unlocking the manual scrubber.

## Interaction Primitives
- **Haptic Resistance:** Simulated by non-linear mapping of mouse movement to scrubber value on desktop (pulling *backward* scales down delta to feel "heavier"). On mobile, scroll-scrubbing is 1:1 symmetric to avoid fighting native momentum and rubber-banding.
- **Audio Mapping:** [OPEN: the exact sound-to-stage assignment (which recording plays at which stage) is a content/creative decision deferred to implementation, not mocked in HTML — see SPEC.md Deferred]. This is scoped narrowly to *which sound plays when*; it does not defer the requirement that audio exists, defaults to muted, and has a persistent mute/unmute control (FR-19) — that requirement is settled, not open. Timeline scrubbing triggers crossfading audio layers (e.g., wheel hum at stage 1, kiln click at stage 3, silence at stage 4) whenever audio is unmuted.
- **Cursor Affordance:** Hovering over the Unfiring scrubber changes the cursor to `grab` (and `grabbing` while active) to communicate physicality.

## Accessibility Floor
- **Visual Contrast:** WCAG AA (4.5:1 minimum for normal text) enforced by the soot/bone backgrounds and the corrected muted-text token (`#666666`) in `{DESIGN.md}`.
- **Motion:** The cinematic dilation and autoplay must respect `prefers-reduced-motion` media queries, snapping immediately to the final state if enabled.
- **Audio:** Autoplaying stage-mapped audio must default to muted and expose a persistent, keyboard-and-screen-reader-operable mute/unmute control at all times (WCAG 1.4.2, FR-19) — never audio that starts playing with no way to stop it.
- **Controls:** The scrubber must be fully operable via keyboard arrows (left/right). The fallback dot tap target (one per stage, 2 to 5+) must be navigable via `Tab`. Fingerprint Call-outs must be `Tab`-reachable and reveal their tooltip on `:focus-visible`, identically to hover/tap (WCAG 2.1.1).

## Key Flows
- **The Dilation:** User lands in dark mode -> scrolls -> aperture physically widens -> background crossfades to bone -> Kiln Log is revealed.
- **The Unfiring:** User clicks a piece -> page loads bone background -> "Waiting for the kiln" linear loader -> Autoplay "Becoming" sequence with audio -> Scrubber unlocks -> User drags scrubber backward against simulated resistance -> Image crossfades to raw clay.
- **The Functional Bypass:** User opens Kiln Log -> clicks "Browse by Type" -> Chronological groups dissolve into a standard grid -> User clicks a piece -> Enters standard Unfiring flow.
