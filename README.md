# Lead List Checker V6

A comprehensive web application for analyzing and scoring lead data based on seniority levels and job functions.

## Features

- **CSV Upload**: Upload lead data with automatic preservation of all original fields
- **Seniority Matching**: Detect seniority levels (C-Level, VP, Director, Head of, Manager) from job titles
- **Job Function Matching**: Match titles against 40+ job functions with comprehensive keyword lists
- **Intelligent Scoring**: Score leads out of 100 (25 for seniority + 75 for job function)
- **Interactive Dashboard**: Real-time pie and bar charts showing lead distribution
- **Advanced Filtering**: Multi-select filters for seniority and job function
- **Manual Classification**: Unmatched titles view for manual job function assignment
- **Export Results**: Export filtered results with all original + computed columns to CSV

## Tech Stack

- **Frontend**: Next.js 14, React, TailwindCSS, Chart.js
- **Backend**: Python FastAPI, Pandas
- **Data Processing**: Pandas for CSV handling, preserving all original data

## Quick Start

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Backend runs on http://localhost:8000

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on http://localhost:3000

## Usage

1. Open http://localhost:3000 in your browser
2. Select target seniority levels (C-Level, VP, Director, etc.)
3. Upload your CSV file (must contain a "Title" or "Job Title" column)
4. View the dashboard with automatic seniority and job function detection
5. Use filters to narrow down results
6. Review unmatched titles and manually assign job functions
7. Export filtered results to CSV

## Data Preservation

**Important**: This application preserves ALL original CSV fields and values. No data is modified, deleted, or overwritten. All computed fields (Detected_Seniority, Detected_Job_Function, scores, etc.) are added as new columns.

## Architecture

- All seniority and job function matching is performed exclusively on the "Title" column
- Seniority matching uses exact keyword matching (case-insensitive)
- Job function matching prioritizes longest phrases first, supports up to 2 functions per lead
- Scoring: 25 points for seniority match, 75 points for job function match
- Match status: "no match" (0-24), "partial match" (25-74), "full match" (75-100)

## License

MIT
