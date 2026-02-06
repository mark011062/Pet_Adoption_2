# Pet Adoption Warehouse (Project 1: CSV → Clean → Warehouse)

## Overview

This project builds a small data engineering pipeline for pet adoption data.

1. Generate synthetic CSV data that looks like shelter exports.  
2. Validate each row with Pydantic models.  
3. Load valid rows into a normalized Postgres warehouse.  
4. Expose a FastAPI service with:  
   `/health` for health checks  
   `/stats` for row counts and simple data-quality metrics  

This is designed as a realistic but lightweight portfolio project.

## Tech Stack

1. Python 3.11  
2. FastAPI  
3. SQLAlchemy  
4. Postgres (Docker)  
5. Pydantic  
6. pytest  

See `ADR-0001-architecture.md` for why this stack was chosen.

## Setup and Run Instructions (Windows)

1. Create and activate a virtual environment  

```bat
python -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt


### Running on Windows (without make)

docker compose up -d db
python scripts\generate_sample_data.py
python run_etl.py
uvicorn app.main:app --reload
