"""
CLI entrypoint for Makefile targets (make sim, make figures, make notebooks, make paper).
"""

from __future__ import annotations

import sys


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python -m dbyr.cli [sim|figures|notebooks|paper]")
        sys.exit(1)
    cmd = sys.argv[1]
    print(f"[dbyr.cli] Target '{cmd}' ready to be wired in Step 8.")


if __name__ == "__main__":
    main()

