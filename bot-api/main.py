import os
import json
import base64
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, field_validator
from dotenv import load_dotenv
import logging

from services.audit_service import AuditService
from services.screenshot_service import ScreenshotService
from services.openai_service import OpenAIService
from services.html_export_service import HTMLExportService

# Load environment variables
load_dotenv(".env.local")

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Landing Page Audit Bot",
    description="AI-powered landing page auditor using Playwright and OpenAI",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
screenshot_service = ScreenshotService()
openai_service = OpenAIService()
audit_service = AuditService(screenshot_service, openai_service)
html_export_service = HTMLExportService()

# Request/Response models
class AuditRequest(BaseModel):
    url: str

class BusinessImpact(BaseModel):
    estimated_conversion_loss: float | None = None
    monthly_loss: float = 0.0  # Primary financial metric (in USD)
    potential_uplift: float | None = None
    monthly_gain: float = 0.0  # Primary financial metric for recommendations (in USD)
    impact_explanation: str

    @field_validator("monthly_loss", "monthly_gain", mode="before")
    @classmethod
    def ensure_float(cls, v):
        """Ensure values are floats, default to 0.0"""
        if v is None:
            return 0.0
        try:
            return float(v)
        except (ValueError, TypeError):
            return 0.0

class CriticalFix(BaseModel):
    issue: str
    priority: str  # High, Medium, Low
    suggestion: str
    business_impact: BusinessImpact | None = None

    def get_monthly_loss(self) -> float:
        """Get the monthly loss for this fix"""
        if self.business_impact:
            return self.business_impact.monthly_loss
        return 0.0

class Recommendation(BaseModel):
    category: str
    advice: str
    code_snippet: str | None = None
    business_impact: BusinessImpact | None = None

    def get_monthly_gain(self) -> float:
        """Get the monthly gain for this recommendation"""
        if self.business_impact:
            return self.business_impact.monthly_gain
        return 0.0

class AuditResponse(BaseModel):
    score: int
    summary: str
    critical_fixes: list[CriticalFix]
    recommendations: list[Recommendation]
    metrics: dict
    screenshot_base64: str | None = None
    page_info: dict
    total_estimated_monthly_loss: float = 0.0
    total_potential_monthly_gain: float = 0.0
    net_monthly_opportunity: float = 0.0
    annualized_impact: float = 0.0

    def calculate_financials(self) -> None:
        """
        Calculate financial metrics by summing all losses and gains.
        This method ensures numerical consistency and overwrites any
        incorrect values from the LLM response.
        """
        # Sum all monthly losses from critical fixes
        self.total_estimated_monthly_loss = sum(
            fix.get_monthly_loss() for fix in self.critical_fixes
        )

        # Sum all monthly gains from recommendations
        self.total_potential_monthly_gain = sum(
            rec.get_monthly_gain() for rec in self.recommendations
        )

        # Calculate net opportunity (gains - losses)
        self.net_monthly_opportunity = (
            self.total_potential_monthly_gain - self.total_estimated_monthly_loss
        )

        # Calculate annualized impact (strictly monthly * 12)
        self.annualized_impact = self.net_monthly_opportunity * 12.0

        logger.info(
            f"Financial calculation complete: "
            f"Loss=${self.total_estimated_monthly_loss:.2f}/mo, "
            f"Gain=${self.total_potential_monthly_gain:.2f}/mo, "
            f"Net=${self.net_monthly_opportunity:.2f}/mo, "
            f"Annual=${self.annualized_impact:.2f}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Landing Page Audit Bot"}


@app.post("/audit")
async def audit_landing_page(request: AuditRequest) -> AuditResponse:
    """
    Audit a landing page for design, SEO, and performance metrics.
    
    - **url**: The URL of the landing page to audit
    """
    try:
        if not request.url.startswith(("http://", "https://")):
            raise HTTPException(
                status_code=400,
                detail="URL must start with http:// or https://"
            )
        
        logger.info(f"Starting audit for URL: {request.url}")
        
        # Execute the audit
        result_dict = await audit_service.audit_page(request.url)
        
        # Convert to AuditResponse model for validation
        audit_response = AuditResponse(**result_dict)
        
        # Calculate and normalize financial metrics
        audit_response.calculate_financials()
        
        # Save audit result as HTML file
        try:
            html_filepath = html_export_service.save_audit_result(
                audit_response.model_dump(), 
                request.url
            )
            logger.info(f"HTML report saved: {html_filepath}")
        except Exception as e:
            logger.warning(f"Failed to save HTML report: {str(e)}")
            # Don't fail the audit if HTML export fails, just log warning
        
        logger.info(f"Audit completed for URL: {request.url}")
        return audit_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error auditing page: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error auditing page: {str(e)}"
        )


