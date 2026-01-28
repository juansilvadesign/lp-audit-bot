# Setup Guide

## Prerequisites Checklist

- [ ] Python 3.12 installed
- [ ] Node.js 18+ installed
- [ ] OpenAI API key (from https://platform.openai.com/api-keys)
- [ ] Git installed (for version control)
- [ ] A modern code editor (VS Code recommended)

## Step-by-Step Setup

### 1. Get Your OpenAI API Key

1. Visit https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (you won't be able to see it again)
5. Save it somewhere safe

### 2. Backend Setup (FastAPI)

#### Windows PowerShell

```powershell
# Navigate to bot-api
cd bot-api

# Create virtual environment
py -3.12 -m venv .env

# Activate virtual environment
.env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

# Create .env file
Copy-Item .env.example -Destination .env

# Edit .env and add your API key
# Use notepad or any text editor
```

**Edit `.env` with:**
```env
OPENAI_API_KEY=sk_your_actual_key_here
FASTAPI_ENV=development
LOG_LEVEL=INFO
```

#### macOS/Linux

```bash
cd bot-api
py -3.12 -m venv .env
source .env/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
# Edit .env with your OpenAI key
```

#### Run Backend

```bash
# While venv is activated
python main.py

# Or use uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Application startup complete
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

### 3. Frontend Setup (Next.js)

#### Windows PowerShell

```powershell
# In a new terminal, navigate to bot-ui
cd bot-ui

# Install dependencies
npm install

# Create environment file
Copy-Item .env.local.example -Destination .env.local
```

#### macOS/Linux

```bash
cd bot-ui
npm install
cp .env.local.example .env.local
```

**Check `.env.local` contains:**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

#### Run Frontend

```bash
npm run dev
```

You should see:
```
> lp-audit-bot-ui@1.0.0 dev
> next dev

  ▲ Next.js 15.0.0
  - Local:        http://localhost:3000
```

### 4. Verify Both Are Running

#### Backend Health Check

Option A: Terminal
```bash
curl http://localhost:8000/health
```

Option B: Browser
Visit http://localhost:8000/docs (Swagger UI)

Expected response:
```json
{"status": "healthy", "service": "Landing Page Audit Bot"}
```

#### Frontend Health Check

Visit http://localhost:3000 in your browser

You should see the landing page with:
- "Landing Page Audit" heading
- URL input field
- "Run Audit" button
- Three feature cards at the bottom

## First Audit

1. Go to http://localhost:3000
2. Enter a URL: `https://example.com`
3. Click "Run Audit"
4. Wait 30-60 seconds
5. View your results!

## Environment Variables Reference

### Backend (bot-api/.env)

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| OPENAI_API_KEY | YES | - | Your OpenAI API key |
| FASTAPI_ENV | NO | development | Environment type |
| LOG_LEVEL | NO | INFO | Logging verbosity |

### Frontend (bot-ui/.env.local)

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| NEXT_PUBLIC_API_URL | NO | http://localhost:8000 | Backend API endpoint |

**Note:** All frontend env vars must be prefixed with `NEXT_PUBLIC_` to be accessible in the browser.

## Verification Checklist

After setup, verify:

- [ ] Backend starts without errors
- [ ] Frontend loads at http://localhost:3000
- [ ] Backend responds to health check
- [ ] Can enter URLs in the form
- [ ] Form validation works
- [ ] API call completes (check browser console)
- [ ] Results display correctly

## Troubleshooting

### "ModuleNotFoundError: No module named 'fastapi'"

```bash
cd bot-api
pip install -r requirements.txt
```

### "OPENAI_API_KEY not set"

1. Check `.env` file exists in bot-api
2. Verify key is set: `OPENAI_API_KEY=sk_...`
3. Restart the FastAPI server

### "playwright.Error: Chromium is not found"

```bash
playwright install chromium
```

### "Cannot find module..." (Node.js)

```bash
cd bot-ui
rm -rf node_modules package-lock.json
npm install
```

### "getaddrinfo ENOTFOUND localhost"

- Ensure backend is running on port 8000
- Check firewall allows localhost connections
- Try `http://127.0.0.1:8000` instead of `localhost:8000`

### Slow initial load

First-time setup takes time:
- Playwright installation: 2-5 minutes
- Node modules installation: 1-2 minutes
- Next.js build: 1-3 minutes

Just wait and don't interrupt the process!

## Performance Tips

### Faster Development

Use the dev servers (they reload automatically on file changes):
- Backend: `python main.py` includes reload
- Frontend: `npm run dev` includes hot reload

### Playwright Performance

If audits are slow:
1. Check your internet connection
2. The target website's server speed affects results
3. Large sites take longer to screenshot
4. OpenAI API latency varies

## Next Steps After Setup

1. **Test with different URLs** - Try various sites
2. **Check the code** - Read through the service files
3. **Customize prompts** - Edit the audit prompt in `openai_service.py`
4. **Style changes** - Modify Tailwind colors in `tailwind.config.ts`
5. **Deploy** - See [README.md](README.md) for deployment options

## Common Development Tasks

### Restart Backend

```bash
# Ctrl+C to stop
# Then:
python main.py
```

### Clear Frontend Cache

```bash
cd bot-ui
rm -rf .next
npm run dev
```

### View Backend Logs

Already printing to console, look for:
```
INFO:     Starting audit for URL: ...
INFO:     Audit completed for URL: ... with score X
```

### View Frontend Network Requests

1. Open browser DevTools (F12)
2. Go to "Network" tab
3. Run an audit
4. Watch the POST request to `/audit`

## HTML Export Feature

### Automatic Report Generation

After each audit completes, a self-contained HTML report is automatically generated and saved with the following naming convention:

- **First audit of a domain**: `google.com_1.html`
- **Second audit of the same domain**: `google.com_2.html`
- **And so on...**

### Report Storage

All HTML reports are saved in the `bot-api/results/` directory with:
- ✅ Embedded CSS (no external stylesheets needed)
- ✅ Embedded screenshots (base64 encoded)
- ✅ Complete audit data (metrics, issues, recommendations)
- ✅ Professional dark theme styling
- ✅ Business impact analysis with financial metrics

### Accessing Reports

#### List All Reports
```bash
curl http://localhost:8000/reports
```

Response:
```json
{
  "reports": [
    "google.com_1.html",
    "google.com_2.html",
    "github.com_1.html"
  ],
  "count": 3,
  "directory": "C:\\...\\results"
}
```

#### Download Specific Report
```bash
# Browser
http://localhost:8000/reports/google.com_1.html

# Terminal
curl http://localhost:8000/reports/google.com_1.html --output google.com_1.html
```

### Report Contents

Each HTML report includes:
- 📊 Overall score and financial metrics
- 💰 Business impact analysis (monthly loss, gain, annualized impact)
- 📈 Performance metrics (LCP, FCP, CLS, TTFB, load time)
- 🚨 Critical issues with priority levels
- ✅ Recommendations with code snippets
- 📄 Page information (title, meta description, headers)
- 📸 Website screenshot
- 🔍 Full audit metadata

### Example Report Filename

For website `https://www.amazon.com/products`:
- First audit → `amazon.com_1.html`
- Second audit → `amazon.com_2.html`
- Etc.

## Getting Help

- Check [ARCHITECTURE.md](ARCHITECTURE.md) for system design
- Review [README.md](README.md) for detailed documentation
- Check code comments in service files
- Verify all environment variables are set correctly

---

**Setup completed! Enjoy auditing landing pages! 🚀**
