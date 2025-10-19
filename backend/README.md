# Recon-AI Backend

FastAPI backend for bank transaction reconciliation system with Hebrew support.

## Features

- ✅ Session management
- ✅ CSV transaction upload with Hebrew support
- ✅ DD/MM/YYYY date format parsing
- ✅ Transaction retrieval
- ✅ Supabase database integration
- ✅ CORS enabled for frontend

## Prerequisites

- Python 3.11+
- Supabase account with database schema created
- API credentials configured

## Installation

1. **Create virtual environment:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables:**

Create a `.env` file in the `backend/` directory:

```bash
# Supabase Configuration
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key

# CORS Settings
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000

# Server Configuration
PORT=8000
```

**Get your Supabase credentials:**
- Go to https://app.supabase.com
- Select your project
- Go to Settings → API
- Copy the Project URL and anon/public key

## Running the Server

**Development mode (with auto-reload):**
```bash
uvicorn main:app --reload --port 8000
```

**Or using Python directly:**
```bash
python main.py
```

The API will be available at:
- API: http://localhost:8000
- Documentation: http://localhost:8000/api/docs
- Alternative docs: http://localhost:8000/api/redoc

## API Endpoints

### Session Management

**Create Session:**
```bash
POST /api/v1/sessions
Response: {
  "session_id": "uuid",
  "created_at": "timestamp",
  "expires_at": "timestamp"
}
```

**Delete Session:**
```bash
DELETE /api/v1/sessions/{session_id}
Response: 204 No Content
```

### Transactions

**Upload CSV:**
```bash
POST /api/v1/sessions/{session_id}/transactions/upload
Content-Type: multipart/form-data
Body: file=transactions.csv

Response: {
  "transaction_count": 65,
  "total_debits": -42538.60,
  "total_credits": 48817.00,
  "date_range": {
    "start": "2024-09-01",
    "end": "2024-10-09"
  },
  "transactions": [...]
}
```

**Get Transactions:**
```bash
GET /api/v1/sessions/{session_id}/transactions
Response: {
  "transactions": [...]
}
```

## Testing with Sample Data

Use the provided sample CSV file:

```bash
curl -X POST "http://localhost:8000/api/v1/sessions/{session_id}/transactions/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@../sample_data/transactions_sample.csv"
```

## CSV Format Requirements

The CSV file must contain these columns (Hebrew or English):

- **תאריך / date**: DD/MM/YYYY format
- **תיאור / description**: Transaction description
- **סכום / amount**: Amount (negative for debits, positive for credits)
- **יתרה / balance**: Optional balance column

Example:
```csv
תאריך,תיאור,סכום,יתרה
01/09/2024,חברת החשמל,-450.50,25430.20
02/09/2024,הפקדה שכר,15000.00,40430.20
```

## Supported Encodings

- UTF-8
- Windows-1255 (Hebrew)
- ISO-8859-8

## Error Handling

The API returns appropriate HTTP status codes:

- `200` - Success
- `201` - Created
- `204` - No Content
- `400` - Bad Request (invalid CSV, wrong format)
- `404` - Not Found (session doesn't exist)
- `500` - Internal Server Error

## Database Schema

The backend uses these Supabase tables:

- `sessions` - Reconciliation sessions
- `transactions` - Bank transactions
- `documents` - Receipt/invoice documents (Iteration 2)
- `matches` - Transaction-document matches (Iteration 3)

Make sure to run the `docs/database_schema.sql` in your Supabase SQL editor.

## Development Notes

**Project Structure:**
```
backend/
├── main.py                 # FastAPI app entry point
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not in git)
├── routers/
│   ├── sessions.py        # Session endpoints
│   └── transactions.py    # Transaction endpoints
├── services/
│   └── csv_parser.py      # CSV parsing logic
└── utils/
    └── supabase_client.py # Database connection
```

**Adding new features:**
1. Create new router in `routers/`
2. Import in `main.py`
3. Register with `app.include_router()`

## Troubleshooting

**"Missing Supabase credentials" error:**
- Check that `.env` file exists in `backend/` directory
- Verify SUPABASE_URL and SUPABASE_KEY are set correctly

**"Session not found" error:**
- Create a session first using POST /api/v1/sessions
- Use the returned session_id in subsequent requests

**CSV parsing errors:**
- Ensure dates are in DD/MM/YYYY format
- Check that file encoding is UTF-8 or Windows-1255
- Verify required columns exist: תאריך, תיאור, סכום

## Next Steps (Iteration 2)

- Document upload endpoint
- OCR integration (Google Vision API)
- LLM extraction (Gemini API)

## License

MIT License - Hackathon Project

