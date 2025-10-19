\# Technical Brief: Recon-AI MVP



\*\*Version:\*\* 1.0  

\*\*Date:\*\* October 8, 2025  

\*\*Development Timeline:\*\* 5 hours (3 iterations)  

\*\*Target Environment:\*\* Cloud-based SPA with free tier services



---



\## 1. Technology Stack



\### 1.1 Recommended Stack



| Layer | Technology | Rationale |

|-------|-----------|-----------|

| \*\*Frontend\*\* | React 18 + Vite | Fast dev server, excellent Hebrew/RTL support, component reusability |

| \*\*Styling\*\* | Tailwind CSS 3 | Rapid prototyping, built-in RTL support (`dir="rtl"`), responsive utilities |

| \*\*Backend\*\* | FastAPI (Python 3.11+) | Fast development, automatic OpenAPI docs, async support, Python ecosystem for OCR/LLM |

| \*\*Database\*\* | Supabase (PostgreSQL) | Free tier (500MB), hosted, built-in storage for files, real-time capabilities |

| \*\*File Storage\*\* | Supabase Storage | 1GB free, integrated with PostgreSQL, presigned URLs for secure access |

| \*\*OCR Service\*\* | Google Vision API | Best Hebrew support, 1000 requests/month free, high accuracy |

| \*\*LLM Service\*\* | Anthropic Claude API | Structured JSON extraction, Hebrew support, reliable output format |

| \*\*Deployment\*\* | Vercel (Frontend) + Render (Backend) | Free tier for both, auto-deploy from Git, HTTPS included |



\### 1.2 Alternative Stack (If budget is absolute zero)



| Component | Alternative | Trade-off |

|-----------|------------|-----------|

| Database | SQLite (local file) | No cloud costs, but harder to scale |

| OCR | Tesseract.js | Free but lower Hebrew accuracy (70% vs 95%) |

| LLM | OpenAI GPT-4o-mini | Cheaper but less reliable JSON extraction |

| Backend Hosting | Railway (free trial) | 500 hours/month free trial |



\*\*Recommendation:\*\* Use primary stack - free tiers sufficient for MVP, better user experience.



---



\## 2. System Architecture



\### 2.1 High-Level Architecture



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

&nbsp;                 │ HTTPS/REST API

&nbsp;                 ▼

┌─────────────────────────────────────────────────────────┐

│              FastAPI Backend (Render)                    │

│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │

│  │ Transaction  │  │  Document    │  │  Matching    │  │

│  │  Ingestion   │  │  Processing  │  │   Engine     │  │

│  └──────────────┘  └──────────────┘  └──────────────┘  │

└────┬──────────────┬──────────────────────┬──────────────┘

&nbsp;    │              │                      │

&nbsp;    │              │                      │

&nbsp;    ▼              ▼                      ▼

┌─────────┐  ┌──────────────┐      ┌─────────────┐

│Supabase │  │Google Vision │      │Claude API   │

│PostgreSQL│  │     API      │      │ (Anthropic) │

└─────────┘  └──────────────┘      └─────────────┘

```



\### 2.2 Data Flow



\*\*Step 1: Transaction Upload\*\*

```

User uploads CSV → FastAPI parses → Store in Supabase → Return to frontend

```



\*\*Step 2: Document Processing\*\*

```

User uploads files → Upload to Supabase Storage → 

For each file:

&nbsp; - Extract text (Google Vision API for images/PDFs, library for DOCX)

&nbsp; - Send text to Claude API for structured extraction

&nbsp; - Store results in Supabase

&nbsp; - Return extraction data to frontend

```



\*\*Step 3: Matching\*\*

```

Frontend requests matching → Backend runs matching algorithm →

Returns matched pairs + orphaned items → Display in UI →

User exports report

```



---



\## 3. API Specification



\### 3.1 Base URL



```

Development: http://localhost:8000

Production: https://recon-ai-api.onrender.com

```



\### 3.2 Endpoints



\#### 3.2.1 Session Management



\*\*Create Session\*\*

```http

POST /api/v1/sessions

Content-Type: application/json



Response 201:

{

&nbsp; "session\_id": "uuid-string",

&nbsp; "created\_at": "2024-10-08T12:00:00Z",

&nbsp; "expires\_at": "2024-10-15T12:00:00Z"

}

```



\*\*Delete Session\*\*

```http

DELETE /api/v1/sessions/{session\_id}



Response 204: No Content

```



\#### 3.2.2 Transaction Upload



\*\*Upload CSV\*\*

```http

POST /api/v1/sessions/{session\_id}/transactions/upload

Content-Type: multipart/form-data



Body:

\- file: CSV file (max 10MB)



Response 201:

{

&nbsp; "transaction\_count": 45,

&nbsp; "total\_debits": -8320.00,

&nbsp; "total\_credits": 12450.00,

&nbsp; "date\_range": {

&nbsp;   "start": "2024-09-01",

&nbsp;   "end": "2024-09-30"

&nbsp; },

&nbsp; "transactions": \[

&nbsp;   {

&nbsp;     "id": "uuid",

&nbsp;     "date": "2024-09-01",

&nbsp;     "description": "משרד החשמל",

&nbsp;     "amount": -450.00,

&nbsp;     "balance": 12500.50,

&nbsp;     "currency": "ILS"

&nbsp;   }

&nbsp; ]

}

```



\*\*Parse Pasted Text\*\*

```http

POST /api/v1/sessions/{session\_id}/transactions/parse

Content-Type: application/json



Body:

{

&nbsp; "text": "01/09/2024,משרד החשמל,-450.00,12500.50\\n..."

}



