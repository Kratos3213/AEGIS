#!/usr/bin/env python3
"""
Test script for Phase 2 integration
"""

import sys
import os
sys.path.append('.')

try:
    from src.control_plane import ControlPlane
    from src.intelligence.learning_module import LearningModule
    print("✅ Imports successful")

    # Test learning module
    lm = LearningModule()
    print("✅ Learning module created")

    # Test control plane
    cp = ControlPlane('AEGIS-CP-TEST')
    print("✅ Control plane created")
    print(f"Learning module integrated: {hasattr(cp, 'learning_module')}")

    # Test activation
    if cp.activate():
        print("✅ Control plane activated")

        # Get status
        status = cp.get_status_report()
        print(f"Status: {status.get('learning_module', {})}")

        cp.deactivate()
        print("✅ Control plane deactivated")
    else:
        print("❌ Control plane activation failed")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()