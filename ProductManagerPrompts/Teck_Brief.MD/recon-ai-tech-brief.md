# Technical Brief: Recon-AI MVP

**Version:** 1.0  
**Date:** October 8, 2025  
**Development Timeline:** 5 hours (3 iterations)  
**Target Environment:** Cloud-based SPA with free tier services

---

## 1. Technology Stack

### 1.1 Recommended Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Frontend** | React 18 + Vite | Fast dev server, excellent Hebrew/RTL support, component reusability |
| **Styling** | Tailwind CSS 3 | Rapid prototyping, built-in RTL support (`dir="rtl"`), responsive utilities |
| **Backend** | FastAPI (Python 3.11+) | Fast development, automatic OpenAPI docs, async support, Python ecosystem for OCR/LLM |
| **Database** | Supabase (PostgreSQL) | Free tier (500MB), hosted, built-in storage for files, real-time capabilities |
| **File Storage** | Supabase Storage | 1GB free, integrated with PostgreSQL, presigned URLs for secure access |
| **OCR Service** | Google Vision API | Best Hebrew support, 1000 requests/month free, high accuracy |
| **LLM Service** | Anthropic Claude API | Structured JSON extraction, Hebrew support, reliable output format |
| **Deployment** | Vercel (Frontend) + Render (Backend) | Free tier for both, auto-deploy from Git, HTTPS included |

### 1.2 Alternative Stack (If budget is absolute zero)

| Component | Alternative | Trade-off |
|-----------|------------|-----------|
| Database | SQLite (local file) | No cloud costs, but harder to scale |
| OCR | Tesseract.js | Free but lower Hebrew accuracy (70% vs 95%) |
| LLM | OpenAI GPT-4o-mini | Cheaper but less reliable JSON extraction |
| Backend Hosting | Railway (free trial) | 500 hours/month free trial |

**Recommendation:** Use primary stack - free tiers sufficient for MVP, better user experience.

---

## 2. System Architecture

### 2.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                      Client Browser                      │
│  ┌───────────────────────────────────────────────────┐  │
│  │  React SPA (Vercel)                                │  │
│  │  - File upload UI                                  │  │
│  │  - Data display tables                             │  │
│  │  - Matching review interface                       │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────┘
                  │ HTTPS/REST API
                  ▼
┌─────────────────────────────────────────────────────────┐
│              FastAPI Backend (Render)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ Transaction  │  │  Document    │  │  Matching    │  │
│  │  Ingestion   │  │  Processing  │  │   Engine     │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────┬──────────────┬──────────────────────┬──────────────┘
     │              │                      │
     │              │                      │
     ▼              ▼                      ▼
┌─────────┐  ┌──────────────┐      ┌─────────────┐
│Supabase │  │Google Vision │      │Claude API   │
│PostgreSQL│  │     API      │      │ (Anthropic) │
└─────────┘  └──────────────┘      └─────────────┘
```

### 2.2 Data Flow

**Step 1: Transaction Upload**
```
User uploads CSV → FastAPI parses → Store in Supabase → Return to frontend
```

**Step 2: Document Processing**
```
User uploads files → Upload to Supabase Storage → 
For each file:
  - Extract text (Google Vision API for images/PDFs, library for DOCX)
  - Send text to Claude API for structured extraction
  - Store results in Supabase
  - Return extraction data to frontend
```

**Step 3: Matching**
```
Frontend requests matching → Backend runs matching algorithm →
Returns matched pairs + orphaned items → Display in UI →
User exports report
```

---

## 3. API Specification

### 3.1 Base URL

```
Development: http://localhost:8000
Production: https://recon-ai-api.onrender.com
```

### 3.2 Endpoints

#### 3.2.1 Session Management

**Create Session**
```http
POST /api/v1/sessions
Content-Type: application/json

Response 201:
{
  "session_id": "uuid-string",
  "created_at": "2024-10-08T12:00:00Z",
  "expires_at": "2024-10-15T12:00:00Z"
}
```

**Delete Session**
```http
DELETE /api/v1/sessions/{session_id}

Response 204: No Content
```

#### 3.2.2 Transaction Upload

**Upload CSV**
```http
POST /api/v1/sessions/{session_id}/transactions/upload
Content-Type: multipart/form-data

