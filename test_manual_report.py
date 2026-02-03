#!/usr/bin/env python3
"""
Test script to manually generate AEGIS reports
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from aegis_html_report_generator import generate_aegis_report

# Sample data for testing
test_data = {
    "scan_summary": {
        "target": "http://example.com",
        "agent": "AEGIS-WebScanner-001",
        "timestamp": "2026-02-03T11:57:44Z",
        "total_vulnerabilities": 3,
        "intelligence_gathered": 15,
        "risk_assessment": "Medium"
    },
    "intelligence": {
        "analysis": {
            "risk_level": "Medium",
            "recommendations": [
                "Implement input validation",
                "Use prepared statements",
                "Enable HTTPS"
            ]
        }
    },
    "vulnerabilities": [
        {
            "type": "SQL Injection",
            "severity": "High",
            "evidence": "Vulnerable parameter detected"
        },
        {
            "type": "XSS",
            "severity": "Medium",
            "evidence": "Script injection possible"
        }
    ],
    "recommendations": [
        "Implement input validation",
        "Use prepared statements",
        "Enable HTTPS"
    ],
    "aegis_actions": [
        "Reconnaissance completed",
        "Vulnerability scan finished"
    ]
}

if __name__ == "__main__":
    print("🧪 Testing AEGIS dual-format report generation...")

    try:
        json_file, html_file = generate_aegis_report(test_data, "manual_test_report")

        print("✅ Reports generated successfully!")
        print(f"📄 JSON: {json_file}")
        print(f"🌐 HTML: {html_file}")

        # Check if files exist
        if os.path.exists(json_file):
            print("✅ JSON file exists")
        else:
            print("❌ JSON file not found")

        if os.path.exists(html_file):
            print("✅ HTML file exists")
        else:
            print("❌ HTML file not found")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()