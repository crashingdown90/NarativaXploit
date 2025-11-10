"""
Compatibility layer for old import statements
Maps old import names to new module structure
"""

# Import cpanel from bruteforce for backward compatibility
try:
    from modules.bruteforce import cpanel
except ImportError:
    cpanel = None

# Alias untuk backward compatibility
getSMTP = None  # Will be defined in actual module
wsoShellUploaderModule = None  # Will be defined in actual module

# Export cms and Sqli - import without * to avoid circular
try:
    from modules.scanners import cms_detector as cms
    from modules.scanners import sqli as Sqli
except ImportError:
    cms = None
    Sqli = None

# Utils functions
try:
    from modules.utils import smtp_extractor
    from modules.utils import shell_uploader
except ImportError:
    smtp_extractor = None
    shell_uploader = None
