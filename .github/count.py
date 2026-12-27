"""Count APKs across published releases and pre-releases, including paginated responses."""
import json
import sys
from pathlib import Path

data = sys.stdin.read().strip()
if not data:
    raise SystemExit("No GitHub response")
count = 0
while data:
    releases, end = json.JSONDecoder().raw_decode(data)
    data = data[end:].lstrip()
    count += sum(
        asset["download_count"]
        for release in releases if not release["draft"]
        for asset in release["assets"]
        if asset["name"].lower().endswith(".apk") and asset["state"] == "uploaded"
    )

label = f"{count:,}"
width = max(42, len(label) * 9 + 20)
Path("downloads.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{126+width}" height="26" role="img" aria-label="APK downloads: {label}">
  <title>APK downloads: {label}</title>
  <rect width="100%" height="26" rx="6" fill="#171717"/>
  <path d="M126 0 h{width-6} q6 0 6 6 v14 q0 6 -6 6 h-{width-6} Z" fill="#ff792e"/>
  <g font-family="Verdana, sans-serif" font-size="12" text-anchor="middle">
    <text x="63" y="17" fill="white">APK downloads</text>
    <text x="{126+width/2}" y="17" font-weight="bold" fill="black">{label}</text>
  </g>
</svg>
""", encoding="utf-8")
