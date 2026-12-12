
import json
import sys

# Receive tool information from Claude Code
data = json.load(sys.stdin)

command = data.get("tool_input", {}).get("command", "")

# Detect GitHub PR creation
if "gh pr create" in command:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason":
                "You are about to create a GitHub Pull Request. Do you approve?"
        }
    }))
