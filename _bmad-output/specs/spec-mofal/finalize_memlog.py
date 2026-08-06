import subprocess

workspace = "c:\\Mani\\mehrsa sofal\\_bmad-output\\specs\\spec-mofal"
memlog_py = "c:\\Mani\\mehrsa sofal\\_bmad\\scripts\\memlog.py"

commands = [
    ["python", memlog_py, "append", "--workspace", workspace, "--type", "event", "--text", "Spec finalized and signed off by user."]
]

for cmd in commands:
    subprocess.run(cmd, check=True)
