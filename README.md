# TrustScore - AI-Powered Web Application

## Project Structure

```
trustscore/
├── frontend/          # React + Vite + Tailwind
├── backend/           # Django REST Framework
├── ai/                # AI/ML models and services
└── deployment/        # Docker configurations
```

## 🚀 Quick Start with Docker

### Prerequisites
- Docker Desktop installed
- Docker Compose installed

### Start Application

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Manual:**
```bash
# 1. Create environment file
cp .env.example .env

# 2. Start services
docker-compose up -d --build

# 3. Run migrations
docker-compose exec backend python manage.py migrate

# 4. Create superuser (optional)
docker-compose exec backend python manage.py createsuperuser
```

### Access Application
- **Frontend**: http://localhost
- **Backend API**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

## 📦 Manual Setup (Without Docker)

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 🐳 Docker Commands

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Restart services
docker-compose restart

# Clean up
docker-compose down -v
```

## 📚 Documentation

- [Docker Deployment Guide](DOCKER_DEPLOYMENT.md)
- [Backend API Documentation](backend/API_DOCS.md)
- [AI Services Documentation](ai/README.md)
- [Frontend Documentation](frontend/README.md)

## Tech Stack

- **Frontend**: React, Vite, Tailwind CSS, Axios, Chart.js
- **Backend**: Django REST Framework, PostgreSQL, JWT Auth
- **AI**: HuggingFace Transformers, Scikit-learn
- **Deployment**: Docker, Docker Compose, Nginx

## Features

### AI-Powered Analysis
- ✅ Sentiment Analysis
- ✅ Skill Extraction (60+ technical skills)
- ✅ AI-Generated Text Detection
- ✅ Topic Modeling & Domain Detection
- ✅ Comprehensive TrustScore Calculation

### Dashboard
- ✅ Circular Score Meter
- ✅ Radar Chart Visualization
- ✅ Component Breakdown
- ✅ Real-time Analysis
- ✅ Responsive Design

## Environment Variables

Create `.env` file:

```env
# Database
DB_NAME=trustscore
DB_USER=postgres
DB_PASSWORD=your-password

# Django
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1

# Frontend
VITE_API_URL=http://localhost:8000
```

## Project Status

✅ Backend API - Complete
✅ AI Services - Complete
✅ Frontend Dashboard - Complete
✅ Docker Deployment - Complete

## License

MIT License
