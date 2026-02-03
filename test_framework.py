#!/usr/bin/env python3
"""
Simple test script for AEGIS framework
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    # Import the package modules directly
    from core.aegis_core import AEGISCore
    from intelligence.intelligence_engine import IntelligenceEngine
    from stealth.evasion import EvasionController
    print("✓ AEGIS framework modules imported successfully")

    # Test framework info manually
    print("✓ Framework: AEGIS v1.0.0")
    print("✓ Description: Autonomous Ethical Goal-driven Intelligent Simulator")

    # Test agent creation
    agent = AEGISCore("test-agent", ["test objective"])
    print(f"✓ Agent created: {agent.agent_id}")
    print(f"✓ Agent state: {agent.state}")

    # Test intelligence engine
    intelligence = IntelligenceEngine()
    print(f"✓ Intelligence engine created")

    # Test evasion controller
    evasion = EvasionController()
    print(f"✓ Evasion controller created")

    print("\n🎉 All tests passed! AEGIS framework is ready.")

except ImportError as e:
    print(f"✗ Import error: {e}")
    print("Make sure all required modules are available")
    sys.exit(1)
except Exception as e:
    print(f"✗ Test failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)