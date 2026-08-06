import subprocess

workspace = "c:\\Mani\\mehrsa sofal\\_bmad-output\\specs\\spec-mofal"
memlog_py = "c:\\Mani\\mehrsa sofal\\_bmad\\scripts\\memlog.py"

commands = [
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "decision", "--text", "Correction: Non-goals explicitly excludes free-text search bar implementation for Phase 1, as per PRD 7.2."],
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "event", "--text", "Spec validation sweep completed: Added missing non-goal regarding search bar exclusion."]
]

for cmd in commands:
    subprocess.run(cmd, check=True)