Response 201: (same as upload)

```



\*\*Get Transactions\*\*

```http

GET /api/v1/sessions/{session\_id}/transactions



Response 200:

{

&nbsp; "transactions": \[...]

}

```



\#### 3.2.3 Document Processing



\*\*Upload Documents\*\*

```http

POST /api/v1/sessions/{session\_id}/documents/upload

Content-Type: multipart/form-data



Body:

\- files: Array of files (PDF, JPG, PNG, DOCX, TXT, HTML)



Response 202:

{

&nbsp; "job\_id": "uuid",

&nbsp; "files\_queued": 5,

&nbsp; "message": "Processing started"

}

```



\*\*Get Processing Status\*\*

```http

GET /api/v1/sessions/{session\_id}/documents/status/{job\_id}



Response 200:

{

&nbsp; "status": "processing",

&nbsp; "completed": 3,

&nbsp; "total": 5,

&nbsp; "results": \[

&nbsp;   {

&nbsp;     "document\_id": "uuid",

&nbsp;     "filename": "receipt\_01.jpg",

&nbsp;     "status": "completed",

&nbsp;     "extracted\_data": {

&nbsp;       "vendor": "Microsoft Israel",

&nbsp;       "amount": 1250.00,

&nbsp;       "currency": "ILS",

&nbsp;       "date": "2024-09-05",

&nbsp;       "description": "Software License",

&nbsp;       "document\_type": "receipt",

&nbsp;       "confidence": 85

&nbsp;     },

&nbsp;     "file\_url": "https://supabase.co/storage/..."

&nbsp;   },

&nbsp;   {

&nbsp;     "document\_id": "uuid",

&nbsp;     "filename": "invoice\_02.pdf",

&nbsp;     "status": "processing",

&nbsp;     "extracted\_data": null

&nbsp;   }

&nbsp; ]

}

```



\*\*Get All Documents\*\*

```http

GET /api/v1/sessions/{session\_id}/documents



Response 200:

{

&nbsp; "documents": \[...]

}

```



\*\*Update Document (Manual Edit)\*\*

```http

PATCH /api/v1/sessions/{session\_id}/documents/{document\_id}

Content-Type: application/json



Body:

{

&nbsp; "vendor": "Corrected Vendor Name",

&nbsp; "amount": 1250.00,

&nbsp; "date": "2024-09-05",

&nbsp; "description": "Updated description"

}



Response 200:

{

&nbsp; "document\_id": "uuid",

&nbsp; "updated\_fields": \["vendor", "description"]

}

```



\#### 3.2.4 Matching



\*\*Run Matching Algorithm\*\*

```http

POST /api/v1/sessions/{session\_id}/matching/run

Content-Type: application/json



Body:

{

&nbsp; "tolerance\_days": 14,

&nbsp; "amount\_tolerance": 0.01,

&nbsp; "use\_fuzzy\_matching": true

}



Response 200:

{

&nbsp; "summary": {

&nbsp;   "total\_transactions": 45,

&nbsp;   "matched": 28,

&nbsp;   "suggested": 12,

&nbsp;   "unmatched": 5,

&nbsp;   "orphaned\_documents": 3

&nbsp; },

&nbsp; "matches": \[

&nbsp;   {

&nbsp;     "match\_id": "uuid",

&nbsp;     "transaction\_id": "uuid",

&nbsp;     "document\_id": "uuid",

&nbsp;     "confidence": 100,

&nbsp;     "match\_type": "exact",

&nbsp;     "transaction": {...},

&nbsp;     "document": {...}

&nbsp;   }

&nbsp; ],

&nbsp; "unmatched\_transactions": \[...],

&nbsp; "orphaned\_documents": \[...]

}

```



\*\*Manual Match\*\*

```http

POST /api/v1/sessions/{session\_id}/matching/manual

Content-Type: application/json



Body:

{

&nbsp; "transaction\_id": "uuid",

&nbsp; "document\_id": "uuid"

}



Response 201:

{

&nbsp; "match\_id": "uuid",

&nbsp; "confidence": 100,

&nbsp; "match\_type": "manual"

}

```



\*\*Unmatch\*\*

```http

DELETE /api/v1/sessions/{session\_id}/matching/{match\_id}



Response 204: No Content

```



\#### 3.2.5 Export



\*\*Export Report\*\*

```http

POST /api/v1/sessions/{session\_id}/export

Content-Type: application/json



Body:

{

&nbsp; "format": "pdf|excel|csv",

&nbsp; "include": {

&nbsp;   "matched": true,

&nbsp;   "unmatched\_transactions": true,

&nbsp;   "orphaned\_documents": true,

&nbsp;   "summary": true

&nbsp; }

}



Response 200:

{

&nbsp; "download\_url": "https://...",

&nbsp; "filename": "recon\_report\_20241008\_120000.pdf",

&nbsp; "expires\_at": "2024-10-08T13:00:00Z"

}

```



---



\## 4. Database Schema



\### 4.1 Supabase PostgreSQL Schema



```sql

-- Sessions table

CREATE TABLE sessions (

&nbsp; id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&nbsp; created\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

&nbsp; expires\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW() + INTERVAL '7 days',

&nbsp; metadata JSONB

);



-- Transactions table

CREATE TABLE transactions (

&nbsp; id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&nbsp; session\_id UUID REFERENCES sessions(id) ON DELETE CASCADE,

&nbsp; date DATE NOT NULL,

&nbsp; description TEXT NOT NULL,

&nbsp; amount DECIMAL(15, 2) NOT NULL,

&nbsp; balance DECIMAL(15, 2),

&nbsp; currency VARCHAR(3) DEFAULT 'ILS',

&nbsp; original\_row INTEGER,

&nbsp; created\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()

);



