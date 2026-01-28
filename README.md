# 🚀 Landing Page Audit Bot v2

An AI-powered landing page auditor combining FastAPI backend with Playwright automation and GPT-4 Vision analysis, paired with a premium Next.js 15 frontend dashboard.

## 📋 Project Structure

```
lp-audit-bot/
├── bot-api/                 # FastAPI backend
│   ├── main.py             # FastAPI app entry point
│   ├── services/           # Service layer
│   │   ├── screenshot_service.py     # Playwright integration
│   │   ├── openai_service.py         # OpenAI Vision API
│   │   └── audit_service.py          # Orchestration
│   ├── uploads/            # Screenshot storage
│   ├── requirements.txt     # Python dependencies
│   └── .env.example        # Environment template
│
└── bot-ui/                 # Next.js 15 frontend
    ├── src/
    │   ├── app/           # App router (Next.js 15)
    │   ├── components/    # React components
    │   ├── lib/          # Utilities & API client
    │   └── hooks/        # Custom React hooks
    ├── public/           # Static assets
    ├── package.json      # Node dependencies
    └── tsconfig.json     # TypeScript config
```

## ⚙️ Backend Setup (FastAPI)

### Prerequisites
- Python 3.12
- pip

### Installation

1. **Navigate to backend directory:**
   ```bash
   cd bot-api
   ```

2. **Create virtual environment:**
   ```bash
   py -3.12 -m venv .env
   # On Windows:
   .env\Scripts\activate
   # On macOS/Linux:
   source .env/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers:**
   ```bash
   playwright install chromium
   ```

5. **Configure environment:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=sk_your_key_here
   FASTAPI_ENV=development
   LOG_LEVEL=INFO
   ```

6. **Run backend:**
   ```bash
   python main.py
   # or
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

The API will be available at `http://localhost:8000`

**API Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### API Endpoints

#### Health Check
```
GET /health
```

#### Audit Endpoint
```
POST /audit
Content-Type: application/json

{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "score": 85,
  "summary": "Overall assessment...",
  "critical_fixes": [
    {
      "issue": "Missing H1 tag",
      "priority": "High",
      "suggestion": "Add a primary H1 header..."
    }
  ],
  "recommendations": [
    {
      "category": "Code Efficiency",
      "advice": "Implement lazy loading...",
      "code_snippet": "..."
    }
  ],
  "metrics": {
    "lcp": 2500,
    "fcp": 1800,
    "ttfb": 600,
    "load_time": 3500
  },
  "screenshot_base64": "...",
  "page_info": {
    "title": "...",
    "meta_description": "...",
    "h1_headers": [...],
    "h2_headers": [...],
    "h3_headers": [...]
  },
  "total_estimated_monthly_loss": 5200,
  "total_potential_monthly_gain": 3100,
  "audit_timestamp": "2024-01-28T..."
}
```

**Business Impact Fields:** Each critical fix and recommendation now includes financial impact estimates for strategic decision-making. See [BUSINESS_IMPACT_GUIDE.md](BUSINESS_IMPACT_GUIDE.md) for details.

## 🎨 Frontend Setup (Next.js)

### Prerequisites
- Node.js 18+
- npm or yarn

### Installation

1. **Navigate to frontend directory:**
   ```bash
   cd bot-ui
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment:**
   ```bash
   cp .env.local.example .env.local
   ```
   The default `NEXT_PUBLIC_API_URL=http://localhost:8000` should work for local development.

4. **Run development server:**
   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:3000`

### Available Commands

```bash
# Development
npm run dev

# Production build
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

## 🎯 Features

### Backend Features
✅ **Screenshot Capture**
- Full-page screenshots using Playwright
- Base64 encoding for API transmission
- Automatic storage in `/uploads` folder

✅ **Page Analysis**
- Extract page title, meta descriptions
- Parse H1-H3 headers
- Capture Core Web Vitals (LCP, FCP, CLS, FID, TTFB)

✅ **AI-Powered Insights**
- GPT-4 Vision analysis of screenshots
- Design hierarchy evaluation
- Technical SEO audit
- Code efficiency recommendations
- UX/Conversion optimization suggestions

✅ **Business Impact Analysis** 🆕
- Financial loss calculation for each issue
- ROI projection for recommendations
- Industry-based conversion benchmarks
- Monthly & annual revenue impact estimates
- Executive summary with actionable priorities

✅ **Structured Response**
- Numeric audit score (0-100)
- Priority-categorized critical fixes
- Actionable recommendations with code snippets
- Performance metrics with visual indicators
- Business impact per issue and recommendation

### Frontend Features
✅ **Premium Fintech Design**
- Dark mode with custom color palette
- Gradient accents (Blue, Cyan, Purple)
- Smooth animations (Framer Motion)
- Responsive grid layouts

✅ **Interactive Dashboard**
- Real-time audit progress
- Visual score indicator (circular progress)
- Priority-based fix categorization
- Expandable recommendation cards
- Business impact cards showing financial metrics
- Executive summary with total opportunity

✅ **State Management**
- React Query for async operations
- Optimistic UI updates
- Error handling and user feedback

## 🔄 Workflow

1. **User enters URL** in the Next.js form
2. **Frontend sends request** to FastAPI backend
3. **Backend orchestrates:**
   - Playwright captures screenshot
   - Extracts page metadata
   - Collects performance metrics
4. **OpenAI Vision analyzes** screenshot + page info
5. **Results returned** with structured JSON
6. **Frontend displays:**
   - Audit score in animated circle
   - Critical fixes in priority grid
   - Recommendations with code snippets
   - Performance metrics
   - Original screenshot

## 🛠️ Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Playwright** - Browser automation (headless Chromium)
- **OpenAI Python SDK** - GPT-4 Vision integration
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type-safe development
- **React Query (TanStack)** - Server state management
- **Tailwind CSS** - Utility-first styling
- **Framer Motion** - Animation library
- **Axios** - HTTP client

## 📝 Environment Variables

### Backend (.env)
```env
OPENAI_API_KEY=sk_your_api_key
FASTAPI_ENV=development
LOG_LEVEL=INFO
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🚨 Troubleshooting

### Backend Issues

**"ModuleNotFoundError: No module named 'playwright'"**
```bash
pip install -r requirements.txt
playwright install chromium
```

**"OPENAI_API_KEY not set"**
- Ensure `.env` file exists with valid API key
- Restart the FastAPI server after setting environment variables

**Playwright timeout errors**
- Increase timeout in `screenshot_service.py` (currently 30000ms)
- Check internet connection
- Ensure target URL is accessible

### Frontend Issues

**"Cannot find module '@/components...'"**
```bash
# Clear Next.js cache and rebuild
rm -rf .next
npm run dev
```

**API connection errors**
- Verify backend is running on http://localhost:8000
- Check CORS settings in `main.py` allow frontend origin
- Confirm `NEXT_PUBLIC_API_URL` is correct in `.env.local`

**Slow performance on screenshots**
- Consider reducing `viewport` size in `screenshot_service.py`
- Implement image compression before transmission

## 📈 Scaling Considerations

- **Screenshot storage**: Consider cloud storage (S3, GCS) instead of local `/uploads`
- **Queue system**: Implement Celery for long-running tasks
- **Caching**: Add Redis for result caching
- **Rate limiting**: Implement per-user/IP rate limits
- **Database**: Add PostgreSQL for audit history

## 📄 License

MIT License - Feel free to use for personal and commercial projects.

## 🤝 Contributing

Contributions welcome! Please feel free to submit pull requests.

---

**Last Updated:** January 28, 2026
**Version:** 2.0.0
