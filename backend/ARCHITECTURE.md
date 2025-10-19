# Recon-AI Backend Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Client                               │
│                  (Browser / Frontend)                        │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTP/REST
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                    FastAPI Backend                           │
│                  (main.py - Port 8000)                       │
│                                                               │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 CORS Middleware                      │    │
│  │        (Allow: localhost:5173, localhost:3000)       │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌────────────────────┐    ┌────────────────────────┐       │
│  │  Sessions Router   │    │ Transactions Router    │       │
│  │  /api/v1/sessions  │    │ /api/v1/sessions/{id}/ │       │
│  │                    │    │    transactions/       │       │
│  │ • POST /          │    │ • POST /upload         │       │
│  │ • DELETE /{id}    │    │ • GET /                │       │
│  │ • GET /{id}       │    │                        │       │
│  └────────┬───────────┘    └──────────┬─────────────┘       │
│           │                           │                      │
│           └──────────┬────────────────┘                      │
│                      │                                       │
│           ┌──────────▼──────────┐                            │
│           │   CSV Parser        │                            │
│           │  (services/)        │                            │
│           │                     │                            │
│           │ • Parse Hebrew CSV  │                            │
│           │ • DD/MM/YYYY dates  │                            │
│           │ • Strip ₪ symbols   │                            │
│           │ • Validate data     │                            │
│           └──────────┬──────────┘                            │
│                      │                                       │
│           ┌──────────▼──────────┐                            │
│           │  Supabase Client    │                            │
│           │    (utils/)         │                            │
│           │                     │                            │
│           │ • Connection pool   │                            │
│           │ • Query execution   │                            │
│           └──────────┬──────────┘                            │
│                      │                                       │
└──────────────────────┼──────────────────────────────────────┘
                       │
                       │ PostgreSQL Wire Protocol
                       │
┌──────────────────────▼──────────────────────────────────────┐
│                  Supabase Database                           │
│                    (PostgreSQL)                              │
│                                                               │
│  ┌─────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │  sessions   │  │ transactions │  │  documents   │       │
│  │             │  │              │  │  (Iter 2)    │       │
│  │ • id (PK)   │  │ • id (PK)    │  │              │       │
│  │ • created   │  │ • session_id │  │              │       │
│  │ • expires   │  │ • date       │  │              │       │
│  │ • metadata  │  │ • description│  │              │       │
│  └─────────────┘  │ • amount     │  └──────────────┘       │
│                   │ • balance    │                          │
│                   │ • currency   │                          │
│                   └──────────────┘                          │
│                                                               │
│  Indexes:                                                    │
│  • idx_transactions_session (session_id)                    │
│  • idx_transactions_date (date)                             │
│  • idx_transactions_amount (amount)                         │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### Upload Transaction CSV

```
1. Client uploads CSV file
   └──> POST /api/v1/sessions/{id}/transactions/upload

2. FastAPI receives file
   └──> Validates file type (.csv, .txt)
   └──> Validates file size (max 10MB)

3. CSV Parser processes file
   └──> Tries encodings: utf-8, windows-1255, iso-8859-8
   └──> Maps columns: תאריך→date, תיאור→description, סכום→amount
   └──> Parses dates: DD/MM/YYYY → YYYY-MM-DD
   └──> Cleans amounts: "₪-450.50" → -450.50
   └──> Validates all rows

4. Calculates summary
   └──> Transaction count
   └──> Total debits (negative amounts)
   └──> Total credits (positive amounts)
   └──> Date range (min/max dates)

5. Supabase Client inserts data
   └──> Batch insert all transactions
   └──> Links to session_id
   └──> Returns inserted records with IDs

6. Response sent to client
   └──> Summary statistics
   └──> Full transaction list
   └──> HTTP 201 Created
```

## File Organization

```
backend/
│
├── 🚀 Application Entry Points
│   ├── main.py                  # FastAPI app + CORS config
│   ├── setup.bat                # Windows quick setup
│   └── start_server.bat         # Windows server start
│
├── 📡 API Routes
│   └── routers/
│       ├── sessions.py          # Session management
│       └── transactions.py      # Transaction operations
│
├── 🔧 Business Logic
│   └── services/
│       └── csv_parser.py        # CSV parsing with Hebrew
│
├── 🗄️ Data Access
│   └── utils/
│       └── supabase_client.py   # Database connection
│
├── 🧪 Testing & Setup
│   ├── test_api.py              # API test suite
│   └── setup_env.py             # Interactive .env setup
│
├── 📚 Documentation
│   ├── README.md                # Full documentation
│   ├── QUICKSTART.md            # 5-min setup guide
│   ├── ARCHITECTURE.md          # This file
│   └── ENV_TEMPLATE.txt         # Config template
│
└── 📦 Dependencies
    └── requirements.txt         # Python packages
```

## Request/Response Flow

### Example: Upload CSV

**Request:**
```http
POST /api/v1/sessions/abc-123-def-456/transactions/upload HTTP/1.1
Host: localhost:8000
Content-Type: multipart/form-data; boundary=----WebKitFormBoundary
Origin: http://localhost:5173

------WebKitFormBoundary
Content-Disposition: form-data; name="file"; filename="trans.csv"
Content-Type: text/csv

תאריך,תיאור,סכום,יתרה
01/09/2024,חברת החשמל,-450.50,25430.20
02/09/2024,הפקדה שכר,15000.00,40430.20
------WebKitFormBoundary--
```

