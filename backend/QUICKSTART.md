# Quick Start Guide - Recon-AI Backend

Get the backend running in 5 minutes!

## Step 1: Setup Environment (2 minutes)

**Option A: Interactive Setup (Recommended)**
```bash
cd backend
python setup_env.py
```

Follow the prompts to enter your Supabase credentials.

**Option B: Manual Setup**

Create a `.env` file in the `backend/` directory:

```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
PORT=8000
```

**Get Supabase Credentials:**
1. Go to https://app.supabase.com
2. Select your project (or create one)
3. Go to **Settings** → **API**
4. Copy:
   - Project URL → `SUPABASE_URL`
   - `anon` `public` key → `SUPABASE_KEY`

## Step 2: Create Database Schema (1 minute)

1. In Supabase dashboard, go to **SQL Editor**
2. Open the file `docs/database_schema.sql` from this repo
3. Copy and paste the entire SQL into the editor
4. Click **Run**
5. You should see: "Database schema created successfully!"

## Step 3: Install Dependencies (1 minute)

```bash
cd backend
pip install -r requirements.txt
```

## Step 4: Start Server (30 seconds)

```bash
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 5: Test the API (30 seconds)

Open your browser and go to:
- **API Docs**: http://localhost:8000/api/docs
- **Health Check**: http://localhost:8000/health

Or run the test script:
```bash
python test_api.py
```

## Test with Sample Data

1. Open the API docs: http://localhost:8000/api/docs
2. Try the **POST /api/v1/sessions** endpoint to create a session
3. Copy the `session_id` from the response
4. Use **POST /api/v1/sessions/{session_id}/transactions/upload** to upload `sample_data/transactions_sample.csv`
5. You should see 67 transactions parsed successfully!

## Expected Results

When uploading `transactions_sample.csv`, you should see:
- **Transaction count**: 67
- **Total debits**: -42,538.60 ₪
- **Total credits**: 48,817.00 ₪
- **Date range**: 01/09/2024 - 09/10/2024

## Troubleshooting

**Error: "Missing Supabase credentials"**
- Make sure `.env` file exists in `backend/` directory
- Check that `SUPABASE_URL` and `SUPABASE_KEY` are set

**Error: "Session not found"**
- Create a session first using POST /api/v1/sessions
- Use the returned `session_id` in the upload endpoint

**Error: "relation 'sessions' does not exist"**
- You haven't run the database schema
- Go to Supabase SQL Editor and run `docs/database_schema.sql`

**CSV Upload Errors:**
- Date format must be DD/MM/YYYY (Israeli standard)
- File must have columns: תאריך, תיאור, סכום
- Encoding must be UTF-8 or Windows-1255

## Next Steps

✅ Backend is ready for Iteration 1!

Now you can:
1. Test all endpoints using the interactive docs at http://localhost:8000/api/docs
2. Build the frontend (React + Vite)
3. Move to Iteration 2 (Document upload + OCR)

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/health` | Health check |
| POST | `/api/v1/sessions` | Create session |
| DELETE | `/api/v1/sessions/{id}` | Delete session |
| POST | `/api/v1/sessions/{id}/transactions/upload` | Upload CSV |
| GET | `/api/v1/sessions/{id}/transactions` | Get transactions |

## Development Commands

```bash
# Start with auto-reload
uvicorn main:app --reload

# Start on custom port
uvicorn main:app --reload --port 9000

# Run tests
python test_api.py

# Check Python version
python --version  # Should be 3.11+
```

---

**Need help?** Check the full `README.md` or the documentation in `docs/`.

**Ready to code!** 🚀

