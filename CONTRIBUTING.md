# Contributing to Landing Page Audit Bot

Thank you for your interest in contributing to the Landing Page Audit Bot! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment for all contributors. Please be respectful and constructive in all interactions.

## Getting Started

### Prerequisites

- Python 3.8+ with pip and virtualenv
- Node.js 18+ with npm
- OpenAI API key (for development)
- Git for version control

### Local Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/lp-audit-bot.git
   cd lp-audit-bot
   ```

2. **Backend Setup**
   ```bash
   cd bot-api
   python -m virtualenv .env
   .env\Scripts\activate  # Windows
   # source .env/bin/activate  # Linux/Mac
   pip install -r requirements.txt
   playwright install chromium
   cp .env.example .env
   # Add your OPENAI_API_KEY to .env
   python main.py
   ```

3. **Frontend Setup**
   ```bash
   cd bot-ui
   npm install
   cp .env.local.example .env.local
   npm run dev
   ```

4. **Test Everything Works**
   - Backend: `curl http://localhost:8000/health`
   - Frontend: Visit `http://localhost:3000`
   - Test endpoint: `Invoke-WebRequest -Uri "http://localhost:8000/audit/test" -Method POST`

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](../../issues)
2. Create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce the bug
   - Expected vs actual behavior
   - Your environment (OS, Python version, Node version)
   - Screenshots/logs if applicable

### Proposing Features

1. Check existing [Issues](../../issues) and [Discussions](../../discussions) first
2. Create a new issue with:
   - Clear description of the feature
   - Use cases and benefits
   - Possible implementation approach (optional)
3. Wait for feedback before starting implementation

### Making Code Changes

#### 1. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
# or for bug fixes:
git checkout -b fix/bug-description
```

#### 2. Development Workflow

**Backend Development:**
```bash
cd bot-api
# Make your changes
python -m py_compile main.py  # Verify syntax
python main.py  # Test locally
```

**Frontend Development:**
```bash
cd bot-ui
# Make your changes
npm run build  # Check for build errors
npm run dev    # Test locally
```

#### 3. Code Style Guidelines

**Python (Backend):**
- Follow PEP 8 conventions
- Use type hints for function parameters and returns
- Add docstrings to functions and classes
- Maximum line length: 100 characters
- Use snake_case for variables and functions

Example:
```python
def calculate_financials(audit_response: AuditResponse) -> None:
    """
    Calculate financial metrics by summing all losses and gains.
    
    Args:
        audit_response: The audit response to calculate financials for
    """
    # Implementation
```

**TypeScript/React (Frontend):**
- Use TypeScript for type safety
- Follow React best practices
- Use functional components with hooks
- Use camelCase for variables and functions
- Add JSDoc comments for complex logic
- Keep components under 500 lines (split if needed)

Example:
```typescript
/**
 * Renders the audit results page with score card and detailed analysis
 */
