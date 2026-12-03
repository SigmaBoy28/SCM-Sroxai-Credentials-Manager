#  SCM — Sroxai Credentials Manager

**SCM (Sroxai Credentials Manager)** is a lightweight, CLI-based personal password vault built in Python. It combines SHA-256 master authentication, PBKDF2 key derivation, and symmetric Fernet encryption to store and retrieve credentials locally in an SQLite database.

---

##  Features

* **Automated One-Step Setup (`setup.py`):** Automatically installs dependencies, initializes the SQLite database (`vault.db`), and generates your local `config.json` with a SHA-256 hashed master password.
* **Master Login Authentication:** Verifies user identity against `config.json` with hidden terminal password input (`getpass`).
* **Strong Symmetric Encryption:** Derives unique 32-byte encryption keys using `PBKDF2HMAC` (SHA-256, 480,000 iterations) and encrypts passwords using `Fernet` (AES-128-CBC + HMAC).
* **Per-Entry Encryption Keys:** Each saved credential is encrypted using its own custom key, ensuring a single compromised key never exposes the rest of the vault.
* **Local SQLite Storage:** Stores account names, encrypted password tokens, and creation timestamps in `vault.db`.
* **Color-Coded CLI:** Styled terminal prompts and real-time status feedback powered by `colorama`.

---

##  Project Structure

```text
├── core.py         # Main credential manager application (login, encryption, save & load menus)
├── setup.py        # First-time setup script (installs libraries, creates DB & config.json)
├── config.json     # Local master username & SHA-256 password hash (auto-generated, git-ignored)
├── vault.db        # Local SQLite encrypted credential database (auto-generated, git-ignored)
└── .gitignore      # Prevents sensitive local files and virtual environments from being tracked
```

---

##  Getting Started

### 1. Run First-Time Setup
Run `setup.py` to install required packages (`cryptography`, `colorama`), create the `credentials` table inside `vault.db`, and set up your master login credentials in `config.json`:

```bash
python setup.py
```

### 2. Launch SCM
Start the credential manager:

```bash
python main.py
```

---

##  Usage Guide

* **Authentication:** Enter your configured username and hidden master password at the login prompt.
* **Save Credentials:** Provide an account `NAME`, a custom encryption `KEY`, and the `PASSWORD`. Confirm with `y` or `yes` to encrypt and store the entry in `vault.db`.
* **Load Credentials:** View all stored account names, select the target `NAME`, and enter the matching `KEY` to decrypt and display your password.
* **Exit Menus:** Type `exit` at any `NAME`, `KEY`, or `PASSWORD` prompt to safely leave the current menu.

---

##  Security Notes

* **Zero Plaintext Passwords:** Both your master password (in `config.json`) and stored credentials (in `vault.db`) are hashed or encrypted before being written to disk.
* **Key Responsibility:** Individual entry keys are never saved in the database. If you forget the custom `KEY` used to encrypt an entry, that password cannot be decrypted.
* **Repository Privacy:** `config.json` and `vault.db` are excluded in `.gitignore` so your personal vault remains strictly local.
