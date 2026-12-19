# Quiz Master V2 — Multi-User Exam & Quiz Portal

Full-stack quiz management platform built for **IIT Madras BS — Modern Application Development II (MAD-II)**.

## Architecture
- **Backend (`/backend`):** Flask, SQLAlchemy (SQLite), Flask-JWT-Extended, Flask-Mail, Flask-Caching (Redis), Celery + Celery Beat (daily quiz reminders & monthly performance reports + CSV exports).
- **Frontend (`/frontend`):** Vue 3, Vue Router 4, Axios, Chart.js (`vue-chartjs`), Admin & User dashboards.
- **Report:** `quiz master report.pdf`

## Quick Start (Local)
### Backend
```bash
cd backend
cp .env.example .env   # fill in SECRET_KEY, JWT_SECRET_KEY, and SMTP settings
pip install -r requirements.txt
python app.py
```
### Background Worker (optional, requires Redis)
```bash
celery -A celery_worker.celery worker --loglevel=info
celery -A celery_worker.celery beat --loglevel=info
```
### Frontend
```bash
cd frontend
npm install
npm run serve
```

> **Note:** Configure environment variables via `.env`; no credentials are committed in source control.
