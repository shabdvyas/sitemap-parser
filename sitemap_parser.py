#!/usr/bin/env python3
"""
Sitemap Parser - list every URL in a website's sitemap.xml.

Usage:
    python3 sitemap_parser.py https://example.com/sitemap.xml
    python3 sitemap_parser.py https://example.com/sitemap.xml --limit 20
    python3 sitemap_parser.py sitemap.xml        # local file also works
"""
import argparse
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET


def load_sitemap(source, timeout=10):
    """Return the sitemap XML text from a URL or a local file."""
    if os.path.exists(source):
        with open(source, encoding="utf-8") as fh:
            return fh.read(), None
    if not source.startswith(("http://", "https://")):
        source = "https://" + source
    try:
        with urllib.request.urlopen(source, timeout=timeout) as response:
            return response.read().decode("utf-8", errors="replace"), None
    except Exception as exc:  # noqa: BLE001
        return None, str(exc)


def parse_sitemap(xml_text):
    """Return (urls, nested_sitemaps) from sitemap XML."""
    urls, nested = [], []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        return urls, nested, f"Invalid XML: {exc}"
    ns = ""
    if root.tag.startswith("{"):
        ns = root.tag.split("}", 1)[0] + "}"

    def text_of(element, tag):
        child = element.find(f"{ns}{tag}")
        return child.text.strip() if child is not None and child.text else ""

    for entry in root:
        if entry.tag == f"{ns}url":
            urls.append({
                "loc": text_of(entry, "loc"),
                "lastmod": text_of(entry, "lastmod"),
                "changefreq": text_of(entry, "changefreq"),
                "priority": text_of(entry, "priority"),
            })
        elif entry.tag == f"{ns}sitemap":
            nested.append(text_of(entry, "loc"))
    return urls, nested, None


def main():
    parser = argparse.ArgumentParser(description="Sitemap Parser - list URLs in a sitemap.xml")
    parser.add_argument("source", nargs="?", default="https://example.com/sitemap.xml",
                        help="Sitemap URL or local file")
    parser.add_argument("--limit", type=int, default=0, help="Show only the first N URLs (0 = all)")
    args = parser.parse_args()

    xml_text, error = load_sitemap(args.source)
    if error:
        print(f"Error loading sitemap: {error}")
        return 1
    urls, nested, parse_error = parse_sitemap(xml_text)
    if parse_error:
        print(f"Error: {parse_error}")
        return 1

    if nested:
        print(f"Found a sitemap index with {len(nested)} nested sitemap(s):")
        for item in nested:
            print(f"  - {item}")
    print(f"\nFound {len(urls)} URL(s) in the sitemap:\n")
    shown = urls[: args.limit] if args.limit else urls
    for entry in shown:
        line = f"  {entry['loc']}"
        if entry["lastmod"]:
            line += f"  (updated {entry['lastmod']})"
        if entry["priority"]:
            line += f"  [priority {entry['priority']}]"
        print(line)
    if args.limit and len(urls) > args.limit:
        print(f"  ... and {len(urls) - args.limit} more (use --limit 0 to see all)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
