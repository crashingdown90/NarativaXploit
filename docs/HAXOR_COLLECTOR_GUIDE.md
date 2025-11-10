# Haxor Domain Collector - Enhanced Edition

## Overview

Enhanced Haxor Domain Collector adalah utility yang powerful untuk mengumpulkan domain dari haxor.id dengan berbagai opsi konfigurasi. Tool ini dapat mengumpulkan **100+ domains** dengan mudah menggunakan fitur-fitur advanced.

## Features

- **Multi-page Scraping** - Scrape multiple halaman sekaligus
- **TLD Filtering** - Filter berdasarkan TLD (.id, .com, .net, dll)
- **Deduplication** - Otomatis menghapus domain duplikat
- **Progress Tracking** - Real-time progress dan statistik
- **Multiple Export Formats** - Export ke TXT, JSON, CSV
- **Rate Limiting** - Built-in delay untuk menghindari rate limit
- **Error Recovery** - Otomatis retry jika terjadi error
- **Subdomain Filtering** - Opsi untuk exclude subdomains

## Quick Start

### Method 1: Using Interactive Script (Recommended)

```bash
# Run interactive script
python scripts/collect_domains.py
```

Pilih mode yang tersedia:
1. **Quick Mode** (10 pages) → ~50-100 domains
2. **Standard Mode** (25 pages) → ~150-250 domains
3. **Advanced Mode** (50 pages) → ~300-500 domains
4. **Maximum Mode** (100 pages) → ~600-1000 domains
5. **Indonesia Only** (50 pages, .id only) → ~200-400 domains
6. **Custom Mode** → Konfigurasi manual

### Method 2: Using CLI

```bash
# Basic usage (10 pages)
python -m modules.utils.haxor

# Collect 50 pages
python -m modules.utils.haxor -p 50

# Collect with .id domains only
python -m modules.utils.haxor -p 50 --tld id

# Multiple TLDs
python -m modules.utils.haxor -p 30 --tld id com net

# Exclude subdomains
python -m modules.utils.haxor -p 25 --no-subdomains

# Custom output with JSON format
python -m modules.utils.haxor -p 40 -o domains.json -f json --metadata

# Maximum speed (lower delay)
python -m modules.utils.haxor -p 100 --delay 0.5
```

### Method 3: Using Python API

```python
from modules.utils.haxor import HaxorCollector

# Create collector
collector = HaxorCollector()

# Collect domains with configuration
domains = collector.collect(
    pages=50,                      # Number of pages to scrape
    source='haxor_id',            # Source website
    tld_filter=['id', 'com'],     # Filter by TLD
    exclude_subdomains=False,     # Include subdomains
    min_length=4,                 # Minimum domain length
    max_length=63,                # Maximum domain length
    delay=1.0,                    # Delay between requests
    show_progress=True            # Show progress
)

# Save results
collector.save_domains(
    filepath='output/domains/my_domains.txt',
    format='txt',
    include_metadata=False
)

# Get domains as list
domain_list = collector.get_domains()
print(f"Total domains: {len(domain_list)}")
```

## CLI Options

| Option | Description | Default | Example |
|--------|-------------|---------|---------|
| `-p, --pages` | Number of pages to scrape | 10 | `-p 50` |
| `-s, --source` | Source to use | haxor_id | `-s haxor_id` |
| `--tld` | Filter by TLD | All | `--tld id com` |
| `--no-subdomains` | Exclude subdomains | False | `--no-subdomains` |
| `--min-length` | Minimum domain length | 4 | `--min-length 6` |
| `--max-length` | Maximum domain length | 63 | `--max-length 30` |
| `--delay` | Delay between requests (seconds) | 1.0 | `--delay 0.5` |
| `-o, --output` | Output file path | output/domains/haxor_domains.txt | `-o results.txt` |
| `-f, --format` | Output format (txt/json/csv) | txt | `-f json` |
| `--metadata` | Include metadata in output | False | `--metadata` |
| `-q, --quiet` | Quiet mode (no progress) | False | `-q` |

## Usage Examples

### Example 1: Collect 100+ Domains (Basic)

```bash
# Collect 25 pages (should get ~200 domains)
python -m modules.utils.haxor -p 25 -o output/domains/collection1.txt
```

### Example 2: Indonesia Domains Only

```bash
# Collect 50 pages of .id domains
python -m modules.utils.haxor -p 50 --tld id -o output/domains/indonesia.txt
```

### Example 3: Maximum Collection

```bash
# Collect 100 pages with faster delay
python -m modules.utils.haxor -p 100 --delay 0.5 -o output/domains/maximum.txt
```

### Example 4: Multiple Formats

```bash
# Save in JSON with metadata
python -m modules.utils.haxor -p 30 -f json --metadata -o output/domains/data.json
```

### Example 5: Root Domains Only

```bash
# Collect root domains only (no subdomains)
python -m modules.utils.haxor -p 40 --no-subdomains -o output/domains/roots.txt
```

## Configuration Tips

### For Maximum Domains (500+)

```bash
python -m modules.utils.haxor -p 100 --delay 0.5 -o output/domains/max.txt
```

- **Pages**: 100+
- **Delay**: 0.5s (faster but respectful)
- **TLD**: All (no filter)
- **Estimated**: 600-1000 domains

