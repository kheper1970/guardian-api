#!/usr/bin/env python3
import urllib.request, json
BASE = "https://combination-jack-sandwich-fifteen.trycloudflare.com"
for ep in ["/", "/status", "/health", "/latest", "/earthquakes", "/volcanoes", "/space-weather", "/asteroids", "/tsunami", "/briefing"]:
    try:
        with urllib.request.urlopen(f"{BASE}{ep}", timeout=10) as r:
            print(f"  {ep}: OK ({len(r.read())} bytes)")
    except Exception as e:
        print(f"  {ep}: FAIL ({e})")
