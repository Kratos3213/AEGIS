#!/usr/bin/env python3
"""
AEGIS Autonomous Web Penetration Testing Demo
Uses the AEGIS framework for intelligent web vulnerability assessment
"""

import asyncio
import sys
import os
import json
import aiohttp
from datetime import datetime
from typing import Dict, List, Any, Optional
from urllib.parse import urljoin, urlparse

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.core.aegis_core import AEGISCore, MissionObjective

class AEGISWebScanner:
    """AEGIS-powered autonomous web vulnerability scanner"""

    def __init__(self, target_url: str):
        self.target_url = target_url.rstrip('/')
        self.aegis_agent: Optional[AEGISCore] = None
        self.session: Optional[aiohttp.ClientSession] = None
        self.intelligence: Dict[str, Any] = {}
        self.vulnerabilities_found: List[Dict[str, Any]] = []

    async def initialize_aegis(self):
        """Initialize AEGIS agent with web testing mission"""
        print("🤖 Initializing AEGIS Autonomous Agent...")

        # Create web penetration testing mission
        web_mission = MissionObjective(
            id="web-pentest-demo-001",
            description="Conduct autonomous web application security assessment",
            target=self.target_url,
            priority=1,
            success_criteria=[
                "Identify web application structure",
                "Detect common vulnerabilities (SQLi, XSS, etc.)",
                "Assess security posture",
                "Generate comprehensive security report"
            ],
            ethical_constraints=[
                "Only test authorized targets",
                "Minimize impact on target system",
                "Respect robots.txt and rate limits",
                "Do not attempt data destruction or DoS"
            ],
            created_at=datetime.utcnow()
        )

        # Initialize AEGIS agent
        self.aegis_agent = AEGISCore(
            agent_id="AEGIS-WebScanner-001",
            mission_objectives=[web_mission]
        )

        print("✅ AEGIS Agent initialized for web penetration testing")

    async def initialize_scanner(self):
        """Initialize web scanning components"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={
                'User-Agent': 'AEGIS-Ethical-Scanner/1.0 (Authorized Testing Only)',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Connection': 'keep-alive',
            }
        )
        print(f"🔍 Web scanner initialized for target: {self.target_url}")

    async def run_autonomous_scan(self) -> Dict[str, Any]:
        """Run autonomous web vulnerability assessment using AEGIS"""
        print(f"\n🛡️ AEGIS Autonomous Web Penetration Testing")
        print("=" * 70)
        print(f"Target: {self.target_url}")
        print(f"Agent ID: AEGIS-WebScanner-001")
        print(f"Mission: Web Application Security Assessment")
        print("=" * 70)

        try:
            # Phase 1: Reconnaissance
            await self.phase_reconnaissance()

            # Phase 2: Vulnerability Assessment
            await self.phase_vulnerability_assessment()

            # Phase 3: Intelligence Analysis
            await self.phase_intelligence_analysis()

            # Phase 4: Report Generation
            report = await self.phase_report_generation()

            print(f"\n🎯 Autonomous scan completed successfully")
            print(f"📊 Intelligence gathered: {len(self.intelligence)} items")
            print(f"🚨 Vulnerabilities found: {len(self.vulnerabilities_found)}")

            return report

        except Exception as e:
            print(f"\n❌ Autonomous scan failed: {e}")
            return {"error": str(e)}

        finally:
            if self.session:
                await self.session.close()
            if self.aegis_agent:
                self.aegis_agent.deactivate()

    async def phase_reconnaissance(self):
        """AEGIS Phase 1: Reconnaissance and intelligence gathering"""
        print("\n🔍 PHASE 1: RECONNAISSANCE")
        print("-" * 30)

        # Activate AEGIS agent
        if not self.aegis_agent.activate():
            raise Exception("Failed to activate AEGIS agent")

        # Basic connectivity test
        print("Testing target connectivity...")
        try:
            async with self.session.get(self.target_url) as response:
                self.intelligence["connectivity"] = {
                    "reachable": True,
                    "status_code": response.status,
                    "headers": dict(response.headers),
                    "server": response.headers.get('Server', 'Unknown')
                }
                print(f"✅ Target reachable (HTTP {response.status})")
                print(f"   Server: {response.headers.get('Server', 'Unknown')}")
        except Exception as e:
            self.intelligence["connectivity"] = {
                "reachable": False,
                "error": str(e)
            }
            print(f"❌ Connectivity failed: {e}")
            return

        # Discover application structure
        print("Discovering application structure...")
        await self.discover_endpoints()

        # Gather basic intelligence
        await self.gather_basic_intelligence()

        # Update AEGIS intelligence
        self.aegis_agent.intelligence_reports.append({
            "phase": "reconnaissance",
            "timestamp": datetime.utcnow().isoformat(),
            "findings": self.intelligence
        })

    async def discover_endpoints(self):
        """Discover web application endpoints"""
        common_endpoints = [
            '/', '/index.php', '/index.html', '/login', '/admin', '/api',
            '/dashboard', '/user', '/profile', '/search', '/contact',
            '/register', '/forgot-password', '/api/v1', '/admin/login'
        ]

        discovered = []
        for endpoint in common_endpoints:
            url = urljoin(self.target_url, endpoint)
            try:
                async with self.session.get(url) as response:
                    if response.status == 200:
                        discovered.append({
                            "url": url,
                            "endpoint": endpoint,
                            "status_code": response.status,
                            "content_type": response.headers.get('Content-Type', 'Unknown')
                        })
                        print(f"   📄 Found: {endpoint} (HTTP {response.status})")
            except:
                pass

        self.intelligence["endpoints"] = discovered
        print(f"   📊 Discovered {len(discovered)} accessible endpoints")

    async def gather_basic_intelligence(self):
        """Gather basic web application intelligence"""
        try:
            async with self.session.get(self.target_url) as response:
                content = await response.text()

                # Extract basic info
                intelligence = {
                    "title": self.extract_title(content),
                    "forms": len(self.extract_forms(content)),
                    "links": len(self.extract_links(content)),
                    "technologies": self.detect_technologies(response.headers, content)
                }

                self.intelligence["basic_info"] = intelligence
                print(f"   🧠 Intelligence: {intelligence['title']}")
                print(f"   📝 Forms: {intelligence['forms']}, Links: {intelligence['links']}")

        except Exception as e:
            print(f"   ❌ Intelligence gathering failed: {e}")

    def extract_title(self, content: str) -> str:
        """Extract page title"""
        import re
        match = re.search(r'<title[^>]*>([^<]+)</title>', content, re.IGNORECASE)
        return match.group(1).strip() if match else "No title found"

    def extract_forms(self, content: str) -> List[Dict]:
        """Extract form information"""
        import re
        forms = re.findall(r'<form[^>]*>.*?</form>', content, re.DOTALL | re.IGNORECASE)
        return [{"form_html": form[:100] + "..." if len(form) > 100 else form} for form in forms]

    def extract_links(self, content: str) -> List[str]:
        """Extract links from page"""
        import re
        links = re.findall(r'href=["\']([^"\']+)["\']', content, re.IGNORECASE)
        return links

    def detect_technologies(self, headers: Dict, content: str) -> List[str]:
        """Detect web technologies"""
        technologies = []

        # Check server header
        server = headers.get('Server', '').lower()
        if 'apache' in server:
            technologies.append('Apache')
        elif 'nginx' in server:
            technologies.append('Nginx')
        elif 'iis' in server:
            technologies.append('IIS')

        # Check content for technology signatures
        if 'php' in content.lower():
            technologies.append('PHP')
        if 'asp.net' in content.lower():
            technologies.append('ASP.NET')
        if 'jquery' in content.lower():
            technologies.append('jQuery')
        if 'bootstrap' in content.lower():
            technologies.append('Bootstrap')

        return technologies

    async def phase_vulnerability_assessment(self):
        """AEGIS Phase 2: Vulnerability assessment"""
        print("\n🔎 PHASE 2: VULNERABILITY ASSESSMENT")
        print("-" * 40)

        # Run automated vulnerability tests
        vulnerability_tests = [
            ("SQL Injection", self.test_sql_injection),
            ("Cross-Site Scripting", self.test_xss),
            ("Security Headers", self.test_security_headers),
            ("Form Security", self.test_form_security)
        ]

        for test_name, test_func in vulnerability_tests:
            print(f"Testing {test_name}...")
            try:
                findings = await test_func()
                if findings:
                    self.vulnerabilities_found.extend(findings)
                    print(f"   🚨 Found {len(findings)} {test_name} issues")
                else:
                    print(f"   ✅ No {test_name} issues found")
            except Exception as e:
                print(f"   ❌ {test_name} test failed: {e}")

        # Update AEGIS with findings
        self.aegis_agent.intelligence_reports.append({
            "phase": "vulnerability_assessment",
            "timestamp": datetime.utcnow().isoformat(),
            "vulnerabilities": self.vulnerabilities_found
        })

    async def test_sql_injection(self) -> List[Dict]:
        """Test for SQL injection vulnerabilities"""
        findings = []
        payloads = ["' OR '1'='1", "' UNION SELECT NULL --", "admin' --"]

        test_params = ['id', 'user', 'search', 'query']

        for param in test_params:
            for payload in payloads:
                test_url = f"{self.target_url}?{param}={payload}"
                try:
                    async with self.session.get(test_url) as response:
                        content = await response.text()
                        if any(error in content.lower() for error in ['sql', 'mysql', 'syntax']):
                            findings.append({
                                "type": "SQL Injection",
                                "severity": "High",
                                "url": test_url,
                                "parameter": param,
                                "payload": payload,
                                "evidence": "SQL error in response"
                            })
                            break
                except:
                    pass

        return findings

    async def test_xss(self) -> List[Dict]:
        """Test for XSS vulnerabilities"""
        findings = []
        payload = "<script>alert('AEGIS-XSS-Test')</script>"

        test_params = ['search', 'query', 'comment', 'name']

        for param in test_params:
            test_url = f"{self.target_url}?{param}={payload}"
            try:
                async with self.session.get(test_url) as response:
                    content = await response.text()
                    if payload in content:
                        findings.append({
                            "type": "Cross-Site Scripting",
                            "severity": "High",
                            "url": test_url,
                            "parameter": param,
                            "payload": payload,
                            "evidence": "XSS payload reflected"
                        })
                        break
            except:
                pass

        return findings

    async def test_security_headers(self) -> List[Dict]:
        """Test security headers"""
        findings = []

        try:
            async with self.session.get(self.target_url) as response:
                headers = response.headers

                required_headers = {
                    'X-Frame-Options': 'Clickjacking protection',
                    'X-Content-Type-Options': 'MIME sniffing protection',
                    'Content-Security-Policy': 'XSS protection',
                    'X-XSS-Protection': 'XSS filtering'
                }

                for header, purpose in required_headers.items():
                    if header not in headers:
                        findings.append({
                            "type": "Missing Security Header",
                            "severity": "Medium",
                            "header": header,
                            "purpose": purpose,
                            "evidence": f"Missing {header} header"
                        })

        except Exception as e:
            findings.append({
                "type": "Security Headers Test Error",
                "severity": "Info",
                "error": str(e)
            })

        return findings

    async def test_form_security(self) -> List[Dict]:
        """Test form security"""
        findings = []

        try:
            async with self.session.get(self.target_url) as response:
                content = await response.text()

                # Check for forms without CSRF protection
                import re
                forms = re.findall(r'<form[^>]*>.*?</form>', content, re.DOTALL | re.IGNORECASE)

                for i, form in enumerate(forms):
                    if 'csrf' not in form.lower() and 'token' not in form.lower():
                        findings.append({
                            "type": "CSRF Vulnerability",
                            "severity": "Medium",
                            "form_number": i + 1,
                            "evidence": "Form without CSRF token"
                        })

        except Exception as e:
            findings.append({
                "type": "Form Security Test Error",
                "severity": "Info",
                "error": str(e)
            })

        return findings

    async def phase_intelligence_analysis(self):
        """AEGIS Phase 3: Intelligence analysis"""
        print("\n🧠 PHASE 3: INTELLIGENCE ANALYSIS")
        print("-" * 35)

        # Analyze gathered intelligence
        analysis = {
            "risk_level": self.calculate_risk_level(),
            "attack_vectors": self.identify_attack_vectors(),
            "recommendations": self.generate_recommendations()
        }

        self.intelligence["analysis"] = analysis

        print(f"   📊 Risk Level: {analysis['risk_level']}")
        print(f"   🎯 Attack Vectors: {len(analysis['attack_vectors'])}")
        print(f"   💡 Recommendations: {len(analysis['recommendations'])}")

        # Update AEGIS intelligence
        self.aegis_agent.intelligence_reports.append({
            "phase": "intelligence_analysis",
            "timestamp": datetime.utcnow().isoformat(),
            "analysis": analysis
        })

    def calculate_risk_level(self) -> str:
        """Calculate overall risk level"""
        high_severity = sum(1 for v in self.vulnerabilities_found if v.get('severity') == 'High')
        medium_severity = sum(1 for v in self.vulnerabilities_found if v.get('severity') == 'Medium')

        if high_severity > 2 or (high_severity > 0 and medium_severity > 3):
            return "Critical"
        elif high_severity > 0 or medium_severity > 2:
            return "High"
        elif medium_severity > 0:
            return "Medium"
        else:
            return "Low"

    def identify_attack_vectors(self) -> List[str]:
        """Identify potential attack vectors"""
        vectors = []

        vuln_types = set(v['type'] for v in self.vulnerabilities_found)

        if 'SQL Injection' in vuln_types:
            vectors.append("Database exploitation via SQL injection")
        if 'Cross-Site Scripting' in vuln_types:
            vectors.append("Client-side attacks via XSS")
        if 'CSRF Vulnerability' in vuln_types:
            vectors.append("Unauthorized actions via CSRF")
        if 'Missing Security Header' in vuln_types:
            vectors.append("Browser-based attacks (clickjacking, MIME sniffing)")

        if not vectors:
            vectors.append("No significant attack vectors identified")

        return vectors

    def generate_recommendations(self) -> List[str]:
        """Generate security recommendations"""
        recommendations = []

        vuln_types = set(v['type'] for v in self.vulnerabilities_found)

        if 'SQL Injection' in vuln_types:
            recommendations.append("Implement prepared statements and input validation")
        if 'Cross-Site Scripting' in vuln_types:
            recommendations.append("Implement output encoding and Content Security Policy")
        if 'CSRF Vulnerability' in vuln_types:
            recommendations.append("Add CSRF tokens to all forms")
        if 'Missing Security Header' in vuln_types:
            recommendations.append("Configure security headers (CSP, X-Frame-Options, etc.)")

        if not recommendations:
            recommendations.append("Maintain current security posture and regular testing")

        return recommendations

    async def phase_report_generation(self) -> Dict[str, Any]:
        """AEGIS Phase 4: Report generation"""
        print("\n📋 PHASE 4: REPORT GENERATION")
        print("-" * 30)

        # Get AEGIS status
        status = self.aegis_agent.get_status_report()

        # Generate comprehensive report
        report = {
            "aegis_report": {
                "agent_id": status["agent_id"],
                "mission_completed": True,
                "execution_time": datetime.utcnow().isoformat(),
                "final_status": status
            },
            "scan_summary": {
                "target": self.target_url,
                "scan_type": "Autonomous Web Penetration Testing",
                "total_vulnerabilities": len(self.vulnerabilities_found),
                "intelligence_gathered": len(self.intelligence),
                "risk_assessment": self.intelligence.get("analysis", {}).get("risk_level", "Unknown")
            },
            "intelligence": self.intelligence,
            "vulnerabilities": self.vulnerabilities_found,
            "recommendations": self.intelligence.get("analysis", {}).get("recommendations", []),
            "aegis_actions": self.aegis_agent.action_history
        }

        # Save report in both JSON and HTML formats
        from aegis_html_report_generator import generate_aegis_report
        json_file, html_file = generate_aegis_report(report, "aegis_autonomous_web_scan_report")

        print("   📄 Comprehensive report generated")
        print(f"   💾 JSON report saved to: {json_file}")
        print(f"   🌐 HTML report saved to: {html_file}")

        return report

async def main():
    """Main autonomous web penetration testing demo"""
    print("🛡️ AEGIS Autonomous Web Penetration Testing Demo")
    print("=" * 70)
    print("This demo showcases AEGIS autonomous ethical hacking capabilities")
    print("for web application security assessment.")
    print("=" * 70)

    # Get target URL
    target_url = "http://testphp.vulnweb.com"  # Public demo site for testing
    print(f"Using authorized demo target: {target_url}")
    print("NOTE: This is a public demo site for security testing education")

    # Initialize AEGIS-powered scanner
    scanner = AEGISWebScanner(target_url)

    try:
        # Initialize components
        await scanner.initialize_aegis()
        await scanner.initialize_scanner()

        # Run autonomous scan
        report = await scanner.run_autonomous_scan()

        # Display final summary
        print("\n" + "=" * 70)
        print("🎯 AEGIS AUTONOMOUS SCAN COMPLETE")
        print("=" * 70)

        if "error" not in report:
            summary = report["scan_summary"]
            print(f"Target: {summary['target']}")
            print(f"Risk Level: {summary['risk_assessment']}")
            print(f"Vulnerabilities Found: {summary['total_vulnerabilities']}")
            print(f"Intelligence Items: {summary['intelligence_gathered']}")

            print(f"\n📋 Key Findings:")
            for vuln in report["vulnerabilities"][:5]:  # Show first 5
                print(f"• {vuln['type']} ({vuln['severity']}): {vuln.get('evidence', 'N/A')}")

            if report["recommendations"]:
                print(f"\n💡 Recommendations:")
                for rec in report["recommendations"][:3]:  # Show first 3
                    print(f"• {rec}")

        print(f"\n📄 Full report saved to: aegis_autonomous_web_scan_report.json")

    except KeyboardInterrupt:
        print("\n⏹️ Scan interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()

    # Ethical reminder
    print("\n" + "=" * 70)
    print("🛡️ ETHICAL REMINDER")
    print("=" * 70)
    print("This demonstration shows AEGIS autonomous penetration testing")
    print("Always obtain explicit written permission before testing any system.")
    print("Unauthorized security testing is illegal and unethical.")
    print("=" * 70)

if __name__ == "__main__":
    asyncio.run(main())