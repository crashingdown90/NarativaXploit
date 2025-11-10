# 📁 NARATIVA-XPLOIT v2.0 - Folder Structure

**Author:** @Seven7DeadlySin  
**Last Updated:** 2025-11-10

---

## 📂 Root Directory Structure

```
narativa-xploit/
├── README.md                    # Main documentation
├── requirements.txt             # Python dependencies
├── narativa-xploit.py          # Main launcher script
├── start.sh                     # Shell launcher with multiple modes
├── web_launcher.py             # Web interface (Flask)
│
├── backup/                      # Old/backup files
│   ├── BACKUP_INFO.txt
│   ├── REBRANDING_REPORT.txt
│   └── danploit 2.py           # Original legacy version
│
├── config/                      # Configuration files
│   ├── BruteForce.py           # Compatibility layer for BruteForce imports
│   ├── Exploits.py             # Compatibility layer for Exploits imports
│   ├── Tools.py                # Compatibility layer for Tools imports
│   ├── cert.pem                # SSL certificate
│   └── key.pem                 # SSL key
│
├── core/                        # Core application
│   └── narativa-xploit.py      # Main application logic (3700+ lines)
│
├── data/                        # Data files and samples
│   ├── cms/                    # CMS-related data
│   ├── domains/                # Domain lists (haxor.id extracts, etc)
│   └── samples/                # Sample target lists
│
├── docs/                        # Documentation
│   ├── BUG_TRACKING_LIST.md    # Bug tracking and fixes
│   ├── CHANGELOG.md            # Version history
│   ├── LAPORAN_FINAL_NARATIVA_XPLOIT.md  # Complete audit report
│   ├── LIVE_TEST_RESULTS.md    # Testing results
│   ├── QUICK_FIX_GUIDE.md      # Quick fix solutions
│   ├── QUICK_START.md          # Quick start guide
│   ├── TESTING_SUMMARY.md      # Test methodology
│   ├── TOOLS_FUNCTIONALITY_TEST.md  # Enhancement strategies
│   └── USAGE.md                # Usage documentation
│
├── modules/                     # Core modules (reorganized structure)
│   ├── __init__.py
│   ├── bruteforce/             # Brute force modules
│   │   ├── cpanel.py           # cPanel brute force
│   │   └── ftp.py              # FTP brute force
│   ├── exploits/               # Exploitation modules
│   │   ├── laravel_env.py      # Laravel .env exposure
│   │   ├── print_utils.py      # Print utilities
│   │   ├── smtp_cracker.py     # SMTP credential testing
│   │   └── wordpress.py        # WordPress exploits
│   ├── scanners/               # Scanning modules
│   │   ├── cms_detector.py     # CMS detection
│   │   ├── shell_scanner.py    # Web shell scanner
│   │   └── sqli.py             # SQL injection scanner
│   └── utils/                  # Utility modules
│       ├── haxor.py            # Haxor.id domain extractor
│       ├── log_parser.py       # Log file parser
│       └── smtp_utils.py       # SMTP utilities
│
├── output/                      # Output directory
│   ├── domains/                # Extracted domain lists
│   ├── logs/                   # Execution logs
│   │   ├── facebook_logs.txt
│   │   ├── github_logs.txt
│   │   ├── highdomains_logs.txt
│   │   ├── id_logs.txt
│   │   ├── instagram_logs.txt
│   │   └── spotify_logs.txt
│   └── results/                # Scan results
│       ├── wso.txt             # WSO shell findings
│       ├── alfa.txt            # Alfa shell findings
│       ├── sqlinjection_target.txt  # SQLi vulnerabilities
│       ├── cpanel.txt          # Cracked cPanel credentials
│       ├── crackedftp.txt      # Cracked FTP credentials
│       └── wordpress-bflogs.txt  # WordPress brute force results
│
├── payloads/                    # Attack payloads
│   ├── shells/                 # Web shells
│   └── wordlists/              # Wordlists for brute force
│
└── scripts/                     # Helper scripts
    ├── extract_haxor.sh        # Haxor.id domain extraction script
    ├── run_haxor.py            # Python haxor runner
    └── run_haxor_auto.py       # Automated haxor runner
```

---

## 🎯 Key Files Description

### **Main Entry Points:**
- **narativa-xploit.py** - Main launcher, executes core/narativa-xploit.py
- **start.sh** - Interactive launcher with options:
  - [1] Terminal (Interactive)
  - [2] Background (Nohup)
  - [3] Screen Session
  - [4] Web Interface
- **web_launcher.py** - Flask web interface on port 5000

### **Core Application:**
- **core/narativa-xploit.py** - Main application (3700+ lines)
  - Contains all tool logic
  - Banner with skull ASCII art
  - 5 main features menu

### **Compatibility Layers (config/):**
- **Tools.py** - Maps old import names for scanners/utils
- **Exploits.py** - Maps old import names for exploits
- **BruteForce.py** - Maps old import names for brute force

### **Documentation (docs/):**
All markdown documentation moved here:
- Audit reports
- Testing results
- User guides
- Bug tracking
- Enhancement strategies

### **Backup (backup/):**
Old/legacy files archived here:
- Original danploit 2.py
- Rebranding reports
- Backup info

---

## 🚀 Quick Start

### **Terminal Mode:**
```bash
cd /path/to/narativa-xploit
./start.sh
# or
python3 narativa-xploit.py
```

### **Web Interface:**
```bash
python3 web_launcher.py
# Access: http://localhost:5000
```

### **Extract Domains from Haxor.id:**
```bash
cd scripts
./extract_haxor.sh
```

---

## 📊 Folder Organization Benefits

✅ **Cleaner Root Directory**
- Only essential files in root
- Documentation moved to docs/
- Old files archived in backup/

✅ **Logical Grouping**
- All configs in config/
- All scripts in scripts/
- All docs in docs/
- All outputs in output/

✅ **Better Maintainability**
- Clear separation of concerns
- Easy to find files
- Professional structure

✅ **Preserved Functionality**
- All imports updated
- Compatibility layers in place
- Application works perfectly

---

## 🔧 Import Path Updates

**narativa-xploit.py:**
```python
# Added config to Python path
sys.path.insert(0, os.path.join(project_root, 'config'))
```

**core/narativa-xploit.py:**
```python
# Added config directory to path
config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'config')
sys.path.insert(0, config_path)
```

---

## 📝 Change Summary

### **Moved:**
1. ✅ 7 documentation files → docs/
2. ✅ 3 compatibility layers → config/
3. ✅ 3 backup/old files → backup/
4. ✅ extract_haxor.sh → scripts/
5. ✅ haxor domain file → data/domains/
6. ✅ results_logs/* → output/logs/

### **Cleaned:**
1. ✅ Deleted __pycache__
2. ✅ Removed empty cms/ folder
3. ✅ Removed empty results/ folder
4. ✅ Removed empty results_logs/ folder

### **Updated:**
1. ✅ Import paths in narativa-xploit.py
2. ✅ Import paths in core/narativa-xploit.py
3. ✅ Author changed to @Seven7DeadlySin

---

## ✅ Verification

**Application Status:** ✅ Working  
**All Imports:** ✅ Resolved  
**Banner Display:** ✅ Correct (Red-Black theme)  
**Author Credit:** ✅ @Seven7DeadlySin  
**Folder Structure:** ✅ Clean & Organized  

---

**Author:** @Seven7DeadlySin  
**Version:** 2.0  
**Status:** ✅ Production Ready

*Use Responsibly | Test Ethically | Hack Professionally*
