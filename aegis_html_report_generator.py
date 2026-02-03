#!/usr/bin/env python3
"""
AEGIS HTML Report Generator
Converts JSON reports to animated HTML format with jelly animations
"""

import json
import os
from datetime import datetime
from typing import Dict, Any, Optional
import base64

class AEGISHTMLReportGenerator:
    """Generates animated HTML reports from AEGIS JSON data"""

    def __init__(self):
        self.css_styles = self._get_css_styles()
        self.js_animations = self._get_js_animations()

    def _get_css_styles(self) -> str:
        """Get CSS styles with jelly animations"""
        return """
        <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
            color: #e0e0e0;
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            padding: 30px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }

        .header {
            text-align: center;
            margin-bottom: 40px;
            animation: jelly-bounce 2s ease-in-out;
        }

        .logo {
            font-size: 3.5em;
            font-weight: bold;
            background: linear-gradient(45deg, #00ff88, #00aaff, #ff0088);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 10px;
            animation: jelly-pulse 3s ease-in-out infinite;
        }

        .subtitle {
            font-size: 1.2em;
            color: #b0b0b0;
            margin-bottom: 20px;
        }

        .timestamp {
            color: #888;
            font-size: 0.9em;
        }

        .section {
            margin-bottom: 40px;
            background: rgba(255, 255, 255, 0.03);
            border-radius: 15px;
            padding: 25px;
            border: 1px solid rgba(255, 255, 255, 0.05);
            animation: jelly-slide-in 1s ease-out;
            animation-fill-mode: both;
        }

        .section:nth-child(1) { animation-delay: 0.1s; }
        .section:nth-child(2) { animation-delay: 0.2s; }
        .section:nth-child(3) { animation-delay: 0.3s; }
        .section:nth-child(4) { animation-delay: 0.4s; }
        .section:nth-child(5) { animation-delay: 0.5s; }

        .section-title {
            font-size: 1.8em;
            font-weight: bold;
            color: #00ff88;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .section-title::before {
            content: "🛡️";
            animation: jelly-rotate 2s ease-in-out infinite;
        }

        .metric-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .metric-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.3s ease;
            animation: jelly-scale 0.8s ease-out;
            animation-fill-mode: both;
        }

        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(0, 255, 136, 0.2);
        }

        .metric-value {
            font-size: 2.5em;
            font-weight: bold;
            color: #00ff88;
            margin-bottom: 5px;
            animation: jelly-count 2s ease-out;
        }

        .metric-label {
            color: #b0b0b0;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .vulnerability-list {
            list-style: none;
            padding: 0;
        }

        .vulnerability-item {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 10px;
            border-left: 4px solid #ff4444;
            animation: jelly-slide-right 0.6s ease-out;
            animation-fill-mode: both;
        }

        .vulnerability-item.high { border-left-color: #ff4444; }
        .vulnerability-item.medium { border-left-color: #ffaa00; }
        .vulnerability-item.low { border-left-color: #00aaff; }
        .vulnerability-item.info { border-left-color: #888888; }

        .vulnerability-title {
            font-weight: bold;
            color: #ffffff;
            margin-bottom: 5px;
        }

        .vulnerability-details {
            color: #b0b0b0;
            font-size: 0.9em;
        }

        .recommendation-list {
            display: grid;
            gap: 15px;
        }

        .recommendation-item {
            background: linear-gradient(135deg, rgba(0, 255, 136, 0.1), rgba(0, 170, 255, 0.1));
            border-radius: 10px;
            padding: 15px;
            border: 1px solid rgba(0, 255, 136, 0.2);
            animation: jelly-fade-in 1s ease-out;
            animation-fill-mode: both;
        }

        .recommendation-item::before {
            content: "💡";
            margin-right: 10px;
            animation: jelly-bounce 1s ease-in-out infinite;
        }

        .status-indicator {
            display: inline-block;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 8px;
            animation: jelly-pulse 2s ease-in-out infinite;
        }

        .status-success { background: #00ff88; }
        .status-warning { background: #ffaa00; }
        .status-error { background: #ff4444; }
        .status-info { background: #00aaff; }

        .progress-bar {
            width: 100%;
            height: 8px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 4px;
            overflow: hidden;
            margin: 10px 0;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #00ff88, #00aaff);
            border-radius: 4px;
            animation: jelly-progress 2s ease-out;
        }

        .footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            color: #888;
            font-size: 0.9em;
        }

        /* Jelly Animations */
        @keyframes jelly-bounce {
            0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
            40% { transform: translateY(-10px); }
            60% { transform: translateY(-5px); }
        }

        @keyframes jelly-pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }

        @keyframes jelly-slide-in {
            0% { opacity: 0; transform: translateX(-50px); }
            100% { opacity: 1; transform: translateX(0); }
        }

        @keyframes jelly-slide-right {
            0% { opacity: 0; transform: translateX(-30px); }
            100% { opacity: 1; transform: translateX(0); }
        }

        @keyframes jelly-scale {
            0% { opacity: 0; transform: scale(0.8); }
            100% { opacity: 1; transform: scale(1); }
        }

        @keyframes jelly-rotate {
            0%, 100% { transform: rotate(0deg); }
            25% { transform: rotate(5deg); }
            75% { transform: rotate(-5deg); }
        }

        @keyframes jelly-fade-in {
            0% { opacity: 0; transform: translateY(20px); }
            100% { opacity: 1; transform: translateY(0); }
        }

        @keyframes jelly-count {
            0% { transform: scale(0.5); opacity: 0; }
            50% { transform: scale(1.2); }
            100% { transform: scale(1); opacity: 1; }
        }

        @keyframes jelly-progress {
            0% { width: 0%; }
            100% { width: var(--progress-width); }
        }

        /* Responsive Design */
        @media (max-width: 768px) {
            .container {
                padding: 20px;
            }

            .logo {
                font-size: 2.5em;
            }

            .metric-grid {
                grid-template-columns: 1fr;
            }

            .section-title {
                font-size: 1.5em;
            }
        }
        </style>
        """

    def _get_js_animations(self) -> str:
        """Get JavaScript for enhanced animations"""
        return """
        <script>
        // Jelly animation enhancements
        document.addEventListener('DOMContentLoaded', function() {
            // Add hover effects to cards
            const cards = document.querySelectorAll('.metric-card, .vulnerability-item, .recommendation-item');
            cards.forEach(card => {
                card.addEventListener('mouseenter', function() {
                    this.style.transform = 'scale(1.02) translateY(-2px)';
                });
                card.addEventListener('mouseleave', function() {
                    this.style.transform = 'scale(1) translateY(0)';
                });
            });

            // Animate progress bars
            const progressBars = document.querySelectorAll('.progress-fill');
            progressBars.forEach(bar => {
                const width = bar.style.width;
                bar.style.width = '0%';
                setTimeout(() => {
                    bar.style.width = width;
                }, 500);
            });

            // Add click effects
            const sections = document.querySelectorAll('.section');
            sections.forEach((section, index) => {
                section.addEventListener('click', function() {
                    this.style.transform = 'scale(0.98)';
                    setTimeout(() => {
                        this.style.transform = 'scale(1)';
                    }, 150);
                });
            });

            // Typing effect for title
            const title = document.querySelector('.logo');
            if (title) {
                const text = title.textContent;
                title.textContent = '';
                let i = 0;
                const timer = setInterval(() => {
                    if (i < text.length) {
                        title.textContent += text.charAt(i);
                        i++;
                    } else {
                        clearInterval(timer);
                    }
                }, 100);
            }
        });

        // Add scroll animations
        window.addEventListener('scroll', function() {
            const sections = document.querySelectorAll('.section');
            const scrollTop = window.pageYOffset;

            sections.forEach((section, index) => {
                const offset = section.offsetTop - window.innerHeight + 100;
                if (scrollTop > offset) {
                    section.style.opacity = '1';
                    section.style.transform = 'translateY(0)';
                }
            });
        });
        </script>
        """

    def generate_html_report(self, json_data: Dict[str, Any], output_file: str) -> str:
        """Generate HTML report from JSON data"""
        html_content = self._build_html_structure(json_data)
        output_path = output_file.replace('.json', '.html')

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

        print(f"📄 HTML report saved to: {output_path}")
        return output_path

    def _build_html_structure(self, data: Dict[str, Any]) -> str:
        """Build the complete HTML structure"""
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AEGIS Security Report</title>
    {self.css_styles}
