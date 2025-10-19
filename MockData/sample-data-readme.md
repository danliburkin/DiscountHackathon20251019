# Sample Data Guide for Recon-AI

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
```

**Key Features:**
- Hebrew column headers
- Mix of debits (negative) and credits (positive)
- Realistic Israeli vendors (חברת החשמל, סופר יוחננוף, פלאפון, etc.)
- ILS currency (₪)
- Date format: DD/MM/YYYY (Israeli standard)
- Salary deposits (הפקדה שכר)
- Tax payments (רשות המסים)
- Insurance (ביטוח)
- Utilities (חשמל, מים)
- Retail purchases
- Online services (Netflix, Amazon, Microsoft)

**Usage:**
- Upload this file in Step 1 of the UI
- Use for testing CSV parsing logic
- Validate Hebrew text handling
- Test RTL display in tables

**Statistics:**
- Total transactions: 65
- Date range: 01/09/2024 - 09/10/2024
- Total debits: ₪-42,538.60
- Total credits: ₪48,817.00
- Final balance: ₪36,429.60

---

### 2. sample_receipts_data.json
**Description:** 15 mock receipts with OCR text and expected extraction results

**Structure:**
```json
{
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
```

**Receipt Types:**
1. **Electricity Bill** (חברת החשמל) - ₪450.50
2. **Microsoft Invoice** - ₪1,250.00
3. **Supermarket Receipt** (יוחננוף) - ₪287.90
4. **Gas Station** (פז) - ₪320.00
5. **Restaurant** (אושי בוקס) - ₪165.00
6. **Telecom Bill** (פלאפון) - ₪149.90
7. **Insurance** (הכשרת הישוב) - ₪890.00
8. **Amazon Purchase** - ₪287.50
9. **IKEA Receipt** - ₪856.00
10. **Taxi Receipt** (Gett) - ₪78.00
11. **Pharmacy** (מכבי פארם) - ₪156.70
12. **Netflix Subscription** - ₪54.90
13. **Café Receipt** (ארומה) - ₪38.00
14. **Fitness Club** (לייף פיטנס) - ₪299.00
15. **Parking** (עזריאלי) - ₪25.00

**Usage for Development:**
- Use `ocr_text` as simulated OCR output
- Send to LLM for extraction testing
- Compare LLM output with `expected_extraction`
- Validate matching algorithm without API calls

---

## Matching Pairs

The following receipts should match transactions in the CSV:

| Receipt | Transaction Description | Amount | Date Match |
|---------|------------------------|--------|------------|
| receipt_001_electricity.pdf | חברת החשמל | ₪450.50 | 01/09/2024 |
| receipt_002_microsoft.pdf | מיקרוסופט ישראל | ₪1,250.00 | 02/09/2024 |
| receipt_003_supermarket.jpg | סופר יוחננוף | ₪287.90 | 01/09/2024 |
| receipt_004_gas_station.jpg | תחנת דלק פז | ₪320.00 | 02/09/2024 |
| receipt_005_restaurant.jpg | מסעדת אושי בוקס | ₪165.00 | 03/09/2024 |
| receipt_006_telecom.pdf | פלאפון 018 | ₪149.90 | 06/09/2024 |
| receipt_007_insurance.pdf | ביטוח הכשרת הישוב | ₪890.00 | 07/09/2024 |
| receipt_008_amazon.pdf | אמזון - רכישה מקוונת | ₪287.50 | 08/09/2024 |
| receipt_009_ikea.jpg | איקאה ראשון לציון | ₪856.00 | 15/09/2024 |
| receipt_010_taxi.jpg | גט טקסי | ₪78.00 | 18/09/2024 |
| receipt_011_pharmacy.jpg | מכבי פארם | ₪156.70 | 07/10/2024 |
| receipt_012_netflix.pdf | נטפליקס | ₪54.90 | 06/09/2024 |
| receipt_013_cafe.jpg | קפה ארומה תל אביב | ₪38.00 | 08/09/2024 |
| receipt_014_fitness.pdf | סטודיו לייף פיטנס | ₪299.00 | 10/09/2024 |
| receipt_015_parking.jpg | חניון עזריאלי | ₪25.00 | 20/09/2024 |

**Expected Matching Results:**
- **15/65 transactions** should match receipts (23%)
- **50 unmatched transactions** (normal for real-world scenarios)
- **0 orphaned receipts** (all receipts have corresponding transactions)

---

## Testing Workflow

### Phase 1: CSV Upload Testing
```
1. Upload transactions_sample.csv
2. Verify 65 rows parsed
3. Check Hebrew text displays correctly (RTL)
4. Verify totals:
   - Total debits: ₪-42,538.60
   - Total credits: ₪48,817.00
5. Check date parsing (DD/MM/YYYY format)
6. Validate currency symbols (₪) stripped correctly
```

### Phase 2: Document Processing Testing (Without Real Images)
```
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
```

### Phase 3: Matching Algorithm Testing
```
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
```

### Phase 4: UI Testing
```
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
```

---

## Creating Actual Receipt Images (Optional)

For realistic testing with real OCR, create simple images:

### Using Windows Paint/PowerPoint:
```
1. Open PowerPoint or Paint
2. Set canvas to A4 size
3. Add text from "ocr_text" field in JSON
4. Use Rubik font for Hebrew text
5. Save as JPG/PNG
6. Test with actual Google Vision API
```

### Using HTML to Image:
```html
<!DOCTYPE html>
<html dir="rtl">
<head>
    <style>
        body { font-family: 'Rubik', sans-serif; padding: 20px; }
    </style>
</head>
<body>
    <!-- Paste ocr_text here -->
    <h2>חברת החשמל בע"מ</h2>
    <p>חשבון חשמל - ספטמבר 2024</p>
    <!-- ... -->
</body>
</html>
```
Screenshot and save as image file.

---

## Advanced Testing Scenarios

### Scenario 1: Date Tolerance Edge Case
```
Transaction: 15/09/2024, ₪856.00 (IKEA)
Receipt: 15/09/2024, ₪856.00 (IKEA)
Expected: 100% match (same day)

Transaction: 03/09/2024, ₪165.00 (Restaurant)
Receipt: 03/09/2024, ₪165.00 (Restaurant)
Expected: 100% match (within 14 days)
```

### Scenario 2: Fuzzy Vendor Matching
```
Transaction: "מיקרוסופט ישראל"
Receipt: "Microsoft Israel"
Expected: 80-100% match (transliteration)

Transaction: "סופר יוחננוף"
Receipt: "סופר יוחננוף"
Expected: 100% match (exact Hebrew)
```

### Scenario 3: Amount Tolerance
```
Transaction: ₪450.50
Receipt: ₪450.50
Tolerance: ±₪0.01
Expected: Exact match

Transaction: ₪450.50
Receipt: ₪450.51
Expected: No match (exceeds tolerance)
```

---

## Data Generation Script (For More Samples)

To generate additional transaction data:

```python
import csv
from datetime import datetime, timedelta
import random

vendors = [
    "סופר רמי לוי", "חברת החשמל", "פלאפון", "בזק", 
    "מכבי שירותי בריאות", "תחנת דלק סונול", "קפה נמרוד"
]

start_date = datetime(2024, 9, 1)
transactions = []

for i in range(100):
    date = start_date + timedelta(days=random.randint(0, 60))
    vendor = random.choice(vendors)
    amount = round(random.uniform(-500, -10), 2)
    
    transactions.append({
        'תאריך': date.strftime('%d/%m/%Y'),
        'תיאור': vendor,
        'סכום': amount,
        'יתרה': 0  # Calculate cumulative
    })

# Write to CSV...
```

---

## Validation Checklist

Before considering sample data complete:

- [ ] CSV parses without errors
- [ ] All Hebrew text displays correctly (RTL)
- [ ] Date format converts properly (DD/MM/YYYY → YYYY-MM-DD)
- [ ] Currency symbols handled (₪ removed, decimal preserved)
- [ ] 15 receipts match 15 transactions
- [ ] Confidence scores are realistic (85-100%)
- [ ] Unmatched transactions display correctly
- [ ] Export includes all matched and unmatched items
- [ ] No orphaned receipts (all have transactions)
- [ ] Manual matching works (can link/unlink pairs)

---

## Cost Estimation for Sample Data

Using real APIs with this sample data:

| Service | Sample Usage | Free Tier | Cost |
|---------|--------------|-----------|------|
| Google Vision | 15 receipts | 1,000/month | ₪0.00 |
| Claude API | 15 extractions | Pay-per-use | ~₪0.75 |
| Supabase | <1MB storage | 500MB | ₪0.00 |
| **Total** | | | **~₪0.75** |

For 100 test cycles: ~₪75 (well within hackathon budget)

---

## Support & Questions

- Check TECH_BRIEF.md for API integration details
- See UI_SPEC.md for display requirements
- Review PRD.md for business rules
- GitHub Issues: https://github.com/danliburkin/DiscountHackathon/issues

**Happy testing! 🚀**