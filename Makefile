.PHONY: help install migrations serve test lint format clean docker-build docker-up docker-down

# Variables
PYTHON := python
PIP := pip
DJANGO := $(PYTHON) manage.py
DOCKER_COMPOSE := docker-compose

# Colors for output
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[0;33m
NC := \033[0m # No Color

help:
	@echo "$(GREEN)EduTrack - Available Commands$(NC)"
	@echo ""
	@echo "$(YELLOW)Development:$(NC)"
	@echo "  make install          Install dependencies"
	@echo "  make migrations       Create and apply database migrations"
	@echo "  make serve            Run development server"
	@echo "  make shell            Open Django shell"
	@echo "  make createsuperuser  Create admin user"
	@echo ""
	@echo "$(YELLOW)Testing:$(NC)"
	@echo "  make test             Run all tests"
	@echo "  make test-coverage    Run tests with coverage report"
	@echo "  make lint             Run linting checks"
	@echo ""
	@echo "$(YELLOW)Code Quality:$(NC)"
	@echo "  make format           Format code with black"
	@echo "  make format-sort      Sort imports with isort"
	@echo ""
	@echo "$(YELLOW)Database:$(NC)"
	@echo "  make migrations       Make and apply migrations"
	@echo "  make migrate          Apply pending migrations"
	@echo "  make seed-db          Seed database with sample data"
	@echo "  make reset-db         Reset database (WARNING: deletes data)"
	@echo ""
	@echo "$(YELLOW)Docker:$(NC)"
	@echo "  make docker-build     Build Docker image"
	@echo "  make docker-up        Start Docker containers"
	@echo "  make docker-down      Stop Docker containers"
	@echo "  make docker-logs      View Docker logs"
	@echo ""
	@echo "$(YELLOW)Utilities:$(NC)"
	@echo "  make clean            Remove temporary files"
	@echo "  make collectstatic    Collect static files"
	@echo "  make help             Show this help message"

install:
	@echo "$(YELLOW)Installing dependencies...$(NC)"
	$(PIP) install -r requirements.txt
	@echo "$(GREEN)Dependencies installed successfully$(NC)"

install-dev:
	@echo "$(YELLOW)Installing development dependencies...$(NC)"
	$(PIP) install -r requirements-dev.txt
	@echo "$(GREEN)Development dependencies installed successfully$(NC)"

migrations:
	@echo "$(YELLOW)Creating migrations...$(NC)"
	$(DJANGO) makemigrations
	@echo "$(YELLOW)Applying migrations...$(NC)"
	$(DJANGO) migrate
	@echo "$(GREEN)Migrations completed$(NC)"

migrate:
	@echo "$(YELLOW)Applying migrations...$(NC)"
	$(DJANGO) migrate
	@echo "$(GREEN)Migrations applied$(NC)"

serve:
	@echo "$(YELLOW)Starting development server...$(NC)"
	@echo "$(GREEN)Server running at http://localhost:8000$(NC)"
	$(DJANGO) runserver

shell:
	@echo "$(YELLOW)Opening Django shell...$(NC)"
	$(DJANGO) shell

createsuperuser:
	@echo "$(YELLOW)Creating superuser...$(NC)"
	$(DJANGO) createsuperuser

test:
	@echo "$(YELLOW)Running tests...$(NC)"
	$(DJANGO) test

test-coverage:
	@echo "$(YELLOW)Running tests with coverage...$(NC)"
	coverage run --source='.' manage.py test
	coverage report
	coverage html
	@echo "$(GREEN)Coverage report generated in htmlcov/index.html$(NC)"

lint:
	@echo "$(YELLOW)Running linting checks...$(NC)"
	flake8 students/ django_project/ --exclude=migrations,__pycache__
	@echo "$(GREEN)Linting completed$(NC)"

format:
	@echo "$(YELLOW)Formatting code with black...$(NC)"
	black students/ django_project/ manage.py
	@echo "$(GREEN)Code formatted$(NC)"

format-sort:
	@echo "$(YELLOW)Sorting imports with isort...$(NC)"
	isort students/ django_project/
	@echo "$(GREEN)Imports sorted$(NC)"

collectstatic:
	@echo "$(YELLOW)Collecting static files...$(NC)"
	$(DJANGO) collectstatic --noinput
	@echo "$(GREEN)Static files collected$(NC)"

seed-db:
	@echo "$(YELLOW)Seeding database with sample data...$(NC)"
	$(DJANGO) shell < scripts/seed_database.py
	@echo "$(GREEN)Database seeded$(NC)"

reset-db:
	@echo "$(RED)WARNING: This will delete all database data$(NC)"
	@read -p "Continue? (y/n) " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		find . -path ./venv -prune -o -name "*.sqlite3" -type f -delete; \
		$(DJANGO) migrate; \
		@echo "$(GREEN)Database reset$(NC)"; \
	fi

docker-build:
	@echo "$(YELLOW)Building Docker image...$(NC)"
	$(DOCKER_COMPOSE) build
	@echo "$(GREEN)Docker image built$(NC)"

docker-up:
	@echo "$(YELLOW)Starting Docker containers...$(NC)"
	$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)Docker containers started$(NC)"
	@echo "Access application at http://localhost"

docker-down:
	@echo "$(YELLOW)Stopping Docker containers...$(NC)"
	$(DOCKER_COMPOSE) down
	@echo "$(GREEN)Docker containers stopped$(NC)"

docker-logs:
	@echo "$(YELLOW)Showing Docker logs...$(NC)"
	$(DOCKER_COMPOSE) logs -f web

clean:
	@echo "$(YELLOW)Cleaning up temporary files...$(NC)"
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '*.egg-info' -exec rm -rf {} +
	find . -type d -name '.pytest_cache' -exec rm -rf {} +
	find . -type d -name '.coverage' -delete
	find . -type f -name '.DS_Store' -delete
	@echo "$(GREEN)Cleanup completed$(NC)"

requirements-freeze:
	@echo "$(YELLOW)Freezing requirements...$(NC)"
	$(PIP) freeze > requirements.txt
	@echo "$(GREEN)Requirements frozen$(NC)"

check:
	@echo "$(YELLOW)Running Django system checks...$(NC)"
	$(DJANGO) check
	@echo "$(GREEN)All checks passed$(NC)"

.DEFAULT_GOAL := help
