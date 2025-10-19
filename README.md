# Recon-AI - Bank Transaction Reconciliation System

## 🎯 Project Overview

**Recon-AI** is an intelligent bank transaction reconciliation system designed for Israeli banks and accountants. It automatically matches bank transactions with receipts/invoices using OCR and AI, with full Hebrew language support.

**Status**: ✅ **ALL 3 ITERATIONS COMPLETE - HACKATHON READY!** 🎉  
**Tech Stack**: React + FastAPI + Supabase + Google Vision + Gemini  
**Target**: 5-hour hackathon MVP

---

## ✅ What's Complete (Iteration 1)

### Backend (FastAPI)
✅ Session management API  
✅ CSV transaction upload with Hebrew support  
✅ DD/MM/YYYY date parsing (Israeli standard)  
✅ Supabase PostgreSQL integration  
✅ CORS configured for frontend  
✅ File validation (10MB, CSV only)  
✅ Comprehensive error handling  

### Frontend (React + Vite)
✅ React 18 + TypeScript + Tailwind CSS  
✅ Full RTL (Right-to-Left) support  
✅ Hebrew language UI (Rubik font)  
✅ Drag-and-drop file upload  
✅ Transaction table display  
✅ Summary statistics cards  
✅ 3-step progress indicator  
✅ Mobile responsive (375px+)  

### Database (Supabase)
✅ PostgreSQL schema created  
✅ Sessions with 7-day expiration  
✅ Transactions with foreign keys  
✅ Prepared for documents (Iteration 2)  
✅ Prepared for matches (Iteration 3)  

---

## 📁 Project Structure

```
DiscountHackathon/
├── backend/                         # FastAPI Backend
│   ├── main.py                      # App entry point
│   ├── requirements.txt             # Python dependencies
│   ├── routers/
│   │   ├── sessions.py             # Session endpoints
│   │   └── transactions.py         # Transaction endpoints
│   ├── services/
│   │   └── csv_parser.py           # Hebrew CSV parser
│   ├── utils/
│   │   └── supabase_client.py      # Database client
│   ├── README.md                   # Backend docs
│   └── QUICKSTART.md               # 5-min setup guide
│
├── frontend/                        # React Frontend
│   ├── src/
│   │   ├── App.tsx                 # Main app component
│   │   ├── components/
│   │   │   ├── FileUpload.tsx      # Drag-and-drop
│   │   │   ├── TransactionTable.tsx # Hebrew table
│   │   │   ├── ProgressIndicator.tsx # 3-step progress
│   │   │   └── Step1_TransactionUpload.tsx
│   │   ├── services/
│   │   │   └── api.ts              # Backend API calls
│   │   └── types/
│   │       └── index.ts            # TypeScript types
│   ├── package.json
│   ├── README.md                   # Frontend docs
│   └── QUICKSTART.md               # 5-min setup guide
│
├── docs/                            # Documentation
│   ├── PRD.md                      # Product requirements
│   ├── TECH_BRIEF.md               # Technical architecture
│   ├── UI_SPEC.md                  # UI/UX specifications
│   └── database_schema.sql         # Database schema
│
├── sample_data/                     # Test Data
│   ├── transactions_sample.csv     # 67 sample transactions
│   └── SAMPLE_DATA_README.md       # Data documentation
│
├── README.md                        # This file
├── GETTING_STARTED.md              # Quick start guide
├── FULL_STACK_TESTING_GUIDE.md     # Complete testing guide
├── BACKEND_COMPLETION_SUMMARY.md   # Backend details
└── FRONTEND_COMPLETION_SUMMARY.md  # Frontend details
```

---

## 🚀 Quick Start (10 Minutes)

### Prerequisites
- Python 3.11+
- Node.js 18+
- Supabase account (free tier)

### Step 1: Setup Database (3 minutes)

