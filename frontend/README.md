# Recon-AI Frontend

React + Vite + TypeScript frontend for the Recon-AI bank transaction reconciliation system with Hebrew RTL support.

## Features

- ✅ React 18 + TypeScript
- ✅ Vite for fast development
- ✅ Tailwind CSS with RTL support
- ✅ Rubik font with Hebrew support
- ✅ Drag-and-drop file upload
- ✅ Transaction table with Hebrew text
- ✅ Mobile responsive (min 375px)
- ✅ 3-step progress indicator
- ✅ API integration with backend

## Prerequisites

- Node.js 18+ or npm 9+
- Backend running on http://localhost:8000

## Quick Start

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment

Create a `.env` file (or copy from `.env.example`):

```bash
VITE_API_URL=http://localhost:8000
```

### 3. Start Development Server

```bash
npm run dev
```

The app will open at http://localhost:5173

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── FileUpload.tsx           # Drag-and-drop file upload
│   │   ├── TransactionTable.tsx     # Hebrew RTL transaction table
│   │   ├── ProgressIndicator.tsx    # 3-step progress bar
│   │   └── Step1_TransactionUpload.tsx  # Step 1 main component
│   ├── services/
│   │   └── api.ts                   # Backend API calls
│   ├── types/
│   │   └── index.ts                 # TypeScript types
│   ├── App.tsx                      # Main app component
│   ├── main.tsx                     # Entry point
│   └── index.css                    # Global styles + Tailwind
├── index.html                       # HTML template (RTL)
├── package.json
├── tailwind.config.js               # Tailwind + custom colors
└── vite.config.ts                   # Vite configuration
```

## Design System

### Colors (from UI_SPEC.md)

- **Primary**: `#018c52` (green)
- **Primary Hover**: `#016d3f`
- **Primary Light**: `#e8f5f0`
- **Text Dark**: `#333333`
- **Text Medium**: `#666666`
- **Text Light**: `#999999`
- **Success**: `#018c52`
- **Warning**: `#FFA726`
- **Error**: `#E53935`

### Typography

- **Font**: Rubik (Google Fonts)
- **Weights**: 300, 400, 500, 700
- **RTL Support**: Full Hebrew support

### Components

#### FileUpload
- Drag-and-drop support
- File type validation (CSV only)
- File size validation (10MB max)
- Visual feedback for drag state

#### TransactionTable
- Right-aligned Hebrew text
- Color-coded amounts (red=debit, green=credit)
- Mobile responsive
- Hover effects

#### ProgressIndicator
- 3 steps: Upload Transactions → Upload Documents → Matching
- Visual states: completed, active, pending
- Desktop and mobile views

## API Integration

The frontend connects to the backend API:

```typescript
// Create session
const session = await createSession();

// Upload CSV
const result = await uploadTransactions(sessionId, file);

// Get transactions
const { transactions } = await getTransactions(sessionId);
```

## Development Commands

```bash
# Install dependencies
npm install

# Start dev server (with hot reload)
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint
npm run lint
```

## Step 1: Transaction Upload

### Features Implemented

1. **File Upload**
   - Drag-and-drop CSV file
   - Click to browse
   - File validation (type, size)
   - Loading state

2. **Transaction Display**
   - Parse CSV response
   - Display in RTL table
   - Show summary statistics:
     - Total debits (red)
     - Total credits (green)
     - Date range
   - Transaction count

3. **User Flow**
   - Upload CSV → Process → Show results → Navigate to Step 2

## Responsive Design

### Breakpoints

- **Mobile**: 375px - 767px (single column)
- **Tablet**: 768px - 1199px
- **Desktop**: 1200px+ (max width 1200px)

### Mobile Optimizations

- Single column layout
- Full-width buttons
- Compact progress indicator
- Horizontal scroll for table

## Hebrew RTL Support

```html
<html lang="he" dir="rtl">
```

- All text right-aligned
- Layout flows right-to-left
- Numbers display correctly
- Currency symbol (₪) after amount

## Testing

### Manual Testing

1. **Backend Health Check**
   - App checks backend on load
   - Shows error if backend offline

2. **Session Creation**
   - Auto-creates session on app load
   - Displays session ID in header

3. **File Upload**
   - Upload `sample_data/transactions_sample.csv`
   - Should show 67 transactions
   - Verify summary: -42,538.60 debits, +48,817.00 credits

4. **Error Handling**
   - Try uploading non-CSV file (should reject)
   - Try file >10MB (should reject)
   - Backend offline (should show error screen)

## Environment Variables

```bash
# .env file
VITE_API_URL=http://localhost:8000
```

Change the API URL if backend runs on different port.

## Building for Production

```bash
# Build
npm run build

# Preview
npm run preview
```

Outputs to `dist/` folder.

## Troubleshooting

### "Cannot connect to backend"
- Make sure backend is running: `uvicorn main:app --reload`
- Check backend is on http://localhost:8000
- Verify `.env` has correct `VITE_API_URL`

### "Module not found" errors
```bash
npm install
```

### Port 5173 already in use
```bash
# Edit vite.config.ts and change port
server: {
  port: 3000
}
```

### RTL not working
- Check `<html dir="rtl">` in index.html
- Verify Tailwind CSS is loaded

## Next Steps (Iteration 2)

- [ ] Step 2: Document upload component
- [ ] Image preview
- [ ] OCR results display
- [ ] LLM extraction display

## Next Steps (Iteration 3)

- [ ] Step 3: Matching interface
- [ ] Confidence scores
- [ ] Manual matching
- [ ] Export to PDF

## License

MIT License - Hackathon Project


