markdown# Sample Data Guide for Recon-AI



\## Overview



This directory contains sample data files for testing and development of the Recon-AI reconciliation system.



---



\## Files Included



\### 1. transactions\_sample.csv

\*\*Description:\*\* 65 realistic Israeli bank transactions covering September-October 2024



\*\*Format:\*\*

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





2\. sample\_receipts\_data.json

Description: 15 mock receipts with OCR text and expected extraction results

Structure:

json{

&nbsp; "receipts": \[

&nbsp;   {

&nbsp;     "filename": "receipt\_001\_electricity.pdf",

&nbsp;     "file\_type": "pdf",

&nbsp;     "ocr\_text": "Simulated OCR output...",

&nbsp;     "expected\_extraction": {

&nbsp;       "vendor": "חברת החשמל",

&nbsp;       "amount": 450.50,

&nbsp;       "currency": "ILS",

&nbsp;       "date": "01/09/2024",

&nbsp;       "description": "...",

&nbsp;       "document\_type": "invoice",

&nbsp;       "confidence": 95

&nbsp;     }

&nbsp;   }

&nbsp; ]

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



Use ocr\_text as simulated OCR output

Send to LLM for extraction testing

Compare LLM output with expected\_extraction

Validate matching algorithm without API calls





Matching Pairs

The following receipts should match transactions in the CSV:

ReceiptTransaction DescriptionAmountDate Matchreceipt\_001\_electricity.pdfחברת החשמל₪450.5001/09/2024receipt\_002\_microsoft.pdfמיקרוסופט ישראל₪1,250.0002/09/2024receipt\_003\_supermarket.jpgסופר יוחננוף₪287.9001/09/2024receipt\_004\_gas\_station.jpgתחנת דלק פז₪320.0002/09/2024receipt\_005\_restaurant.jpgמסעדת אושי בוקס₪165.0003/09/2024receipt\_006\_telecom.pdfפלאפון 018₪149.9006/09/2024receipt\_007\_insurance.pdfביטוח הכשרת הישוב₪890.0007/09/2024receipt\_008\_amazon.pdfאמזון - רכישה מקוונת₪287.5008/09/2024receipt\_009\_ikea.jpgאיקאה ראשון לציון₪856.0015/09/2024receipt\_010\_taxi.jpgגט טקסי₪78.0018/09/2024receipt\_011\_pharmacy.jpgמכבי פארם₪156.7007/10/2024receipt\_012\_netflix.pdfנטפליקס₪54.9006/09/2024receipt\_013\_cafe.jpgקפה ארומה תל אביב₪38.0008/09/2024receipt\_014\_fitness.pdfסטודיו לייף פיטנס₪299.0010/09/2024receipt\_015\_parking.jpgחניון עזריאלי₪25.0020/09/2024

Expected Matching Results:



15/65 transactions should match receipts (23%)

50 unmatched transactions (normal for real-world scenarios)

0 orphaned receipts (all receipts have corresponding transactions)





Testing Workflow

Phase 1: CSV Upload Testing

1\. Upload transactions\_sample.csv

2\. Verify 65 rows parsed

3\. Check Hebrew text displays correctly (RTL)

4\. Verify totals:

&nbsp;  - Total debits: ₪-42,538.60

&nbsp;  - Total credits: ₪48,817.00

5\. Check date parsing (DD/MM/YYYY format)

6\. Validate currency symbols (₪) stripped correctly

Phase 2: Document Processing Testing (Without Real Images)

1\. Load sample\_receipts\_data.json

2\. For each receipt:

&nbsp;  a. Simulate OCR by using "ocr\_text" field

&nbsp;  b. Send to LLM extraction

&nbsp;  c. Compare result with "expected\_extraction"

&nbsp;  d. Calculate accuracy: 

&nbsp;     - Field match rate

&nbsp;     - Confidence score validation

3\. Test error handling:

&nbsp;  - Add malformed receipt data

&nbsp;  - Test missing fields

&nbsp;  - Validate confidence thresholds

Phase 3: Matching Algorithm Testing

1\. Run matching with tolerance\_days=14

2\. Expected results:

&nbsp;  - 15 high-confidence matches (100%)

&nbsp;  - 0 medium-confidence matches

&nbsp;  - 50 unmatched transactions

&nbsp;  - 0 orphaned receipts

3\. Test edge cases:

&nbsp;  - Same amount, different dates

&nbsp;  - Same vendor, different amounts

&nbsp;  - Date exactly 14 days apart

4\. Validate confidence scoring:

&nbsp;  - Exact match: 100%

&nbsp;  - Fuzzy vendor match: 80-90%

Phase 4: UI Testing

1\. Upload CSV, verify table displays

2\. Upload receipts, verify extraction display

3\. View matching results:

&nbsp;  - Green badges for 100% confidence

&nbsp;  - All 15 receipts matched

&nbsp;  - 50 transactions in "Unmatched" tab

4\. Test manual matching:

&nbsp;  - Unmatch a pair

&nbsp;  - Re-match manually

5\. Export report (PDF/Excel)



Validation Checklist

Before considering sample data complete:



&nbsp;CSV parses without errors

&nbsp;All Hebrew text displays correctly (RTL)

&nbsp;Date format converts properly (DD/MM/YYYY → YYYY-MM-DD)

&nbsp;Currency symbols handled (₪ removed, decimal preserved)

&nbsp;15 receipts match 15 transactions

&nbsp;Confidence scores are realistic (85-100%)

&nbsp;Unmatched transactions display correctly

&nbsp;Export includes all matched and unmatched items

&nbsp;No orphaned receipts (all have transactions)

&nbsp;Manual matching works (can link/unlink pairs)





Cost Estimation for Sample Data

Using real APIs with this sample data:

ServiceSample UsageFree TierCostGoogle Vision15 receipts1,000/month₪0.00Google Gemini15 extractions1,500/day₪0.00Supabase<1MB storage500MB₪0.00Total₪0.00

For 100 test cycles: Still ₪0.00 (well within free tier limits)



Support \& Questions



Check TECH\_BRIEF.md for API integration details

See UI\_SPEC.md for display requirements

Review PRD.md for business rules

GitHub Issues: https://github.com/danliburkin/DiscountHackathon/issues



Happy testing! 🚀

