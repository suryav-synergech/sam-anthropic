
import json
import subprocess
import sys


def git(cwd, *args):
    return subprocess.run(
        ["git", "-C", cwd, *args],
        capture_output=True,
        text=True
    )


try:
    data = json.load(sys.stdin)
    command = data.get("tool_input", {}).get("command", "")
    cwd = data.get("cwd", ".")

    # Only validate PR creation commands
    if "gh pr create" not in command:
        sys.exit(0)

    branch = git(cwd, "branch", "--show-current").stdout.strip()

    if branch in ("main", "master", "dev"):
        raise Exception(
            "You are on a base branch. Create a feature branch first."
        )

    # Check for uncommitted or unstaged changes
    status = git(cwd, "status", "--porcelain").stdout.strip()

    if status:
        raise Exception(
            "Uncommitted changes detected. Stage and commit your changes first."
        )

    # Check remote tracking branch
    upstream = git(
        cwd, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}"
    )

    if upstream.returncode != 0:
        raise Exception(
            "Your local branch has no remote upstream. Push it first."
        )

    # Check whether local commits have been pushed
    ahead = git(cwd, "rev-list", "--count", "@{u}..HEAD")

    if ahead.returncode != 0 or ahead.stdout.strip() == "0":
        raise Exception(
            "No unpushed commits found. Verify your branch and push."
        )

    sys.exit(0)

except Exception as e:
    print(f"PR WORKFLOW BLOCKED: {e}", file=sys.stderr)
    sys.exit(2)
