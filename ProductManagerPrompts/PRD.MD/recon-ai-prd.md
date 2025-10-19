# Product Requirements Document: Recon-AI MVP

**Version:** 1.0  
**Date:** October 8, 2025  
**Target Market:** Israel (Hebrew + English support)  
**Timeline:** 3 iterations, ~5 hours total development  
**Architecture:** Cloud-based SPA (free tier: Vercel/Netlify + Supabase or SQLite on Railway)

---

## 1. Problem Statement

Small businesses and freelance accountants in Israel manually reconcile bank transaction CSVs against receipts and invoices stored locally. This process takes 4-8 hours per client monthly and is error-prone. Recon-AI automates matching using OCR and LLM, reducing reconciliation time to under 30 minutes.

**Current workflow:**
1. Download CSV from bank portal (Leumi, Hapoalim, Discount, Mizrahi, etc.)
2. Search through folders/emails for matching receipts
3. Manually pair each transaction with supporting document
4. Flag unmatched items for investigation

**Recon-AI workflow:**
1. Upload transaction CSV
2. Upload document folder (receipts, invoices, contracts)
3. Review auto-matched pairs + investigate unmatched documents
4. Export reconciliation report

---

## 2. User Persona

**Primary User:** Freelance Accountant (רואה חשבון עצמאי)

- **Demographics:** Age 30-55, medium-high tech literacy
- **Clients:** 5-20 small businesses (sole proprietors, partnerships, limited companies)
- **Tools Used:** Excel, bank portals, WhatsApp Business, email
- **Pain Point:** Spends 4-8 hours per client reconciling monthly statements before audit/tax filing
- **Language:** Hebrew native, English proficient for software
- **Success Metric:** Reduces reconciliation from 4 hours to 30 minutes

---

## 3. Success Metrics (MVP)

| Metric | Target | Measurement |
|--------|--------|-------------|
| Document parsing rate | 85% | (Successfully parsed docs / Total uploaded) × 100 |
| Field extraction accuracy | 85% | (Docs with vendor+amount+date / Parsed docs) × 100 |
| Auto-match rate | 60% | (Auto-matched transactions / Total transactions) × 100 |
| Unmatched document visibility | 100% | All orphaned receipts displayed in UI |
| Processing time | <2 min | For 100 transactions + 100 documents |

---

## 4. Functional Requirements

### 4.1 Step 1: Transaction Upload

| ID | Requirement | Priority | Notes |
|----|-------------|----------|-------|
| F1.1 | Accept CSV file upload (max 10MB) | P0 | Support Hebrew column headers |
| F1.2 | Parse CSV with auto-detection of delimiter (`,` `;` `\t`) | P0 | |
| F1.3 | Column mapping UI if headers don't match expected | P1 | Expected: Date, Description, Amount, Balance |
| F1.4 | Display transaction table with sortable columns | P0 | Show row count, total debits, total credits |
| F1.5 | Validate date format (DD/MM/YYYY or YYYY-MM-DD) | P0 | Israel uses DD/MM/YYYY |
| F1.6 | Support ILS (₪) and USD ($) currency symbols | P0 | Strip symbols, parse as decimal |
| F1.7 | Show parsing errors with line numbers | P1 | "Row 23: Invalid date format" |

**Sample CSV format:**
```
תאריך,תיאור,סכום,יתרה
01/09/2024,משרד החשמל,-450.00,12500.50
05/09/2024,הפקדה,5000.00,17500.50
```

---

### 4.2 Step 2: Document Upload & Extraction

| ID | Requirement | Priority | Notes |
|----|-------------|----------|-------|
| F2.1 | Accept multi-file upload (PDF, JPG, PNG, DOCX, TXT, HTML) | P0 | Max 50MB per file, 200MB total |
| F2.2 | OCR extraction for images and PDFs | P0 | Google Vision API (Hebrew + English) |
| F2.3 | Text extraction from DOCX using library (mammoth.js) | P0 | |
| F2.4 | HTML link detection in TXT files | P1 | Regex: `https?://[^\s]+` |
| F2.5 | Fetch and parse HTML content from detected links | P1 | Puppeteer or Playwright for rendering |
| F2.6 | LLM extraction of structured fields | P0 | Send OCR text to Claude API |
| F2.7 | Extract: vendor name, amount, date, description, document type | P0 | Return as JSON |
| F2.8 | Display extraction results in table with confidence scores | P0 | Green (>80%), Yellow (50-80%), Red (<50%) |
| F2.9 | Allow manual edit of extracted fields | P1 | Click-to-edit inline |
| F2.10 | Support Hebrew text in all document types | P0 | RTL display, UTF-8 encoding |

**LLM Prompt Template:**
```
Extract the following fields from this receipt/invoice text. Respond ONLY with valid JSON.

Text:
{ocr_text}

Required JSON format:
{
  "vendor": "string (company/merchant name)",
  "amount": number (total amount paid),
  "currency": "string (ILS or USD)",
  "date": "string (DD/MM/YYYY format)",
  "description": "string (brief summary)",
  "document_type": "string (receipt|invoice|contract|other)",
  "confidence": number (0-100, your confidence in extraction)
}

If a field cannot be determined, use null. For Hebrew text, transliterate vendor name to English if possible.
```

---

### 4.3 Step 3: Matching & Review

