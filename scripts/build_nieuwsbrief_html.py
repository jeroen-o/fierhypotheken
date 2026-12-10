#!/usr/bin/env python3
"""Maakt de downloadbare, zelfstandige HTML-versie van de nieuwsbrief.

Alle afbeeldingen uit nieuwsbrief/img/ worden als data-URI in het bestand gezet, zodat het
los van de site werkt (e-mail bijlage, lokaal openen). Opnieuw draaien na elke wijziging aan
nieuwsbrief/asn-kantoren-terugblik-2026.html:

    python3 scripts/build_nieuwsbrief_html.py
"""
import base64, mimetypes, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent / 'nieuwsbrief'
src = root / 'asn-kantoren-terugblik-2026.html'
out = root / 'Nieuwsbrief-ASN-kantoren-december-2026.html'

html = src.read_text(encoding='utf-8')
missing = []

def inline(m):
    rel = m.group(2)
    f = root / rel
    if not f.is_file():
        missing.append(rel)
        return m.group(0)
    mime = mimetypes.guess_type(f.name)[0] or 'image/png'
    return f'{m.group(1)}data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"'

html = re.sub(r'(src=")(img/[^"]+)"', inline, html)
if missing:
    sys.exit('Afbeeldingen ontbreken: ' + ', '.join(missing))
if re.search(r'src="img/', html):
    sys.exit('Er staan nog relatieve afbeeldingen in het bestand')
out.write_text(html, encoding='utf-8')
print(f'{out.name}: {out.stat().st_size // 1024} kB, alle afbeeldingen ingesloten')
