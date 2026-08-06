---
title: Pre-Spec Documentation Review — Fixes Needed
status: applied
created: 2026-08-06
resolved: 2026-08-06
scope: brief.md, prd.md, DESIGN.md, EXPERIENCE.md, ARCHITECTURE-SPINE.md, SPEC.md
purpose: Catalog every gap, inconsistency, and standards shortfall found across the BMAD planning artifacts (brief → PRD → UX → Architecture → SPEC) so fixes can be applied deliberately, in order, before Epics/Stories generation begins. NO CHANGES HAVE BEEN MADE YET — this is a findings document only.
---

# Documentation Review — Fixes Needed

## How to read this document
Findings are grouped by document, then by severity:
- **CRITICAL** — blocks a developer from building correctly; ambiguous or contradictory; will cause rework if not fixed before SPEC/epics.
- **HIGH** — a real gap that a solo developer will have to invent an answer for mid-build, likely inconsistently with the rest of the system.
- **MEDIUM** — inconsistency or omission that reduces polish/quality but has an obvious safe default.
- **LOW** — nitpick, wording cleanup, or a minor standards gap.

A final **Cross-Document Consistency Matrix** section flags issues that only appear when documents are read together.

---

## 1. Product Brief (`brief.md`)

**Status:** still marked `status: draft` even though the PRD, UX, and Architecture built on top of it are all `status: final`. **[LOW]** Update to `status: final` once the fixes below are folded in, or explicitly mark it superseded by the PRD, since right now a reader can't tell whether the brief is authoritative or stale scaffolding.

### CRITICAL
- **B-1. "Archive" status has no origin story.** The brief only ever discusses `available`, `sold`, `lost` in narrative terms — `archive` appears solely as an enum value with zero explanation of what makes a piece archived, who sets it, or when. This ambiguity propagates uncorrected into the PRD and Architecture (see Cross-Document Matrix, item X-1). Needs an explicit rule in the brief before the PRD data model can be trusted.

### HIGH
- **B-2. Season grouping has no data source.** Section 3 references a "sticky timeline spine... to jump to past years/seasons" but the data model (Section 5) only has `date` on `Firing` — no `season` field, no rule for deriving season from date (calendar quarters? meteorological seasons? hemisphere-dependent?). This is an [ASSUMPTION]-tagged UX idea that was never resolved into a data requirement.
- **B-3. Archive batch size dropped in translation.** Section 3 explicitly states "Archive handling: Loads 5-6 recent firings" — a concrete number. This number never reappears in the PRD's FR-15 ("paginate/lazy-load older Firings on demand"), which leaves batch size unspecified. Either the brief's number should be promoted into the PRD as a stated value/config, or explicitly marked deferred-to-implementation.

### MEDIUM
- **B-4. Fingerprint callout data isn't modeled anywhere.** Section 3 describes "human fingerprint callouts on hover" as a signature sensory feature, and PRD FR-9 requires them, but neither the brief nor the PRD's data model (Section 5) defines where callout position/text data lives on the `Piece` record. This needs a schema field (e.g., `callouts: [{ x, y, note }]`) before a developer can implement FR-9 without guessing.
- **B-5. Content pipeline section has no failure/retry policy.** Section 4 describes the capture pipeline (rigs, checkpoints, graceful degradation) but never states what happens if a Firing is unloaded and edited *after* the site has already published pieces from it (e.g., correcting a mis-tagged `status`). Minor but worth a one-line editorial-workflow note.

### LOW
- **B-6.** Section 7 "Open Technical Questions" still says "[ASSUMPTION] ... Next.js or Astro" — this was resolved by the Architecture Spine (Astro chosen). The brief should be updated to reflect the resolved decision or explicitly marked "Resolved — see ARCHITECTURE-SPINE.md AD-1" the way the PRD's own Assumptions Index (Section 10) does. Right now the brief and PRD disagree on whether this is still open.

---

## 2. PRD (`prd.md`)

