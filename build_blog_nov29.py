# Bouwt de EN-pagina van 29 nov 2026: turn-off-gambling-block (tekst akkoord founder).
# Hergebruikt de helpers uit build_blog_nov21.py (page, en_only, h1). Daarna blogindex, sitemap, inkomende links.
import re
_src = open('build_blog_nov21.py', encoding='utf-8').read()
exec(_src[:_src.index('PAGES = [')])
exec(open('blog_tekst_nov29_block.py', encoding='utf-8').read())
DATE, EN_DATE = '2026-11-29', '29 November 2026'

SLUG = 'turn-off-gambling-block'
TITLE = 'Want to turn off your gambling block? Read this first'
DESC = 'Thinking of turning off your Monzo, Starling or Revolut gambling block? How the cooldown works, why it is there, and what to do with those 48 hours.'
assert len(TITLE) <= 60 and len(DESC) <= 155
CTA = ('The block buys you time. Use it.', 'Afterbetting gives you a day counter, Help now for the moment the urge hits, and your money in view. Free, no card needed.')
page('en', SLUG, en_only(SLUG), TITLE, DESC, 'Want to turn off your gambling block? Read this first', 'Turn off gambling block', 'Blocking',
     BLOCKOFF_LEAD, BLOCKOFF_ANSWER, BLOCKOFF, 'You set this block up on a clearer day. Give it the 48 hours.', BLOCKOFF_FAQ, BLOCKOFF_SRC, CTA,
     [('cancel-gamstop-early', 'Self-exclusion'), ('casino-not-on-gamstop', 'Crisis'), ('block-gambling-sites-and-payments', 'Blocking'), ('do-gambling-urges-go-away', 'Urges')])

# Blogindex
s = open('blog/index.html', encoding='utf-8').read()
if f'{B}{SLUG}"' not in s:
    card = (f'<a href="{B}{SLUG}" class="card"><div class="card-body"><div class="t">Blocking</div><h2>{h1(f"blog/{SLUG}.html")}</h2>'
            f'<p>Monzo, Starling, Revolut: how the cooldown works and what to do with those 48 hours.</p><div class="rm">Read article &rarr;</div></div></a>')
    s = s.replace('<div class="grid">\n', '<div class="grid">\n' + card, 1)
    open('blog/index.html', 'w', encoding='utf-8').write(s)

# Sitemap
s = open('sitemap.xml', encoding='utf-8').read()
url = B + SLUG
if f'<loc>{url}</loc>' not in s:
    alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>' for l, h in re.findall(r'hreflang="([^"]+)" href="([^"]+)"', en_only(SLUG)))
    s = s.replace('\n</urlset>', f'\n  <url>\n    <loc>{url}</loc>\n    <lastmod>{DATE}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>{alts}\n  </url>\n</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write(s)

# Inkomende links vanaf pagina's die op deze zoekvragen al vertoond worden of erbij horen
T = 'Want to turn off your gambling block? Read this first'
LINKS = [
 ('blog/block-gambling-sites-and-payments.html', B + SLUG, T, 'Thinking of turning it off'),
 ('blog/cancel-gamstop-early.html', B + SLUG, T, 'Also read'),
 ('blog/casino-not-on-gamstop.html', B + SLUG, T, 'Also read'),
 ('blog/do-gambling-urges-go-away.html', B + SLUG, T, 'Also read'),
 ('blog/does-self-exclusion-work-gambling.html', B + SLUG, T, 'Also read'),
]
for p, href, text, label in LINKS:
    s = open(p, encoding='utf-8').read()
    if href.split('/')[-1] + '"' in s: continue
    m = re.search(r'<div class="(cta-block|cta)">', s) or re.search(r'<aside class="author-box">', s)
    s = s[:m.start()] + f'<p><strong>{label}:</strong> <a href="{href}">{text}</a></p>\n' + s[m.start():]
    s = re.sub(r'"dateModified": ?"[^"]+"', f'"dateModified": "{DATE}"', s)
    open(p, 'w', encoding='utf-8').write(s)
    print('link toegevoegd:', p)
