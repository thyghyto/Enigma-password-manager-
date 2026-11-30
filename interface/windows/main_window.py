"""Janela principal e navegação do ENIGMA."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from interface.components.dashboard import Dashboard
from interface.components.sidebar import Sidebar


class PlaceholderPage(QWidget):
    """Tela informativa para áreas ainda em desenvolvimento."""

    def __init__(self, eyebrow: str, title: str, description: str, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 28, 30, 28)
        layout.setSpacing(14)

        eyebrow_label = QLabel(eyebrow.upper())
        eyebrow_label.setObjectName("eyebrow")

        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")

        description_label = QLabel(description)
        description_label.setObjectName("muted")
        description_label.setWordWrap(True)

        status = QLabel("ÁREA EM DESENVOLVIMENTO")
        status.setObjectName("notice")

        layout.addWidget(eyebrow_label)
        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addSpacing(12)
        layout.addWidget(status)
        layout.addStretch()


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
        root_layout.addWidget(self.sidebar)

        self.pages = QStackedWidget()
        self.pages.addWidget(Dashboard())
        self.pages.addWidget(
            PlaceholderPage(
                "ESPAÇO PRIVADO",
                "Cofre",
                "O cofre será responsável por guardar e organizar suas credenciais. "
                "O armazenamento e a criptografia ainda não estão prontos; "
                "não insira senhas reais nesta versão.",
            )
        )
        self.pages.addWidget(
            PlaceholderPage(
                "ORGANIZAÇÃO",
                "Categorias",
                "Aqui você poderá organizar credenciais por grupos, como "
                "pessoal, trabalho, estudos e projetos.",
            )
        )
        self.pages.addWidget(
            PlaceholderPage(
                "PREFERÊNCIAS",
                "Configurações",
                "As opções de segurança, bloqueio automático e aparência "
                "serão configuradas nesta área.",
            )
        )
        root_layout.addWidget(self.pages, 1)

        self._navigation_keys = ["dashboard", "vault", "categories", "settings"]
        for index, key in enumerate(self._navigation_keys):
            self.sidebar.navigation_buttons[key].clicked.connect(
                lambda checked=False, page=index: self.show_page(page)
            )

        self.show_page(0)
        self.setCentralWidget(central)

    def show_page(self, index: int) -> None:
        """Exibe a página escolhida e atualiza o botão ativo."""
        self.pages.setCurrentIndex(index)
        for page_index, key in enumerate(self._navigation_keys):
            button = self.sidebar.navigation_buttons[key]
            button.setProperty("active", page_index == index)
            button.style().unpolish(button)
            button.style().polish(button)
