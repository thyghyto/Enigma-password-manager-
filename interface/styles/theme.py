"""Tema visual do ENIGMA — grafite escuro."""

BACKGROUND = "#171717"
SURFACE = "#202020"
SURFACE_HOVER = "#292929"
BORDER = "#333333"
TEXT_PRIMARY = "#E6E6E6"
TEXT_SECONDARY = "#A0A0A0"
ACCENT = "#B8B8B8"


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
        QPushButton {{
            background-color: {SURFACE};
            color: {TEXT_PRIMARY};
            border: 1px solid {BORDER};
            border-radius: 7px;
            padding: 9px 12px;
            text-align: left;
        }}
        QPushButton:hover {{
            background-color: {SURFACE_HOVER};
        }}
        QLineEdit, QPlainTextEdit, QTextEdit {{
            background-color: {SURFACE};
            border: 1px solid {BORDER};
            border-radius: 7px;
            padding: 8px;
            selection-background-color: #555555;
        }}
        QFrame#sidebar {{
            background-color: {SURFACE};
            border-right: 1px solid {BORDER};
        }}
        QLabel#muted {{
            color: {TEXT_SECONDARY};
        }}
    """
