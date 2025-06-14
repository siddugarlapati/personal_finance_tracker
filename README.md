# Personal Finance Dashboard

An interactive web application for tracking and analyzing personal finances. Built with React, TypeScript, and Python.

## Features

- Interactive expense tracking
- Visual data representation with charts
- Spending habit analysis
- Category-based filtering
- Responsive design

## Tech Stack

- Frontend: React + TypeScript
- Backend: Python (FastAPI)
- Database: SQLite
- Styling: Tailwind CSS
- Charts: Recharts

## Project Structure

```
personal-finance-dashboard/
├── frontend/           # React frontend application
├── backend/           # Python FastAPI backend
└── README.md
```

## Setup Instructions

### Frontend Setup
1. Navigate to the frontend directory
2. Install dependencies: `npm install`
3. Start development server: `npm run dev`

### Backend Setup
1. Navigate to the backend directory
2. Create virtual environment: `python -m venv venv`
3. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start server: `uvicorn main:app --reload`

## Development

- Frontend runs on: http://localhost:5173
- Backend runs on: http://localhost:8000 