# Frontend Quick Start - 5 Minutes

## Prerequisites

✅ Backend running on http://localhost:8000  
✅ Node.js 18+ installed  
✅ npm or yarn installed

## Step 1: Install Dependencies (2 minutes)

```bash
cd frontend
npm install
```

This will install:
- React 18
- Vite
- TypeScript
- Tailwind CSS
- react-dropzone

## Step 2: Configure (30 seconds)

Create a `.env` file:

```bash
# Copy the example
cp .env.example .env

# Or create manually with:
VITE_API_URL=http://localhost:8000
```

## Step 3: Start Development Server (30 seconds)

```bash
npm run dev
```

You should see:
```
VITE v5.0.8  ready in 500 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

## Step 4: Open Browser (10 seconds)

The browser should auto-open to http://localhost:5173

If not, manually open: http://localhost:5173

## Step 5: Test the App (1 minute)

1. **Verify Connection**
   - You should see "Recon-AI" header
   - Green dot in top-right (backend connected)
   - Step 1 progress indicator highlighted

2. **Upload Sample CSV**
   - Drag `sample_data/transactions_sample.csv` to upload area
   - OR click and select the file
   - Wait for processing (~2 seconds)

3. **Verify Results**
   - ✅ Success message: "67 תנועות זוהו"
   - ✅ Summary shows:
     - Debits: ₪42,538.60
     - Credits: ₪48,817.00
     - Date range: 01/09/2024 - 09/10/2024
   - ✅ Table shows all 67 transactions

## ✅ Success Checklist

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:5173
- [ ] App loads without errors
- [ ] Green connection indicator visible
- [ ] Can upload CSV file
- [ ] Transactions display correctly
- [ ] Hebrew text displays right-aligned

## 🐛 Troubleshooting

### Backend Connection Error

**Problem**: Red dot, "לא ניתן להתחבר לשרת"

**Solution**:
```bash
# In backend folder:
cd ../backend
uvicorn main:app --reload
```

### Port Already in Use

**Problem**: "Port 5173 is already in use"

**Solution**:
```bash
# Kill the process or change port in vite.config.ts
```

### Module Not Found

**Problem**: "Cannot find module..."

**Solution**:
```bash
rm -rf node_modules package-lock.json
npm install
```

### Hebrew Text Not RTL

**Problem**: Text displays left-to-right

**Solution**: Check index.html has `dir="rtl"`

## 🎨 Visual Check

When the app loads correctly, you should see:

```
┌─────────────────────────────────────────┐
│ [R] Recon-AI  התאמת תנועות בנק      🟢 │  ← Header
├─────────────────────────────────────────┤
│  ●────○────○                           │  ← Progress
│  שלב 1  שלב 2  שלב 3                  │
├─────────────────────────────────────────┤
│                                         │
│  העלאת קובץ תנועות בנק                │  ← Title
│                                         │
│  ┌───────────────────────────────────┐ │
│  │       📄                          │ │  ← Upload
│  │  גרור קובץ CSV לכאן או לחץ       │ │     Area
│  │                                   │ │
│  └───────────────────────────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

## 🎯 Key Features to Test

1. **Drag and Drop**
   - Drag CSV file over upload area
   - Area should turn green
   - Release to upload

2. **File Validation**
   - Try uploading .txt file (should reject)
   - Try large file >10MB (should reject)

3. **Responsive Design**
   - Resize browser to 375px width
   - Layout should adapt to mobile

4. **Hebrew RTL**
   - All Hebrew text right-aligned
   - Numbers and amounts formatted correctly
   - Table columns flow right-to-left

## 📱 Mobile Testing

Open Chrome DevTools (F12):
- Click device toolbar icon
- Select "iPhone SE" or "Galaxy S8"
- Verify mobile layout

## 🚀 Next Steps

Once everything works:

1. **Explore the UI**
   - Try different CSV files
   - Check error handling
   - Test responsive design

2. **Code Review**
   - Check `src/components/` for component code
   - Review `src/services/api.ts` for API calls
   - Look at `tailwind.config.js` for styling

3. **Development**
   - Make changes to components
   - Vite hot-reloads automatically
   - Check console for errors

## 💻 Development Workflow

```bash
# Terminal 1: Backend
cd backend
uvicorn main:app --reload

# Terminal 2: Frontend
cd frontend
npm run dev

# Make changes → Auto reload → Test
```

## 📚 Files to Explore

- `src/App.tsx` - Main app with session management
- `src/components/Step1_TransactionUpload.tsx` - Upload flow
- `src/components/FileUpload.tsx` - Drag-and-drop
- `src/components/TransactionTable.tsx` - Hebrew table
- `src/services/api.ts` - Backend API calls
- `src/index.css` - Tailwind + custom styles

## ⚡ Quick Commands

```bash
# Install
npm install

# Run
npm run dev

# Build
npm run build

# Preview build
npm run preview

# Lint
npm run lint
```

---

**Estimated setup time**: 5 minutes  
**Status**: ✅ Frontend ready for Iteration 1  
**Next**: Build Iteration 2 (Document upload) or test thoroughly

**Happy coding!** 🚀


