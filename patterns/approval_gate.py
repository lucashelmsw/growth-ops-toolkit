"""
Human-approval gate for agent actions. Generic starter.

Low-risk actions run automatically. Anything else waits for a human decision.
Every decision is appended to an audit log (JSON lines).
"""
import json, time

RISK = {            # edit to match your agents' actions
    "read": "low",
    "draft": "low",
    "send_email": "high",
    "spend_money": "high",
    "delete": "high",
}

def ask_human(action: str, detail: str) -> bool:
    # Swap for Slack, push notification, or a web UI.
    return input(f"Approve {action}? {detail} [y/N] ").strip().lower() == "y"

def gate(action: str, detail: str, run, log_path="audit.jsonl", ask=ask_human):
    risk = RISK.get(action, "high")        # unknown actions default to high
    approved = True if risk == "low" else ask(action, detail)
    with open(log_path, "a") as f:
        f.write(json.dumps({"t": time.time(), "action": action, "risk": risk,
                            "detail": detail, "approved": approved}) + "\n")
    return run() if approved else None