Body:
- file: CSV file (max 10MB)

Response 201:
{
  "transaction_count": 45,
  "total_debits": -8320.00,
  "total_credits": 12450.00,
  "date_range": {
    "start": "2024-09-01",
    "end": "2024-09-30"
  },
  "transactions": [
    {
      "id": "uuid",
      "date": "2024-09-01",
      "description": "משרד החשמל",
      "amount": -450.00,
      "balance": 12500.50,
      "currency": "ILS"
    }
  ]
}
```

**Parse Pasted Text**
```http
POST /api/v1/sessions/{session_id}/transactions/parse
Content-Type: application/json

Body:
{
  "text": "01/09/2024,משרד החשמל,-450.00,12500.50\n..."
}

Response 201: (same as upload)
```

**Get Transactions**
```http
GET /api/v1/sessions/{session_id}/transactions

Response 200:
{
  "transactions": [...]
}
```

#### 3.2.3 Document Processing

**Upload Documents**
```http
POST /api/v1/sessions/{session_id}/documents/upload
Content-Type: multipart/form-data

Body:
- files: Array of files (PDF, JPG, PNG, DOCX, TXT, HTML)

Response 202:
{
  "job_id": "uuid",
  "files_queued": 5,
  "message": "Processing started"
}
```

**Get Processing Status**
```http
GET /api/v1/sessions/{session_id}/documents/status/{job_id}

Response 200:
{
  "status": "processing",
  "completed": 3,
  "total": 5,
  "results": [
    {
      "document_id": "uuid",
      "filename": "receipt_01.jpg",
      "status": "completed",
      "extracted_data": {
        "vendor": "Microsoft Israel",
        "amount": 1250.00,
        "currency": "ILS",
        "date": "2024-09-05",
        "description": "Software License",
        "document_type": "receipt",
        "confidence": 85
      },
      "file_url": "https://supabase.co/storage/..."
    },
    {
      "document_id": "uuid",
      "filename": "invoice_02.pdf",
      "status": "processing",
      "extracted_data": null
    }
  ]
}
```

**Get All Documents**
```http
GET /api/v1/sessions/{session_id}/documents

Response 200:
{
  "documents": [...]
}
```

**Update Document (Manual Edit)**
```http
PATCH /api/v1/sessions/{session_id}/documents/{document_id}
Content-Type: application/json

Body:
{
  "vendor": "Corrected Vendor Name",
  "amount": 1250.00,
  "date": "2024-09-05",
  "description": "Updated description"
}

Response 200:
{
  "document_id": "uuid",
  "updated_fields": ["vendor", "description"]
}
```

#### 3.2.4 Matching

**Run Matching Algorithm**
```http
POST /api/v1/sessions/{session_id}/matching/run
Content-Type: application/json

Body:
{
  "tolerance_days": 14,
  "amount_tolerance": 0.01,
  "use_fuzzy_matching": true
}

Response 200:
{
  "summary": {
    "total_transactions": 45,
    "matched": 28,
    "suggested": 12,
    "unmatched": 5,
    "orphaned_documents": 3
  },
  "matches": [
    {
      "match_id": "uuid",
      "transaction_id": "uuid",
      "document_id": "uuid",
      "confidence": 100,
      "match_type": "exact",
      "transaction": {...},
      "document": {...}
    }
  ],
  "unmatched_transactions": [...],
  "orphaned_documents": [...]
}
```

**Manual Match**
```http
POST /api/v1/sessions/{session_id}/matching/manual
Content-Type: application/json

Body:
{
  "transaction_id": "uuid",
  "document_id": "uuid"
}

Response 201:
{
  "match_id": "uuid",
  "confidence": 100,
  "match_type": "manual"
}
```

**Unmatch**
```http
DELETE /api/v1/sessions/{session_id}/matching/{match_id}

Response 204: No Content
```

#### 3.2.5 Export

**Export Report**
```http
POST /api/v1/sessions/{session_id}/export
Content-Type: application/json

Body:
{
  "format": "pdf|excel|csv",
  "include": {
    "matched": true,
    "unmatched_transactions": true,
    "orphaned_documents": true,
    "summary": true
  }
}