CREATE INDEX idx\_transactions\_session ON transactions(session\_id);

CREATE INDEX idx\_transactions\_date ON transactions(date);

CREATE INDEX idx\_transactions\_amount ON transactions(amount);



-- Documents table

CREATE TABLE documents (

&nbsp; id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&nbsp; session\_id UUID REFERENCES sessions(id) ON DELETE CASCADE,

&nbsp; filename TEXT NOT NULL,

&nbsp; file\_type VARCHAR(10),

&nbsp; file\_url TEXT,

&nbsp; file\_size INTEGER,

&nbsp; status VARCHAR(20) DEFAULT 'pending', -- pending, processing, completed, failed

&nbsp; ocr\_text TEXT,

&nbsp; vendor TEXT,

&nbsp; amount DECIMAL(15, 2),

&nbsp; currency VARCHAR(3),

&nbsp; date DATE,

&nbsp; description TEXT,

&nbsp; document\_type VARCHAR(20),

&nbsp; confidence INTEGER,

&nbsp; error\_message TEXT,

&nbsp; created\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

&nbsp; processed\_at TIMESTAMP WITH TIME ZONE

);



CREATE INDEX idx\_documents\_session ON documents(session\_id);

CREATE INDEX idx\_documents\_date ON documents(date);

CREATE INDEX idx\_documents\_amount ON documents(amount);

CREATE INDEX idx\_documents\_status ON documents(status);



-- Matches table

CREATE TABLE matches (

&nbsp; id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&nbsp; session\_id UUID REFERENCES sessions(id) ON DELETE CASCADE,

&nbsp; transaction\_id UUID REFERENCES transactions(id) ON DELETE CASCADE,

&nbsp; document\_id UUID REFERENCES documents(id) ON DELETE CASCADE,

&nbsp; confidence INTEGER NOT NULL,

&nbsp; match\_type VARCHAR(20) NOT NULL, -- exact, fuzzy, manual

&nbsp; created\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

&nbsp; created\_by VARCHAR(20) DEFAULT 'system', -- system, user

&nbsp; UNIQUE(transaction\_id, document\_id)

);



CREATE INDEX idx\_matches\_session ON matches(session\_id);

CREATE INDEX idx\_matches\_transaction ON matches(transaction\_id);

CREATE INDEX idx\_matches\_document ON matches(document\_id);



-- Audit log table

CREATE TABLE audit\_log (

&nbsp; id UUID PRIMARY KEY DEFAULT gen\_random\_uuid(),

&nbsp; session\_id UUID REFERENCES sessions(id) ON DELETE CASCADE,

&nbsp; action VARCHAR(50) NOT NULL,

&nbsp; entity\_type VARCHAR(50),

&nbsp; entity\_id UUID,

&nbsp; changes JSONB,

&nbsp; created\_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()

);



CREATE INDEX idx\_audit\_session ON audit\_log(session\_id);

CREATE INDEX idx\_audit\_created ON audit\_log(created\_at);

```



\### 4.2 Storage Buckets (Supabase Storage)



```

Bucket: recon-documents

├── {session\_id}/

│   ├── receipts/

│   │   ├── {document\_id}.jpg

│   │   └── {document\_id}.pdf

│   └── exports/

│       └── {export\_id}.pdf



Policies:

\- Upload: Authenticated users only (or public for MVP)

\- Download: Public read with signed URLs

\- Retention: Auto-delete after 7 days

```



---



\## 5. Core Backend Logic



\### 5.1 CSV Parser (Python)



```python

import pandas as pd

from typing import List, Dict

from datetime import datetime



def parse\_csv(file\_content: bytes) -> List\[Dict]:

&nbsp;   """

&nbsp;   Parse CSV with Hebrew support and flexible format detection.

&nbsp;   """

&nbsp;   # Try different encodings

&nbsp;   encodings = \['utf-8', 'windows-1255', 'iso-8859-8']

&nbsp;   

&nbsp;   for encoding in encodings:

&nbsp;       try:

&nbsp;           df = pd.read\_csv(

&nbsp;               io.BytesIO(file\_content),

&nbsp;               encoding=encoding,

&nbsp;               parse\_dates=False  # Manual date parsing for DD/MM/YYYY

&nbsp;           )

&nbsp;           break

&nbsp;       except UnicodeDecodeError:

&nbsp;           continue

&nbsp;   

&nbsp;   # Normalize column names

&nbsp;   column\_mapping = {

&nbsp;       'תאריך': 'date',

&nbsp;       'date': 'date',

&nbsp;       'תיאור': 'description',

&nbsp;       'description': 'description',

&nbsp;       'סכום': 'amount',

&nbsp;       'amount': 'amount',

&nbsp;       'יתרה': 'balance',

&nbsp;       'balance': 'balance'

&nbsp;   }

&nbsp;   

&nbsp;   df.rename(columns={k: v for k, v in column\_mapping.items() if k in df.columns}, inplace=True)

&nbsp;   

&nbsp;   # Parse dates (Israeli format: DD/MM/YYYY)

&nbsp;   df\['date'] = pd.to\_datetime(df\['date'], format='%d/%m/%Y', errors='coerce')

&nbsp;   

&nbsp;   # Clean amounts (remove currency symbols, convert to float)

&nbsp;   df\['amount'] = df\['amount'].astype(str).str.replace('\[₪$,]', '', regex=True).astype(float)

