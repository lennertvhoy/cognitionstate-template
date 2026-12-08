"""Thin wrapper: delegates to the cognitionstate CLI (benchmark)."""

import subprocess
import sys

if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, "-m", "cognitionstate.cli", "benchmark", *sys.argv[1:]]))