Response 200:
{
  "download_url": "https://...",
  "filename": "recon_report_20241008_120000.pdf",
  "expires_at": "2024-10-08T13:00:00Z"
}
```

---

## 4. Database Schema

### 4.1 Supabase PostgreSQL Schema

```sql
-- Sessions table
CREATE TABLE sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  expires_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + INTERVAL '7 days',
  metadata JSONB
);

-- Transactions table
CREATE TABLE transactions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id UUID REFERENCES sessions(id) ON DELETE CASCADE,
  date DATE NOT NULL,
  description TEXT NOT NULL,
  amount DECIMAL(15, 2) NOT NULL,
  balance DECIMAL(15, 2),
  currency VARCHAR(3) DEFAULT 'ILS',
  original_row INTEGER,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_transactions_session ON transactions(session_id);
CREATE INDEX idx_transactions_date ON transactions(date);
CREATE INDEX idx_transactions_amount ON transactions(amount);

-- Documents table
CREATE TABLE documents (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id UUID REFERENCES sessions(id) ON DELETE CASCADE,
  filename TEXT NOT NULL,
  file_type VARCHAR(10),
  file_url TEXT,
  file_size INTEGER,
  status VARCHAR(20) DEFAULT 'pending', -- pending, processing, completed, failed
  ocr_text TEXT,
  vendor TEXT,
  amount DECIMAL(15, 2),
  currency VARCHAR(3),
  date DATE,
  description TEXT,
  document_type VARCHAR(20),
  confidence INTEGER,
  error_message TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  processed_at TIMESTAMP WITH TIME ZONE
);

CREATE INDEX idx_documents_session ON documents(session_id);
CREATE INDEX idx_documents_date ON documents(date);
CREATE INDEX idx_documents_amount ON documents(amount);
CREATE INDEX idx_documents_status ON documents(status);

-- Matches table
CREATE TABLE matches (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id UUID REFERENCES sessions(id) ON DELETE CASCADE,
  transaction_id UUID REFERENCES transactions(id) ON DELETE CASCADE,
  document_id UUID REFERENCES documents(id) ON DELETE CASCADE,
  confidence INTEGER NOT NULL,
  match_type VARCHAR(20) NOT NULL, -- exact, fuzzy, manual
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  created_by VARCHAR(20) DEFAULT 'system', -- system, user
  UNIQUE(transaction_id, document_id)
);

CREATE INDEX idx_matches_session ON matches(session_id);
CREATE INDEX idx_matches_transaction ON matches(transaction_id);
CREATE INDEX idx_matches_document ON matches(document_id);

-- Audit log table
CREATE TABLE audit_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id UUID REFERENCES sessions(id) ON DELETE CASCADE,
  action VARCHAR(50) NOT NULL,
  entity_type VARCHAR(50),
  entity_id UUID,
  changes JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_audit_session ON audit_log(session_id);
CREATE INDEX idx_audit_created ON audit_log(created_at);
```

### 4.2 Storage Buckets (Supabase Storage)

```
Bucket: recon-documents
├── {session_id}/
│   ├── receipts/
│   │   ├── {document_id}.jpg
│   │   └── {document_id}.pdf
│   └── exports/
│       └── {export_id}.pdf

Policies:
- Upload: Authenticated users only (or public for MVP)
- Download: Public read with signed URLs
- Retention: Auto-delete after 7 days
```

---

## 5. Core Backend Logic

### 5.1 CSV Parser (Python)

```python
import pandas as pd
from typing import List, Dict
from datetime import datetime

