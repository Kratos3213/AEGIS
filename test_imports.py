#!/usr/bin/env python3
"""
Simple Phase 3 Import Test
"""

import sys
import os

print("Starting test...")

# Add src to path
script_dir = os.path.dirname(__file__)
src_path = os.path.join(script_dir, 'src')
sys.path.insert(0, src_path)

print(f"Script dir: {script_dir}")
print(f"Src path: {src_path}")
print(f"Python path: {sys.path}")

def test_imports():
    """Test basic imports"""
    print("🧪 Testing Phase 3 Imports")
    print("=" * 30)

    try:
        # Test stealth module
        print("Importing StealthModule...")
        from stealth.stealth_module import StealthModule
        print("✅ StealthModule imported successfully")

        # Test core
        print("Importing AEGISCore...")
        from core.aegis_core import AEGISCore
        print("✅ AEGISCore imported successfully")

        # Test control plane
        print("Importing ControlPlane...")
        from control_plane import ControlPlane
        print("✅ ControlPlane imported successfully")

        # Test agents
        print("Importing agents...")
        from agents.scout_agent import ScoutAgent
        from agents.infiltrator_agent import InfiltratorAgent
        from agents.expander_agent import ExpanderAgent
        from agents.cover_agent import CoverAgent
        print("✅ All agents imported successfully")

        print("\n🎉 All imports successful!")
        return True

    except Exception as e:
        print(f"\n❌ Import failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("Running main...")
    success = test_imports()
    print(f"Test result: {success}")
    sys.exit(0 if success else 1)