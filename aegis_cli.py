#!/usr/bin/env python3
"""
AEGIS Command Line Interface
Provides command-line access to the AEGIS framework
"""

import argparse
import json
import sys
import logging
import time
from datetime import datetime

# Import AEGIS components
from src.control_plane import ControlPlane, CampaignObjective

def setup_logging(verbose=False):
    """Configure logging for CLI"""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

def show_info():
    """Display framework information"""
    print("🛡️ AEGIS - Autonomous Ethical Goal-driven Intelligent Simulator")
    print("Version: 1.0.0 (Phase 1: Foundation)")
    print("\nCore Innovation: AI Ensemble with Fog of War")
    print("\nComponents:")
    print("  • Control Plane: Campaign orchestration and ethics")
    print("  • SCOUT Agent: Passive network mapping")
    print("  • INFILTRATOR Agent: Initial access and footholds")
    print("  • EXPANDER Agent: Lateral movement and escalation")
    print("  • COVER Agent: Operational security and deception")
    print("\nCapabilities:")
    print("  • Autonomous operation with human-like patience")
    print("  • Real-time adaptation to defense responses")
    print("  • Ethical constraint enforcement")
    print("  • Comprehensive reporting and analytics")

def create_campaign_cmd(args):
    """Create and run an AEGIS campaign"""
    print(f"🚀 Creating AEGIS campaign: {args.campaign_id}")
    print(f"Target: {args.target}")
    print(f"Description: {args.description}")

    # Create control plane
    control_plane = ControlPlane(f"CP-{args.campaign_id}")

    if not control_plane.activate():
        print("❌ Failed to activate Control Plane")
        return

    print("✅ Control Plane activated")

    # Create campaign objective
    campaign = CampaignObjective(
        id=args.campaign_id,
        description=args.description,
        target_network=args.target,
        priority=args.priority,
        success_criteria=[
            "Map network topology",
            "Discover assets and services",
            "Establish multiple footholds",
            "Achieve lateral movement",
            "Maintain operational security"
        ],
        ethical_constraints=[
            "No production disruption",
            "Authorized scope only",
            "Maintain ethical standards"
        ]
    )

    # Start campaign
    if control_plane.start_campaign(campaign):
        print(f"🎯 Campaign {args.campaign_id} started successfully")
        print("Agents are now operating autonomously...")

        if args.duration:
            print(f"Running for {args.duration} seconds...")
            time.sleep(args.duration)

            # Get final report
            report = control_plane.reporting_dashboard.generate_report(args.campaign_id)
            print("\n📊 Final Campaign Report:")
            print(json.dumps(report, indent=2, default=str))

        else:
            print("Press Ctrl+C to stop...")
            try:
                while True:
                    time.sleep(10)
                    # Periodic status update
                    status = control_plane.get_status_report()
                    print(f"Status: {status['campaign_status']} | "
                          f"Assets: {status.get('latest_campaign_report', {}).get('discovered_assets', 0)} | "
                          f"Compromised: {status.get('latest_campaign_report', {}).get('compromised_hosts', 0)}")
            except KeyboardInterrupt:
                print("\nStopping campaign...")

        control_plane.stop_campaign()
        control_plane.deactivate()
        print("✅ Campaign completed")

    else:
        print("❌ Failed to start campaign")
        control_plane.deactivate()

def status_cmd(args):
    """Show system status"""
    print("🛡️ AEGIS System Status")
    print("=" * 50)

    # This would connect to running control planes in a real implementation
    print("No active campaigns currently running.")
    print("Use 'aegis campaign create' to start a new campaign.")

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="AEGIS - Autonomous Ethical Goal-driven Intelligent Simulator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  aegis --info                                    # Show framework info
  aegis campaign create test-network \\
         --target 192.168.1.0/24 \\
         --description "Test network assessment" \\
         --duration 300                           # Run for 5 minutes
  aegis status                                    # Show system status
        """
    )

    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Enable verbose logging')
    parser.add_argument('--info', action='store_true',
                       help='Show framework information')

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Campaign command
    campaign_parser = subparsers.add_parser('campaign', help='Campaign operations')
    campaign_subparsers = campaign_parser.add_subparsers(dest='campaign_command')

    # Create campaign
    create_parser = campaign_subparsers.add_parser('create', help='Create new campaign')
    create_parser.add_argument('campaign_id', help='Unique campaign identifier')
    create_parser.add_argument('--target', '-t', required=True,
                              help='Target network (e.g., 192.168.1.0/24)')
    create_parser.add_argument('--description', '-d', required=True,
                              help='Campaign description')
    create_parser.add_argument('--priority', '-p', type=int, default=1,
                              help='Campaign priority (1-5)')
    create_parser.add_argument('--duration', type=int,
                              help='Run duration in seconds (optional)')

    # Status command
    status_parser = subparsers.add_parser('status', help='Show system status')

    args = parser.parse_args()

    # Setup logging
    setup_logging(args.verbose)

    # Handle commands
    if args.info or len(sys.argv) == 1:
        show_info()
    elif args.command == 'campaign' and args.campaign_command == 'create':
        create_campaign_cmd(args)
    elif args.command == 'status':
        status_cmd(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()