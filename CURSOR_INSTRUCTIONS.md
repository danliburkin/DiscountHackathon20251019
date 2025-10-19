\# Cursor AI Instructions: Build Recon-AI MVP



\## Project Overview

You are building \*\*Recon-AI\*\*, a transaction reconciliation system for Israeli banks. This is a 5-hour hackathon project.



\## Your Mission

Build a fully functional SPA web application with backend API that:

1\. Uploads bank transaction CSVs (Hebrew support)

2\. Uploads receipt images/PDFs

3\. Uses OCR + LLM to extract data from receipts

4\. Matches transactions to receipts automatically

5\. Displays results with confidence scores

6\. Exports reconciliation report



\## Tech Stack (ALREADY DECIDED)

\- \*\*Frontend\*\*: React 18 + Vite + Tailwind CSS (RTL support)

\- \*\*Backend\*\*: Python FastAPI

\- \*\*Database\*\*: Supabase (PostgreSQL) - ALREADY CONFIGURED

\- \*\*OCR\*\*: Google Vision API - ALREADY CONFIGURED

\- \*\*LLM\*\*: Google Gemini API - ALREADY CONFIGURED

\- \*\*File Storage\*\*: Supabase Storage



\## Critical Files You MUST Read First



\### 1. Requirements \& Design (READ THESE FIRST!)

\- `docs/PRD.md` - Product requirements, user stories, success metrics

\- `docs/UI\_SPEC.md` - Complete UI design, wireframes, colors, fonts

\- `docs/TECH\_BRIEF.md` - Technical architecture, API specs, database schema



\### 2. Configuration (ALREADY DONE!)

\- `backend/.env` - API keys and database credentials (DO NOT COMMIT TO GIT)

\- `frontend/.env` - Backend API URL

\- `docs/database\_schema.sql` - Database schema (ALREADY CREATED in Supabase)



\### 3. Sample Data for Testing

\- `sample\_data/transactions\_sample.csv` - 65 sample transactions

\- `sample\_data/sample\_receipts\_data.json` - 15 sample receipts with OCR text

\- `sample\_data/SAMPLE\_DATA\_README.md` - How to use sample data



\## Implementation Plan: 3 Iterations



\### ITERATION 1: Transaction Upload (2 hours)

\*\*Goal\*\*: User can upload CSV and see transaction list



\*\*Backend Tasks\*\*:

1\. Create FastAPI project structure

2\. Install dependencies: `pip install fastapi uvicorn supabase python-multipart pandas`

3\. Create `/api/v1/sessions` endpoint (create session)

4\. Create `/api/v1/sessions/{id}/transactions/upload` endpoint

5\. Parse CSV with Hebrew support (encoding: utf-8, windows-1255)

6\. Handle DD/MM/YYYY date format

7\. Store in Supabase `transactions` table

8\. Return transaction list as JSON



\*\*Frontend Tasks\*\*:

1\. Create React + Vite project: `npm create vite@latest frontend -- --template react`

2\. Install: `npm install tailwindcss @tailwindcss/forms react-dropzone`

3\. Configure Tailwind with RTL support (direction: rtl)

4\. Create Step 1 UI: File upload component

5\. Display transaction table with Hebrew text (right-aligned)

6\. Show summary: total debits, credits, row count



\*\*API Example\*\*:

```bash

POST /api/v1/sessions/{session\_id}/transactions/upload

Content-Type: multipart/form-data

Body: file=transactions\_sample.csv



Response:

{

&nbsp; "transaction\_count": 65,

&nbsp; "total\_debits": -42538.60,

&nbsp; "total\_credits": 48817.00,

&nbsp; "transactions": \[...]

}

