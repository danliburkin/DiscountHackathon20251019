# 🚀 Getting Started with Recon-AI Backend

## ✅ What's Been Built

The **complete backend for Iteration 1** is ready! Here's what you have:

- ✅ FastAPI backend with 6 REST endpoints
- ✅ Hebrew CSV parsing (תאריך, תיאור, סכום, יתרה)
- ✅ DD/MM/YYYY date format support
- ✅ Supabase database integration
- ✅ CORS configured for frontend
- ✅ Complete documentation
- ✅ Test scripts included

## 📋 Your Next Steps (30 Minutes)

### Step 1: Setup Supabase (5 minutes)

1. **Go to** https://app.supabase.com
2. **Create a new project** (or use existing)
3. **Wait** for database provisioning (~2 minutes)
4. **Go to** SQL Editor
5. **Copy** the contents of `docs/database_schema.sql`
6. **Paste** into SQL Editor and click **Run**
7. **Verify** you see: "Database schema created successfully!"

### Step 2: Configure Backend (5 minutes)

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Get your Supabase credentials:**
   - In Supabase: Settings → API
   - Copy **Project URL**
   - Copy **anon / public key**

3. **Create .env file** (choose one method):

   **Method A: Interactive (Easiest)**
   ```bash
   python setup_env.py
   ```
   
   **Method B: Windows Batch**
   ```bash
   setup.bat
   ```
   
   **Method C: Manual**
   - Copy `ENV_TEMPLATE.txt` to `.env`
   - Fill in your Supabase credentials

### Step 3: Install Dependencies (5 minutes)

```bash
pip install -r requirements.txt
```

**Expected packages:**
- fastapi
- uvicorn
- pandas
- supabase
- python-multipart
- python-dotenv
- pydantic

### Step 4: Start the Server (1 minute)

**Windows:**
```bash
start_server.bat
```

**Cross-platform:**
```bash
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Step 5: Test the API (5 minutes)

**Option A: Interactive API Docs (Recommended)**

1. Open browser: http://localhost:8000/api/docs
2. Click on **POST /api/v1/sessions**
3. Click **Try it out** → **Execute**
4. Copy the `session_id` from the response
5. Click on **POST /api/v1/sessions/{session_id}/transactions/upload**
6. Click **Try it out**
7. Paste your `session_id`
8. Click **Choose File** → select `sample_data/transactions_sample.csv`
9. Click **Execute**

**Expected result:**
```json
{
  "transaction_count": 67,
  "total_debits": -42538.60,
  "total_credits": 48817.00,
  "date_range": {
    "start": "2024-09-01",
    "end": "2024-10-09"
  },
  "transactions": [...]
}
```

**Option B: Automated Test Script**

```bash
python test_api.py
```

This will:
- Test health endpoint
- Create a session
- Upload sample CSV
- Retrieve transactions
- Display summary

## ✅ Success Checklist

After following the steps above, you should have:

- [ ] Supabase database created with schema
- [ ] `.env` file with valid credentials
- [ ] Dependencies installed (`pip list` shows fastapi, uvicorn, etc.)
- [ ] Server running on http://localhost:8000
- [ ] API docs accessible at http://localhost:8000/api/docs
- [ ] Sample CSV successfully uploaded (67 transactions)
- [ ] Transactions retrieved from database

## 📊 Verify Your Setup

Run these commands to verify everything is working:

```bash
# 1. Check server is running
curl http://localhost:8000/health

# Should return: {"status":"healthy","message":"API is running"}

# 2. Create a session
curl -X POST http://localhost:8000/api/v1/sessions

# Should return: {"session_id":"...","created_at":"...","expires_at":"..."}

# 3. Check database in Supabase
# Go to Supabase → Table Editor → sessions
# You should see your session there
```

## 🎯 What's Working

You now have a fully functional backend that can:

1. **Create sessions** - Unique reconciliation sessions with 7-day expiry
2. **Upload CSV files** - Parse Hebrew bank transactions
3. **Parse dates** - Convert DD/MM/YYYY to database format
4. **Handle currency** - Strip ₪ symbols and handle negative amounts
5. **Store in database** - Save all transactions to Supabase
6. **Retrieve data** - Get all transactions for a session
7. **Provide API docs** - Interactive Swagger UI

## 🚦 API Endpoints Ready to Use

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/api/v1/sessions` | POST | Create new session |
| `/api/v1/sessions/{id}` | GET | Get session details |
| `/api/v1/sessions/{id}` | DELETE | Delete session |
| `/api/v1/sessions/{id}/transactions/upload` | POST | Upload CSV |
| `/api/v1/sessions/{id}/transactions` | GET | Get all transactions |

## 🔥 Quick Commands Reference

```bash
# Start server
cd backend
uvicorn main:app --reload

# Run tests
python test_api.py

# View logs (in server terminal)
# Look for request/response logs

# Access API docs
# Browser: http://localhost:8000/api/docs

# Stop server
# Press Ctrl+C in server terminal
```

## 📚 Documentation Available

- **README.md** - Complete technical documentation
- **QUICKSTART.md** - 5-minute setup guide
- **ARCHITECTURE.md** - System architecture and data flow
- **BACKEND_COMPLETION_SUMMARY.md** - What was built
- **ENV_TEMPLATE.txt** - Environment configuration template

## 🐛 Troubleshooting

**Problem: "Missing Supabase credentials"**
```bash
# Solution: Create .env file
python setup_env.py
```

**Problem: "relation 'sessions' does not exist"**
```bash
# Solution: Run database schema in Supabase SQL Editor
# File: docs/database_schema.sql
```

**Problem: "ModuleNotFoundError: No module named 'fastapi'"**
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Problem: "Port 8000 already in use"**
```bash
# Solution: Use a different port
uvicorn main:app --reload --port 9000
```

**Problem: CSV upload fails**
```bash
# Check:
# 1. File has columns: תאריך, תיאור, סכום
# 2. Dates are DD/MM/YYYY format
# 3. File is UTF-8 or Windows-1255 encoding
# 4. File size is under 10MB
```

## 🎉 You're Ready!

Once all steps are complete, you have:

✅ **Backend running** - Accepting requests on localhost:8000  
✅ **Database connected** - Supabase storing data  
✅ **CSV parsing working** - Hebrew text supported  
✅ **API documented** - Interactive docs available  

## 🚀 What's Next?

Choose your path:

### Option A: Build Frontend (Iteration 1)
- Create React + Vite app
- Build file upload UI
- Display transaction table
- Connect to this backend

### Option B: Continue Backend (Iteration 2)
- Document upload endpoints
- OCR integration (Google Vision)
- LLM extraction (Gemini API)
- Receipt processing

### Option C: Test & Polish
- Write more test cases
- Add error handling
- Optimize queries
- Deploy to cloud

## 💡 Pro Tips

1. **Use the interactive API docs** - They're at http://localhost:8000/api/docs and let you test everything without code

2. **Keep the server running** - Use `--reload` flag so changes auto-update

3. **Check Supabase Table Editor** - You can see your data in real-time

4. **Use the test script** - `python test_api.py` verifies everything works

5. **Read the logs** - The server terminal shows all requests/responses

## 🆘 Need Help?

- **Full docs**: `backend/README.md`
- **Quick start**: `backend/QUICKSTART.md`
- **Architecture**: `backend/ARCHITECTURE.md`
- **API docs**: http://localhost:8000/api/docs (when server running)

---

**Estimated setup time**: 30 minutes  
**Status**: ✅ Backend ready for testing  
**Current iteration**: 1 of 3 (Transaction upload - COMPLETE)

**Happy coding!** 🚀

