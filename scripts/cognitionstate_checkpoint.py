"""Thin wrapper: delegates to the cognitionstate CLI (checkpoint)."""

import subprocess
import sys

if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, "-m", "cognitionstate.cli", "checkpoint", *sys.argv[1:]]))
