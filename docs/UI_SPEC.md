\# UI Specification: Recon-AI MVP



\*\*Version:\*\* 1.0  

\*\*Date:\*\* October 8, 2025  

\*\*Design System:\*\* Based on Discount Bank Israel corporate identity  

\*\*Languages:\*\* Hebrew (primary), English (secondary)



---



\## 1. Design System



\### 1.1 Color Palette



```

Primary Brand Color:

\- Green: #018c52 (buttons, links, active states)

\- Green Hover: #016d3f (darker shade for hover)

\- Green Light: #e8f5f0 (backgrounds, alerts)



Neutral Colors:

\- White: #FFFFFF (main background)

\- Light Gray: #F5F5F5 (section backgrounds)

\- Border Gray: #E0E0E0 (dividers, borders)

\- Text Dark: #333333 (primary text)

\- Text Medium: #666666 (secondary text)

\- Text Light: #999999 (hints, disabled)



Status Colors:

\- Success: #018c52 (matches primary)

\- Warning: #FFA726 (medium confidence)

\- Error: #E53935 (parsing errors)

\- Info: #42A5F5 (informational messages)

```



\### 1.2 Typography



```

Primary Font: "Rubik", sans-serif

\- Import from Google Fonts (supports Hebrew + Latin)

\- Weights: 300 (Light), 400 (Regular), 500 (Medium), 700 (Bold)



Font Sizes:

\- Heading 1: 32px / 2rem (bold)

\- Heading 2: 24px / 1.5rem (medium)

\- Heading 3: 20px / 1.25rem (medium)

\- Body Large: 18px / 1.125rem (regular)

\- Body: 16px / 1rem (regular)

\- Small: 14px / 0.875rem (regular)

\- Tiny: 12px / 0.75rem (light)



Line Heights:

\- Headings: 1.2

\- Body: 1.6

\- Small: 1.4

```



\### 1.3 Spacing Scale



```

xs: 4px

sm: 8px

md: 16px

lg: 24px

xl: 32px

2xl: 48px

3xl: 64px

```



\### 1.4 Component Specifications



\#### Button Styles

```css

/\* Primary Button \*/

.btn-primary {

&nbsp; background-color: #018c52;

&nbsp; color: #FFFFFF;

&nbsp; font-family: "Rubik", sans-serif;

&nbsp; font-size: 16px;

&nbsp; font-weight: 500;

&nbsp; padding: 12px 32px;

&nbsp; border-radius: 4px;

&nbsp; border: none;

&nbsp; cursor: pointer;

&nbsp; transition: background-color 0.2s ease;

}



.btn-primary:hover {

&nbsp; background-color: #016d3f;

}



.btn-primary:disabled {

&nbsp; background-color: #E0E0E0;

&nbsp; color: #999999;

&nbsp; cursor: not-allowed;

}



/\* Secondary Button \*/

.btn-secondary {

&nbsp; background-color: #FFFFFF;

&nbsp; color: #018c52;

&nbsp; font-family: "Rubik", sans-serif;

&nbsp; font-size: 16px;

&nbsp; font-weight: 500;

&nbsp; padding: 12px 32px;

&nbsp; border-radius: 4px;

&nbsp; border: 2px solid #018c52;

&nbsp; cursor: pointer;

&nbsp; transition: all 0.2s ease;

}



.btn-secondary:hover {

&nbsp; background-color: #e8f5f0;

}

```



\#### Input Fields

```css

.input-field {

&nbsp; font-family: "Rubik", sans-serif;

&nbsp; font-size: 16px;

&nbsp; padding: 12px 16px;

&nbsp; border: 1px solid #E0E0E0;

&nbsp; border-radius: 4px;

&nbsp; background-color: #FFFFFF;

&nbsp; transition: border-color 0.2s ease;

}



.input-field:focus {

&nbsp; outline: none;

&nbsp; border-color: #018c52;

&nbsp; box-shadow: 0 0 0 3px rgba(1, 140, 82, 0.1);

}



.input-field:disabled {

&nbsp; background-color: #F5F5F5;

&nbsp; color: #999999;

}

```



\#### Cards

```css

.card {

&nbsp; background-color: #FFFFFF;

&nbsp; border: 1px solid #E0E0E0;

&nbsp; border-radius: 8px;

&nbsp; padding: 24px;

&nbsp; box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);

}

```



\#### Tables

