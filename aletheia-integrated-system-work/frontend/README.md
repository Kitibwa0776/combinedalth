# Aletheia Integrated Frontend

This frontend started from the standalone mock UI package and is now wired to the backend API.

## Environment

Create a `.env` file in this folder:

```bash
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

## Run

```bash
npm install
npm run dev
```

## Notes

- The mock API layer has been removed from the active app flow.
- Login, register, projects, upload, analytics, notifications, help, settings, and admin all use the backend.
- Seed the backend first to get the demo accounts.
