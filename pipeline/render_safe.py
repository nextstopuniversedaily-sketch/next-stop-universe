"""Run pipeline/render.py with sturdier Wikimedia Commons lookups.

Commons sometimes refuses search requests from GitHub's servers (rate limiting), which left Shorts with blank or
off-topic pictures. This wrapper, without changing render.py (whose hash decides which Shorts re-render):
  1. tries an exact file title first (a cheaper request than a search), for specs that name a known file;
  2. retries a failed search with growing pauses, and spaces requests out;
  3. relies on the image cache, which the workflow keeps between runs.
Usage: python pipeline/render_safe.py episodes/epNNN-slug.json
"""
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R  # noqa: E402

API = "https://commons.wikimedia.org/w/api.php"
_last = [0.0]


def _pace(seconds=1.5):
    wait = _last[0] + seconds - time.time()
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.time()


def _exact(query):
    """If the spec names a file ('Voyager spacecraft', 'MarsSunset.jpg'), fetch it directly."""
    name = query[5:] if query.startswith("File:") else query
    exts = [""] if os.path.splitext(name)[1].lower() in (".jpg", ".jpeg", ".png") else [".jpg", ".png", ".JPG", ".jpeg"]
    for ext in exts:
        _pace(0.7)
        try:
            r = requests.get(API, headers=R.UA, timeout=30, params={
                "action": "query", "titles": "File:" + name + ext, "format": "json"})
            page = next(iter(r.json()["query"]["pages"].values()))
        except Exception:  # noqa: BLE001
            continue
        if "missing" in page or "invalid" in page:
            continue
        img = R._commons_file("File:" + name + ext, name + ext)
        if img is not None:
            return img
    return None


def commons_search(query, limit=10):
    img = _exact(query)
    if img is not None:
        return img
    hits = None
    for attempt in range(5):
        _pace()
        try:
            r = requests.get(API, headers=R.UA, timeout=30, params={
                "action": "query", "list": "search", "srnamespace": 6, "srsearch": query + " filetype:bitmap",
                "srlimit": limit, "format": "json"})
            j = r.json()
            if "query" not in j:
                raise RuntimeError(str(j.get("error", j))[:160])
            hits = [h["title"] for h in j["query"]["search"]]
            break
        except Exception as e:  # noqa: BLE001
            print(f"  ! commons search retry {attempt + 1} for {query!r}: {e}")
            time.sleep(4 * (attempt + 1) ** 2)
    if not hits:
        return None
    for t in hits:
        _pace(0.7)
        img = R._commons_file(t, t)
        if img is not None:
            return img
    return None


R.commons_search = commons_search

if __name__ == "__main__":
    for f in sys.argv[1:]:
        R.render_episode(f)
