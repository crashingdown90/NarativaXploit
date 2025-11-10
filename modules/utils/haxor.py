"""
Narativa-Xploit v2.0 - Enhanced Haxor Domain Collector
Author: @Seven7DeadlySin

Advanced domain collection utility with multiple sources and configurations
Supports pagination, filtering, deduplication, and batch processing
"""

import re
import os
import time
import json
from typing import List, Dict, Set, Optional
from datetime import datetime
from urllib.parse import urljoin, urlparse

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    print('[!] Installing required dependencies...')
    os.system('pip install requests urllib3')
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry

try:
    from .base.base_collector import BaseCollector
except ImportError:
    # Fallback if base_collector not available
    class BaseCollector:
        def __init__(self, config=None):
            self.config = config
            self.results = []
            self.errors = []
            self.stats = {'total_processed': 0, 'successful': 0, 'failed': 0}
            self.session = self._create_session()

        def _create_session(self):
            session = requests.Session()
            retry = Retry(total=3, backoff_factor=0.3, status_forcelist=[429, 500, 502, 503, 504])
            adapter = HTTPAdapter(max_retries=retry)
            session.mount("http://", adapter)
            session.mount("https://", adapter)
            return session


class HaxorCollector(BaseCollector):
    """
    Enhanced Haxor.id domain collector with advanced features

    Features:
    - Multiple page scraping
    - Domain filtering by TLD
    - Deduplication
    - Progress tracking
    - Export to multiple formats
    - Rate limiting
    - Error recovery
    """

    BASE_URLS = {
        'haxor_id': 'https://haxor.id/archive-page/page/',
        'haxor_archive': 'https://haxor.id/archive/',
        'haxor_search': 'https://haxor.id/?s='
    }

    def __init__(self, config: Optional[Dict] = None):
        """
        Initialize HaxorCollector

        Args:
            config: Configuration dictionary
        """
        super().__init__(config)
        self.domains: Set[str] = set()
        self.domain_details: List[Dict] = []
        self.stats['domains_found'] = 0
        self.stats['pages_scraped'] = 0
        self.stats['duplicates_filtered'] = 0

    def collect(self,
                pages: int = 10,
                source: str = 'haxor_id',
                tld_filter: Optional[List[str]] = None,
                exclude_subdomains: bool = False,
                min_length: int = 4,
                max_length: int = 63,
                delay: float = 1.0,
                show_progress: bool = True) -> List[str]:
        """
        Collect domains with advanced options

        Args:
            pages: Number of pages to scrape (default: 10)
            source: Source to use ('haxor_id', 'haxor_archive', 'haxor_search')
            tld_filter: List of TLDs to include (e.g., ['id', 'com', 'net'])
            exclude_subdomains: Only include root domains
            min_length: Minimum domain length
            max_length: Maximum domain length
            delay: Delay between requests in seconds
            show_progress: Show progress information

        Returns:
            List of unique domains
        """
        self.start_timer()

        if show_progress:
            print(f"\n{'='*60}")
            print(f"  Haxor Domain Collector - Enhanced Edition")
            print(f"{'='*60}")
            print(f"[+] Configuration:")
            print(f"    - Pages to scrape: {pages}")
            print(f"    - Source: {source}")
            print(f"    - TLD Filter: {tld_filter or 'All'}")
            print(f"    - Exclude Subdomains: {exclude_subdomains}")
            print(f"    - Domain Length: {min_length}-{max_length} chars")
            print(f"    - Delay: {delay}s")
            print(f"{'='*60}\n")

        # Scrape multiple pages
        for page_num in range(1, pages + 1):
            if show_progress:
                print(f"[*] Scraping page {page_num}/{pages}...", end=' ')

            try:
                domains = self._scrape_page(page_num, source)

                # Apply filters
                filtered_domains = self._apply_filters(
                    domains,
                    tld_filter=tld_filter,
                    exclude_subdomains=exclude_subdomains,
                    min_length=min_length,
                    max_length=max_length
                )

                # Add to collection
                before_count = len(self.domains)
                self.domains.update(filtered_domains)
                after_count = len(self.domains)

                new_domains = after_count - before_count
                duplicates = len(filtered_domains) - new_domains

                self.stats['pages_scraped'] += 1
                self.stats['domains_found'] = len(self.domains)
                self.stats['duplicates_filtered'] += duplicates

                if show_progress:
                    print(f"Found {len(filtered_domains)} domains ({new_domains} new, {duplicates} duplicates)")

                # Delay between requests
                if page_num < pages:
                    time.sleep(delay)

            except Exception as e:
                self.add_error(e, {'page': page_num, 'source': source})
                if show_progress:
                    print(f"ERROR: {str(e)}")
                continue

        self.stop_timer()

        # Convert set to sorted list
        domain_list = sorted(list(self.domains))

        if show_progress:
            self._print_summary()

        return domain_list

    def _scrape_page(self, page_num: int, source: str) -> List[str]:
        """
        Scrape a single page for domains

        Args:
            page_num: Page number to scrape
            source: Source URL type

        Returns:
            List of domains found on page
        """
        # Build URL
        if source in self.BASE_URLS:
            base_url = self.BASE_URLS[source]
            if source == 'haxor_id':
                url = f"{base_url}{page_num}/"
            elif source == 'haxor_archive':
                url = f"{base_url}{page_num}/"
            else:
                url = base_url
        else:
            url = source  # Custom URL

        # Fetch page
        try:
            response = self.session.get(
                url,
                timeout=30,
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            )
            response.raise_for_status()
        except requests.RequestException as e:
            raise Exception(f"Failed to fetch {url}: {str(e)}")

        # Extract domains
        domains = self._extract_domains(response.text)

        return domains

    def _extract_domains(self, html_content: str) -> List[str]:
        """
        Extract domains from HTML content

        Args:
            html_content: HTML content to parse

        Returns:
            List of extracted domains
        """
        domains = []

        # Pattern 1: Extract from href attributes
        href_pattern = re.compile(r'href=["\'](https?://.*?)["\']')
        href_matches = href_pattern.findall(html_content)

        for url in href_matches:
            domain = self._extract_domain_from_url(url)
            if domain:
                domains.append(domain)

        # Pattern 2: Extract from text content (direct domain mentions)
        domain_pattern = re.compile(r'\b([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}\b')
        text_matches = domain_pattern.findall(html_content)

        for match in text_matches:
            if isinstance(match, tuple):
                domain = ''.join(match)
            else:
                domain = match

            # Clean and validate
            domain = domain.strip().lower()
            if self._is_valid_domain(domain):
                domains.append(domain)

        return domains

    def _extract_domain_from_url(self, url: str) -> Optional[str]:
        """
        Extract domain from URL

        Args:
            url: URL string

        Returns:
            Domain or None
        """
        try:
            # Remove protocol
            domain = re.sub(r'^https?://', '', url)
            # Remove path
            domain = re.sub(r'/.*', '', domain)
            # Remove port
            domain = re.sub(r':\d+$', '', domain)
            # Clean
            domain = domain.strip().lower()

            if self._is_valid_domain(domain):
                return domain
        except:
            pass

        return None

    def _is_valid_domain(self, domain: str) -> bool:
        """
        Validate domain format

        Args:
            domain: Domain string

        Returns:
            True if valid, False otherwise
        """
        # Basic validation
        if not domain or len(domain) < 4 or len(domain) > 253:
            return False

        # Check format
        domain_pattern = re.compile(
            r'^([a-z0-9]([a-z0-9\-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$'
        )

        if not domain_pattern.match(domain):
            return False

        # Exclude common non-target domains
        exclude_list = [
            'google.com', 'facebook.com', 'twitter.com', 'instagram.com',
            'youtube.com', 'linkedin.com', 'github.com', 'stackoverflow.com',
            'wordpress.org', 'w3.org', 'mozilla.org', 'apache.org',
            'haxor.id', 'blogspot.com', 'wordpress.com'
        ]

        if domain in exclude_list:
            return False

        return True

    def _apply_filters(self,
                      domains: List[str],
                      tld_filter: Optional[List[str]] = None,
                      exclude_subdomains: bool = False,
                      min_length: int = 4,
                      max_length: int = 63) -> List[str]:
        """
        Apply filters to domain list

        Args:
            domains: List of domains
            tld_filter: TLD filter list
            exclude_subdomains: Exclude subdomains flag
            min_length: Minimum domain length
            max_length: Maximum domain length

        Returns:
            Filtered domain list
        """
        filtered = []

        for domain in domains:
            # Length filter
            if len(domain) < min_length or len(domain) > max_length:
                continue

            # TLD filter
            if tld_filter:
                tld = domain.split('.')[-1]
                if tld not in tld_filter:
                    continue

            # Subdomain filter
            if exclude_subdomains:
                parts = domain.split('.')
                if len(parts) > 2:
                    # Keep only root domain
                    domain = '.'.join(parts[-2:])

            filtered.append(domain)

        return filtered

    def _print_summary(self):
        """Print collection summary"""
        print(f"\n{'='*60}")
        print(f"  Collection Summary")
        print(f"{'='*60}")
        print(f"[+] Total Domains Found: {self.stats['domains_found']}")
        print(f"[+] Pages Scraped: {self.stats['pages_scraped']}")
        print(f"[+] Duplicates Filtered: {self.stats['duplicates_filtered']}")
        print(f"[+] Duration: {self.stats.get('duration', 0):.2f}s")
        print(f"{'='*60}\n")

    def save_domains(self,
                     filepath: str,
                     format: str = 'txt',
                     include_metadata: bool = False):
        """
        Save collected domains to file

        Args:
            filepath: Output file path
            format: Output format ('txt', 'json', 'csv')
            include_metadata: Include collection metadata
        """
        os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)

        domain_list = sorted(list(self.domains))

        if format == 'txt':
            with open(filepath, 'w') as f:
                if include_metadata:
                    f.write(f"# Haxor Domain Collection\n")
                    f.write(f"# Date: {datetime.now().isoformat()}\n")
                    f.write(f"# Total: {len(domain_list)}\n")
                    f.write(f"# Pages: {self.stats['pages_scraped']}\n\n")

                for domain in domain_list:
                    f.write(f"{domain}\n")

        elif format == 'json':
            data = {
                'domains': domain_list,
                'metadata': {
                    'total': len(domain_list),
                    'collection_date': datetime.now().isoformat(),
                    'stats': self.stats
                }
            } if include_metadata else {'domains': domain_list}

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)

        elif format == 'csv':
            import csv
            with open(filepath, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['Domain'])
                for domain in domain_list:
                    writer.writerow([domain])

        print(f"[+] Domains saved to: {filepath}")

    def get_domains(self) -> List[str]:
        """Get collected domains as list"""
        return sorted(list(self.domains))

    def clear(self):
        """Clear collected domains"""
        self.domains.clear()
        self.domain_details.clear()
        self.stats['domains_found'] = 0


