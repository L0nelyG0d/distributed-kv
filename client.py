"""Tiny distributed KV client helpers.

This module exposes two helper functions you can call from Python or
import into a REPL / test: `put_all(nodes, key, value, timeout)` and
`get_any(nodes, key, timeout)`. The CLI was removed because you said
you'll use Postman instead.
"""

import json
from typing import List

import requests

DEFAULT_NODES = [
    "http://127.0.0.1:5001",
    "http://127.0.0.1:5002",
    "http://127.0.0.1:5003",
]

def put_all(nodes: List[str], key: str, value, timeout: float) -> int:
    ok = 0
    for base in nodes:
        try:
            r = requests.put(f"{base}/put", json={"key": key, "value": value}, timeout=timeout)
            if r.status_code == 200:
                ok += 1
        except requests.RequestException:
            pass
    return ok

def get_any(nodes: List[str], key: str, timeout: float):
    for base in nodes:
        try:
            r = requests.get(f"{base}/get", params={"key": key}, timeout=timeout)
            if r.status_code == 200:
                return base, r.json()
        except requests.RequestException:
            pass
    return None, None

def main():
    print("This module no longer provides a CLI.\n")
    print("Use Postman to call your nodes directly, or import these helpers:")
    print("  from client import put_all, get_any, DEFAULT_NODES")
    print("Example (in Python):")
    print("  put_all(DEFAULT_NODES, 'mykey', 'myvalue', 1.0)")


if __name__ == "__main__":
    main()
