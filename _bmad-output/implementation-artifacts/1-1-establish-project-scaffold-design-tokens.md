---
baseline_commit: 34f16cd2c5ecf43e7a3f94283026016d910ae5d3
---

# Story 1.1: Establish Project Scaffold & Design Tokens

Status: review

<!-- Note: Validation is optional. Run validate-create-story for quality check before dev-story. -->

## Story

As a developer,
I want the Astro project scaffolded with pinned tooling and global design tokens,
so that all subsequent UI work has a consistent, on-brand foundation.

## Acceptance Criteria

1. **Given** a fresh repo **When** the project is scaffolded **Then** it uses Astro ^4.0, Node 20 LTS pinned via `.nvmrc` mirrored in `netlify.toml`, and Decap CMS ^3.0 is installed with `public/admin/config.yml` and `index.html` present.
2. **Given** `tokens.css` **When** any component reads a CSS custom property **Then** colors (`--color-soot #050505`, `--color-bone #f4f1ea`, `--color-ember #ff5e00`, `--color-text #1a1a1a`, `--color-text-muted #666666`) and font stacks (serif body, condensed sans UI) match DESIGN.md exactly.
3. **Given** the site is deployed **When** headers are inspected **Then** `netlify.toml` defines baseline security headers (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`) per AD-9 (a placeholder CSP is acceptable at this stage, finalized later per Architecture Deferred).
4. **And** no pure white (`#ffffff`) or pure black is used anywhere in the token set.
5. **Given** the site layout **When** a page is loaded or a link is shared **Then** a favicon and Open Graph/social-share image using the glowing spy-hole motif on the deep-soot (`#050505`) background are wired via `<link rel="icon">` and OG meta tags, using a placeholder asset if the final exported crop isn't yet available (UX-DR14; asset export itself is deferred per Architecture, not the wiring).

## Tasks / Subtasks

- [x] Task 1: Scaffold the Astro project and pin tooling versions (AC: #1)
  - [x] Initialize a fresh Astro ^4.0 project at repo root (this repo currently contains only planning docs — no existing Astro app to preserve or migrate).
  - [x] Create `.nvmrc` at repo root pinning Node 20 LTS.
  - [x] Create `netlify.toml` with `[build.environment] NODE_VERSION` mirroring `.nvmrc`.
  - [x] Create the structural seed directories exactly as specified in the Architecture Spine: `src/components/`, `src/components/widgets/`, `src/content/firings/`, `src/content/pieces/`, `src/lib/`, `src/pages/`, `src/styles/`. Leave `src/content/firings/`, `src/content/pieces/`, `src/lib/season.ts`, `src/lib/returningVisitor.ts`, `src/lib/reducedMotion.ts` as empty/stub placeholders — populating them is out of scope for this story (covered in later stories/epics).
- [x] Task 2: Install and scaffold Decap CMS (AC: #1)
  - [x] Install `decap-cms` ^3.0 (verify current published version satisfies the `^3.0` range before locking — see Latest Tech Notes below).
  - [x] Create `public/admin/index.html` (standard Decap CMS entry point loading the CMS script).
  - [x] Create `public/admin/config.yml` with a minimal valid backend/collections stub (git-gateway backend per AD-6; full Firing/Piece schema enforcement is Story 1.2's scope — this story only needs the file present and the CMS loadable).
- [x] Task 3: Build the global design token stylesheet (AC: #2, #4)
  - [x] Create `src/styles/tokens.css` with CSS custom properties matching DESIGN.md exactly: `--color-soot: #050505`, `--color-bone: #f4f1ea`, `--color-ember: #ff5e00`, `--color-text: #1a1a1a`, `--color-text-muted: #666666`.
  - [x] Define font-stack custom properties: a quiet serif stack (e.g., Lora, Playfair Display) for body/journal text, and a condensed/industrial sans-serif stack (e.g., Oswald, Roboto Condensed) for UI labels/status tags/navigation.
  - [x] Confirm no `#ffffff`/`#fff`/`white` or pure `#000000`/`#000`/`black` literal appears anywhere in `tokens.css`.
  - [x] Import `tokens.css` globally (e.g., in the base Astro layout) so all components can read the custom properties.
- [x] Task 4: Wire baseline security headers (AC: #3)
  - [x] Add `[[headers]]` block to `netlify.toml` covering all paths (`for = "/*"`) with `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`.
  - [x] Add a placeholder `Content-Security-Policy` header value (exact directive string is explicitly Deferred per Architecture — do not attempt to finalize allowlisted origins in this story).
- [x] Task 5: Wire favicon and Open Graph metadata (AC: #5)
  - [x] Add `<link rel="icon">` in the base layout `<head>` pointing to a placeholder spy-hole-on-soot asset (final exported crop is a separate, deferred asset-production task per Architecture).
  - [x] Add Open Graph meta tags (`og:image`, `og:title`, `og:type`, etc.) referencing the same placeholder image.

## Dev Notes

- **This is the first story in the project.** The repo currently contains only planning artifacts (`_bmad-output/`) — there is no existing `src/`, `package.json`, or Astro app yet. This story creates it from nothing; there is no prior codebase pattern to preserve.
- **Architecture is authoritative — AD-1 through AD-9 all apply going forward**, but this story only touches AD-5 (tokens), AD-6 (Netlify/Decap auth boundary), AD-8 (Node/secrets pinning), and AD-9 (security headers). Do not implement Plausible (AD-7), Cloudinary (AD-3), or the CMS content schema (AD-2) in this story — those belong to later stories.
- **Structural Seed compliance is mandatory.** Follow the exact directory layout in ARCHITECTURE-SPINE.md's "Structural Seed" section — do not invent alternate folder names or a `src/utils/` catch-all.
- **Token naming must match DESIGN.md 1:1** (AD-5) — e.g. `--color-soot`, not `--soot-color` or `--bg-dark`. Any component or JS widget built in later stories reads these exact variable names instead of hardcoding hex values.
- **`.env` / secrets:** Do not create a `.env` file with real credentials in this story. Cloudinary/Plausible/Netlify Identity keys are read from Netlify environment variables at build/runtime per AD-8 — none of those integrations are wired yet, so no keys are needed for this story.
- **CSP is intentionally incomplete here.** ARCHITECTURE-SPINE.md's Deferred table explicitly defers the exact CSP directive string until Cloudinary/Plausible/Netlify Identity origins are provisioned (later stories/epics). A placeholder/minimal CSP satisfies AC #3 — do not block this story on assembling the final allowlist.
- **Favicon/OG asset is a placeholder.** The Deferred table explicitly defers the actual exported spy-hole crop to asset production. Wire the `<link>`/meta tags correctly against a placeholder file; do not attempt final asset design in this story.

### Project Structure Notes

- No conflicts detected — this story establishes the structure, so there is nothing pre-existing to reconcile against.
- Confirm the Astro scaffold's default output (e.g., `astro.config.mjs`, `tsconfig.json`, default `src/pages/index.astro`) coexists cleanly with the Architecture's Structural Seed; do not let the Astro CLI's default template overwrite or conflict with the required `src/lib/`, `src/content/` layout — adjust/prune generated boilerplate as needed to match the seed exactly.

### Latest Tech Notes (verify before locking versions)

- Architecture pins **Astro ^4.0** (AD-1, Stack table). As of this story's creation, the actual latest published Astro version is **7.1.6** (Astro 6 and 7 shipped in 2026 with breaking changes: Vite 8, Rolldown bundler, a Rust-based compiler/markdown parser, refactored dev server). Astro ^4.0 is several majors behind current. **Do not silently upgrade past ^4.0** — the architecture's pin is a deliberate, adopted decision (AD-1) and changing it is a scope decision outside this story. If `^4.0` is unavailable or unreasonable to install fresh in whatever tooling environment is used, flag it back to the user/architect rather than unilaterally jumping to 7.x.
- Decap CMS: architecture pins **^3.0**; latest published `decap-cms` is **3.15.1**, which satisfies the `^3.0` range — no conflict, `^3.0` is safe to install directly.

## Dev Agent Record

### Agent Model Used

{{agent_model_name_version}}

### Debug Log References

### Completion Notes List

- Ultimate context engine analysis completed - comprehensive developer guide created.
- Open question for user/architect (not blocking this story, but worth resolving soon): Architecture pins Astro ^4.0 while the current published latest is 7.1.6 (three majors ahead, with real breaking changes across the gap). Confirm whether ^4.0 is intentional (e.g., matching a specific tutorial/example base) or should be revisited via correct-course before Epic 1 goes further.
- Phase 1 has no automated test suite per Architecture's Testing & CI Stance (Lighthouse CI + manual QA gate instead of unit tests) — validation for this story is via successful `npm run build` and manual verification against each AC, not a red-green-refactor TDD cycle.
- Task 1: Scaffolded via `npm create astro@4` (create-astro CLI defaults to installing latest `astro` regardless of CLI major version — corrected `package.json` to pin `astro: ^4.16.19`, the latest published 4.x patch, per AD-1's explicit ^4.0 pin). `npm install` succeeds; `npm run build` produces a working static site. `package.json` name/engines corrected to project name (`mofal`) and Node 20.x per AD-8; scaffold's default `engines.node >=22.12.0` would have contradicted the Node 20 LTS pin.
- Task 2: Decap CMS is referenced via the standard CDN `<script>` tag (pinned to the exact published version `3.15.1`, satisfying `^3.0`) in `public/admin/index.html`, per Decap's documented static-site setup — not npm-bundled into the Astro build, keeping the admin panel isolated from the site's own JS payload (consistent with AD-1's Interactive-Islands minimalism). `public/admin/config.yml` uses `git-gateway` backend (AD-6) with a single placeholder `firings` collection; full Firing/Piece schema with `stage_media` min-length-2 and `callouts.note` 80-char enforcement is explicitly Story 1.2's scope (NFR-4). Verified `npm run build` copies `public/admin/*` into `dist/admin/` unchanged.
- Task 3 & Task 5: No shared Layout component exists yet (none is in scope until later stories add real pages), so `tokens.css` import and the favicon/OG wiring were both added directly to the sole existing page, `src/pages/index.astro`. Verified `--color-soot` and friends are present in the built `dist/index.html`, and that `src/styles/tokens.css` contains no `white`/`black`/`#fff`/`#000` literals. Removed the scaffold's default generic Astro favicon files (`favicon.ico`, `favicon.svg`, unreferenced) and replaced with a spy-hole-on-soot placeholder SVG (`public/favicon-spyhole.svg`) used for both `<link rel="icon">` and `og:image` — final exported crop remains a deferred asset-production task per Architecture; using an SVG for `og:image` is a placeholder simplification (some link-preview crawlers prefer raster) acceptable until that asset lands.
- Task 4: Added `[[headers]] for = "/*"` block to `netlify.toml` with the three required hardening headers plus a minimal placeholder CSP (`default-src 'self'`) — intentionally not the final allowlisted CSP, since Cloudinary/Plausible/Netlify Identity/Snipcart origins aren't wired yet (explicitly Deferred per Architecture).

### File List

- `package.json` (new — Astro scaffold, then pinned `astro` to `^4.16.19` and corrected name/engines)
- `package-lock.json` (new — generated by `npm install`)
- `astro.config.mjs` (new — scaffolded)
- `tsconfig.json` (new — scaffolded)
- `.nvmrc` (new — pins Node 20 LTS)
- `netlify.toml` (new — build env NODE_VERSION + AD-9 security headers block)
- `src/pages/index.astro` (new — scaffolded default page, then wired to import `tokens.css` and set favicon/OG meta)
- `src/styles/tokens.css` (new — global design tokens)
- `src/content/firings/.gitkeep` (new — empty placeholder)
- `src/content/pieces/.gitkeep` (new — empty placeholder)
- `src/lib/season.ts` (new — stub placeholder)
- `src/lib/returningVisitor.ts` (new — stub placeholder)
- `src/lib/reducedMotion.ts` (new — stub placeholder)
- `public/admin/index.html` (new — Decap CMS entry point)
- `public/admin/config.yml` (new — Decap CMS git-gateway backend + placeholder collection)
- `public/favicon-spyhole.svg` (new — placeholder spy-hole-on-soot favicon/OG image)
- `public/favicon.ico`, `public/favicon.svg` (scaffold defaults, created then deleted — unused, not part of final file set)

## Change Log

- 2026-08-06: Implemented all 5 tasks — Astro ^4.16.19 scaffold, Decap CMS admin (CDN-loaded, git-gateway backend), global `tokens.css`, AD-9 security headers in `netlify.toml`, favicon/OG placeholder wiring. All ACs verified via `npm run build`. Status moved to review.
