# ENIGMA

**ENIGMA** is a local-first password manager built with Python.

The project is currently in its initial scaffolding stage. Its goal is to provide a desktop application with a clean dark-gray interface and an encrypted local vault.

## Planned stack

- Python
- PySide6 — desktop interface
- SQLite — local metadata and encrypted records
- Argon2id — master-password key derivation
- AES-256-GCM — authenticated encryption

## Planned features

- Master-password unlock
- Encrypted local vault
- Multiple credentials for the same service
- Search and categories
- Optional URL and notes for each entry
- Password generator
- Encrypted backup and restore
- Automatic vault locking

## Project structure

```text
ENIGMA/
├── main.py
├── requirements.txt
├── core/                 # Security and vault logic
├── database/             # SQLite access and schema
├── interface/
│   ├── windows/          # Application windows
│   ├── components/       # Reusable UI components
│   └── styles/           # Themes and stylesheets
└── assets/
    └── icons/            # Application icons
```

## Development

Python 3.11 or newer is recommended.

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Security status

**Pre-alpha / not ready for real credentials.**

Do not store real passwords in this application until the encryption, key derivation, vault format, backup and recovery flows have been implemented, reviewed and tested.

The master password must never be stored. Plaintext credentials, database files, encryption keys and backups must never be committed to Git.

## License

License has not been selected yet.
