"""Inject SDPOD Banner Gallery URLs from config/<portal>-sdpod-urls.json into the paste-ready HTML.

Usage:
    python scripts/apply_sdpod_urls.py hr
    python scripts/apply_sdpod_urls.py hr --check
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/apply_sdpod_urls.py <portal> [--check]")
        sys.exit(1)

    portal = sys.argv[1].lower()
    check_only = "--check" in sys.argv[2:]

    cfg_path = os.path.join(ROOT, "config", f"{portal}-sdpod-urls.json")
    if not os.path.isfile(cfg_path):
        print(f"Config not found: {cfg_path}")
        sys.exit(1)

    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    tpl_path = os.path.join(ROOT, cfg["template"])
    out_path = os.path.join(ROOT, cfg["output"])

    with open(tpl_path, "r", encoding="utf-8") as f:
        html = f.read()

    missing = []
    replaced = 0
    for key, val in cfg["urls"].items():
        if key not in html:
            print(f"WARNING: Placeholder {key} not found in template.")
            continue
        if not val or val == key or val.startswith("YOUR_SDPOD_"):
            missing.append((key, cfg.get("_source_files", {}).get(key, "")))
        else:
            html = html.replace(key, val)
            replaced += 1

    print(f"Portal: {portal} | Mapped: {replaced}/{len(cfg['urls'])} | Remaining placeholders: {len(missing)}")
    if missing:
        print("Still waiting for SDPOD Gallery upload URLs:")
        for k, src in missing:
            print(f"  - {k}  (upload: {src})")

    if check_only:
        sys.exit(1 if missing else 0)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote: {os.path.relpath(out_path, ROOT)}")

if __name__ == "__main__":
    main()
