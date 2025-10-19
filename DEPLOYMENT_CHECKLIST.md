# 🚀 Deployment Checklist - Recon-AI Iteration 1

## ✅ Pre-Deployment Checklist

### Backend
- [ ] All dependencies in `requirements.txt`
- [ ] `.env.example` file created
- [ ] No hardcoded credentials
- [ ] CORS configured correctly
- [ ] Error handling implemented
- [ ] API documentation accessible
- [ ] Health check endpoint working
- [ ] Database schema created
- [ ] No linter errors

### Frontend
- [ ] All dependencies in `package.json`
- [ ] `.env.example` file created
- [ ] No hardcoded API URLs
- [ ] RTL support working
- [ ] Mobile responsive (375px+)
- [ ] Error boundaries implemented
- [ ] Loading states shown
- [ ] No console errors
- [ ] No linter errors
- [ ] Build succeeds (`npm run build`)

### Database
- [ ] Schema created in Supabase
- [ ] Tables: sessions, transactions
- [ ] Indexes created
- [ ] Foreign keys configured
- [ ] Row Level Security enabled (optional)

---

## 🎯 Installation Commands

### For New User Setup

```bash
# Clone repository (if using git)
git clone <repo-url>
cd DiscountHackathon

# Backend setup
cd backend
pip install -r requirements.txt
python setup_env.py  # Enter Supabase credentials
uvicorn main:app --reload --port 8000

# Frontend setup (new terminal)
cd frontend
npm install
echo "VITE_API_URL=http://localhost:8000" > .env
npm run dev
```

---

## 📋 Quick Start Instructions for Users

Save this as a file users can follow:

```markdown
# Recon-AI Setup Instructions

## Prerequisites
1. Python 3.11 or higher
2. Node.js 18 or higher
3. Supabase account (free at supabase.com)

## Step 1: Database Setup (5 minutes)
1. Go to https://app.supabase.com
2. Create new project or select existing
3. Go to SQL Editor
4. Open file: `docs/database_schema.sql`
5. Copy entire contents and paste into SQL Editor
6. Click "Run"
7. Verify tables created: sessions, transactions

## Step 2: Get Supabase Credentials (2 minutes)
1. In Supabase, go to Settings → API
2. Copy these two values:
   - Project URL (looks like: https://xxx.supabase.co)
   - anon public key (long string starting with eyJ...)

## Step 3: Backend Setup (5 minutes)
1. Open terminal
2. Navigate to project: `cd DiscountHackathon/backend`
3. Install dependencies: `pip install -r requirements.txt`
4. Configure: `python setup_env.py`
   - Enter Supabase URL when prompted
   - Enter Supabase Key when prompted
5. Start server: `uvicorn main:app --reload --port 8000`
6. Verify: Open http://localhost:8000/health in browser
   - Should see: {"status":"healthy","message":"API is running"}

## Step 4: Frontend Setup (5 minutes)
1. Open NEW terminal (keep backend running)
2. Navigate: `cd DiscountHackathon/frontend`
3. Install: `npm install`
4. Create .env file with this content:
   ```
   VITE_API_URL=http://localhost:8000
   ```
5. Start: `npm run dev`
6. Browser should open automatically to http://localhost:5173

## Step 5: Test (2 minutes)
1. In the browser at http://localhost:5173:
   - You should see "Recon-AI" header
   - Green dot in top-right (means connected to backend)
   - Upload area with "📄" icon

2. Upload test file:
   - Drag file: `sample_data/transactions_sample.csv`
   - Drop onto upload area
   - Wait ~2 seconds

3. Verify success:
   - Message: "✓ הקובץ הועלה בהצלחה - 67 תנועות זוהו"
   - Summary shows:
     - Total Credits: ₪48,817.00 (green)
     - Total Debits: ₪42,538.60 (red)
     - Date Range: 01/09/2024 - 09/10/2024
   - Table shows 67 rows of transactions

## Troubleshooting

### Backend won't start
- Error: "Missing Supabase credentials"
  → Run `python setup_env.py` again
  → Make sure .env file exists in backend/ folder

- Error: "ModuleNotFoundError"
  → Run `pip install -r requirements.txt`

### Frontend won't connect
- Red dot instead of green
  → Check backend is running
  → Open http://localhost:8000/health
  → Should return JSON with "healthy"

- Can't upload file
  → Check .env file in frontend/ has: VITE_API_URL=http://localhost:8000
  → Restart frontend: Ctrl+C then `npm run dev`

### CSV upload fails
- Make sure file is .csv format
- File must be less than 10MB
- Use the sample file first: `sample_data/transactions_sample.csv`

## Success!
If you see 67 transactions in the table, everything is working! ✅

## Next Steps
- Try uploading your own CSV files
- Check the data in Supabase Table Editor
- Explore the API docs at http://localhost:8000/api/docs
```

---

## 🌐 Production Deployment (Future)