&nbsp;   

&nbsp;   if 'balance' in df.columns:

&nbsp;       df\['balance'] = df\['balance'].astype(str).str.replace('\[₪$,]', '', regex=True).astype(float)

&nbsp;   

&nbsp;   # Convert to list of dicts

&nbsp;   transactions = df.to\_dict('records')

&nbsp;   

&nbsp;   return transactions

```



\### 5.2 OCR Integration (Google Vision API)



```python

from google.cloud import vision

import io



def extract\_text\_from\_image(file\_content: bytes) -> str:

&nbsp;   """

&nbsp;   Extract text from image or PDF using Google Vision API.

&nbsp;   """

&nbsp;   client = vision.ImageAnnotatorClient()

&nbsp;   

&nbsp;   image = vision.Image(content=file\_content)

&nbsp;   

&nbsp;   response = client.document\_text\_detection(

&nbsp;       image=image,

&nbsp;       image\_context={'language\_hints': \['he', 'en']}

&nbsp;   )

&nbsp;   

&nbsp;   if response.error.message:

&nbsp;       raise Exception(f"OCR Error: {response.error.message}")

&nbsp;   

&nbsp;   return response.full\_text\_annotation.text

```



\### 5.3 LLM Extraction (Claude API)



```python

import anthropic

import json



def extract\_structured\_data(ocr\_text: str) -> Dict:

&nbsp;   """

&nbsp;   Use Claude to extract structured fields from OCR text.

&nbsp;   """

&nbsp;   client = anthropic.Anthropic(api\_key=os.environ\["ANTHROPIC\_API\_KEY"])

&nbsp;   

&nbsp;   prompt = f"""Extract the following fields from this receipt/invoice text. Respond ONLY with valid JSON.



Text:

{ocr\_text}



Required JSON format:

{{

&nbsp; "vendor": "string (company/merchant name)",

&nbsp; "amount": number (total amount paid),

&nbsp; "currency": "string (ILS or USD)",

&nbsp; "date": "string (DD/MM/YYYY format)",

&nbsp; "description": "string (brief summary)",

&nbsp; "document\_type": "string (receipt|invoice|contract|other)",

&nbsp; "confidence": number (0-100, your confidence in extraction)

}}



If a field cannot be determined, use null. For Hebrew text, transliterate vendor name to English if possible."""

&nbsp;   

&nbsp;   message = client.messages.create(

&nbsp;       model="claude-sonnet-4-20250514",

&nbsp;       max\_tokens=1000,

&nbsp;       messages=\[

&nbsp;           {"role": "user", "content": prompt}

&nbsp;       ]

&nbsp;   )

&nbsp;   

&nbsp;   response\_text = message.content\[0].text

&nbsp;   

&nbsp;   # Strip markdown code blocks if present

&nbsp;   response\_text = response\_text.replace('```json\\n', '').replace('\\n```', '').strip()

&nbsp;   

&nbsp;   try:

&nbsp;       data = json.loads(response\_text)

&nbsp;       return data

&nbsp;   except json.JSONDecodeError:

&nbsp;       return {

&nbsp;           "vendor": None,

&nbsp;           "amount": None,

&nbsp;           "currency": None,

&nbsp;           "date": None,

&nbsp;           "description": None,

&nbsp;           "document\_type": "other",

&nbsp;           "confidence": 0

&nbsp;       }

```



\### 5.4 Matching Algorithm



```python

from datetime import datetime, timedelta

from typing import List, Dict, Tuple

from difflib import SequenceMatcher



def match\_transactions\_to\_documents(

&nbsp;   transactions: List\[Dict],

&nbsp;   documents: List\[Dict],

&nbsp;   tolerance\_days: int = 14,

&nbsp;   amount\_tolerance: float = 0.01

) -> Tuple\[List\[Dict], List\[Dict], List\[Dict]]:

&nbsp;   """

&nbsp;   Match transactions to documents based on amount and date proximity.

&nbsp;   

&nbsp;   Returns: (matches, unmatched\_transactions, orphaned\_documents)

&nbsp;   """

&nbsp;   matches = \[]

&nbsp;   matched\_transaction\_ids = set()

&nbsp;   matched\_document\_ids = set()

&nbsp;   

&nbsp;   for transaction in transactions:

&nbsp;       best\_match = None

&nbsp;       best\_confidence = 0

&nbsp;       

&nbsp;       for document in documents:

&nbsp;           if document\['id'] in matched\_document\_ids:

&nbsp;               continue

&nbsp;           

&nbsp;           # Check amount match (exact within tolerance)

&nbsp;           amount\_match = abs(abs(transaction\['amount']) - document\['amount']) <= amount\_tolerance

&nbsp;           

&nbsp;           if not amount\_match:

&nbsp;               continue

&nbsp;           

&nbsp;           # Check date proximity (transaction date >= document date, within 14 days)

&nbsp;           trans\_date = datetime.strptime(transaction\['date'], '%Y-%m-%d').date()

&nbsp;           doc\_date = datetime.strptime(document\['date'], '%d/%m/%Y').date()

&nbsp;           

&nbsp;           if trans\_date < doc\_date:

&nbsp;               continue

&nbsp;           

&nbsp;           date\_diff = (trans\_date - doc\_date).days

&nbsp;           

&nbsp;           if date\_diff > tolerance\_days:

&nbsp;               continue

&nbsp;           

&nbsp;           # Calculate confidence

&nbsp;           confidence = 80  # Base confidence for amount + date match

&nbsp;           

&nbsp;           # Boost confidence if vendor name matches description

