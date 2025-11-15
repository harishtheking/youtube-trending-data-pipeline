.PHONY: build up down logs init-db shell clean

build:
	docker compose build --no-cache airflow

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs --tail 200 airflow

init-db:
	docker compose exec airflow bash -lc "airflow db init && airflow users create -u admin -p admin -f Admin -l User -r Admin -e admin@example.com || true"

shell:
	docker compose exec airflow bash

clean:
	rm -rf .venv