```css

.table {

&nbsp; width: 100%;

&nbsp; border-collapse: collapse;

&nbsp; font-family: "Rubik", sans-serif;

}



.table th {

&nbsp; background-color: #F5F5F5;

&nbsp; padding: 12px 16px;

&nbsp; text-align: right; /\* RTL \*/

&nbsp; font-weight: 500;

&nbsp; color: #333333;

&nbsp; border-bottom: 2px solid #E0E0E0;

}



.table td {

&nbsp; padding: 12px 16px;

&nbsp; text-align: right; /\* RTL \*/

&nbsp; border-bottom: 1px solid #E0E0E0;

}



.table tr:hover {

&nbsp; background-color: #F5F5F5;

}

```



---



\## 2. Layout Structure



\### 2.1 Global Layout



```

┌─────────────────────────────────────────────────────┐

│ Header (80px height)                                 │

│ Logo \[Left] | App Name | Language Toggle \[Right]    │

├─────────────────────────────────────────────────────┤

│                                                       │

│ Progress Indicator (Step 1 > Step 2 > Step 3)       │

│                                                       │

├─────────────────────────────────────────────────────┤

│                                                       │

│                                                       │

│           Main Content Area                          │

│           (max-width: 1200px, centered)             │

│                                                       │

│                                                       │

├─────────────────────────────────────────────────────┤

│ Footer (60px height)                                 │

│ Privacy Policy | Terms | Help                        │

└─────────────────────────────────────────────────────┘

```



\### 2.2 Responsive Breakpoints



```

Desktop: ≥1200px

Tablet: 768px - 1199px

Mobile: 375px - 767px



Mobile-first approach:

\- Single column layout on mobile

\- Side-by-side layouts on tablet+

\- Max content width 1200px on desktop

```



---



\## 3. Screen Specifications



\### 3.1 Step 1: Upload Transactions



\#### Desktop View (1200px+)

```

┌───────────────────────────────────────────────────────┐

│  Header                                                │

├───────────────────────────────────────────────────────┤

│  Progress: \[●]────○────○                              │

│            שלב 1   שלב 2   שלב 3                      │

├───────────────────────────────────────────────────────┤

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │  העלאת קובץ תנועות בנק                          │  │

│  │  (Upload Bank Transactions)                      │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │                                                   │  │

│  │   📄  גרור קובץ CSV לכאן או לחץ לבחירה         │  │

│  │                                                   │  │

│  │       (Drag CSV file here or click to select)   │  │

│  │                                                   │  │

│  │   פורמטים נתמכים: .csv, .txt                    │  │

│  │   גודל מקסימלי: 10MB                            │  │

│  │                                                   │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  \[OR separator line]                                   │

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │  העתק והדבק נתוני תנועות                        │  │

│  │  (Copy-paste transaction data)                   │  │

│  │                                                   │  │

│  │  \[Large text area - 10 rows]                    │  │

│  │                                                   │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│                     \[העלה קובץ / Upload]  ←─ Green    │

│                                                         │

└───────────────────────────────────────────────────────┘

```



\#### After Upload Success

```

┌───────────────────────────────────────────────────────┐

│  ✓ הקובץ הועלה בהצלחה - 45 תנועות זוהו                │

│    (File uploaded successfully - 45 transactions)      │

├───────────────────────────────────────────────────────┤

│                                                         │

│  סיכום (Summary):                                      │

│  • סך הכנסות: ₪12,450.00                              │

│  • סך הוצאות: ₪8,320.00                               │

│  • תקופה: 01/09/2024 - 30/09/2024                     │

│                                                         │

├───────────────────────────────────────────────────────┤

│  Table:                                                 │

│  ┌─────┬────────┬──────────────┬─────────┬─────────┐ │

│  │ מס' │ תאריך  │ תיאור        │ סכום    │ יתרה    │ │

│  │ No. │ Date   │ Description  │ Amount  │ Balance │ │

│  ├─────┼────────┼──────────────┼─────────┼─────────┤ │

│  │ 1   │01/09   │ משרד החשמל   │ -450.00 │12500.50 │ │

│  │ 2   │05/09   │ הפקדה        │5000.00  │17500.50 │ │

│  │ ... │        │              │         │         │ │

│  └─────┴────────┴──────────────┴─────────┴─────────┘ │

│                                                         │

│  \[חזור] \[הבא: העלאת מסמכים]  ← Green                 │

│  (Back) (Next: Upload Documents)                       │

└───────────────────────────────────────────────────────┘

```