def parse_csv(file_content: bytes) -> List[Dict]:
    """
    Parse CSV with Hebrew support and flexible format detection.
    """
    # Try different encodings
    encodings = ['utf-8', 'windows-1255', 'iso-8859-8']
    
    for encoding in encodings:
        try:
            df = pd.read_csv(
                io.BytesIO(file_content),
                encoding=encoding,
                parse_dates=False  # Manual date parsing for DD/MM/YYYY
            )
            break
        except UnicodeDecodeError:
            continue
    
    # Normalize column names
    column_mapping = {
        'תאריך': 'date',
        'date': 'date',
        'תיאור': 'description',
        'description': 'description',
        'סכום': 'amount',
        'amount': 'amount',
        'יתרה': 'balance',
        'balance': 'balance'
    }
    
    df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns}, inplace=True)
    
    # Parse dates (Israeli format: DD/MM/YYYY)
    df['date'] = pd.to_datetime(df['date'], format='%d/%m/%Y', errors='coerce')
    
    # Clean amounts (remove currency symbols, convert to float)
    df['amount'] = df['amount'].astype(str).str.replace('[₪$,]', '', regex=True).astype(float)
    
    if 'balance' in df.columns:
        df['balance'] = df['balance'].astype(str).str.replace('[₪$,]', '', regex=True).astype(float)
    
    # Convert to list of dicts
    transactions = df.to_dict('records')
    
    return transactions
```

### 5.2 OCR Integration (Google Vision API)

```python
from google.cloud import vision
import io

def extract_text_from_image(file_content: bytes) -> str:
    """
    Extract text from image or PDF using Google Vision API.
    """
    client = vision.ImageAnnotatorClient()
    
    image = vision.Image(content=file_content)
    
    response = client.document_text_detection(
        image=image,
        image_context={'language_hints': ['he', 'en']}
    )
    
    if response.error.message:
        raise Exception(f"OCR Error: {response.error.message}")
    
    return response.full_text_annotation.text
```

### 5.3 LLM Extraction (Claude API)

```python
import anthropic
import json

def extract_structured_data(ocr_text: str) -> Dict:
    """
    Use Claude to extract structured fields from OCR text.
    """
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    
    prompt = f"""Extract the following fields from this receipt/invoice text. Respond ONLY with valid JSON.

Text:
{ocr_text}

Required JSON format:
{{
  "vendor": "string (company/merchant name)",
  "amount": number (total amount paid),
  "currency": "string (ILS or USD)",
  "date": "string (DD/MM/YYYY format)",
  "description": "string (brief summary)",
  "document_type": "string (receipt|invoice|contract|other)",
  "confidence": number (0-100, your confidence in extraction)
}}

If a field cannot be determined, use null. For Hebrew text, transliterate vendor name to English if possible."""
    
    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    response_text = message.content[0].text
    
    # Strip markdown code blocks if present
    response_text = response_text.replace('```json\n', '').replace('\n```', '').strip()
    
    try:
        data = json.loads(response_text)
        return data
    except json.JSONDecodeError:
        return {
            "vendor": None,
            "amount": None,
            "currency": None,
            "date": None,
            "description": None,
            "document_type": "other",
            "confidence": 0
        }
```

### 5.4 Matching Algorithm

```python
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
from difflib import SequenceMatcher

def match_transactions_to_documents(
    transactions: List[Dict],
    documents: List[Dict],
    tolerance_days: int = 14,
    amount_tolerance: float = 0.01
) -> Tuple[List[Dict], List[Dict], List[Dict]]:
    """
    Match transactions to documents based on amount and date proximity.
    
    Returns: (matches, unmatched_transactions, orphaned_documents)
    """
    matches = []
    matched_transaction_ids = set()
    matched_document_ids = set()
    
    for transaction in transactions:
        best_match = None
        best_confidence = 0
        
        for document in documents:
            if document['id'] in matched_document_ids:
                continue
            
            # Check amount match (exact within tolerance)
            amount_match = abs(abs(transaction['amount']) - document['amount']) <= amount_tolerance
            
            if not amount_match:
                continue
            
            # Check date proximity (transaction date >= document date, within 14 days)
            trans_date = datetime.strptime(transaction['date'], '%Y-%m-%d').date()
            doc_date = datetime.strptime(document['date'], '%d/%m/%Y').date()
            
            if trans_date < doc_date:
                continue
            
            date_diff = (trans_date - doc_date).days
            
            if date_diff > tolerance_days:
                continue
            
            # Calculate confidence
            confidence = 80  # Base confidence for amount + date match
            
            # Boost confidence if vendor name matches description
            if document['vendor']:
                similarity = SequenceMatcher(
                    None, 
                    transaction['description'].lower(), 
                    document['vendor'].lower()
                ).ratio()
                
                if similarity > 0.7:
                    confidence = 100
                elif similarity > 0.5:
                    confidence = 90
            
            # Prefer closer dates
            if date_diff == 0:
                confidence += 10
            elif date_diff <= 3:
                confidence += 5
            
            confidence = min(confidence, 100)
            
            if confidence > best_confidence:
                best_match = document
                best_confidence = confidence
        
        if best_match:
            matches.append({
                'transaction_id': transaction['id'],
                'document_id': best_match['id'],
                'confidence': best_confidence,
                'match_type': 'exact' if best_confidence == 100 else 'fuzzy'
            })
            matched_transaction_ids.add(transaction['id'])
            matched_document_ids.add(best_match['id'])
    
    unmatched_transactions = [t for t in transactions if t['id'] not in matched_transaction_ids]
    orphaned_documents = [d for d in documents if d['id'] not in matched_document_ids]
    
    return matches, unmatched_transactions, orphaned_documents
