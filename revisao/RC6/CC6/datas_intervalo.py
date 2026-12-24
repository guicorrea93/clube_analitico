"""RC6 / CC6, tarefa extra: os jogos que perderam a data em 56be6d25 (regra do INTERVALO DE DATAS).

Para cada liga, compara partidas de 56be6d25^ com o pacote atual (chave: temporada + fonte_id + clubes) e, para cada jogo
que mudou de data:
  (a) ficou sem data: confere que a observação tem "data entre A e B", que a data antiga está dentro de [A, B] e que, na
      página (linha do fonte_id, 0-based, texto() do leitor comum), a linha do jogo ou o cabeçalho de data em vigor acima
      dela é um intervalo ("Nov 26-30", "Feb 1,2", "Oct 2,3", "Jan 8 & 9");
  (b) mudou para outra data ou ganhou data: lista à parte.
Também conta os jogos que tinham data simples e que agora estão sem data e SEM a nota (perda sem explicação).

Uso (da raiz): python -I revisao/RC6/CC6/datas_intervalo.py [slug ...]
Saída: revisao/RC6/CC6/datas_intervalo_saida.txt
"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = os.getcwd()
sys.path.insert(0, os.path.join(RAIZ, "coleta", "comum-concacaf"))
import rsssf_concacaf as R  # noqa: E402  (só a função texto(), leitura da página)

REF = "56be6d25^"
COMPS = sys.argv[1:] or ["mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1",
                         "cuw-1", "dom-1", "cub-1"]
SAIDA = os.path.join(RAIZ, "revisao", "RC6", "CC6", "datas_intervalo_saida.txt")

MES = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?"
IV = re.compile(rf"(?:\b{MES}\s+\d{{1,2}}|\b\d{{1,2}}\s+{MES})\s*(?:[-–]|,|&|\band\b)\s*\d{{1,2}}(?![\d:.])", re.I)
DATA1 = re.compile(rf"(?:\b{MES}\s+\d{{1,2}}\b|\b\d{{1,2}}\s+{MES}(?![a-z]))", re.I)


def ler_atual(slug):
    with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "partidas.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ler_ref(slug):
    r = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True, cwd=RAIZ)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


_pag = {}


def pagina(slug, nome):
    k = (slug, nome)
    if k not in _pag:
        p = Path(RAIZ, "data", "coleta", slug, "rsssf", nome + ".html")
        _pag[k] = R.texto(p) if p.exists() else None
    return _pag[k]


def contexto(ls, i):
    """Linha do jogo e o cabeçalho com data mais próximo acima (até 80 linhas)."""
    jogo = ls[i] if 0 <= i < len(ls) else ""
    if IV.search(jogo):
        return "jogo", jogo
    if DATA1.search(re.sub(r"^\S.*?\s{2,}\S.*?\s{2,}", "", jogo)) and "[" in jogo:
        pass
    for k in range(i - 1, max(-1, i - 80), -1):
        t = ls[k].strip()
        if not t or (not t.startswith(("[", "(")) and not re.match(r"(round|fecha|jornada|matchday|date|week)\b", t, re.I)
                     and re.search(r"[A-Za-z].*?\s(?:\d{1,2}\s*-\s*\d{1,2}|awd|n/p|w/o|bt|lt|drw|abd|ppd)\s+[A-Za-z]", t)):
            continue   # linha de jogo (o "1-1 Marte" não é data)
        if IV.search(t):
            return "cab-intervalo", t
        if DATA1.search(t) and (t.startswith("[") or t.startswith("(") or re.match(r"^(round|fecha|jornada|matchday|date)\b", t, re.I)
                                or len(t) < 30):
            return "cab-simples", t
    return "nada", ""


def iso(dm):
    d, m, a = dm.split("/")
    return f"{a}-{m}-{d}"


def main():
    out = []
    geral = Counter()
    for slug in COMPS:
        a = {(p["temporada"], p["fonte_id"], p["mandante"], p["visitante"]): p for p in ler_atual(slug)}
        r = {(p["temporada"], p["fonte_id"], p["mandante"], p["visitante"]): p for p in ler_ref(slug)}
        c = Counter()
        ruins = []
        outras = []
        por_ed = Counter()
        for k in sorted(set(a) & set(r)):
            pa, pr = a[k], r[k]
            if pa["data"] == pr["data"]:
                if not pa["data"] and "data entre" in pa["observacao"] and "data entre" not in pr["observacao"]:
                    c["já sem data, ganhou a nota"] += 1
                continue
            if pa["data"] and pr["data"] != pa["data"]:
                outras.append(f"    data mudou {k[0]} {k[2]} x {k[3]} ({k[1]}): {pr['data']!r} -> {pa['data']!r}; {pa['observacao'][:120]}")
                c["data mudou/ganhou"] += 1
                continue
            # perdeu a data
            c["perdeu a data"] += 1
            por_ed[k[0]] += 1
            m = re.search(r"data entre (\d\d/\d\d/\d{4}) e (\d\d/\d\d/\d{4})", pa["observacao"])
            if not m:
                c["SEM a nota"] += 1
                ruins.append(f"    SEM NOTA {k[0]} {pr['data']} {k[2]} x {k[3]} ({k[1]}): obs {pa['observacao'][:120]!r}")
                continue
            ini, fim = iso(m.group(1)), iso(m.group(2))
            if not (ini <= pr["data"] <= fim):
                c["data antiga fora do intervalo"] += 1
                ruins.append(f"    FORA {k[0]} {pr['data']} não está em [{ini}, {fim}] {k[2]} x {k[3]} ({k[1]})")
            elif pr["data"] == ini:
                c["data antiga = 1º dia"] += 1
            else:
                c["data antiga dentro (não 1º dia)"] += 1
            fid = k[1].split()[0]
            mm = re.match(r"rsssf:([^:]+):(\d+)", fid)
            if not mm:
                c["fonte não rsssf"] += 1
                continue
            ls = pagina(slug, mm.group(1))
            if ls is None:
                c["página fora do cache"] += 1
                continue
            onde, txt = contexto(ls, int(mm.group(2)))
            c["página: " + onde] += 1
            if onde != "jogo" and onde != "cab-intervalo":
                ruins.append(f"    PÁGINA {onde} {k[0]} {pr['data']} {k[2]} x {k[3]} ({fid}): jogo {ls[int(mm.group(2))].strip()[:90]!r}; cab {txt[:80]!r}; obs {pa['observacao'][:90]!r}")
        out.append(f"===== {slug}: {dict(c)}")
        out.append("  por edição: " + ", ".join(f"{t} {n}" for t, n in sorted(por_ed.items())))
        out.extend(ruins)
        out.extend(outras[:40])
        if len(outras) > 40:
            out.append(f"    ... mais {len(outras) - 40}")
        geral.update(c)
    out.insert(0, f"TOTAL: {dict(geral)}")
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(l for l in out if l.startswith(("TOTAL", "====="))))


if __name__ == "__main__" and not os.environ.get("CC6_REVERSO") and not os.environ.get("CC6_REVERSO2"):
    main()


def com_data_sob_intervalo(slugs):
    """Ao contrário: jogo que ainda TEM data, mas cuja linha (ou o cabeçalho de data em vigor) é um intervalo."""
    out = []
    for slug in slugs:
        n = Counter()
        ex = []
        for p in ler_atual(slug):
            mm = re.match(r"rsssf:([^:]+):(\d+)", p["fonte_id"].split()[0]) if p["fonte_id"] else None
            if not p["data"] or not mm:
                continue
            ls = pagina(slug, mm.group(1))
            if ls is None:
                continue
            n["com data"] += 1
            i = int(mm.group(2))
            onde, txt = contexto(ls, i)
            if onde in ("jogo", "cab-intervalo"):
                jogo = ls[i] if i < len(ls) else ""
                # data própria na linha do jogo ("[Dec 18]") vale só para ele
                propria = re.search(r"\[[^\]]*" + DATA1.pattern + r"[^\]]*\]", jogo, re.I) and not IV.search(jogo)
                if propria:
                    n["intervalo acima, data própria"] += 1
                    continue
                n["COM DATA SOB INTERVALO"] += 1
                if len(ex) < 15:
                    ex.append(f"    {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fonte_id']}): jogo {jogo.strip()[:70]!r}; cab {txt[:60]!r}")
        out.append(f"===== {slug}: {dict(n)}")
        out.extend(ex)
    return out


if __name__ == "__main__" and os.environ.get("CC6_REVERSO"):
    linhas = com_data_sob_intervalo(COMPS)
    with open(SAIDA.replace(".txt", "_reverso.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(l for l in linhas if l.startswith("=====")))


# versão mais estrita para o reverso: mês por extenso ou abreviado (não "Junior", "Marte", "Augustin"), só em cabeçalho
MES2 = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sept?(?:ember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?"
IV2 = re.compile(rf"\b{MES2}\s+\d{{1,2}}\s*(?:[-–]|,|&|\band\b)\s*\d{{1,2}}(?![\d:.])", re.I)
LISTA2 = re.compile(rf"\b{MES2}\s+\d{{1,2}}\s*,\s*{MES2}\s+\d{{1,2}}", re.I)   # "[Aug 31, Sep 1,5]", "[Jan 31, Feb 1]"
D2 = re.compile(rf"\b{MES2}\s+\d{{1,2}}\b|\b\d{{1,2}}\s+{MES2}\b", re.I)


def cabecalho(ls, i):
    for k in range(i - 1, max(-1, i - 80), -1):
        l = ls[k]
        t = l.strip()
        if not t or R._jogo(l) or R._autores(l) or (t.startswith("[") and not D2.search(t[:25])):
            continue
        if not D2.search(t):
            if re.match(r"(round|fecha|jornada|matchday|week)\b", t, re.I):
                return "rodada sem data", t
            continue
        if LISTA2.search(t):
            return "lista de meses", t
        if IV2.search(t):
            return "intervalo", t
        return "simples", t
    return "nada", ""


def reverso2(slugs):
    out = []
    for slug in slugs:
        n = Counter()
        ex = defaultdict(list)
        for p in ler_atual(slug):
            mm = re.match(r"rsssf:([^:]+):(\d+)", p["fonte_id"].split()[0]) if p["fonte_id"] else None
            if not p["data"] or not mm:
                continue
            ls = pagina(slug, mm.group(1))
            if ls is None:
                continue
            i = int(mm.group(2))
            jogo = ls[i] if i < len(ls) else ""
            if re.search(r"\[[^\]]*(" + D2.pattern + r")", jogo, re.I):
                n["data na linha do jogo"] += 1
                continue
            onde, txt = cabecalho(ls, i)
            n[onde] += 1
            if onde in ("intervalo", "lista de meses") and len(ex[onde]) < 12:
                ex[onde].append(f"    [{onde}] {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fonte_id']}): cab {txt[:70]!r}")
        out.append(f"===== {slug}: {dict(n)}")
        for v in ex.values():
            out.extend(v)
    return out


if __name__ == "__main__" and os.environ.get("CC6_REVERSO2"):
    linhas = reverso2(COMPS)
    with open(SAIDA.replace(".txt", "_reverso2.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(l for l in linhas if l.startswith("=====")))
