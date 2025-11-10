# BUG TRACKING LIST - NARATIVA-XPLOIT FRAMEWORK
**Generated:** 10 November 2025
**Total Bugs:** 147

---

## LEGEND
- 🔴 **CRITICAL** - Blocker, harus diperbaiki segera
- 🟠 **HIGH** - Penting, diperbaiki dalam 1-2 minggu
- 🟡 **MEDIUM** - Perlu diperbaiki, tidak urgent
- 🟢 **LOW** - Nice to have, cosmetic issues

---

## SCANNER MODULES

### cms_detector.py (7 bugs)
- [ ] 🔴 **BUG-001** Line 21: Typo `/wp-inclues/` → `/wp-includes/`
- [ ] 🔴 **BUG-002** Line 116: Variable `CheckDrupal2` digunakan untuk vBulletin (salah)
- [ ] 🔴 **BUG-003** Line 123: Variable `CheckDrupal2` digunakan untuk PrestaShop (salah)
- [ ] 🟠 **BUG-004** Line 7-18: Hardcoded HTTP protocol, tidak support HTTPS
- [ ] 🟡 **BUG-005** Line 137-138: Bare except clause menyembunyikan error
- [ ] 🟡 **BUG-006** Line 101: Checking 'GIF89a' terlalu generic untuk vBulletin
- [ ] 🟢 **BUG-007** Line 25-26, 33-34: Silent exception handling tanpa logging

### sqli.py (6 bugs)
- [ ] 🔴 **BUG-008** Line 83: `break` statement salah tempat, hanya 1 URL yang ditest
- [ ] 🟠 **BUG-009** Line 32: URL concatenation tanpa validasi proper
- [ ] 🟠 **BUG-010** Line 2-4: Missing import error handling
- [ ] 🟡 **BUG-011** Line 60: Request yang sama dilakukan berulang dalam loop
- [ ] 🟡 **BUG-012** Line 75: Regex pattern terlalu spesifik untuk Linux hosting
- [ ] 🟢 **BUG-013** Line 31: Pattern `.php?` mengabaikan framework modern

---

## EXPLOIT MODULES

### wordpress.py (10 bugs)
- [ ] 🔴 **BUG-014** Line 29: User-Agent header kosong `"{}"`
- [ ] 🔴 **BUG-015** Line 37: File `password.txt` dibuka tanpa error handling
- [ ] 🔴 **BUG-016** Line 86: `random_user_agent()` dipanggil sebelum didefinisikan
- [ ] 🔴 **BUG-017** Line 22: Undefined variable `env_url`
- [ ] 🟠 **BUG-018** Line 32: Path hardcoded `BruteForce/cert.pem`
- [ ] 🟠 **BUG-019** Line 199-200, 209-210: `brute.result()` blocking thread pool
- [ ] 🟡 **BUG-020** Line 78: Salah menggunakan `self.url.upper()` untuk domain
- [ ] 🟡 **BUG-021** Line 168: Typo `cooki` → `cookie`
- [ ] 🟡 **BUG-022** Line 159: File write tidak thread-safe
- [ ] 🟢 **BUG-023** Line 271: File user-agent.txt dibuka tanpa cek eksistensi

### laravel_env.py (10 bugs)
- [ ] 🔴 **BUG-024** Line 22: Undefined variable `env_url`
- [ ] 🔴 **BUG-025** Line 46-49: Missing import `re` module
- [ ] 🔴 **BUG-026** Line 45-54: Loop range(20) bisa crash jika tidak ada 20 matches
- [ ] 🔴 **BUG-027** Line 66-74: Same issue - loop range(20) tanpa validasi
- [ ] 🔴 **BUG-028** Line 87-96: Same issue - loop range(20) tanpa validasi
- [ ] 🔴 **BUG-029** Line 107-116: Same issue - loop range(20) tanpa validasi
- [ ] 🟠 **BUG-030** Line 4: Import error `from Exploits import printModule`
- [ ] 🟠 **BUG-031** Line 5: Import error `from Tools import cpanel`
- [ ] 🟡 **BUG-032** Line 15-16: Fungsi `is_valid_domain()` tidak pernah dipanggil
- [ ] 🟡 **BUG-033** Line 31-34: Multiple function calls tanpa return check

