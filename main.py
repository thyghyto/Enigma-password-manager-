"""ENIGMA — local-first password manager.

Application entry point.
"""

import sys

from PySide6.QtWidgets import QApplication

from interface.styles.theme import application_stylesheet
from interface.windows.main_window import MainWindow


def main() -> int:
    """Create and run the ENIGMA desktop application."""
    app = QApplication(sys.argv)
    app.setApplicationName("ENIGMA")
    app.setOrganizationName("ENIGMA")
    app.setStyleSheet(application_stylesheet())

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