&nbsp;           if document\['vendor']:

&nbsp;               similarity = SequenceMatcher(

&nbsp;                   None, 

&nbsp;                   transaction\['description'].lower(), 

&nbsp;                   document\['vendor'].lower()

&nbsp;               ).ratio()

&nbsp;               

&nbsp;               if similarity > 0.7:

&nbsp;                   confidence = 100

&nbsp;               elif similarity > 0.5:

&nbsp;                   confidence = 90

&nbsp;           

&nbsp;           # Prefer closer dates

&nbsp;           if date\_diff == 0:

&nbsp;               confidence += 10

&nbsp;           elif date\_diff <= 3:

&nbsp;               confidence += 5

&nbsp;           

&nbsp;           confidence = min(confidence, 100)

&nbsp;           

&nbsp;           if confidence > best\_confidence:

&nbsp;               best\_match = document

&nbsp;               best\_confidence = confidence

&nbsp;       

&nbsp;       if best\_match:

&nbsp;           matches.append({

&nbsp;               'transaction\_id': transaction\['id'],

&nbsp;               'document\_id': best\_match\['id'],

&nbsp;               'confidence': best\_confidence,

&nbsp;               'match\_type': 'exact' if best\_confidence == 100 else 'fuzzy'

&nbsp;           })

&nbsp;           matched\_transaction\_ids.add(transaction\['id'])

&nbsp;           matched\_document\_ids.add(best\_match\['id'])

&nbsp;   

&nbsp;   unmatched\_transactions = \[t for t in transactions if t\['id'] not in matched\_transaction\_ids]

&nbsp;   orphaned\_documents = \[d for d in documents if d\['id'] not in matched\_document\_ids]

&nbsp;   

&nbsp;   return matches, unmatched\_transactions, orphaned\_documents

```



\### 5.5 Export Generation (PDF)



```python

from reportlab.lib.pagesizes import A4

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph

from reportlab.pdfbase import pdfmetrics

from reportlab.pdfbase.ttfonts import TTFont



def generate\_pdf\_report(session\_data: Dict) -> bytes:

&nbsp;   """

&nbsp;   Generate PDF reconciliation report with Hebrew support.

&nbsp;   """

&nbsp;   # Register Hebrew font (requires Rubik font files)

&nbsp;   pdfmetrics.registerFont(TTFont('Rubik', 'Rubik-Regular.ttf'))

&nbsp;   

&nbsp;   buffer = io.BytesIO()

&nbsp;   doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72)

&nbsp;   

&nbsp;   story = \[]

&nbsp;   styles = getSampleStyleSheet()

&nbsp;   

&nbsp;   # Title

&nbsp;   title = Paragraph("דוח התאמות - Reconciliation Report", styles\['Title'])

&nbsp;   story.append(title)

&nbsp;   

&nbsp;   # Summary section

&nbsp;   summary\_data = \[

&nbsp;       \['סך תנועות', session\_data\['summary']\['total\_transactions']],

&nbsp;       \['הותאמו', f"{session\_data\['summary']\['matched']} ({session\_data\['summary']\['matched\_pct']}%)"],

&nbsp;       \['לא הותאמו', session\_data\['summary']\['unmatched']],

&nbsp;       \['מסמכים ללא התאמה', session\_data\['summary']\['orphaned\_documents']]

&nbsp;   ]

&nbsp;   

&nbsp;   summary\_table = Table(summary\_data)

&nbsp;   summary\_table.setStyle(TableStyle(\[

&nbsp;       ('BACKGROUND', (0, 0), (-1, 0), '#018c52'),

&nbsp;       ('TEXTCOLOR', (0, 0), (-1, 0), '#FFFFFF'),

&nbsp;       ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),

&nbsp;       ('FONTNAME', (0, 0), (-1, -1), 'Rubik'),

&nbsp;       ('GRID', (0, 0), (-1, -1), 1, '#E0E0E0')

&nbsp;   ]))

&nbsp;   story.append(summary\_table)

&nbsp;   

&nbsp;   # Matched transactions table

&nbsp;   # ... (similar structure)

&nbsp;   

&nbsp;   doc.build(story)

&nbsp;   

&nbsp;   return buffer.getvalue()

```



---



\## 6. Frontend Implementation



\### 6.1 Project Structure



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



\### 6.2 Key Frontend Code Samples



\*\*API Service (src/services/api.ts)\*\*

```typescript

const API\_BASE\_URL = import.meta.env.VITE\_API\_URL || 'http://localhost:8000';



export const api = {

&nbsp; async uploadTransactions(sessionId: string, file: File) {

&nbsp;   const formData = new FormData();

&nbsp;   formData.append('file', file);

&nbsp;   

&nbsp;   const response = await fetch(

&nbsp;     `${API\_BASE\_URL}/api/v1/sessions/${sessionId}/transactions/upload`,

&nbsp;     { method: 'POST', body: formData }

&nbsp;   );

&nbsp;   

&nbsp;   return response.json();

&nbsp; },

&nbsp; 

&nbsp; async uploadDocuments(sessionId: string, files: File\[]) {

&nbsp;   const formData = new FormData();

&nbsp;   files.forEach(file => formData.append('files', file));

&nbsp;   

&nbsp;   const response = await fetch(

&nbsp;     `${API\_BASE\_URL}/api/v1/sessions/${sessionId}/documents/upload`,

&nbsp;     { method: 'POST', body: formData }

&nbsp;   );

&nbsp;   

&nbsp;   return response.json();

&nbsp; },

&nbsp; 

&nbsp; async runMatching(sessionId: string, options = {}) {

&nbsp;   const response = await fetch(

&nbsp;     `${API\_BASE\_URL}/api/v1/sessions/${sessionId}/matching/run`,

&nbsp;     {

&nbsp;       method: 'POST',

&nbsp;       headers: { 'Content-Type': 'application/json' },

&nbsp;       body: JSON.stringify(options)

&nbsp;     }

&nbsp;   );

&nbsp;   

&nbsp;   return response.json();

&nbsp; }

};

