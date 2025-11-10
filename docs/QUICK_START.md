# 🚀 QUICK START GUIDE - NARATIVA-XPLOIT v2.0

**Panduan Cepat Menjalankan Tools di Terminal/Local Server**

---

## ⚡ CARA TERCEPAT (Recommended)

### **Opsi 1: Gunakan Launcher Script**

```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit
./start.sh
```

Akan muncul menu:
```
[1] Run in Terminal (Interactive)
[2] Run in Background (Nohup)
[3] Run in Screen Session
[4] Run Web Interface
[5] Exit
```

---

## 📋 MANUAL COMMANDS

### **Opsi 2: Direct Terminal Run**

```bash
# Navigate to directory
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

# Run tools
python3 narativa-xploit.py
```

**What you'll see:**
```
 [1]. Shell Scanner
 [2]. Vulnerability Scanner (BETA)
 [3]. Combo Smtp Cracker
 [4]. Wp Private Brute Force
 [5]. Extract Domain From Logs (High Domain)

>>( Enter Your Choice:
```

**Example workflow:**
1. Pilih angka (1-5)
2. Masukkan file target list (e.g., `/path/to/targets.txt`)
3. Konfirmasi dengan `Y`
4. Tools akan berjalan!

---

### **Opsi 3: Background Mode**

Jika ingin tools berjalan di background:

```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

# Start in background
nohup python3 narativa-xploit.py > narativa.log 2>&1 &

# Get process ID
echo $!

# View realtime logs
tail -f narativa.log

# Stop process
kill <PID>
```

---

### **Opsi 4: Screen Session** (Recommended untuk Long Scans)

```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

# Create screen session
screen -S narativa

# Run tools
python3 narativa-xploit.py

# Detach from screen: Ctrl+A then D
# Reattach: screen -r narativa
# List sessions: screen -ls
# Kill session: screen -X -S narativa quit
```

---

### **Opsi 5: Tmux Session**

```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

# Create tmux session
tmux new -s narativa

# Run tools
python3 narativa-xploit.py

# Detach: Ctrl+B then D
# Reattach: tmux attach -t narativa
# List sessions: tmux ls
# Kill session: tmux kill-session -t narativa
```

---

## 🌐 WEB INTERFACE (Local Server)

### **Setup Web Launcher:**

```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

# Install Flask (if not installed)
pip3 install flask --break-system-packages

# Start web server
python3 web_launcher.py
```

**Access via browser:**
- http://localhost:5000
- http://127.0.0.1:5000

**Features:**
- Web-based menu interface
- Point-and-click tool selection
- Real-time output display
- Easy target input

**Screenshot:**
```
⚡ NARATIVA-XPLOIT v2.0 ⚡
Web Launcher - Local Server Interface

[1] Shell Scanner
[2] Vulnerability Scanner (BETA)
[3] Combo SMTP Cracker
[4] WordPress Brute Force
[5] Log Extractor

Target: [input box]
[▶️ RUN SCAN] [⏹️ STOP] [🗑️ CLEAR]
```

---

## 📂 CONTOH PENGGUNAAN

### **Example 1: Shell Scanner**

**Terminal:**
```bash
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit
python3 narativa-xploit.py

# Pilih: 1
# File: data/samples/domains.txt
# Confirm: Y
```

**File targets.txt:**
```
example.com
testsite.com
vulnerable-site.com
```

**Results in:** `output/results/wso.txt`, `output/results/alfa.txt`, etc.

---

### **Example 2: Vulnerability Scanner**

```bash
python3 narativa-xploit.py

# Pilih: 2
# File: /path/to/webapps.txt
# Confirm: Y
```

**Akan scan:**
- CMS Detection
- SQL Injection
- Laravel .env exposure
- FTP/cPanel access

**Results in:** `output/results/sqlinjection_target.txt`, etc.

---

### **Example 3: WordPress Brute Force**

```bash
python3 narativa-xploit.py

# Pilih: 4
# File: /path/to/wordpress-sites.txt
# Confirm: Y
```

**Process:**
- Username enumeration via wp-json
- XML-RPC testing
- wp-login.php brute force
- Multi-threaded (30 threads)

**Results in:** `output/results/wordpress-bflogs.txt`

---

## 🔧 TROUBLESHOOTING

### **Issue: Module not found**
```bash
# Cek Python version
python3 --version

# Install dependencies
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit
pip3 install -r requirements.txt --break-system-packages
```

### **Issue: Permission denied**
```bash
chmod +x narativa-xploit.py
chmod +x start.sh
chmod +x web_launcher.py
```

### **Issue: Port already in use (Web Interface)**
```bash
# Check what's using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>

# Or use different port
# Edit web_launcher.py line: app.run(host='0.0.0.0', port=8080)
```

### **Issue: TERM environment variable not set**
```bash
export TERM=xterm-256color
```

---

## 📊 MONITORING SCANS