export default function AuditResults({ result, onReset }: AuditResultsProps) {
  // Implementation
}
```

#### 4. Testing

**Test Before Submitting:**

Backend:
```bash
# Syntax check
python -m py_compile bot-api/main.py
python -m py_compile bot-api/services/*.py

# Use test endpoint
Invoke-WebRequest -Uri "http://localhost:8000/audit/test" -Method POST
```

Frontend:
```bash
# Build check
npm run build

# Manual testing in http://localhost:3000
# Test all user flows
# Check responsive design (mobile/tablet/desktop)
```

#### 5. Commit Messages

Use clear, descriptive commit messages following this format:

```
type(scope): brief description

Longer description explaining the why and what
of the changes. Keep lines under 72 characters.

Fixes #123
```

**Types:**
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation updates
- `style:` Code style (formatting, missing semicolons)
- `refactor:` Code refactoring without feature changes
- `perf:` Performance improvements
- `test:` Test additions or modifications
- `chore:` Build process, dependencies, tooling

**Examples:**
```
feat(html-export): add automatic HTML report generation

Implements automatic saving of audit results as self-contained
HTML files with embedded CSS and screenshots. Reports are named
by domain (google.com_1.html, google.com_2.html, etc.)

Fixes #42

---

fix(download): resolve missing URL in report download button

Pass URL through audit flow so download button can correctly
identify and retrieve the generated HTML report.

Fixes #45
```

### Submitting a Pull Request

1. **Before you start:**
   - Check that your feature aligns with project goals
   - Discuss major changes in an issue first

2. **Prepare your branch:**
   ```bash
   git fetch origin
   git rebase origin/main
   ```

3. **Push your changes:**
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create a Pull Request:**
   - Use a clear, descriptive title
   - Reference related issues (#123)
   - Fill out the PR template completely:
     - What changes were made
     - Why these changes were needed
     - How to test the changes
     - Screenshots/videos if UI changes

5. **PR Checklist:**
   - [ ] Code follows style guidelines
   - [ ] Commits are well-formatted
   - [ ] No console errors/warnings
   - [ ] Tested in development environment
   - [ ] Documentation updated if needed
   - [ ] No hardcoded API keys or sensitive data

6. **Code Review:**
   - Address all review comments
   - Push changes without force-pushing (unless requested)
   - Request re-review once feedback is addressed

### Documentation

When adding features, please update:
- `README.md` - For user-facing features
- `SETUP.md` - For setup instructions if changed
- Inline code comments for complex logic
- JSDoc/docstring for public functions

## Project Structure

```
lp-audit-bot/
├── bot-api/                    # FastAPI backend
│   ├── main.py                 # Main application
│   ├── services/               # Business logic
│   │   ├── audit_service.py
│   │   ├── screenshot_service.py
│   │   ├── openai_service.py
│   │   └── html_export_service.py
│   ├── requirements.txt
│   └── .env.example
├── bot-ui/                     # Next.js frontend
│   ├── src/
│   │   ├── app/               # Next.js app router
│   │   ├── components/        # React components
│   │   ├── lib/               # Utilities & types
│   │   └── styles/            # Global styles
│   ├── package.json
│   └── .env.local.example
├── README.md
├── SETUP.md
├── ARCHITECTURE.md
├── QUICKSTART.md
└── CONTRIBUTING.md
```

## Key Technologies

- **Backend:** FastAPI, Pydantic, Playwright, OpenAI API
- **Frontend:** Next.js 15, React 18, TypeScript, Tailwind CSS, Framer Motion
- **DevOps:** Docker, Docker Compose (optional)

## Performance Considerations

### Backend
- Audit operations are async (non-blocking)
- Playwright runs in headless mode for efficiency
- OpenAI calls are rate-limited by API quota
- HTML exports are generated synchronously but don't block audit response

### Frontend
- Use React Query for efficient data fetching
- Implement code splitting for bundle optimization
- Images are lazy-loaded
- Animations use GPU acceleration

## Security

⚠️ **Important Security Guidelines:**

1. **Never commit API keys or secrets**
   - Use `.env` files (in `.gitignore`)
   - Use environment variables in production

2. **Sanitize user input**
   - Validate URLs before processing
   - Escape HTML in outputs

3. **CORS Configuration**
   - Only allow trusted origins
   - Review CORS settings in `bot-api/main.py`

4. **Data Privacy**
   - Audit results contain website data
   - Consider privacy implications
   - Document data retention policies

## Performance & Optimization

Areas for optimization:
- Cache screenshot processing results
- Implement audit result caching
- Optimize OpenAI prompt for token usage
- Add request rate limiting
- Implement database for audit history

## Next Steps

- [ ] Add user authentication
- [ ] Implement audit history/database
- [ ] Add webhook notifications
- [ ] Create admin dashboard
- [ ] Deploy to production (Vercel + Railway/Render)

## Getting Help

- **Questions?** Open a [Discussion](../../discussions)
- **Bug reports?** Open an [Issue](../../issues)
- **Documentation unclear?** Submit a PR with improvements
- **Need guidance?** Tag maintainers in issues

## License

By contributing to Landing Page Audit Bot, you agree that your contributions will be licensed under the same license as the project (typically MIT).

## Recognition

Contributors will be recognized in:
- `CONTRIBUTORS.md` file
- GitHub contributors page
- Release notes for significant contributions

---

**Thank you for contributing! 🎉**

Your contributions make this project better for everyone.
