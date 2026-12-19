"""PyInstaller entry point for the standalone desktop application."""

from ansys_journal_studio.gui.app import main

if __name__ == "__main__":
    raise SystemExit(main())
