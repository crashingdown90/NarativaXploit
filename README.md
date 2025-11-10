# Narativa-Xploit v2.0

<div align="center">

**Comprehensive Penetration Testing Framework**

*Author: @mrd4nd2 | @dandierexploit*

</div>

---

## 📋 Overview

Narativa-Xploit is a comprehensive penetration testing and security assessment framework written in Python. It provides automated tools for vulnerability scanning, exploitation, and security testing of web applications.

## ⚠️ Legal Disclaimer

**FOR EDUCATIONAL AND AUTHORIZED TESTING ONLY**

This tool is designed for:
- ✅ Authorized penetration testing
- ✅ Security research
- ✅ Educational purposes
- ✅ System administration (on owned systems)

**NEVER use this tool for:**
- ❌ Unauthorized access attempts
- ❌ Malicious activities
- ❌ Illegal purposes

Always obtain written permission before testing any system you don't own.

---

## 🚀 Features

### 1. **Shell Scanner**
Scans websites for backdoors and web shells:
- WSO Shells, Alfa Shells, Marijuana Shell
- X3XE/Xleet Shells, FileFuns, Tiny File Manager
- WordPress theme/plugin shells
- 100+ shell detection patterns

### 2. **Vulnerability Scanner (BETA)**
Automated security assessment:
- CMS Detection (WordPress, Joomla, Drupal, etc.)
- SQL Injection scanning
- Laravel .env file exposure
- FTP & cPanel brute force
- Path disclosure vulnerabilities

### 3. **SMTP Cracker**
Multi-threaded SMTP credential testing:
- Auto-discovery of SMTP servers
- Pattern-based password generation
- Email verification via IMAP
- Combo list support

### 4. **WordPress Brute Force**
Dedicated WordPress security testing:
- Username enumeration via wp-json
- XML-RPC exploitation
- wp-login.php testing
- Multi-threaded execution

### 5. **Log Extractor**
Extracts credentials from dump files:
- High-value domains (.gov, .edu, .ac)
- Indonesian domains (.id, .co.id, .go.id)
- Social media credentials
- GitHub, Spotify, etc.

---

## 📁 Project Structure

```
narativa-xploit/
├── core/                    # Core application
│   └── narativa-xploit.py  # Main script
├── modules/                 # Feature modules
│   ├── exploits/           # Exploitation modules
│   ├── bruteforce/         # Brute force modules
│   ├── scanners/           # Scanner modules
│   └── utils/              # Utility modules
├── payloads/               # Attack payloads
│   ├── shells/             # Web shells
│   └── wordlists/          # Password lists
├── config/                 # Configuration files
├── data/                   # Data storage
│   ├── cms/               # CMS categorization
│   ├── domains/           # Domain lists
│   └── samples/           # Sample input files
├── output/                # Results output
│   ├── results/           # Scan results
│   ├── logs/              # Extracted logs
│   └── domains/           # Domain lists
├── scripts/               # Helper scripts
└── docs/                  # Documentation
```

---

## 🔧 Installation

### Requirements
- Python 3.7+
- Internet connection

### Dependencies
```bash
pip install -r requirements.txt
```

Required packages:
- requests
- colorama
- pystyle
- pytz
- urllib3

### Quick Start
```bash
# Clone or download the repository
cd narativa-xploit

# Install dependencies (auto-install on first run)
python3 narativa-xploit.py

# Or use the wrapper
python3 narativa-xploit.py
```

---

## 📖 Usage

### Basic Usage

```bash
python3 narativa-xploit.py
```

Follow the interactive menu:

1. **Shell Scanner** - Scan for backdoors
   - Input: List of domains (one per line)
   - Output: Categorized shell locations

2. **Vulnerability Scanner** - Full security scan
   - Input: Domain list
   - Output: Vulnerabilities + exploitation attempts

3. **SMTP Cracker** - Test SMTP credentials
   - Input: Combo list (domain:user:pass)
   - Output: Working credentials

4. **WordPress Brute Force** - WP credential testing
   - Input: WordPress site list
   - Output: Cracked credentials

5. **Log Extractor** - Extract from dumps
   - Input: Log file with credentials
   - Output: Categorized credentials

### Helper Scripts

#### Extract Domains from Haxor.id
```bash
cd scripts
python3 run_haxor_auto.py
```

Options:
- Recent defaced sites
- Filter by TLD (.id, .gov, .edu, etc.)
- Custom URL search

---

## 📊 Output Files

### Results Directory: `output/results/`
- `sqlinjection_target.txt` - SQL injection vulnerabilities
- `cpanel.txt` - Cracked cPanel credentials
- `crackedftp.txt` - Cracked FTP credentials
- `wordpress-bflogs.txt` - WordPress brute force results
- `smtp_results.txt` - SMTP credentials
- `wso.txt`, `alfa.txt`, etc. - Shell locations by type

### Logs Directory: `output/logs/`
- `highdomains_logs.txt` - Government/education domains
- `id_logs.txt` - Indonesian domains
- `facebook_logs.txt`, `instagram_logs.txt` - Social media

### CMS Directory: `data/cms/`
- `wordpress.txt`, `joomla.txt`, etc. - CMS categorization

---

## ⚙️ Configuration

### SSL Certificates
Located in `config/`:
- `cert.pem` - SSL certificate
- `key.pem` - SSL key

### Wordlists
Located in `payloads/wordlists/`:
- `passwords_ftp.txt` - FTP passwords
- `passwords_wp.txt` - WordPress passwords
- `user-agents.txt` - User agent strings

### Payloads
Located in `payloads/shells/`:
- `php/simple/` - Simple PHP shells
- `php/advanced/` - Advanced shells
- `archives/` - Compressed payloads

---

## 🔒 Security Considerations

### Responsible Use
- Always get written authorization
- Follow responsible disclosure
- Comply with local laws
- Document all testing activities
- Use only on systems you own or have permission to test

### Ethical Guidelines
1. Never use for unauthorized access
2. Respect privacy and data protection laws
3. Report vulnerabilities responsibly
4. Do not cause damage or disruption
5. Maintain confidentiality of findings

---

## 🐛 Troubleshooting

### Common Issues

**Module Import Errors**
```bash
# Ensure you're in the project root
cd /path/to/narativa-xploit
python3 narativa-xploit.py
```

**Permission Denied**
```bash
chmod +x narativa-xploit.py
chmod +x scripts/*.py
```

**Connection Timeouts**
- Check internet connection
- Try reducing thread count
- Verify target is accessible

**Missing Dependencies**
```bash
pip install -r requirements.txt --upgrade
```

---

## 📝 Changelog

### v2.0 (Current)
- ✅ Complete project reorganization
- ✅ Modular architecture
- ✅ Improved code structure
- ✅ Better documentation
- ✅ Helper scripts for domain extraction
- ✅ Categorized payloads and wordlists

### v1.0
- Initial release
- Basic shell scanning
- Vulnerability detection
- SMTP cracking

---

## 🤝 Contributing

This is a security research tool. If you want to contribute:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📧 Contact

- **Author**: @mrd4nd2 / @dandierexploit
- **Purpose**: Educational & Authorized Security Testing
- **License**: For authorized use only

---

## ⚖️ License & Terms

By using this tool, you agree to:
1. Use only on systems you own or have explicit permission to test
2. Follow all applicable laws and regulations
3. Not use for malicious purposes
4. Accept full responsibility for your actions
5. Indemnify the author from any misuse

**The author is NOT responsible for any misuse or damage caused by this tool.**

---

<div align="center">

**Use Responsibly | Test Ethically | Learn Continuously**

</div>
