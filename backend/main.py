"""
FastAPI backend for Lead List Checker V6
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import io
import json

from matcher import detect_seniority, detect_job_functions
from scorer import score_lead
from config import SENIORITY_KEYWORDS, JOB_FUNCTION_KEYWORDS

app = FastAPI(title="Lead List Checker V6 API")

# CORS middleware for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for processed data
processed_data = {
    'df': None,
    'original_columns': []
}


class ProcessRequest(BaseModel):
    target_seniorities: List[str]


class FilterRequest(BaseModel):
    target_seniorities: List[str]
    seniority_filters: Optional[List[str]] = []
    job_function_filters: Optional[List[str]] = []


class ManualAssignmentRequest(BaseModel):
    row_index: int
    job_function: str


@app.get("/")
def read_root():
    return {"message": "Lead List Checker V6 API", "status": "running"}


@app.get("/api/config")
def get_config():
    """Return configuration data (seniority levels and job functions)"""
    return {
        "seniority_levels": list(SENIORITY_KEYWORDS.keys()),
        "job_functions": list(JOB_FUNCTION_KEYWORDS.keys())
    }


@app.post("/api/upload")
async def upload_csv(file: UploadFile = File(...)):
    """
    Upload and parse CSV file.
    Validates that Title or Job Title column exists.
    """
    try:
        # Read CSV file
        contents = await file.read()
        df = pd.read_csv(io.BytesIO(contents))

        # Validate Title column exists
        title_column = None
        for col in df.columns:
            if col.lower() in ['title', 'job title', 'jobtitle']:
                title_column = col
                break

        if title_column is None:
            raise HTTPException(
                status_code=400,
                detail="CSV must contain a 'Title' or 'Job Title' column"
            )

        # Store original columns
        processed_data['original_columns'] = df.columns.tolist()

        # Normalize title column name for processing
        if title_column != 'Title':
            df['Title'] = df[title_column]

        # Store dataframe
        processed_data['df'] = df

        return {
            "message": "CSV uploaded successfully",
            "row_count": len(df),
            "columns": df.columns.tolist(),
            "title_column": title_column
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing CSV: {str(e)}")


@app.post("/api/process")
def process_data(request: ProcessRequest):
    """
    Process uploaded CSV data with seniority and job function detection.
    """
    if processed_data['df'] is None:
        raise HTTPException(status_code=400, detail="No CSV data uploaded")

    try:
        df = processed_data['df'].copy()
        target_seniorities = request.target_seniorities

        # Process each row
        results = []
        for idx, row in df.iterrows():
            title = row.get('Title', '')

            # Detect seniority
            detected_seniority = detect_seniority(title)

            # Detect job functions
            job_functions, match_details = detect_job_functions(title)

            # Calculate scores
            scores = score_lead(
                detected_seniority,
                target_seniorities,
                job_functions,
                match_details
            )

            # Add computed columns
            df.at[idx, 'Detected_Seniority'] = detected_seniority if detected_seniority else 'Unknown'
            df.at[idx, 'Detected_Job_Function'] = ', '.join(job_functions) if job_functions else 'Unmatched'
            df.at[idx, 'Seniority_Score'] = scores['seniority_score']
            df.at[idx, 'Job_Function_Score'] = scores['job_function_score']
            df.at[idx, 'Total_Score'] = scores['total_score']
            df.at[idx, 'Match_Status'] = scores['match_status']

        # Update stored dataframe
        processed_data['df'] = df

        # Prepare response data
        data_dict = df.to_dict('records')

        # Calculate analytics
        seniority_counts = df['Detected_Seniority'].value_counts().to_dict()
        job_function_counts = {}

        for _, row in df.iterrows():
            functions = row['Detected_Job_Function']
            if functions and functions != 'Unmatched':
                for func in functions.split(', '):
                    job_function_counts[func] = job_function_counts.get(func, 0) + 1

        # Get unmatched titles
        unmatched = df[df['Detected_Job_Function'] == 'Unmatched'][['Title']].drop_duplicates()

        return {
            "message": "Data processed successfully",
            "data": data_dict,
            "analytics": {
                "seniority_counts": seniority_counts,
                "job_function_counts": job_function_counts,
                "total_count": len(df),
                "unmatched_titles": unmatched['Title'].tolist()
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing data: {str(e)}")


@app.post("/api/filter")
def filter_data(request: FilterRequest):
    """
    Filter data based on seniority and job function criteria.
    """
    if processed_data['df'] is None:
        raise HTTPException(status_code=400, detail="No processed data available")

    try:
        df = processed_data['df'].copy()

        # Apply seniority filter
        if request.seniority_filters:
            df = df[df['Detected_Seniority'].isin(request.seniority_filters)]

        # Apply job function filter
        if request.job_function_filters:
            mask = df['Detected_Job_Function'].apply(
                lambda x: any(func in str(x) for func in request.job_function_filters)
            )
            df = df[mask]

        # Prepare response data
        data_dict = df.to_dict('records')

        # Recalculate analytics for filtered data
        seniority_counts = df['Detected_Seniority'].value_counts().to_dict()
        job_function_counts = {}

        for _, row in df.iterrows():
            functions = row['Detected_Job_Function']
            if functions and functions != 'Unmatched':
                for func in functions.split(', '):
                    job_function_counts[func] = job_function_counts.get(func, 0) + 1

        return {
            "message": "Data filtered successfully",
            "data": data_dict,
            "analytics": {
                "seniority_counts": seniority_counts,
                "job_function_counts": job_function_counts,
                "total_count": len(df)
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error filtering data: {str(e)}")


@app.post("/api/manual-assign")
def manual_assign_job_function(request: ManualAssignmentRequest):
    """
    Manually assign a job function to a specific row.
    """
    if processed_data['df'] is None:
        raise HTTPException(status_code=400, detail="No processed data available")

    try:
        df = processed_data['df']

        if request.row_index < 0 or request.row_index >= len(df):
            raise HTTPException(status_code=400, detail="Invalid row index")

        # Update job function
        current_value = df.at[request.row_index, 'Detected_Job_Function']
        if current_value == 'Unmatched':
            df.at[request.row_index, 'Detected_Job_Function'] = request.job_function
        else:
            # Add as second function if only one exists
            functions = current_value.split(', ')
            if len(functions) < 2 and request.job_function not in functions:
                functions.append(request.job_function)
                df.at[request.row_index, 'Detected_Job_Function'] = ', '.join(functions)

        # Recalculate job function score
        df.at[request.row_index, 'Job_Function_Score'] = 75  # Full score for manual assignment

        # Recalculate total score
        seniority_score = df.at[request.row_index, 'Seniority_Score']
        total_score = int(seniority_score) + 75
        df.at[request.row_index, 'Total_Score'] = total_score

        # Update match status
        if total_score >= 75:
            match_status = 'full match'
        elif total_score >= 25:
            match_status = 'partial match'
        else:
            match_status = 'no match'
        df.at[request.row_index, 'Match_Status'] = match_status

        processed_data['df'] = df

        return {
            "message": "Job function assigned successfully",
            "updated_row": df.iloc[request.row_index].to_dict()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error assigning job function: {str(e)}")


@app.post("/api/export")
def export_csv(request: FilterRequest):
    """
    Export filtered data to CSV.
    Includes all original columns plus computed columns.
    """
    if processed_data['df'] is None:
        raise HTTPException(status_code=400, detail="No processed data available")

    try:
        df = processed_data['df'].copy()

        # Apply filters
        if request.seniority_filters:
            df = df[df['Detected_Seniority'].isin(request.seniority_filters)]

        if request.job_function_filters:
            mask = df['Detected_Job_Function'].apply(
                lambda x: any(func in str(x) for func in request.job_function_filters)
            )
            df = df[mask]

        # Create CSV in memory
        output = io.StringIO()
        df.to_csv(output, index=False)
        output.seek(0)

        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=lead_list_results.csv"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error exporting CSV: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
