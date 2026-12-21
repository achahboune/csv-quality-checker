# CSV Quality Checker
![CSV Quality Checker](docs/banner.svg)
A simple and robust FastAPI application to validate CSV files. Upload a CSV, define your rules (e.g., non-null columns, expected types, unique constraints), and get a detailed data quality report instantly.

## Features
- Upload CSV via REST API
- Check for missing values
- Validate data types (integer, float, string, date)
- Detect duplicate rows
- JSON-based validation report

## Quickstart
1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `uvicorn src.main:app --reload`
3. Open docs: `http://localhost:8000/docs`
