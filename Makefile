.PHONY: help build up down restart logs shell migrate superuser clean

help:
	@echo "TrustScore Docker Commands"
	@echo "=========================="
	@echo "make build       - Build all containers"
	@echo "make up          - Start all services"
	@echo "make down        - Stop all services"
	@echo "make restart     - Restart all services"
	@echo "make logs        - View logs"
	@echo "make shell       - Open backend shell"
	@echo "make migrate     - Run database migrations"
	@echo "make superuser   - Create Django superuser"
	@echo "make clean       - Remove containers and volumes"
	@echo "make dev         - Start development environment"

build:
	docker-compose build

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

shell:
	docker-compose exec backend sh

migrate:
	docker-compose exec backend python manage.py migrate

superuser:
	docker-compose exec backend python manage.py createsuperuser

clean:
	docker-compose down -v
	docker system prune -f

dev:
	docker-compose -f docker-compose.dev.yml up --build

dev-down:
	docker-compose -f docker-compose.dev.yml down

backup:
	docker-compose exec db pg_dump -U postgres trustscore > backup_$(shell date +%Y%m%d_%H%M%S).sql

restore:
	@read -p "Enter backup file name: " file; \
	docker-compose exec -T db psql -U postgres trustscore < $$file
