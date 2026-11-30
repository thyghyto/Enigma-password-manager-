"""Janela principal inicial do ENIGMA."""

from PySide6.QtWidgets import QFrame, QLabel, QMainWindow, QHBoxLayout, QVBoxLayout, QWidget

from interface.components.sidebar import Sidebar


class MainWindow(QMainWindow):
    """Estrutura principal da interface."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("ENIGMA — Password Manager")
        self.resize(1100, 700)
        self.setMinimumSize(850, 560)

        central = QWidget()
        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        self.sidebar = Sidebar()
        root_layout.addWidget(self.sidebar)

        content = QFrame()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(36, 32, 36, 32)
        content_layout.setSpacing(12)

        heading = QLabel("Dashboard")
        heading.setStyleSheet("font-size: 23pt; font-weight: 600;")
        description = QLabel("Seu espaço seguro começa aqui.")
        description.setObjectName("muted")

        content_layout.addWidget(heading)
        content_layout.addWidget(description)
        content_layout.addStretch()

        root_layout.addWidget(content, 1)
        self.setCentralWidget(central)
