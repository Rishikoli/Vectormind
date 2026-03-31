# VectorMind Deployment Guide 🚀

## 1. Local Production (Docker Compose)
To run the full stack in an isolated, production-grade environment:

```bash
# From the root directory
docker-compose up --build
```
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000

## 2. Cloud Run Deployment
If you have billing enabled on your GCP project:

### Backend
```bash
cd backend
gcloud run deploy vectormind-backend --source . --region asia-south1 --allow-unauthenticated
```

### Frontend
Update the backend URL in frontend code, then:
```bash
cd frontend
gcloud run deploy vectormind-frontend --source . --region asia-south1 --allow-unauthenticated
```

## 3. Configuration
Ensure your `backend/.env` has a valid `GOOGLE_API_KEY` and `GOOGLE_CLOUD_PROJECT`.
