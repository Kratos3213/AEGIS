#!/usr/bin/env python3
"""
Comprehensive AEGIS Framework Test Suite
Tests core functionality of all major components
"""

import asyncio
import sys
import os
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

async def test_core_functionality():
    """Test core AEGIS functionality"""
    print("🧪 Starting Comprehensive AEGIS Test Suite")
    print("=" * 50)

    results = {
        "timestamp": datetime.utcnow().isoformat(),
        "tests": {},
        "overall_success": False
    }

    try:
        # Test 1: Core System
        print("\n1️⃣ Testing Core System...")
        from core.aegis_core import AEGISCore

        core = AEGISCore()
        results["tests"]["core_initialization"] = True
        print("   ✅ AEGISCore initialized")

        # Test core health check
        health = await core.health_check()
        results["tests"]["core_health"] = health.get("status") == "healthy"
        print(f"   ✅ Core health check: {health.get('status')}")

        # Test 2: AI Enhancement
        print("\n2️⃣ Testing AI Enhancement...")
        from ai_enhancement import AICore

        ai_config = {
            "mode": "standard",
            "enable_nlp": True,
            "enable_vision": False,  # Disable for testing
            "enable_automl": False,  # Disable for testing
            "enable_interpretability": False,  # Disable for testing
            "enable_distributed": False,  # Disable for testing
            "enable_vector_search": False  # Disable for testing
        }

        ai_core = AICore(core, ai_config)
        ai_init_success = await ai_core.initialize()
        results["tests"]["ai_initialization"] = ai_init_success
        print(f"   ✅ AI Core initialized: {ai_init_success}")

        if ai_init_success:
            ai_health = await ai_core.health_check()
            results["tests"]["ai_health"] = ai_health.get("status") == "healthy"
            print(f"   ✅ AI health check: {ai_health.get('status')}")

        # Test 3: Threat Intelligence
        print("\n3️⃣ Testing Threat Intelligence...")
        from threat_intelligence import ThreatIntelligenceCore, ThreatIntelligenceConfig

        ti_config = ThreatIntelligenceConfig(
            enable_feed_integrations=False,  # Disable external feeds for testing
            enable_ioc_processing=True,
            enable_threat_correlation=True,
            enable_threat_hunting=False,  # Disable for testing
            enable_intelligence_sharing=False,  # Disable for testing
            enable_threat_analytics=True
        )

        ti_core = ThreatIntelligenceCore(core, ti_config)
        ti_init_success = await ti_core.initialize()
        results["tests"]["threat_intelligence_initialization"] = ti_init_success
        print(f"   ✅ Threat Intelligence initialized: {ti_init_success}")

        if ti_init_success:
            ti_health = await ti_core.health_check()
            results["tests"]["threat_intelligence_health"] = ti_health.get("status") == "healthy"
            print(f"   ✅ Threat Intelligence health: {ti_health.get('status')}")

            # Test basic threat statistics
            stats = await ti_core.get_threat_statistics()
            results["tests"]["threat_statistics"] = isinstance(stats, dict)
            print(f"   ✅ Threat statistics retrieved: {stats.get('total_indicators', 0)} indicators")

        # Test 4: Enterprise Features
        print("\n4️⃣ Testing Enterprise Features...")
        from enterprise import MultiTenancyManager

        multi_tenant = MultiTenancyManager(core)
        mt_init_success = await multi_tenant.initialize()
        results["tests"]["enterprise_initialization"] = mt_init_success
        print(f"   ✅ Enterprise features initialized: {mt_init_success}")

        # Test 5: Integration Test
        print("\n5️⃣ Testing Component Integration...")

        # Test AI-Threat Intelligence integration
        if ai_init_success and ti_init_success:
            # Create a sample threat scenario
            threat_data = {
                "description": "Suspicious network activity detected from IP 192.168.1.100",
                "indicators": ["192.168.1.100"],
                "severity": "medium"
            }

            # Test AI threat analysis
            ai_analysis = await ai_core.analyze_threat_intelligence(threat_data)
            results["tests"]["ai_threat_analysis"] = isinstance(ai_analysis, dict)
            print(f"   ✅ AI threat analysis completed: {len(ai_analysis.get('insights', []))} insights")

            # Test threat correlation
            correlation_result = await ti_core.correlate_threats(threat_data)
            results["tests"]["threat_correlation"] = isinstance(correlation_result, dict)
            print(f"   ✅ Threat correlation completed: {len(correlation_result.get('correlations', []))} correlations")

        # Test 6: Configuration Validation
        print("\n6️⃣ Testing Configuration...")
        try:
            with open('config.json', 'r') as f:
                config = json.load(f)
            results["tests"]["config_validation"] = isinstance(config, dict) and 'framework' in config
            print("   ✅ Configuration file valid")
        except Exception as e:
            results["tests"]["config_validation"] = False
            print(f"   ❌ Configuration validation failed: {e}")

        # Test 7: Requirements Check
        print("\n7️⃣ Testing Dependencies...")
        try:
            import aiohttp
            import fastapi
            import uvicorn
            results["tests"]["core_dependencies"] = True
            print("   ✅ Core dependencies available")
        except ImportError as e:
            results["tests"]["core_dependencies"] = False
            print(f"   ❌ Missing core dependencies: {e}")

        # Calculate overall success
        passed_tests = sum(1 for result in results["tests"].values() if result)
        total_tests = len(results["tests"])
        success_rate = passed_tests / total_tests if total_tests > 0 else 0

        results["overall_success"] = success_rate >= 0.8  # 80% success threshold
        results["summary"] = {
            "passed": passed_tests,
            "total": total_tests,
            "success_rate": success_rate
        }

        # Cleanup
        print("\n🧹 Cleaning up...")
        cleanup_tasks = []
        if ai_init_success:
            cleanup_tasks.append(ai_core.shutdown())
        if ti_init_success:
            cleanup_tasks.append(ti_core.shutdown())
        if mt_init_success:
            cleanup_tasks.append(multi_tenant.shutdown())

        if cleanup_tasks:
            await asyncio.gather(*cleanup_tasks, return_exceptions=True)

        print("   ✅ Cleanup completed")

    except Exception as e:
        print(f"\n❌ Test suite failed with exception: {e}")
        import traceback
        traceback.print_exc()
        results["overall_success"] = False
        results["error"] = str(e)

    # Print results
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 50)

    for test_name, passed in results["tests"].items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} {test_name.replace('_', ' ').title()}")

    print(f"\n🎯 Overall Result: {'✅ SUCCESS' if results['overall_success'] else '❌ FAILED'}")
    print(f"📈 Success Rate: {results['summary']['passed']}/{results['summary']['total']} ({results['summary']['success_rate']:.1%})")

    if results["overall_success"]:
        print("\n🎉 AEGIS Framework is functional and ready for development!")
        print("   Note: Some features may require external services (APIs, databases) for full functionality.")
    else:
        print("\n⚠️  AEGIS Framework has issues that need to be addressed before production use.")

    return results

if __name__ == "__main__":
    results = asyncio.run(test_core_functionality())

    # Save results to file
    with open('test_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)

    sys.exit(0 if results.get("overall_success", False) else 1)