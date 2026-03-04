# TaskManager

A production-ready Django + PostgreSQL task management system built as a coursework project for **Distributed Systems and Cloud Computing**.

---

## Architecture

```
taskmanager/
├── config/          # Django project settings, URLs, WSGI/ASGI
├── apps/
│   └── core/        # Main application (models, admin, views, tests)
├── requirements.txt
├── .env             # Environment variables (NOT committed to git)
├── .gitignore
└── README.md
```

---

## Models

| Model | Purpose | Relationship |
|-------|---------|-------------|
| `Team` | A named group of users | — |
| `Task` | A unit of work assigned to a user | Many-to-One → `User` |
| `Membership` | Join table between User and Team | Many-to-Many (User ↔ Team) |

---

## Prerequisites

- Python 3.11+
- PostgreSQL 15+

---

## Local Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd taskmanager
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env   # edit values to match your local PostgreSQL setup
```

Required variables:

| Variable | Description |
|----------|-------------|
| `SECRET_KEY` | Django secret key (generate with `django.core.management.utils.get_random_secret_key`) |
| `DEBUG` | `True` for development, `False` for production |
| `DB_NAME` | PostgreSQL database name |
| `DB_USER` | PostgreSQL username |
| `DB_PASSWORD` | PostgreSQL password |
| `DB_HOST` | Database host (default: `localhost`) |
| `DB_PORT` | Database port (default: `5432`) |

### 5. Create the PostgreSQL database

```sql
CREATE DATABASE taskmanager_db;
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Create a superuser

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open [http://localhost:8000/admin/](http://localhost:8000/admin/) to access the admin panel.

---

## Day-by-Day Progress

| Day | Focus |
|-----|-------|
| **Day 1** | Foundation: Django + PostgreSQL, models, admin, git setup |
| Day 2 | Dockerization |
| Day 3+ | API, authentication, distributed features |

---

## License

Academic project — Distributed Systems and Cloud Computing coursework.
# taskmanager
