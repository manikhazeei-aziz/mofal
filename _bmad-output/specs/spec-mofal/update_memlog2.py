import subprocess

workspace = "c:\\Mani\\mehrsa sofal\\_bmad-output\\specs\\spec-mofal"
memlog_py = "c:\\Mani\\mehrsa sofal\\_bmad\\scripts\\memlog.py"

commands = [
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "capability", "--text", "Correction: CAP-6 intent includes a five-dot stage-selector rendered on all devices as an accessible fallback (FR-7a)."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "event", "--text", "Spec validation sweep completed: Added missing FR-7a and verified 1-17 + 7a mapping."]
]

for cmd in commands:
    subprocess.run(cmd, check=True)
