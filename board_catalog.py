"""Compatibility imports for the board and harvest scripts."""
from pathlib import Path
from boards.definitions.working import definition_files, read_group

CONFIG_DIR = Path(__file__).resolve().parent / "config"