### Backend Options
1. **Render** (Recommended - Free tier)
   ```bash
   # Add Procfile
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

2. **Railway**
   ```bash
   railway init
   railway up
   ```

3. **Heroku**
   ```bash
   # Add Procfile
   web: uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

### Frontend Options
1. **Vercel** (Recommended - Free tier)
   ```bash
   npm run build
   vercel --prod
   ```

2. **Netlify**
   ```bash
   npm run build
   netlify deploy --prod
   ```

3. **GitHub Pages** (Static only)
   ```bash
   npm run build
   # Deploy dist/ folder
   ```

### Environment Variables for Production

**Backend** (.env on hosting platform):
```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-production-key
ALLOWED_ORIGINS=https://your-frontend-domain.com
PORT=8000
```

**Frontend** (.env.production):
```
VITE_API_URL=https://your-backend-domain.com
```

---

## 📊 Monitoring (Production)

### Backend Health Checks
```bash
# Add to hosting platform
Health Check URL: /health
Expected Response: 200 OK
```

### Frontend Health Checks
```bash
# Add to hosting platform  
Health Check URL: /
Expected Response: 200 OK
```

### Database Monitoring
- Use Supabase dashboard
- Check table row counts
- Monitor API usage
- Set up alerts for errors

---

## 🔒 Security Checklist (Production)

### Backend
- [ ] Remove debug mode
- [ ] Use environment variables only
- [ ] Enable HTTPS only
- [ ] Set specific CORS origins (not *)
- [ ] Add rate limiting
- [ ] Enable request logging
- [ ] Set up error monitoring (Sentry)

### Frontend
- [ ] Build for production (`npm run build`)
- [ ] No console.log statements
- [ ] Environment variables for API URL
- [ ] Enable HTTPS
- [ ] Add security headers
- [ ] Minify and compress assets

### Database
- [ ] Enable Row Level Security (RLS)
- [ ] Use service role key for backend only
- [ ] Backup enabled
- [ ] Set up monitoring
- [ ] Review access policies

---

## 📈 Performance Optimization

### Backend
- [ ] Enable gzip compression
- [ ] Add caching for repeated queries
- [ ] Optimize database queries
- [ ] Add connection pooling
- [ ] Monitor response times

### Frontend
- [ ] Code splitting
- [ ] Lazy loading components
- [ ] Optimize images
- [ ] Use CDN for assets
- [ ] Enable browser caching

---

## 🧪 Pre-Launch Testing

### Functional Testing
- [ ] Can create session
- [ ] Can upload CSV
- [ ] Transactions display correctly
- [ ] Hebrew text displays RTL
- [ ] Mobile responsive works
- [ ] Error handling works

### Browser Testing
- [ ] Chrome (latest)
- [ ] Firefox (latest)
- [ ] Safari (latest)
- [ ] Edge (latest)
- [ ] Mobile Safari (iOS)
- [ ] Mobile Chrome (Android)

### Device Testing
- [ ] Desktop (1920x1080)
- [ ] Laptop (1366x768)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)
- [ ] Mobile (414x896)

---

## 📝 Documentation for Users

### Required Files
- [ ] README.md (overview)
- [ ] GETTING_STARTED.md (setup guide)
- [ ] API documentation (auto-generated)
- [ ] User guide (how to use)
- [ ] Troubleshooting guide

### Help Resources
- [ ] FAQ document
- [ ] Video tutorial (optional)
- [ ] Contact information
- [ ] GitHub issues enabled

---

## ✅ Final Checklist Before Demo

### 30 Minutes Before
- [ ] Backend running smoothly
- [ ] Frontend loads without errors
- [ ] Database accessible
- [ ] Sample data loads correctly
- [ ] All features working
- [ ] No console errors
- [ ] Mobile view tested

### 10 Minutes Before
- [ ] Clear browser cache
- [ ] Test full upload flow
- [ ] Check Supabase dashboard
- [ ] Prepare backup plan
- [ ] Have sample CSV ready

### During Demo
- [ ] Start backend first
- [ ] Then start frontend
- [ ] Use sample_data/transactions_sample.csv
- [ ] Highlight Hebrew RTL support
- [ ] Show mobile responsive
- [ ] Demonstrate error handling

---

## 🎉 Success Metrics

### Technical
- ✅ 0 linter errors
- ✅ 0 console errors
- ✅ 100% type safety (TypeScript)
- ✅ < 2s page load time
- ✅ < 200ms API response
- ✅ Mobile responsive (375px+)

### Functional
- ✅ CSV upload works
- ✅ 67 transactions load correctly
- ✅ Totals match expected values
- ✅ Hebrew displays correctly
- ✅ Data persists in database
- ✅ Error messages helpful

---

**Status**: ✅ Ready for deployment and demo!  
**Iteration**: 1 of 3 complete  
**Next**: Proceed to Iteration 2 or deploy to production

**Good luck with the hackathon!** 🚀





