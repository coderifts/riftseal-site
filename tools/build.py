#!/usr/bin/env python3
"""Static generator for riftseal.com. Approved texts live in texts.py; this file renders them.
Layout and stylesheet: the B1 "editorial grid" direction as delivered (styles-ext.css), seal colour tokenised."""
import html, os, re
from texts import PAGES, HOME, NAV, FOOTER, RECEIPT

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..")
os.makedirs(OUT, exist_ok=True)
CSS = open(os.path.join(HERE, "styles-ext.css"), encoding="utf-8").read()


FONTS = ''

EXPLAINER_JS = """<script>
(function () {
  var rows = document.querySelectorAll('.receipt-row');
  var fieldEl = document.getElementById('explainer-field');
  var textEl = document.getElementById('explainer-text');
  var receiptDoc = document.querySelector('.receipt-doc');
  if (!fieldEl || !textEl) return;
  var defaultField = fieldEl.textContent, defaultText = textEl.textContent;
  function showNote(row) { fieldEl.textContent = row.getAttribute('data-field'); textEl.textContent = row.getAttribute('data-note'); }
  function resetNote() {
    var a = document.activeElement;
    if (receiptDoc && receiptDoc.contains(a) && a.classList.contains('receipt-row')) { showNote(a); return; }
    fieldEl.textContent = defaultField; textEl.textContent = defaultText;
  }
  rows.forEach(function (row) {
    row.addEventListener('mouseenter', function () { showNote(row); });
    row.addEventListener('focus', function () { showNote(row); });
    row.addEventListener('blur', resetNote);
  });
  if (receiptDoc) receiptDoc.addEventListener('mouseleave', resetNote);
})();
</script>"""

def nav_html(current):
    items = []
    for label, href in NAV:
        cur = ' aria-current="page"' if href == current else ''
        items.append(f'<li><a href="{href}"{cur}>{html.escape(label)}</a></li>')
    brand_cur = ' aria-current="page"' if current == 'index.html' else ''
    return (f'<header class="top-nav"><div class="container top-nav-inner"><span class="brand-group"><a class="brand" href="index.html"{brand_cur}><img class="brand-mark" src="/favicon.svg" alt="" width="22" height="22">RiftSeal</a>'
            f'<a class="by-parent" href="https://coderifts.com/">by CodeRifts</a></span>'
            f'<nav aria-label="Primary"><ul class="nav-links">{"".join(items)}</ul></nav></div></header>')

def footer_html():
    links = ''.join(f'<li><a href="{h}">{html.escape(l)}</a></li>' for l, h in FOOTER)
    return (f'<footer class="site-footer"><div class="container footer-inner"><ul class="footer-links">{links}</ul>'
            f'<a class="by" href="https://coderifts.com/"><span>RiftSeal by</span><img class="mark" src="/mark-coderifts.svg" alt="" width="20" height="20"><span>CodeRifts. Apache-2.0.</span></a></div></footer>')

SITE = "https://riftseal.com"

def page_url(current):
    return SITE + "/" if current == "index.html" else SITE + "/" + current[:-5]

def head_html(title, desc, current="index.html"):
    full = title if current == "index.html" else f"{title} | RiftSeal"
    url = page_url(current)
    return (f'<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f'<title>{html.escape(full)}</title><meta name="description" content="{html.escape(desc)}">'
            f'<link rel="canonical" href="{url}">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="RiftSeal">'
            f'<meta property="og:title" content="{html.escape(full)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(full)}">'
            f'<meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{SITE}/og.png">'
            f'<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
            f'{FONTS}<style>{CSS}</style>')

def chrome(current, body, title, desc):
    return (f'<!doctype html><html lang="en"><head>{head_html(title, desc, current)}</head><body>'
            f'{nav_html(current)}{body}{footer_html()}{EXPLAINER_JS}</body></html>')

INLINE_CODE = re.compile(r'`([^`]+)`')
LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')

def inline(s):
    s = html.escape(s, quote=False)
    s = INLINE_CODE.sub(r'<code>\1</code>', s)
    s = LINK.sub(r'<a href="\2">\1</a>', s)
    return s

