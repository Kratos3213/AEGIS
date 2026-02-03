#!/usr/bin/env python3
print("Hello from simple test!")
print("Testing basic functionality...")

import sys
import os

print(f"Python version: {sys.version}")
print(f"Current directory: {os.getcwd()}")
print(f"Files in directory: {os.listdir('.')}")

# Try basic import
try:
    import json
    print("✅ JSON import successful")
except ImportError as e:
    print(f"❌ JSON import failed: {e}")

print("Simple test completed!")