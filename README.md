# 🅿️ PARKSHIELD

**Smart Parking Management System | Admin Login Prototype**

PARKSHIELD is a Python desktop project built with **Tkinter** and **MySQL**. This repository contains a working *admin-login implementation* once a MySQL database is configured. It is a foundation for a larger parking management system, **not yet a complete parking-management app**.

## Features implemented

- Tkinter admin login UI with a masked password field.
- Form validation and user-friendly success/failure messages.
- Parameterized MySQL query to look up usernames.
- Salted PBKDF2-SHA256 password verification (no plaintext passwords in the database).
- Database credentials loaded from a local `.env` or environment variables.
- Database setup and interactive admin account creation scripts.
- Local unit tests for password verification and login queries.

## Tech stack

Python 3 · Tkinter · MySQL · `mysql-connector-python` · `python-dotenv`

## Project files

```text
PARKSHIELD/
├── adminlogin.py          # Tkinter login GUI
├── auth.py                # Password hashing and authentication
├── db.py                  # Database connection configuration
├── setup_db.py            # Create admins table
├── create_admin.py        # Interactive admin account creation
├── tests/test_auth.py     # Unit tests (no database needed)
├── requirements.txt
├── .env.example           # Safe placeholders only
├── .gitignore
├── PUBLISHING_CHECKLIST.md
└── README.md
```

## Local setup

1. Install **Python 3**, **MySQL Server**, and Tkinter (Tkinter often comes with Python, but depends on the platform).
2. Open a terminal in the project directory and install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. In MySQL, create a database called `project` (or use your preferred name). Create a *dedicated* database user that can read and insert records and create the setup table, rather than connecting as MySQL `root`. Use your MySQL administration tools to grant appropriate permissions. Database/user creation is intentionally not automated because privileges and server policies vary.
4. Copy `.env.example` to `.env` and replace the placeholders with the real server address, port, database name, dedicated username, and password. **Never commit `.env`.**
5. Create the table and your first admin account:

   ```bash
   python setup_db.py
   python create_admin.py
   ```

6. Launch the app:

   ```bash
   python adminlogin.py
   ```

The app verifies the credentials against the `admins` table. A successful login currently displays a confirmation message; parking management screens have *not* been implemented in the supplied module.

## Testing

```bash
python -m unittest discover -s tests
```

These tests exercise authentication logic with an in-memory fake connection. **They do not test a real MySQL server or the graphical interface.** Also verify those locally before publishing as a demonstrated working build.

## Screenshots

For a professional GitHub/LinkedIn showcase, add real screenshots from your application to a `screenshots/` directory and reference them here. No screenshot has been fabricated.

## Security notes

- Store credentials in `.env` locally or in system environment variables, not committed Python files.
- Admin passwords are stored as salted PBKDF2-SHA256 hashes rather than plaintext.
- If database credentials were ever committed to GitHub or made public, revoke/rotate them and inspect Git history before republishing.
- This is an educational prototype. It does not provide rate limiting, account recovery, or role-based authorization. Extend and evaluate these before production use.

## Roadmap

- [x] Credential-free source configuration and safe password storage
- [x] Admin login UI and database-backed authentication code
- [ ] Validate MySQL and GUI on the target machine
- [ ] Parking slots, reservations, availability and billing modules
- [ ] Screenshots and end-to-end tests

## Publishing

See [PUBLISHING_CHECKLIST.md](PUBLISHING_CHECKLIST.md). Replace any placeholder links with your actual GitHub repository URL before sharing on LinkedIn.

---

*PARKSHIELD · Python · Tkinter · MySQL*
