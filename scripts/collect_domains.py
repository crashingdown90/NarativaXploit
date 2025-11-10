#!/usr/bin/env python3
"""
Narativa-Xploit - Domain Collection Script
Easy-to-use script for collecting domains using HaxorCollector

Usage:
    python scripts/collect_domains.py
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.utils.haxor import HaxorCollector


def main():
    """Main function with pre-configured options"""

    print("""
╔══════════════════════════════════════════════════════════════╗
║         Narativa-Xploit Domain Collector                     ║
║                 Enhanced Edition                             ║
╚══════════════════════════════════════════════════════════════╝
    """)

    print("\nPilih Mode Pengumpulan:")
    print("=" * 60)
    print("1. Quick Mode     - 10 pages, semua TLD (~ 50-100 domains)")
    print("2. Standard Mode  - 25 pages, semua TLD (~ 150-250 domains)")
    print("3. Advanced Mode  - 50 pages, semua TLD (~ 300-500 domains)")
    print("4. Maximum Mode   - 100 pages, semua TLD (~ 600-1000 domains)")
    print("5. Indonesia Only - 50 pages, .id only (~ 200-400 domains)")
    print("6. Custom Mode    - Konfigurasi manual")
    print("=" * 60)

    choice = input("\nPilih mode (1-6): ").strip()

    # Pre-configured options
    configs = {
        '1': {
            'pages': 10,
            'tld_filter': None,
            'exclude_subdomains': False,
            'delay': 1.0,
            'output': 'output/domains/haxor_quick.txt'
        },
        '2': {
            'pages': 25,
            'tld_filter': None,
            'exclude_subdomains': False,
            'delay': 1.0,
            'output': 'output/domains/haxor_standard.txt'
        },
        '3': {
            'pages': 50,
            'tld_filter': None,
            'exclude_subdomains': False,
            'delay': 0.8,
            'output': 'output/domains/haxor_advanced.txt'
        },
        '4': {
            'pages': 100,
            'tld_filter': None,
            'exclude_subdomains': False,
            'delay': 0.5,
            'output': 'output/domains/haxor_maximum.txt'
        },
        '5': {
            'pages': 50,
            'tld_filter': ['id'],
            'exclude_subdomains': False,
            'delay': 0.8,
            'output': 'output/domains/haxor_id_only.txt'
        },
    }

    if choice == '6':
        # Custom configuration
        print("\n[*] Custom Configuration")
        pages = int(input("Jumlah halaman (1-200): ").strip() or "25")

        tld_input = input("Filter TLD (contoh: id,com,net atau enter untuk semua): ").strip()
        tld_filter = tld_input.split(',') if tld_input else None

        exclude_sub = input("Exclude subdomains? (y/n): ").strip().lower() == 'y'

        delay = float(input("Delay antar request dalam detik (0.5-5.0): ").strip() or "1.0")

        output = input("Output file (default: output/domains/haxor_custom.txt): ").strip()
        output = output or 'output/domains/haxor_custom.txt'

        config = {
            'pages': pages,
            'tld_filter': tld_filter,
            'exclude_subdomains': exclude_sub,
            'delay': delay,
            'output': output
        }
    elif choice in configs:
        config = configs[choice]
    else:
        print("[!] Invalid choice. Using Standard Mode.")
        config = configs['2']

    # Show configuration
    print("\n[+] Configuration:")
    print(f"    Pages: {config['pages']}")
    print(f"    TLD Filter: {config['tld_filter'] or 'All'}")
    print(f"    Exclude Subdomains: {config['exclude_subdomains']}")
    print(f"    Delay: {config['delay']}s")
    print(f"    Output: {config['output']}")

    confirm = input("\n[?] Start collection? (y/n): ").strip().lower()
    if confirm != 'y':
        print("[!] Collection cancelled.")
        return

    # Create collector
    collector = HaxorCollector()

    try:
        # Collect domains
        domains = collector.collect(
            pages=config['pages'],
            source='haxor_id',
            tld_filter=config['tld_filter'],
            exclude_subdomains=config['exclude_subdomains'],
            delay=config['delay'],
            show_progress=True
        )

        # Ask for output format
        print("\nPilih format output:")
        print("1. TXT (plain text)")
        print("2. JSON (with metadata)")
        print("3. CSV (spreadsheet)")
        print("4. All formats")

        format_choice = input("Pilih format (1-4): ").strip()

        formats = {
            '1': ['txt'],
            '2': ['json'],
            '3': ['csv'],
            '4': ['txt', 'json', 'csv']
        }

        selected_formats = formats.get(format_choice, ['txt'])

        # Save in selected formats
        for fmt in selected_formats:
            output_file = config['output'].replace('.txt', f'.{fmt}')
            collector.save_domains(
                filepath=output_file,
                format=fmt,
                include_metadata=(fmt == 'json')
            )

        print("\n" + "=" * 60)
        print(f"[+] SUCCESS! Collected {len(domains)} unique domains")
        print(f"[+] Output saved to: {config['output']}")
        print("=" * 60)

        # Show sample domains
        if len(domains) > 0:
            print("\n[*] Sample domains (first 10):")
            for i, domain in enumerate(domains[:10], 1):
                print(f"    {i}. {domain}")

            if len(domains) > 10:
                print(f"    ... and {len(domains) - 10} more")

    except KeyboardInterrupt:
        print("\n\n[!] Collection interrupted by user")
        if len(collector.domains) > 0:
            print(f"[*] Saving {len(collector.domains)} domains collected so far...")
            collector.save_domains(config['output'], 'txt')
            print(f"[+] Partial results saved to: {config['output']}")

    except Exception as e:
        print(f"\n[!] Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