### smtp_cracker.py (15 bugs)
- [ ] 🔴 **BUG-034** Line 17: Hardcoded email `narativa-xploit@gmail.com`
- [ ] 🔴 **BUG-035** Line 8-13: Import logic error `pip.main['install','Queue']`
- [ ] 🔴 **BUG-036** Line 66: Python 2 syntax `except Exception,e:`
- [ ] 🔴 **BUG-037** Line 128: Undefined variable `to_checks` → `to_check`
- [ ] 🔴 **BUG-038** Line 143: Undefined variable `tlds` di fungsi tld2
- [ ] 🟠 **BUG-039** Line 98: Print statement Python 2 - missing parentheses
- [ ] 🟠 **BUG-040** Line 192, 216, 254, 346: Python 2 exception syntax
- [ ] 🟠 **BUG-041** Line 68: `i.close()` tanpa cek apakah `i` terdefinisi
- [ ] 🟠 **BUG-042** Line 360-361: `raw_input` tidak ada di Python 3
- [ ] 🟡 **BUG-043** Line 247: Variable `parts` mungkin undefined
- [ ] 🟡 **BUG-044** Line 131: Global variable access tanpa declaration
- [ ] 🟡 **BUG-045** Global variables tidak thread-safe (race conditions)
- [ ] 🟡 **BUG-046** Queue maxsize 20000 bisa memory issues
- [ ] 🟢 **BUG-047** Socket timeout 40 detik terlalu lama
- [ ] 🟢 **BUG-048** Daemon threads tanpa proper cleanup

### print_utils.py (3 bugs)
- [ ] 🟢 **BUG-049** Line 1: Encoding declaration untuk Python 2 tidak perlu
- [ ] 🟢 **BUG-050** Line 56-67: Komentar berisi undefined `PrettyTable`
- [ ] 🟢 **BUG-051** Tidak ada check untuk terminal color support

---

## BRUTEFORCE MODULES

### ftp.py (13 bugs)
- [ ] 🔴 **BUG-052** Line 17: Bare except pada DNS resolution
- [ ] 🔴 **BUG-053** Line 37: Bare except pada socket operations - resource leak
- [ ] 🔴 **BUG-054** Line 20: Socket tidak di-close pada success path
- [ ] 🟠 **BUG-055** Line 44: File I/O tanpa error handling dan tidak thread-safe
- [ ] 🟠 **BUG-056** Line 48: Bare except menyembunyikan authentication errors
- [ ] 🟠 **BUG-057** Line 21: Socket connect tanpa timeout
- [ ] 🟠 **BUG-058** Line 29: Tidak ada limit jumlah threads
- [ ] 🟡 **BUG-059** Line 79: Comparison dengan None menggunakan `==` bukan `is`
- [ ] 🟡 **BUG-060** Line 86: Typo filename 'path_host_txt' (missing dot)
- [ ] 🟡 **BUG-061** Line 44-46: Race condition - multiple threads writing
- [ ] 🟡 **BUG-062** Line 23-26: Password list terlalu terbatas (20 passwords)
- [ ] 🟢 **BUG-063** Line 10-14: Redundant else:pass blocks
- [ ] 🟢 **BUG-064** Line 28: `time.sleep(0.1)` artificial delay tidak efisien

