# Setup Guide - Lead List Checker V6

This guide will help you set up and run the Lead List Checker V6 application.

## Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn package manager

## Backend Setup

### 1. Navigate to the backend directory

```bash
cd backend
```

### 2. Create a virtual environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the backend server

```bash
python main.py
```

The backend API will be available at `http://localhost:8000`

You can test the API by visiting `http://localhost:8000/docs` to see the interactive API documentation.

## Frontend Setup

### 1. Navigate to the frontend directory

In a new terminal window:

```bash
cd frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Configure environment variables

The `.env.local` file is already configured to point to `http://localhost:8000`. If you need to change the API URL, edit this file:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 4. Run the development server

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Using the Application

### Step 1: Select Target Seniority Levels

1. Open your browser to `http://localhost:3000`
2. Select one or more target seniority levels (C-Level, VP, Director, Head of, Manager)
3. These levels will be used to calculate the seniority match score

### Step 2: Upload CSV File

1. Click the upload button
2. Select a CSV file that contains a "Title" or "Job Title" column
3. A sample CSV file is provided at `sample_leads.csv` in the root directory

### Step 3: Process Data

1. Click "Process Data" to analyze the CSV
2. The system will:
   - Detect seniority levels from job titles
   - Match job functions against comprehensive keyword lists
   - Calculate scores (25 points for seniority, 75 for job function)
   - Determine match status (no match, partial match, full match)

### Step 4: View Dashboard

The dashboard provides:
- **Summary statistics**: Total leads, seniority levels detected, job functions matched
- **Pie chart**: Distribution of leads by seniority level
- **Bar chart**: Distribution of leads by job function
- **Detailed breakdowns**: Lists showing exact counts and percentages

### Step 5: Apply Filters

1. Use the filter panel to narrow down results:
   - Filter by seniority level (multi-select)
   - Filter by job function (multi-select)
2. Charts and data update in real-time
3. Click "Clear All Filters" to reset

### Step 6: Handle Unmatched Titles

1. Click the "Unmatched Titles" tab
2. See all job titles that couldn't be automatically matched
3. Select a title and assign it to a job function manually
4. The system will recalculate scores automatically

### Step 7: Export Results

1. Apply any desired filters
2. Click "Export to CSV"
3. Download a CSV file containing:
   - All original columns from your uploaded CSV
   - New computed columns:
     - Detected_Seniority
     - Detected_Job_Function
     - Seniority_Score
     - Job_Function_Score
     - Total_Score
     - Match_Status

## Data Preservation

**Important**: The application preserves ALL original CSV fields and values. No data is modified, deleted, or overwritten. All computed fields are added as new columns.

## Matching Rules

### Seniority Matching
- Uses exact keyword matching (case-insensitive)
- Matches only from the "Title" column
- Priority order: C-Level > Vice President > Director > Head of > Manager

### Job Function Matching
- Uses comprehensive keyword lists for 40+ job functions
- Prioritizes longest phrase matches first
- Can assign up to 2 job functions per lead
- Exact matches score highest

### Scoring System
- **Seniority Score**: 25 points if title matches selected target seniorities, 0 otherwise
- **Job Function Score**: 75 points for full match, 25-50 for partial match, 0 for no match
- **Total Score**: Sum of seniority and job function scores (0-100)
- **Match Status**:
  - "full match": 75-100 points
  - "partial match": 25-74 points
  - "no match": 0-24 points

## Troubleshooting

### Backend won't start
- Ensure you're in the virtual environment
- Check that all dependencies are installed: `pip list`
- Verify Python version: `python --version` (should be 3.8+)

### Frontend won't start
- Clear node_modules and reinstall: `rm -rf node_modules package-lock.json && npm install`
- Check Node version: `node --version` (should be 18+)

### CORS errors
- Ensure backend is running on port 8000
- Check that `.env.local` has the correct API URL

### CSV upload fails
- Verify CSV has a "Title" or "Job Title" column
- Check CSV is properly formatted (valid UTF-8 encoding)
- Try the sample_leads.csv file to test

## Support

For issues or questions:
- Check the main README.md for feature documentation
- Review the API documentation at `http://localhost:8000/docs`
- Ensure both backend and frontend are running

## Production Deployment

For production deployment:

1. **Backend**: Use a production WSGI server like Gunicorn
   ```bash
   gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
   ```

2. **Frontend**: Build and deploy the Next.js app
   ```bash
   npm run build
   npm start
   ```

3. Update environment variables for production URLs
4. Configure CORS settings in backend/main.py for production domains
5. Use a reverse proxy (nginx) for both services
6. Enable HTTPS with SSL certificates
