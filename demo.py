#!/usr/bin/env python3
"""
AEGIS Demonstration Script
Shows the complete autonomous penetration testing framework in action
"""

import time
import json
import logging
from datetime import datetime
from aegis import create_aegis_agent, get_framework_info

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('aegis_demo.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def demonstrate_framework_info():
    """Show framework capabilities and information"""
    print("=" * 60)
    print("AEGIS - Autonomous Ethical Goal-driven Intelligent Simulator")
    print("=" * 60)

    info = get_framework_info()
    print(f"Framework: {info['name']} v{info['version']}")
    print(f"Description: {info['description']}")
    print("\nPhases:")
    for phase, description in info['phases'].items():
        print(f"  {phase}: {description}")

    print("\nCapabilities:")
    for capability in info['capabilities']:
        print(f"  • {capability}")
    print()

def demonstrate_agent_creation():
    """Create and configure an AEGIS agent"""
    print("Creating AEGIS Agent...")
    print("-" * 30)

    # Define mission objectives
    mission_objectives = [
        "Perform network reconnaissance on target subnet",
        "Identify potential vulnerabilities in web services",
        "Test authentication mechanisms",
        "Assess overall security posture",
        "Generate comprehensive security report"
    ]

    # Create agent
    agent = create_aegis_agent(
        agent_id="demo-agent-001",
        mission_objectives=mission_objectives
    )

    print(f"Agent ID: {agent.agent_id}")
    print(f"State: {agent.state}")
    print(f"Ethical Mode: {'Enabled' if agent.ethical_mode else 'Disabled'}")
    print(f"Mission Objectives: {len(agent.mission_objectives)}")
    for i, obj in enumerate(agent.mission_objectives, 1):
        print(f"  {i}. {obj}")
    print()

    return agent

def demonstrate_intelligence_engine(agent):
    """Show intelligence gathering capabilities"""
    print("Intelligence Engine Demonstration...")
    print("-" * 40)

    # Access intelligence engine
    intelligence = agent.intelligence_engine

    # Simulate intelligence gathering
    print("Gathering intelligence on target environment...")

    # Add some sample patterns
    patterns = [
        {"type": "network", "pattern": "open_ports", "confidence": 0.95},
        {"type": "web", "pattern": "vulnerable_service", "confidence": 0.87},
        {"type": "system", "pattern": "weak_auth", "confidence": 0.92}
    ]

    for pattern in patterns:
        intelligence.add_pattern(pattern)
        print(f"  Detected: {pattern['type']} - {pattern['pattern']} "
              f"(confidence: {pattern['confidence']:.2f})")

    # Show adaptive tactics
    print("\nAdaptive Tactics:")
    tactics = intelligence.get_adaptive_tactics()
    for tactic in tactics[:3]:  # Show first 3
        print(f"  {tactic['name']}: {tactic['description']}")
    print()

def demonstrate_evasion_system(agent):
    """Show stealth and evasion capabilities"""
    print("Stealth & Evasion System Demonstration...")
    print("-" * 45)

    # Access evasion controller
    evasion = agent.evasion_controller

    print(f"Evasion Level: {evasion.evasion_level}")
    print(f"Traffic Generation: {'Enabled' if evasion.traffic_gen_enabled else 'Disabled'}")
    print(f"Secure Communication: {'Enabled' if evasion.secure_comm_enabled else 'Disabled'}")
    print(f"Forensic Cleanup: {'Enabled' if evasion.forensics_enabled else 'Disabled'}")

    # Demonstrate natural timing
    print("\nNatural Timing Patterns:")
    timing = evasion.natural_timing
    print(f"  Human-like delays: {timing.human_like_delays}")
    print(f"  Business hours simulation: {timing.business_hours}")
    print(f"  Random jitter: {timing.random_jitter}")

    # Show detection avoidance
    print("\nDetection Avoidance:")
    print("  • Natural traffic patterns")
    print("  • Encrypted communications")
    print("  • Evidence cleanup")
    print("  • Anti-forensic techniques")
    print()

def demonstrate_mission_execution(agent):
    """Show mission execution (simulated)"""
    print("Mission Execution Simulation...")
    print("-" * 35)

    print("Starting autonomous mission...")
    agent.start_mission()

    # Simulate mission progress
    phases = [
        "Phase 1: Reconnaissance",
        "Phase 2: Vulnerability Assessment",
        "Phase 3: Exploitation Testing",
        "Phase 4: Post-Exploitation",
        "Phase 5: Reporting"
    ]

    for i, phase in enumerate(phases, 1):
        print(f"  {i}. {phase} - {'Completed' if i < len(phases) else 'In Progress'}")
        time.sleep(1)  # Simulate processing time

    print(f"\nMission completed. Final state: {agent.state}")
    print(f"Total actions performed: {len(agent.action_history)}")
    print(f"Threat level encountered: {agent.current_threat_level}")
    print()

def demonstrate_reporting(agent):
    """Show reporting capabilities"""
    print("Reporting & Analytics...")
    print("-" * 25)

    # Generate sample report
    report = {
        "agent_id": agent.agent_id,
        "mission_duration": "2 hours 15 minutes",
        "objectives_completed": 4,
        "total_objectives": 5,
        "findings": {
            "vulnerabilities": 12,
            "critical": 2,
            "high": 4,
            "medium": 6
        },
        "recommendations": [
            "Implement multi-factor authentication",
            "Update web server software",
            "Configure firewall rules",
            "Regular security audits"
        ],
        "ethical_compliance": "100%",
        "system_impact": "Minimal"
    }

    print("Mission Report Summary:")
    print(json.dumps(report, indent=2))
    print()

def main():
    """Main demonstration function"""
    try:
        # Show framework information
        demonstrate_framework_info()

        # Create agent
        agent = demonstrate_agent_creation()

        # Demonstrate components
        demonstrate_intelligence_engine(agent)
        demonstrate_evasion_system(agent)

        # Simulate mission execution
        demonstrate_mission_execution(agent)

        # Show reporting
        demonstrate_reporting(agent)

        print("=" * 60)
        print("AEGIS Demonstration Complete!")
        print("The framework is ready for autonomous penetration testing.")
        print("=" * 60)

    except Exception as e:
        logger.error(f"Demonstration failed: {e}")
        print(f"Error during demonstration: {e}")

if __name__ == "__main__":
    main()