# CodeQuest AI

A learning platform for Python, HTML, CSS, JavaScript, Django and MySQL: lessons, quizzes, practice editors and interview questions.

## Folders

| Path | What it holds |
| --- | --- |
| `frontend/` | HTML templates, CSS, JavaScript and images |
| `backend/` | Django project: settings, models, views, tests |
| `build.sh`, `render.yaml` | Render deployment |
| `.env.example` | Settings to copy into `.env` |

Django serves the frontend, so the two folders run as **one** application.

## Run it locally

You need Python 3.14. Install Node.js too if you want the JavaScript checker to work.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements-local.txt
copy .env.example .env      # then set your MySQL password, or USE_MYSQL=0 for SQLite
python backend/manage.py migrate
python backend/manage.py seed_data
python backend/manage.py runserver
```

Open http://127.0.0.1:8000. Password reset emails are printed in the terminal.

If you use SQLite, `pip install -r backend/requirements.txt` is enough.

## Tests

```powershell
python backend/manage.py test core
```

## Deploy to Render

1. Create a free PostgreSQL database at [Neon](https://neon.com) in the **Singapore** region and copy its connection string.
2. For password reset emails, create a [Brevo](https://www.brevo.com) account, verify a sender address and create an SMTP key.
3. In Render, choose **New > Blueprint** and select this repository. Render reads `render.yaml`.
4. Fill in the values it asks for:

| Variable | Value |
| --- | --- |
| `DATABASE_URL` | Neon connection string |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD` | First admin account, created during the build. A weak password stops the build |
| `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` | Brevo SMTP login and SMTP key |
| `DEFAULT_FROM_EMAIL` | The sender address you verified in Brevo |

Until all the email values are set, the "Forgot password?" link stays hidden.

Leave Render's **Root Directory** blank, because the app needs both folders.

Each deploy installs packages, collects static files and runs migrations. Course content is added only when the database is empty, so edits made in `/admin` are kept. To load updated content from the code, set `RESEED_CONTENT=1` for one deploy and then remove it. This overwrites edits to the built-in lessons and deletes extra lessons added to those courses.

For a custom domain, set `ALLOWED_HOSTS` to the domain name.
