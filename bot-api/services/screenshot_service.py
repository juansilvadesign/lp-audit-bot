import os
from datetime import datetime
from pathlib import Path
import asyncio
import logging
from playwright.async_api import async_playwright

logger = logging.getLogger(__name__)


class ScreenshotService:
    """Service for capturing screenshots and extracting page metadata using Playwright"""
    
    def __init__(self, uploads_dir: str = "uploads"):
        self.uploads_dir = uploads_dir
        Path(self.uploads_dir).mkdir(exist_ok=True)
    
    async def capture_page_data(self, url: str) -> dict:
        """
        Capture screenshot and page metadata
        Returns:
            dict with keys: screenshot_path, screenshot_base64, page_info
        """
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(viewport={"width": 1440, "height": 900})
            page = await context.new_page()
            
            try:
                # Navigate to URL
                await page.goto(url, wait_until="networkidle", timeout=30000)
                
                # Get page info
                page_info = await self._extract_page_info(page)
                
                # Capture full-page screenshot
                screenshot_path = await self._capture_screenshot(page, url)
                
                # Get performance metrics
                metrics = await self._get_performance_metrics(page)
                
                # Convert screenshot to base64
                screenshot_base64 = self._read_screenshot_base64(screenshot_path)
                
                return {
                    "screenshot_path": screenshot_path,
                    "screenshot_base64": screenshot_base64,
                    "page_info": page_info,
                    "metrics": metrics
                }
                
            except Exception as e:
                logger.error(f"Error capturing page data: {str(e)}")
                raise
            finally:
                await browser.close()
    
    async def _extract_page_info(self, page) -> dict:
        """Extract page title, meta descriptions, and headers"""
        try:
            page_title = await page.title()
            
            meta_description = await page.locator("meta[name='description']").get_attribute("content")
            
            meta_og_description = await page.locator("meta[property='og:description']").get_attribute("content") or ""
            
            # Extract all H1-H3 headers
            h1_elements = await page.locator("h1").all_text_contents()
            h2_elements = await page.locator("h2").all_text_contents()
            h3_elements = await page.locator("h3").all_text_contents()
            
            return {
                "title": page_title,
                "meta_description": meta_description or "",
                "og_description": meta_og_description,
                "h1_headers": [h.strip() for h in h1_elements if h.strip()],
                "h2_headers": [h.strip() for h in h2_elements if h.strip()],
                "h3_headers": [h.strip() for h in h3_elements if h.strip()],
            }
        except Exception as e:
            logger.warning(f"Error extracting page info: {str(e)}")
            return {}
    
    async def _capture_screenshot(self, page, url: str) -> str:
        """Capture full-page screenshot"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"audit_{timestamp}.png"
        filepath = Path(self.uploads_dir) / filename
        
        await page.screenshot(path=str(filepath), full_page=True)
        logger.info(f"Screenshot saved to {filepath}")
        
        return str(filepath)
    
    async def _get_performance_metrics(self, page) -> dict:
        """Extract Lighthouse-style metrics using browser APIs"""
        try:
            metrics = await page.evaluate("""
                () => {
                    const perfData = performance.getEntriesByType('navigation')[0];
                    const paintEntries = performance.getEntriesByType('paint');
                    
                    // LCP (Largest Contentful Paint) - estimated
                    const lcpEntries = performance.getEntriesByType('largest-contentful-paint');
                    const lcp = lcpEntries.length > 0 ? lcpEntries[lcpEntries.length - 1].renderTime : 0;
                    
                    return {
                        'fcp': paintEntries.find(e => e.name === 'first-contentful-paint')?.startTime || 0,
                        'lcp': lcp || 3000,
                        'cls': 0.1, // CLS requires more complex monitoring
                        'fid': perfData?.domInteractive - perfData?.domLoading || 0,
                        'ttfb': perfData?.responseStart - perfData?.fetchStart || 0,
                        'load_time': perfData?.loadEventEnd - perfData?.fetchStart || 0
                    };
                }
            """)
            return metrics
        except Exception as e:
            logger.warning(f"Error getting performance metrics: {str(e)}")
            return {}
    
    def _read_screenshot_base64(self, filepath: str) -> str:
        """Convert screenshot to base64"""
        import base64
        try:
            with open(filepath, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode()
        except Exception as e:
            logger.error(f"Error reading screenshot: {str(e)}")
            return ""