```

### 5.5 Export Generation (PDF)

```python
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def generate_pdf_report(session_data: Dict) -> bytes:
    """
    Generate PDF reconciliation report with Hebrew support.
    """
    # Register Hebrew font (requires Rubik font files)
    pdfmetrics.registerFont(TTFont('Rubik', 'Rubik-Regular.ttf'))
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72)
    
    story = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph("דוח התאמות - Reconciliation Report", styles['Title'])
    story.append(title)
    
    # Summary section
    summary_data = [
        ['סך תנועות', session_data['summary']['total_transactions']],
        ['הותאמו', f"{session_data['summary']['matched']} ({session_data['summary']['matched_pct']}%)"],
        ['לא הותאמו', session_data['summary']['unmatched']],
        ['מסמכים ללא התאמה', session_data['summary']['orphaned_documents']]
    ]
    
    summary_table = Table(summary_data)
    summary_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), '#018c52'),
        ('TEXTCOLOR', (0, 0), (-1, 0), '#FFFFFF'),
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Rubik'),
        ('GRID', (0, 0), (-1, -1), 1, '#E0E0E0')
    ]))
    story.append(summary_table)
    
    # Matched transactions table
    # ... (similar structure)
    
    doc.build(story)
    
    return buffer.getvalue()
```

---

## 6. Frontend Implementation

### 6.1 Project Structure

```
frontend/
├── public/
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── FileUpload.tsx
│   │   ├── TransactionTable.tsx
│   │   ├── DocumentList.tsx
│   │   ├── MatchingView.tsx
│   │   ├── ProgressIndicator.tsx
│   │   ├── ConfidenceBadge.tsx
│   │   └── ExportModal.tsx
│   ├── hooks/
│   │   ├── useSession.ts
│   │   ├── useTransactions.ts
│   │   ├── useDocuments.ts
│   │   └── useMatching.ts
│   ├── services/
│   │   └── api.ts
│   ├── types/
│   │   └── index.ts
│   ├── utils/
│   │   ├── formatters.ts
│   │   └── validators.ts
│   ├── App.tsx
│   ├── main.tsx
│   └── index.css
├── package.json
├── tailwind.config.js
├── vite.config.ts
└── tsconfig.json
```

### 6.2 Key Frontend Code Samples

**API Service (src/services/api.ts)**
```typescript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export const api = {
  async uploadTransactions(sessionId: string, file: File) {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await fetch(
      `${API_BASE_URL}/api/v1/sessions/${sessionId}/transactions/upload`,
      { method: 'POST', body: formData }
    );
    
    return response.json();
  },
  
  async uploadDocuments(sessionId: string, files: File[]) {
    const formData = new FormData();
    files.forEach(file => formData.append('files', file));
    
    const response = await fetch(
      `${API_BASE_URL}/api/v1/sessions/${sessionId}/documents/upload`,
      { method: 'POST', body: formData }
    );
    
    return response.json();
  },
  
  async runMatching(sessionId: string, options = {}) {
    const response = await fetch(
      `${API_BASE_URL}/api/v1/sessions/${sessionId}/matching/run`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(options)
      }
    );
    
    return response.json();
  }
};
```

**File Upload Component**
```tsx
import { useDropzone } from 'react-dropzone';

