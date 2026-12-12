"""
Clean tracking parameters from URLs.
"""

import argparse
import sys
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse


TRACKING_PARAMS = {
    # UTM
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_term",
    "utm_content",
    "utm_id",
    # Common click IDs
    "fbclid",
    "gclid",
    "gbraid",
    "wbraid",
    "msclkid",
    "twclid",
    "ttclid",
    "igshid",
    "mc_eid",
    "mc_cid",
    "_ga",
    "yclid",
    "dclid",
    "srsltid",
    "si",
    "ref",
    "ref_src",
    "ref_url",
}


def clean_url(url: str) -> str:
    """Remove tracking parameters from a URL."""
    parsed = urlparse(url)
    if not parsed.scheme:
        parsed = urlparse("https://" + url)

    query = parse_qs(parsed.query, keep_blank_values=True)
    cleaned_query = {
        k: v for k, v in query.items()
        if k.lower() not in TRACKING_PARAMS
    }

    new_query = urlencode(cleaned_query, doseq=True)
    cleaned = parsed._replace(query=new_query)
    result = urlunparse(cleaned)

    if result.endswith("?"):
        result = result[:-1]

    return result


def main():
    parser = argparse.ArgumentParser(
        description="Clean tracking parameters from URLs."
    )
    parser.add_argument(
        "url",
        nargs="?",
        help="URL to clean (if omitted, reads from stdin)",
    )
    args = parser.parse_args()

    if args.url:
        print(clean_url(args.url))
    else:
        for line in sys.stdin:
            line = line.strip()
            if line:
                print(clean_url(line))


if __name__ == "__main__":
    main()