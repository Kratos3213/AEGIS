#!/usr/bin/env python3
"""
Manual HTML report generation from existing JSON
"""

import json
import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from aegis_html_report_generator import generate_aegis_report

def main():
    print("🔄 Loading existing JSON report...")

    # Load the existing JSON report
    json_file = "aegis_autonomous_web_scan_report.json"
    if not os.path.exists(json_file):
        print(f"❌ JSON file not found: {json_file}")
        return

    try:
        with open(json_file, 'r') as f:
            data = json.load(f)

        print("✅ JSON data loaded successfully")
        print(f"📊 Scan summary: {data.get('scan_summary', {})}")

        # Generate HTML report
        print("🎨 Generating HTML report with jelly animations...")
        json_path, html_path = generate_aegis_report(data, "aegis_autonomous_web_scan_report")

        print("✅ HTML report generated!")
        print(f"📄 JSON: {json_path}")
        print(f"🌐 HTML: {html_path}")

        # Verify files exist
        if os.path.exists(json_path):
            print("✅ JSON file exists")
        else:
            print("❌ JSON file not found")

        if os.path.exists(html_path):
            print("✅ HTML file exists")
            # Check file size
            size = os.path.getsize(html_path)
            print(f"📏 HTML file size: {size} bytes")
        else:
            print("❌ HTML file not found")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()