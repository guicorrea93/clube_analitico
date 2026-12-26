"""RC6 / CC16: confere os vit_m/vit_v (vencedor da obs = lado do código; sem placar; linha da página com bt/lt)
e lista os 'wo' que sobraram nas 21 ligas novas, com a obs, para ver se são W.O. de verdade.
Uso: python -I revisao/RC6/CC16/vit_wo.py > revisao/RC6/CC16/vit_wo_saida.txt (da raiz do projeto)
A linha da página vem das páginas da coleta (data/coleta/<slug>/rsssf/<pagina>.html), numeradas como no fonte_id
(texto() copiado de coleta/comum-concacaf/rsssf_concacaf.py; o leitor da liga pode ter CONSERTA_TEXTO por cima).
"""
import csv, html, os, re
from collections import Counter

SLUGS = ["aru-1", "bon-1", "sxm-1", "smn-1", "tca-1", "vir-1", "bah-1", "vgb-1", "aia-1", "msr-1", "mtq-1", "glp-1",
         "guf-1", "cay-1", "nca-1", "blz-1", "skn-1", "ber-1", "brb-1", "grn-1", "dma-1"]
_cache = {}


def texto(caminho):
    b = open(caminho, "rb").read()
    try:
        t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r\n", "\n").replace("\r", "\n")
    return [l.expandtabs(8).rstrip() for l in t.split("\n")]


def linha_pagina(slug, fid):
    m = re.match(r"rsssf:([^:]+):(\d+)", fid)
    if not m:
        return None
    pag, n = m.group(1), int(m.group(2))
    if (slug, pag) not in _cache:
        a = f"data/coleta/{slug}/rsssf/{pag}.html"
        _cache[(slug, pag)] = texto(a) if os.path.exists(a) else None
    txt = _cache[(slug, pag)]
    if not txt or n >= len(txt):
        return None
    return txt[n].strip()   # o fonte_id conta a partir de 0


BT = re.compile(r"\b(bt|lt|w-l|l-w|beat|lost to)\b", re.I)
WO = re.compile(r"w\.?\s?o\b|dns|awd|award|forfeit|walk", re.I)
tot = Counter()
for slug in SLUGS:
    with open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8") as f:
        ps = list(csv.DictReader(f))
    for p in ps:
        re_ = p["resultado_especial"]
        if re_ in ("vit_m", "vit_v"):
            tot[(slug, re_)] += 1
            m = re.search(r"vitória d[oae]s? (.+?) sem placar", p["observacao"])
            venc = m.group(1) if m else None
            lado = p["mandante"] if re_ == "vit_m" else p["visitante"]
            ok_lado = venc == lado
            ok_pl = not p["gols_mandante"] and not p["gols_visitante"]
            lp = linha_pagina(slug, p["fonte_id"])
            ok_pg = lp is None or (bool(BT.search(lp)) and not WO.search(lp))
            if lp is None:
                tot[(slug, "sem página")] += 1
            if not (ok_lado and ok_pl and ok_pg):
                tot[(slug, "VER")] += 1
                print(f"VER {slug} {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} {re_} placar={p['gols_mandante']!r}-{p['gols_visitante']!r} "
                      f"venc_obs={venc!r} pagina={lp!r} obs={p['observacao'][:120]!r}")
        elif re_ == "wo":
            tot[(slug, "wo")] += 1
            o = p["observacao"]
            lp = linha_pagina(slug, p["fonte_id"])
            suspeito = "sem placar" in o or "só quem venceu" in o
            if lp and BT.search(lp) and not WO.search(lp) and not WO.search(o):
                suspeito = True
            if suspeito:
                tot[(slug, "wo suspeito")] += 1
            print(f"{'WO-SUSPEITO' if suspeito else 'wo'} {slug} {p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                  f"{p['visitante']} obs={o[:110]!r} pagina={(lp or '')[:110]!r}")
print("RESUMO", sorted(tot.items()))
print("TOTAL vit_m+vit_v:", sum(v for (s, k), v in tot.items() if k in ("vit_m", "vit_v")))