export function FileUpload({ onUpload, accept, maxSize }) {
  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop: onUpload,
    accept,
    maxSize,
    multiple: true
  });
  
  return (
    <div 
      {...getRootProps()} 
      className={`border-2 border-dashed rounded-lg p-12 text-center cursor-pointer
        ${isDragActive ? 'border-primary bg-primary-light' : 'border-gray-300'}`}
    >
      <input {...getInputProps()} />
      <div className="text-gray-600">
        {isDragActive ? (
          <p>גרור קבצים לכאן...</p>
        ) : (
          <>
            <p className="text-lg mb-2">📎 גרור קבצים לכאן או לחץ לבחירה</p>
            <p className="text-sm">PDF, JPG, PNG, DOCX, TXT, HTML</p>
          </>
        )}
      </div>
    </div>
  );
}
```

### 6.3 Tailwind RTL Configuration

**tailwind.config.js**
```javascript
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        primary: '#018c52',
        'primary-hover': '#016d3f',
        'primary-light': '#e8f5f0',
      },
      fontFamily: {
        sans: ['Rubik', 'sans-serif'],
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
    require('tailwindcss-rtl'),
  ],
};
```

**index.css**
```css
@import url('https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;700&display=swap');

@tailwind base;
@tailwind components;
@tailwind utilities;

html {
  direction: rtl;
  font-family: 'Rubik', sans-serif;
}

body {
  @apply bg-gray-50 text-gray-900;
}

.btn-primary {
  @apply bg-primary hover:bg-primary-hover text-white font-medium py-3 px-8 rounded transition-colors;
}

.btn-secondary {
  @apply bg-white hover:bg-primary-light text-primary border-2 border-primary font-medium py-3 px-8 rounded transition-colors;
}
```

---

## 7. Security Implementation

### 7.1 Environment Variables

**Backend (.env)**
```bash
# Database
SUPABASE_URL=https://xxx.supabase.co
SUPABASE_KEY=your_supabase_anon_key
SUPABASE_SERVICE_KEY=your_supabase_service_key

# OCR
GOOGLE_VISION_API_KEY=your_google_vision_key
# OR
GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json

# LLM
ANTHROPIC_API_KEY=your_anthropic_key

# Storage
MAX_FILE_SIZE_MB=50
SESSION_EXPIRY_DAYS=7

# CORS
ALLOWED_ORIGINS=https://recon-ai.vercel.app,http://localhost:5173
```

**Frontend (.env)**
```bash
VITE_API_URL=https://recon-ai-api.onrender.com
```

### 7.2 Security Checklist

**Data Protection:**
- [ ] HTTPS enforced on all endpoints
- [ ] File upload size limits enforced (10MB CSV, 50MB documents)
- [ ] File type validation (magic number check, not just extension)
- [ ] Supabase Row Level Security (RLS) policies enabled
- [ ] Session IDs use UUID v4 (cryptographically secure)
- [ ] Automatic session expiry after 7 days

**API Security:**
- [ ] CORS configured with specific origins (no wildcard in production)
- [ ] Rate limiting: 100 requests/minute per IP
- [ ] Input validation on all endpoints (Pydantic models)
- [ ] SQL injection protection (use parameterized queries)
- [ ] No API keys in frontend code

**Privacy Compliance (Israel):**
- [ ] Privacy policy page (Hebrew + English)
- [ ] Cookie consent banner
- [ ] Data encryption at rest (Supabase default encryption)
- [ ] Right to delete data (DELETE session endpoint)
- [ ] Audit log of all data access
- [ ] No cross-border data transfer (use EU region)

**File Security:**
- [ ] Virus scanning on upload (ClamAV or VirusTotal API - optional for MVP)
- [ ] Presigned URLs for file downloads (expire after 1 hour)
- [ ] File names sanitized (remove special characters)
- [ ] OCR text content length limit (100KB max)

---

## 8. Deployment Instructions

### 8.1 Backend Deployment (Render)

**Step 1: Prepare Repository**
```bash
# Create requirements.txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
python-multipart==0.0.6
pandas==2.1.3
supabase==2.0.3
google-cloud-vision==3.4.5
anthropic==0.7.0
python-docx==1.1.0
reportlab==4.0.7
python-dotenv==1.0.0
pydantic==2.5.0
```

**Step 2: Create Dockerfile**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Step 3: Deploy to Render**
1. Connect GitHub repository
2. Select "Web Service"
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables from `.env`
6. Click "Create Web Service"

**Alternative: Railway**
1. Install Railway CLI: `npm i -g @railway/cli`
2. Login: `railway login`
3. Initialize: `railway init`
4. Deploy: `railway up`
5. Add environment variables: `railway variables set KEY=value`

### 8.2 Frontend Deployment (Vercel)

**Step 1: Build Configuration**
```json
// vercel.json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "env": {
    "VITE_API_URL": "@api-url"
  }
}
```

**Step 2: Deploy**
```bash
npm i -g vercel
vercel login
vercel --prod
```

**Step 3: Configure Environment**
1. Go to Vercel dashboard
2. Select project → Settings → Environment Variables
3. Add `VITE_API_URL` = `https://recon-ai-api.onrender.com`

