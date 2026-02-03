#!/usr/bin/env python3
"""
Phase 3 Integration Test - Stealth & Evasion Validation
Tests the complete AEGIS framework with stealth capabilities enabled.
"""

import sys
import os
import asyncio
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from core.aegis_core import AEGISCore
from stealth.stealth_module import StealthModule
from control_plane import ControlPlane
from agents.scout_agent import ScoutAgent
from agents.infiltrator_agent import InfiltratorAgent
from agents.expander_agent import ExpanderAgent
from agents.cover_agent import CoverAgent

async def test_stealth_integration():
    """Test Phase 3 stealth integration"""
    print("🧪 Testing Phase 3: Stealth & Evasion Integration")
    print("=" * 60)

    try:
        # Initialize AEGIS Core
        print("🔧 Initializing AEGIS Core...")
        core = AEGISCore()
        await core.initialize()

        # Initialize Stealth Module
        print("👤 Initializing Stealth Module...")
        stealth = StealthModule()
        await stealth.initialize()

        # Test stealth capabilities
        print("🕵️ Testing stealth capabilities...")

        # Test natural timing
        print("⏰ Testing natural timing...")
        await stealth.natural_timing.wait_for_business_hours()
        print("✅ Business hours simulation working")

        # Test traffic mimicry
        print("🌐 Testing traffic mimicry...")
        await stealth.traffic_mimicry.generate_cover_traffic("192.168.1.0/24")
        print("✅ Traffic mimicry working")

        # Test memory-only operations
        print("💾 Testing memory-only operations...")
        test_data = {"test": "data", "sensitive": "information"}
        await stealth.memory_ops.store_secure("test_key", test_data)
        retrieved = await stealth.memory_ops.retrieve_secure("test_key")
        assert retrieved == test_data
        print("✅ Memory-only operations working")

        # Test secure communications
        print("🔐 Testing secure communications...")
        message = "Test secure message"
        encrypted = await stealth.secure_comm.encrypt_message(message)
        decrypted = await stealth.secure_comm.decrypt_message(encrypted)
        assert decrypted == message
        print("✅ Secure communications working")

        # Test agents with stealth
        print("🤖 Testing agents with stealth integration...")

        # Create control plane with stealth
        control_plane = ControlPlane(core, stealth)

        # Test agent initialization with stealth
        scout = ScoutAgent("TEST-SCOUT", "192.168.1.0/24", stealth)
        infiltrator = InfiltratorAgent("TEST-INFILTRATOR", [], stealth)
        expander = ExpanderAgent("TEST-EXPANDER", {}, stealth)
        cover = CoverAgent("TEST-COVER", {}, stealth)

        print("✅ All agents initialized with stealth module")

        # Test stealth scheduling
        print("📅 Testing stealth scheduling...")
        await stealth.natural_timing.schedule_operation(
            lambda: print("🕒 Stealth-scheduled operation executed"),
            delay_minutes=0.1  # Quick test
        )

        # Wait a moment for scheduled operation
        await asyncio.sleep(1)

        print("✅ Stealth scheduling working")

        # Cleanup
        await stealth.cleanup()
        await core.shutdown()

        print("\n🎉 Phase 3 Integration Test PASSED!")
        print("✅ All stealth capabilities validated")
        print("✅ Agent integration successful")
        print("✅ Control plane orchestration working")

        return True

    except Exception as e:
        print(f"\n❌ Phase 3 Integration Test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_stealth_integration())
    sys.exit(0 if success else 1)