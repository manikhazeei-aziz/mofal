import subprocess

workspace = "c:\\Mani\\mehrsa sofal\\_bmad-output\\specs\\spec-mofal"
memlog_py = "c:\\Mani\\mehrsa sofal\\_bmad\\scripts\\memlog.py"

commands = [
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "Correction: CAP-4 intent includes routing to Unfiring remaining identical regardless of entry path (FR-14)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "Correction: CAP-5 intent includes loading older firings via explicit pagination (FR-15)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "Correction: CAP-6 intent includes auto-drift at the raw-clay state (FR-8) and gracefully handling variable-length stage_media (FR-17)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "constraint", "--text", "Correction: Define a single global tokens.css mapping 1:1 with DESIGN.md, using Astro scoped style blocks for components (AD-5)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "event", "--text", "Spec validation sweep completed: Added missing capabilities (FR-8, FR-14, FR-15, FR-17) and constraint (AD-5)."]
]

for cmd in commands:
    subprocess.run(cmd, check=True)
