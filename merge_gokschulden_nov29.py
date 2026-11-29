# Samenvoegen NL schuldcluster (29 nov 2026, tekst akkoord founder).
# gokschuld-aflossen gaat op in hoe-stop-ik-met-gokken-met-schulden; 301, links, hreflang, sitemap, index.
import re, json, os, glob, html as H

DATE = '2026-11-29'
SRC = 'content/tekst-gokschulden-samengevoegd-nov29.md'
P = 'nl/blog/hoe-stop-ik-met-gokken-met-schulden.html'
OLD = 'nl/blog/gokschuld-aflossen.html'
NEWURL = 'https://afterbetting.com/nl/blog/hoe-stop-ik-met-gokken-met-schulden'
OLDPATH = '/nl/blog/gokschuld-aflossen'
ENURL = 'https://afterbetting.com/blog/rebuild-finances-after-gambling'
TITLE = 'Gokschulden oplossen en aflossen: zo stop je met gokken'
DESC = 'Gokschulden en je wilt stoppen met gokken? Hoe je de kraan dichtzet, een aflosplan maakt en gratis hulp vindt. Van iemand die 40.000 euro afloste.'
H1 = 'Gokschulden oplossen: hoe stop je met gokken als je schulden hebt?'
LEAD = 'Over de gedachte dat je het nog één keer kunt terugwinnen. En over hoe je stopt en aflost terwijl de schuld er nog is.'
assert len(TITLE) <= 60 and len(DESC) <= 155

# 1. Markdown naar HTML
md = open(SRC, encoding='utf-8').read().split('\n---\n', 1)[1]
parts = md.strip().split('\n\n')
assert parts[0].startswith('# ') and parts[1].startswith('Over de gedachte')
md = '\n\n'.join(parts[2:])  # H1 en lead staan in de hero
def inline(t):
    t = H.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', t)
