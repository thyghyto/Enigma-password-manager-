"""Barra lateral de navegação do ENIGMA."""

from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout


class Sidebar(QFrame):
    """Menu lateral inicial da aplicação."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setFixedWidth(220)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 22, 16, 16)
        layout.setSpacing(10)

        logo = QLabel("ENIGMA")
        logo.setStyleSheet("font-size: 19pt; font-weight: 700; letter-spacing: 2px;")
        layout.addWidget(logo)

        subtitle = QLabel("PASSWORD MANAGER")
        subtitle.setObjectName("muted")
        subtitle.setStyleSheet("font-size: 8pt; letter-spacing: 1px;")
        layout.addWidget(subtitle)
        layout.addSpacing(28)

        self.navigation_buttons = {}
        for key, label in (
            ("dashboard", "Dashboard"),
            ("vault", "Cofre"),
            ("categories", "Categorias"),
            ("settings", "Configurações"),
        ):
            button = QPushButton(label)
            button.setCursor(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.CursorShape.PointingHandCursor)
            self.navigation_buttons[key] = button
            layout.addWidget(button)

        layout.addStretch()
        footer = QLabel("LOCAL • OFFLINE")
        footer.setObjectName("muted")
        footer.setStyleSheet("font-size: 8pt; letter-spacing: 1px;")
        layout.addWidget(footer)
