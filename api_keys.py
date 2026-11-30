#!/usr/bin/env python3
"""Simple API key management for Guardian API."""
import json, os, time, hashlib, secrets
from pathlib import Path

KEYS_FILE = Path.home() / "dev/guardian-api/keys.json"

def load_keys():
    if KEYS_FILE.exists():
        return json.loads(KEYS_FILE.read_text())
    return {}

def save_keys(keys):
    KEYS_FILE.write_text(json.dumps(keys, indent=2))

def create_key(name, tier="free", rate_limit=100):
    keys = load_keys()
    key = "guardian-" + secrets.token_hex(16)
    keys[key] = {
        "name": name,
        "tier": tier,
        "rate_limit": rate_limit,
        "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "usage": 0,
        "active": True
    }
    save_keys(keys)
    return key

def validate_key(key):
    keys = load_keys()
    if key in keys and keys[key]["active"]:
        keys[key]["usage"] += 1
        save_keys(keys)
        return True
    return False

def list_keys():
    return load_keys()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "create":
        name = sys.argv[2] if len(sys.argv) > 2 else "default"
        tier = sys.argv[3] if len(sys.argv) > 3 else "free"
        key = create_key(name, tier)
        print(f"Key: {key}")
    elif len(sys.argv) > 1 and sys.argv[1] == "list":
        for k, v in list_keys().items():
            print(f"  {k}: {v['name']} ({v['tier']}, usage: {v['usage']})")
    else:
        print("Usage: api_keys.py create [name] [tier] | list")