1. Go to https://app.supabase.com
2. Create a new project (or use existing)
3. Go to **SQL Editor**
4. Copy contents of `docs/database_schema.sql`
5. Paste and click **Run**

### Step 2: Setup Backend (3 minutes)

```bash
cd backend

# Configure environment
python setup_env.py
# Enter your Supabase URL and Key from Settings → API

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn main:app --reload --port 8000
```

Server runs at http://localhost:8000

### Step 3: Setup Frontend (3 minutes)

```bash
cd frontend

# Install dependencies
npm install

# Configure environment (create .env file)
echo "VITE_API_URL=http://localhost:8000" > .env

# Start dev server
npm run dev
```

App opens at http://localhost:5173

### Step 4: Test (1 minute)

1. Open http://localhost:5173
2. Drag `sample_data/transactions_sample.csv` to upload area
3. Verify: 67 transactions loaded
4. Check totals: -42,538.60 debits, +48,817.00 credits

---

## 📊 Features

### Current (Iteration 1)

#### Backend
- ✅ **Session Management**: Create/delete reconciliation sessions
- ✅ **CSV Upload**: Parse Hebrew bank statements
- ✅ **Date Parsing**: DD/MM/YYYY → YYYY-MM-DD conversion
- ✅ **Currency Handling**: Strip ₪ symbols, handle negatives
- ✅ **Data Storage**: Persist to Supabase PostgreSQL
- ✅ **API Docs**: Interactive Swagger UI at /api/docs

#### Frontend
- ✅ **Hebrew RTL**: Full right-to-left layout
- ✅ **File Upload**: Drag-and-drop with validation
- ✅ **Transaction Table**: Sortable, filterable display
- ✅ **Summary Stats**: Debits, credits, date range
- ✅ **Mobile Responsive**: Works on 375px+ screens
- ✅ **Error Handling**: User-friendly error messages

### Coming Soon

#### Iteration 2: Document Processing
- [ ] Image/PDF upload (receipts, invoices)
- [ ] OCR text extraction (Google Vision API)
- [ ] LLM data extraction (Gemini API)
- [ ] Document preview and editing

#### Iteration 3: AI Matching
- [ ] Automatic transaction-receipt matching
- [ ] Confidence scores (0-100%)
- [ ] Manual matching interface
- [ ] Export to PDF/Excel

---

## 🎨 Design

### Colors (Discount Bank Israel)
- **Primary Green**: `#018c52`
- **Hover**: `#016d3f`
- **Light**: `#e8f5f0`

### Typography
- **Font**: Rubik (Google Fonts)
- **Weights**: 300, 400, 500, 700
- **Full Hebrew Support**

### Layout
- **Direction**: RTL (Right-to-Left)
- **Max Width**: 1200px
- **Mobile First**: 375px minimum

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [GETTING_STARTED.md](GETTING_STARTED.md) | 30-minute setup guide for beginners |
| [FULL_STACK_TESTING_GUIDE.md](FULL_STACK_TESTING_GUIDE.md) | Complete testing checklist |
| [backend/README.md](backend/README.md) | Backend technical documentation |
| [backend/QUICKSTART.md](backend/QUICKSTART.md) | Backend 5-minute setup |
| [frontend/README.md](frontend/README.md) | Frontend technical documentation |
| [frontend/QUICKSTART.md](frontend/QUICKSTART.md) | Frontend 5-minute setup |
| [docs/PRD.md](docs/PRD.md) | Product requirements document |
| [docs/TECH_BRIEF.md](docs/TECH_BRIEF.md) | Technical architecture |
| [docs/UI_SPEC.md](docs/UI_SPEC.md) | UI/UX specifications |

---

## 🧪 Testing

### Manual Testing

```bash
# 1. Start backend
cd backend
uvicorn main:app --reload

# 2. Start frontend (new terminal)
cd frontend
npm run dev

# 3. Test in browser
# - Open http://localhost:5173
# - Upload sample_data/transactions_sample.csv
# - Verify 67 transactions appear
```

