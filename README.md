# The Kiln's Eye

A pottery website that inverts standard e-commerce: instead of a catalog of finished goods, the site is a chronological journal of kiln firings, where the making process itself is the product.

> "The return of time to the object." — Scarcity, process, and failure are treated as first-class parts of the story, not edge cases.

## Concept

- **Organized by Firing**, not by category — the primary structural spine of the site is a log of kiln firings over time.
- **Failed / lost pieces are first-class citizens** — kiln casualties appear in the journal (desaturated, with a maker's note) for narrative honesty; pieces rejected on craft judgment stay private.
- **"The Unfiring"** — a scrubbable interaction letting visitors move a piece backward and forward through its own creation, from raw clay to finished form, with contextual sound and haptic-style resistance.

Full concept, UX flows, visual design language, and technical architecture are documented under [`_bmad-output/planning-artifacts`](./_bmad-output/planning-artifacts).

## Status

**Planning complete, implementation not yet started.** This repository currently holds the product brief, PRD, UX/design specs, and architecture decisions produced during the design phase.

## Planned Stack

- **Astro** (SSG with interactive islands) — no heavy SPA routing
- **Decap CMS** for content, committed to the Git repo
- **Cloudinary** for media delivery
- **Snipcart** (Phase 2) for commerce, reading HTML data attributes — no secondary backend catalog
- Deployed to **Netlify**, zero custom backend

See [`ARCHITECTURE-SPINE.md`](./_bmad-output/planning-artifacts/architecture/architecture-mofal-2026-08-02/ARCHITECTURE-SPINE.md) for the full rationale.

## Repository Structure

```
_bmad-output/planning-artifacts/
  briefs/         Product brief — concept, philosophy, scope
  prds/           Product requirements
  ux-designs/     Experience and visual design specs
  architecture/   Technical architecture decisions
_bmad-output/specs/     Distilled machine-readable spec
docs/                   Project knowledge base (in progress)
design-artifacts/       Visual design assets (in progress)
```

## Phase 1 Scope

In scope: cinematic entrance, chronological kiln log, browse-by-type toggle, the Unfiring scrubber, fingerprint callouts, archive navigation.

Out of scope: cart/checkout, live pricing/SKUs/inventory, payment processing, full-text search.

## License

All rights reserved. This repository is public for portfolio purposes; no license is granted to copy, modify, distribute, or use this code or its content.
