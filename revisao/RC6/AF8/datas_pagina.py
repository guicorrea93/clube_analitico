"""RC6 AF8: confere na página da RSSSF as datas do pacote atual que o ccb16f58 e o 541ed9fe mexeram (e todas as
"data entre ..."). Leitura independente do leitor da coleta: acha o cabeçalho de data acima da linha do jogo (o último
"[...]" que começa a linha ou vem depois de "Round/Week/Matchday N") e a nota à direita do placar. Só leitura.

Uso: python -I revisao/RC6/AF8/datas_pagina.py [slug ...]
Saída: revisao/RC6/AF8/datas_<slug>.txt e o resumo na tela.
Checagens:
 E1  "data entre A e B": o cabeçalho tem o dia de A e o dia de B (e o mês de A);
 E2  "data entre" com dia (ogol/Soccerway): o dia está no intervalo e a fonte de fora dá esse dia ao mesmo jogo;
 E3  jogo com data cuja linha é a continuação de uma nota aberta na linha de cima ("replayed Nov 4" do jogo de cima);
 E4  a nota do próprio jogo dá um dia ("[played Mar 18]", "[Mar 18]") e o pacote tem outro;
 E5  cabeçalho com um dia só e o jogo sem data nem nota que explique.
"""
from __future__ import annotations

import collections
import csv
import datetime
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "coleta" / "comum-africa"))
import rsssf_africa as R  # noqa: E402  (só o texto(): html -> linhas)

sys.path.insert(0, str(Path(__file__).parent))
from regressao8 import SLUGS, ler  # noqa: E402

MES = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10,
       "nov": 11, "dec": 12, "fev": 2, "avr": 4, "mai": 5, "juin": 6, "juil": 7, "aou": 8, "déc": 12, "dic": 12}
MRX = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?"
ENTRE = re.compile(r"data entre (\d\d)/(\d\d)/(\d{4}) e (\d\d)/(\d\d)/(\d{4})")
PLACAR = re.compile(r"\s(\d+\s*-\s*\d+|awd|n/p|abd|w/o|wo|bt|lt|w-l|l-w|\?-\?|ppd|canc)\s", re.I)
CAB = re.compile(rf"^\s*(?:(?:Round|Week|Matchday|Journ[ée]e|Day|Leg|Final|Semi|Quarter|Group|Play|Champ|Relegation|Promotion)[^\[]*)?\[([^\]]*{MRX}[^\]]*|[^\]]*\d+\s+{MRX}[^\]]*)\]", re.I)


def meses_dias(s):
    """[(mês, dia)] na ordem em que aparecem ("Sep 26,27" -> [(9,26),(9,27)]; "Nov 30-Dec 1" -> [(11,30),(12,1)])."""
    out = []
    mes = None
    for tok in re.finditer(rf"({MRX})|(\d{{1,2}})(?![\d:])", s, re.I):
        if tok.group(1):
            mes = MES.get(tok.group(1).lower().rstrip(".")[:4].rstrip("t") if tok.group(1).lower().startswith("sept") else tok.group(1).lower().rstrip(".")[:3])
            continue
        d = int(tok.group(2))
        if mes and 1 <= d <= 31:
            out.append((mes, d))
        elif not mes and 1 <= d <= 31:
            out.append((None, d))
    # dia antes do mês ("16-17 Aug"): dá o mês aos dias soltos
    fix = []
    for i, (m, d) in enumerate(out):
        if m is None:
            nxt = next((x[0] for x in out[i + 1:] if x[0]), None)
            m = nxt
        fix.append((m, d))
    return fix