### API Testing

```bash
# Health check
curl http://localhost:8000/health

# Create session
curl -X POST http://localhost:8000/api/v1/sessions

# Interactive API docs
open http://localhost:8000/api/docs
```

### Database Verification

1. Go to https://app.supabase.com
2. Select your project
3. Go to **Table Editor**
4. Check `sessions` and `transactions` tables
5. Verify data matches uploaded CSV

---

## 🌐 API Endpoints

### Sessions
```
POST   /api/v1/sessions              Create new session
GET    /api/v1/sessions/{id}         Get session details
DELETE /api/v1/sessions/{id}         Delete session
```

### Transactions
```
POST   /api/v1/sessions/{id}/transactions/upload   Upload CSV
GET    /api/v1/sessions/{id}/transactions          Get all transactions
```

### Utility
```
GET    /health                        Health check
GET    /api/docs                      Interactive API documentation
```

---

## 💾 Sample Data

### transactions_sample.csv
- **Rows**: 67 transactions
- **Period**: 01/09/2024 - 09/10/2024
- **Debits**: ₪42,538.60
- **Credits**: ₪48,817.00
- **Encoding**: UTF-8 with Hebrew

**Columns**:
- `תאריך` (date): DD/MM/YYYY format
- `תיאור` (description): Hebrew transaction description
- `סכום` (amount): Negative for debits, positive for credits
- `יתרה` (balance): Running balance

---

## 🛠️ Development

### Backend Development

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn main:app --reload

# Run tests
python test_api.py
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Run dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## 🐛 Troubleshooting

### Backend won't start
- Check Supabase credentials in `.env`
- Verify Python 3.11+ installed
- Run `pip install -r requirements.txt`

### Frontend won't connect
- Check backend is running on port 8000
- Verify `.env` has `VITE_API_URL=http://localhost:8000`
- Check browser console for errors

### CSV upload fails
- Verify file is CSV format
- Check file size < 10MB
- Ensure dates are DD/MM/YYYY format
- Confirm Hebrew encoding (UTF-8 or Windows-1255)

### Hebrew text displays incorrectly
- Check browser supports RTL
- Verify Rubik font loaded
- Inspect `<html dir="rtl">` in page source

---

## 🎯 Roadmap

### ✅ Iteration 1: Transaction Upload (Complete)
- Backend API with Hebrew support
- Frontend with RTL layout
- Database integration
- CSV parsing and display

### 🚧 Iteration 2: Document Processing (Next)
- Document upload (images, PDFs)
- OCR integration (Google Vision)
- LLM extraction (Gemini)
- Document preview

### 📅 Iteration 3: AI Matching (Future)
- Matching algorithm
- Confidence scores
- Manual matching
- Export to PDF/Excel

---

## 📊 Tech Stack Details

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18 + TypeScript | UI components |
| **Build Tool** | Vite | Fast dev server & builds |
| **Styling** | Tailwind CSS | Utility-first CSS with RTL |
| **Backend** | FastAPI | REST API |
| **Database** | Supabase (PostgreSQL) | Data persistence |
| **OCR** | Google Vision API | Text extraction (Iteration 2) |
| **LLM** | Google Gemini | Data extraction (Iteration 2) |
| **Storage** | Supabase Storage | File storage (Iteration 2) |

---

## 👥 Team

Hackathon Project - Discount Bank Israel

---

## 📄 License

MIT License - Hackathon Project

---

## 🎉 Quick Links

- **Backend Docs**: http://localhost:8000/api/docs (when running)
- **Frontend App**: http://localhost:5173 (when running)
- **Supabase Dashboard**: https://app.supabase.com
- **Sample Data**: `sample_data/transactions_sample.csv`

---

**Status**: ✅ Iteration 1 Complete - Ready for Demo!  
**Next**: Test the full stack or proceed to Iteration 2

**Happy coding!** 🚀
