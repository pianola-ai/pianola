"""Entry point: python3 <plugin folder>/scripts/jira <command>. Needs only Python 3.9 or later."""
import os
import sys
from pathlib import Path

from cli import main

sys.exit(main(sys.argv[1:], dict(os.environ), Path.cwd()))
