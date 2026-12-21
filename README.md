# CSV Quality Checker

A FastAPI-based microservice for validating CSV data quality. Upload a CSV file and get instant reports on missing values, duplicate rows, schema conformity, and column statistics.

## Features
- Missing value detection per column
- Duplicate row identification
- Basic data profiling and summary stats
- RESTful endpoints for easy integration

## Quickstart
```bash
pip install -r requirements.txt
uvicorn src.main:app --reload
```