| ID | Requirement | Priority | Notes |
|----|-------------|----------|-------|
| F3.1 | Auto-match: exact amount + date within 14 days after document | P0 | Transaction date ≥ Document date AND ≤ Document date + 14 days |
| F3.2 | Display matched pairs grouped by confidence | P0 | High (exact match), Low (fuzzy) |
| F3.3 | Fuzzy matching on vendor name similarity | P1 | Use Levenshtein distance or LLM semantic similarity |
| F3.4 | Display unmatched documents separately | P0 | "Orphaned Receipts" section with count |
| F3.5 | Display unmatched transactions separately | P0 | "Unreconciled Transactions" section |
| F3.6 | Allow manual linking of transaction to document | P1 | Drag-and-drop or click-to-link |
| F3.7 | Export reconciliation report as PDF | P1 | Include matched pairs, unmatched items, summary stats |
| F3.8 | Export as Excel (XLSX) with separate sheets | P1 | Matched, Unmatched Transactions, Unmatched Documents |

**Matching Algorithm Pseudocode:**
```python
for each transaction:
    for each document:
        if abs(transaction.amount - document.amount) < 0.01:  # Exact match
            if transaction.date >= document.date:
                if transaction.date <= document.date + timedelta(days=14):
                    confidence = 100
                    if vendor_similarity(transaction.description, document.vendor) > 0.7:
                        confidence = 100
                    else:
                        confidence = 80
                    add_match(transaction, document, confidence)
```

---

## 5. Non-Functional Requirements

| ID | Requirement | Target |
|----|-------------|--------|
| NF1 | Mobile web responsive (min 375px width) | P0 |
| NF2 | Hebrew RTL support with proper text alignment | P0 |
| NF3 | Processing time for 100 transactions + 100 docs | <2 minutes |
| NF4 | Support modern browsers (Chrome, Firefox, Safari, Edge) | Last 2 versions |
| NF5 | Session-based data storage (no multi-user auth for MVP) | P0 |
| NF6 | Data encryption at rest (if cloud storage) | P0 |
| NF7 | TLS/HTTPS for data in transit | P0 |

---

## 6. Regulatory & Compliance (Israel)

**Privacy Protection Law 1981 (amended 2011):**
- User must consent to data processing (cookie banner + terms)
- Right to access/delete their data (add "Delete Session" button)
- Data must be stored securely (encryption at rest)
- No cross-border transfer without consent (use EU/Israel cloud regions)

**Financial Data Handling:**
- No storage of bank login credentials
- Transaction data is user-uploaded (not API-fetched), reducing liability
- Documents may contain PII (ID numbers, addresses) - must encrypt

**Compliance Checklist (MVP):**
- [ ] Privacy policy page (Hebrew + English)
- [ ] Session data deletion after 7 days of inactivity
- [ ] Database encryption enabled (if PostgreSQL/Supabase)
- [ ] No API keys or secrets exposed in frontend code
- [ ] HTTPS enforced (free via Vercel/Netlify)

---

## 7. Technical Constraints

**Cloud Storage (Free Tier Options):**
- **Option A:** Supabase (PostgreSQL + file storage, 500MB free)
- **Option B:** Railway (PostgreSQL, 500MB RAM, $5/month after trial)
- **Option C:** Vercel (hosting) + SQLite (local file-based DB, deployed with app)

**Recommendation:** Supabase (easiest for MVP, includes auth if needed later)

**OCR Service:**
- Google Vision API (1,000 requests/month free, supports Hebrew)
- Fallback: Tesseract.js (free, lower accuracy for Hebrew)

**LLM Service:**
- Claude API (Anthropic, Sonnet 4 recommended)
- Fallback: OpenAI GPT-4o
- Cost: ~$0.01-0.05 per document processed

**HTML Scraping:**
- Puppeteer (headless Chrome) - requires server with sufficient RAM
- **Risk:** Complex to deploy on free tier, may need manual HTML paste as fallback for MVP

---

## 8. Out of Scope (MVP)

- ❌ Bank API integration (Leumi, Hapoalim, etc.)
- ❌ Credit card processor API (Max, Isracard)
- ❌ Email attachment auto-import (Gmail, Outlook)
- ❌ Multi-user accounts with authentication
- ❌ Real-time collaboration
- ❌ Mobile native apps (iOS/Android)
- ❌ Automatic categorization of expenses (accounting codes)
- ❌ Integration with accounting software (Priority, QuickBooks)

---

## 9. Risk & Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Hebrew OCR accuracy <85% | High | Use Google Vision (better than Tesseract), add manual correction UI |
| HTML scraping fails on free tier | Medium | Show link + instructions to user: "Copy-paste receipt text manually" |
| LLM extraction errors | Medium | Show confidence scores, allow manual edit of fields |
| File upload size limits on free tier | Low | Compress images client-side before upload (max 2MB per image) |
| Free cloud tier expires | Low | Document SQLite fallback setup in README |

---

## 10. Acceptance Criteria

### Iteration 1 (Transaction Upload)
- [ ] User can upload CSV file with Hebrew headers
- [ ] System displays transaction table with correct Hebrew RTL formatting
- [ ] Total debit/credit amounts displayed correctly
- [ ] Invalid CSV shows clear error message

### Iteration 2 (Document Processing)
- [ ] User can upload 5+ documents in one batch
- [ ] System extracts vendor, amount, date from 85% of documents
- [ ] Extraction results display with confidence scores
- [ ] User can manually edit extracted fields

### Iteration 3 (Matching & Export)
- [ ] System auto-matches 60% of transactions
- [ ] Unmatched documents displayed in separate section with count
- [ ] User can export results as PDF or Excel
- [ ] Report includes matched pairs and unmatched items

---

## Next Steps

**PM Deliverables:**
1. ✅ PRD.md (this document)
2. ⏳ UI_SPEC.md (wireframes for 3 steps)
3. ⏳ TECH_BRIEF.md (stack decisions, API specs)
4. ⏳ Sample data files (transactions.csv, 3 sample receipts)

**Dev Team Receives:**
- Complete PRD with acceptance criteria
- Visual mockups showing expected UI
- Technical architecture decisions
- Sample data to test against