# -*- coding: utf-8 -*-
"""RC6/AS12: D-251 (uzb-1). Confere a hora do pacote do commit contra o calendário do transfermarkt
(data/cache/tm-uzb-1/<ano-1>.html, lido aqui com um leitor próprio, pelo texto) e contra o site da liga
(data/coleta/uzb-1/pfl/<ano>.json, inicio_utc). Todos os jogos de 2018 a 2026.
Uso: python -I -X utf8 revisao/RC6/AS12/d251_hora.py <commit>   Só leitura."""
import csv, html, io, json, re, subprocess, sys, random
import datetime as dt
from collections import Counter, defaultdict
from zoneinfo import ZoneInfo

com = sys.argv[1]
CET = ZoneInfo("Europe/Berlin")
UZT = dt.timezone(dt.timedelta(hours=5))
P = list(csv.DictReader(io.StringIO(subprocess.run(
    ["git", "show", f"{com}:data/coleta/uzb-1/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8-sig"))))


def nz(s):
    s = html.unescape(s).lower()
    for a in ("fk ", "fc ", "pfk ", "'", "ʻ", "’", "‘"):
        s = s.replace(a, "")
    return re.sub(r"[^a-z]", "", s)


def tm(ano):
    """leitor próprio: percorre as <tr> com o link do jogo; data = último 'datum/AAAA-MM-DD'; hora = último 'h:mm AM/PM'
    no mesmo dia (zera quando muda o dia)."""
    try:
        s = open(f"data/cache/tm-uzb-1/{ano - 1}.html", encoding="utf-8", errors="replace").read()
    except FileNotFoundError:
        return []
    out, data, hora = [], None, None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
        md = re.search(r"/datum/(\d{4}-\d\d-\d\d)", tr)
        if md and md.group(1) != data:
            data, hora = md.group(1), None
        mh = re.search(r">\s*(\d{1,2}):(\d\d)\s*(AM|PM)\s*<", tr)
        if mh:
            hora = (int(mh.group(1)) % 12 + (12 if mh.group(3) == "PM" else 0), int(mh.group(2)))
        mr = re.search(r'class="ergebnis-link"[^>]*>\s*(\d+):(\d+)\s*<', tr)
        nomes = re.findall(r'<a[^>]*title="([^"]+)"[^>]*href="/[^"]*/(?:spielplan|startseite)/verein/', tr)
        if not mr or len(nomes) < 2 or not data:
            continue
        loc = None
        if hora:
            d = dt.date.fromisoformat(data)
            loc = dt.datetime(d.year, d.month, d.day, *hora, tzinfo=CET).astimezone(UZT)
        out.append(dict(data=data, loc=loc, m=nz(nomes[0]), v=nz(nomes[-1]), gm=mr.group(1), gv=mr.group(2)))
    return out


def pfl(ano):
    try:
        d = json.load(open(f"data/coleta/uzb-1/pfl/{ano}.json", encoding="utf-8"))
    except FileNotFoundError:
        return []
    out = []
    for e in d:
        if e.get("inicio_utc"):
            u = dt.datetime.fromisoformat(e["inicio_utc"].replace("Z", "+00:00")).astimezone(UZT)
            out.append(dict(data=u.date().isoformat(), loc=u, m=nz(e["m"]), v=nz(e["v"]), gm=str(e["gm"]), gv=str(e["gv"])))
    return out


def par(j, lista):
    """mesmo dia (local) e placar; desempate pelos 4 primeiros caracteres dos nomes."""
    c = [t for t in lista if t["data"] == j["data"] and (t["gm"], t["gv"]) == (j["gols_mandante"], j["gols_visitante"])]
    if len(c) > 1:
        c = [t for t in c if t["m"][:4] == nz(j["mandante"])[:4] or t["v"][:4] == nz(j["visitante"])[:4]] or c
    return c[0] if len(c) == 1 else None


res = Counter(); ex = defaultdict(list)
for ano in range(2018, 2027):
    T, F = tm(ano), pfl(ano)
    jj = [p for p in P if p["temporada"] == str(ano)]
    for j in jj:
        t, f = par(j, T), par(j, F)
        th = t["loc"].strftime("%H:%M") if t and t["loc"] else None
        fh = f["loc"].strftime("%H:%M") if f else None
        obs = j["observacao"]
        if j["hora"]:
            k = "com hora: tm igual" if th == j["hora"] else ("com hora: tm diferente" if th else "com hora: sem tm")
            if fh != j["hora"]:
                k += " / site diferente"
        else:
            if "discordam" in obs:
                m = re.search(r"site (\d\d:\d\d), transfermarkt ([^,]+),", obs)
                k = "sem hora, nota discordam: " + ("tm confere" if m and th and th == m.group(2)[-5:] else f"tm meu {th}")
                if fh and m and fh != m.group(1):
                    k += " / site da nota != site"
            elif "não tem a hora" in obs:
                k = "sem hora, nota sem tm: " + ("meu tm também sem" if not th else f"meu tm tem {th}")
            elif fh:
                hh = int(fh[:2])
                k = "sem hora, sem nota, site fora de 12-23" if not 12 <= hh <= 23 else \
                    ("sem hora, sem nota, site e tm IGUAIS" if fh == th else "sem hora, sem nota, site dentro 12-23")
            else:
                k = "sem hora, sem nota, sem site"
        res[k] += 1
        ex[k].append(f"{j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}: "
                     f"pacote {j['hora'] or '-'} site {fh} tm {th}")
    print(ano, "jogos", len(jj), "tm lidos", len(T), "site", len(F))
print("\n## resultado (todos os jogos de 2018 a 2026)")
for k, n in sorted(res.items()):
    print(f"{n:6d}  {k}")
random.seed(12)
for k in sorted(ex):
    print(f"\n# {k}: exemplos")
    for e in (ex[k] if len(ex[k]) <= 12 else random.sample(ex[k], 12)):
        print("   ", e)
