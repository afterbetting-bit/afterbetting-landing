# EN schuldpagina uitgebouwd (29 nov 2026): rebuild-finances-after-gambling wordt /blog/gambling-debt (301).
# Taalpaar met /nl/blog/hoe-stop-ik-met-gokken-met-schulden. Links, index, homepage, sitemap mee.
import re, os, glob
_src = open('build_blog_nov21.py', encoding='utf-8').read()
exec(_src[:_src.index('PAGES = [')])
exec(open('blog_tekst_nov29_debt.py', encoding='utf-8').read())
DATE, EN_DATE = '2026-11-29', '29 November 2026'
SLUG, OLD = 'gambling-debt', 'rebuild-finances-after-gambling'
NL = 'hoe-stop-ik-met-gokken-met-schulden'
TITLE = 'Gambling Debt: How to Get Out of It, Step by Step'
DESC = 'Gambling debt and want out? How to stop the leak, list every debt, get free help in the UK and US, and pay it off. From someone who cleared €40,000.'
H1T = 'Gambling debt: how to get out of it, step by step'
assert len(TITLE) <= 60 and len(DESC) <= 155
CTA = ('Your debts, going down', 'In Afterbetting your debts sit next to your days free, and you see the total drop month by month. Free to start, no card needed.')
page('en', SLUG, pair_href(NL, SLUG), TITLE, DESC, H1T, 'Gambling debt', 'Money',
     DEBT_LEAD, DEBT_ANSWER, DEBT, 'If I win it back, I will gamble it again. The urge passes. The debt goes down.', DEBT_FAQ, DEBT_SRC, CTA,
     [('paid-off-gambling-debt', 'Money'), ('snowball-debt-payoff-gambling', 'Money'), ('will-gambling-affect-my-mortgage', 'Money'), ('chasing-losses-gambling', 'Money')])
# oorspronkelijke publicatiedatum behouden
s = open(f'blog/{SLUG}.html', encoding='utf-8').read()
s = s.replace(f'"datePublished": "{DATE}"', '"datePublished": "2026-04-06"', 1)
open(f'blog/{SLUG}.html', 'w', encoding='utf-8').write(s)
os.remove(f'blog/{OLD}.html')

# Links op de hele site omzetten
n = 0
for f in glob.glob('**/*.html', recursive=True) + glob.glob('content/*.md'):
    t = open(f, encoding='utf-8').read(); o = t
    t = t.replace(B + OLD, B + SLUG).replace('/blog/' + OLD + '"', '/blog/' + SLUG + '"').replace('/blog/' + OLD + ')', '/blog/' + SLUG + ')')
    if t != o: open(f, 'w', encoding='utf-8').write(t); n += 1
print('bestanden met omgezette links:', n)

# Blogindex en homepage-kaart
s = open('blog/index.html', encoding='utf-8').read()
s = s.replace('<div class="t">Finances</div><h2>How to rebuild your finances after gambling addiction</h2><p>A practical guide to clearing debt, rebuilding savings, and taking financial control back after gambling.</p>',
              f'<div class="t">Money</div><h2>{H1T}</h2><p>Stop the leak, list every debt, get free help in the UK and US, and pay it off. From someone who cleared €40,000.</p>')
open('blog/index.html', 'w', encoding='utf-8').write(s)
s = open('index.html', encoding='utf-8').read()
s = s.replace('<div class="f-title">Rebuild your finances</div><p class="f-desc">A practical path from financial damage to stability.</p>',
              '<div class="f-title">Get out of gambling debt</div><p class="f-desc">Step by step, from the shapeless dread to the last payment.</p>')
open('index.html', 'w', encoding='utf-8').write(s)

# 301
vt = open('vercel.json', encoding='utf-8').read()
if f'"source": "/blog/{OLD}"' not in vt:
    i = vt.index('{\n      "source": "/nl/blog/gokschuld-aflossen"')
    vt = vt[:i] + '{\n      "source": "/blog/' + OLD + '",\n      "destination": "/blog/' + SLUG + '",\n      "permanent": true\n    },\n    ' + vt[i:]
    import json; json.loads(vt); open('vercel.json', 'w', encoding='utf-8').write(vt)

# Sitemap: oude url weg, nieuwe erbij (alternates via pair_href)
sm = open('sitemap.xml', encoding='utf-8').read()
sm = re.sub(r'\s*<url>\s*<loc>' + re.escape(B + OLD) + r'</loc>[\s\S]*?</url>', '', sm).replace(B + OLD, B + SLUG)
alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{h}"/>' for l, h in re.findall(r'hreflang="([^"]+)" href="([^"]+)"', pair_href(NL, SLUG)))
sm = sm.replace('\n</urlset>', f'\n  <url>\n    <loc>{B}{SLUG}</loc>\n    <lastmod>{DATE}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>{alts}\n  </url>\n</urlset>')
sm = sm.replace(f'hreflang="x-default" href="{B}{SLUG}"/>', f'hreflang="x-default" href="{B}{SLUG}"/>')
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
assert sm.count(f'<loc>{B}{SLUG}</loc>') == 1 and OLD not in sm
print('klaar')
