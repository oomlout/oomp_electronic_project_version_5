"""Compatibility entry point for the project-local index."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from action_sync_component_catalog import main

if __name__ == "__main__":
    main()
