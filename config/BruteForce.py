"""
Compatibility layer for old BruteForce imports
Maps old import names to new module structure
"""

# Map old imports to new structure
try:
    from modules.bruteforce import ftp as FTPBruteForce
    from modules.bruteforce import cpanel
except ImportError as e:
    print(f"[!] Import error in BruteForce: {e}")
    FTPBruteForce = None
    cpanel = None
