# Sitemap Parser

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

Download and parse any website's sitemap.xml — list every URL, its last-modified date and priority, including sitemap indexes.

## Features

- Parses sitemap.xml from a URL or a local file
- Handles sitemap indexes (lists nested sitemaps)
- Shows last-modified date and priority for each URL
- Limit output with `--limit`
- Clear errors for missing sitemaps and bad XML

## How to Run

```bash
python3 sitemap_parser.py
```

```
python3 sitemap_parser.py https://example.com/sitemap.xml
python3 sitemap_parser.py https://example.com/sitemap.xml --limit 20
python3 sitemap_parser.py sitemap.xml
```

No installation needed — Python standard library only, no extra packages, no API keys.

## Example Output

```
Found 2 URL(s) in the sitemap:

  https://example.com/  (updated 2025-01-01)  [priority 1.0]
  https://example.com/about  (updated 2025-01-01)  [priority 0.8]
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
