# Sichtbaren Text aller Seiten als eine Datei pro Seite extrahieren (ohne Kopf, Fuß, Skripte)
import os, re, html, sys
D = '/home/user/muster/dist'; O = '/tmp/texte'; os.makedirs(O, exist_ok=True)
for root, _, files in os.walk(D):
    for f in files:
        if not f.endswith('.html'): continue
        s = open(os.path.join(root, f), encoding='utf-8').read()
        m = re.search(r'<main[^>]*>(.*)</main>', s, re.S); s = m.group(1) if m else s
        s = re.sub(r'<(script|style|svg|noscript)[^>]*>.*?</\1>', ' ', s, flags=re.S)
        s = re.sub(r'</(p|li|h[1-6]|dt|dd|summary|td|th|figcaption|blockquote|div|label|legend|caption|span class="choice-title")>', '\n', s)
        s = re.sub(r'<br\s*/?>', '\n', s)
        s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
        lines = [re.sub(r'[ \t]+', ' ', l).strip() for l in s.split('\n')]
        name = os.path.relpath(os.path.join(root, f), D).replace('/index.html', '').replace('/', '_').replace('index.html', 'start')
        open(os.path.join(O, name + '.txt'), 'w').write('\n'.join(l for l in lines if l) + '\n')