### 8.3 Database Setup (Supabase)

**Step 1: Create Project**
1. Go to https://supabase.com
2. Create new project (select Europe region for Israeli data)
3. Wait for database provisioning

**Step 2: Run Schema**
1. Go to SQL Editor
2. Paste schema from Section 4.1
3. Click "Run"

**Step 3: Configure Storage**
1. Go to Storage
2. Create bucket: `recon-documents`
3. Set policy: Public read, authenticated write (or public for MVP)

**Step 4: Get Credentials**
1. Settings → API
2. Copy `URL` and `anon public` key
3. Add to backend `.env`

---

## 9. Development Workflow

### 9.1 Local Development Setup

**Backend Setup:**
```bash
# Clone repository
git clone https://github.com/your-org/recon-ai-backend.git
cd recon-ai-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
# Edit .env with your credentials

# Run development server
uvicorn main:app --reload --port 8000
```

**Frontend Setup:**
```bash
# Clone repository
git clone https://github.com/your-org/recon-ai-frontend.git
cd recon-ai-frontend

# Install dependencies
npm install

# Copy environment template
cp .env.example .env
# Edit .env with backend URL

# Run development server
npm run dev
```

### 9.2 Testing Strategy

**Backend Tests (pytest)**
```python
# tests/test_matching.py
import pytest
from app.matching import match_transactions_to_documents

def test_exact_match():
    transactions = [
        {'id': '1', 'date': '2024-09-05', 'description': 'Store ABC', 'amount': -100.00}
    ]
    documents = [
        {'id': '1', 'date': '05/09/2024', 'vendor': 'ABC Store', 'amount': 100.00}
    ]
    
    matches, unmatched_trans, orphaned_docs = match_transactions_to_documents(
        transactions, documents, tolerance_days=14
    )
    
    assert len(matches) == 1
    assert matches[0]['confidence'] >= 80
    assert len(unmatched_trans) == 0
    assert len(orphaned_docs) == 0
```

**Frontend Tests (Vitest + React Testing Library)**
```typescript
// src/components/__tests__/FileUpload.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { FileUpload } from '../FileUpload';

test('renders upload area', () => {
  render(<FileUpload onUpload={() => {}} />);
  expect(screen.getByText(/גרור קבצים לכאן/)).toBeInTheDocument();
});

test('accepts file drop', async () => {
  const handleUpload = vi.fn();
  render(<FileUpload onUpload={handleUpload} />);
  
  const file = new File(['content'], 'test.csv', { type: 'text/csv' });
  const input = screen.getByRole('button');
  
  fireEvent.drop(input, { dataTransfer: { files: [file] } });
  
  expect(handleUpload).toHaveBeenCalledWith([file]);
});
```

### 9.3 Git Workflow

```bash
# Feature branches
git checkout -b feature/step1-transaction-upload
# ... make changes ...
git commit -m "feat: add CSV transaction upload endpoint"
git push origin feature/step1-transaction-upload
# Create PR, request review, merge to main

# Main branch auto-deploys to production (via Vercel/Render)
```

---

## 10. Monitoring & Debugging

### 10.1 Logging

