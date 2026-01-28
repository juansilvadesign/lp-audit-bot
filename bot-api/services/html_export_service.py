import os
import json
from pathlib import Path
from urllib.parse import urlparse
import logging

logger = logging.getLogger(__name__)


class HTMLExportService:
    """Service to export audit results as self-contained HTML files"""

    def __init__(self, output_dir: str = "results"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        logger.info(f"HTML export directory initialized: {self.output_dir}")

    def get_domain_from_url(self, url: str) -> str:
        """Extract domain from URL"""
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        # Remove 'www.' prefix if present
        domain = domain.replace("www.", "")
        # Remove trailing slashes
        domain = domain.rstrip("/")
        return domain

    def get_next_filename(self, domain: str) -> tuple[str, int]:
        """
        Get the next available filename for a domain.
        Returns both the filename and the sequence number.
        Example: ('google.com_1.html', 1)
        """
        counter = 1
        while True:
            filename = f"{domain}_{counter}.html"
            filepath = self.output_dir / filename
            if not filepath.exists():
                return filename, counter
            counter += 1

    def generate_html(self, audit_response: dict, url: str, filename: str) -> str:
        """Generate self-contained HTML with embedded CSS"""
        domain = self.get_domain_from_url(url)
        sequence_num = int(filename.split("_")[-1].replace(".html", ""))

        # Extract data from audit response
        score = audit_response.get("score", 0)
        summary = audit_response.get("summary", "")
        critical_fixes = audit_response.get("critical_fixes", [])
        recommendations = audit_response.get("recommendations", [])
        metrics = audit_response.get("metrics", {})
        screenshot_base64 = audit_response.get("screenshot_base64", "")
        page_info = audit_response.get("page_info", {})
        total_loss = audit_response.get("total_estimated_monthly_loss", 0)
        total_gain = audit_response.get("total_potential_monthly_gain", 0)
        net_opportunity = audit_response.get("net_monthly_opportunity", 0)
        annualized_impact = audit_response.get("annualized_impact", 0)

        # Determine color based on score
        if score >= 90:
            score_color = "#10b981"  # Green
        elif score >= 70:
            score_color = "#f59e0b"  # Amber
        else:
            score_color = "#ef4444"  # Red

        # Determine opportunity color
        opportunity_color = "#14b8a6" if net_opportunity > 0 else "#f97316"  # Teal or Orange

        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Landing Page Audit Report - {domain}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #e0e0e0;
            line-height: 1.6;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: #0f3460;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
        }}

        /* Header */
        .header {{
            background: linear-gradient(135deg, #0a1f3d 0%, #142a4d 100%);
            padding: 40px;
            border-bottom: 2px solid #16a34a;
            text-align: center;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            color: #ffffff;
        }}

        .header .url {{
            color: #60a5fa;
            font-size: 1.1em;
            font-family: 'Courier New', monospace;
            margin-bottom: 20px;
            word-break: break-all;
        }}

        .meta {{
            color: #9ca3af;
            font-size: 0.9em;
        }}

        /* Score Section */
        .score-section {{
            display: grid;
            grid-template-columns: 1fr 1fr 1fr 1fr;
            gap: 20px;
            padding: 40px;
            background: #0f3460;
        }}

        .score-card {{
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 25px;
            text-align: center;
            transition: transform 0.3s ease;
        }}

        .score-card:hover {{
            transform: translateY(-5px);
            border-color: rgba(255, 255, 255, 0.2);
        }}

        .score-main {{
            width: 120px;
            height: 120px;
            margin: 0 auto 15px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            background: {score_color};
            color: white;
            font-size: 2.5em;
            font-weight: bold;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        }}

        .metric-value {{
            font-size: 1.8em;
            font-weight: bold;
            color: #60a5fa;
            margin: 10px 0;
        }}

        .metric-label {{
            font-size: 0.85em;
            color: #9ca3af;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}

        /* Content Section */
        .content {{
            padding: 40px;
        }}

        .section {{
            margin-bottom: 50px;
        }}

        .section h2 {{
            font-size: 1.8em;
            margin-bottom: 25px;
            color: #ffffff;
            border-bottom: 2px solid #16a34a;
            padding-bottom: 10px;
        }}

        .section h3 {{
            font-size: 1.3em;
            margin-bottom: 10px;
            color: #60a5fa;
        }}

        /* Issue Cards */
        .issue-card {{
            background: rgba(255, 255, 255, 0.03);
            border-left: 4px solid #ef4444;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .issue-card.high {{
            border-left-color: #ef4444;
        }}

        .issue-card.medium {{
            border-left-color: #f59e0b;
        }}

        .issue-card.low {{
            border-left-color: #3b82f6;
        }}

        .priority {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: bold;
            margin-bottom: 10px;
            text-transform: uppercase;
        }}

        .priority.high {{
            background: rgba(239, 68, 68, 0.2);
            color: #fca5a5;
        }}

        .priority.medium {{
            background: rgba(245, 158, 11, 0.2);
            color: #fcd34d;
        }}

        .priority.low {{
            background: rgba(59, 130, 246, 0.2);
            color: #93c5fd;
        }}

        .issue-title {{
            font-size: 1.1em;
            font-weight: bold;
            margin: 10px 0;
            color: #ffffff;
        }}

        .issue-suggestion {{
            margin-top: 15px;
            padding: 15px;
            background: rgba(16, 185, 129, 0.1);
            border-radius: 6px;
            color: #d1fae5;
        }}

        .issue-suggestion strong {{
            color: #10b981;
        }}

        .financial-impact {{
            margin-top: 15px;
            padding: 12px;
            background: rgba(239, 68, 68, 0.1);
            border-radius: 6px;
            color: #fecaca;
            font-size: 0.95em;
        }}

        .financial-impact strong {{
            color: #fca5a5;
        }}

        /* Recommendation Cards */
        .recommendation-card {{
            background: rgba(255, 255, 255, 0.03);
            border-left: 4px solid #10b981;
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .rec-category {{
            color: #10b981;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }}

        .rec-advice {{
            font-size: 1.05em;
            margin: 10px 0;
            color: #ffffff;
        }}

        .code-snippet {{
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 6px;
            padding: 15px;
            margin-top: 15px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
            color: #d1d5db;
            overflow-x: auto;
        }}

        .gain-impact {{
            margin-top: 15px;
            padding: 12px;
            background: rgba(16, 185, 129, 0.1);
            border-radius: 6px;
            color: #d1fae5;
            font-size: 0.95em;
        }}

        .gain-impact strong {{
            color: #10b981;
        }}

        /* Summary Section */
        .summary {{
            background: rgba(16, 185, 129, 0.1);
            border-left: 4px solid #10b981;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 30px;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }}

        .summary p {{
            color: #d1fae5;
            line-height: 1.8;
        }}

        /* Business Impact Section */
        .business-impact {{
            background: linear-gradient(135deg, rgba(20, 184, 166, 0.1) 0%, rgba(59, 130, 246, 0.1) 100%);
            border-radius: 12px;
            padding: 30px;
            margin-bottom: 30px;
            border: 1px solid rgba(20, 184, 166, 0.2);
        }}

        .impact-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
        }}

        .impact-card {{
            background: rgba(255, 255, 255, 0.05);
            border-radius: 8px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .impact-value {{
            font-size: 1.8em;
            font-weight: bold;
            margin: 10px 0;
            color: {opportunity_color};
        }}

        .impact-label {{
            font-size: 0.9em;
            color: #9ca3af;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}

        /* Screenshot */
        .screenshot-section {{
            margin-top: 40px;
        }}

        .screenshot {{
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-top: 20px;
        }}

        /* Footer */
        .footer {{
            background: rgba(0, 0, 0, 0.3);
            padding: 20px 40px;
            text-align: center;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            color: #6b7280;
            font-size: 0.9em;
        }}

        /* Metrics Grid */
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }}

        .metric {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 15px;
            text-align: center;
        }}

        .metric-name {{
            font-size: 0.85em;
            color: #9ca3af;
            margin-bottom: 8px;
        }}

        .metric-num {{
            font-size: 1.5em;
            font-weight: bold;
            color: #60a5fa;
        }}

        /* Page Info */
        .page-info {{
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 20px;
            margin-bottom: 30px;
        }}

        .page-info h4 {{
            color: #60a5fa;
            margin-bottom: 10px;
            font-size: 1em;
        }}

        .page-info p {{
            margin: 8px 0;
            color: #d1d5db;
            font-size: 0.95em;
        }}

        @media (max-width: 768px) {{
            .score-section {{
                grid-template-columns: 1fr 1fr;
            }}

            .header h1 {{
                font-size: 1.8em;
            }}

            .content {{
                padding: 20px;
            }}

            .section h2 {{
                font-size: 1.4em;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🔍 Landing Page Audit Report</h1>
            <div class="url">{url}</div>
            <div class="meta">Audit #{sequence_num} | Generated on {self._get_timestamp()}</div>
        </div>

        <!-- Score Section -->
        <div class="score-section">
            <div class="score-card">
                <div class="score-main">{score}</div>
                <div class="metric-label">Overall Score</div>
            </div>
            <div class="score-card">
                <div class="metric-value">${total_loss:,.0f}</div>
                <div class="metric-label">Monthly Loss</div>
            </div>
            <div class="score-card">
                <div class="metric-value">${total_gain:,.0f}</div>
                <div class="metric-label">Monthly Gain</div>
            </div>
            <div class="score-card">
                <div class="metric-value" style="color: {opportunity_color};">${net_opportunity:,.0f}</div>
                <div class="metric-label">Net Opportunity</div>
            </div>
        </div>

        <!-- Content -->
        <div class="content">
            <!-- Summary -->
            <div class="section">
                <h2>📋 Executive Summary</h2>
                <div class="summary">
                    <p>{summary}</p>
                </div>
            </div>

            <!-- Business Impact -->
            <div class="section">
                <h2>💰 Business Impact Analysis</h2>
                <div class="business-impact">
                    <div class="impact-grid">
                        <div class="impact-card">
                            <div class="impact-label">Monthly Loss</div>
                            <div class="impact-value">${total_loss:,.0f}</div>
                            <p style="color: #9ca3af; font-size: 0.85em;">From identified issues</p>
                        </div>
                        <div class="impact-card">
                            <div class="impact-label">Potential Gain</div>
                            <div class="impact-value">${total_gain:,.0f}</div>
                            <p style="color: #9ca3af; font-size: 0.85em;">From recommendations</p>
                        </div>
                        <div class="impact-card">
                            <div class="impact-label">Annual Impact</div>
                            <div class="impact-value" style="color: {opportunity_color};">${annualized_impact:,.0f}</div>
                            <p style="color: #9ca3af; font-size: 0.85em;">Annualized opportunity</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Performance Metrics -->
            {self._render_metrics_section(metrics)}

            <!-- Page Info -->
            {self._render_page_info_section(page_info)}

            <!-- Critical Fixes -->
            {self._render_critical_fixes_section(critical_fixes)}

            <!-- Recommendations -->
            {self._render_recommendations_section(recommendations)}

            <!-- Screenshot -->
            {self._render_screenshot_section(screenshot_base64)}
        </div>

        <!-- Footer -->
        <div class="footer">
            <p>Generated by Landing Page Audit Bot v2.0 | All metrics based on real-time analysis</p>
        </div>
    </div>
</body>
</html>
"""
        return html_content

    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime

        return datetime.now().strftime("%B %d, %Y at %I:%M %p")

    def _render_metrics_section(self, metrics: dict) -> str:
        """Render performance metrics section"""
        if not metrics:
            return ""

        html = '<div class="section"><h2>📊 Performance Metrics</h2><div class="metrics-grid">'

        metric_map = {
            "fcp": "First Contentful Paint (FCP)",
            "lcp": "Largest Contentful Paint (LCP)",
            "cls": "Cumulative Layout Shift (CLS)",
            "fid": "First Input Delay (FID)",
            "ttfb": "Time to First Byte (TTFB)",
            "load_time": "Total Load Time",
        }

        for key, label in metric_map.items():
            if key in metrics and metrics[key]:
                value = metrics[key]
                if key in ["lcp", "fcp", "ttfb", "load_time"]:
                    formatted = f"{value:.2f}s" if isinstance(value, (int, float)) else str(value)
                elif key == "cls":
                    formatted = f"{value:.3f}" if isinstance(value, (int, float)) else str(value)
                else:
                    formatted = str(value)

                html += f"""
                <div class="metric">
                    <div class="metric-name">{label}</div>
                    <div class="metric-num">{formatted}</div>
                </div>
                """

        html += "</div></div>"
        return html

    def _render_page_info_section(self, page_info: dict) -> str:
        """Render page information section"""
        if not page_info:
            return ""

        html = '<div class="section"><h2>📄 Page Information</h2><div class="page-info">'

        if page_info.get("title"):
            html += f'<h4>Title</h4><p>{page_info["title"]}</p>'

        if page_info.get("meta_description"):
            html += f'<h4>Meta Description</h4><p>{page_info["meta_description"]}</p>'

        if page_info.get("h1_headers"):
            html += f'<h4>H1 Headers</h4><p>{", ".join(page_info["h1_headers"])}</p>'

        html += "</div></div>"
        return html

    def _render_critical_fixes_section(self, critical_fixes: list) -> str:
        """Render critical fixes section"""
        if not critical_fixes:
            return ""

        html = '<div class="section"><h2>🚨 Critical Issues</h2>'

        for fix in critical_fixes:
            priority = fix.get("priority", "Medium").lower()
            html += f"""
            <div class="issue-card {priority}">
                <div class="priority {priority}">{fix.get("priority", "Medium")} Priority</div>
                <div class="issue-title">{fix.get("issue", "Issue")}</div>
                <div class="issue-suggestion">
                    <strong>Solution:</strong> {fix.get("suggestion", "")}
                </div>
            """

            # Add financial impact if available
            if fix.get("business_impact"):
                impact = fix["business_impact"]
                loss = impact.get("monthly_loss", 0)
                if loss > 0:
                    html += f"""
                    <div class="financial-impact">
                        <strong>Monthly Loss:</strong> ${loss:,.0f}
                        <br>{impact.get("impact_explanation", "")}
                    </div>
                    """

            html += "</div>"

        html += "</div>"
        return html

    def _render_recommendations_section(self, recommendations: list) -> str:
        """Render recommendations section"""
        if not recommendations:
            return ""

        html = '<div class="section"><h2>✅ Recommendations</h2>'

        for rec in recommendations:
            html += f"""
            <div class="recommendation-card">
                <div class="rec-category">{rec.get("category", "Recommendation")}</div>
                <div class="rec-advice">{rec.get("advice", "")}</div>
            """

            if rec.get("code_snippet"):
                html += f"""
                <div class="code-snippet">{rec.get("code_snippet")}</div>
                """

            # Add financial impact if available
            if rec.get("business_impact"):
                impact = rec["business_impact"]
                gain = impact.get("monthly_gain", 0)
                if gain > 0:
                    html += f"""
                    <div class="gain-impact">
                        <strong>Potential Monthly Gain:</strong> ${gain:,.0f}
                        <br>{impact.get("impact_explanation", "")}
                    </div>
                    """

            html += "</div>"

        html += "</div>"
        return html

    def _render_screenshot_section(self, screenshot_base64: str) -> str:
        """Render screenshot section"""
        if not screenshot_base64:
            return ""

        return f"""
        <div class="section screenshot-section">
            <h2>📸 Website Screenshot</h2>
            <img src="data:image/png;base64,{screenshot_base64}" alt="Website Screenshot" class="screenshot">
        </div>
        """

    def save_audit_result(self, audit_response: dict, url: str) -> str:
        """
        Save audit result as HTML file and return the filepath.
        Returns the relative path to the generated file.
        """
        try:
            domain = self.get_domain_from_url(url)
            filename, sequence_num = self.get_next_filename(domain)
            html_content = self.generate_html(audit_response, url, filename)

            filepath = self.output_dir / filename
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(html_content)

            logger.info(f"Audit result saved: {filepath} (sequence #{sequence_num})")
            return str(filepath)

        except Exception as e:
            logger.error(f"Error saving audit result: {str(e)}")
            raise
