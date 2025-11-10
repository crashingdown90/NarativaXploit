# Narativa-Xploit Usage Guide

Complete guide for using Narativa-Xploit penetration testing framework.

---

## Table of Contents

1. [Quick Start](#quick-start)
2. [Shell Scanner](#1-shell-scanner)
3. [Vulnerability Scanner](#2-vulnerability-scanner-beta)
4. [SMTP Cracker](#3-smtp-cracker)
5. [WordPress Brute Force](#4-wordpress-brute-force)
6. [Log Extractor](#5-log-extractor)
7. [Helper Scripts](#helper-scripts)
8. [Advanced Usage](#advanced-usage)

---

## Quick Start

### Running Narativa-Xploit

```bash
cd /path/to/narativa-xploit
python3 narativa-xploit.py
```

You'll see the main menu:

```
[1]. Shell Scanner
[2]. Vulnerability Scanner (BETA)
[3]. Combo Smtp Cracker
[4]. Wp Private Brute Force
[5]. Extract Domain From Logs (High Domain)
```

---

## 1. Shell Scanner

Scans for backdoors and web shells on target websites.

### Usage

1. Select option `1` from main menu
2. Enter path to domain list file
3. Set thread count (recommended: 50-90)

### Input Format

Create a text file with one domain per line:

```
example.com
target1.com
target2.com
subdomain.example.com
```

### Output Files

Located in `output/results/`:

- `wso.txt` - WSO shells found
- `alfa.txt` - Alfa shells
- `tiny.txt` - Tiny File Manager
- `xleet.txt` - Xleet shells
- `themes.txt` - Theme directory shells
- `css.txt` - CSS directory shells
- `random.txt` - Other shell types

### Example

```bash
>>( Enter Your Choice: 1
>> Enter list domain (example: list.txt): targets.txt
Threads(50-90): 75
Run Script (Y/N): Y
```

### Detection Patterns

The scanner checks for:
- Password-protected shells (WSO, Alfa, X3XE)
- File managers (Tiny, FileFuns)
- Upload shells
- Common shell paths in themes, plugins, uploads

---

## 2. Vulnerability Scanner (BETA)

Comprehensive security scanning including CMS detection, SQLi, and exploitation.

### Usage

1. Select option `2` from main menu
2. Enter domain list file
3. Set thread count (50-100)

### Features

**CMS Detection:**
- WordPress
- Joomla
- Drupal
- OpenCart
- osCommerce
- vBulletin
- PrestaShop

Results saved in `data/cms/[cms-name].txt`

**SQL Injection:**
- Error-based detection
- Extracts URLs with parameters
- Tests for common SQL errors
- Attempts cPanel/FTP access with found usernames

Results: `output/results/sqlinjection_target.txt`

**Laravel .env Exploitation:**
- Scans 40+ common .env paths
- Extracts database credentials
- Extracts SMTP settings
- Extracts FTP credentials
- Attempts automatic exploitation

Results:
- `output/results/Config_results.txt` - Database configs
- `output/results/ftp_results.txt` - FTP credentials
- `output/results/smtp_results.txt` - SMTP credentials

**FTP Brute Force:**
- Automatic when FTP detected
- Username-based password generation
- Tests common patterns

Results: `output/results/crackedftp.txt`

**cPanel Brute Force:**
- Tests port 2083
- Common password patterns
- Username variations

Results: `output/results/cpanel.txt`

### Example

```bash
>>( Enter Your Choice: 2
>> Enter list domain (example: list.txt): vulnerable_sites.txt
Threads(50-100): 80
Run Script (Y/N): Y
```

---

## 3. SMTP Cracker

Multi-threaded SMTP credential brute forcing.

### Usage

1. Select option `3` from main menu
2. Follows Python 2 script (separate process)

### Input Format

Combo list format:
```
domain.com:username:password
mail.example.com:admin:pass123
smtp.site.com:user@domain.com:secret
```

### Features

- Auto-discovers SMTP server (multiple ports)
- Pattern-based password generation:
  - `%user%` - username
  - `%domain%` - domain name
  - `%null%` - empty password
  - `%special%` - special characters
- Email verification via IMAP
- Sends test emails
- Caching for speed

### Ports Tested

- 587 (SMTP submission)
- 465 (SMTP SSL)
- 25 (SMTP)
- 110 (POP3)
- 143 (IMAP)
- 993 (IMAP SSL)
- 995 (POP3 SSL)
- 26 (Alternative SMTP)

### Output

Results: `output/results/SMTPs.txt`

Format:
```
smtp.example.com:587|username|password|SUCCESS
```

---

## 4. WordPress Brute Force

Dedicated WordPress credential testing.

### Usage

1. Select option `4` from main menu
2. Enter WordPress site list (or press Enter for default: `data/cms/wordpress.txt`)
3. Set thread count (default: 50)

### Input Format

```
https://wordpress-site1.com
http://blog.example.com
https://news.site.com/blog
```

### Attack Methods

**1. XML-RPC (Primary)**
- More efficient
- Batch requests possible
- Often bypasses rate limiting
- No CAPTCHA protection usually

**2. wp-login.php (Fallback)**
- Traditional login form
- Session cookie handling
- Checks for admin dashboard access

### Password Generation

Uses keyword replacement:

- `[WPLOGIN]` → username
- `[DOMAIN]` → domain name
- `[UPPERLOGIN]` → uppercase username
- `[FULLDOMAIN]` → full URL
- `[LOWERLOGIN]` → lowercase username

Example wordlist:
```
[WPLOGIN]
[WPLOGIN]123
[DOMAIN]
admin
[WPLOGIN]@2024
```

Generates:
```
admin
admin123
example
admin
admin@2024
```

### Features

- Username enumeration via wp-json API
- Multi-threaded (30 threads)
- SSL/TLS support
- Random user-agent rotation
- Session management

### Output

Results: `output/results/wordpress-bflogs.txt`

Format:
```
https://site.com|username|password|SUCCESS
```

---

## 5. Log Extractor

Extracts and categorizes credentials from dump files.

### Usage

1. Select option `5` from main menu
2. Enter path to log file

### Input Format

Standard credential dump format:
```
site.com:email@domain.com:password123
example.gov:admin@example.gov:secret
facebook.com:user@email.com:pass456
```

Format: `site:email:password` (separated by colons)

### Categories

**High-Value Domains:**
- `.ac` - Academic
- `.gov` - Government
- `.edu` - Education
- `.go` - Government (international)
- `.gob` - Government (Spanish)

**Indonesian Domains:**
- `.id`
- `.co.id`
- `.ac.id`
- `.go.id`
- `.sch.id`

**Platform-Specific:**
- Facebook
- Instagram
- Spotify
- GitHub

### Output Files

Located in `output/logs/`:

- `highdomains_logs.txt` - Government/education
- `id_logs.txt` - Indonesian domains
- `facebook_logs.txt` - Facebook accounts
- `instagram_logs.txt` - Instagram accounts
- `spotify_logs.txt` - Spotify accounts
- `github_logs.txt` - GitHub accounts

### Example

```bash
>>( Enter Your Choice: 5
>> Logs File: dump_credentials.txt

[HIGHSITE] example.gov:admin@example.gov:password
[ID LOGS] university.ac.id:user@university.ac.id:secret
[FB] facebook.com:john@email.com:pass123
```

---

## Helper Scripts

### Haxor Domain Extractor

Extracts domains from haxor.id (Zone-H Indonesian mirror).

```bash
cd scripts
python3 run_haxor_auto.py
```

**Options:**

1. All recent defaced sites
2. Filter by `.id` domains
3. Filter by `.gov` domains
4. Filter by `.edu` domains
5. Filter by `.ac.id` domains
6. Custom URL

**Output:** `data/domains/domains_haxor.txt`

**Example:**

```bash
Pilihan [1-5 atau 0]: 2
[*] URL: https://haxor.id/?q=.id
[*] Mengekstrak domain...

[+] Berhasil mengekstrak 45 domain unik
[✓] Domain disimpan ke: domains_haxor.txt
```

### Usage with Main Tool

```bash
# Extract domains
cd scripts
echo "2" | python3 run_haxor_auto.py

# Use in scan
cd ..
python3 narativa-xploit.py
# Select option 1 or 2
# Input file: data/domains/domains_haxor.txt
```

---

## Advanced Usage

### Custom Wordlists

**Location:** `payloads/wordlists/`

**FTP Passwords:**
Edit `passwords_ftp.txt`:
```
username
username123
ftpuser
admin
```

**WordPress Passwords:**
Edit `passwords_wp.txt`:
```
[WPLOGIN]
[WPLOGIN]123
[DOMAIN]
admin
password
```

**User Agents:**
Edit `user-agents.txt` for custom user agents.

### Custom Shells

**Location:** `payloads/shells/`

Add your PHP shells to:
- `php/simple/` - Simple shells
- `php/advanced/` - Complex shells
- `archives/` - Zipped shells

### Threading

**Recommendations:**

- **Shell Scanner:** 50-90 threads
- **Vulnerability Scanner:** 50-100 threads
- **WordPress BF:** 30-50 threads (auto-managed)
- **SMTP Cracker:** Managed by tool

**Factors:**
- Your internet speed
- Target server capacity
- Risk of detection/blocking

**Lower threads if:**
- Getting many timeouts
- Unstable connection
- Want to stay stealthy

**Higher threads if:**
- Fast connection
- Large target list
- Time-sensitive testing

### Timeout Handling

Default timeouts:
- HTTP requests: 10-15 seconds
- FTP: 10 seconds
- SMTP: Variable

Modify in core scripts if needed.

### Output Management

**Appending Results:**
All tools append to existing files, allowing:
- Resume interrupted scans
- Combine multiple scan runs
- Incremental testing

**Clear Results:**
```bash
# Clear all results
rm output/results/*.txt
rm output/logs/*.txt

# Keep .gitkeep files
touch output/results/.gitkeep
touch output/logs/.gitkeep
```

---

## Tips & Best Practices

### Performance

1. **Start Small:** Test with 5-10 targets first
2. **Optimize Threads:** Find the sweet spot for your connection
3. **Monitor Resources:** Watch CPU/memory usage
4. **Use tmux/screen:** For long-running scans

### Stealth

1. **Lower Thread Count:** Reduces noise
2. **Add Delays:** Modify code to add sleep()
3. **Rotate User Agents:** Already implemented
4. **Use VPN/Proxy:** Not built-in, use external

### Organization

1. **Name Files Descriptively:**
   ```
   targets_2024-01-15.txt
   results_gov_sites.txt
   ```

2. **Keep Logs:**
   ```bash
   python3 narativa-xploit.py 2>&1 | tee scan_log.txt
   ```

3. **Backup Results:**
   ```bash
   tar -czf results_backup.tar.gz output/
   ```

### Troubleshooting

**Import Errors:**
```bash
# Ensure proper structure
ls -la modules/
ls -la core/

# Run from project root
cd /path/to/narativa-xploit
python3 narativa-xploit.py
```

**Module Not Found:**
```bash
# Check Python path
python3 -c "import sys; print('\n'.join(sys.path))"

# Reinstall requirements
pip3 install -r requirements.txt
```

**Permission Denied:**
```bash
chmod +x narativa-xploit.py
chmod +x scripts/*.py
```

**Timeouts:**
- Reduce thread count
- Check internet connection
- Verify target accessibility
- Consider geographic distance

---

## Security Notes

### Legal Requirements

✅ **Before Testing:**
- Get written authorization
- Define scope clearly
- Set testing timeframe
- Establish communication channels
- Agree on reporting format

✅ **During Testing:**
- Stay within scope
- Respect rate limits
- Avoid service disruption
- Document everything
- Report critical issues immediately

✅ **After Testing:**
- Provide detailed report
- Delete sensitive data
- Follow up on fixes
- Maintain confidentiality

### Responsible Disclosure

If you find vulnerabilities:

1. **Document:** Screenshot, steps to reproduce
2. **Report:** Contact site owner/security team
3. **Wait:** Give time to patch (typically 90 days)
4. **Verify:** Confirm fix is deployed
5. **Disclose:** Public disclosure with owner agreement

### Data Protection

- **Encrypt:** Sensitive results files
- **Delete:** Data after reporting
- **Secure:** Storage locations
- **Limit:** Access to need-to-know
- **Backup:** Encrypted backups only

---

## Support

For issues:
1. Check documentation
2. Review error messages
3. Search existing issues
4. Check file paths and permissions
5. Verify Python version (3.7+)

---

**Remember: Use Responsibly | Test Ethically | Learn Continuously**
