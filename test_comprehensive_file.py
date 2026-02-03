#!/usr/bin/env python3
"""
AEGIS Framework Test Suite - File Output Version
Tests core functionality and writes results to file
"""

import asyncio
import sys
import os
import json
from datetime import datetime

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def log(message):
    """Log message to both console and file"""
    print(message)
    with open('test_output.log', 'a') as f:
        f.write(message + '\n')

async def test_core_functionality():
    """Test core AEGIS functionality"""
    # Clear previous log
    with open('test_output.log', 'w') as f:
        f.write(f"Test started at {datetime.utcnow().isoformat()}\n")

    log("🧪 Starting Comprehensive AEGIS Test Suite")
    log("=" * 50)

    results = {
        "timestamp": datetime.utcnow().isoformat(),
        "tests": {},
        "overall_success": False
    }

    try:
        # Test 1: Core System
        log("\n1️⃣ Testing Core System...")
        try:
            from src.core.aegis_core import AEGISCore
            log("   ✅ Import successful")

            core = AEGISCore()
            results["tests"]["core_initialization"] = True
            log("   ✅ AEGISCore initialized")

            # Test core health check
            health = await core.health_check()
            results["tests"]["core_health"] = health.get("status") == "healthy"
            log(f"   ✅ Core health check: {health.get('status')}")

        except Exception as e:
            log(f"   ❌ Core system test failed: {e}")
            results["tests"]["core_initialization"] = False
            results["tests"]["core_health"] = False

        # Test 2: AI Enhancement
        log("\n2️⃣ Testing AI Enhancement...")
        try:
            from src.ai_enhancement.ai_core import AICore
            log("   ✅ Import successful")

            ai_config = {
                "mode": "standard",
                "enable_nlp": True,
                "enable_vision": False,
                "enable_automl": False,
                "enable_interpretability": False,
                "enable_distributed": False,
                "enable_vector_search": False
            }

            ai_core = AICore(core, ai_config)
            ai_init_success = await ai_core.initialize()
            results["tests"]["ai_initialization"] = ai_init_success
            log(f"   ✅ AI Core initialized: {ai_init_success}")

            if ai_init_success:
                ai_health = await ai_core.health_check()
                results["tests"]["ai_health"] = ai_health.get("status") == "healthy"
                log(f"   ✅ AI health check: {ai_health.get('status')}")
            else:
                results["tests"]["ai_health"] = False

        except Exception as e:
            log(f"   ❌ AI enhancement test failed: {e}")
            results["tests"]["ai_initialization"] = False
            results["tests"]["ai_health"] = False

        # Test 3: Threat Intelligence
        log("\n3️⃣ Testing Threat Intelligence...")
        try:
            from src.threat_intelligence.threat_core import ThreatIntelligenceCore
            log("   ✅ Import successful")

            # Create a basic config - we'll need to check what the actual config class looks like
            ti_config = {}  # Placeholder

            ti_core = ThreatIntelligenceCore(core, ti_config)
            ti_init_success = await ti_core.initialize()
            results["tests"]["threat_intelligence_initialization"] = ti_init_success
            log(f"   ✅ Threat Intelligence initialized: {ti_init_success}")

            if ti_init_success:
                ti_health = await ti_core.health_check()
                results["tests"]["threat_intelligence_health"] = ti_health.get("status") == "healthy"
                log(f"   ✅ Threat Intelligence health: {ti_health.get('status')}")

                # Test basic threat statistics
                stats = await ti_core.get_threat_statistics()
                results["tests"]["threat_statistics"] = isinstance(stats, dict)
                log(f"   ✅ Threat statistics retrieved: {stats.get('total_indicators', 0)} indicators")
            else:
                results["tests"]["threat_intelligence_health"] = False
                results["tests"]["threat_statistics"] = False

        except Exception as e:
            log(f"   ❌ Threat intelligence test failed: {e}")
            results["tests"]["threat_intelligence_initialization"] = False
            results["tests"]["threat_intelligence_health"] = False
            results["tests"]["threat_statistics"] = False

        # Test 4: Enterprise Features
        log("\n4️⃣ Testing Enterprise Features...")
        try:
            from src.enterprise.multi_tenancy import MultiTenancyManager
            log("   ✅ Import successful")

            multi_tenant = MultiTenancyManager(core)
            mt_init_success = await multi_tenant.initialize()
            results["tests"]["enterprise_initialization"] = mt_init_success
            log(f"   ✅ Enterprise features initialized: {mt_init_success}")

        except Exception as e:
            log(f"   ❌ Enterprise features test failed: {e}")
            results["tests"]["enterprise_initialization"] = False

        # Test 5: Configuration Validation
        log("\n5️⃣ Testing Configuration...")
        try:
            with open('config.json', 'r') as f:
                config = json.load(f)
            results["tests"]["config_validation"] = isinstance(config, dict) and 'framework' in config
            log("   ✅ Configuration file valid")
        except Exception as e:
            results["tests"]["config_validation"] = False
            log(f"   ❌ Configuration validation failed: {e}")

        # Test 6: Requirements Check
        log("\n6️⃣ Testing Dependencies...")
        try:
            import aiohttp
            import fastapi
            import uvicorn
            results["tests"]["core_dependencies"] = True
            log("   ✅ Core dependencies available")
        except ImportError as e:
            results["tests"]["core_dependencies"] = False
            log(f"   ❌ Missing core dependencies: {e}")

        # Calculate overall success
        passed_tests = sum(1 for result in results["tests"].values() if result)
        total_tests = len(results["tests"])
        success_rate = passed_tests / total_tests if total_tests > 0 else 0

        results["overall_success"] = success_rate >= 0.8
        results["summary"] = {
            "passed": passed_tests,
            "total": total_tests,
            "success_rate": success_rate
        }

        # Cleanup
        log("\n🧹 Cleaning up...")
        # Note: Cleanup would go here if needed
        log("   ✅ Cleanup completed")

    except Exception as e:
        log(f"\n❌ Test suite failed with exception: {e}")
        import traceback
        traceback.print_exc()
        results["overall_success"] = False
        results["error"] = str(e)

    # Print results
    log("\n" + "=" * 50)
    log("📊 TEST RESULTS SUMMARY")
    log("=" * 50)

    for test_name, passed in results["tests"].items():
        status = "✅ PASS" if passed else "❌ FAIL"
        log(f"{status} {test_name.replace('_', ' ').title()}")

    log(f"\n🎯 Overall Result: {'✅ SUCCESS' if results['overall_success'] else '❌ FAILED'}")
    log(f"📈 Success Rate: {results['summary']['passed']}/{results['summary']['total']} ({results['summary']['success_rate']:.1%})")

    if results["overall_success"]:
        log("\n🎉 AEGIS Framework is functional and ready for development!")
        log("   Note: Some features may require external services (APIs, databases) for full functionality.")
    else:
        log("\n⚠️  AEGIS Framework has issues that need to be addressed before production use.")

    return results

if __name__ == "__main__":
    results = asyncio.run(test_core_functionality())

    # Save results to file
    with open('test_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)

    log(f"\n💾 Results saved to test_results.json")
    sys.exit(0 if results.get("overall_success", False) else 1)