\#### Mobile View (375px)

```

┌──────────────────────┐

│  Header (compact)    │

├──────────────────────┤

│  ●──○──○            │

│  1  2  3            │

├──────────────────────┤

│                      │

│  העלאת תנועות       │

│                      │

│  ┌────────────────┐ │

│  │   📄           │ │

│  │  גרור או לחץ  │ │

│  │                │ │

│  └────────────────┘ │

│                      │

│  או:                │

│                      │

│  ┌────────────────┐ │

│  │\[Text area]     │ │

│  │                │ │

│  └────────────────┘ │

│                      │

│  \[העלה]  ← Full width│

│                      │

└──────────────────────┘

```



---



\### 3.2 Step 2: Upload \& Extract Documents



\#### Desktop View

```

┌───────────────────────────────────────────────────────┐

│  Header                                                │

├───────────────────────────────────────────────────────┤

│  Progress: ●────\[●]────○                              │

│            שלב 1   שלב 2   שלב 3                      │

├───────────────────────────────────────────────────────┤

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │  העלאת מסמכים (קבלות, חשבוניות)                │  │

│  │  (Upload Documents - Receipts, Invoices)         │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │                                                   │  │

│  │   📎  גרור קבצים לכאן או לחץ לבחירה            │  │

│  │                                                   │  │

│  │   אפשר להעלות מספר קבצים בבת אחת                │  │

│  │                                                   │  │

│  │   פורמטים: PDF, JPG, PNG, DOCX, TXT, HTML       │  │

│  │   גודל מקסימלי לקובץ: 50MB                      │  │

│  │                                                   │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  \[התחל עיבוד / Start Processing]  ← Green            │

│                                                         │

├───────────────────────────────────────────────────────┤

│  קבצים שהועלו (Uploaded Files): 3/100                 │

├───────────────────────────────────────────────────────┤

│                                                         │

│  ┌──────────────────────────────────────────────┐     │

│  │ 📄 receipt\_01.jpg                            │     │

│  │    סטטוס: ⏳ מעבד... (Processing...)        │     │

│  └──────────────────────────────────────────────┘     │

│                                                         │

│  ┌──────────────────────────────────────────────┐     │

│  │ 📄 invoice\_company.pdf                       │     │

│  │    סטטוס: ✓ הושלם (Completed)               │     │

│  │    ספק: מיקרוסופט ישראל                     │     │

│  │    סכום: ₪1,250.00                           │     │

│  │    תאריך: 15/09/2024                         │     │

│  │    ביטחון: ████████░░ 85%  ← Green bar      │     │

│  │    \[ערוך / Edit] \[מחק / Delete]             │     │

│  └──────────────────────────────────────────────┘     │

│                                                         │

│  ┌──────────────────────────────────────────────┐     │

│  │ 📄 receipt\_store.jpg                         │     │

│  │    סטטוס: ⚠ ביטחון נמוך (Low confidence)   │     │

│  │    ספק: לא זוהה (Not detected)              │     │

│  │    סכום: לא זוהה                            │     │

│  │    תאריך: 18/09/2024                         │     │

│  │    ביטחון: ████░░░░░░ 42%  ← Orange bar     │     │

│  │    \[ערוך ידני / Manual Edit] \[מחק]         │     │

│  └──────────────────────────────────────────────┘     │

│                                                         │

│                     \[חזור] \[הבא: התאמות]  ← Green    │

│                     (Back) (Next: Matching)            │

└───────────────────────────────────────────────────────┘

```



\#### Edit Modal (Overlay)

