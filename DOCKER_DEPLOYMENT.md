# TrustScore Docker Deployment Guide

Complete Docker setup for TrustScore with backend, frontend, and PostgreSQL database.

## 📦 Components

- **Backend**: Django REST Framework (Python 3.11)
- **Frontend**: React + Vite + Nginx (Node 20)
- **Database**: PostgreSQL 15 Alpine
- **AI Services**: Integrated with backend

## 🚀 Quick Start

### Production Deployment

```bash
# 1. Clone repository
git clone <repository-url>
cd trustscore

# 2. Create environment file
cp .env.example .env
# Edit .env with your configuration

# 3. Build and start services
docker-compose up -d --build

# 4. Create superuser (optional)
docker-compose exec backend python manage.py createsuperuser

# 5. Access application
# Frontend: http://localhost
# Backend API: http://localhost:8000
# Admin: http://localhost:8000/admin
```

### Development Mode

```bash
# Use development compose file
docker-compose -f docker-compose.dev.yml up --build

# Frontend: http://localhost:3000 (with hot reload)
# Backend: http://localhost:8000 (with auto-reload)
```

## 📋 Environment Variables

Create `.env` file in project root:

```env
# Database
DB_NAME=trustscore
DB_USER=postgres
DB_PASSWORD=your-secure-password
DB_HOST=db
DB_PORT=5432

# Django
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com

# Frontend
VITE_API_URL=http://localhost:8000
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                   Nginx (Port 80)               │
│              Frontend + API Proxy               │
└────────────────┬────────────────────────────────┘
                 │
                 ├─→ Static Files (React Build)
                 │
                 └─→ /api/* → Backend (Port 8000)
                              │
                              ├─→ Django REST API
                              ├─→ AI Services
                              └─→ PostgreSQL (Port 5432)
```

## 🐳 Docker Services

### Database (PostgreSQL)
- **Image**: postgres:15-alpine
- **Port**: 5432
- **Volume**: postgres_data
- **Health Check**: pg_isready

### Backend (Django)
- **Build**: ./backend/Dockerfile
- **Port**: 8000
- **Workers**: 3 Gunicorn workers
- **Volumes**: 
  - Backend code
  - AI services
  - Static files

### Frontend (React + Nginx)
- **Build**: Multi-stage (Node build + Nginx serve)
- **Port**: 80
- **Features**:
  - Production optimized build
  - Gzip compression
  - API proxy to backend

## 📝 Docker Commands

### Start Services
```bash
# Production
docker-compose up -d

# Development
docker-compose -f docker-compose.dev.yml up

# Rebuild
docker-compose up -d --build
```

### Stop Services
```bash
docker-compose down

# Remove volumes
docker-compose down -v
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Execute Commands
```bash
# Django migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# Django shell
docker-compose exec backend python manage.py shell

# Database shell
docker-compose exec db psql -U postgres -d trustscore

# Backend shell
docker-compose exec backend sh

# Frontend shell
docker-compose exec frontend sh
```

### Database Management
```bash
# Backup database
docker-compose exec db pg_dump -U postgres trustscore > backup.sql

# Restore database
docker-compose exec -T db psql -U postgres trustscore < backup.sql

# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec backend python manage.py migrate
```

## 🔧 Configuration Files

### Backend Dockerfile
```dockerfile
FROM python:3.11-slim
WORKDIR /app
RUN apt-get update && apt-get install -y postgresql-client
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "trustscore_api.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
```

### Frontend Dockerfile (Production)
```dockerfile
# Build stage
FROM node:20-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Serve stage
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Nginx Configuration
```nginx
server {
    listen 80;
    root /usr/share/nginx/html;
    
    location / {
        try_files $uri $uri/ /index.html;
    }
    
    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
    }
}
```

## 🔒 Security Best Practices

1. **Change Default Passwords**
   ```bash
   # Generate secure secret key
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

2. **Use Environment Variables**
   - Never commit `.env` file
   - Use `.env.example` as template

3. **Production Settings**
   - Set `DEBUG=False`
   - Configure `ALLOWED_HOSTS`
   - Use strong `SECRET_KEY`
   - Use secure database password

4. **Network Security**
   - Services communicate via internal network
   - Only expose necessary ports
   - Use HTTPS in production (add SSL)

## 📊 Resource Requirements

### Minimum
- CPU: 2 cores
- RAM: 4GB
- Disk: 10GB

### Recommended
- CPU: 4 cores
- RAM: 8GB
- Disk: 20GB

## 🐛 Troubleshooting

### Database Connection Failed
```bash
# Check database is running
docker-compose ps db

# Check database logs
docker-compose logs db

# Verify connection
docker-compose exec backend python manage.py dbshell
```

### Backend Not Starting
```bash
# Check logs
docker-compose logs backend

# Run migrations manually
docker-compose exec backend python manage.py migrate

# Check environment variables
docker-compose exec backend env
```

### Frontend Build Failed
```bash
# Check logs
docker-compose logs frontend

# Rebuild frontend
docker-compose up -d --build frontend

# Check nginx config
docker-compose exec frontend nginx -t
```

### Port Already in Use
```bash
# Change ports in docker-compose.yml
ports:
  - "8080:80"    # Frontend
  - "8001:8000"  # Backend
  - "5433:5432"  # Database
```

## 🔄 Updates and Maintenance

### Update Application
```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose down
docker-compose up -d --build

# Run migrations
docker-compose exec backend python manage.py migrate
```

### Update Dependencies
```bash
# Backend
docker-compose exec backend pip install -r requirements.txt

# Frontend
docker-compose exec frontend npm install

# Rebuild images
docker-compose up -d --build
```

### Clean Up
```bash
# Remove unused images
docker image prune -a

# Remove unused volumes
docker volume prune

# Remove everything
docker system prune -a --volumes
```

## 📈 Monitoring

### Health Checks
```bash
# Check service health
docker-compose ps

# Database health
docker-compose exec db pg_isready -U postgres

# Backend health
curl http://localhost:8000/api/

# Frontend health
curl http://localhost/
```

### Resource Usage
```bash
# View resource usage
docker stats

# Specific service
docker stats trustscore-backend
```

## 🚀 Production Deployment

### AWS/Cloud Deployment
1. Use managed PostgreSQL (RDS)
2. Use container orchestration (ECS/EKS)
3. Add load balancer
4. Configure auto-scaling
5. Set up monitoring (CloudWatch)
6. Configure backups

### SSL/HTTPS
Add to nginx.conf:
```nginx
server {
    listen 443 ssl;
    ssl_certificate /etc/ssl/cert.pem;
    ssl_certificate_key /etc/ssl/key.pem;
    # ... rest of config
}
```

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/stable/howto/deployment/checklist/)
- [Nginx Documentation](https://nginx.org/en/docs/)

## 📄 License

Part of TrustScore project
