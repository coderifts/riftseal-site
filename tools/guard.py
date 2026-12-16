#!/usr/bin/env python3
"""Site guards: relative links resolve, banned words absent, receipt id and pin digest consistent, generator output matches the committed pages."""
import os, re, sys, subprocess, filecmp, tempfile, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANNED = ["PQC-ready", "quantum-safe", "compliant", "compliance-ready", "audit-ready", "tamper-proof", "immutable", "trustless", "zero-trust", "enterprise-grade", "guarantee", "—", "“", "”", "’", "receipt.example"]
ALLOWED_PHRASES = ["not as a guarantee", "rather than guaranteeing"]
JTI = "0c939fc9b7b24b11ce36f0516c3f0e35"
PIN_SHA = "91484ce4325eb6aae5567935ca23f8d2830d723355c6dd8ca62910aeec57377b"
pages = sorted(f for f in os.listdir(ROOT) if f.endswith(".html"))
fail = 0
def bad(msg):
    global fail; fail += 1; print("FAIL", msg)
for f in pages:
    s = open(os.path.join(ROOT, f), encoding="utf-8").read()
    for w in BANNED:
        hits = [m.start() for m in re.finditer(re.escape(w), s, flags=re.I)]
        for h in hits:
            ctx = s[max(0, h-40):h+40]
            if any(a in ctx for a in ALLOWED_PHRASES): continue
            bad(f"{f}: banned word {w!r} near {ctx!r}")
    for href in re.findall(r'(?:href|src)="([^"]+)"', s):
        href = href.split("#")[0]
        if not href or href.startswith(("http://", "https://", "mailto:")): continue
        rel = href.lstrip("/")
        if rel == "": rel = "index.html"
        if "." not in os.path.basename(rel): rel += ".html"
        if not os.path.exists(os.path.join(ROOT, rel)): bad(f"{f}: broken link {href}")
    if f in ("index.html", "check.html") and JTI not in s: bad(f"{f}: receipt id missing")
    if f in ("check.html", "keys.html") and PIN_SHA not in s: bad(f"{f}: pin sha missing")
    if "artifact" in f: bad(f"{f}: preview file committed")

import hashlib, base64
def _h(x): return "sha256-" + base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()
hdr = open(os.path.join(ROOT, "_headers"), encoding="utf-8").read()
for f in pages:
    d = open(os.path.join(ROOT, f), encoding="utf-8").read()
    for tag in ("style", "script"):
        for m in re.finditer(rf"<{tag}>(.*?)</{tag}>", d, re.S):
            if f"'{_h(m.group(1))}'" not in hdr: bad(f"{f}: inline {tag} hash missing from _headers CSP")
tmp = tempfile.mkdtemp()
try:
    shutil.copytree(os.path.join(ROOT, "tools"), os.path.join(tmp, "tools"))
    subprocess.run([sys.executable, os.path.join(tmp, "tools", "build.py")], check=True, capture_output=True)
    for f in [p for p in pages if p != "404.html"] + ["sitemap.xml", "robots.txt"]:
        if not filecmp.cmp(os.path.join(tmp, f), os.path.join(ROOT, f), shallow=False): bad(f"{f}: differs from generator output")
    for url in set(re.findall(r'url\((/fonts/[^)]+)\)', open(os.path.join(ROOT, "tools", "styles-ext.css")).read())):
        if not os.path.exists(os.path.join(ROOT, url.lstrip("/"))): bad(f"styles: missing font file {url}")
    for must in ("og.png", "favicon.svg", "favicon-32.png", "apple-touch-icon.png", "mark-coderifts.svg"):
        if not os.path.exists(os.path.join(ROOT, must)): bad(f"missing asset {must}")
    for f in pages:
        if "fonts.googleapis.com" in open(os.path.join(ROOT, f), encoding="utf-8").read(): bad(f"{f}: external font host")
finally:
    shutil.rmtree(tmp)
print("guards:", "FAIL" if fail else "PASS", f"({len(pages)} pages)")
sys.exit(1 if fail else 0)