```



\*\*File Upload Component\*\*

```tsx

import { useDropzone } from 'react-dropzone';



export function FileUpload({ onUpload, accept, maxSize }) {

&nbsp; const { getRootProps, getInputProps, isDragActive } = useDropzone({

&nbsp;   onDrop: onUpload,

&nbsp;   accept,

&nbsp;   maxSize,

&nbsp;   multiple: true

&nbsp; });

&nbsp; 

&nbsp; return (

&nbsp;   <div 

&nbsp;     {...getRootProps()} 

&nbsp;     className={`border-2 border-dashed rounded-lg p-12 text-center cursor-pointer

&nbsp;       ${isDragActive ? 'border-primary bg-primary-light' : 'border-gray-300'}`}

&nbsp;   >

&nbsp;     <input {...getInputProps()} />

&nbsp;     <div className="text-gray-600">

&nbsp;       {isDragActive ? (

&nbsp;         <p>גרור קבצים לכאן...</p>

&nbsp;       ) : (

&nbsp;         <>

&nbsp;           <p className="text-lg mb-2">📎 גרור קבצים לכאן או לחץ לבחירה</p>

&nbsp;           <p className="text-sm">PDF, JPG, PNG, DOCX, TXT, HTML</p>

&nbsp;         </>

&nbsp;       )}

&nbsp;     </div>

&nbsp;   </div>

&nbsp; );

}

```



\### 6.3 Tailwind RTL Configuration



\*\*tailwind.config.js\*\*

```javascript

export default {

&nbsp; content: \['./index.html', './src/\*\*/\*.{js,ts,jsx,tsx}'],

&nbsp; theme: {

&nbsp;   extend: {

&nbsp;     colors: {

&nbsp;       primary: '#018c52',

&nbsp;       'primary-hover': '#016d3f',

&nbsp;       'primary-light': '#e8f5f0',

&nbsp;     },

&nbsp;     fontFamily: {

&nbsp;       sans: \['Rubik', 'sans-serif'],

&nbsp;     },

&nbsp;   },

&nbsp; },

&nbsp; plugins: \[

&nbsp;   require('@tailwindcss/forms'),

&nbsp;   require('tailwindcss-rtl'),

&nbsp; ],

};

```



\*\*index.css\*\*

```css

@import url('https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;700\&display=swap');



@tailwind base;

@tailwind components;

@tailwind utilities;



html {

&nbsp; direction: rtl;

&nbsp; font-family: 'Rubik', sans-serif;

}



body {

&nbsp; @apply bg-gray-50 text-gray-900;

}



.btn-primary {

&nbsp; @apply bg-primary hover:bg-primary-hover text-white font-medium py-3 px-8 rounded transition-colors;

}



.btn-secondary {

&nbsp; @apply bg-white hover:bg-primary-light text-primary border-2 border-primary font-medium py-3 px-8 rounded transition-colors;

}

```



---



\## 7. Security Implementation



\### 7.1 Environment Variables



\*\*Backend (.env)\*\*

```bash

\# Database

SUPABASE\_URL=https://xxx.supabase.co

SUPABASE\_KEY=your\_supabase\_anon\_key

SUPABASE\_SERVICE\_KEY=your\_supabase\_service\_key



\# OCR

GOOGLE\_VISION\_API\_KEY=your\_google\_vision\_key

\# OR

GOOGLE\_APPLICATION\_CREDENTIALS=/path/to/service-account.json



\# LLM

ANTHROPIC\_API\_KEY=your\_anthropic\_key



\# Storage

MAX\_FILE\_SIZE\_MB=50

SESSION\_EXPIRY\_DAYS=7



\# CORS

ALLOWED\_ORIGINS=https://recon-ai.vercel.app,http://localhost:5173

```



\*\*Frontend (.env)\*\*

```bash

VITE\_API\_URL=https://recon-ai-api.onrender.com

```



\### 7.2 Security Checklist



\*\*Data Protection:\*\*

\- \[ ] HTTPS enforced on all endpoints

\- \[ ] File upload size limits enforced (10MB CSV, 50MB documents)

\- \[ ] File type validation (magic number check, not just extension)

\- \[ ] Supabase Row Level Security (RLS) policies enabled

\- \[ ] Session IDs use UUID v4 (cryptographically secure)

\- \[ ] Automatic session expiry after 7 days



\*\*API Security:\*\*

\- \[ ] CORS configured with specific origins (no wildcard in production)

\- \[ ] Rate limiting: 100 requests/minute per IP

\- \[ ] Input validation on all endpoints (Pydantic models)

\- \[ ] SQL injection protection (use parameterized queries)

\- \[ ] No API keys in frontend code



\*\*Privacy Compliance (Israel):\*\*

\- \[ ] Privacy policy page (Hebrew + English)

\- \[ ] Cookie consent banner

\- \[ ] Data encryption at rest (Supabase default encryption)

\- \[ ] Right to delete data (DELETE session endpoint)

\- \[ ] Audit log of all data access

\- \[ ] No cross-border data transfer (use EU region)



\*\*File Security:\*\*

\- \[ ] Virus scanning on upload (ClamAV or VirusTotal API - optional for MVP)

\- \[ ] Presigned URLs for file downloads (expire after 1 hour)

\- \[ ] File names sanitized (remove special characters)

\- \[ ] OCR text content length limit (100KB max)



---



\## 8. Deployment Instructions



\### 8.1 Backend Deployment (Render)



\*\*Step 1: Prepare Repository\*\*

```bash

