"""RC4/G1: datas das listas QC-002, QC-003, QC-004, QC-006 (pacote e banco)."""
import re
from collections import defaultdict, Counter
from comum import *
con = banco()
RX = re.compile(r"^(bra-[a-z-]+) (\d{4}) \| pacote (\d{4}-\d\d-\d\d) (.+?) (\d+)-(\d+) (.+?)(?: \(.*?\)| \d\d:\d\d)? \| (?:.*?)(\d{4}-\d\d-\d\d)")
REN = {"Manchete": "Santo Amaro-PE", "Rive A.C.": "Espírito Santo FC"}
pac = {s: pacote(s) for s in ["bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]}
def acha_pac(s, t, m, v, gm, gv):
    return [r for r in pac[s] if r["temporada"].startswith(t) and r["mandante"] == m and r["visitante"] == v and r["gols_mandante"] == gm and r["gols_visitante"] == gv]
def acha_banco(s, t, m, v, gm, gv):
    return [r for r in jogos_banco(con, s, t + "%") if r[2] == m and r[3] == v and str(r[4]) == gm and str(r[5]) == gv]
def confere(arq, rotulo, filtro=lambda l: True):
    res = defaultdict(Counter); exemplos = defaultdict(list)
    for l in open(RAIZ / "revisao/QC" / arq, encoding="utf-8"):
        m = RX.match(l.strip())
        if not m or not filtro(l): continue
        s, t, dant, mm, gm, gv, vv, alvo = m.groups()
        mm, vv = REN.get(mm, mm), REN.get(vv, vv)
        p = acha_pac(s, t, mm, vv, gm, gv); b = acha_banco(s, t, mm, vv, gm, gv)
        if len(p) > 1: p = [x for x in p if x["data"] in (dant, alvo)]
        if len(b) > 1: b = [x for x in b if x[1] in (dant, alvo)]
        kp = "pac-ok" if p and p[0]["data"] == alvo else ("pac-antigo" if p and p[0]["data"] == dant else ("pac-outra:" + p[0]["data"] if p else "pac-nao-achou"))
        kb = "banco-ok" if b and b[0][1] == alvo else ("banco-antigo" if b and b[0][1] == dant else ("banco-outra" if b else "banco-nao-achou"))
        res[(s, t)][kp + "/" + kb] += 1
        if kp != "pac-ok" or kb != "banco-ok": exemplos[(s, t)].append(f"{dant} {mm} {gm}-{gv} {vv} -> {alvo}: {kp}/{kb}")
    print("=====", rotulo)
    tot = Counter()
    for k in sorted(res):
        print("  ", k, dict(res[k])); tot.update(res[k])
        for e in exemplos[k][:4]: print("       ", e)
    print("   TOTAL", dict(tot))
confere("saida_datas_3fontes.txt", "QC-002/003/004 (3 fontes)")
confere("saida_tm_2026.txt", "2026 (tm)")
confere("saida_datas_ogol_bola.txt", "QC-006 (ogol+bola)")