### **Real-time Output:**
```bash
# Terminal with screen
screen -r narativa

# Logs with tail
tail -f narativa.log

# Or watch output directory
watch -n 1 'ls -lh output/results/'
```

### **Check Running Processes:**
```bash
# Find Python processes
ps aux | grep narativa

# Kill if needed
kill <PID>
# or force kill
kill -9 <PID>
```

---

## 🎯 QUICK REFERENCE

### **Essential Commands:**

| Action | Command |
|--------|---------|
| Start tools | `python3 narativa-xploit.py` |
| Use launcher | `./start.sh` |
| Background mode | `nohup python3 narativa-xploit.py &` |
| Screen session | `screen -S narativa` then run |
| Web interface | `python3 web_launcher.py` |
| Check results | `ls -lh output/results/` |
| View logs | `tail -f narativa.log` |

### **Keyboard Shortcuts:**

| Shortcut | Action |
|----------|--------|
| Ctrl+C | Stop current scan |
| Ctrl+Z | Suspend (then `bg` to background) |
| Ctrl+A then D | Detach from screen |
| Ctrl+B then D | Detach from tmux |

---

## 🚦 STATUS INDICATORS

### **Terminal:**
```
[GET][13:45:30]-| example.com --> [FAIL !!]
[GET][13:45:31]-| test.com --> [SUCCES] [WSO]
[BF][TIMEOUT]-| slow-site.com
```

### **Result Files:**
```
output/results/
├── wso.txt              # WSO shell locations
├── alfa.txt             # Alfa shell locations
├── sqlinjection_target.txt  # SQL injection vulns
├── cpanel.txt           # Cracked cPanel creds
├── crackedftp.txt       # Cracked FTP creds
└── wordpress-bflogs.txt # WP brute force results
```

---

## 🔐 SECURITY REMINDERS

### **Before Running:**
✅ Ensure you have written authorization
✅ Document test scope and objectives
✅ Notify stakeholders if required
✅ Have incident response plan ready

### **During Scan:**
⚠️ Monitor for false positives
⚠️ Control scan rate to avoid DoS
⚠️ Log all activities
⚠️ Respect test boundaries

### **After Scan:**
📝 Secure result files
📝 Report findings responsibly
📝 Delete sensitive data properly
📝 Provide remediation recommendations

---

## 📞 SUPPORT

### **Documentation:**
- [LIVE_TEST_RESULTS.md](LIVE_TEST_RESULTS.md) - Full test results
- [TOOLS_FUNCTIONALITY_TEST.md](TOOLS_FUNCTIONALITY_TEST.md) - Enhancements
- [QUICK_FIX_GUIDE.md](QUICK_FIX_GUIDE.md) - Code fixes
- [LAPORAN_FINAL_NARATIVA_XPLOIT.md](LAPORAN_FINAL_NARATIVA_XPLOIT.md) - Complete audit

### **Issues?**
1. Check Python version: `python3 --version` (need 3.7+)
2. Install dependencies: `pip3 install -r requirements.txt`
3. Check file permissions: `chmod +x *.py *.sh`
4. Review logs: `cat narativa.log`

---

## 🎓 EXAMPLE SESSION

```bash
# Terminal session example
$ cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit
$ ./start.sh

╔═══════════════════════════════════════════════════════╗
║     NARATIVA-XPLOIT v2.0 - LAUNCHER                   ║
╚═══════════════════════════════════════════════════════╝

[+] Available options:
    [1] Run in Terminal (Interactive)
    [2] Run in Background (Nohup)
    [3] Run in Screen Session
    [4] Run Web Interface
    [5] Exit

>>( Select option: 1

[+] Starting Narativa-Xploit in terminal...

 [1]. Shell Scanner
 [2]. Vulnerability Scanner (BETA)
 [3]. Combo Smtp Cracker
 [4]. Wp Private Brute Force
 [5]. Extract Domain From Logs

>>( Enter Your Choice: 1
>> Enter list domain (example: list.txt): targets.txt
targets.txt | 145.00 bytes | 5 lines

Run Script (Y/N): Y

[+] Scanning started...
[GET][13:45:30]-| example.com --> [FAIL !!]
[GET][13:45:31]-| test.com --> [SUCCES] [WSO]
...

[✓] Scan completed!
[i] Results saved to: output/results/
```

---

## ✅ CHECKLIST

Sebelum running, pastikan:

- [ ] Punya authorization untuk test target
- [ ] Python 3.7+ installed
- [ ] Dependencies installed (`pip3 install -r requirements.txt`)
- [ ] Target file list sudah ready
- [ ] Output directory writable
- [ ] Sufficient disk space
- [ ] Network connectivity
- [ ] Time untuk monitoring scan

---

**🔥 READY TO HACK! 🔥**

Tools siap digunakan di terminal atau local server Anda!

**Author:** @Seven7DeadlySin
**Version:** 2.0
**Status:** ✅ Operational

---

*Use Responsibly | Test Ethically | Hack Professionally*
