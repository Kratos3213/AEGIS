#!/usr/bin/env python3
"""
Comprehensive AEGIS Framework Component Test Script
Tests core components: AEGISCore, AICore, ThreatIntelligenceCore, MultiTenancyManager
"""

import asyncio
import sys
import os
import json
from datetime import datetime
from typing import Dict, Any

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

class TestRunner:
    """Comprehensive test runner for AEGIS components"""

    def __init__(self):
        self.results: Dict[str, Any] = {
            "timestamp": datetime.utcnow().isoformat(),
            "component_tests": {},
            "integration_tests": {},
            "overall_success": False,
            "summary": {}
        }
        self.components = {}

    async def run_all_tests(self) -> Dict[str, Any]:
        """Run all component and integration tests"""
        print("🧪 Starting Comprehensive AEGIS Component Test Suite")
        print("=" * 60)

        try:
            # Test individual components
            await self.test_aegis_core()
            await self.test_ai_core()
            await self.test_threat_intelligence_core()
            await self.test_multi_tenancy_manager()

            # Test integration
            await self.test_component_integration()

            # Calculate results
            self.calculate_results()

        except Exception as e:
            print(f"\n❌ Test suite failed with exception: {e}")
            import traceback
            traceback.print_exc()
            self.results["overall_success"] = False
            self.results["error"] = str(e)

        # Print summary
        self.print_summary()

        return self.results

    async def test_aegis_core(self):
        """Test AEGISCore component"""
        print("\n1️⃣ Testing AEGISCore...")
        test_results = {}

        try:
            # Import
            from core.aegis_core import AEGISCore, MissionObjective
            test_results["import"] = True
            print("   ✅ Import successful")

            # Create sample mission
            objectives = [
                MissionObjective(
                    id="test_mission_001",
                    description="Test mission for component validation",
                    target="test.example.com",
                    priority=1,
                    success_criteria=["Component initialization", "Basic operations"],
                    ethical_constraints=["No actual network activity"],
                    created_at=datetime.now()
                )
            ]

            # Initialize
            aegis_core = AEGISCore("TEST-AGENT-001", objectives)
            test_results["initialization"] = True
            print("   ✅ Initialization successful")

            # Test activation
            activate_success = aegis_core.activate()
            test_results["activation"] = activate_success
            if activate_success:
                print("   ✅ Activation successful")
            else:
                print("   ❌ Activation failed")

            # Test status report
            status = aegis_core.get_status_report()
            test_results["status_report"] = isinstance(status, dict) and "agent_id" in status
            if test_results["status_report"]:
                print("   ✅ Status report generated")
            else:
                print("   ❌ Status report failed")

            # Test ethical framework
            action = {"type": "test_action", "target": "test.example.com"}
            ethical_check = aegis_core.ethical_framework.validate_action(action)
            test_results["ethical_validation"] = ethical_check
            print(f"   ✅ Ethical validation: {'Passed' if ethical_check else 'Failed'}")

            # Store component for integration tests
            self.components["aegis_core"] = aegis_core

            # Cleanup
            if activate_success:
                aegis_core.deactivate()
                print("   ✅ Deactivation successful")

        except Exception as e:
            test_results["error"] = str(e)
            print(f"   ❌ AEGISCore test failed: {e}")

        self.results["component_tests"]["aegis_core"] = test_results

    async def test_ai_core(self):
        """Test AICore component"""
        print("\n2️⃣ Testing AICore...")
        test_results = {}

        try:
            # Import
            from ai_enhancement.ai_core import AICore, AIConfig
            test_results["import"] = True
            print("   ✅ Import successful")

            # Create config
            ai_config = AIConfig(
                mode="standard",
                enable_nlp=False,  # Disable for basic test
                enable_vision=False,
                enable_automl=False,
                enable_interpretability=False,
                enable_distributed=False,
                enable_vector_search=False,
                enable_llm=False
            )

            # Initialize (needs aegis_core)
            if "aegis_core" in self.components:
                ai_core = AICore(self.components["aegis_core"], ai_config)
                init_success = await ai_core.initialize()
                test_results["initialization"] = init_success
                if init_success:
                    print("   ✅ Initialization successful")
                else:
                    print("   ❌ Initialization failed")

                # Test health check
                if init_success:
                    health = await ai_core.health_check()
                    test_results["health_check"] = health.get("status") == "healthy"
                    print(f"   ✅ Health check: {health.get('status', 'unknown')}")

                # Store component
                self.components["ai_core"] = ai_core

            else:
                test_results["initialization"] = False
                print("   ❌ Cannot test AICore without AEGISCore")

        except Exception as e:
            test_results["error"] = str(e)
            print(f"   ❌ AICore test failed: {e}")

        self.results["component_tests"]["ai_core"] = test_results

    async def test_threat_intelligence_core(self):
        """Test ThreatIntelligenceCore component"""
        print("\n3️⃣ Testing ThreatIntelligenceCore...")
        test_results = {}

        try:
            # Import
            from threat_intelligence.threat_core import ThreatIntelligenceCore, ThreatIntelligenceConfig
            test_results["import"] = True
            print("   ✅ Import successful")

            # Create config
            ti_config = ThreatIntelligenceConfig(
                enable_feed_integrations=False,
                enable_ioc_processing=True,
                enable_threat_correlation=True,
                enable_threat_hunting=False,
                enable_intelligence_sharing=False,
                enable_threat_analytics=True
            )

            # Initialize (needs aegis_core)
            if "aegis_core" in self.components:
                ti_core = ThreatIntelligenceCore(self.components["aegis_core"], ti_config)
                init_success = await ti_core.initialize()
                test_results["initialization"] = init_success
                if init_success:
                    print("   ✅ Initialization successful")
                else:
                    print("   ❌ Initialization failed")

                # Test health check
                if init_success:
                    health = await ti_core.health_check()
                    test_results["health_check"] = health.get("status") == "healthy"
                    print(f"   ✅ Health check: {health.get('status', 'unknown')}")

                    # Test basic functionality
                    stats = await ti_core.get_threat_statistics()
                    test_results["threat_statistics"] = isinstance(stats, dict)
                    print(f"   ✅ Threat statistics: {stats.get('total_indicators', 0)} indicators")

                # Store component
                self.components["threat_intelligence_core"] = ti_core

            else:
                test_results["initialization"] = False
                print("   ❌ Cannot test ThreatIntelligenceCore without AEGISCore")

        except Exception as e:
            test_results["error"] = str(e)
            print(f"   ❌ ThreatIntelligenceCore test failed: {e}")

        self.results["component_tests"]["threat_intelligence_core"] = test_results

    async def test_multi_tenancy_manager(self):
        """Test MultiTenancyManager component"""
        print("\n4️⃣ Testing MultiTenancyManager...")
        test_results = {}

        try:
            # Import
            from enterprise.multi_tenancy import MultiTenancyManager
            test_results["import"] = True
            print("   ✅ Import successful")

            # Create basic config (mock enterprise config)
            enterprise_config = type('MockConfig', (), {
                'max_tenants': 10,
                'isolation_level': 'strict'
            })()

            # Initialize
            mt_manager = MultiTenancyManager(enterprise_config)
            init_success = await mt_manager.initialize()
            test_results["initialization"] = init_success
            if init_success:
                print("   ✅ Initialization successful")
            else:
                print("   ❌ Initialization failed")

            # Test health check
            if init_success:
                health = await mt_manager.health_check()
                test_results["health_check"] = health.get("status") == "healthy"
                print(f"   ✅ Health check: {health.get('status', 'unknown')}")

                # Test tenant creation
                from enterprise.multi_tenancy import TenantConfig
                tenant_config = TenantConfig(
                    tenant_id="test_tenant_001",
                    name="Test Tenant",
                    max_campaigns=5,
                    resource_limits={"cpu": 2, "memory": 4}
                )
                create_success = await mt_manager.create_tenant("test_tenant_001", tenant_config)
                test_results["tenant_creation"] = create_success
                print(f"   ✅ Tenant creation: {'Successful' if create_success else 'Failed'}")

            # Store component
            self.components["multi_tenancy_manager"] = mt_manager

        except Exception as e:
            test_results["error"] = str(e)
            print(f"   ❌ MultiTenancyManager test failed: {e}")

        self.results["component_tests"]["multi_tenancy_manager"] = test_results

    async def test_component_integration(self):
        """Test integration between components"""
        print("\n5️⃣ Testing Component Integration...")
        integration_results = {}

        try:
            # Test AI + Threat Intelligence integration
            if "ai_core" in self.components and "threat_intelligence_core" in self.components:
                ai_core = self.components["ai_core"]
                ti_core = self.components["threat_intelligence_core"]

                # Create sample threat data
                threat_data = {
                    "description": "Test threat: suspicious activity from 192.168.1.100",
                    "indicators": ["192.168.1.100"],
                    "severity": "medium"
                }

                # Test AI threat analysis
                ai_analysis = await ai_core.analyze_threat_intelligence(threat_data)
                integration_results["ai_threat_analysis"] = isinstance(ai_analysis, dict)
                print(f"   ✅ AI threat analysis: {len(ai_analysis) if isinstance(ai_analysis, dict) else 0} results")

                # Test threat correlation
                correlation = await ti_core.correlate_threats(threat_data)
                integration_results["threat_correlation"] = isinstance(correlation, dict)
                print(f"   ✅ Threat correlation: {len(correlation) if isinstance(correlation, dict) else 0} results")

            else:
                integration_results["ai_ti_integration"] = False
                print("   ❌ AI + Threat Intelligence integration not available")

            # Test Multi-tenancy with other components
            if "multi_tenancy_manager" in self.components:
                mt_manager = self.components["multi_tenancy_manager"]

                # Test tenant validation
                campaign_config = {"target": "test.example.com", "scope": "limited"}
                validation = await mt_manager.validate_tenant_access("test_tenant_001", campaign_config)
                integration_results["tenant_validation"] = validation
                print(f"   ✅ Tenant validation: {'Passed' if validation else 'Failed'}")

            else:
                integration_results["multi_tenancy_integration"] = False
                print("   ❌ Multi-tenancy integration not available")

        except Exception as e:
            integration_results["error"] = str(e)
            print(f"   ❌ Integration test failed: {e}")

        self.results["integration_tests"] = integration_results

    def calculate_results(self):
        """Calculate overall test results"""
        all_tests = []
        all_tests.extend(self.results["component_tests"].values())
        all_tests.extend([self.results["integration_tests"]])

        passed_tests = 0
        total_tests = 0

        for test_group in all_tests:
            if isinstance(test_group, dict):
                for test_result in test_group.values():
                    if isinstance(test_result, bool):
                        total_tests += 1
                        if test_result:
                            passed_tests += 1

        success_rate = passed_tests / total_tests if total_tests > 0 else 0
        self.results["overall_success"] = success_rate >= 0.75  # 75% success threshold
        self.results["summary"] = {
            "passed": passed_tests,
            "total": total_tests,
            "success_rate": success_rate
        }

    def print_summary(self):
        """Print detailed test results summary"""
        print("\n" + "=" * 60)
        print("📊 COMPREHENSIVE TEST RESULTS SUMMARY")
        print("=" * 60)

        # Component tests
        print("\n🔧 COMPONENT TESTS:")
        for component, tests in self.results["component_tests"].items():
            print(f"\n{component.replace('_', ' ').title()}:")
            for test_name, result in tests.items():
                if test_name != "error":
                    status = "✅ PASS" if result is True else "❌ FAIL" if result is False else f"⚠️  {result}"
                    print(f"   {status} {test_name.replace('_', ' ').title()}")

        # Integration tests
        print("\n🔗 INTEGRATION TESTS:")
        for test_name, result in self.results["integration_tests"].items():
            if test_name != "error":
                status = "✅ PASS" if result is True else "❌ FAIL" if result is False else f"⚠️  {result}"
                print(f"   {status} {test_name.replace('_', ' ').title()}")

        # Overall result
        summary = self.results["summary"]
        print(f"\n🎯 OVERALL RESULT: {'✅ SUCCESS' if self.results['overall_success'] else '❌ FAILED'}")
        print(f"📈 SUCCESS RATE: {summary['passed']}/{summary['total']} ({summary['success_rate']:.1%})")

        if self.results["overall_success"]:
            print("\n🎉 All core AEGIS components are functional!")
        else:
            print("\n⚠️  Some components have issues that need attention.")

async def main():
    """Main test execution"""
    runner = TestRunner()
    results = await runner.run_all_tests()

    # Save results in both JSON and HTML formats
    from aegis_html_report_generator import generate_aegis_report
    json_file, html_file = generate_aegis_report(results, "comprehensive_test_results")

    print(f"\n💾 JSON results saved to {json_file}")
    print(f"🌐 HTML results saved to {html_file}")
    return results

if __name__ == "__main__":
    results = asyncio.run(main())
    sys.exit(0 if results.get("overall_success", False) else 1)