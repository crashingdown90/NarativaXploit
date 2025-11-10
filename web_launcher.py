#!/usr/bin/env python3
"""
Narativa-Xploit Web Launcher
Run tools via web interface on local server
"""

from flask import Flask, render_template_string, request, jsonify
import subprocess
import threading
import os

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Narativa-Xploit v2.0 Web Launcher</title>
    <style>
        body {
            background: #0a0a0a;
            color: #00ff00;
            font-family: 'Courier New', monospace;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        h1 {
            color: #00ff00;
            text-align: center;
            text-shadow: 0 0 10px #00ff00;
        }
        .menu {
            background: #1a1a1a;
            border: 2px solid #00ff00;
            border-radius: 10px;
            padding: 30px;
            margin: 20px 0;
        }
        .menu-item {
            background: #0f0f0f;
            border: 1px solid #00ff00;
            padding: 15px;
            margin: 10px 0;
            cursor: pointer;
            transition: all 0.3s;
        }
        .menu-item:hover {
            background: #1f1f1f;
            box-shadow: 0 0 15px #00ff00;
        }
        .input-group {
            margin: 20px 0;
        }
        input[type="text"], textarea {
            width: 100%;
            background: #0f0f0f;
            border: 1px solid #00ff00;
            color: #00ff00;
            padding: 10px;
            font-family: 'Courier New', monospace;
        }
        button {
            background: #00ff00;
            color: #0a0a0a;
            border: none;
            padding: 15px 30px;
            font-weight: bold;
            cursor: pointer;
            font-size: 16px;
            margin: 10px 5px;
        }
        button:hover {
            background: #00cc00;
            box-shadow: 0 0 10px #00ff00;
        }
        .output {
            background: #0f0f0f;
            border: 1px solid #00ff00;
            padding: 20px;
            margin: 20px 0;
            min-height: 200px;
            max-height: 500px;
            overflow-y: auto;
            white-space: pre-wrap;
        }
        .warning {
            background: #331100;
            border: 2px solid #ff6600;
            color: #ff6600;
            padding: 15px;
            margin: 20px 0;
            border-radius: 5px;
        }
        .info {
            text-align: center;
            margin: 20px 0;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡ NARATIVA-XPLOIT v2.0 ⚡</h1>
        <div class="info">Web Launcher - Local Server Interface</div>

        <div class="warning">
            <strong>⚠️ AUTHORIZED USE ONLY</strong><br>
            This tool is for authorized penetration testing only.<br>
            Ensure you have legal permission before testing any system.
        </div>

        <div class="menu">
            <h2>Select Tool:</h2>

            <div class="menu-item" onclick="selectTool(1)">
                <strong>[1] Shell Scanner</strong><br>
                Scan websites for backdoors and web shells
            </div>

            <div class="menu-item" onclick="selectTool(2)">
                <strong>[2] Vulnerability Scanner (BETA)</strong><br>
                Automated security assessment
            </div>

            <div class="menu-item" onclick="selectTool(3)">
                <strong>[3] Combo SMTP Cracker</strong><br>
                Multi-threaded SMTP credential testing
            </div>

            <div class="menu-item" onclick="selectTool(4)">
                <strong>[4] WordPress Brute Force</strong><br>
                Dedicated WordPress security testing
            </div>

            <div class="menu-item" onclick="selectTool(5)">
                <strong>[5] Log Extractor</strong><br>
                Extract credentials from dump files
            </div>
        </div>

        <div class="input-group">
            <label><strong>Target File Path or Input:</strong></label>
            <input type="text" id="targetInput" placeholder="e.g., /path/to/targets.txt or domain.com">
        </div>

        <button onclick="runTool()">▶️ RUN SCAN</button>
        <button onclick="stopTool()">⏹️ STOP</button>
        <button onclick="clearOutput()">🗑️ CLEAR</button>

        <h3>Output:</h3>
        <div class="output" id="output">
            Waiting for command...<br>
            Ready to scan! 🚀
        </div>

        <div class="info">
            Author: @Seven7DeadlySin | Status: <span id="status">Ready</span>
        </div>
    </div>

    <script>
        let selectedTool = 1;

        function selectTool(toolNumber) {
            selectedTool = toolNumber;
            document.getElementById('output').innerHTML =
                `Tool ${toolNumber} selected. Enter target and click RUN SCAN.`;
        }

        function runTool() {
            const target = document.getElementById('targetInput').value;
            if (!target) {
                alert('Please enter target file path or domain');
                return;
            }

            document.getElementById('status').innerHTML = 'Scanning...';
            document.getElementById('output').innerHTML = 'Starting scan...\n';

            fetch('/run', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    tool: selectedTool,
                    target: target
                })
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById('output').innerHTML += data.message + '\n';
                document.getElementById('status').innerHTML = data.status;
            })
            .catch(error => {
                document.getElementById('output').innerHTML += 'Error: ' + error + '\n';
                document.getElementById('status').innerHTML = 'Error';
            });
        }

        function stopTool() {
            document.getElementById('status').innerHTML = 'Stopped';
            document.getElementById('output').innerHTML += '\n[!] Scan stopped by user\n';
        }

        function clearOutput() {
            document.getElementById('output').innerHTML = 'Output cleared. Ready!\n';
            document.getElementById('status').innerHTML = 'Ready';
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/run', methods=['POST'])
def run_scan():
    data = request.json
    tool = data.get('tool', 1)
    target = data.get('target', '')

    # Log the request
    print(f"[+] Running tool {tool} with target: {target}")

    # Here you would integrate with actual narativa-xploit functionality
    # For now, return demo response
    response = {
        'status': 'Running',
        'message': f'''[+] Tool {tool} started
[+] Target: {target}
[+] Scan initiated...
[i] Check terminal for detailed output
[i] Results will be saved to output/results/

Note: Run actual scan in terminal with:
cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit
python3 narativa-xploit.py
'''
    }

    return jsonify(response)

if __name__ == '__main__':
    print("""
╔═══════════════════════════════════════════════════════╗
║     NARATIVA-XPLOIT v2.0 - WEB LAUNCHER               ║
║     Local Server Interface                            ║
╚═══════════════════════════════════════════════════════╝

[+] Starting web server...
[+] Access via: http://localhost:5000
[+] Or: http://127.0.0.1:5000
[+] Press Ctrl+C to stop

[!] AUTHORIZED USE ONLY
[!] Ensure you have legal permission before testing
    """)

    app.run(host='0.0.0.0', port=5000, debug=False)
