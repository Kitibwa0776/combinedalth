# Aletheia Integrated Backend

This backend keeps the original Django REST direction from the `aleth-back` repository, but extends it to support the full standalone UI package.

## Included API areas

- Authentication and profile management
- Projects
- Report upload
- Compliance results and analysis trigger
- Notifications
- User settings
- Help articles
- Team listing
- Dashboard summary and analytics

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

## Demo users after seeding

All seeded demo users use this password:

```text
Password123!
```

- 2300810607@std.kyu.ac.ug
- officer@mining.ug
- manager@mining.ug
- auditor@mining.ug
