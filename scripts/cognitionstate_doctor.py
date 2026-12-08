"""Thin wrapper: delegates to the cognitionstate CLI (doctor)."""

import subprocess
import sys

if __name__ == "__main__":
    sys.exit(subprocess.call([sys.executable, "-m", "cognitionstate.cli", "doctor", *sys.argv[1:]]))