\# Create requirements.txt

fastapi==0.104.1

uvicorn\[standard]==0.24.0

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



\*\*Step 2: Create Dockerfile\*\*

```dockerfile

FROM python:3.11-slim



WORKDIR /app



COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt



COPY . .



EXPOSE 8000



CMD \["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

```



\*\*Step 3: Deploy to Render\*\*

1\. Connect GitHub repository

2\. Select "Web Service"

3\. Build command: `pip install -r requirements.txt`

4\. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5\. Add environment variables from `.env`

6\. Click "Create Web Service"



\*\*Alternative: Railway\*\*

1\. Install Railway CLI: `npm i -g @railway/cli`

2\. Login: `railway login`

3\. Initialize: `railway init`

4\. Deploy: `railway up`

5\. Add environment variables: `railway variables set KEY=value`



\### 8.2 Frontend Deployment (Vercel)



\*\*Step 1: Build Configuration\*\*

```json

// vercel.json

{

&nbsp; "buildCommand": "npm run build",

&nbsp; "outputDirectory": "dist",

&nbsp; "env": {

&nbsp;   "VITE\_API\_URL": "@api-url"

&nbsp; }

}

```



\*\*Step 2: Deploy\*\*

```bash

npm i -g vercel

vercel login

vercel --prod

```



\*\*Step 3: Configure Environment\*\*

1\. Go to Vercel dashboard

2\. Select project → Settings → Environment Variables

3\. Add `VITE\_API\_URL` = `https://recon-ai-api.onrender.com`



\### 8.3 Database Setup (Supabase)



\*\*Step 1: Create Project\*\*

1\. Go to https://supabase.com

2\. Create new project (select Europe region for Israeli data)

3\. Wait for database provisioning



\*\*Step 2: Run Schema\*\*

1\. Go to SQL Editor

2\. Paste schema from Section 4.1

3\. Click "Run"



\*\*Step 3: Configure Storage\*\*

1\. Go to Storage

2\. Create bucket: `recon-documents`

3\. Set policy: Public read, authenticated write (or public for MVP)



\*\*Step 4: Get Credentials\*\*

1\. Settings → API

2\. Copy `URL` and `anon public` key

3\. Add to backend `.env`



---



\## 9. Development Workflow



\### 9.1 Local Development Setup



\*\*Backend Setup:\*\*

```bash

\# Clone repository

git clone https://github.com/your-org/recon-ai-backend.git

cd recon-ai-backend



\# Create virtual environment

python -m venv venv

source venv/bin/activate  # Windows: venv\\Scripts\\activate



\# Install dependencies

pip install -r requirements.txt



\# Copy environment template

cp .env.example .env

\# Edit .env with your credentials



\# Run development server

uvicorn main:app --reload --port 8000

```



\*\*Frontend Setup:\*\*

```bash

\# Clone repository

git clone https://github.com/your-org/recon-ai-frontend.git

cd recon-ai-frontend



\# Install dependencies

npm install



\# Copy environment template

cp .env.example .env

\# Edit .env with backend URL



\# Run development server

npm run dev

```



\### 9.2 Testing Strategy



\*\*Backend Tests (pytest)\*\*

```python

\# tests/test\_matching.py

import pytest

from app.matching import match\_transactions\_to\_documents



def test\_exact\_match():

&nbsp;   transactions = \[

&nbsp;       {'id': '1', 'date': '2024-09-05', 'description': 'Store ABC', 'amount': -100.00}

&nbsp;   ]

&nbsp;   documents = \[

&nbsp;       {'id': '1', 'date': '05/09/2024', 'vendor': 'ABC Store', 'amount': 100.00}

&nbsp;   ]

&nbsp;   

&nbsp;   matches, unmatched\_trans, orphaned\_docs = match\_transactions\_to\_documents(

&nbsp;       transactions, documents, tolerance\_days=14

&nbsp;   )

&nbsp;   

&nbsp;   assert len(matches) == 1

&nbsp;   assert matches\[0]\['confidence'] >= 80

&nbsp;   assert len(unmatched\_trans) == 0

&nbsp;   assert len(orphaned\_docs) == 0

```



\*\*Frontend Tests (Vitest + React Testing Library)\*\*

```typescript

// src/components/\_\_tests\_\_/FileUpload.test.tsx

import { render, screen, fireEvent } from '@testing-library/react';

import { FileUpload } from '../FileUpload';



test('renders upload area', () => {

&nbsp; render(<FileUpload onUpload={() => {}} />);

&nbsp; expect(screen.getByText(/גרור קבצים לכאן/)).toBeInTheDocument();

});



test('accepts file drop', async () => {

&nbsp; const handleUpload = vi.fn();

&nbsp; render(<FileUpload onUpload={handleUpload} />);

&nbsp; 

&nbsp; const file = new File(\['content'], 'test.csv', { type: 'text/csv' });

&nbsp; const input = screen.getByRole('button');

&nbsp; 

&nbsp; fireEvent.drop(input, { dataTransfer: { files: \[file] } });

&nbsp; 

&nbsp; expect(handleUpload).toHaveBeenCalledWith(\[file]);

});

```