out, ul, faq, q = [], False, [], None
for line in md.strip().split('\n'):
    if line.startswith('- '):
        if not ul: out.append('<ul>'); ul = True
        out.append(f'<li>{inline(line[2:])}</li>'); continue
    if ul: out.append('</ul>'); ul = False
    if not line.strip(): continue
    if line.startswith('### '):
        q = line[4:].strip(); out.append(f'<h3>{inline(q)}</h3>')
    elif line.startswith('## '):
        out.append(f'<h2>{inline(line[3:])}</h2>')
    else:
        out.append(f'<p>{inline(line)}</p>')
        if q and '<h2>Veelgestelde vragen</h2>' in out:
            faq.append((q, re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', line))); q = None
if ul: out.append('</ul>')
body = '\n'.join(out)
assert '—' not in body and '–' not in body

# 2. Pagina bijwerken: artikel, mid-cta, hero, head, FAQ-schema, hreflang, gerelateerd
s = open(P, encoding='utf-8').read()
a = s.index('<article class="body">') + len('<article class="body">'); b = s.index('<div class="cta-block">', a)
old_art = s[a:b]
mid = re.search(r'<div class="mid-cta">.*?</a></div>', old_art, re.S).group(0)
h2s = [m.start() for m in re.finditer('<h2>', body)]
body = body[:h2s[2]] + mid + '\n' + body[h2s[2]:]
s = s[:a] + '\n' + body + '\n' + s[b:]
s = re.sub(r'<h1>[^<]*</h1>', f'<h1>{H1}</h1>', s, count=1)
s = re.sub(r'(<h1>.*?</h1>\n<p[^>]*>)[^<]*(</p>)', lambda m: m.group(1) + LEAD + m.group(2), s, count=1, flags=re.S)
s = re.sub(r'bijgewerkt [0-9]+ [a-z]+ 2026 &middot; \d+ min lezen', 'bijgewerkt 29 november 2026 &middot; 9 min lezen', s)
s = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', s)
s = re.sub(r'(property="og:title" content=")[^"]*', r'\g<1>' + TITLE, s)
s = re.sub(r'(name="twitter:title" content=")[^"]*', r'\g<1>' + TITLE, s)
for k in ['name="description" content="', 'property="og:description" content="', 'name="twitter:description" content="']:
    s = re.sub('(' + re.escape(k) + ')[^"]*', lambda m: m.group(1) + DESC, s)
s = re.sub(r'"headline": ?"[^"]*"', f'"headline": "{H1}"', s)
s = re.sub(r'"description": ?"[^"]*"', f'"description": "{DESC}"', s, count=1)
s = re.sub(r'"dateModified": ?"[^"]+"', f'"dateModified": "{DATE}"', s)
fq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": x, "acceptedAnswer": {"@type": "Answer", "text": y}} for x, y in faq]}, ensure_ascii=False)
s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
           lambda m: f'<script type="application/ld+json">{fq}</script>', s, count=1, flags=re.S)
s = s.replace(f'<link rel="alternate" hreflang="x-default" href="{NEWURL}"/>',
              f'<link rel="alternate" hreflang="en" href="{ENURL}"/>\n<link rel="alternate" hreflang="x-default" href="{ENURL}"/>')
s = s.replace('<a href="/nl/blog/gokschuld-aflossen" class="rel-card"><div class="t">Geld</div><h4>Gokschuld aflossen</h4></a>',
              '<a href="/nl/blog/van-gokschuld-naar-nul" class="rel-card"><div class="t">Geld</div><h4>Van 40k gokschuld naar nul</h4></a>')
assert OLDPATH + '"' not in s, 'nog een link naar de oude pagina'
open(P, 'w', encoding='utf-8').write(s)
print('pagina:', len(re.sub(r'<[^>]+>', ' ', body).split()), 'woorden,', len(faq), 'FAQ')

# 3. EN-paar wijst naar de nieuwe NL-pagina
e = 'blog/rebuild-finances-after-gambling.html'
t = open(e, encoding='utf-8').read().replace('https://afterbetting.com' + OLDPATH, NEWURL)
open(e, 'w', encoding='utf-8').write(t)

# 4. Alle links op de site omzetten (html en content), oude pagina weg
n = 0
for f in glob.glob('**/*.html', recursive=True) + glob.glob('content/*.md'):
    if f == OLD: continue
    t = open(f, encoding='utf-8').read(); o = t
    t = t.replace('https://afterbetting.com' + OLDPATH, NEWURL).replace('"' + OLDPATH + '"', '"/nl/blog/hoe-stop-ik-met-gokken-met-schulden"').replace('(' + OLDPATH + ')', '(/nl/blog/hoe-stop-ik-met-gokken-met-schulden)')
    if f == 'nl/blog/index.html':
        t = re.sub(r'<a href="/nl/blog/hoe-stop-ik-met-gokken-met-schulden" class="blog-card">\s*<div class="cat">Geld &amp; schulden</div>\s*<h2>Gokschuld aflossen[\s\S]*?</a>\n?', '', t, count=1)
    if t != o:
        open(f, 'w', encoding='utf-8').write(t); n += 1
print('bestanden met omgezette links:', n)
os.remove(OLD)

# 5. 301 in vercel.json
vt = open('vercel.json', encoding='utf-8').read()
if '"source": "' + OLDPATH + '"' not in vt:
    i = vt.index('{\n      "source": "/nl/blog/gokverslaving-herkennen"')
    vt = vt[:i] + '{\n      "source": "' + OLDPATH + '",\n      "destination": "/nl/blog/hoe-stop-ik-met-gokken-met-schulden",\n      "permanent": true\n    },\n    ' + vt[i:]
    json.loads(vt); open('vercel.json', 'w', encoding='utf-8').write(vt)

# 6. Sitemap: oude URL weg, alternates bijwerken
sm = open('sitemap.xml', encoding='utf-8').read()
sm = re.sub(r'\s*<url>\s*<loc>https://afterbetting.com' + OLDPATH + r'</loc>[\s\S]*?</url>', '', sm, count=1)
sm = sm.replace('href="https://afterbetting.com' + OLDPATH + '"', f'href="{NEWURL}"')
sm = sm.replace(f'<xhtml:link rel="alternate" hreflang="x-default" href="{NEWURL}"/>',
                f'<xhtml:link rel="alternate" hreflang="en" href="{ENURL}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="{ENURL}"/>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print('klaar')
