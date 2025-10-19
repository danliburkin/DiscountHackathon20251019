# 🚀 Recon-AI Hackathon Quickstart Guide

## 🎯 What is Recon-AI?

**Recon-AI** is an AI-powered bank transaction reconciliation system that automatically matches bank transactions to receipts/invoices using OCR + LLM technology.

**Built for**: Israeli market with Hebrew language support  
**Tech Stack**: FastAPI + React + Supabase + Google AI APIs  
**Hackathon MVP**: 3 complete iterations in full-stack app

---

## ✨ Features

### ✅ Iteration 1: Transaction Upload
- Upload CSV bank statements (Hebrew support)
- Parse DD/MM/YYYY dates, ₪ currency
- Display transactions in RTL table
- Summary statistics (debits, credits)

### ✅ Iteration 2: Document Processing
- Upload receipts/invoices (PDF, JPG, PNG)
- OCR text extraction (Google Vision API)
- LLM data extraction (Google Gemini)
- Extract: vendor, amount, date, description

### ✅ Iteration 3: AI Matching
- **Auto-match** transactions to documents
- Confidence scoring (exact/high/medium)
- Fuzzy matching by amount + date + vendor
- Manual unmatch capability
- Unmatched items review

---

## 🏃 Quick Start (5 Minutes)

### Prerequisites
- Node.js 18+ and npm
- Python 3.9+
- Supabase account (free tier)
- Google Cloud account (Vision API + Gemini API)

### 1️⃣ Clone & Setup Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
# Create backend/.env with:
SUPABASE_URL=your-supabase-url
SUPABASE_KEY=your-supabase-anon-key
GEMINI_API_KEY=your-gemini-api-key
GOOGLE_APPLICATION_CREDENTIALS=path-to-vision-api-credentials.json
ALLOWED_ORIGINS=http://localhost:5173

# Start backend
uvicorn main:app --reload --port 8000
```

**Backend running at**: http://localhost:8000  
**API Docs**: http://localhost:8000/api/docs

### 2️⃣ Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start frontend
npm run dev
```

**Frontend running at**: http://localhost:5173

### 3️⃣ Setup Database

1. Go to Supabase Dashboard → SQL Editor
2. Run the schema from `docs/database_schema.sql`
3. Create Storage bucket:
   - Name: `recon-documents`
   - Public: No (private bucket)

---

## 📊 Demo Flow

### Step 1: Upload Transactions
1. Open http://localhost:5173
2. Click on Step 1 card
3. Upload `sample_data/transactions_sample.csv`
4. View 65 transactions parsed
5. Click **"המשך למסמכים →"** (Continue to Documents)

### Step 2: Upload Documents
1. Upload sample receipt images (PDF/JPG/PNG)
2. Wait for OCR + LLM processing
3. View extracted data (vendor, amount, date)
4. Click **"המשך להתאמות →"** (Continue to Matching)

### Step 3: AI Matching
1. Click **"🔍 הרץ התאמה אוטומטית"** (Run Automatic Matching)
2. View matching summary dashboard
3. Filter by confidence level (Exact/High/Medium)
4. Review matched pairs
5. Unmatch incorrect matches
6. See unmatched transactions and orphaned documents

---

## 🎨 UI Features

### Hebrew RTL Support
- ✅ Full right-to-left layout
- ✅ Rubik font (Google Fonts)
- ✅ Hebrew + English dual labels
- ✅ Mobile responsive (375px+)

### Color Scheme
- Primary: `#018c52` (green)
- Success: `#018c52`
- Warning: `#FFA726` (orange)
- Error: `#E53935` (red)
- Info: `#42A5F5` (blue)

### Components
- 3-step progress indicator
- Drag-and-drop file upload
- Transaction table with Hebrew alignment
- Document cards with status badges
- Match cards with confidence bars
- Summary statistics dashboard
- Filter tabs

---

## 🔌 API Endpoints

### Sessions
- `POST /api/v1/sessions` - Create new session

### Transactions
- `POST /api/v1/sessions/{id}/transactions/upload` - Upload CSV
- `GET /api/v1/sessions/{id}/transactions` - Get all transactions

### Documents
- `POST /api/v1/sessions/{id}/documents/upload` - Upload documents
- `GET /api/v1/sessions/{id}/documents` - Get all documents

### Matching
- `POST /api/v1/sessions/{id}/matching/run` - Run auto-matching
- `POST /api/v1/sessions/{id}/matching/manual` - Manual match
- `DELETE /api/v1/sessions/{id}/matching/{match_id}` - Unmatch
- `GET /api/v1/sessions/{id}/matching` - Get all matches

---

## 🧪 Testing with Sample Data

### Sample Transactions CSV
File: `sample_data/transactions_sample.csv`
- 65 transactions
- Date range: 01/09/2024 - 09/10/2024
- Total debits: -₪42,538.60
- Total credits: +₪48,817.00