\### 9.3 Git Workflow



```bash

\# Feature branches

git checkout -b feature/step1-transaction-upload

\# ... make changes ...

git commit -m "feat: add CSV transaction upload endpoint"

git push origin feature/step1-transaction-upload

\# Create PR, request review, merge to main



\# Main branch auto-deploys to production (via Vercel/Render)

```



---



\## 10. Monitoring \& Debugging



\### 10.1 Logging



\*\*Backend Logging (Python)\*\*

```python

import logging



logging.basicConfig(

&nbsp;   level=logging.INFO,

&nbsp;   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'

)



logger = logging.getLogger(\_\_name\_\_)



\# In endpoints

@app.post("/api/v1/sessions/{session\_id}/documents/upload")

async def upload\_documents(session\_id: str, files: List\[UploadFile]):

&nbsp;   logger.info(f"Session {session\_id}: Uploading {len(files)} documents")

&nbsp;   

&nbsp;   try:

&nbsp;       # Process files

&nbsp;       logger.info(f"Session {session\_id}: Processing complete")

&nbsp;   except Exception as e:

&nbsp;       logger.error(f"Session {session\_id}: Error - {str(e)}")

&nbsp;       raise

```



\*\*Frontend Logging\*\*

```typescript

// Use console with session context

console.log('\[Session]', sessionId, 'Uploading files:', files.length);



// Production: Send errors to service like Sentry

if (import.meta.env.PROD) {

&nbsp; Sentry.captureException(error);

}

```



\### 10.2 Performance Monitoring



\*\*Backend:\*\*

\- Monitor endpoint response times (Render dashboard)

\- Track OCR/LLM API latency

\- Database query performance (Supabase dashboard)



\*\*Frontend:\*\*

\- Bundle size: `npm run build -- --report`

\- Lighthouse scores: Aim for >90 performance

\- Core Web Vitals: Monitor LCP, FID, CLS



---



\## 11. Cost Estimation (Free Tier Limits)



| Service | Free Tier | Usage Estimate (MVP) | Cost if Exceeded |

|---------|-----------|---------------------|------------------|

| \*\*Vercel\*\* | 100GB bandwidth | 10GB/month | $20/month |

| \*\*Render\*\* | 750 hours/month | 720 hours (24/7) | $7/month |

| \*\*Supabase\*\* | 500MB database | 100MB | $25/month |

| \*\*Google Vision\*\* | 1,000 requests/month | 500/month | $1.50 per 1,000 |

| \*\*Claude API\*\* | Pay-as-you-go | ~$10 for 200 documents | $3/$15 per million input/output tokens |

| \*\*Total\*\* | \*\*$0/month\*\* | | ~$50/month if exceeding limits |



\*\*Optimization Tips:\*\*

\- Cache OCR results to avoid re-processing

\- Compress images before sending to Vision API

\- Batch LLM requests when possible

\- Auto-delete old sessions to stay under 500MB



---



\## 12. Handoff Checklist for Development Team



\*\*PM has provided:\*\*

\- \[ ] PRD.md with functional requirements

\- \[ ] UI\_SPEC.md with wireframes and design system

\- \[ ] TECH\_BRIEF.md (this document) with architecture and API specs

\- \[ ] Sample CSV file (transactions\_sample.csv)

\- \[ ] 3 sample receipt images for testing



\*\*Dev team must create:\*\*

\- \[ ] GitHub repositories (backend + frontend)

\- \[ ] Supabase project and run schema

\- \[ ] Google Cloud project and enable Vision API

\- \[ ] Anthropic API key

\- \[ ] Local development environment running

\- \[ ] Deploy backend to Render/Railway

\- \[ ] Deploy frontend to Vercel

\- \[ ] Configure environment variables

\- \[ ] Test end-to-end flow with sample data



\*\*Iteration 1 deliverables (2 hours):\*\*

\- \[ ] Session creation endpoint

\- \[ ] CSV upload and parsing

\- \[ ] Transaction display in UI

\- \[ ] Basic error handling



\*\*Iteration 2 deliverables (2 hours):\*\*

\- \[ ] Document upload to Supabase Storage

\- \[ ] OCR integration (Google Vision)

\- \[ ] LLM extraction (Claude API)

\- \[ ] Document list with extraction results



\*\*Iteration 3 deliverables (1 hour):\*\*

\- \[ ] Matching algorithm implementation

\- \[ ] Matching review UI

\- \[ ] Manual matching controls

\- \[ ] PDF export (basic)



---



\## 13. Emergency Fallbacks



\*\*If Google Vision API fails:\*\*

\- Switch to Tesseract.js (client-side, no API costs)

\- Lower accuracy warning to users



\*\*If Claude API fails:\*\*

\- Switch to OpenAI GPT-4o-mini

\- Manual extraction mode (users fill fields)



\*\*If Supabase exceeds limits:\*\*

\- Download SQLite database

\- Deploy with SQLite file (file-based, no external DB)



\*\*If HTML scraping doesn't work:\*\*

\- Show link to user with instructions: "Copy receipt text and paste here"

\- Manual text input as fallback



---



\## Contact \& Support



\*\*For technical questions:\*\*

\- Slack: #recon-ai-dev

\- Email: dev-team@bank.co.il



\*\*For API issues:\*\*

\- Google Vision: https://cloud.google.com/vision/docs

\- Claude API: https://docs.anthropic.com

\- Supabase: https://supabase.com/docs



\*\*Estimated development time:\*\* 5 hours for MVP (all 3 iterations)



---



\*\*Ready for development. Good luck! 🚀\*\*

