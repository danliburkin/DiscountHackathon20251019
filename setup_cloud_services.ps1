<<<<<<< HEAD
markdown# Sample Data Guide for Recon-AI

## Overview

This directory contains sample data files for testing and development of the Recon-AI reconciliation system.

---

## Files Included

### 1. transactions_sample.csv
**Description:** 65 realistic Israeli bank transactions covering September-October 2024

**Format:**
```csv
תאריך,תיאור,סכום,יתרה
DD/MM/YYYY,Description,Amount,Balance
Key Features:

Hebrew column headers
Mix of debits (negative) and credits (positive)
Realistic Israeli vendors (חברת החשמל, סופר יוחננוף, פלאפון, etc.)
ILS currency (₪)
Date format: DD/MM/YYYY (Israeli standard)
Salary deposits (הפקדה שכר)
Tax payments (רשות המסים)
Insurance (ביטוח)
Utilities (חשמל, מים)
Retail purchases
Online services (Netflix, Amazon, Microsoft)

Usage:

Upload this file in Step 1 of the UI
Use for testing CSV parsing logic
Validate Hebrew text handling
Test RTL display in tables

Statistics:

Total transactions: 65
Date range: 01/09/2024 - 09/10/2024
Total debits: ₪-42,538.60
Total credits: ₪48,817.00
Final balance: ₪36,429.60


2. sample_receipts_data.json
Description: 15 mock receipts with OCR text and expected extraction results
Structure:
json{
  "receipts": [
    {
      "filename": "receipt_001_electricity.pdf",
      "file_type": "pdf",
      "ocr_text": "Simulated OCR output...",
      "expected_extraction": {
        "vendor": "חברת החשמל",
        "amount": 450.50,
        "currency": "ILS",
        "date": "01/09/2024",
        "description": "...",
        "document_type": "invoice",
        "confidence": 95
      }
    }
  ]
}
Receipt Types:

Electricity Bill (חברת החשמל) - ₪450.50
Microsoft Invoice - ₪1,250.00
Supermarket Receipt (יוחננוף) - ₪287.90
Gas Station (פז) - ₪320.00
Restaurant (אושי בוקס) - ₪165.00
Telecom Bill (פלאפון) - ₪149.90
Insurance (הכשרת הישוב) - ₪890.00
Amazon Purchase - ₪287.50
IKEA Receipt - ₪856.00
Taxi Receipt (Gett) - ₪78.00
Pharmacy (מכבי פארם) - ₪156.70
Netflix Subscription - ₪54.90
Café Receipt (ארומה) - ₪38.00
Fitness Club (לייף פיטנס) - ₪299.00
Parking (עזריאלי) - ₪25.00

Usage for Development:

Use ocr_text as simulated OCR output
Send to LLM for extraction testing
Compare LLM output with expected_extraction
Validate matching algorithm without API calls


Matching Pairs
The following receipts should match transactions in the CSV:
ReceiptTransaction DescriptionAmountDate Matchreceipt_001_electricity.pdfחברת החשמל₪450.5001/09/2024receipt_002_microsoft.pdfמיקרוסופט ישראל₪1,250.0002/09/2024receipt_003_supermarket.jpgסופר יוחננוף₪287.9001/09/2024receipt_004_gas_station.jpgתחנת דלק פז₪320.0002/09/2024receipt_005_restaurant.jpgמסעדת אושי בוקס₪165.0003/09/2024receipt_006_telecom.pdfפלאפון 018₪149.9006/09/2024receipt_007_insurance.pdfביטוח הכשרת הישוב₪890.0007/09/2024receipt_008_amazon.pdfאמזון - רכישה מקוונת₪287.5008/09/2024receipt_009_ikea.jpgאיקאה ראשון לציון₪856.0015/09/2024receipt_010_taxi.jpgגט טקסי₪78.0018/09/2024receipt_011_pharmacy.jpgמכבי פארם₪156.7007/10/2024receipt_012_netflix.pdfנטפליקס₪54.9006/09/2024receipt_013_cafe.jpgקפה ארומה תל אביב₪38.0008/09/2024receipt_014_fitness.pdfסטודיו לייף פיטנס₪299.0010/09/2024receipt_015_parking.jpgחניון עזריאלי₪25.0020/09/2024
Expected Matching Results:

15/65 transactions should match receipts (23%)
50 unmatched transactions (normal for real-world scenarios)
0 orphaned receipts (all receipts have corresponding transactions)


Testing Workflow
Phase 1: CSV Upload Testing
1. Upload transactions_sample.csv
2. Verify 65 rows parsed
3. Check Hebrew text displays correctly (RTL)
4. Verify totals:
   - Total debits: ₪-42,538.60
   - Total credits: ₪48,817.00
5. Check date parsing (DD/MM/YYYY format)
6. Validate currency symbols (₪) stripped correctly
Phase 2: Document Processing Testing (Without Real Images)
1. Load sample_receipts_data.json
2. For each receipt:
   a. Simulate OCR by using "ocr_text" field
   b. Send to LLM extraction
   c. Compare result with "expected_extraction"
   d. Calculate accuracy: 
      - Field match rate
      - Confidence score validation
3. Test error handling:
   - Add malformed receipt data
   - Test missing fields
   - Validate confidence thresholds
Phase 3: Matching Algorithm Testing
1. Run matching with tolerance_days=14
2. Expected results:
   - 15 high-confidence matches (100%)
   - 0 medium-confidence matches
   - 50 unmatched transactions
   - 0 orphaned receipts
3. Test edge cases:
   - Same amount, different dates
   - Same vendor, different amounts
   - Date exactly 14 days apart
4. Validate confidence scoring:
   - Exact match: 100%
   - Fuzzy vendor match: 80-90%
Phase 4: UI Testing
1. Upload CSV, verify table displays
2. Upload receipts, verify extraction display
3. View matching results:
   - Green badges for 100% confidence
   - All 15 receipts matched
   - 50 transactions in "Unmatched" tab
4. Test manual matching:
   - Unmatch a pair
   - Re-match manually
5. Export report (PDF/Excel)

Validation Checklist
Before considering sample data complete:

 CSV parses without errors
 All Hebrew text displays correctly (RTL)
 Date format converts properly (DD/MM/YYYY → YYYY-MM-DD)
 Currency symbols handled (₪ removed, decimal preserved)
 15 receipts match 15 transactions
 Confidence scores are realistic (85-100%)
 Unmatched transactions display correctly
 Export includes all matched and unmatched items
 No orphaned receipts (all have transactions)
 Manual matching works (can link/unlink pairs)


Cost Estimation for Sample Data
Using real APIs with this sample data:
ServiceSample UsageFree TierCostGoogle Vision15 receipts1,000/month₪0.00Google Gemini15 extractions1,500/day₪0.00Supabase<1MB storage500MB₪0.00Total₪0.00
For 100 test cycles: Still ₪0.00 (well within free tier limits)

Support & Questions

Check TECH_BRIEF.md for API integration details
See UI_SPEC.md for display requirements
Review PRD.md for business rules
GitHub Issues: https://github.com/danliburkin/DiscountHackathon/issues

Happy testing! 🚀
=======
# Recon-AI Cloud Services Setup Script
Write-Host "`n============================================================" -ForegroundColor Cyan
Write-Host "  Recon-AI Cloud Services Setup - Discount Hackathon" -ForegroundColor Cyan
Write-Host "============================================================`n" -ForegroundColor Cyan

