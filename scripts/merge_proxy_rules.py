#!/usr/bin/env python3
"""Fetch and merge B7's Loon proxy rules.

Default: print the merged Loon rule list to stdout.
Use --stats-only in CI to validate upstream sources without publishing copies.
Run locally with:
    python3 scripts/merge_proxy_rules.py > Proxy.list
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

SOURCES = {
    "Proxy.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Proxy/Proxy.list",
    "Proxy_Domain.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Proxy/Proxy_Domain.list",
    "GitHub.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/GitHub/GitHub.list",
    "Google.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Google/Google.list",
    "Telegram.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Telegram/Telegram.list",
    "Instagram.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Instagram/Instagram.list",
    "Twitter.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Twitter/Twitter.list",
    "Steam.list": "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/rule/Loon/Steam/Steam.list",
}

def rule_key(line: str):
    parts = [part.strip() for part in line.split(",")]
    kind = parts[0].upper()
    value = parts[1] if len(parts) > 1 else ""
    if kind != "USER-AGENT":
        value = value.casefold()
    return kind, value, tuple(part.casefold() for part in parts[2:])

def read_preferred_rules():
    preferred = set()
    root = Path(__file__).resolve().parents[1]
    for relative in ("rules/AI.list", "rules/Apple.list"):
        path = root / relative
        if not path.is_file():
            continue
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if line and not line.startswith("#"):
                preferred.add(rule_key(line))
    return preferred

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stats-only", action="store_true",
                        help="validate and print counts only; do not emit rule content")
    args = parser.parse_args()

    merged = []
    counts = {}
    for name, url in SOURCES.items():
        with urlopen(url, timeout=90) as response:
            content = response.read().decode("utf-8")
        if not content.strip():
            raise RuntimeError(f"Upstream source is empty: {name}")
        entries = [line.strip() for line in content.splitlines()
                   if line.strip() and not line.lstrip().startswith("#")]
        if name == "Proxy_Domain.list":
            entries = [
                "DOMAIN-SUFFIX," + line[1:] if line.startswith(".")
                else "DOMAIN," + line
                for line in entries
            ]
        if not entries:
            raise RuntimeError(f"No rules found in upstream source: {name}")
        counts[name] = len(entries)
        merged.extend(entries)

    preferred = read_preferred_rules()
    unique_by_key = {}
    for line in merged:
        key = rule_key(line)
        if key not in preferred:
            unique_by_key.setdefault(key, line)
    unique = list(unique_by_key.values())
    if not unique:
        raise RuntimeError("Generated rule list is empty")
    malformed = [line for line in unique if "," not in line]
    if malformed:
        raise RuntimeError(f"Malformed Loon rules: {malformed[:5]}")

    order = {"DOMAIN": 0, "DOMAIN-SUFFIX": 1, "DOMAIN-KEYWORD": 2,
             "USER-AGENT": 3, "IP-ASN": 4, "IP-CIDR": 5, "IP-CIDR6": 6}
    unique.sort(key=lambda line: (
        order.get(line.split(",", 1)[0].strip().upper(), 99),
        line.split(",", 1)[1].casefold()
        if "," in line and not line.startswith("USER-AGENT,")
        else (line.split(",", 1)[1] if "," in line else ""),
        line.casefold(),
    ))

    type_counts = Counter(line.split(",", 1)[0].strip().upper() for line in unique)
    print("Upstream sources:", file=__import__("sys").stderr)
    for name, count in counts.items():
        print(f"  {name}: {count}", file=__import__("sys").stderr)
    print(f"Input rules: {len(merged)}", file=__import__("sys").stderr)
    print(f"Duplicates and AI/Apple overlaps removed: {len(merged) - len(unique)}",
          file=__import__("sys").stderr)
    print(f"Final rules: {len(unique)}", file=__import__("sys").stderr)

    if args.stats_only:
        return

    header = [
        "# NAME: Proxy",
        "# SOURCE: blackmatrix7/ios_rule_script (upstream; not mirrored)",
        "# GENERATED: " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "# SOURCES: " + ", ".join(SOURCES),
        *[f"# {kind}: {type_counts[kind]}" for kind in sorted(type_counts)],
        "# TOTAL: " + str(len(unique)),
        "# Proxy_Domain entries converted to DOMAIN / DOMAIN-SUFFIX",
        "",
    ]
    print("\n".join(header + unique))

if __name__ == "__main__":
    main()
