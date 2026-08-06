---
status: final
updated: 2026-08-02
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
- **Text (Muted):** `#767676` (Ash grey). Used for secondary journal metadata and labels.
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
- **Hover Targets:** Fingerprint callouts appear as absolute-positioned subtle rings on the piece image, revealing a tooltip with zero shadow, just a thin border.

## Shapes
- **Sharp Edges:** Buttons, tags, and image containers use `0px` or `2px` border-radius. The organic shapes come from the pottery itself; the UI remains a rigid, industrial frame.
- **The Spyhole:** The only perfect circle in the UI (`50%` border-radius) is the entrance glowing ember and the thumb on the timeline scrubber.

## Components
- **Timeline Scrubber:** A horizontal track with an ember thumb. The track itself is a thin, muted grey line. 
- **Loading State:** `Waiting for the kiln...` with a minimal, linear progress bar tracking left to right. [ASSUMPTION: We will completely avoid circular spinners].
- **Status Tags:** Clipped, industrial pill-boxes with sharp corners and an uppercase sans-serif font. `STATUS: SOLD` (ember border), `STATUS: LOST` (grey border).

## Do's and Don'ts
- **Do** use the ember accent only when drawing the eye to a critical action or status.
- **Don't** use pure white (`#ffffff`). It fights the natural aesthetic.
- **Don't** use marketing adjectives (e.g., "Beautiful", "Buy Now"). Keep language clipped.
