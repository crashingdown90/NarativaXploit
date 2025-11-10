#!/bin/bash

# Haxor.id Domain Extractor
# Quick script untuk ekstrak domain dari haxor.id

cd /Users/drefanmadiawan/Documents/Documents/Hacking/narativa-xploit

clear
echo "╔═══════════════════════════════════════════════════════╗"
echo "║        HAXOR.ID DOMAIN EXTRACTOR v2.0                 ║"
echo "║        Extract domains dari haxor.id                  ║"
echo "╚═══════════════════════════════════════════════════════╝"
echo ""
echo "Pilih filter domain:"
echo "  [1] All Recent Defaced Sites"
echo "  [2] Domain .id (Indonesia)"
echo "  [3] Domain .gov (Government)"
echo "  [4] Domain .edu (Education)"
echo "  [5] Domain .ac.id (Academic Indonesia)"
echo "  [6] Custom URL"
echo "  [0] Exit"
echo ""
read -p ">>( Pilihan Anda [0-6]: " choice

case $choice in
    1)
        URL="https://haxor.id"
        FILENAME="all_recent"
        ;;
    2)
        URL="https://haxor.id/?q=.id"
        FILENAME="id_domains"
        ;;
    3)
        URL="https://haxor.id/?q=.gov"
        FILENAME="gov_domains"
        ;;
    4)
        URL="https://haxor.id/?q=.edu"
        FILENAME="edu_domains"
        ;;
    5)
        URL="https://haxor.id/?q=.ac.id"
        FILENAME="acid_domains"
        ;;
    6)
        read -p "Masukkan URL custom: " URL
        FILENAME="custom_domains"
        ;;
    0)
        echo ""
        echo "[+] Goodbye!"
        exit 0
        ;;
    *)
        echo ""
        echo "[!] Pilihan tidak valid!"
        exit 1
        ;;
esac

echo ""
echo "[*] URL: $URL"
echo "[*] Mengekstrak domain dari haxor.id..."
echo "[*] Please wait..."
echo ""

# Run Python script
python3 << EOF
import sys
sys.path.insert(0, '.')
from modules.utils import haxor
import os

try:
    print('[+] Connecting to haxor.id...')
    domains = haxor.Extract('$URL')

    if domains:
        # Remove duplicates
        domains = list(set(domains))

        print(f'[+] Berhasil mengekstrak {len(domains)} domain unik')
        print()

        # Show first 20 domains
        print('Preview (20 domain pertama):')
        print('-' * 60)
        for i, domain in enumerate(domains[:20], 1):
            print(f'{i:2d}. {domain}')

        if len(domains) > 20:
            print(f'... dan {len(domains) - 20} domain lainnya')

        print()

        # Save to file
        output_dir = 'output/domains'
        os.makedirs(output_dir, exist_ok=True)
        output_file = f'{output_dir}/haxor_${FILENAME}.txt'

        with open(output_file, 'w') as f:
            for domain in domains:
                f.write(domain + '\n')

        print('[✓] SUKSES!')
        print(f'[✓] File: {output_file}')
        print(f'[✓] Total: {len(domains)} domain')
        print()
        print('[i] Anda bisa langsung gunakan file ini untuk scanning!')

    else:
        print('[-] Tidak ada domain yang ditemukan')
        print('[!] Kemungkinan:')
        print('    - Website haxor.id sedang down')
        print('    - Koneksi internet bermasalah')
        print('    - Filter tidak ada hasil')

except Exception as e:
    print(f'[!] Error: {e}')
    import traceback
    traceback.print_exc()

EOF

echo ""
echo "[+] Selesai!"
echo ""