Write-Host "This script will help you set up all cloud services step by step.`n" -ForegroundColor White

# STEP 1: Supabase Setup
Write-Host "`n=== Step 1: Supabase Database Setup ===" -ForegroundColor Magenta
Write-Host "`nInstructions:" -ForegroundColor Yellow
Write-Host "1. Go to: https://supabase.com"
Write-Host "2. Sign up / Log in with GitHub"
Write-Host "3. Click 'New Project'"
Write-Host "4. Fill in:"
Write-Host "   - Name: recon-ai-prod"
Write-Host "   - Database Password: [create strong password]"
Write-Host "   - Region: Europe (West) - Frankfurt"
Write-Host "5. Wait 2-3 minutes for setup"
Write-Host "6. Go to Settings > API"
Write-Host "7. Copy 'Project URL' and 'anon public' key"

Write-Host "`nPress Enter when ready to continue..." -ForegroundColor Green
Read-Host

Write-Host "Enter Supabase Project URL: " -NoNewline -ForegroundColor Cyan
$supabaseUrl = Read-Host

Write-Host "Enter Supabase Anon Key: " -NoNewline -ForegroundColor Cyan
$supabaseKey = Read-Host

Write-Host "[OK] Supabase credentials saved!" -ForegroundColor Green

# Database Schema Instructions
Write-Host "`nNext: Set up database schema" -ForegroundColor Yellow
Write-Host "1. In Supabase dashboard, go to 'SQL Editor'"
Write-Host "2. Click 'New Query'"
Write-Host "3. Copy from docs/database_schema.sql"
Write-Host "4. Paste and click 'Run'"

Write-Host "`nPress Enter when database schema is created..." -ForegroundColor Green
Read-Host

# Storage Bucket Instructions
Write-Host "`nCreate Storage Bucket:" -ForegroundColor Yellow
Write-Host "1. In Supabase, go to 'Storage'"
Write-Host "2. Click 'Create a new bucket'"
Write-Host "3. Name: recon-documents"
Write-Host "4. Public: Yes"
Write-Host "5. Click 'Create'"

Write-Host "`nPress Enter when storage bucket is created..." -ForegroundColor Green
Read-Host

# STEP 2: Google Cloud Vision API
Write-Host "`n=== Step 2: Google Cloud Vision API ===" -ForegroundColor Magenta
Write-Host "`nInstructions:" -ForegroundColor Yellow
Write-Host "1. Go to: https://console.cloud.google.com"
Write-Host "2. Create new project: 'recon-ai-ocr'"
Write-Host "3. Search 'Vision API' and Enable it"
Write-Host "4. Go to 'APIs & Services' > 'Credentials'"
Write-Host "5. Click 'Create Credentials' > 'API Key'"
Write-Host "6. Copy the API key"

