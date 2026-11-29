import re, glob
DATE='2026-11-29'
CH = {
 'blog/casino-not-on-gamstop.html': {
   'title': ('Found a casino not on GamStop? Read this first', 'Casinos and betting sites not on GamStop: read this first'),
   'h1': ('Found a casino not on GamStop? Read this first', 'Casinos and betting sites not on GamStop: read this first'),
   'desc': ('Found a casino not on GamStop and already played? What that means, why one lock was not enough, and what to do tonight and tomorrow.',
            'Looking for casinos or betting sites not on GamStop? What they really are, why one lock was not enough, and what to do tonight. From an ex-gambler.')},
 'blog/cancel-gamstop-early.html': {
   'title': ('Can you cancel GamStop early? Read this first', 'Can you cancel or remove GamStop early? Read this first'),
   'h1': ('Can you cancel GamStop early? Read this first', 'Can you cancel or remove GamStop early? Read this first'),
   'desc': ('Can you cancel GamStop early? The real rules, what happens when your exclusion ends, and what to do if the urge to gamble is strong right now.',
            'Can you cancel or remove GamStop early? The real rules, what happens when it ends, and what to do if the urge to gamble is strong right now.')},
 'blog/how-to-stop-gambling.html': {
   'title': ('How to Stop Gambling: An Honest Guide From an Ex-Gambler', 'How to Stop Gambling and Quit for Good: An Honest Guide'),
   'h1': None,
   'desc': ('How to stop gambling when willpower is not enough. What works, why you keep going back and how to start today. From someone who gambled for 8 years.',
            'How to stop gambling and quit for good when willpower is not enough. What works, why you keep going back, and how to start today. From an ex-gambler.')},
}
for p, c in CH.items():
    s = open(p, encoding='utf-8').read()
    old, new = c['title']
    n = s.count(old); s = s.replace(old, new); print(p, 'title-vervangingen:', n)
    if c['h1'] and c['h1'][0] != old:
        s = s.replace(c['h1'][0], c['h1'][1])
    if c['h1']:
        s = re.sub(r'"headline": ?"[^"]*"', f'"headline": "{c["h1"][1]}"', s)
    od, nd = c['desc']; k = s.count(od); s = s.replace(od, nd); print('  desc-vervangingen:', k, 'lengte', len(nd), 'titel', len(new))
    s = re.sub(r'"dateModified": ?"[^"]+"', f'"dateModified": "{DATE}"', s)
    open(p, 'w', encoding='utf-8').write(s)
# blogindex en andere pagina's: oude titels als linktekst bijwerken
for p in glob.glob('blog/index.html') + glob.glob('index.html'):
    s = open(p, encoding='utf-8').read(); o = s
    for c in CH.values():
        s = s.replace(c['title'][0], c['title'][1]).replace(c['desc'][0], c['desc'][1])
    if s != o: open(p, 'w', encoding='utf-8').write(s); print('bijgewerkt:', p)