### For Specific Target (Indonesia)

```bash
python -m modules.utils.haxor -p 50 --tld id go.id ac.id --no-subdomains -o output/domains/id.txt
```

- **Pages**: 50
- **TLD**: id, go.id, ac.id
- **Subdomains**: Excluded
- **Estimated**: 200-400 root domains

### For Quick Testing

```bash
python -m modules.utils.haxor -p 5 --delay 0.3 -o output/domains/test.txt
```

- **Pages**: 5
- **Delay**: 0.3s
- **Estimated**: 20-50 domains

## Output Formats

### TXT Format (Plain Text)
```
example1.com
example2.id
example3.net
...
```

### JSON Format (With Metadata)
```json
{
  "domains": [
    "example1.com",
    "example2.id"
  ],
  "metadata": {
    "total": 2,
    "collection_date": "2025-11-10T19:45:00",
    "stats": {
      "pages_scraped": 10,
      "domains_found": 2,
      "duplicates_filtered": 5,
      "duration": 15.3
    }
  }
}
```

### CSV Format
```csv
Domain
example1.com
example2.id
example3.net
```

## Advanced Usage

### Python API - Advanced Example

```python
from modules.utils.haxor import HaxorCollector

# Create collector with custom configuration
collector = HaxorCollector()

# Collect multiple batches
all_domains = []

# Batch 1: General domains
domains1 = collector.collect(pages=30, tld_filter=['com', 'net', 'org'])
all_domains.extend(domains1)

# Clear and collect batch 2: Indonesia domains
collector.clear()
domains2 = collector.collect(pages=50, tld_filter=['id'])
all_domains.extend(domains2)

# Save combined results
from datetime import datetime
output = f"output/domains/combined_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

with open(output, 'w') as f:
    for domain in sorted(set(all_domains)):
        f.write(f"{domain}\n")

print(f"Total unique domains: {len(set(all_domains))}")
```

### Integration with Other Modules

```python
from modules.utils.haxor import HaxorCollector
from modules.scanners.cms_detector import CMSDetector

# Step 1: Collect domains
collector = HaxorCollector()
domains = collector.collect(pages=30)

# Step 2: Scan for CMS
detector = CMSDetector()
for domain in domains:
    cms = detector.detect(f"http://{domain}")
    if cms:
        print(f"{domain} -> {cms}")
```

## Performance Tips

1. **Balance Speed and Respect**
   - Use delay 1.0s for normal operations
   - Use delay 0.5s for faster collection (still respectful)
   - Avoid delay < 0.3s

2. **Optimize Page Count**
   - 10 pages = ~100 domains
   - 25 pages = ~250 domains
   - 50 pages = ~500 domains
   - 100 pages = ~1000 domains

3. **Use Filters Wisely**
   - Use TLD filter to focus on specific regions
   - Use `--no-subdomains` to reduce noise
   - Use length filters for quality

4. **Error Handling**
   - Script continues on errors
   - Use Ctrl+C to stop (partial results saved)
   - Check logs for errors

## Troubleshooting

### Problem: Not getting enough domains

**Solution:**
- Increase pages: `-p 50` or `-p 100`
- Remove TLD filter to get all domains
- Reduce delay: `--delay 0.5`

### Problem: Too many subdomains

**Solution:**
- Use `--no-subdomains` flag
- This will keep only root domains

### Problem: Request timeout

**Solution:**
- Built-in retry mechanism (3 attempts)
- Increase delay: `--delay 2.0`
- Check internet connection

### Problem: Output file not created

**Solution:**
- Check directory exists: `mkdir -p output/domains`
- Check write permissions
- Use absolute path for output

## Statistics

The collector tracks and displays:
- Total domains found
- Pages scraped
- Duplicates filtered
- Duration
- Success/failure rate

Example output:
```
============================================================
  Collection Summary
============================================================
[+] Total Domains Found: 487
[+] Pages Scraped: 50
[+] Duplicates Filtered: 123
[+] Duration: 65.34s
============================================================
```

## Best Practices

1. **Start Small**: Test with 5-10 pages first
2. **Use Progress**: Enable progress to monitor collection
3. **Save Metadata**: Use JSON format with metadata for tracking
4. **Backup Results**: Save to dated files for version control
5. **Respect Rate Limits**: Don't set delay too low
6. **Filter Intelligently**: Use TLD and length filters
7. **Handle Interrupts**: Script saves partial results on Ctrl+C

## API Reference

### HaxorCollector Class

```python
class HaxorCollector(BaseCollector):
    def collect(pages, source, tld_filter, exclude_subdomains,
                min_length, max_length, delay, show_progress) -> List[str]
    def save_domains(filepath, format, include_metadata)
    def get_domains() -> List[str]
    def clear()
```

### Legacy Function

```python
def Extract(url) -> List[str]
```

For backward compatibility with old code.

## License

Part of Narativa-Xploit v2.0 Framework
Author: @Seven7DeadlySin

## Support

For issues or questions:
- Check [BUG_TRACKING_LIST.md](BUG_TRACKING_LIST.md)
- Review [USAGE.md](USAGE.md)
- Open GitHub issue
