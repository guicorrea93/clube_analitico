"""RC6 (AS9): pergunta do Guilherme, kor-1 rodada de 1984 a 2012 pela Wikipédia ko. Amostra: as páginas
"NNNN년 K리그의 경기 결과" (data/cache/wikipedia-ko-kor-1/, as mesmas da coleta) contra o transfermarkt (fonte
independente, gesamtspielplan RSK1 do cache ASI: 2000, 2003, 2006, 2009, 2012) e contra a rodada que o pacote
(92a877e96) tem hoje. Casa os jogos por data e placar (o jogo só entra se o par data+placar for único nas duas). Só leitura.
Uso: python -I revisao/RC6/AS9/kor_rodada.py   Saída: revisao/RC6/AS9/kor_rodada.txt
"""
import collections, csv, datetime, glob, html, io, re, subprocess, sys, urllib.parse
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
TM = {2000: 1999, 2003: 2002, 2006: 2005, 2009: 2008, 2012: 2011}


def ko(ano):
    nome = urllib.parse.quote(f"{ano}년_K리그의_경기_결과") + ".txt"
    t = (RAIZ / "data/cache/wikipedia-ko-kor-1" / nome).read_text(encoding="utf-8")
    out, rod = [], None
    for bloco in re.split(r"(?=^==)|(?=\{\{축구 경기 정보)", t, flags=re.M):
        m = re.match(r"==\s*(\d+)라운드\s*==", bloco)
        if m:
            rod = int(m.group(1)); continue
        if re.match(r"==", bloco):
            rod = None; continue
        d = re.search(r"날짜\s*=\s*(\d{4})년\s*(\d+)월\s*(\d+)일", bloco)
        s = re.search(r"득점\s*=\s*(\d+)\s*[-–]\s*(\d+)", bloco)
        if d and s and rod:
            out.append((datetime.date(int(d.group(1)), int(d.group(2)), int(d.group(3))).isoformat(), int(s.group(1)), int(s.group(2)), rod))
    return out


def tm(ano):
    f = glob.glob(str(RAIZ / f"data/cache/revisao/ASI/*RSK1_saison_id_{TM[ano]}_*"))[0]
    t = open(f, encoding="utf-8", errors="replace").read()
    txt = html.unescape(re.sub(r"<script.*?</script>", "", t, flags=re.S))
    txt = re.sub(r"<[^>]+>", "|", txt)
    txt = re.sub(r"\s*\|[\s|]*", "|", txt)
    out, rod, data = [], None, None
    for tok in txt.split("|"):
        m = re.fullmatch(r"(\d+)\.Matchday", tok)
        if m:
            rod = int(m.group(1)); continue
        m = re.fullmatch(r"(\d\d)/(\d\d)/(\d\d)", tok)
        if m:
            data = datetime.date(2000 + int(m.group(3)), int(m.group(2)), int(m.group(1))); continue
        m = re.fullmatch(r"(\d+):(\d+)", tok)
        if m and rod and data:
            out.append((data, int(m.group(1)), int(m.group(2)), rod))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    par = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "92a877e96:data/coleta/kor-1/pacote/partidas.csv"],
                                                         cwd=RAIZ, capture_output=True).stdout.decode("utf-8-sig"))))
    o = []
    tot = collections.Counter()
    for ano in range(1984, 2013):
        try:
            k = ko(ano)
        except FileNotFoundError:
            o.append(f"{ano}: sem página ko"); continue
        ps = [p for p in par if p["temporada"] == str(ano)]
        kk = collections.defaultdict(list)
        for d, a, b, r in k:
            kk[(d, a, b)].append(r)
        c = collections.Counter()
        for p in ps:
            if p["gols_mandante"] == "":
                c["sem placar"] += 1; continue
            rs = kk.get((p["data"], int(p["gols_mandante"]), int(p["gols_visitante"])), [])
            if len(set(rs)) != 1:
                c["ko sem casar"] += 1; continue
            r = str(rs[0])
            c["sem rodada hoje, ko dá" if not p["rodada"] else "igual" if p["rodada"] == r else "ko muda"] += 1
        tot.update(c)
        linha = f"{ano}: jogos {len(ps)}, na ko {len(k)}; {dict(c)}"
        if ano in TM:
            t = tm(ano)
            tt = collections.defaultdict(list)
            for d, a, b, r in t:
                tt[(d, a, b)].append(r)
            ct = collections.Counter()
            for d, a, b, r in k:
                cand = [x for dd in (-1, 0, 1) for x in tt.get(((datetime.date.fromisoformat(d) + datetime.timedelta(dd)), a, b), [])]
                if len(set(cand)) == 1:
                    ct["ko = transfermarkt" if cand[0] == r else "ko ≠ transfermarkt"] += 1
                    if cand[0] != r and ct["ko ≠ transfermarkt"] <= 3:
                        linha += f"\n      ex.: {d} {a}-{b}: ko {r}, transfermarkt {cand[0]}"
                else:
                    ct["sem casar"] += 1
            pk = collections.Counter()
            for p in ps:
                if not p["rodada"] or p["gols_mandante"] == "":
                    continue
                cand = [x for dd in (-1, 0, 1) for x in tt.get(((datetime.date.fromisoformat(p["data"]) + datetime.timedelta(dd)),
                                                                 int(p["gols_mandante"]), int(p["gols_visitante"])), [])]
                if len(set(cand)) == 1:
                    pk["pacote = transfermarkt" if str(cand[0]) == p["rodada"] else "pacote ≠ transfermarkt"] += 1
            linha += f"\n      transfermarkt ({len(t)} jogos): {dict(ct)}; rodada de hoje: {dict(pk)}"
        o.append(linha)
    o.append(f"TOTAL 1984-2012: {dict(tot)}")
    txt = "\n".join(o)
    (Path(__file__).parent / "kor_rodada.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
