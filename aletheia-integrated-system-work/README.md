# Aletheia Integrated System

This package merges the standalone `aletheia-frontend-ui` experience with a Django REST backend shaped to support the frontend pages directly.

## Structure

- `frontend/` – React + Vite client
- `backend/` – Django REST API

## Recommended setup order

### 1) Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

### 2) Frontend

Open a new terminal:

```bash
cd frontend
npm install
printf 'VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1\n' > .env
npm run dev
```

## Demo login after seeding

- Email: `2300810607@std.kyu.ac.ug`
- Password: `Password123!`

The same password works for the other seeded demo users too.
