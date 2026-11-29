# Index-herstel 29 nov: inkomende links vanaf goed presterende pagina's
# naar pagina's met "Gecrawld, momenteel niet geindexeerd" in GSC.
import re
DATE = '2026-11-29'
N = '/nl/blog/'
B = '/blog/'
LINKS = [
 ('nl/blog/mijn-vader-of-moeder-is-gokverslaafd.html', N + 'mijn-kind-is-gokverslaafd', 'Mijn zoon of dochter is gokverslaafd: wat doe je als ouder', 'Lees ook'),
 ('nl/blog/stoppen-met-gokken.html', N + 'mijn-kind-is-gokverslaafd', 'Mijn zoon of dochter is gokverslaafd: wat doe je als ouder', 'Voor ouders'),
 ('nl/blog/hoe-lang-duurt-herstel-gokverslaving.html', N + 'mijn-kind-is-gokverslaafd', 'Mijn zoon of dochter is gokverslaafd: wat doe je als ouder', 'Voor ouders'),
 ('nl/blog/mijn-partner-is-gokverslaafd-wat-doe-ik.html', N + 'mijn-vriend-is-gokverslaafd', 'Mijn vriend of vriendin is gokverslaafd: wat kun je doen', 'Lees ook'),
 ('nl/blog/gokken-aan-je-familie-vertellen.html', N + 'mijn-vriend-is-gokverslaafd', 'Mijn vriend of vriendin is gokverslaafd: wat kun je doen', 'Voor naasten'),
 ('nl/blog/hoeveel-heb-ik-vergokt.html', N + 'mijn-vriend-is-gokverslaafd', 'Mijn vriend of vriendin is gokverslaafd: wat kun je doen', 'Voor naasten'),
 ('nl/blog/cruks-opzeggen.html', N + 'cruks-omzeilen-wat-nu', 'Cruks of je gokstop omzeild? Lees dit eerst', 'Lees ook'),
 ('nl/blog/goksites-blokkeren.html', N + 'cruks-omzeilen-wat-nu', 'Cruks of je gokstop omzeild? Lees dit eerst', 'Lees ook'),
 ('nl/blog/cruks-opzeggen.html', N + 'zelfuitsluiting-gokken-werkt-het', 'Werkt een gokstop (Cruks) echt? Een eerlijk antwoord', 'Lees ook'),
 ('nl/blog/goksites-blokkeren.html', N + 'zelfuitsluiting-gokken-werkt-het', 'Werkt een gokstop (Cruks) echt? Een eerlijk antwoord', 'Lees ook'),
 ('nl/blog/afkickverschijnselen-gokken.html', N + 'hoe-vul-ik-mijn-tijd-zonder-gokken', 'Hoe vul je je tijd zonder gokken? De avonden en het weekend', 'Lees ook'),
 ('nl/blog/hoe-lang-duurt-herstel-gokverslaving.html', N + 'hoe-vul-ik-mijn-tijd-zonder-gokken', 'Hoe vul je je tijd zonder gokken? De avonden en het weekend', 'Lees ook'),
 ('nl/blog/hoeveel-heb-ik-vergokt.html', N + 'geld-terugvragen-online-casino', 'Geld terugvragen van een online casino: wat kan en wat niet', 'Lees ook'),
 ('nl/blog/hoe-stop-ik-met-gokken-met-schulden.html', N + 'geld-terugvragen-online-casino', 'Geld terugvragen van een online casino: wat kan en wat niet', 'Lees ook'),
 ('blog/how-much-have-i-lost-gambling.html', B + 'snowball-debt-payoff-gambling', 'Snowball or avalanche: which way to pay off gambling debt?', 'Also read'),
 ('blog/paid-off-gambling-debt.html', B + 'snowball-debt-payoff-gambling', 'Snowball or avalanche: which way to pay off gambling debt?', 'Also read'),
 ('blog/gambling-addiction-test.html', B + 'gambling-addiction-symptoms-and-signs', 'Signs of a gambling addiction: symptoms and an honest checklist', 'Also read'),
 ('blog/do-gambling-urges-go-away.html', B + 'gambling-addiction-symptoms-and-signs', 'Signs of a gambling addiction: symptoms and an honest checklist', 'Also read'),
]
for p, href, text, label in LINKS:
    s = open(p, encoding='utf-8').read()
    if 'href="' + href + '"' in s:
        print('bestaat al:', p, '->', href)
        continue
    m = re.search(r'<div class="(cta-block|cta)">', s) or re.search(r'<aside class="author-box">', s)
    if not m:
        print('GEEN plek gevonden:', p)
        continue
    s = s[:m.start()] + f'<p><strong>{label}:</strong> <a href="{href}">{text}</a></p>\n' + s[m.start():]
    s = re.sub(r'"dateModified": ?"[^"]+"', f'"dateModified": "{DATE}"', s)
    open(p, 'w', encoding='utf-8').write(s)
    print('link toegevoegd:', p, '->', href)
