\# ADR-0001: Architecture and Stack for Pet Adoption Warehouse



Status: Accepted  

Date: 2026-01-27  

Author: Mark Young



\## Context



I needed a small but realistic data engineering project that:



1\. Starts from flat files (CSV/JSON) similar to what shelters export.

2\. Demonstrates validation and cleaning before loading into a warehouse.

3\. Uses a SQL database and an API layer to show end-to-end skills.

4\. Runs comfortably on my local hardware and with Docker.



\## Decision



I decided to build a pipeline:



1\. CSV → Pydantic validation → Postgres (via SQLAlchemy).

2\. FastAPI on top of the warehouse, exposing a `/stats` endpoint for row counts and data-quality metrics.

3\. Docker Compose for Postgres and the API service.

4\. pytest for basic unit tests of ETL and API endpoints.



\## Consequences



Positive:



1\. Easy to run on any machine with Docker and Python 3.11.

2\. Straightforward to extend the schema, tests, and metrics over time.

3\. Matches a common production pattern: batch ingest, validate, load, and serve.



Negative:



1\. No orchestration tool like Airflow or Prefect.

2\. Uses a single Postgres instance rather than separate dev/test DBs.

3\. Test coverage starts small and will need to grow as the project expands.



