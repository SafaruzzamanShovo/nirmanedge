# NirmanEdge Engineering Consultants

Django application for NirmanEdge Engineering Consultants. See the [SEO guide](docs/SEO_GUIDE.md), [administrator guide](docs/ADMIN_GUIDE.md), [backend operations](docs/BACKEND.md), [design system](docs/DESIGN_SYSTEM.md) and [public URLs](docs/URL_MAPPING.md).

## Local setup

Use Python 3.13 and Node.js 24. On a fresh checkout without .venv, create it with
`py -3.13 -m venv .venv`. Run in PowerShell from the repository root.

~~~powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) {
    .\.venv\Scripts\python.exe -c "from pathlib import Path; import secrets; Path('.env').open('x').write(Path('.env.example').read_text().replace('DJANGO_SECRET_KEY=', 'DJANGO_SECRET_KEY='+secrets.token_urlsafe(64)))"
}
npm.cmd ci
npm.cmd run build
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_nirmanedge
.\.venv\Scripts\python.exe manage.py setup_roles
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
~~~

Open http://127.0.0.1:8000/ or /admin/ for Unfold. Use manage.py createsuperuser
if staff access is needed. Run `npm run dev` in a second terminal to watch CSS
and JavaScript. Django serves the application. Refresh after rebuilding.
Run `node tests/preview.mjs` with Chrome installed and the server running.

## Verification

~~~powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test
~~~

Start with [AGENTS.md](AGENTS.md) and [progress](docs/PROGRESS.md). The ten [repository skills](.agents/skills) cover design, Django, review and delivery. Invoke `$accessibility-review` for a future enquiry form review. Each folder uses the [Codex skill format](https://learn.chatgpt.com/docs/build-skills).

| Decision | Reference |
| --- | --- |
| What comes next | [Project plan](docs/PROJECT_PLAN.md) |
| What can be published | [Content inventory](docs/CONTENT_INVENTORY.md) |
| How pages should behave | [Design system](docs/DESIGN_SYSTEM.md) |
| How requests and data flow | [Architecture](docs/ARCHITECTURE.md) |
| How to prepare a release | [Deployment](docs/DEPLOYMENT.md) |
| How to host it on Vercel | [Vercel steps](docs/VERCEL.md) |