**Backend Logging (Python)**
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# In endpoints
@app.post("/api/v1/sessions/{session_id}/documents/upload")
async def upload_documents(session_id: str, files: List[UploadFile]):
    logger.info(f"Session {session_id}: Uploading {len(files)} documents")
    
    try:
        # Process files
        logger.info(f"Session {session_id}: Processing complete")
    except Exception as e:
        logger.error(f"Session {session_id}: Error - {str(e)}")
        raise
```

**Frontend Logging**
```typescript
// Use console with session context
console.log('[Session]', sessionId, 'Uploading files:', files.length);

// Production: Send errors to service like Sentry
if (import.meta.env.PROD) {
  Sentry.captureException(error);
}
```

### 10.2 Performance Monitoring

**Backend:**
- Monitor endpoint response times (Render dashboard)
- Track OCR/LLM API latency
- Database query performance (Supabase dashboard)

**Frontend:**
- Bundle size: `npm run build -- --report`
- Lighthouse scores: Aim for >90 performance
- Core Web Vitals: Monitor LCP, FID, CLS

---

## 11. Cost Estimation (Free Tier Limits)

| Service | Free Tier | Usage Estimate (MVP) | Cost if Exceeded |
|---------|-----------|---------------------|------------------|
| **Vercel** | 100GB bandwidth | 10GB/month | $20/month |
| **Render** | 750 hours/month | 720 hours (24/7) | $7/month |
| **Supabase** | 500MB database | 100MB | $25/month |
| **Google Vision** | 1,000 requests/month | 500/month | $1.50 per 1,000 |
| **Claude API** | Pay-as-you-go | ~$10 for 200 documents | $3/$15 per million input/output tokens |
| **Total** | **$0/month** | | ~$50/month if exceeding limits |

**Optimization Tips:**
- Cache OCR results to avoid re-processing
- Compress images before sending to Vision API
- Batch LLM requests when possible
- Auto-delete old sessions to stay under 500MB

---

## 12. Handoff Checklist for Development Team

**PM has provided:**
- [ ] PRD.md with functional requirements
- [ ] UI_SPEC.md with wireframes and design system
- [ ] TECH_BRIEF.md (this document) with architecture and API specs
- [ ] Sample CSV file (transactions_sample.csv)
- [ ] 3 sample receipt images for testing

**Dev team must create:**
- [ ] GitHub repositories (backend + frontend)
- [ ] Supabase project and run schema
- [ ] Google Cloud project and enable Vision API
- [ ] Anthropic API key
- [ ] Local development environment running
- [ ] Deploy backend to Render/Railway
- [ ] Deploy frontend to Vercel
- [ ] Configure environment variables
- [ ] Test end-to-end flow with sample data

**Iteration 1 deliverables (2 hours):**
- [ ] Session creation endpoint
- [ ] CSV upload and parsing
- [ ] Transaction display in UI
- [ ] Basic error handling

**Iteration 2 deliverables (2 hours):**
- [ ] Document upload to Supabase Storage
- [ ] OCR integration (Google Vision)
- [ ] LLM extraction (Claude API)
- [ ] Document list with extraction results

**Iteration 3 deliverables (1 hour):**
- [ ] Matching algorithm implementation
- [ ] Matching review UI
- [ ] Manual matching controls
- [ ] PDF export (basic)

---

## 13. Emergency Fallbacks

**If Google Vision API fails:**
- Switch to Tesseract.js (client-side, no API costs)
- Lower accuracy warning to users

**If Claude API fails:**
- Switch to OpenAI GPT-4o-mini
- Manual extraction mode (users fill fields)

**If Supabase exceeds limits:**
- Download SQLite database
- Deploy with SQLite file (file-based, no external DB)

**If HTML scraping doesn't work:**
- Show link to user with instructions: "Copy receipt text and paste here"
- Manual text input as fallback

---

## Contact & Support

**For technical questions:**
- Slack: #recon-ai-dev
- Email: dev-team@bank.co.il

**For API issues:**
- Google Vision: https://cloud.google.com/vision/docs
- Claude API: https://docs.anthropic.com
- Supabase: https://supabase.com/docs

**Estimated development time:** 5 hours for MVP (all 3 iterations)

---

**Ready for development. Good luck! 🚀**