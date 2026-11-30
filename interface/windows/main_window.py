"""Janela principal do ENIGMA."""

from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QWidget

from interface.components.dashboard import Dashboard
from interface.components.sidebar import Sidebar


class MainWindow(QMainWindow):
    """Janela principal da aplicação."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("ENIGMA — Password Manager")
        self.resize(1180, 760)
        self.setMinimumSize(900, 620)

        central = QWidget()
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        self.sidebar = Sidebar()
        self.sidebar.navigation_buttons["dashboard"].setProperty("active", True)
        root_layout.addWidget(self.sidebar)

        self.dashboard = Dashboard()
        root_layout.addWidget(self.dashboard, 1)

        self.setCentralWidget(central)
