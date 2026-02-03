#!/usr/bin/env python3
"""
Simple Import Test for AEGIS Components
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_import(module_path, class_name):
    """Test importing a specific class from a module"""
    try:
        module = __import__(module_path, fromlist=[class_name])
        cls = getattr(module, class_name)
        print(f"[PASS] {class_name} imported successfully from {module_path}")
        return True, cls
    except Exception as e:
        print(f"[FAIL] Failed to import {class_name} from {module_path}: {e}")
        return False, None

def main():
    print("Testing AEGIS Component Imports")
    print("=" * 40)

    # Test core components
    components = [
        ("src.core.aegis_core", "AEGISCore"),
        ("src.ai_enhancement.ai_core", "AICore"),
        ("src.threat_intelligence.threat_core", "ThreatIntelligenceCore"),
        ("src.enterprise.multi_tenancy", "MultiTenancyManager"),
    ]

    results = {}
    classes = {}

    for module_path, class_name in components:
        success, cls = test_import(module_path, class_name)
        results[class_name] = success
        if success:
            classes[class_name] = cls

    print("\n" + "=" * 40)
    print("IMPORT RESULTS SUMMARY")
    print("=" * 40)

    passed = sum(1 for r in results.values() if r)
    total = len(results)

    for class_name, success in results.items():
        status = "[PASS]" if success else "[FAIL]"
        print(f"{status} {class_name}")

    print(f"\nOverall: {passed}/{total} imports successful")

    if passed == total:
        print("SUCCESS: All core components can be imported!")
        print("The AEGIS framework foundation is solid.")
    else:
        print("WARNING: Some components failed to import.")
        print("Check dependencies and module structure.")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)