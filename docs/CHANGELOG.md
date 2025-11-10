# Changelog

All notable changes to Narativa-Xploit will be documented in this file.

---

## [2.0.0] - 2024-11-10

### 🎉 Major Reorganization

Complete project restructuring for better maintainability and scalability.

### ✨ Added

- **New Project Structure**
  - `core/` - Main application
  - `modules/` - Organized modules (exploits, bruteforce, scanners, utils)
  - `payloads/` - Shells and wordlists
  - `config/` - Configuration files
  - `data/` - Data storage
  - `output/` - Results output
  - `scripts/` - Helper scripts
  - `docs/` - Documentation

- **Documentation**
  - Comprehensive README.md
  - Detailed USAGE.md guide
  - This CHANGELOG.md
  - .gitignore for version control

- **Helper Scripts**
  - `run_haxor_auto.py` - Interactive domain extractor from haxor.id
  - `run_haxor.py` - Simple domain extractor

- **Configuration Management**
  - Centralized SSL certificates in `config/`
  - Consolidated wordlists in `payloads/wordlists/`
  - Organized shell payloads by type

### 🔄 Changed

- **Module Organization**
  - `Exploits/` → `modules/exploits/`
    - `Wordpress.py` → `wordpress.py`
    - `CrackSMTPs.py` → `smtp_cracker.py`
    - `env.py` → `laravel_env.py`
    - `printModule.py` → `print_utils.py`

  - `BruteForce/` → `modules/bruteforce/`
    - `FTPBruteForce.py` → `ftp.py`
    - Moved `cpanel.py` from Tools

  - `Tools/` → `modules/scanners/` and `modules/utils/`
    - `Sqli.py` → `scanners/sqli.py`
    - `cms.py` → `scanners/cms_detector.py`
    - `Haxor.py` → `utils/haxor.py`
    - `Xsec.py` → `utils/xsec.py`
    - `getSMTP.py` → `utils/smtp_extractor.py`
    - `wsoShellUploaderModule.py` → `utils/shell_uploader.py`

- **File Organization**
  - Web shells moved to `payloads/shells/php/`
  - Archives moved to `payloads/shells/archives/`
  - Password lists moved to `payloads/wordlists/`
  - SSL certificates moved to `config/`
  - Sample files moved to `data/samples/`
  - Results output moved to `output/results/`
  - Logs moved to `output/logs/`
  - Domain lists moved to `data/domains/`

- **File Naming**
  - Standardized naming conventions
  - Removed spaces and special characters from filenames
  - Lowercase for module files
  - Descriptive names for wordlists

### 🗑️ Removed

- **Cleaned Up**
  - All `__pycache__/` directories
  - Duplicate SSL certificates
  - Duplicate password lists
  - Corrupt/malformed files in cms/
  - File `‎` (empty name file)

### 🐛 Fixed

- **Structure Issues**
  - Resolved duplicate file locations
  - Cleaned up file naming inconsistencies
  - Removed temporary files

### 📝 Documentation

- Added comprehensive README.md with:
  - Project overview
  - Legal disclaimer
  - Feature descriptions
  - Installation guide
  - Basic usage
  - Security considerations

- Added detailed USAGE.md with:
  - Complete usage guide for all features
  - Input/output format specifications
  - Examples for each module
  - Advanced usage tips
  - Troubleshooting guide
  - Best practices

### 🔧 Infrastructure

- Added `.gitignore` for proper version control
- Added `requirements.txt` for dependency management
- Created `.gitkeep` files for empty directories
- Set proper executable permissions

### 🎯 Improvements

- **Code Organization**
  - Modular structure for easier maintenance
  - Clear separation of concerns
  - Logical grouping of related functionality

- **User Experience**
  - Better documentation
  - Clearer file organization
  - Helper scripts for common tasks
  - Standardized output locations

- **Developer Experience**
  - Easier to navigate codebase
  - Clear module responsibilities
  - Better for future enhancements
  - Proper package structure

---

## [1.0.0] - 2024-05-17

### Initial Release

- Shell Scanner functionality
- Vulnerability Scanner (BETA)
- SMTP Cracker
- WordPress Brute Force
- Log Extractor
- Basic modules and tools

### Features

- 100+ shell detection patterns
- CMS detection for 7 platforms
- SQL injection scanning
- Laravel .env exploitation
- FTP brute force
- cPanel brute force
- Multi-threaded execution
- Colorized terminal output

---

## Version History

| Version | Date       | Description                    |
|---------|------------|--------------------------------|
| 2.0.0   | 2024-11-10 | Major reorganization & docs    |
| 1.0.0   | 2024-05-17 | Initial release                |

---

## Upgrade Notes

### From v1.0 to v2.0

**File Locations Changed:**

If you have custom scripts or references to old paths, update them:

| Old Path | New Path |
|----------|----------|
| `narativa-xploit.py` (direct) | `core/narativa-xploit.py` |
| `Exploits/Wordpress.py` | `modules/exploits/wordpress.py` |
| `Tools/Sqli.py` | `modules/scanners/sqli.py` |
| `Tools/cms.py` | `modules/scanners/cms_detector.py` |
| `BruteForce/password.txt` | `payloads/wordlists/passwords_ftp.txt` |
| `Tools/password.txt` | `payloads/wordlists/passwords_wp.txt` |
| `results/` | `output/results/` |
| `results_logs/` | `output/logs/` |
| `cms/` | `data/cms/` |

**Import Changes:**

Old:
```python
from Tools import cms
from Exploits import Wordpress
from BruteForce import FTPBruteForce
```

New:
```python
from modules.scanners import cms_detector
from modules.exploits import wordpress
from modules.bruteforce import ftp
```

**Configuration:**

- SSL certificates now in `config/`
- Wordlists now in `payloads/wordlists/`
- Update any hardcoded paths

**Running the Tool:**

Both versions work the same way:
```bash
python3 narativa-xploit.py
```

The new wrapper handles the reorganized structure automatically.

---

## Future Roadmap

### Planned Features

- [ ] Web interface
- [ ] API endpoints
- [ ] Plugin system
- [ ] Database backend
- [ ] Result visualization
- [ ] Automated reporting
- [ ] Proxy support
- [ ] Rate limiting options
- [ ] Custom payload creator
- [ ] Integration with other tools

### Improvements

- [ ] Unit tests
- [ ] CI/CD pipeline
- [ ] Docker support
- [ ] Better error handling
- [ ] Logging system
- [ ] Configuration file support
- [ ] Multi-language support
- [ ] Performance optimizations

---

## Contributing

We welcome contributions! Areas that need work:

1. **Testing:** Unit tests, integration tests
2. **Documentation:** More examples, translations
3. **Features:** New modules, improved detection
4. **Bug Fixes:** Report and fix issues
5. **Performance:** Optimization, caching
6. **Security:** Secure coding practices

---

## Credits

- **Author:** @mrd4nd2 / @dandierexploit
- **Version:** 2.0.0
- **License:** For authorized use only
- **Purpose:** Educational & security research

---

## Contact

For questions, issues, or contributions:
- Check documentation first
- Review existing issues
- Follow responsible disclosure

---

**Use Responsibly | Test Ethically | Learn Continuously**
