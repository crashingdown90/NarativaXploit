#!/usr/bin/env python3
import sys
import os
from Tools import Haxor

print("=" * 60)
print("           HAXOR.ID DOMAIN EXTRACTOR")
print("=" * 60)
print()

# Input URL atau keyword
print("Contoh URL:")
print("  - https://haxor.id")
print("  - https://haxor.id/?q=.id")
print("  - https://haxor.id/?q=.gov")
print()

url = input("Masukkan URL haxor.id (atau tekan Enter untuk default): ").strip()

if not url:
    url = "https://haxor.id"
    print(f"[!] Menggunakan URL default: {url}")

print()
print("[*] Mengekstrak domain dari:", url)
print("[*] Mohon tunggu...")
print()

try:
    domains = Haxor.Extract(url)

    if domains:
        # Remove duplicates
        domains = list(set(domains))

        print(f"[+] Berhasil mengekstrak {len(domains)} domain unik")
        print()

        # Tampilkan preview 10 domain pertama
        print("Preview (10 domain pertama):")
        print("-" * 60)
        for i, domain in enumerate(domains[:10], 1):
            print(f"{i}. {domain}")

        if len(domains) > 10:
            print(f"... dan {len(domains) - 10} domain lainnya")

        print()

        # Simpan ke file
        output_file = input("Simpan ke file (default: domains_haxor.txt): ").strip()
        if not output_file:
            output_file = "domains_haxor.txt"

        with open(output_file, 'w') as f:
            for domain in domains:
                f.write(domain + '\n')

        print()
        print(f"[✓] Domain berhasil disimpan ke: {output_file}")
        print(f"[✓] Total: {len(domains)} domain")

    else:
        print("[-] Tidak ada domain yang ditemukan")
        print("[!] Kemungkinan:")
        print("    - Website haxor.id sedang down")
        print("    - URL tidak valid")
        print("    - Koneksi internet bermasalah")

except Exception as e:
    print(f"[!] Error: {e}")
    print()
    print("[!] Troubleshooting:")
    print("    - Pastikan koneksi internet aktif")
    print("    - Cek apakah haxor.id dapat diakses")
    print("    - Coba URL yang berbeda")
