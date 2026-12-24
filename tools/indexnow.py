#!/usr/bin/env python3
"""Avisa a Bing, Yandex, Seznam, Naver… (protocolo IndexNow) de las URL del sitemap.
Google no usa IndexNow: para Google, envía el sitemap en Search Console.
Uso (después de que Cloudflare haya publicado): python3 tools/indexnow.py"""
import json, pathlib, re, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
base = json.loads((ROOT / "site.json").read_text())["base_url"].rstrip("/")
key = next(f.stem for f in (ROOT / "static").glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", f.stem))
urls = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "dist" / "sitemap.xml").read_text())
body = json.dumps({"host": base.split("//")[1], "key": key, "keyLocation": f"{base}/{key}.txt",
                   "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow:", r.status, len(urls), "URL enviadas")
except urllib.error.HTTPError as e:
    print("IndexNow error:", e.code, e.read()[:300])
