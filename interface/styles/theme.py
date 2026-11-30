"""Tema visual do ENIGMA — grafite escuro."""

BACKGROUND = "#171717"
SURFACE = "#202020"
SURFACE_RAISED = "#242424"
SURFACE_HOVER = "#2D2D2D"
BORDER = "#353535"
TEXT_PRIMARY = "#E8E8E8"
TEXT_SECONDARY = "#A0A0A0"
ACCENT = "#C4C4C4"


def application_stylesheet() -> str:
    """Retorna a folha de estilos global da aplicação."""
    return f"""
        QWidget {{
            background-color: {BACKGROUND};
            color: {TEXT_PRIMARY};
            font-family: "Inter", "Noto Sans", sans-serif;
            font-size: 10pt;
        }}
        QMainWindow {{
            background-color: {BACKGROUND};
        }}
        QFrame#sidebar {{
            background-color: {SURFACE};
            border-right: 1px solid {BORDER};
        }}
        QPushButton {{
            background-color: transparent;
            color: {TEXT_SECONDARY};
            border: 1px solid transparent;
            border-radius: 7px;
            padding: 10px 12px;
            text-align: left;
        }}
        QPushButton:hover {{
            background-color: {SURFACE_HOVER};
            color: {TEXT_PRIMARY};
        }}
        QPushButton[active="true"] {{
            background-color: {SURFACE_HOVER};
            color: {TEXT_PRIMARY};
            border: 1px solid {BORDER};
        }}
        QFrame#statCard, QFrame#sectionCard {{
            background-color: {SURFACE_RAISED};
            border: 1px solid {BORDER};
            border-radius: 10px;
        }}
        QLabel#eyebrow, QLabel#cardEyebrow {{
            color: {TEXT_SECONDARY};
            font-size: 8pt;
            font-weight: 600;
            letter-spacing: 1px;
        }}
        QLabel#pageTitle {{
            color: {TEXT_PRIMARY};
            font-size: 25pt;
            font-weight: 650;
        }}
        QLabel#cardValue {{
            color: {TEXT_PRIMARY};
            font-size: 17pt;
            font-weight: 600;
        }}
        QLabel#sectionTitle {{
            color: {TEXT_PRIMARY};
            font-size: 12pt;
            font-weight: 600;
        }}
        QLabel#emptyTitle {{
            color: {TEXT_PRIMARY};
            font-size: 11pt;
            font-weight: 600;
        }}
        QLabel#muted {{
            color: {TEXT_SECONDARY};
        }}
        QLabel#notice {{
            color: #B8A78D;
            font-size: 8pt;
            font-weight: 600;
            letter-spacing: 0.5px;
            padding: 8px 0;
        }}
        QLineEdit, QPlainTextEdit, QTextEdit {{
            background-color: {SURFACE};
            border: 1px solid {BORDER};
            border-radius: 7px;
            padding: 8px;
            selection-background-color: #555555;
        }}
    """
