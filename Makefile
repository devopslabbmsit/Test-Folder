.PHONY: install test run docker-build docker-run compose-up compose-down

install:
	pip install -r requirements.txt

test:
	pytest

run:
	python app/main.py

docker-build:
	docker build -t test-folder-devops .

docker-run:
	docker run --rm -p 8000:8000 test-folder-devops

compose-up:
	docker compose up --build

compose-down:
	docker compose down