### CRITICAL
- **P-1. `status: "archive"` is defined but never used by any FR.** The data model (Section 5) lists `archive` as a valid status value, but no functional requirement states what triggers it, how it renders in the Kiln Log, or whether it's included/excluded from Browse by Type (FR-12/FR-13 only address `lost`). A developer implementing FR-3/FR-4/FR-11/FR-13 has no instruction for this fourth status value and will have to invent behavior. This needs either a new FR (e.g., "FR-X: status: archive pieces render identically to available but are excluded from the default recent-firings view, surfaced only via the archive index") or removal of the value from the schema if it's genuinely Phase 2/unused.
- **P-2. WCAG audio-autoplay violation not addressed.** FR-5 mandates autoplay of "stage-mapped audio" on page load with no mention of a mute/pause control. This conflicts with WCAG 2.1 SF 1.4.2 (Audio Control) at the "high standards / best practices" bar the user asked for — auto-playing audio longer than 3 seconds requires a way to pause/stop/mute it. EXPERIENCE.md's Accessibility Floor (Section on Accessibility) covers motion and keyboard nav but never mentions audio control. This needs a new FR and a corresponding Accessibility Floor bullet.

### HIGH
- **P-3. FR-15 batch size unspecified** (duplicate of B-3 — carries forward uncorrected). "On demand" with no stated page size (brief said 5-6) leaves an implementation detail load-bearing enough to affect perceived pacing (a stated design goal — "deliberate and slow," SM-C1) unconstrained.
- **P-4. Returning-visitor detection mechanism undefined.** FR-10 says "detect returning-visitor state (e.g. prior visit flag)" but never specifies storage (`localStorage` vs cookie), a re-trigger condition (does the cinematic entrance ever replay — after N days, after a version bump?), or privacy handling. Given this is a purely static site with no backend, this is squarely an FR-level decision, not an implementation detail — it changes user-visible behavior.
- **P-5. Success metrics have no instrumentation requirement.** SM-1, SM-2, and SM-C1 (Section 8) describe measurements ("scroll-through rate," "scrubber engagement rate," "time on site") but no FR or NFR requires *any* analytics/event-tracking mechanism to capture them. As written, these metrics are unmeasurable. Needs either a new FR ("system must emit analytics events for X, Y, Z") or an explicit non-goal stating metrics will be eyeballed manually / deferred.
- **P-6. Minimum `stage_media` length is unstated.** FR-17 says the player "must support variable-length `stage_media` arrays" and "graceful degradation" down from 5. The data model comment says "2 (earth, finished) for standard... fewer if a capture was missed" — but never states the floor. Can a Piece exist with exactly 1 stage, or 0? If 1, what does "Unfiring" mean with nothing to scrub between? This is a real edge case a developer will hit immediately when seeding test content.
- **P-7. No NFRs section at all.** There is no Non-Functional Requirements section covering performance budget (e.g., LCP/CLS targets given Cloudinary + preloading), browser/device support matrix (the mobile scroll-hijacking in FR-7a is notoriously fragile across iOS Safari versions), or accessibility conformance target (WCAG level). For a spec meant to be "production-ready... without ambiguity" (Section 0), this is a structural gap, not a nice-to-have.

### MEDIUM
- **P-8. FR numbering has a visible gap in provenance, not sequence, but no glossary entry for "stage" values.** The Glossary (Section 3) defines Firing, Piece, Unfiring, Flagship, Lost — but never defines the `stage_media.stage` enum (`earth`/`wheel`/`bisque`/`glaze`/`finished`) or maps it to the brief's plain-language checkpoints ("raw clay, mid-throw, trimmed/bisque, glazed, finished"). A new reader has to cross-reference two documents to confirm `earth` = "raw clay". Add a one-line mapping to the Glossary or Data Model field notes.
- **P-9. FR-11 "distinct visual tag" for sold pieces is underspecified at the PRD layer** — acceptable to leave exact styling to DESIGN.md (which does define it via Status Tags), but PRD should at least cross-reference DESIGN.md's `STATUS: SOLD` tag rather than leaving "distinct visual tag" as a floating, unlinked requirement.
- **P-10. Dimensions/glaze_name/notes fields have no validation rules.** The data model lists `dimensions, glaze_name, notes` on `Piece` with no type, required/optional status, or format (is `dimensions` a string like `"6in x 4in"` or a structured object?). Low risk but will cause CMS-schema bikeshedding later.

### LOW
- **P-11.** Section 9 "Open Questions: None currently blocking Phase 1" is arguably false given P-1 through P-7 above — should be updated once those are resolved, or the claim softened.

