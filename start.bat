@echo off
echo ========================================
echo TrustScore Docker Quick Start
echo ========================================
echo.

REM Check if .env exists
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo Please edit .env file with your configuration
    echo Press any key to continue after editing...
    pause
)

echo Starting Docker services...
docker-compose up -d --build

echo.
echo Waiting for services to start...
timeout /t 10 /nobreak

echo.
echo Running database migrations...
docker-compose exec backend python manage.py migrate

echo.
echo ========================================
echo TrustScore is now running!
echo ========================================
echo Frontend: http://localhost
echo Backend API: http://localhost:8000
echo Admin Panel: http://localhost:8000/admin
echo.
echo To create a superuser, run:
echo docker-compose exec backend python manage.py createsuperuser
echo.
echo To view logs:
echo docker-compose logs -f
echo.
echo To stop services:
echo docker-compose down
echo ========================================
pause
