"""Entry point: python3 <plugin folder>/scripts/github <command>. Needs Python 3.9 or later and openssl."""
import os
import sys
from pathlib import Path

from commands import main

sys.exit(main(sys.argv[1:], dict(os.environ), Path.cwd()))