---

## 3. UX Designs (`DESIGN.md` + `EXPERIENCE.md`)

### HIGH
- **U-1. Audio has no visual/interactive control surface.** (Same root cause as P-2.) EXPERIENCE.md's Interaction Primitives describe audio crossfading in detail but no mute/volume control is specified anywhere in the component patterns. This needs a component spec (icon, placement, states) once P-2 is resolved at the PRD layer.
- **U-2. Color contrast is asserted, not verified.** DESIGN.md claims "High contrast enforced by the soot/bone backgrounds" (EXPERIENCE.md Accessibility Floor) but never states actual contrast ratios for the defined palette. Quick check: Text Primary `#1a1a1a` on Background Light `#f4f1ea` computes to ~15.6:1 (passes AAA, fine) — but Text Muted `#767676` on `#f4f1ea` computes to ~3.4:1, which **fails WCAG AA for normal-size text (4.5:1 required)** and only passes for large text (3:1). Since "Ash grey" is explicitly used for "secondary journal metadata and labels" — likely normal-size body text — this is a real accessibility bug baked into the design tokens, not a hypothetical.
- **U-3. No responsive breakpoints defined.** EXPERIENCE.md says "Web-first, responsive multi-surface" and separately specifies distinct desktop-drag vs. mobile-scroll scrubber behavior (FR-7a), but no document states the breakpoint(s) at which the UI switches modes. This is load-bearing for FR-7a's implementation and for the "asymmetric grid" layout (DESIGN.md Layout & Spacing) which needs to collapse somehow on narrow viewports — currently unspecified.

### MEDIUM
- **U-4. Loading state text ("Waiting for the kiln...") has no i18n/pluralization concern, but has no timeout/error state.** What renders if Cloudinary media fails to load or times out? Neither DESIGN.md's Loading State component nor EXPERIENCE.md's State Patterns define an error/failure state. For a media-heavy site this is a realistic failure mode (slow connection, CDN hiccup) that currently has no designed fallback.
- **U-5. Fingerprint callout data model gap** (duplicate of B-4 — surfaces here too since DESIGN.md/EXPERIENCE.md describe the interaction but neither ties it back to a data field).
- **U-6. Keyboard interaction for fingerprint callouts is unspecified.** EXPERIENCE.md's Accessibility Floor covers the scrubber and 5-dot fallback via keyboard, but Fingerprint Callouts are described only as hover (desktop) / tap (mobile) with no keyboard-equivalent or focus-visible state mentioned — a real gap for a hover-triggered tooltip pattern, which is a common WCAG 2.1.1 (Keyboard) failure point.
- **U-7. "5-dot" selector doesn't reconcile with variable-length stage_media.** DESIGN.md/EXPERIENCE.md consistently describe "a five-dot stage-selector," but FR-17 mandates variable-length arrays (2 to 5+ stages). A 2-stage standard piece with a fixed 5-dot control is a direct visual contradiction — the dot count must be dynamic (N dots matching N stages), but every UX/PRD reference to it says "five-dot" as if fixed. This needs correcting in FR-7a's wording and in both UX docs (should read "N-dot" or "stage-count dot selector").

### LOW
- **U-8.** DESIGN.md's Do's and Don'ts is thin (2 do's, 2 don'ts) relative to the richness of the rest of the doc — consider whether motion/pacing "don'ts" (e.g., "don't allow the scrubber to feel instantaneous/snappy") deserve explicit callouts given how central pacing is to the whole concept (SM-C1).
- **U-9.** No favicon/social-share (OG image) treatment specified anywhere in DESIGN.md — minor but standard for a public-facing site.

---

## 4. Architecture Spine (`ARCHITECTURE-SPINE.md`)

### CRITICAL
- **A-1. No analytics/instrumentation decision.** Directly blocks P-5. If the PRD's success metrics require event tracking, the Architecture Spine must name a mechanism (Netlify Analytics? Plausible? GA4? server-log-based?) and address the privacy/consent implications, since this is a static site with "zero-backend operational envelope" (AD-6) — adding any third-party analytics script is itself an architectural decision that needs an ADR, not a silent addition later.
- **A-2. Season derivation is unowned.** Directly blocks B-2/FR-16. Nothing in the Structural Seed or Consistency Conventions states where "season" comes from (computed client-side from `date`? a CMS field? build-time computation?). This affects whether it's a build step, a JS utility, or a CMS authoring burden.