VERDICT_RE = re.compile(r'(SIGNATURE_VALID|exit 0\b|\bPASS\b|^valid$)')

def verdict_mark(s):
    return VERDICT_RE.sub(r'<span class="verdict">\1</span>', s)

def render_prose(text):
    """Marker format: '# ' h1, '## ' h2, '### ' h3, '    ' code lines, '- ' list, '| a | b' table rows, '> ' lead, '~ ' note."""
    out, para, code, lst, tbl = [], [], [], [], []
    def flush_para():
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>'); para.clear()
    def flush_code():
        if code: out.append('<div class="command-block"><code>' + html.escape('\n'.join(code)) + '</code></div>'); code.clear()
    def flush_list():
        if lst: out.append('<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in lst) + '</ul>'); lst.clear()
    def flush_tbl():
        if tbl:
            rows = ''.join('<tr><th scope="row">' + inline(r[0].strip()) + '</th>' + ''.join(f'<td>{verdict_mark(inline(c.strip()))}</td>' for c in r[1:]) + '</tr>' for r in tbl)
            out.append(f'<div class="table-wrap"><table class="kv-table"><tbody>{rows}</tbody></table></div>'); tbl.clear()
    def flush_all(): flush_para(); flush_code(); flush_list(); flush_tbl()
    for raw in text.strip('\n').split('\n'):
        line = raw.rstrip()
        if line.startswith('    '):
            flush_para(); flush_list(); flush_tbl(); code.append(line[4:]); continue
        flush_code()
        if not line.strip():
            flush_all(); continue
        if line.startswith('# '): flush_all(); out.append(f'<h1>{inline(line[2:])}</h1>')
        elif line.startswith('## '): flush_all(); out.append(f'<h2>{inline(line[3:])}</h2>')
        elif line.startswith('### '): flush_all(); out.append(f'<h3>{inline(line[4:])}</h3>')
        elif line.startswith('- '): flush_para(); flush_tbl(); lst.append(line[2:])
        elif line.startswith('| '): flush_para(); flush_list(); tbl.append(line[2:].split(' | '))
        elif line.startswith('> '): flush_all(); out.append(f'<p class="lead">{inline(line[2:])}</p>')
        elif line.startswith('~ '): flush_all(); out.append(f'<p class="note">{inline(line[2:])}</p>')
        else: flush_list(); flush_tbl(); para.append(line.strip())
    flush_all()
    return '\n'.join(out)

def receipt_html(compact=False):
    r = RECEIPT
    rows = ''.join(
        f'<div class="receipt-row" tabindex="0" data-field="{html.escape(k)}" data-note="{html.escape(note)}">'
        f'<span class="receipt-k">{html.escape(k)}</span><span class="receipt-v{" verdict" if k == "verifier" else ""}">{html.escape(v)}</span></div>'
        for k, v, note in r['rows'])
    doc = (f'<section class="receipt-doc" aria-label="Signed merge receipt"><div class="receipt-doc-header"><div>'
           f'<span class="receipt-doc-title">receipt</span><span class="receipt-doc-subtitle">{html.escape(r["sub"])}</span></div>'
           f'<div class="receipt-seal" aria-label="Proves {r["proves"]}"><span class="receipt-seal-top">proves</span><span class="receipt-seal-bottom">{r["proves"]}</span></div></div>'
           f'<div class="receipt-rows">{rows}</div></section>'
           f'<div class="receipt-explainer" aria-live="polite"><p class="receipt-explainer-field" id="explainer-field">Field annotation</p>'
           f'<p class="receipt-explainer-text" id="explainer-text">{html.escape(r["caption"])}</p></div>')
    if compact:
        return f'<div class="receipt-compact-wrap">{doc}</div>'
    return f'<div class="hero-receipt-col">{doc}</div>'

def home_html():
    h = HOME
    facts = ''.join(f'<li>{inline(x)}</li>' for x in h['facts'])
    cta = ''.join(f'<a class="btn{" primary" if i == 0 else ""}" href="{href}">{html.escape(label)}</a>' for i, (label, href) in enumerate(h['cta']))
    steps = ''.join(f'<li class="timeline-item"><h3>{html.escape(t)}</h3><p>{inline(p)}</p></li>' for t, p in h['steps'])
    who = ''.join(f'<article class="audience-entry"><h3><a href="{href}">{html.escape(t)}</a></h3><p>{html.escape(p)}</p></article>' for t, p, href in h['who'])
    honest = ''.join(f'<p>{inline(p)}</p>' for p in h['honest'])
    out_lines = h['check_out']
    return (f'<main><section class="hero"><div class="container grid-12"><div class="hero-copy">'
            f'<h1>{html.escape(h["h1"])}</h1><p class="lead">{inline(h["lead"])}</p><ul class="hero-facts">{facts}</ul>'
            f'<div class="hero-actions">{cta}</div></div>{receipt_html()}</div></section>'
            f'<section class="section"><div class="container"><h2 class="section-heading">{html.escape(h["steps_h"])}</h2><ol class="timeline">{steps}</ol></div></section>'
            f'<section class="section" id="who"><div class="container"><h2 class="section-heading">{html.escape(h["who_h"])}</h2><div class="audience-grid">{who}</div></div></section>'
            f'<section class="section"><div class="container grid-12"><div class="proof-limits-col"><h2 class="section-heading">{html.escape(h["honest_h"])}</h2>{honest}</div>'
            f'<div class="command-col"><h2 class="section-heading">{html.escape(h["check_h"])}</h2>'
            f'<div class="command-block" role="region" aria-label="Verification commands"><code>{html.escape(h["check_cmd"])}</code></div>'
            f'<p class="command-output">{out_lines[0]}</p>' + ''.join(f'<p class="command-meta">{x}</p>' for x in out_lines[1:]) +
            '</div></div></section></main>')

def page_html(p):
    body = render_prose(p['text'])
    if p['file'] == 'check.html':
        body = body.replace('</p>', '</p>' + receipt_html(compact=True), 1)
    nxt = f'<p class="next-step">{inline(p["next"])}</p>' if p.get('next') else ''
    return f'<main class="prose-page"><div class="container grid-12"><article class="prose-col">{body}{nxt}</article></div></main>'

LINK_RE = re.compile(r'href="([a-z][a-z-]*)\.html(#[a-z-]+)?"')

def extless(doc):
    def rep(m):
        name, frag = m.group(1), m.group(2) or ""
        path = "/" if name == "index" else "/" + name
        return f'href="{path}{frag}"'
    return LINK_RE.sub(rep, doc)

def sitemap_xml():
    urls = [page_url("index.html")] + [page_url(p["file"]) for p in PAGES]
    body = "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n"

def main():
    pages = {}
    for p in PAGES:
        pages[p['file']] = chrome(p['file'], page_html(p), p['title'], p['desc'])
    pages['index.html'] = chrome('index.html', home_html(), HOME['title'], HOME['desc'])
    art = pages['index.html']
    body = art.split('<body>', 1)[1].rsplit('</body>', 1)[0]
    head = head_html(HOME['title'], HOME['desc']).replace('<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', '')
    if os.environ.get('RS_ARTIFACT'): pages['artifact-index.html'] = ('<meta name="claude:viewport-fit-sides" content="cover"><meta name="claude:search" content="RiftSeal website preview: a signed receipt for each approved change from a coding agent, verifiable offline. Front page with a real receipt, three steps, who it is for, what it does not prove, and a one-command check; the other pages are linked from the menu.">' + head + body)
    for name, doc in pages.items():
        if name != 'artifact-index.html' and not os.environ.get('RS_ARTIFACT'):
            doc = extless(doc)
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
            f.write(doc)
    if not os.environ.get('RS_ARTIFACT'):
        with open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
            f.write(sitemap_xml())
        with open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8') as f:
            f.write("User-agent: *\nAllow: /\nSitemap: https://riftseal.com/sitemap.xml\n")
    print(f"wrote {len(pages)} pages to {OUT}")

if __name__ == '__main__':
    main()

