"""Painel inicial do ENIGMA."""

from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)


class StatCard(QFrame):
    """Cartão compacto para exibir um indicador do painel."""

    def __init__(self, title: str, value: str, detail: str, parent=None):
        super().__init__(parent)
        self.setObjectName("statCard")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(8)

        title_label = QLabel(title.upper())
        title_label.setObjectName("cardEyebrow")

        value_label = QLabel(value)
        value_label.setObjectName("cardValue")

        detail_label = QLabel(detail)
        detail_label.setObjectName("muted")
        detail_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addWidget(detail_label)


class Dashboard(QWidget):
    """Visão geral do aplicativo enquanto o cofre é desenvolvido."""

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(22)

        eyebrow = QLabel("VISÃO GERAL")
        eyebrow.setObjectName("eyebrow")

        heading = QLabel("Dashboard")
        heading.setObjectName("pageTitle")

        description = QLabel(
            "Acompanhe o estado do seu espaço privado."
        )
        description.setObjectName("muted")

        layout.addWidget(eyebrow)
        layout.addWidget(heading)
        layout.addWidget(description)

        cards = QGridLayout()
        cards.setHorizontalSpacing(14)
        cards.setVerticalSpacing(14)

        cards.addWidget(
            StatCard(
                "Credenciais",
                "0",
                "Nenhuma credencial adicionada.",
            ),
            0,
            0,
        )
        cards.addWidget(
            StatCard(
                "Estado do cofre",
                "Não configurado",
                "O armazenamento seguro ainda está em desenvolvimento.",
            ),
            0,
            1,
        )
        cards.addWidget(
            StatCard(
                "Proteção",
                "Inativa",
                "A criptografia e a senha mestra ainda não foram implementadas.",
            ),
            0,
            2,
        )
        layout.addLayout(cards)

        activity_card = QFrame()
        activity_card.setObjectName("sectionCard")
        activity_layout = QVBoxLayout(activity_card)
        activity_layout.setContentsMargins(20, 18, 20, 18)
        activity_layout.setSpacing(10)

        activity_title = QLabel("Atividade recente")
        activity_title.setObjectName("sectionTitle")

        empty_title = QLabel("Nada por aqui ainda")
        empty_title.setObjectName("emptyTitle")

        empty_description = QLabel(
            "Quando o cofre estiver implementado, suas atividades recentes "
            "aparecerão nesta área."
        )
        empty_description.setObjectName("muted")
        empty_description.setWordWrap(True)

        activity_layout.addWidget(activity_title)
        activity_layout.addSpacing(12)
        activity_layout.addWidget(empty_title)
        activity_layout.addWidget(empty_description)

        layout.addWidget(activity_card)

        notice = QLabel(
            "VERSÃO EM DESENVOLVIMENTO  •  NÃO ARMAZENE SENHAS REAIS"
        )
        notice.setObjectName("notice")
        layout.addWidget(notice)
        layout.addStretch()