### HIGH
- **A-3. No environment/secrets management section.** Cloudinary (AD-3) and Netlify Identity/Git Gateway (AD-6) both imply API keys, cloud names, or OAuth config. The architecture never states how these are stored (Netlify env vars) or that they must never be committed to the repo alongside the static content — worth an explicit rule given Decap CMS commits directly to git and a careless setup could leak credentials into the same repo.
- **A-4. No stated Node/Astro build-pinning strategy.** Stack table gives `Astro ^4.0` with no Node engine version pinned for Netlify builds. Caret ranges plus no `.nvmrc`/`engines` field is a common source of "works on my machine, breaks on Netlify" failures — should be resolved to exact pinned versions per the project's own "best practices" bar.
- **A-5. No responsive image / `srcset` strategy despite Cloudinary.** AD-3 covers preloading and crossfade performance but never states whether Cloudinary's automatic responsive transforms (`f_auto`, `q_auto`, width-based `srcset`) are used. Given media is the entire product, shipping full-resolution images to mobile is a real performance risk that the Stack/AD layer should close off explicitly.
- **A-6. No testing or CI strategy.** No mention of any test tooling, visual regression approach for the highly animation-dependent UI (Dilation, Unfiring), or a CI pipeline definition (even a minimal "Netlify build + no test suite for Phase 1" statement would be preferable to silence, given the project instructions ask for "best and most important coding rules and structures").
- **A-7. No security-headers / CSP note.** Given third-party embeds (Cloudinary CDN, later Snipcart in Phase 2, Netlify Identity), a baseline CSP/security-headers stance belongs in the architecture, especially since AD-4 already anticipates Snipcart injecting checkout-adjacent code.

### MEDIUM
- **A-8. Structural Seed omits shared/utility code.** No `src/lib/` or `src/utils/` directory for cross-cutting logic (season computation from A-2, returning-visitor flag logic from P-4, reduced-motion helpers referenced in AD-1/Motion convention). Everything currently implied to live inside components, which will fragment quickly once more than one widget needs the same helper.
- **A-9. Consistency Conventions table is missing entries for JS event naming, CSS class naming methodology, and error-handling/logging pattern** — the table covers naming, data formats, media loading, and motion, but a project this deliberate about consistency should also fix conventions for these three before multiple files start diverging.
- **A-10. AD-1's Svelte escape hatch has no trigger threshold.** "If widget state becomes unmanageable, use Svelte" is a judgment call with no objective criterion (e.g., "more than N pieces of interdependent state," or "requires reactive derived state across more than one DOM subtree"). For a solo developer this is fine as guidance but should be tightened so it isn't re-litigated per-widget.

### LOW
- **A-11.** The `graph TD` diagram (Invariants & Rules) shows Decap CMS (`C`) feeding Cloudinary (`F`), but Decap CMS's actual media *widget* integration with Cloudinary is via its own media-library plugin config — worth confirming the diagram reflects the real data flow (CMS writes URLs referencing Cloudinary-hosted assets, it doesn't route media *through* itself to Cloudinary) rather than implying CMS is an intermediary at runtime.
- **A-12.** `Deferred` table only lists one item (Snipcart cart details). Given A-1 through A-7 above, this table should grow rather than stay a single row — deferring things explicitly is fine, but they should be *listed* as deferred rather than silently absent.

---

## 5. SPEC (`SPEC.md`)

Because the SPEC is generated as a distillation of the four upstream documents, most of its issues are inherited rather than original — flagged here only where the SPEC itself introduces or amplifies a problem.

### CRITICAL
- **S-1. SPEC treats FR-5/FR-7's audio as settled** ("mapping to visual crossfades and audio layers with haptic resistance" — CAP-6) despite EXPERIENCE.md's own explicit `[OPEN: Audio mapping deferred to implementation, not mocked in HTML]` tag. The SPEC's stated purpose is to be "the complete, preservation-validated contract" — an `[OPEN]` tag from a source document should never silently disappear into a capability described as fully resolved. This must either be resolved upstream first (assign an actual audio mapping spec) or explicitly carried into SPEC's Constraints/Non-goals as a known-open item.
- **S-2. CAP-6 still says "five-dot stage-selector"** — inherits U-7's contradiction with FR-17's variable-length stages verbatim, without resolving it. Since the SPEC is meant to be the canonical machine contract downstream tooling will build from, this ambiguity is now load-bearing for whatever epic/story generation happens next.

