import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AuditService:
    """Main audit service orchestrating screenshot capture and AI analysis"""
    
    def __init__(self, screenshot_service, openai_service):
        self.screenshot_service = screenshot_service
        self.openai_service = openai_service
    
    async def audit_page(self, url: str) -> dict:
        """
        Execute complete audit workflow:
        1. Capture screenshot and page info
        2. Send to OpenAI Vision for analysis
        3. Return structured results
        """
        logger.info(f"Starting audit for {url}")
        
        # Step 1: Capture page data
        page_data = await self.screenshot_service.capture_page_data(url)
        
        # Step 2: Analyze with OpenAI
        analysis = await self.openai_service.audit_page_with_vision(
            page_data["screenshot_base64"],
            page_data["page_info"]
        )
        
        # Step 3: Compile results
        result = {
            "score": analysis.get("score", 0),
            "summary": analysis.get("summary", ""),
            "critical_fixes": analysis.get("critical_fixes", []),
            "recommendations": analysis.get("recommendations", []),
            "metrics": page_data.get("metrics", {}),
            "screenshot_base64": page_data.get("screenshot_base64"),
            "page_info": page_data.get("page_info", {}),
            "audit_timestamp": datetime.now().isoformat()
        }
        
        logger.info(f"Audit completed for {url} with score {result['score']}")
        return result