```

┌───────────────────────────────────────────────────────┐

│  ┌─────────────────────────────────────────────────┐  │

│  │                                                   │  │

│  │  ערוך פרטי מסמך (Edit Document Details)         │  │

│  │                                                   │  │

│  │  ┌─────────────────────────────────────────────┐ │  │

│  │  │ שם ספק (Vendor):                            │ │  │

│  │  │ \[\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_]                           │ │  │

│  │  └─────────────────────────────────────────────┘ │  │

│  │                                                   │  │

│  │  ┌─────────────────────────────────────────────┐ │  │

│  │  │ סכום (Amount):                              │ │  │

│  │  │ \[\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_]  ₪                        │ │  │

│  │  └─────────────────────────────────────────────┘ │  │

│  │                                                   │  │

│  │  ┌─────────────────────────────────────────────┐ │  │

│  │  │ תאריך (Date):                               │ │  │

│  │  │ \[DD/MM/YYYY]  📅                            │ │  │

│  │  └─────────────────────────────────────────────┘ │  │

│  │                                                   │  │

│  │  ┌─────────────────────────────────────────────┐ │  │

│  │  │ תיאור (Description):                        │ │  │

│  │  │ \[\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_]           │ │  │

│  │  └─────────────────────────────────────────────┘ │  │

│  │                                                   │  │

│  │             \[ביטול / Cancel] \[שמור / Save]      │  │

│  │                              ↑ Green             │  │

│  └─────────────────────────────────────────────────┘  │

└───────────────────────────────────────────────────────┘

```



---



\### 3.3 Step 3: Matching \& Review



\#### Desktop View

```

┌───────────────────────────────────────────────────────┐

│  Header                                                │

├───────────────────────────────────────────────────────┤

│  Progress: ●────●────\[●]                              │

│            שלב 1   שלב 2   שלב 3                      │

├───────────────────────────────────────────────────────┤

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │  סיכום התאמות (Matching Summary)                │  │

│  │  ────────────────────────────────────             │  │

│  │  ✓ הותאמו: 28/45 (62%)                           │  │

│  │  ⚠ דורש בדיקה: 12/45 (27%)                      │  │

│  │  ✗ לא הותאמו: 5/45 (11%)                         │  │

│  │                                                   │  │

│  │  מסמכים ללא התאמה: 3                            │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

├───────────────────────────────────────────────────────┤

│  Tab Navigation:                                       │

│  \[הכל / All] \[מותאמות / Matched] \[דורש בדיקה]       │

│  \[לא מותאמות / Unmatched]                            │

├───────────────────────────────────────────────────────┤

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │ ✓ התאמה מלאה - ביטחון גבוה (100%)              │  │

│  │ ─────────────────────────────────────────────    │  │

│  │                                                   │  │

│  │ תנועה בנק:                   │ מסמך:            │  │

│  │ תאריך: 05/09/2024            │ receipt\_01.jpg   │  │

│  │ תיאור: מיקרוסופט ישראל       │ ספק: Microsoft   │  │

│  │ סכום: ₪1,250.00 (-)          │ סכום: ₪1,250.00  │  │

│  │                               │ תאריך: 05/09/24 │  │

│  │                                                   │  │

│  │ \[👁 צפה במסמך / View] \[✗ בטל התאמה / Unmatch] │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │ ⚠ התאמה אפשרית - ביטחון בינוני (75%)           │  │

│  │ ─────────────────────────────────────────────    │  │

│  │                                                   │  │

│  │ תנועה בנק:                   │ מסמך:            │  │

│  │ תאריך: 12/09/2024            │ invoice\_xyz.pdf  │  │

│  │ תיאור: חנות ABC              │ ספק: ABC Store   │  │

│  │ סכום: ₪450.00 (-)            │ סכום: ₪450.00    │  │

│  │                               │ תאריך: 08/09/24 │  │

│  │                                                   │  │

│  │ הבדל תאריכים: 4 ימים        │                   │  │

│  │                                                   │  │

│  │ \[✓ אשר / Approve] \[✗ דחה / Reject] \[👁 צפה]   │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│  ─── מסמכים ללא התאמה (Orphaned Documents) ───      │

│                                                         │

│  ┌─────────────────────────────────────────────────┐  │

│  │ 📄 receipt\_unknown.jpg                           │  │

│  │    ספק: חנות XYZ                                │  │

│  │    סכום: ₪320.00                                 │  │

│  │    תאריך: 22/09/2024                             │  │

│  │    \[🔗 קשר לתנועה / Link Manually]              │  │

│  └─────────────────────────────────────────────────┘  │

│                                                         │

│         \[חזור] \[ייצא דוח / Export Report]  ← Green   │

└───────────────────────────────────────────────────────┘

```



\#### Export Options Modal

