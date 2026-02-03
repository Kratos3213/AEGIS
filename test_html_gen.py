#!/usr/bin/env python3
"""
Test HTML Report Generation
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from aegis_html_report_generator import generate_aegis_report

# Test data
test_data = {
    "aegis_report": {
        "agent_id": "Test-Agent",
        "mission_completed": True,
        "execution_time": "2026-02-03T12:00:00",
        "final_status": {"status": "completed"}
    },
    "scan_summary": {
        "target": "test.example.com",
        "scan_type": "Test Scan",
        "total_vulnerabilities": 2,
        "intelligence_gathered": 5,
        "risk_assessment": "Medium"
    },
    "vulnerabilities": [
        {"type": "Test Vuln 1", "severity": "High", "description": "Test vulnerability"},
        {"type": "Test Vuln 2", "severity": "Medium", "description": "Another test"}
    ],
    "recommendations": ["Fix the issues", "Test regularly"]
}

print("Testing HTML report generation...")
json_file, html_file = generate_aegis_report(test_data, "test_report")
print(f"Success! Generated: {json_file} and {html_file}")