### Expected Results
- All transactions parsed successfully
- Hebrew text displays correctly (RTL)
- Dates in DD/MM/YYYY format
- Amounts with ₪ symbol

---

## 🐛 Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.9+

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check .env file exists
cat backend/.env
```

### Frontend won't start
```bash
# Clear node_modules
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version  # Should be 18+
```

### Database errors
- Verify Supabase URL and key in `.env`
- Run database schema from `docs/database_schema.sql`
- Check table names match (sessions, transactions, documents, matches)

### OCR not working
- Verify `GOOGLE_APPLICATION_CREDENTIALS` path is correct
- Check Google Vision API is enabled
- Verify JSON key file has Vision API permissions

### Gemini extraction fails
- Verify `GEMINI_API_KEY` is correct
- Check Gemini API quota (free tier limits)
- Review backend logs for detailed errors

---

## 📁 Project Structure

```
recon-ai/
├── backend/
│   ├── main.py              # FastAPI app
│   ├── requirements.txt     # Python dependencies
│   ├── routers/
│   │   ├── sessions.py      # Session endpoints
│   │   ├── transactions.py  # Transaction endpoints
│   │   ├── documents.py     # Document endpoints
│   │   └── matching.py      # Matching endpoints
│   ├── services/
│   │   ├── csv_parser.py    # CSV parsing with Hebrew
│   │   ├── ocr_service.py   # Google Vision OCR
│   │   ├── gemini_service.py # Gemini LLM extraction
│   │   └── matching_service.py # AI matching algorithm
│   └── utils/
│       ├── supabase_client.py # Database client
│       └── storage_client.py  # File storage
├── frontend/
│   ├── src/
│   │   ├── App.tsx          # Main app
│   │   ├── components/
│   │   │   ├── ProgressIndicator.tsx
│   │   │   ├── Step1_TransactionUpload.tsx
│   │   │   ├── Step2_DocumentUpload.tsx
│   │   │   ├── Step3_Matching.tsx
│   │   │   ├── FileUpload.tsx
│   │   │   ├── TransactionTable.tsx
│   │   │   ├── DocumentCard.tsx
│   │   │   └── MatchCard.tsx
│   │   └── services/
│   │       └── api.ts       # API client
│   ├── tailwind.config.js   # Tailwind + RTL
│   └── package.json
├── docs/
│   ├── PRD.md               # Product requirements
│   ├── TECH_BRIEF.md        # Technical specs
│   ├── UI_SPEC.md           # UI design guide
│   └── database_schema.sql  # Database DDL
└── sample_data/
    └── transactions_sample.csv
```

---

## 🎬 Demo Tips

### Preparation
1. **Pre-load sample data** before demo
2. **Test full flow** end-to-end
3. **Prepare 2-3 sample receipts** that match transactions
4. **Clear browser cache** for fresh demo

### Talking Points
- **Hebrew support**: Show RTL layout, date parsing
- **AI-powered**: Highlight OCR + LLM extraction
- **Auto-matching**: Emphasize confidence scoring
- **User-friendly**: Drag-and-drop, visual feedback
- **Enterprise-ready**: Supabase scalability, API-first

### Common Questions
- **Q**: How accurate is the matching?  
  **A**: 80-100% confidence based on amount, date, and vendor fuzzy matching

- **Q**: What file types supported?  
  **A**: CSV for transactions, PDF/JPG/PNG for documents

- **Q**: Can I manually match?  
  **A**: Yes, manual matching endpoint available (UI coming soon)

- **Q**: How does it scale?  
  **A**: Built on Supabase PostgreSQL, can handle thousands of transactions

---

## 🚀 Deployment (Post-Hackathon)

### Backend
- Deploy to Render/Railway/Fly.io
- Set environment variables
- Connect to production Supabase

### Frontend
- Build: `npm run build`
- Deploy to Vercel/Netlify
- Set API_BASE_URL to production backend

### Database
- Already on Supabase (cloud)
- Enable RLS policies for security
- Setup backups

---

## 📄 License

MIT License - Built for Hackathon

---

## 👥 Team

Recon-AI Hackathon Team

---

## 🎉 Hackathon Checklist

- [x] ✅ Backend API (FastAPI + Supabase)
- [x] ✅ Frontend UI (React + Vite + Tailwind)
- [x] ✅ Iteration 1: Transaction Upload
- [x] ✅ Iteration 2: Document Processing (OCR + LLM)
- [x] ✅ Iteration 3: AI Matching
- [x] ✅ Hebrew/RTL support
- [x] ✅ Mobile responsive
- [x] ✅ API documentation
- [x] ✅ Sample data
- [ ] 🎬 Demo video
- [ ] 📊 Presentation slides
- [ ] 🚀 Deploy to production

---

**Status**: ✅ **READY FOR DEMO!**

Good luck! 🍀





