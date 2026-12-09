"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-architecture": {
        "title": "Workday custom agent: package, preflight, gateway, two clients",
        "subtitle": "SYN-ORG-NORTHLINE. Agent time-off-coverage is delegate-only. Local "
        "stand-ins replace the tenant; no live Workday call and no model call.",
        "rows": [
            {
                "label": "Agent package (agent/time-off-coverage)",
                "color": "gray",
                "boxes": [
                    ("agent", ".agent file", None, "white"),
                    ("skill", ".agentskill files", "read-balance · request-coverage",
                     "white"),
                    ("sec", "Security groups", "ASU · Available To\ndomain policies", "white"),
                ],
            },
            {
                "label": "Deploy path",
                "color": "blue",
                "chain": True,
                "boxes": [
                    ("pre", "Preflight", "prompt-tool check", "yellow"),
                    ("asor", "ASOR v1.2 payload", "local POST/GET stand-in", "blue"),
                    ("gw", "Agent Gateway checks", "token · 5 authorize steps", "purple"),
                ],
            },
            {
                "label": "Runtime clients",
                "color": "green",
                "boxes": [
                    ("act", "Custom Agent Actions client", "timeout · retry · idempotency",
                     "green"),
                    ("mcp", "MCP client", "read_worker · read_balance", "green"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("orc", "Orchestration", "reserve_coverage\nsubmit_business_process",
                     "orange"),
                    ("tr", "Trace store", "tr-0001 · secrets removed\naudit evt-0001",
                     "white"),
                    ("rca", "Root cause", "troubleshooting suite\n34/34 cases", "red"),
                ],
            },
        ],
        "edges": [
            ("agent", "pre", None),
            ("skill", "pre", None),
            ("sec", "pre", None),
            ("gw", "mcp", None),
            ("gw", "act", None),
            ("act", "orc", None),
            ("mcp", "tr", None),
            ("orc", "tr", None),
            ("tr", "rca", None),
        ],
        "notes": [
            "Needs a Workday development tenant: App Hub deploy, live ASOR POST, live Agent "
            "Gateway MCP, Sana and Orchestration Builder export.",
        ],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
