import io
import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile

app = FastAPI(
    title="CSV Quality Checker",
    description="API for analyzing and validating CSV datasets.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to the CSV Quality Checker API. Use POST /check to analyze a CSV file."
    }


@app.post("/check")
async def check_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400, detail="Invalid file format. Only CSV files are accepted."
        )

    try:
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))
    except Exception as e:
        raise HTTPException(
            status_code=400, detail=f"Could not parse CSV file: {str(e)}"
        )

    total_rows = len(df)
    total_columns = len(df.columns)
    duplicate_rows = int(df.duplicated().sum())
    missing_values = df.isnull().sum().to_dict()

    column_stats = {}
    for col in df.columns:
        column_stats[col] = {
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
            "completeness_score": round(
                (
                    1
                    - (sum(missing_values.values()) / (total_rows * total_columns or 1))
                )
                * 100,
                2,
            ),
        },
        "missing_values": missing_values,
        "column_details": column_stats,
    }
