# -*- coding: utf-8 -*-
"""RC6/AS12: varreduras simples base x commit nas 6 ligas: clube contra ele mesmo, jogo repetido, clube com 2 jogos no
dia, vice sem campeão, nome com caractere quebrado (clubes, autores, cartões), ano 0000, nome só com dígitos, data fora
da janela da edição (ano_inicio-01-01 a ano_fim-12-31). Só leitura.
Uso: python -I -X utf8 revisao/RC6/AS12/varredura.py   Saída: revisao/RC6/AS12/varredura.txt"""
import collections, csv, io, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIGAS = {"aus-1": ("ad8f8620b", "8a0cad34d"), "uzb-1": ("75e72a94e", "7951df409"), "tha-1": ("442788e34", "10d57db5e"),
         "irn-1": ("2792ee37b", "435fed5b6"), "mas-1": ("68f1a4f59", "a13bc84eb"), "kor-1": ("92a877e96", "bf9fb8f96")}
QUEBRADO = re.compile(r"[\x00-\x1f\x7f-\x9f�]|Ã.|Â|&[a-z]+;|&#\d+;")


def ler(s, r, a):
    p = subprocess.run(["git", "show", f"{r}:data/coleta/{s}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8-sig")))) if p.returncode == 0 else []


def achados(s, r):
    par, eds, gols, cart = ler(s, r, "partidas"), ler(s, r, "edicoes"), ler(s, r, "gols"), ler(s, r, "cartoes")
    jan = {e["temporada"]: (f"{e['ano_inicio']}-01-01", f"{e['ano_fim']}-12-31") for e in eds}
    out = set()
    dia = collections.Counter()
    for p in par:
        if p["data"]:
            dia[(p["data"], p["mandante"])] += 1
            dia[(p["data"], p["visitante"])] += 1
            a, b = jan.get(p["temporada"], ("0", "9"))
            if not a <= p["data"] <= b:
                out.add(f"data fora da edição {p['id']} {p['data']}")
            if p["data"].startswith("0000"):
                out.add(f"ano 0000 {p['id']}")
        if p["mandante"] == p["visitante"]:
            out.add(f"clube contra ele mesmo {p['id']}")
        for c in (p["mandante"], p["visitante"]):
            if QUEBRADO.search(c) or re.fullmatch(r"\d+", c):
                out.add(f"nome de clube ruim {p['id']} {c!r}")
    out |= {f"2 jogos no dia {k}" for k, n in dia.items() if n > 1}
    rep = collections.Counter((p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
    out |= {f"jogo repetido {k}" for k, n in rep.items() if n > 1}
    out |= {f"vice sem campeão {e['temporada']}" for e in eds if e["vice"] and not e["campeao"]}
    for nome, rows in (("gol", gols), ("cartão", cart)):
        for g in rows:
            if g["jogador"] and (QUEBRADO.search(g["jogador"]) or re.fullmatch(r"[\d\W]+", g["jogador"])):
                out.add(f"nome quebrado ({nome}) {g['partida_id']} {g['jogador']!r}")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    o = []
    for s, (b, n) in LIGAS.items():
        A, B = achados(s, b), achados(s, n)
        o.append(f"== {s}: base {len(A)}, commit {len(B)}; novos {sorted(B - A)}; saíram {sorted(A - B)[:40]}")
        o.extend(f"   (já na base) {x}" for x in sorted(A & B))
    txt = "\n".join(o)
    (Path(__file__).parent / "varredura.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
