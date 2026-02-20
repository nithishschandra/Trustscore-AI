#!/bin/bash

echo "========================================"
echo "TrustScore Docker Quick Start"
echo "========================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "Please edit .env file with your configuration"
    echo "Press Enter to continue after editing..."
    read
fi

echo "Starting Docker services..."
docker-compose up -d --build

echo ""
echo "Waiting for services to start..."
sleep 10

echo ""
echo "Running database migrations..."
docker-compose exec backend python manage.py migrate

echo ""
echo "========================================"
echo "TrustScore is now running!"
echo "========================================"
echo "Frontend: http://localhost"
echo "Backend API: http://localhost:8000"
echo "Admin Panel: http://localhost:8000/admin"
echo ""
echo "To create a superuser, run:"
echo "docker-compose exec backend python manage.py createsuperuser"
echo ""
echo "To view logs:"
echo "docker-compose logs -f"
echo ""
echo "To stop services:"
echo "docker-compose down"
echo "========================================"