# Legacy function for backward compatibility
def Extract(url):
    """
    Legacy extract function (backward compatible)

    Args:
        url: URL to extract domains from

    Returns:
        List of extracted domains
    """
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
    except Exception as e:
        print(f'[!] Error fetching {url}: {str(e)}')
        return []

    html_content = response.text
    pattern = re.compile(r'href=["\'](https?://.*?)["\']')
    matches = pattern.findall(html_content)

    extracted_urls = []
    if matches:
        for href_value in matches:
            href_value = re.sub(r'^https?://', '', href_value)
            href_value = re.sub(r'/.*', '', href_value)
            extracted_urls.append(href_value)

    return extracted_urls


# CLI Interface
def main():
    """Main CLI interface"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Haxor Domain Collector - Enhanced Edition',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Collect 10 pages with default settings
  python -m modules.utils.haxor

  # Collect 50 pages with .id domains only
  python -m modules.utils.haxor -p 50 --tld id

  # Collect with multiple TLDs and save to JSON
  python -m modules.utils.haxor -p 20 --tld id com net -f json -o domains.json

  # Exclude subdomains and set delay
  python -m modules.utils.haxor -p 15 --no-subdomains --delay 2.0
        """
    )

    parser.add_argument('-p', '--pages', type=int, default=10,
                       help='Number of pages to scrape (default: 10)')
    parser.add_argument('-s', '--source', default='haxor_id',
                       choices=['haxor_id', 'haxor_archive'],
                       help='Source to scrape (default: haxor_id)')
    parser.add_argument('--tld', nargs='+',
                       help='Filter by TLD (e.g., --tld id com net)')
    parser.add_argument('--no-subdomains', action='store_true',
                       help='Exclude subdomains, keep only root domains')
    parser.add_argument('--min-length', type=int, default=4,
                       help='Minimum domain length (default: 4)')
    parser.add_argument('--max-length', type=int, default=63,
                       help='Maximum domain length (default: 63)')
    parser.add_argument('--delay', type=float, default=1.0,
                       help='Delay between requests in seconds (default: 1.0)')
    parser.add_argument('-o', '--output', default='output/domains/haxor_domains.txt',
                       help='Output file path')
    parser.add_argument('-f', '--format', default='txt',
                       choices=['txt', 'json', 'csv'],
                       help='Output format (default: txt)')
    parser.add_argument('--metadata', action='store_true',
                       help='Include metadata in output')
    parser.add_argument('-q', '--quiet', action='store_true',
                       help='Quiet mode (no progress output)')

    args = parser.parse_args()

    # Create collector
    collector = HaxorCollector()

    # Collect domains
    try:
        domains = collector.collect(
            pages=args.pages,
            source=args.source,
            tld_filter=args.tld,
            exclude_subdomains=args.no_subdomains,
            min_length=args.min_length,
            max_length=args.max_length,
            delay=args.delay,
            show_progress=not args.quiet
        )

        # Save results
        collector.save_domains(
            filepath=args.output,
            format=args.format,
            include_metadata=args.metadata
        )

        if not args.quiet:
            print(f"\n[+] Successfully collected {len(domains)} unique domains!")
            print(f"[+] Saved to: {args.output}")

    except KeyboardInterrupt:
        print("\n[!] Collection interrupted by user")
        if len(collector.domains) > 0:
            print(f"[*] Saving {len(collector.domains)} domains collected so far...")
            collector.save_domains(args.output, args.format)
    except Exception as e:
        print(f"\n[!] Error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()       