### cpanel.py (9 bugs)
- [ ] 🔴 **BUG-065** Line 51, 59: Bare except clause menyembunyikan errors
- [ ] 🔴 **BUG-066** Line 46, 54: String search `'"status":1,'` tidak reliable
- [ ] 🟠 **BUG-067** Line 47, 55: File I/O tanpa thread safety
- [ ] 🟡 **BUG-068** Line 24-27, 36-39: Duplicate headers definition
- [ ] 🟡 **BUG-069** Line 45, 53: Variable name 'Check' shadows function name
- [ ] 🟡 **BUG-070** Line 10: Parameter 'password' tidak digunakan sesuai nama
- [ ] 🟡 **BUG-071** Line 10-11: Password list sangat terbatas (9 variants)
- [ ] 🟢 **BUG-072** Line 8-9: Redundant else:pass block
- [ ] 🟢 **BUG-073** Line 3: Function name 'Check' tidak deskriptif

---

## UTILS MODULES

### haxor.py (10 bugs)
- [ ] 🔴 **BUG-074** Line 15: `UnboundLocalError` - response undefined jika exception
- [ ] 🟠 **BUG-075** Line 10-14: Exception handling tidak return atau exit
- [ ] 🟠 **BUG-076** Line 6-7: Auto-install dengan `os.system()` security risk
- [ ] 🟡 **BUG-077** Line 16: Regex tidak menangani single quotes dengan benar
- [ ] 🟡 **BUG-078** Line 22-23: Pemrosesan URL tidak lengkap
- [ ] 🟡 **BUG-079** Line 24: Tidak ada deduplication hasil ekstraksi
- [ ] 🟢 **BUG-080** Tidak ada User-Agent header
- [ ] 🟢 **BUG-081** Tidak ada rate limiting
- [ ] 🟢 **BUG-082** Tidak ada respect robots.txt
- [ ] 🟢 **BUG-083** Tidak ada retry mechanism

### xsec.py (12 bugs)
- [ ] 🔴 **BUG-084** Line 14-16: `UnboundLocalError` - response undefined
- [ ] 🔴 **BUG-085** Line 33: Replace `"..."` akan merusak domain valid
- [ ] 🟠 **BUG-086** Line 21-37: Chain replace overlapping patterns
- [ ] 🟠 **BUG-087** Line 16: Regex tidak menangkap underscore dalam domain
- [ ] 🟡 **BUG-088** Line 16: Tidak support IDN (Internationalized Domain Names)
- [ ] 🟡 **BUG-089** Line 19: Domain validation regex tidak lengkap
- [ ] 🟡 **BUG-090** Line 35-36: Redundant replacements untuk "or.id"
- [ ] 🟡 **BUG-091** Line 10-13: Same pattern error handling seperti haxor.py
- [ ] 🟢 **BUG-092** Tidak ada caching results
- [ ] 🟢 **BUG-093** Tidak ada timeout pada requests
- [ ] 🟢 **BUG-094** Tidak ada User-Agent header
- [ ] 🟢 **BUG-095** Parsing HTML dengan regex (anti-pattern)

### smtp_extractor.py (8 bugs)
- [ ] 🔴 **BUG-096** Line 38, 46: Command injection - no input sanitization
- [ ] 🔴 **BUG-097** Line 9-12: IndexError jika regex tidak match
- [ ] 🟠 **BUG-098** Line 39: Parsing binary tanpa encoding specification
- [ ] 🟠 **BUG-099** Line 16: Hardcoded path tanpa directory check
- [ ] 🟡 **BUG-100** Line 31-35: URL parsing tidak handle edge cases
- [ ] 🟡 **BUG-101** Line 41-44: Fragile path extraction logic
- [ ] 🟡 **BUG-102** Line 21-22, 48-49: Bare except clauses
- [ ] 🟡 **BUG-103** Regex tidak handle escaped quotes dalam values

### shell_uploader.py (8 bugs)
- [ ] 🔴 **BUG-104** Line 24: Command injection - konstruksi URL tanpa sanitization
- [ ] 🔴 **BUG-105** Line 22-23: Multiple command execution tanpa validation
- [ ] 🔴 **BUG-106** Line 3: Hardcoded Pastebin URL untuk malicious shell
- [ ] 🟠 **BUG-107** Line 25: IndexError potential saat split path
- [ ] 🟠 **BUG-108** Line 28-32: String search pada binary tanpa encoding
- [ ] 🟡 **BUG-109** Line 16-20: URL parsing tidak lengkap
- [ ] 🟡 **BUG-110** Line 34-35: Over-broad exception handling
- [ ] 🟡 **BUG-111** Tidak ada timeout handling

