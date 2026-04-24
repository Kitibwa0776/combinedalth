# API Summary

Base URL: `http://127.0.0.1:8000/api/v1`

## Auth
- `POST /auth/register/`
- `POST /auth/login/`
- `POST /auth/token/refresh/`
- `POST /auth/logout/`
- `GET/PATCH /auth/profile/`
- `GET /auth/users/`
- `POST /auth/password/change/`
- `POST /auth/password/reset-request/`

## Projects
- `GET/POST /projects/`
- `GET/PATCH/DELETE /projects/{id}/`

## Reports
- `GET/POST /reports/`
- `POST /reports/upload/`
- `GET/PATCH/DELETE /reports/{id}/`

## Compliance
- `GET /compliance/results/`
- `GET /compliance/results/{id}/`
- `POST /compliance/results/analyze-report/`

## Workspace
- `GET /workspace/dashboard/`
- `GET /workspace/analytics/`
- `GET /workspace/team/`
- `GET /workspace/help-articles/`
- `GET/POST /workspace/notifications/`
- `POST /workspace/notifications/{id}/mark-read/`
- `GET/PATCH /workspace/settings/`
