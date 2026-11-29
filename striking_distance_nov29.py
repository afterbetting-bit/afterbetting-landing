# Striking distance 29 nov: titels en een kleine aanvulling op pagina's op positie 8-35 (GSC 28d).
import re
DATE = '2026-11-29'
def edit(p, pairs, extra=None):
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old); assert n >= 1, (p, old); s = s.replace(old, new)
    if extra:
        anchor, add = extra; assert s.count(anchor) == 1, (p, anchor); s = s.replace(anchor, add + anchor)
    s = re.sub(r'"dateModified": ?"[^"]+"', f'"dateModified": "{DATE}"', s)
    open(p, 'w', encoding='utf-8').write(s); print('bijgewerkt:', p)

# 1. Vertellen aan familie: query "dads reaction if I tell him I have a gambling addiction" (pos 7,6)
edit('blog/how-to-tell-family-about-gambling-problem.html',
     [('How to Tell Your Family About Your Gambling Problem', 'How to Tell Your Family or Parents About a Gambling Problem')],
     ('<p>If they do not take it well, that does not mean you were wrong to tell them.',
      '<p><strong>Worried how your dad will react?</strong> Many dads go quiet first, or go straight to the money: how much, since when, who else knows. That is not the same as rejecting you. It is often how fear looks in someone who wants to fix things. Answer the questions you can, say you do not have every answer yet, and agree to talk again in a day or two. You do not have to finish it in one evening.</p>\n'))
# 2. Chasing losses: ook poker (pos 24)
edit('blog/chasing-losses-gambling.html',
     [('<title>Chasing losses in gambling: why it never works', '<title>Chasing losses in gambling and poker: why it never works')])
# 3. Afkicken (NL): "afkicken gokken" pos 34, 70 vertoningen
edit('nl/blog/afkickverschijnselen-gokken.html',
     [('<title>Afkickverschijnselen bij gokken: zo verloopt het afkicken', '<title>Afkicken van gokken: afkickverschijnselen en wat helpt')])
