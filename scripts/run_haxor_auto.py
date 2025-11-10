#!/usr/bin/env python3
import sys
import os
from Tools import Haxor

print("=" * 60)
print("           HAXOR.ID DOMAIN EXTRACTOR")
print("=" * 60)
print()

# URL options
url_options = {
    '1': 'https://haxor.id',
    '2': 'https://haxor.id/?q=.id',
    '3': 'https://haxor.id/?q=.gov',
    '4': 'https://haxor.id/?q=.edu',
    '5': 'https://haxor.id/?q=.ac.id'
}

print("Pilih URL atau masukkan custom:")
print("1. https://haxor.id (All recent)")
print("2. https://haxor.id/?q=.id (Domain .id)")
print("3. https://haxor.id/?q=.gov (Domain .gov)")
print("4. https://haxor.id/?q=.edu (Domain .edu)")
print("5. https://haxor.id/?q=.ac.id (Domain .ac.id)")
print("0. Custom URL")
print()

try:
    choice = input("Pilihan [1-5 atau 0]: ").strip()

    if choice == '0':
        url = input("Masukkan URL custom: ").strip()
    elif choice in url_options:
        url = url_options[choice]
    else:
        url = 'https://haxor.id'
        print(f"[!] Input tidak valid, menggunakan default")

    print()
    print(f"[*] URL: {url}")
    print("[*] Mengekstrak domain...")
    print()

    domains = Haxor.Extract(url)

    if domains:
        # Remove duplicates
        domains = list(set(domains))

        print(f"[+] Berhasil mengekstrak {len(domains)} domain unik")
        print()

        # Tampilkan semua domain
        print("Daftar Domain:")
        print("-" * 60)
        for i, domain in enumerate(domains, 1):
            print(f"{i}. {domain}")

        print()

        # Auto save
        output_file = "domains_haxor.txt"
        with open(output_file, 'w') as f:
            for domain in domains:
                f.write(domain + '\n')

        print(f"[✓] Domain disimpan ke: {output_file}")
        print(f"[✓] Total: {len(domains)} domain")

    else:
        print("[-] Tidak ada domain yang ditemukan")
        print("[!] Kemungkinan website sedang down atau koneksi bermasalah")

except KeyboardInterrupt:
    print("\n[!] Dibatalkan oleh user")
except Exception as e:
    print(f"[!] Error: {e}")
