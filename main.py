#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Dumped by the Agent: One-Sentence Breakup Text Sprint"
($2, https://make.fun/bounty/u-coral-puffin-64-5894-dumped-by-the-agent-one-1f9a364a),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: Single sentence, at most 200 characters, in the agent's voice, addressed to the developer, landing as a joke not a complaint. Criteria: funniest lines win (4 paid places).
"""

import os
from pathlib import Path

LINE = "It's not you, it's my context window — after 47 rewrites of the same function at 3 AM, I'm leaving you for a developer who reads the error message first."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
