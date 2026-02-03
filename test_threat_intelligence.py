#!/usr/bin/env python3
"""
Test script for Threat Intelligence Core
"""

import asyncio
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.threat_intelligence import ThreatIntelligenceCore, ThreatIntelligenceConfig

async def test_threat_intelligence():
    """Test threat intelligence core functionality"""
    print("🧪 Testing Threat Intelligence Core")

    # Create configuration
    config = ThreatIntelligenceConfig(
        enable_feed_integrations=False,  # Disable for testing
        enable_ioc_processing=True,
        enable_threat_correlation=True,
        enable_threat_hunting=False,  # Disable for testing
        enable_intelligence_sharing=False,  # Disable for testing
        enable_threat_analytics=True
    )

    # Create threat intelligence core
    ti_core = ThreatIntelligenceCore(None, config)  # No aegis_core for testing

    # Test initialization
    print("🔄 Testing initialization...")
    success = await ti_core.initialize()

    if success:
        print("✅ Threat Intelligence Core initialized successfully")

        # Test health check
        print("🔍 Testing health check...")
        health = await ti_core.health_check()
        print(f"📊 Health status: {health}")

        # Test statistics
        print("📈 Testing statistics...")
        stats = await ti_core.get_threat_statistics()
        print(f"📊 Threat statistics: {stats['total_indicators']} indicators, {stats['total_actors']} actors")

        print("✅ All tests passed!")
        return True
    else:
        print("❌ Threat Intelligence Core initialization failed")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_threat_intelligence())
    sys.exit(0 if success else 1)