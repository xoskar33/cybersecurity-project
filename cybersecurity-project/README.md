# Todo List

Cyber Security Base 2026 project.

Simple Todo application made with Python, Django and SQLite.
Users can register, log in, add tasks, complete tasks and delete tasks.

The project uses the OWASP Top 10 list from 2021.

## Installation

Python 3.13 is used in this project.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Mac and Linux:

```bash
source .venv/bin/activate
```

Activate on Windows (Command Prompt):

```bash
.venv\Scripts\activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

Run migrations and start the server:

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

Register a test user to use the application.

## Screenshots

Before and after screenshots are in the screenshots folder.

## Security
This project contains intentional security flaws.
Only run the application locally.
