import subprocess

workspace = "c:\\Mani\\mehrsa sofal\\_bmad-output\\specs\\spec-mofal"
memlog_py = "c:\\Mani\\mehrsa sofal\\_bmad\\scripts\\memlog.py"

commands = [
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "decision", "--text", "Adopt PRD, UX EXPERIENCE, UX DESIGN, and ARCHITECTURE-SPINE as companions"],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-1: First-time users experience a cinematic entrance transitioning to the Kiln Log (FR-1, FR-2)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-2: Returning users skip cinematic entrance and land on a compact Kiln Log entry point (FR-10)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-3: Users browse items grouped chronologically by Firing, viewing survivor and 'lost' pieces inline (FR-3, FR-4, FR-11)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-4: Users can toggle a 'Browse by Type' view to see a flat grid of newest-first available pieces, excluding lost ones (FR-12, FR-13)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-5: Users jump directly to older archives via year/season index without sequential pagination (FR-16)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-6: Users interact with 'The Unfiring' scrubber (desktop drag, mobile scroll) to traverse a piece's creation stages visually and aurally (FR-5, FR-6, FR-7)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "CAP-7: Users view fingerprint callouts (hover/tap) with detailed studio notes on finished pieces (FR-9)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Use SSG with Interactive Islands (Astro + Vanilla JS/Svelte). No heavy SPA routing (AD-1)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Content must be managed via Decap CMS; data is committed to the Git repository (AD-2)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Media delivered via Cloudinary with explicit preloading for Unfiring stages (AD-3)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Commerce boundary in Phase 2 must use Snipcart reading HTML data attributes, no secondary backend catalog (AD-4)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Respect prefers-reduced-motion; disable transitions immediately if enabled."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Zero-backend operational envelope, deploying to Netlify (AD-6)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "event", "--text", "Spec distilled from source artifacts."]
]

for cmd in commands:
    subprocess.run(cmd, check=True)