---

## CROSS-MODULE ISSUES

### Error Handling (81 instances)
- [ ] 🔴 **BUG-112-192** Bare except clauses di semua modules (81 total)
  - cms_detector.py: 8 instances
  - sqli.py: 6 instances
  - wordpress.py: 12 instances
  - laravel_env.py: 9 instances
  - smtp_cracker.py: 18 instances
  - ftp.py: 11 instances
  - cpanel.py: 5 instances
  - haxor.py: 4 instances
  - xsec.py: 4 instances
  - smtp_extractor.py: 2 instances
  - shell_uploader.py: 2 instances

---

## SECURITY VULNERABILITIES (28 total)

### Authentication & Credentials
- [ ] 🔴 **SEC-001** Hardcoded email credentials (smtp_cracker.py:17)
- [ ] 🔴 **SEC-002** Hardcoded Pastebin URL (shell_uploader.py:3)
- [ ] 🟠 **SEC-003** SSL certificates in repository (config/)
- [ ] 🟠 **SEC-004** Credentials stored plaintext (all modules)

### Injection Vulnerabilities
- [ ] 🔴 **SEC-005** Command injection (shell_uploader.py:22-23)
- [ ] 🔴 **SEC-006** Command injection (smtp_extractor.py:38, 46)
- [ ] 🟠 **SEC-007** SQL injection via unsanitized input (sqli.py)
- [ ] 🟡 **SEC-008** Path traversal (laravel_env.py:11-13)

### Configuration Issues
- [ ] 🔴 **SEC-009** SSL verification disabled globally (wordpress.py:13)
- [ ] 🟠 **SEC-010** No certificate validation (cpanel.py)
- [ ] 🟡 **SEC-011** Hardcoded timeouts (all modules)
- [ ] 🟡 **SEC-012** No rate limiting (all modules)

### Access Control
- [ ] 🟠 **SEC-013** File write tanpa permission checks (all modules)
- [ ] 🟠 **SEC-014** No input validation framework
- [ ] 🟡 **SEC-015** No audit logging
- [ ] 🟡 **SEC-016** No user authentication

### Data Protection
- [ ] 🟠 **SEC-017** No encryption for sensitive data
- [ ] 🟡 **SEC-018** Results stored in plaintext files
- [ ] 🟡 **SEC-019** No secure deletion of temporary data
- [ ] 🟡 **SEC-020** Memory leaks potential

### Network Security
- [ ] 🟠 **SEC-021** No User-Agent randomization
- [ ] 🟡 **SEC-022** Predictable request patterns
- [ ] 🟡 **SEC-023** No proxy support
- [ ] 🟡 **SEC-024** No connection pooling

### Compliance
- [ ] 🟡 **SEC-025** No consent mechanism
- [ ] 🟡 **SEC-026** Insufficient disclaimer
- [ ] 🟢 **SEC-027** No rate limiting to prevent DoS
- [ ] 🟢 **SEC-028** No respect for robots.txt

---

## THREADING ISSUES (15 total)

### Race Conditions
- [ ] 🔴 **THR-001** File write race condition (ftp.py:44-46)
- [ ] 🔴 **THR-002** Global variable access (smtp_cracker.py)
- [ ] 🟠 **THR-003** Shared resource without locks (wordpress.py:159)
- [ ] 🟡 **THR-004** Multiple threads writing same file (all bruteforce modules)

### Resource Management
- [ ] 🔴 **THR-005** Unlimited thread creation (ftp.py:29)
- [ ] 🟠 **THR-006** No thread pool management (ftp.py:28-34)
- [ ] 🟠 **THR-007** Socket leaks (ftp.py:20)
- [ ] 🟡 **THR-008** Daemon threads no cleanup (smtp_cracker.py)