```

┌───────────────────────────────────────────────────────┐

│  ┌─────────────────────────────────────────────────┐  │

│  │  ייצוא דוח התאמות (Export Reconciliation)       │  │

│  │                                                   │  │

│  │  בחר פורמט (Select format):                     │  │

│  │                                                   │  │

│  │  ○ PDF - דוח מסכם (Summary report)              │  │

│  │  ○ Excel - טבלאות מפורטות (Detailed tables)     │  │

│  │  ○ CSV - נתונים גולמיים (Raw data)              │  │

│  │                                                   │  │

│  │  תוכן הדוח (Report content):                    │  │

│  │  ☑ תנועות מותאמות (Matched transactions)        │  │

│  │  ☑ תנועות לא מותאמות (Unmatched transactions)  │  │

│  │  ☑ מסמכים ללא התאמה (Orphaned documents)       │  │

│  │  ☑ סיכום סטטיסטי (Statistical summary)         │  │

│  │                                                   │  │

│  │         \[ביטול / Cancel] \[ייצא / Export]        │  │

│  │                          ↑ Green                 │  │

│  └─────────────────────────────────────────────────┘  │

└───────────────────────────────────────────────────────┘

```



---



\## 4. Component Library



\### 4.1 Progress Indicator

```

States: completed (●), current (\[●]), pending (○)



Desktop:

●────●────○

שלב 1  שלב 2  שלב 3



Mobile:

●──○──○

1  2  3

```



\### 4.2 File Upload Component

```

Default state: Dashed border (#E0E0E0)

Hover state: Solid border (#018c52)

Drag-over state: Light green background (#e8f5f0)

Error state: Red border (#E53935)

```



\### 4.3 Confidence Badge

```

High (≥80%):   ████████░░ 85%  (Green #018c52)

Medium (50-79%): ████░░░░░░ 65%  (Orange #FFA726)

Low (<50%):      ██░░░░░░░░ 35%  (Red #E53935)

```



\### 4.4 Status Icons

```

✓ Success (Green #018c52)

⚠ Warning (Orange #FFA726)

✗ Error (Red #E53935)

⏳ Processing (Blue #42A5F5)

```



---



\## 5. RTL (Right-to-Left) Specifications



\### 5.1 Text Direction

\- `dir="rtl"` on `<html>` tag

\- All text aligned right by default

\- Numbers display left-to-right within RTL text

\- Currency symbol (₪) appears after number: "1,250.00 ₪"



\### 5.2 Layout Mirroring

\- Navigation flows right-to-left

\- Icons on right side of buttons (Hebrew) or left (English)

\- Table columns: rightmost = first column

\- Form labels: right-aligned above inputs



\### 5.3 Bidirectional Text (Bidi)

\- English terms in parentheses remain LTR

\- URLs and emails remain LTR

\- File names remain LTR

\- Mixed content uses Unicode bidi controls



---



\## 6. Interaction Patterns



\### 6.1 File Upload

1\. User clicks upload area OR drags file

2\. Show loading spinner during upload

3\. Display success message with file name

4\. Auto-start processing (Step 2)

5\. Show processing progress per file



\### 6.2 Document Editing

1\. User clicks "ערוך" (Edit) button

2\. Modal opens with pre-filled fields

3\. User edits, clicks "שמור" (Save)

4\. Modal closes, confidence recalculated

5\. Match re-evaluated automatically



\### 6.3 Manual Matching

1\. User clicks "קשר לתנועה" on orphaned document

2\. Transaction list appears (filtered by date/amount)

3\. User selects transaction

4\. System creates match with 100% confidence

5\. Both items move to "Matched" tab



\### 6.4 Export Flow

1\. User clicks "ייצא דוח"

2\. Modal shows format options

3\. User selects format and content

4\. Click "ייצא" triggers download

5\. File downloads with timestamp name



---



\## 7. Error States



\### 7.1 Upload Errors

```

┌─────────────────────────────────────────┐

│ ✗ שגיאה בהעלאת הקובץ                   │

│   (Error uploading file)                 │

│                                          │

│ הקובץ גדול מדי (מקסימום 10MB)           │

│ (File too large - max 10MB)             │

│                                          │

│ \[נסה שוב / Try Again]                   │

└─────────────────────────────────────────┘

```



\### 7.2 Processing Errors

```

┌─────────────────────────────────────────┐

│ ⚠ לא ניתן לעבד את המסמך                │

│   (Could not process document)           │

│                                          │

│ הקובץ לא קריא או פגום                   │

│ (File unreadable or corrupted)          │

│                                          │

│ \[העלה מחדש / Re-upload] \[דלג / Skip]   │

└─────────────────────────────────────────┘

```



\### 7.3 Empty States

