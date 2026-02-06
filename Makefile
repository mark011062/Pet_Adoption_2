.PHONY: help db-up db-down generate etl-local api-local test

help:
	@echo "Useful targets:"
	@echo "  db-up      Start Postgres with docker compose"
	@echo "  db-down    Stop Postgres and remove containers"
	@echo "  generate   Generate sample CSV data in data/raw"
	@echo "  etl-local  Run the CSV -> Postgres ETL"
	@echo "  api-local  Run FastAPI locally with uvicorn"
	@echo "  test       Run unit tests with pytest"

db-up:
	docker compose up -d db

db-down:
	docker compose down

generate:
	venv\Scripts\activate && python scripts/generate_sample_data.py

etl-local:
	venv\Scripts\activate && python run_etl.py

api-local:
	venv\Scripts\activate && uvicorn app.main:app --reload

test:
	venv\Scripts\activate && pytest -q
