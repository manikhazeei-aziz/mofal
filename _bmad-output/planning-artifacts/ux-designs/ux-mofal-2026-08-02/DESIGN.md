---
status: final
updated: 2026-08-06
---

# DESIGN: The Kiln's Eye

## Brand & Style
The Kiln's Eye inverts the standard e-commerce visual language. It does not look like a shop; it looks like a maker's journal. The visual aesthetic is rooted in the physical reality of ceramics: deep heat, dark kilns, warm earth, and natural paper. It is cinematic, understated, and structurally quiet to let the pottery provide all the texture.

## Colors
The color palette avoids pure white and pure black, opting for tones that feel physical and organic.

- **Background (Dark Mode / Entrance):** `#050505` (Deep soot/near-black). Used for the initial cinematic entrance.
- **Background (Light Mode / Journal):** `#f4f1ea` (Warm bone/off-white). Feels like raw paper or dried clay, avoiding the starkness of standard e-commerce backgrounds.
- **Accent (Ember):** `#ff5e00` (Kiln orange/ember). Used extremely sparingly—only for the entrance glowing spyhole, active scrubber states, and status tags (`sold`).
- **Text (Primary):** `#1a1a1a` (Soft black). Used on the bone background.
- **Text (Muted):** `#666666` (Ash grey, darkened from the original `#767676` for WCAG AA compliance — `#767676` on `#f4f1ea` computes to ~3.4:1, failing the 4.5:1 normal-text minimum; `#666666` computes to ~5.1:1, passing with margin). Used for secondary journal metadata and labels.
- **State (Lost/Desaturated):** Pieces with `status: "lost"` are rendered in a CSS greyscale filter (100% desaturation) to communicate a narrative casualty without resorting to red error states.

## Typography
The typographic pairing creates tension between the personal, quiet narrative and the industrial reality of firing.

- **Primary / Body (Serif):** Quiet serif (e.g., *Lora*, *Playfair Display*). Used for all journal entries, body text, and the main log narrative. Represents the handwritten/personal aspect of the craft.
- **Secondary / UI (Sans-Serif):** Condensed/industrial sans-serif (e.g., *Oswald*, *Roboto Condensed*). Used for UI labels, firing numbers, status tags, and navigation. Represents the mechanical, structural aspect of the kiln. No geometric/tech-startup fonts.

## Layout & Spacing
- **The Dilation:** A full-viewport scroll transition that scales the center "spyhole" upward exponentially until it fills the screen, cross-fading the background from soot to bone.
- **Kiln Log Grid:** Asymmetric grid layout. Flagship pieces are given full-bleed prominence, while secondary/standard pieces sit in adjacent, tighter columns.
- **Negative Space:** High padding (e.g., `4rem` or `6rem` margins) around journal text to enforce slow reading and deliberate pacing.

## Elevation & Depth
- **Flat UI:** Minimal use of drop shadows. Depth is communicated through scale (the dilation) and opacity (the unfiring crossfades), not through layered floating cards.
- **Hover Targets:** Fingerprint callouts appear as absolute-positioned subtle rings on the piece image, revealing a tooltip with zero shadow, just a thin border. The same ring + tooltip must appear identically on keyboard `:focus-visible` as on `:hover`/tap — there is no separate "focus" treatment, since the callout is a single control with two input paths.

## Shapes
- **Sharp Edges:** Buttons, tags, and image containers use `0px` or `2px` border-radius. The organic shapes come from the pottery itself; the UI remains a rigid, industrial frame.
- **The Spyhole:** The only perfect circle in the UI (`50%` border-radius) is the entrance glowing ember and the thumb on the timeline scrubber.

## Components
- **Timeline Scrubber:** A horizontal track with an ember thumb. The track itself is a thin, muted grey line. The stage-selector dots beneath it (one per `stage_media` entry, 2 to 5+) use the same ember-fill-when-active / grey-outline-when-inactive treatment as the thumb — never a fixed count of five.
- **Audio Control:** A single small icon-button (speaker/mute glyph), sharp `2px` border-radius matching the rest of the UI, fixed in a corner of the Unfiring player. Two states only: muted (default, outline glyph) and unmuted (filled glyph, ember accent). No volume slider — this is a binary control per FR-19, not a mixer.
- **Loading State:** `Waiting for the kiln...` with a minimal, linear progress bar tracking left to right. [ASSUMPTION: We will completely avoid circular spinners]. **Error state:** if media fails to load, replace the loader with the same typographic treatment reading `Lost in the transfer. Reload to try again.` — no red error-color, no icon; the failure is voiced in-character rather than as a generic UI error.
- **Status Tags:** Clipped, industrial pill-boxes with sharp corners and an uppercase sans-serif font. `STATUS: SOLD` (ember border), `STATUS: LOST` (grey border), `STATUS: ARCHIVE` (ash-grey `#666666` border — visually calmer than SOLD's ember, signaling "no longer for sale" without implying scarcity/urgency).

## Do's and Don'ts
- **Do** use the ember accent only when drawing the eye to a critical action or status.
- **Don't** use pure white (`#ffffff`). It fights the natural aesthetic.
- **Don't** use marketing adjectives (e.g., "Beautiful", "Buy Now"). Keep language clipped.
- **Don't** let any transition (dilation, crossfade, scrubber response) feel instantaneous or snappy — every motion in this system is a proxy for the passage of time, which is the entire point (see SM-C1). If an easing curve reads as "responsive UI" rather than "physical process," it's wrong for this product.
- **Don't** treat load/error states as generic UI chrome (spinners, red banners) — voice them in the same studio-shorthand tone as the rest of the copy (see Components → Loading State).

## Metadata & Sharing
- Favicon and social-share (Open Graph) image use the glowing spy-hole motif from the entrance on the deep-soot (`#050505`) background — the same first impression on a link preview as on the site itself. [ASSUMPTION: exact crop/export deferred to asset production, not blocking build.]
