# System Architecture

## High-Level Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER BROWSER                              │
│                   (http://localhost:3000)                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ 1. Enter URL & Click "Run Audit"
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     NEXT.JS FRONTEND                             │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │ • AuditForm.tsx - URL Input                               │ │
│  │ • React Query - API State Management                      │ │
│  │ • Framer Motion - Smooth Animations                       │ │
│  │ • Tailwind CSS - Premium Dark UI                          │ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                   │
│  Port: 3000 | Framework: Next.js 15 | Language: TypeScript      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ 2. POST /audit (JSON: {url: "https://..."})
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FASTAPI BACKEND                                │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                 AUDIT SERVICE                              │ │
│  │        (Orchestrates the workflow)                         │ │
│  └─────────────────┬──────────────────────────────────────────┘ │
│                    │                                              │
│    ┌───────────────┼───────────────┐                              │
│    │               │               │                              │
│    ▼               ▼               ▼                              │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────────────┐ │
│  │ SCREENSHOT   │ │   OPENAI     │ │  PAGE ANALYSIS           │ │
│  │  SERVICE     │ │   SERVICE    │ │  SERVICE                 │ │
│  │              │ │              │ │                          │ │
│  │ • Playwright │ │ • GPT-4      │ │ • Extract Titles         │ │
│  │   Browser    │ │   Vision     │ │ • Parse Meta Tags        │ │
│  │ • Capture    │ │ • Analyze    │ │ • Get Headers            │ │
│  │   Full Page  │ │   Screenshot │ │ • Collect Metrics        │ │
│  │ • Base64     │ │ • Parse      │ │   (LCP, FCP, CLS, etc)   │ │
│  │   Encoding   │ │   Design     │ │                          │ │
│  └──────────────┘ │ • Extract    │ └──────────────────────────┘ │
│                   │   Insights   │                              │
│                   │ • Code       │                              │
│                   │   Snippets   │                              │
│                   └──────────────┘                              │
│                                                                   │
│  Port: 8000 | Framework: FastAPI | Language: Python             │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ 3. Structured JSON Response
                         │    {
                         │      "score": 85,
                         │      "critical_fixes": [...],
                         │      "recommendations": [...],
                         │      "metrics": {...},
                         │      "screenshot_base64": "...",
                         │      "page_info": {...}
                         │    }
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                     NEXT.JS FRONTEND                             │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │ • ScoreCard - Animated Circular Progress (0-100)          │ │
│  │ • CriticalFixesGrid - Priority-based Fix Cards            │ │
│  │ • RecommendationsSection - Expandable Advice Cards        │ │
│  │ • MetricsDisplay - Performance Indicators                 │ │
│  │ • Screenshot Preview - Full-page visual                   │ │
│  └────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## Component Architecture

### Frontend Components

```
src/
├── app/
│   ├── page.tsx                 # Main entry (state management)
│   ├── layout.tsx               # Root layout + QueryClientProvider
│   └── globals.css              # Global styles
│
├── components/
│   ├── AuditForm.tsx            # URL input + form submission
│   ├── AuditResults.tsx         # Results container
│   ├── LoadingSpinner.tsx       # Loading animation
│   │
│   ├── providers/
│   │   └── QueryClientProvider.tsx  # React Query setup
│   │
│   └── results/
│       ├── ScoreCard.tsx            # Circular score display (sticky sidebar)
│       ├── CriticalFixesGrid.tsx    # Priority grid of issues
│       ├── RecommendationsSection.tsx # Expandable recommendation cards
│       └── MetricsDisplay.tsx       # Core Web Vitals display
│
└── lib/
    ├── types.ts                 # TypeScript interfaces
    └── api.ts                   # Axios API client
```

### Backend Services

```
bot-api/
├── main.py                      # FastAPI app + endpoints
│
└── services/
    ├── screenshot_service.py    # Playwright automation
    │   ├── capture_page_data()
    │   ├── _extract_page_info()
    │   ├── _capture_screenshot()
    │   ├── _get_performance_metrics()
    │   └── _read_screenshot_base64()
    │
    ├── openai_service.py        # OpenAI Vision integration
    │   ├── audit_page_with_vision()
    │   ├── _build_audit_prompt()
    │   └── _parse_analysis()
    │
    └── audit_service.py         # Orchestrator
        └── audit_page()
```

## Data Flow

### Request/Response Cycle

```
1. USER INTERACTION
   └─→ User enters URL in frontend form

2. API REQUEST
   └─→ POST http://localhost:8000/audit
      └─→ Headers: { "Content-Type": "application/json" }
      └─→ Body: { "url": "https://example.com" }

3. BACKEND PROCESSING
   ├─→ AuditService.audit_page()
   │   ├─→ ScreenshotService.capture_page_data()
   │   │   ├─→ Launch Playwright (headless Chromium)
   │   │   ├─→ Navigate to URL (wait for network idle)
   │   │   ├─→ Extract page metadata
   │   │   ├─→ Measure performance metrics
   │   │   ├─→ Capture full-page screenshot
   │   │   └─→ Convert to Base64
   │   │
   │   └─→ OpenAIService.audit_page_with_vision()
   │       ├─→ Build detailed audit prompt
   │       ├─→ Send screenshot + page info to GPT-4 Vision
   │       ├─→ Receive JSON analysis
   │       └─→ Parse into structured format
   │
   └─→ Return AuditResponse (JSON)

4. API RESPONSE
   └─→ {
         "score": 85,
         "summary": "...",
         "critical_fixes": [
           { "issue": "...", "priority": "High", "suggestion": "..." },
           ...
         ],
         "recommendations": [
           { "category": "Visual Hierarchy", "advice": "...", "code_snippet": "..." },
           ...
         ],
         "metrics": {
           "lcp": 2500,
           "fcp": 1800,
           "cls": 0.1,
           ...
         },
         "screenshot_base64": "iVBORw0KGgoAAAANS...",
         "page_info": {
           "title": "Example Page",
           "meta_description": "...",
           "h1_headers": [...],
           "h2_headers": [...],
           "h3_headers": [...]
         },
         "audit_timestamp": "2024-01-28T12:34:56.789Z"
       }

5. FRONTEND DISPLAY
   ├─→ React Query caches response
   ├─→ AuditResults component renders
   ├─→ ScoreCard (left sidebar):
   │   └─→ Animated circular progress
   │   └─→ Score breakdown
   │
   ├─→ CriticalFixesGrid (main area):
   │   └─→ Priority-colored cards
   │   └─→ Issue + Suggestion pairs
   │
   ├─→ RecommendationsSection:
   │   └─→ Expandable category cards
   │   └─→ Code snippets (if available)
   │
   ├─→ MetricsDisplay:
   │   └─→ Core Web Vitals
   │   └─→ Color-coded performance
   │
   └─→ Screenshot Preview:
       └─→ Full-page website image
```

## Technology Integration Points

### Frontend → Backend
- **HTTP Method**: POST
- **Protocol**: JSON/REST
- **Library**: Axios
- **State Management**: React Query (TanStack)
- **CORS**: Enabled for http://localhost:3000

### Backend → Playwright
- **Library**: `playwright` (async)
- **Browser**: Chromium (headless)
- **Viewport**: 1440x900px
- **Features**: 
  - Network idle detection
  - Page metadata extraction
  - Performance API access

### Backend → OpenAI
- **API**: OpenAI Chat Completions (gpt-4o)
- **Vision**: Image analysis with base64 encoding
- **Input**: Screenshot + page metadata
- **Output**: Structured JSON with analysis

### Styling Stack
- **Base**: Tailwind CSS
- **Dark Theme**: Custom color palette
- **Animations**: Framer Motion
- **Icons**: Unicode emoji

## Deployment Architecture

### Docker Setup
```
docker-compose up -d

Services:
├── Backend Container (Port 8000)
│   └─→ Python 3.11 + FastAPI + Playwright
│
├── Frontend Container (Port 3000)
│   └─→ Node 20 + Next.js
│
└── Network: lp-audit-network
    └─→ Internal service-to-service communication
```

### Environment Variables
```
BACKEND:
├── OPENAI_API_KEY (required)
├── FASTAPI_ENV (development/production)
└── LOG_LEVEL (INFO/DEBUG)

FRONTEND:
└── NEXT_PUBLIC_API_URL (http://backend:8000 in Docker)
```

## Performance Characteristics

- **Screenshot Capture**: 5-15 seconds (depends on page size)
- **OpenAI API Call**: 10-30 seconds (network dependent)
- **Total Audit Time**: 30-60 seconds per URL
- **Memory Usage**:
  - Backend: ~500MB (Playwright + Chrome)
  - Frontend: ~150MB (Next.js + dependencies)
- **Screenshot Size**: ~100-300KB (variable)
- **Response Size**: ~50-200KB JSON

## Error Handling

```
Frontend:
├── Invalid URL format → Show validation error
├── API timeout → Display retry message
├── Network error → Show connection error
└── Malformed response → Generic error

Backend:
├── Invalid URL → HTTP 400 Bad Request
├── URL inaccessible → HTTP 500 Internal Error
├── OpenAI API error → HTTP 500 with details
└── Playwright crash → HTTP 500 with logs
```

---

For deployment instructions, see [README.md](README.md)
