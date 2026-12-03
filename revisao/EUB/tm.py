"""Leitor da página 'gesamtspielplan' do transfermarkt (todos os jogos da temporada)."""
import re, html, unicodedata


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = s.replace('ı', 'i')
    return re.sub(r'[^a-z0-9]', '', s)


def jogos(texto):
    out = []
    md = None
    data = None
    for bloco in re.split(r'<div class="content-box-headline">', texto)[1:]:
        m = re.match(r'\s*([^<]+)</div>', bloco)
        md = m.group(1).strip() if m else None
        for tr in re.findall(r'<tr>(.*?)</tr>', bloco, flags=re.S):
            dm = re.search(r'class="hide-for-small">\s*\w*\s*<a href="[^"]*datum/(\d{4}-\d{2}-\d{2})"', tr)
            if dm:
                data = dm.group(1)
            times = re.findall(r'hauptlink">(?:<span class="tabellenplatz">[^<]*</span>(?:&nbsp;)*)?<a title="([^"]*)" href="/([^/]+)/spielplan/verein/(\d+)', tr)
            res = re.search(r'class="ergebnis-link"[^>]*id="(\d+)"[^>]*>([^<]+)</a>', tr)
            if len(times) == 2 and res:
                r = res.group(2).strip()
                mm = re.match(r'(\d+):(\d+)', r)
                out.append({'rodada': md, 'data': data, 'm': html.unescape(times[0][0]), 'v': html.unescape(times[1][0]),
                            'mid': times[0][2], 'vid': times[1][2],
                            'gm': int(mm.group(1)) if mm else None, 'gv': int(mm.group(2)) if mm else None,
                            'res': r, 'id': res.group(1)})
    return out
