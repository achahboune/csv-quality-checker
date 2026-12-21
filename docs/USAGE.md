# CSV Quality Checker – User Guide

## 1. Overview

CSV Quality Checker is a FastAPI application that analyzes CSV files and identifies common data quality issues.

## 2. Features

- CSV file upload
- Missing values detection
- Duplicate rows detection
- Column data type identification
- Unique values count
- Data completeness score
- JSON analysis report

## 3. Requirements

- Python 3.10 or higher
- pip

## 4. Installation

Clone the repository:

```bash
git clone https://github.com/achahboune/-csv-quality-checker-1797889989616.git
cd -csv-quality-checker-1797889989616
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Run the application

```bash
uvicorn src.main:app --reload
```

## 6. Access the API

- API: http://localhost:8000
- Interactive documentation: http://localhost:8000/docs

## 7. Analyze a CSV file

1. Open the interactive documentation at `/docs`.
2. Select `POST /check`.
3. Click **Try it out**.
4. Upload a CSV file.
5. Click **Execute**.

## 8. Report indicators

The API returns:

- Total rows and columns
- Duplicate rows
- Missing values per column
- Completeness percentage
- Column data types
- Unique values per column

## 9. File restrictions

- CSV format only.
- Maximum file size: 10 MB.
- Empty files are rejected.

## 10. Current limitations

The current version performs basic data profiling and quality checks. Advanced custom validation rules and expected data type enforcement are not yet implemented.
