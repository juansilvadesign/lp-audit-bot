import os
import logging
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class OpenAIService:
    """Service for interacting with OpenAI's vision API"""
    
    def __init__(self):
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        if not os.getenv("OPENAI_API_KEY"):
            logger.warning("OPENAI_API_KEY not set in environment variables")
    
    async def audit_page_with_vision(self, screenshot_base64: str, page_info: dict) -> dict:
        """
        Send screenshot and page info to GPT-4 Vision for analysis
        """
        try:
            prompt = self._build_audit_prompt(page_info)
            
            response = await self.client.chat.completions.create(
                model="gpt-4o",
                max_tokens=2000,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{screenshot_base64}",
                                },
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ],
                    }
                ],
            )
            
            analysis_text = response.choices[0].message.content
            return self._parse_analysis(analysis_text, page_info)
            
        except Exception as e:
            logger.error(f"Error calling OpenAI API: {str(e)}")
            raise
    
    def _build_audit_prompt(self, page_info: dict) -> str:
        """Build the audit prompt for GPT-4 Vision"""
        headers_text = f"""
Page Title: {page_info.get('title', 'N/A')}
Meta Description: {page_info.get('meta_description', 'N/A')}

H1 Headers:
{chr(10).join([f"- {h}" for h in page_info.get('h1_headers', [])])}

H2 Headers:
{chr(10).join([f"- {h}" for h in page_info.get('h2_headers', [])])}

H3 Headers:
{chr(10).join([f"- {h}" for h in page_info.get('h3_headers', [])])}
"""
        
        prompt = f"""You are an expert Design Engineer, Product Strategist, and Business Analyst. Analyze this landing page screenshot and the following page information for optimization opportunities AND business impact.

{headers_text}

Please provide a comprehensive audit in JSON format with the following structure:
{{
    "score": <number 0-100>,
    "summary": "<brief summary of overall assessment>",
    "critical_fixes": [
        {{
            "issue": "<specific issue>",
            "priority": "High|Medium|Low",
            "suggestion": "<actionable fix>",
            "business_impact": {{
                "estimated_conversion_loss": <percentage as number, e.g., 15>,
                "monthly_loss": <monetary loss in USD as float, e.g., 2500.0>,
                "impact_explanation": "<1-2 sentence explanation of how this issue translates to financial loss. Include industry benchmarks and assumptions>"
            }}
        }}
    ],
    "recommendations": [
        {{
            "category": "<Visual Hierarchy|Technical SEO|Code Efficiency|UX/Conversion|Performance>",
            "advice": "<detailed recommendation>",
            "code_snippet": "<optional Next.js/React code example>",
            "business_impact": {{
                "potential_uplift": <percentage gain, e.g., 8>,
                "monthly_gain": <monetary gain in USD as float, e.g., 1500.0>,
                "impact_explanation": "<explanation of potential business benefit>"
            }}
        }}
    ]
}}

Evaluate the page on:
1. **Visual Hierarchy**: Is the primary CTA obvious and accessible? Does the layout guide the user's attention?
2. **Technical SEO**: Are meta tags optimized? Is semantic HTML used properly? Are headers structured correctly?
3. **Code Efficiency**: Provide Next.js/React optimization suggestions (code splitting, lazy loading, image optimization, etc.)
4. **UX/Conversion**: Are there friction points? Is the conversion path clear?
5. **Performance**: Based on what you can see, suggest performance optimizations.

**IMPORTANT - Business Impact Calculation**:
- For EACH issue and recommendation, estimate the financial impact in USD (monthly_loss or monthly_gain)
- Use industry benchmarks: e-commerce sites typically lose 7% conversion per second of load time delay
- Assume average order value of $100-200 and daily traffic patterns
- Be conservative but realistic in your estimates
- CRITICAL: Provide monthly_loss and monthly_gain as float numbers in USD, not just percentages
- Provide specific reasoning for your numbers

Be specific, actionable, and focus on high-impact improvements with quantified business value."""
        
        return prompt
    
    def _parse_analysis(self, analysis_text: str, page_info: dict) -> dict:
        """Parse the AI response into structured data"""
        import json
        import re
        
        try:
            # Extract JSON from response
            json_match = re.search(r'\{[\s\S]*\}', analysis_text)
            if json_match:
                analysis = json.loads(json_match.group())
            else:
                # Fallback if JSON not found
                analysis = {
                    "score": 70,
                    "summary": analysis_text,
                    "critical_fixes": [],
                    "recommendations": []
                }
            
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing JSON response: {str(e)}")
            return {
                "score": 70,
                "summary": "Analysis completed but parsing failed",
                "critical_fixes": [],
                "recommendations": []
            }