```

┌─────────────────────────────────────────┐

│         🗂                               │

│   לא נמצאו תנועות                       │

│   (No transactions found)                │

│                                          │

│   נא להעלות קובץ CSV עם תנועות בנק     │

│   (Please upload CSV with transactions) │

└─────────────────────────────────────────┘

```



---



\## 8. Accessibility (A11y)



\### 8.1 Keyboard Navigation

\- Tab order: top-to-bottom, right-to-left

\- Enter key submits forms

\- Esc key closes modals

\- Space toggles checkboxes

\- Arrow keys navigate tables



\### 8.2 Screen Readers

\- `alt` text on all images

\- `aria-label` on icon buttons

\- `role="status"` on dynamic updates

\- Hebrew and English labels



\### 8.3 Color Contrast

\- Text on white: min 4.5:1 ratio

\- Buttons: min 3:1 ratio

\- Links: underlined or 3:1 ratio

\- Status colors pass WCAG AA



---



\## 9. Loading States



\### 9.1 File Processing

```

⏳ מעבד את הקובץ... (Processing file...)

\[████████░░░░░░░░░░] 45%

```



\### 9.2 Skeleton Screens

\- Show gray placeholders during load

\- Animated shimmer effect (optional)

\- Maintain layout dimensions



---



\## 10. Mobile Optimizations



\### 10.1 Touch Targets

\- Minimum 44x44px for buttons

\- Spacing: 8px between interactive elements

\- No hover states (use :active)



\### 10.2 Mobile Gestures

\- Swipe left/right to navigate tabs

\- Pull-to-refresh on transaction list

\- Pinch-to-zoom on document previews



\### 10.3 Responsive Tables

\- Horizontal scroll on mobile

\- Sticky first column (transaction description)

\- Collapsible rows for details



---



\## 11. Developer Handoff Notes



\### 11.1 Font Loading

```html

<link rel="preconnect" href="https://fonts.googleapis.com">

<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@300;400;500;700\&display=swap" rel="stylesheet">

```



\### 11.2 RTL Setup

```html

<html dir="rtl" lang="he">

```



\### 11.3 Color CSS Variables

```css

:root {

&nbsp; --color-primary: #018c52;

&nbsp; --color-primary-hover: #016d3f;

&nbsp; --color-primary-light: #e8f5f0;

&nbsp; --color-text-dark: #333333;

&nbsp; --color-text-medium: #666666;

&nbsp; --color-text-light: #999999;

&nbsp; --color-border: #E0E0E0;

&nbsp; --color-background: #FFFFFF;

&nbsp; --color-background-light: #F5F5F5;

&nbsp; --color-success: #018c52;

&nbsp; --color-warning: #FFA726;

&nbsp; --color-error: #E53935;

&nbsp; --color-info: #42A5F5;

}

```



---



\## 12. Sample Data for Testing



\### 12.1 transactions\_sample.csv

```csv

תאריך,תיאור,סכום,יתרה

01/09/2024,משרד החשמל,-450.00,12500.50

05/09/2024,מיקרוסופט ישראל,-1250.00,11250.50

08/09/2024,הפקדה,5000.00,16250.50

12/09/2024,חנות ABC,-450.00,15800.50

15/09/2024,משכורת,12000.00,27800.50

```



\### 12.2 Mock Receipt Content

```

Receipt #12345

Microsoft Israel

Date: 05/09/2024

Amount: ₪1,250.00

Software License

```



---



\## Acceptance Criteria Checklist



\### Visual Design

\- \[ ] Rubik font loads correctly with Hebrew support

\- \[ ] All buttons use #018c52 green color

\- \[ ] RTL layout mirrors correctly

\- \[ ] Mobile responsive at 375px width

\- \[ ] Tables display with right-aligned headers



\### Functionality

\- \[ ] File upload accepts CSV, PDF, JPG, PNG, DOCX, TXT

\- \[ ] Confidence scores display with color-coded bars

\- \[ ] Manual editing modal works on all fields

\- \[ ] Matched pairs show side-by-side comparison

\- \[ ] Export generates PDF or Excel file



\### Accessibility

\- \[ ] Keyboard navigation works throughout

\- \[ ] Screen reader announces status updates

\- \[ ] Color contrast passes WCAG AA

\- \[ ] Touch targets minimum 44x44px on mobile



---



\*\*Ready for:\*\* Development team to implement using React + Tailwind CSS (or styled-components) with RTL configuration.

