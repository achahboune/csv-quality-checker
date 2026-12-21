# CSV Quality Checker – API Reference

## 1. Base URL

Local development:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

## 2. Endpoints

### GET /

Health and welcome endpoint.

**Example response:**

```json
{
  "message": "Welcome to the CSV Quality Checker API. Use POST /check to analyze a CSV file."
}
```

### POST /check

Upload and analyze a CSV file.

**Content-Type:** `multipart/form-data`

**Parameter:**

| Name | Type | Required | Description |
|---|---|---|---|
| file | File | Yes | CSV file to analyze |

**Example using cURL:**

```bash
curl -X POST "http://localhost:8000/check" \
  -F "file=@sample.csv"
```

## 3. Successful response

```json
{
  "filename": "sample.csv",
  "summary": {
    "total_rows": 3,
    "total_columns": 3,
    "duplicate_rows": 1,
    "completeness_score": 88.89
  },
  "missing_values": {
    "name": 0,
    "age": 1,
    "city": 0
  },
  "column_details": {
    "name": {
      "data_type": "object",
      "null_count": 0,
      "unique_count": 2
    },
    "age": {
      "data_type": "float64",
      "null_count": 1,
      "unique_count": 2
    },
    "city": {
      "data_type": "object",
      "null_count": 0,
      "unique_count": 2
    }
  }
}
```

## 4. Error responses

| HTTP Status | Meaning |
|---|---|
| 400 | Invalid file format or CSV parsing error |
| 413 | File exceeds the configured size limit (if enabled) |
| 422 | Missing or invalid request parameter |

## 5. Analysis metrics

- `total_rows`: Number of data rows.
- `total_columns`: Number of columns.
- `duplicate_rows`: Number of duplicate records.
- `completeness_score`: Percentage of non-empty cells.
- `missing_values`: Missing cell count per column.
- `data_type`: Detected pandas data type.
- `unique_count`: Number of distinct non-null values.

## 6. Notes

The API currently provides basic CSV profiling and data quality checks. Advanced schema validation, custom business rules and authentication are not included in the current implementation.