### HIGH
- **S-3. `status: "archive"` absent from SPEC entirely.** CAP-3 only mentions "survivor and lost pieces inline" — sold is covered by CAP-3's success criterion, but archive isn't mentioned anywhere in Capabilities or Constraints. This is consistent with the PRD's own silence (P-1) but means the SPEC — the document meant to be exhaustive — has a capability gap that will make archive-status pieces literally unspecified behavior in implementation.
- **S-4. No NFRs/Success-signal detail beyond one paragraph.** "Success signal" section is a single sentence restating SM-1/SM-2/SM-C1 with no instrumentation requirement (inherits A-1/P-5). Given SPEC is supposed to be what's tested/validated against, an unmeasurable success signal is a gap in the contract itself, not just upstream narrative.

### MEDIUM
- **S-5. Constraints section doesn't mention responsive breakpoints, minimum stage_media length, or returning-visitor storage mechanism** — these are exactly the kind of build/test contract items a SPEC should pin down precisely because upstream docs left them open (P-4, P-6, U-3). As currently written, the SPEC passes the ambiguity through unresolved.

---

## 6. Cross-Document Consistency Matrix

Issues only visible when reading multiple documents side by side:

| # | Issue | Documents involved | Severity |
|---|---|---|---|
| X-1 | `status: "archive"` defined in data model (brief, PRD) but has zero behavioral definition anywhere — brief, PRD, UX, Architecture, and SPEC all silently skip it. | brief.md, prd.md, SPEC.md | CRITICAL |
| X-2 | Audio autoplay (FR-5/FR-7) has no mute/pause control in any document, and EXPERIENCE.md itself flags audio mapping as `[OPEN]` — yet SPEC.md presents it as a resolved capability. | prd.md, EXPERIENCE.md, SPEC.md | CRITICAL |
| X-3 | "Five-dot" selector language is used literally and consistently (brief §3, PRD FR-7a, DESIGN.md, EXPERIENCE.md, SPEC CAP-6) despite FR-17 requiring variable-length (2–5+) stages — a factual self-contradiction that has propagated through every layer instead of being caught once. | brief.md, prd.md, DESIGN.md, EXPERIENCE.md, SPEC.md | HIGH |
| X-4 | Season-based archive navigation (brief §3, PRD FR-16) has no data field, no derivation rule, and no architectural ownership — a UX idea that was never converted into a data or system requirement anywhere downstream. | brief.md, prd.md, ARCHITECTURE-SPINE.md | HIGH |
| X-5 | Fingerprint callouts (brief §3, PRD FR-9, DESIGN.md, EXPERIENCE.md) are specified as an interaction and a visual pattern in three documents, but never once as a data field on `Piece` — every downstream document assumes the data "just exists." | brief.md, prd.md, DESIGN.md, EXPERIENCE.md | MEDIUM |
| X-6 | Success metrics (PRD §8) require behavioral tracking; no document (Architecture, SPEC) ever names an instrumentation mechanism — the requirement to measure is stated once and then never operationalized. | prd.md, ARCHITECTURE-SPINE.md, SPEC.md | HIGH |
| X-7 | Text Muted `#767676` on Background Light `#f4f1ea` (DESIGN.md) computes to ~3.4:1 contrast, failing WCAG AA (4.5:1) for normal text — yet EXPERIENCE.md's Accessibility Floor asserts "High contrast enforced." The accessibility claim and the actual token values contradict each other. | DESIGN.md, EXPERIENCE.md | HIGH |
| X-8 | Brief's stage-checkpoint language ("raw clay, mid-throw, trimmed/bisque, glazed, finished") is never explicitly mapped to the PRD/Architecture's enum (`earth`/`wheel`/`bisque`/`glaze`/`finished`) in any glossary. | brief.md, prd.md | LOW |

---

## 7. Recommended Fix Order

Given dependencies between findings, resolve in this order to avoid rework:

1. **Resolve archive-status semantics** (X-1 / B-1 / P-1 / S-3) — touches data model, so should land first.
2. **Resolve audio autoplay + control requirement** (X-2 / P-2 / U-1 / S-1) — affects an FR and an Accessibility Floor entry.
3. **Fix the five-dot → N-dot contradiction** (X-3 / P-...FR-7a / U-7 / S-2) — pure correction, no new design needed, just consistent wording.
4. **Fix the muted-text contrast token** (X-7 / U-2) — either darken `#767676` or restrict its use to large-text contexts only; update DESIGN.md.
5. **Decide season derivation + archive batch size** (X-4 / B-2 / B-3 / P-3 / P-4 / A-2) — small set of concrete decisions, unblocks FR-15/FR-16 implementation.
6. **Model fingerprint callout data** (X-5 / B-4 / P-...new field / U-5/U-6) — add schema field + keyboard-accessible interaction pattern.
7. **Name an analytics/instrumentation approach** (X-6 / P-5 / A-1 / S-4) — architecture decision, needs its own ADR (AD-7).
8. **Fill Architecture NFR gaps** (A-3 through A-7) — secrets handling, Node pinning, responsive images, CI/testing stance, CSP — batchable into one architecture revision pass.
9. **Add responsive breakpoints + returning-visitor storage mechanism** (U-3 / P-4) — needed before component build begins.
10. **Sweep remaining LOW/MEDIUM items** (glossary mapping, brief status flag, structural seed additions, Deferred table growth) as a final consistency pass.

## 8. Resolution Log (2026-08-06)

All findings above have been applied directly to the five source documents (brief.md, prd.md, DESIGN.md, EXPERIENCE.md, ARCHITECTURE-SPINE.md) and propagated into SPEC.md. Key resolutions, for traceability:

- **Archive status** (X-1/B-1/P-1/S-3): defined as a maker-initiated withdrawal (never a kiln casualty, unrelated to Firing age); renders like `sold` with a distinct `STATUS: ARCHIVE` tag. New PRD FR-18.
- **Audio autoplay control** (X-2/P-2/U-1/S-1): new PRD FR-19 — audio defaults to muted, persistent mute/unmute control required (WCAG 1.4.2). The `[OPEN]` tag in EXPERIENCE.md was narrowed to cover only the *specific sound-to-stage assignment*, not the control requirement, and SPEC.md's Deferred section now carries that narrowed scope forward explicitly instead of silently dropping it.
- **Five-dot → N-dot** (X-3): all five documents now specify "one dot per `stage_media` entry (2 to 5+)" instead of a fixed five.
- **Muted-text contrast** (X-7/U-2): DESIGN.md token changed `#767676` → `#666666` (~5.1:1, WCAG AA compliant).
- **Season derivation + batch size** (X-4/B-2/B-3/P-3/P-4/A-2): new Architecture AD-2b (computed at build time from `Firing.date`, Northern Hemisphere meteorological mapping, flagged as an explicit deferred-verification assumption); FR-15 batch size set to 5/5.
- **Fingerprint callout data** (X-5/B-4/P-...): new `callouts` field on `Piece` in PRD data model; PRD FR-9 and EXPERIENCE.md/DESIGN.md updated for `Tab`/`:focus-visible` keyboard parity with hover.
- **Analytics/instrumentation** (X-6/P-5/A-1/S-4): new Architecture AD-7 (Plausible, cookie-free) and new PRD FR-20; SPEC.md Success signal now states the dependency explicitly.
- **Architecture NFR gaps** (A-3–A-7): new AD-8 (build/secrets pinning), AD-9 (CSP/security headers), Testing & CI Stance section, `src/lib/` structural seed additions, Deferred table grown from 1 row to 5.
- **Breakpoints + returning-visitor storage** (U-3/P-4): single `768px` breakpoint documented in EXPERIENCE.md; FR-10 specifies `localStorage` key `kilnseye_visited`, no expiry.
- **Remaining low/medium sweep**: brief.md promoted to `status: final`, stale open-question resolved; PRD glossary now maps brief-language stage names to the enum; PRD gained a full NFR section (§9) and minimum `stage_media` length (2) on FR-17.

No further action needed unless a decision documented above (e.g., Northern Hemisphere season assumption, Plausible as the analytics choice, the 768px breakpoint) needs to be revisited with new information.