**Response:**
```json
{
  "transaction_count": 2,
  "total_debits": -450.50,
  "total_credits": 15000.00,
  "date_range": {
    "start": "2024-09-01",
    "end": "2024-09-02"
  },
  "transactions": [
    {
      "id": "uuid-1",
      "session_id": "abc-123-def-456",
      "date": "2024-09-01",
      "description": "חברת החשמל",
      "amount": -450.50,
      "balance": 25430.20,
      "currency": "ILS",
      "original_row": 1,
      "created_at": "2024-10-09T12:00:00Z"
    },
    {
      "id": "uuid-2",
      "session_id": "abc-123-def-456",
      "date": "2024-09-02",
      "description": "הפקדה שכר",
      "amount": 15000.00,
      "balance": 40430.20,
      "currency": "ILS",
      "original_row": 2,
      "created_at": "2024-10-09T12:00:01Z"
    }
  ]
}
```

## Error Handling

```
┌─────────────────────────────────────────┐
│         Error Handling Flow             │
└─────────────────────────────────────────┘

File Upload
    ├── Invalid file type
    │   └── 400: "Only CSV files supported"
    │
    ├── File too large (>10MB)
    │   └── 400: "File exceeds 10MB limit"
    │
    └── Session not found
        └── 404: "Session {id} not found"

CSV Parsing
    ├── Encoding errors
    │   └── Try: utf-8 → windows-1255 → iso-8859-8
    │   └── 400: "Unable to decode CSV"
    │
    ├── Missing columns
    │   └── 400: "Missing: תאריך, תיאור, סכום"
    │
    ├── Invalid dates
    │   └── 400: "Expected DD/MM/YYYY format"
    │
    └── Invalid amounts
        └── 400: "Amounts must be numeric"

Database Operations
    ├── Connection failed
    │   └── 500: "Database connection error"
    │
    ├── Insert failed
    │   └── 500: "Failed to insert transactions"
    │
    └── Query failed
        └── 500: "Error retrieving transactions"

Global Errors
    └── Unexpected exceptions
        └── 500: "Internal server error"
```

## Security Features

```
┌─────────────────────────────────────────┐
│           Security Layers               │
└─────────────────────────────────────────┘

1. CORS Protection
   └── Only allowed origins: localhost:5173, localhost:3000
   └── Credentials: allowed
   └── Methods: all
   └── Headers: all

2. Input Validation
   └── File type checking (CSV only)
   └── File size limits (10MB)
   └── Data type validation (Pydantic models)
   └── SQL injection prevention (parameterized queries)

3. Environment Variables
   └── .env file (gitignored)
   └── No hardcoded credentials
   └── Separate dev/prod configs

4. Database Security
   └── Supabase Row Level Security (RLS)
   └── Foreign key constraints
   └── CASCADE deletion
   └── UUID primary keys

5. Session Management
   └── Auto-expiration (7 days)
   └── UUID-based session IDs
   └── No authentication required (MVP)
```

## Performance Considerations

```
┌─────────────────────────────────────────┐
│         Performance Features            │
└─────────────────────────────────────────┘

1. Database Indexes
   ├── idx_transactions_session (fast session lookup)
   ├── idx_transactions_date (date range queries)
   └── idx_transactions_amount (amount filtering)

2. Batch Operations
   └── Bulk insert transactions (not one-by-one)
   └── Single database round-trip

3. CSV Parsing
   └── Pandas vectorized operations
   └── Memory-efficient streaming (BytesIO)
   └── Early validation (fail fast)

4. Connection Pooling
   └── Supabase client reuse
   └── Persistent connections
   └── Connection timeout handling

5. Response Optimization
   └── Minimal data transfer
   └── Gzip compression (uvicorn)
   └── JSON serialization (FastAPI)
```

## Scalability

### Current Limits (MVP)
- Max file size: 10MB
- Max transactions per CSV: ~10,000
- Session expiry: 7 days
- Concurrent requests: 100+ (uvicorn)

### Future Improvements (Post-MVP)
- [ ] Async file processing (Celery)
- [ ] Pagination for large result sets
- [ ] Caching (Redis)
- [ ] Rate limiting (per IP)
- [ ] File upload to S3/Supabase Storage
- [ ] WebSocket for real-time updates

## Monitoring & Debugging

### Logs
```python
# uvicorn logs show:
INFO:     127.0.0.1:52134 - "POST /api/v1/sessions HTTP/1.1" 201 Created
INFO:     127.0.0.1:52135 - "POST /api/v1/sessions/abc/transactions/upload HTTP/1.1" 201 Created
```

### Debug Mode
```bash
# Enable detailed logging
uvicorn main:app --reload --log-level debug
```

### Health Check
```bash
curl http://localhost:8000/health
# Response: {"status": "healthy", "message": "API is running"}
```

## Extension Points (Iteration 2 & 3)

```
Current: Iteration 1
    └── Sessions
    └── Transactions (CSV upload)

Future: Iteration 2
    └── Document upload (images, PDFs)
    └── OCR extraction (Google Vision)
    └── LLM data extraction (Gemini)
    └── Document storage (Supabase Storage)

Future: Iteration 3
    └── Matching algorithm
    └── Confidence scoring
    └── Manual matching
    └── Export to PDF/Excel
```

---

**Architecture Status**: ✅ Production-ready for Iteration 1  
**Next**: Build frontend or proceed to Iteration 2