Write-Host "`nPress Enter when ready to continue..." -ForegroundColor Green
Read-Host

Write-Host "Enter Google Vision API Key: " -NoNewline -ForegroundColor Cyan
$visionKey = Read-Host

Write-Host "[OK] Google Vision API key saved!" -ForegroundColor Green

# STEP 3: Anthropic Claude API
Write-Host "`n=== Step 3: Anthropic Claude API ===" -ForegroundColor Magenta
Write-Host "`nInstructions:" -ForegroundColor Yellow
Write-Host "1. Go to: https://console.anthropic.com"
Write-Host "2. Sign up with email"
Write-Host "3. Add payment method (required)"
Write-Host "4. Set budget limit: 10 dollars"
Write-Host "5. Go to 'API Keys'"
Write-Host "6. Click 'Create Key'"
Write-Host "7. Copy the key (starts with 'sk-ant-')"

Write-Host "`nPress Enter when ready to continue..." -ForegroundColor Green
Read-Host

Write-Host "Enter Anthropic API Key: " -NoNewline -ForegroundColor Cyan
$claudeKey = Read-Host

Write-Host "[OK] Anthropic API key saved!" -ForegroundColor Green

# STEP 4: Create Backend .env File
Write-Host "`n=== Step 4: Creating Backend .env File ===" -ForegroundColor Magenta

$backendEnv = @"
# Supabase Configuration
SUPABASE_URL=$supabaseUrl
SUPABASE_KEY=$supabaseKey

# Google Vision API
GOOGLE_VISION_API_KEY=$visionKey

# Anthropic Claude API
ANTHROPIC_API_KEY=$claudeKey

# Application Settings
MAX_FILE_SIZE_MB=50
SESSION_EXPIRY_DAYS=7
ALLOWED_ORIGINS=http://localhost:5173,https://recon-ai.vercel.app

# FastAPI Settings
DEBUG=True
"@

if (-not (Test-Path "backend")) {
    New-Item -Path "backend" -ItemType Directory -Force | Out-Null
    Write-Host "[OK] Created backend directory" -ForegroundColor Green
}

$backendEnv | Out-File -FilePath "backend\.env" -Encoding UTF8
Write-Host "[OK] Created: backend\.env" -ForegroundColor Green

# STEP 5: Backend Deployment
Write-Host "`n=== Step 5: Backend Deployment (Render) ===" -ForegroundColor Magenta
Write-Host "`nInstructions:" -ForegroundColor Yellow
Write-Host "1. Go to: https://render.com"
Write-Host "2. Sign up with GitHub"
Write-Host "3. Click 'New +' > 'Web Service'"
Write-Host "4. Connect repository: danliburkin/DiscountHackathon"
Write-Host "5. Configure:"
Write-Host "   - Name: recon-ai-backend"
Write-Host "   - Region: Frankfurt"
Write-Host "   - Root Directory: backend"
Write-Host "   - Runtime: Python 3"
Write-Host "   - Build: pip install -r requirements.txt"
Write-Host "   - Start: uvicorn main:app --host 0.0.0.0 --port" '$PORT'
Write-Host "6. Add all environment variables from backend\.env"
Write-Host "7. Click 'Create Web Service'"
Write-Host "8. Wait 5-10 minutes for deployment"

Write-Host "`nDo you want to deploy now? (Y/N): " -NoNewline -ForegroundColor Yellow
$deployChoice = Read-Host

if ($deployChoice -eq 'Y' -or $deployChoice -eq 'y') {
    Write-Host "`nAfter deployment, enter Backend URL: " -NoNewline -ForegroundColor Cyan
    $backendUrl = Read-Host
} else {
    $backendUrl = "http://localhost:8000"
    Write-Host "Using local development URL: $backendUrl" -ForegroundColor Yellow
}

Write-Host "[OK] Backend URL saved!" -ForegroundColor Green

# STEP 6: Create Frontend .env File
Write-Host "`n=== Step 6: Creating Frontend .env File ===" -ForegroundColor Magenta

$frontendEnv = "VITE_API_URL=$backendUrl"

if (-not (Test-Path "frontend")) {
    New-Item -Path "frontend" -ItemType Directory -Force | Out-Null
    Write-Host "[OK] Created frontend directory" -ForegroundColor Green
}

$frontendEnv | Out-File -FilePath "frontend\.env" -Encoding UTF8
Write-Host "[OK] Created: frontend\.env" -ForegroundColor Green

# Create Sample Data and Docs Directories
Write-Host "`n=== Creating Project Directories ===" -ForegroundColor Magenta

if (-not (Test-Path "sample_data")) {
    New-Item -Path "sample_data" -ItemType Directory -Force | Out-Null
    Write-Host "[OK] Created sample_data directory" -ForegroundColor Green
}

if (-not (Test-Path "docs")) {
    New-Item -Path "docs" -ItemType Directory -Force | Out-Null
    Write-Host "[OK] Created docs directory" -ForegroundColor Green
}

# STEP 7: Summary
Write-H
>>>>>>> eef5cde2cbdc2940081840fb4b6ae6df38db940f
