# Django REST API Setup Guide

## Quick Start

### 1. Install Dependencies
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
copy .env.example .env
# Edit .env with your database credentials
```

### 3. Setup Database
```bash
# Make sure PostgreSQL is running
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 5. Run Server
```bash
python manage.py runserver
```

Server will start at: `http://localhost:8000`

### 6. Test API
```bash
# In a new terminal
python test_api.py
```

## API Endpoints

- **POST** `/api/trustscore/register/` - Register new user
- **POST** `/api/auth/login/` - Get JWT token
- **POST** `/api/trustscore/profile/submit/` - Submit profile text
- **POST** `/api/trustscore/score/calculate/` - Calculate trust score
- **GET** `/api/trustscore/score/breakdown/` - Get detailed breakdown
- **GET** `/api/trustscore/profile/` - Get current profile

See `API_DOCS.md` for detailed documentation.

## Admin Panel

Access at: `http://localhost:8000/admin`

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check `.env` database credentials

### Import Error for AI modules
- Ensure `ai/` directory is in the correct location
- Check Python path in `scoring.py`

### JWT Token Expired
- Request new token using `/api/auth/login/`
- Or refresh using `/api/auth/refresh/`
