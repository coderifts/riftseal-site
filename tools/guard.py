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
    for href in re.findall(r'(?:href|src)="([^"#]+)"', s):
        if href.startswith(("http://", "https://", "mailto:")): continue
        if not os.path.exists(os.path.join(ROOT, href.lstrip("/"))): bad(f"{f}: broken link {href}")
    if f in ("index.html", "check.html") and JTI not in s: bad(f"{f}: receipt id missing")
    if f in ("check.html", "keys.html") and PIN_SHA not in s: bad(f"{f}: pin sha missing")
    if "artifact" in f: bad(f"{f}: preview file committed")
tmp = tempfile.mkdtemp()
try:
    shutil.copytree(os.path.join(ROOT, "tools"), os.path.join(tmp, "tools"))
    subprocess.run([sys.executable, os.path.join(tmp, "tools", "build.py")], check=True, capture_output=True)
    for f in pages:
        if f == "404.html": continue
        if not filecmp.cmp(os.path.join(tmp, f), os.path.join(ROOT, f), shallow=False): bad(f"{f}: differs from generator output")
finally:
    shutil.rmtree(tmp)
print("guards:", "FAIL" if fail else "PASS", f"({len(pages)} pages)")
sys.exit(1 if fail else 0)