</head>
<body>
    <div class="container">
        {self._build_header(data)}
        {self._build_summary_section(data)}
        {self._build_vulnerabilities_section(data)}
        {self._build_recommendations_section(data)}
        {self._build_technical_details_section(data)}
        {self._build_footer()}
    </div>
    {self.js_animations}
</body>
</html>"""
        return html

    def _build_header(self, data: Dict[str, Any]) -> str:
        """Build the report header"""
        aegis_report = data.get('aegis_report', {})
        scan_summary = data.get('scan_summary', {})

        return f"""
        <div class="header">
            <div class="logo">AEGIS</div>
            <div class="subtitle">Autonomous Ethical Goal-driven Intelligent Simulator</div>
            <div class="timestamp">Report Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}</div>
            <div class="timestamp">Target: {scan_summary.get('target', 'Unknown')}</div>
            <div class="timestamp">Agent: {aegis_report.get('agent_id', 'Unknown')}</div>
        </div>
        """

    def _build_summary_section(self, data: Dict[str, Any]) -> str:
        """Build the summary section with metrics"""
        scan_summary = data.get('scan_summary', {})
        intelligence = data.get('intelligence', {})

        # Calculate risk level color
        risk_level = scan_summary.get('risk_assessment', 'Unknown')
        risk_color = {
            'Critical': '#ff4444',
            'High': '#ffaa00',
            'Medium': '#00aaff',
            'Low': '#00ff88',
            'Unknown': '#888888'
        }.get(risk_level, '#888888')

        html = f"""
        <div class="section">
            <div class="section-title">📊 Executive Summary</div>
            <div class="metric-grid">
                <div class="metric-card">
                    <div class="metric-value">{scan_summary.get('total_vulnerabilities', 0)}</div>
                    <div class="metric-label">Total Vulnerabilities</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value" style="color: {risk_color}">{risk_level}</div>
                    <div class="metric-label">Risk Assessment</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{intelligence.get('basic_info', {}).get('forms', 0)}</div>
                    <div class="metric-label">Forms Detected</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{intelligence.get('basic_info', {}).get('links', 0)}</div>
                    <div class="metric-label">Links Analyzed</div>
                </div>
            </div>
        </div>
        """

        return html

    def _build_vulnerabilities_section(self, data: Dict[str, Any]) -> str:
        """Build the vulnerabilities section"""
        vulnerabilities = data.get('vulnerabilities', [])

        html = """
        <div class="section">
            <div class="section-title">🚨 Vulnerabilities Found</div>
        """

        if not vulnerabilities:
            html += '<p style="color: #00ff88; text-align: center; padding: 20px;">No critical vulnerabilities detected!</p>'
        else:
            html += '<ul class="vulnerability-list">'
            for vuln in vulnerabilities:
                severity = vuln.get('severity', 'info').lower()
                html += f"""
                <li class="vulnerability-item {severity}">
                    <div class="vulnerability-title">{vuln.get('type', 'Unknown')} ({vuln.get('severity', 'Unknown')})</div>
                    <div class="vulnerability-details">
                        {vuln.get('description', 'No description available')}
                    </div>
                </li>
                """
            html += '</ul>'

        html += '</div>'
        return html

    def _build_recommendations_section(self, data: Dict[str, Any]) -> str:
        """Build the recommendations section"""
        recommendations = data.get('recommendations', [])

        html = """
        <div class="section">
            <div class="section-title">💡 Security Recommendations</div>
            <div class="recommendation-list">
        """

        if not recommendations:
            html += '<p style="color: #888; text-align: center; padding: 20px;">No specific recommendations available.</p>'
        else:
            for rec in recommendations:
                html += f"""
                <div class="recommendation-item">
                    {rec}
                </div>
                """

        html += '</div></div>'
        return html

    def _build_technical_details_section(self, data: Dict[str, Any]) -> str:
        """Build the technical details section"""
        intelligence = data.get('intelligence', {})
        connectivity = intelligence.get('connectivity', {})
        basic_info = intelligence.get('basic_info', {})

        html = """
        <div class="section">
            <div class="section-title">🔧 Technical Details</div>
        """

        # Server Information
        html += f"""
        <div style="margin-bottom: 20px;">
            <h4 style="color: #00ff88; margin-bottom: 10px;">Server Information</h4>
            <p><strong>Server:</strong> {connectivity.get('server', 'Unknown')}</p>
            <p><strong>Status Code:</strong> {connectivity.get('status_code', 'Unknown')}</p>
            <p><strong>Technology Stack:</strong> {', '.join(basic_info.get('technologies', []))}</p>
        </div>
        """

        # Application Structure
        html += f"""
        <div style="margin-bottom: 20px;">
            <h4 style="color: #00ff88; margin-bottom: 10px;">Application Structure</h4>
            <p><strong>Title:</strong> {basic_info.get('title', 'Unknown')}</p>
            <p><strong>Forms:</strong> {basic_info.get('forms', 0)}</p>
            <p><strong>Links:</strong> {basic_info.get('links', 0)}</p>
        </div>
        """

        # Intelligence Summary
        analysis = intelligence.get('analysis', {})
        if analysis:
            html += f"""
            <div style="margin-bottom: 20px;">
                <h4 style="color: #00ff88; margin-bottom: 10px;">AEGIS Intelligence Analysis</h4>
                <p><strong>Risk Level:</strong> <span style="color: {'#ff4444' if analysis.get('risk_level') == 'Critical' else '#ffaa00' if analysis.get('risk_level') == 'High' else '#00aaff'}">{analysis.get('risk_level', 'Unknown')}</span></p>
                <p><strong>Attack Vectors:</strong> {len(analysis.get('attack_vectors', []))}</p>
            </div>
            """

        html += '</div>'
        return html

    def _build_footer(self) -> str:
        """Build the report footer"""
        return """
        <div class="footer">
            <p>Generated by AEGIS - Autonomous Ethical Goal-driven Intelligent Simulator</p>
            <p>This report is for authorized security testing purposes only.</p>
            <p>© 2026 AEGIS Framework - Ethical Security Testing</p>
        </div>
        """

def save_report_in_both_formats(json_data: Dict[str, Any], base_filename: str) -> tuple[str, str]:
    """
    Save report in both JSON and HTML formats

    Args:
        json_data: The report data as a dictionary
        base_filename: Base filename (without extension)

    Returns:
        Tuple of (json_file_path, html_file_path)
    """
    # Save JSON report
    json_file = f"{base_filename}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2, default=str)
    print(f"💾 JSON report saved to: {json_file}")

    # Generate and save HTML report
    html_generator = AEGISHTMLReportGenerator()
    html_file = html_generator.generate_html_report(json_data, json_file)

    return json_file, html_file

# Convenience function for easy integration
def generate_aegis_report(json_data: Dict[str, Any], filename: str = "aegis_report") -> tuple[str, str]:
    """
    Generate AEGIS report in both JSON and HTML formats

    Args:
        json_data: Report data dictionary
        filename: Base filename for the reports

    Returns:
        Tuple of (json_path, html_path)
    """
    return save_report_in_both_formats(json_data, filename)

if __name__ == "__main__":
    # Example usage
    sample_data = {
        "aegis_report": {
            "agent_id": "AEGIS-WebScanner-001",
            "mission_completed": True,
            "execution_time": "2026-02-03T11:50:56.840336",
            "final_status": {
                "agent_id": "AEGIS-WebScanner-001",
                "state": "reconnaissance",
                "threat_level": "low",
                "is_active": True,
                "current_mission": None,
                "intelligence_reports_count": 3,
                "actions_executed": 0,
                "ethical_violations": 0,
                "uptime": -9.5367431640625e-07
            }
        },
        "scan_summary": {
            "target": "http://example.com",
            "scan_type": "Autonomous Web Penetration Testing",
            "total_vulnerabilities": 5,
            "intelligence_gathered": 4,
            "risk_assessment": "High"
        },
        "vulnerabilities": [
            {
                "type": "SQL Injection",
                "severity": "High",
                "description": "SQL injection vulnerability detected"
            }
        ],
        "recommendations": [
            "Implement input validation",
            "Use prepared statements"
        ]
    }

    json_file, html_file = generate_aegis_report(sample_data, "sample_aegis_report")
    print(f"Reports generated: {json_file}, {html_file}")