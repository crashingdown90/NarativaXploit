#!/usr/bin/env python3
"""
Narativa-Xploit v2.0 - Penetration Testing Framework
Author: @Seven7DeadlySin

Wrapper script to run the main application from reorganized structure.
"""

import sys
import os

# Add project root and config to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)
sys.path.insert(0, os.path.join(project_root, 'config'))

# Change to project root directory
os.chdir(project_root)

# Import and run the main application
if __name__ == "__main__":
    try:
        # Execute the main script from core directly
        core_script = os.path.join(project_root, 'core', 'narativa-xploit.py')

        if not os.path.exists(core_script):
            print(f"[!] Error: Core script not found at {core_script}")
            sys.exit(1)

        # Execute the core script
        with open(core_script, 'r') as f:
            exec(f.read())

    except FileNotFoundError as e:
        print(f"[!] Error: Core script file not found")
        print(f"[!] Details: {e}")
        print(f"[!] Make sure you're running from the project root directory")
        print(f"[!] Current directory: {os.getcwd()}")
        sys.exit(1)
    except Exception as e:
        print(f"[!] Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
