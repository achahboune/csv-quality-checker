
import io
import pandas as pd

from fastapi import FastAPI, File, HTTPException, UploadFile
from pandas.errors import EmptyDataError, ParserError

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

app = FastAPI(
    title="CSV Quality Checker",
    description="API for analyzing and validating CSV datasets.",
    version="1.1.0",
)


@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "CSV Quality Checker API",
        "endpoint": "POST /check",
        "documentation": "/docs",
    }


@app.post("/check")
async def check_csv(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are accepted."
        )

    contents = await file.read(MAX_FILE_SIZE + 1)

    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File exceeds the 10 MB limit."
        )

    if not contents.strip():
        raise HTTPException(
            status_code=400,
            detail="The CSV file is empty."
        )

    try:
        try:
            df = pd.read_csv(
                io.BytesIO(contents),
                encoding="utf-8-sig"
            )
        except UnicodeDecodeError:
            df = pd.read_csv(
                io.BytesIO(contents),
                encoding="latin-1"
            )

    except EmptyDataError:
        raise HTTPException(
            status_code=400,
            detail="The CSV file contains no columns."
        )

    except ParserError:
        raise HTTPException(
            status_code=400,
            detail="Invalid CSV structure."
        )

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read this CSV file."
        )

    if len(df.columns) == 0:
        raise HTTPException(
            status_code=400,
            detail="The CSV file contains no columns."
        )

    total_rows = len(df)
    total_columns = len(df.columns)

    duplicate_rows = int(df.duplicated().sum())

    missing_values = {
        str(col): int(count)
        for col, count in df.isnull().sum().items()
    }

    total_cells = total_rows * total_columns
    missing_cells = sum(missing_values.values())

    completeness_score = (
        round((1 - missing_cells / total_cells) * 100, 2)
        if total_cells > 0
        else 0
    )

    column_stats = {}

    for col in df.columns:
        column_stats[str(col)] = {
            "data_type": str(df[col].dtype),
            "null_count": int(df[col].isnull().sum()),
            "unique_count": int(df[col].nunique()),
        }

    return {
        "filename": file.filename,
        "summary": {
            "total_rows": total_rows,
            "total_columns": total_columns,
            "duplicate_rows": duplicate_rows,
            "completeness_score": completeness_score,
        },
        "missing_values": missing_values,
        "column_details": column_stats,
    }
