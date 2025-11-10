#!/bin/bash

# Narativa-Xploit v2.0 Launcher Script
# Quick start script for terminal

clear

echo "╔═══════════════════════════════════════════════════════╗"
echo "║     NARATIVA-XPLOIT v2.0 - LAUNCHER                   ║"
echo "║     Author: @Seven7DeadlySin                          ║"
echo "╚═══════════════════════════════════════════════════════╝"
echo ""
echo "[+] Checking Python version..."
python3 --version

echo ""
echo "[+] Current directory:"
pwd

echo ""
echo "[+] Available options:"
echo "    [1] Run in Terminal (Interactive)"
echo "    [2] Run in Background (Nohup)"
echo "    [3] Run in Screen Session"
echo "    [4] Run Web Interface"
echo "    [5] Exit"
echo ""
read -p ">>( Select option: " option

case $option in
    1)
        echo ""
        echo "[+] Starting Narativa-Xploit in terminal..."
        echo "[i] Press Ctrl+C to stop"
        echo ""
        sleep 1
        python3 narativa-xploit.py
        ;;
    2)
        echo ""
        echo "[+] Starting in background mode..."
        nohup python3 narativa-xploit.py > narativa.log 2>&1 &
        PID=$!
        echo "[✓] Started with PID: $PID"
        echo "[i] View logs: tail -f narativa.log"
        echo "[i] Stop with: kill $PID"
        ;;
    3)
        echo ""
        echo "[+] Starting in screen session..."
        screen -dmS narativa python3 narativa-xploit.py
        echo "[✓] Screen session 'narativa' created"
        echo "[i] Attach with: screen -r narativa"
        echo "[i] Detach with: Ctrl+A then D"
        ;;
    4)
        echo ""
        echo "[+] Starting web interface..."
        echo "[i] Install Flask first: pip3 install flask"
        echo "[i] Access via: http://localhost:5000"
        echo ""
        python3 web_launcher.py
        ;;
    5)
        echo ""
        echo "[+] Goodbye!"
        exit 0
        ;;
    *)
        echo ""
        echo "[!] Invalid option"
        exit 1
        ;;
esac