### Synchronization
- [ ] 🟠 **THR-009** No locking mechanism (wordpress.py)
- [ ] 🟡 **THR-010** Thread join timing issues (ftp.py:33-34)
- [ ] 🟡 **THR-011** Queue size issues (smtp_cracker.py - maxsize 20000)

### Blocking Operations
- [ ] 🔴 **THR-012** Blocking thread pool (wordpress.py:199-200)
- [ ] 🟡 **THR-013** No timeout on thread operations
- [ ] 🟡 **THR-014** Infinite loop risk (smtp_cracker.py:130-140)
- [ ] 🟢 **THR-015** Artificial delays (ftp.py:28 - sleep 0.1)

---

## COMPATIBILITY ISSUES (23 total)

### Python 2 vs 3 Syntax
- [ ] 🔴 **COMPAT-001** Exception syntax (smtp_cracker.py:66, 192, 216, 254, 346)
- [ ] 🔴 **COMPAT-002** Print statements (smtp_cracker.py:98)
- [ ] 🔴 **COMPAT-003** raw_input usage (smtp_cracker.py:360-361)
- [ ] 🟠 **COMPAT-004** Import statements (smtp_cracker.py:8-13)
- [ ] 🟡 **COMPAT-005** Encoding declarations (print_utils.py:1)

### Library Compatibility
- [ ] 🟠 **COMPAT-006** urllib vs urllib3 mixing
- [ ] 🟡 **COMPAT-007** Queue vs queue module
- [ ] 🟡 **COMPAT-008** String encoding issues

### Module Imports
- [ ] 🔴 **COMPAT-009** Missing re import (laravel_env.py)
- [ ] 🟠 **COMPAT-010** Circular imports (sqli.py)
- [ ] 🟡 **COMPAT-011** Relative import issues

### Path Handling
- [ ] 🟠 **COMPAT-012** Hardcoded path separators
- [ ] 🟡 **COMPAT-013** Windows vs Unix paths
- [ ] 🟡 **COMPAT-014** File permission differences

### Encoding
- [ ] 🟡 **COMPAT-015** No explicit encoding specification
- [ ] 🟡 **COMPAT-016** Binary vs text mode issues
- [ ] 🟢 **COMPAT-017** UTF-8 vs ASCII assumptions

### Platform-Specific
- [ ] 🟡 **COMPAT-018** os.system() vs subprocess
- [ ] 🟡 **COMPAT-019** Clear screen command (cls vs clear)
- [ ] 🟢 **COMPAT-020** Timezone handling (pytz)
- [ ] 🟢 **COMPAT-021** Color codes (Windows terminal)
- [ ] 🟢 **COMPAT-022** Signal handling differences
- [ ] 🟢 **COMPAT-023** Socket timeout behavior

---

## PROGRESS TRACKING

### By Priority
- 🔴 **CRITICAL:** 42 bugs (0% fixed)
- 🟠 **HIGH:** 38 bugs (0% fixed)
- 🟡 **MEDIUM:** 45 bugs (0% fixed)
- 🟢 **LOW:** 22 bugs (0% fixed)

### By Category
- **Scanners:** 13 bugs (0% fixed)
- **Exploits:** 38 bugs (0% fixed)
- **BruteForce:** 22 bugs (0% fixed)
- **Utils:** 38 bugs (0% fixed)
- **Security:** 28 vulnerabilities (0% fixed)
- **Threading:** 15 issues (0% fixed)
- **Compatibility:** 23 issues (0% fixed)

### Overall Progress
```
[▱▱▱▱▱▱▱▱▱▱] 0% Complete (0/147 bugs fixed)
```

---

## NOTES
- Setiap bug memiliki ID unik untuk tracking
- Priority berdasarkan impact dan severity
- Line numbers bisa berubah saat code dimodifikasi
- Update progress dengan mencentang checkbox [x]
- Add notes di setiap bug yang sudah diperbaiki

---

**Last Updated:** 10 November 2025
**Maintained By:** Security Audit Team
