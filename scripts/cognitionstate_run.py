"""Thin wrapper: delegates to the cognitionstate CLI (run)."""

import subprocess
import sys

if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, "-m", "cognitionstate.cli", "run", *sys.argv[1:]]))
