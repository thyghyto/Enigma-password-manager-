# ENIGMA

**ENIGMA** é um gerenciador de senhas desktop, desenvolvido em Python e pensado para funcionar localmente, sem depender de uma conta ou serviço em nuvem.

O projeto está em desenvolvimento inicial. Atualmente, possui uma janela desktop em PySide6 com Dashboard, menu lateral e tema escuro em grafite. A navegação e o cofre ainda são elementos iniciais; o armazenamento de credenciais ainda não foi implementado.

> **Aviso de segurança:** esta versão ainda NÃO é adequada para armazenar senhas reais. O cofre, a criptografia e o fluxo de desbloqueio ainda não foram implementados.

## Tecnologias

- **Python 3.11+** — linguagem principal
- **PySide6** — interface gráfica desktop
- **SQLite** — banco de dados local (planejado)
- **argon2-cffi** — derivação de chave com Argon2id (planejado)
- **cryptography** — criptografia autenticada (planejado)

## Funcionalidades planejadas

- Tela de desbloqueio com senha mestra
- Cofre local com dados criptografados
- Várias contas para o mesmo serviço
- Pesquisa e categorias
- Campos de serviço, usuário/e-mail, senha, URL e observações
- Gerador de senhas
- Bloqueio automático do cofre
- Backup e restauração criptografados
- Distribuição como aplicativo executável para Windows (.exe)

## Estrutura do projeto

```text
ENIGMA/
├── main.py
├── requirements.txt
├── core/                 # Lógica de segurança e do cofre
├── database/             # Banco SQLite e operações de dados
├── interface/
│   ├── windows/          # Janelas da aplicação
│   ├── components/       # Componentes reutilizáveis
│   └── styles/           # Tema e estilos visuais
└── assets/
    └── icons/            # Ícones
```

## Instalação e execução

### Linux Mint / Ubuntu

1. Abra o terminal na pasta do projeto.
2. Instale os pacotes de sistema necessários:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip libxcb-cursor0
```

O pacote `libxcb-cursor0` fornece uma dependência do plugin gráfico XCB do Qt. Em algumas instalações Linux, sem ele o PySide6 pode falhar ao iniciar a interface.

3. Crie um ambiente virtual Python:

```bash
python3 -m venv .venv
```

4. Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

5. Instale as bibliotecas Python do projeto:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

6. Inicie o ENIGMA:

```bash
python main.py
```

Sempre que abrir um novo terminal para trabalhar no projeto, entre na pasta do ENIGMA e ative novamente o ambiente:

```bash
source .venv/bin/activate
```

### Windows

A execução pelo código-fonte também requer Python 3.11 ou superior.

No terminal aberto na pasta do projeto, crie e ative um ambiente virtual:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale as dependências e execute:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Dependências Python

As bibliotecas instaladas pelo `requirements.txt` são:

| Biblioteca | Uso |
|---|---|
| `PySide6` | Interface gráfica |
| `cryptography` | Recursos criptográficos planejados |
| `argon2-cffi` | Derivação de chave com Argon2id planejada |

As dependências do sistema operacional, como `libxcb-cursor0` no Linux, não são instaladas pelo pip e precisam ser instaladas separadamente.

## Futuro executável Windows (.exe)

A intenção é disponibilizar o ENIGMA como um aplicativo Windows executável, para que seja possível abrir o programa sem instalar Python manualmente.

A etapa de empacotamento será feita futuramente, provavelmente com **PyInstaller**. O executável será gerado e testado em ambiente Windows; o processo de build e os arquivos necessários serão documentados quando essa etapa começar.

O pacote .exe não substitui os cuidados de segurança do aplicativo: o cofre e a criptografia precisam estar implementados e testados antes de uma versão de uso real.

## Segurança

**Status atual: protótipo inicial / não usar com credenciais reais.**

Antes de armazenar senhas reais, ainda será necessário implementar e revisar a senha mestra, a derivação de chaves, a criptografia autenticada dos dados, o bloqueio do cofre, os backups e a recuperação.

- A senha mestra não deve ser armazenada.
- Senhas em texto puro, bancos de dados locais, chaves e backups nunca devem ser enviados ao Git.
- Use apenas dados fictícios durante o desenvolvimento inicial.

## Desenvolvimento

O ENIGMA está em construção. Recursos, estrutura e documentação podem mudar ao longo do desenvolvimento.

## Licença

Ainda não definida.