@app.get("/reports")
async def list_audit_reports() -> dict:
    """
    List all generated audit reports.
    
    Returns a list of available HTML report files with their paths.
    """
    try:
        from pathlib import Path
        
        audit_dir = Path("results")
        if not audit_dir.exists():
            return {"reports": [], "count": 0}
        
        reports = sorted([f.name for f in audit_dir.glob("*.html")])
        return {
            "reports": reports,
            "count": len(reports),
            "directory": str(audit_dir.absolute())
        }
    except Exception as e:
        logger.error(f"Error listing reports: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error listing reports: {str(e)}"
        )


@app.post("/audit/test")
async def test_audit() -> AuditResponse:
    """
    TEST ENDPOINT: Returns mock audit data without calling OpenAI.
    Use this to test the frontend without spending API tokens.
    
    Example: curl -X POST http://localhost:8000/audit/test
    """
    test_data = {
        "score": 85,
        "summary": "This is a test audit result. The landing page has good performance but could benefit from optimizations in Core Web Vitals.",
        "critical_fixes": [
            {
                "issue": "LCP (Largest Contentful Paint) is 4.2s",
                "priority": "High",
                "suggestion": "Optimize images, reduce JavaScript, and enable compression",
                "business_impact": {
                    "monthly_loss": 2400.0,
                    "monthly_gain": 0.0,
                    "impact_explanation": "Slow LCP causes 20% of visitors to bounce, costing $2,400/month in lost revenue"
                }
            },
            {
                "issue": "Missing alt text on hero image",
                "priority": "Medium",
                "suggestion": "Add descriptive alt text to all images for accessibility",
                "business_impact": {
                    "monthly_loss": 500.0,
                    "monthly_gain": 0.0,
                    "impact_explanation": "Poor SEO and accessibility impact"
                }
            }
        ],
        "recommendations": [
            {
                "category": "Performance",
                "advice": "Implement lazy loading for below-the-fold images",
                "code_snippet": "<img loading=\"lazy\" src=\"image.jpg\" alt=\"description\">",
                "business_impact": {
                    "monthly_loss": 0.0,
                    "monthly_gain": 1600.0,
                    "impact_explanation": "Lazy loading improves page speed, reducing bounce rate by ~8%"
                }
            },
            {
                "category": "SEO",
                "advice": "Add structured data (schema.org) for better search visibility",
                "code_snippet": "<script type=\"application/ld+json\">...</script>",
                "business_impact": {
                    "monthly_loss": 0.0,
                    "monthly_gain": 800.0,
                    "impact_explanation": "Schema markup can improve CTR by 3-5% in search results"
                }
            }
        ],
        "metrics": {
            "fcp": 1.8,
            "lcp": 4.2,
            "cls": 0.05,
            "ttfb": 0.3,
            "load_time": 5.1
        },
        "screenshot_base64": "",
        "page_info": {
            "title": "Test Landing Page",
            "meta_description": "This is a test landing page for audit testing",
            "h1_headers": ["Welcome to Our Service"],
            "h2_headers": ["Features", "Pricing", "Contact"]
        },
        "total_estimated_monthly_loss": 2900.0,
        "total_potential_monthly_gain": 2400.0,
        "net_monthly_opportunity": -500.0,
        "annualized_impact": -6000.0
    }
    
    audit_response = AuditResponse(**test_data)
    
    # Save test report to audit_results
    try:
        html_filepath = html_export_service.save_audit_result(
            audit_response.model_dump(),
            "https://test.example.com"
        )
        logger.info(f"Test HTML report saved: {html_filepath}")
    except Exception as e:
        logger.warning(f"Failed to save test HTML report: {str(e)}")
    
    return audit_response


@app.get("/reports/{filename}")
async def get_audit_report(filename: str):
    """
    Retrieve a specific audit report by filename.
    
    - **filename**: The name of the report file (e.g., 'google.com_1.html')
    """
    try:
        from pathlib import Path
        from fastapi.responses import FileResponse
        
        # Prevent directory traversal attacks
        if ".." in filename or "/" in filename or "\\" in filename:
            raise HTTPException(
                status_code=400,
                detail="Invalid filename"
            )
        
        filepath = Path("results") / filename
        
        if not filepath.exists():
            raise HTTPException(
                status_code=404,
                detail=f"Report not found: {filename}"
            )
        
        return FileResponse(
            filepath,
            media_type="text/html",
            filename=filename
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving report: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving report: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