def ogol_datas(slug):
    """ogol id -> data (os json da coleta)."""
    d = {}
    for f in (RAIZ / "data" / "coleta" / slug / "ogol").glob("*.json"):
        try:
            for j in json.load(open(f, encoding="utf-8")):
                if isinstance(j, dict) and j.get("id"):
                    d[str(j["id"])] = (j.get("data"), j.get("mandante"), j.get("visitante"))
        except Exception:
            pass
    return d


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or SLUGS
    for slug in slugs:
        par = ler(slug, "partidas")
        ant = {(p["temporada"], " ".join(p["fonte_id"].split())): p for p in ler(slug, "partidas", "ccb16f587^")}
        paginas = {}
        og = ogol_datas(slug)
        out = collections.defaultdict(list)
        n = collections.Counter()
        for p in par:
            m = re.match(r"rsssf:(\S+):(\d+)", p["fonte_id"])
            if not m:
                continue
            pag, li = m[1], int(m[2])
            if pag not in paginas:
                c = list((RAIZ / "data" / "coleta" / slug / "rsssf").glob(pag + ".*"))
                paginas[pag] = R.texto(c[0]) if c else None
            t = paginas[pag]
            if not t or li >= len(t):
                n["sem_pagina"] += 1
                continue
            linha = t[li]
            # cabeçalho acima
            cab, cab_i = None, None
            for i in range(li, max(-1, li - 60), -1):
                s = t[i]
                mm = CAB.match(s)
                if mm and not PLACAR.search(" " + s + " "):
                    cab, cab_i = mm.group(1), i
                    break
            mp = PLACAR.search(" " + linha + " ")
            direita = linha[mp.end():] if mp else ""
            nota = re.search(r"\[([^\]]*)\]?", direita)
            nota = nota.group(1) if nota else direita.strip()
            ident = f"{p['temporada']} {p['mandante']} x {p['visitante']} ({pag}:{li})"
            ent = ENTRE.search(p["observacao"])
            mudou = (p["temporada"], " ".join(p["fonte_id"].split())) in ant and \
                ant[(p["temporada"], " ".join(p["fonte_id"].split()))]["data"] != p["data"]
            if ent:
                n["entre"] += 1
                a = datetime.date(int(ent[3]), int(ent[2]), int(ent[1]))
                b = datetime.date(int(ent[6]), int(ent[5]), int(ent[4]))
                fonte_iv = cab or ""
                # o intervalo pode estar na nota do jogo ("[Apr 12-13]")
                md = meses_dias(nota) if re.search(MRX, nota or "", re.I) else []
                md_cab = meses_dias(fonte_iv)
                ok = lambda md: md and (a.month, a.day) == md[0] and (b.month, b.day) in md
                if ok(md):
                    n["entre_ok_nota"] += 1
                elif ok(md_cab):
                    n["entre_ok_cab"] += 1
                else:
                    n["E1"] += 1
                    out["E1"].append(f"{ident}: {ent[0]} | cabeçalho {fonte_iv!r} (l.{cab_i}) | nota {nota[:60]!r} | linha {linha.strip()[:70]!r}")
                if p["data"]:
                    n["entre_com_dia"] += 1
                    d = datetime.date.fromisoformat(p["data"])
                    oid = re.search(r"ogol:(\d+)", p["fonte_id"])
                    od = og.get(oid[1]) if oid else None
                    if not (a <= d <= b):
                        n["E2"] += 1
                        out["E2"].append(f"{ident}: dia {p['data']} fora de {ent[0]}")
                    elif not oid and "soccerway" not in p["fonte_id"].lower():
                        n["E2"] += 1
                        out["E2"].append(f"{ident}: dia {p['data']} sem fonte de fora no fonte_id {p['fonte_id']!r}")
                    elif oid and (not od or od[0] != p["data"]):
                        n["E2"] += 1
                        out["E2"].append(f"{ident}: dia {p['data']}, ogol {oid[1]} dá {od}")
                    else:
                        n["entre_dia_confere"] += 1
                        out["E2ok"].append(f"{ident}: {p['data']} = ogol {od}")
                continue
            # E3: continuação de nota aberta
            if p["data"] and li > 0:
                cima = t[li - 1]
                if "[" in cima and "]" not in cima[cima.rfind("["):] and re.search(r"(re)?played|later|on\s", direita, re.I) \
                        and "[" not in direita:
                    n["E3"] += 1
                    out["E3"].append(f"{ident}: pacote {p['data']} | cima {cima.strip()[:90]!r} | esta {linha.strip()[:90]!r}"
                                     f"{' (MUDOU no ccb16f58: ' + ant[(p['temporada'], ' '.join(p['fonte_id'].split()))]['data'] + ')' if mudou else ''}")
            # E4: nota do jogo com um dia
            if nota and re.search(MRX, nota, re.I) and p["data"]:
                md = meses_dias(nota)
                d = datetime.date.fromisoformat(p["data"])
                if md and (d.month, d.day) not in md and not re.search(r"ogol:|soccerway", p["fonte_id"], re.I) and \
                        not re.search(r"abandon|suspend|postponed from|originally|first match|replay", nota, re.I):
                    n["E4"] += 1
                    out["E4"].append(f"{ident}: pacote {p['data']} | nota {nota[:80]!r}")
            if mudou:
                n["data_mudou_ccb"] += 1
        res = (RAIZ / "revisao" / "RC6" / "AF8" / f"datas_{slug}.txt")
        txt = [f"{slug}: {dict(n)}"]
        for k in ("E1", "E2", "E3", "E4", "E2ok"):
            txt.append(f"== {k} ({len(out[k])})")
            txt.extend("   " + x for x in out[k][:300])
        res.write_text("\n".join(txt), encoding="utf-8")
        print(f"{slug}: {dict(n)}")


if __name__ == "__main__":
    main()
