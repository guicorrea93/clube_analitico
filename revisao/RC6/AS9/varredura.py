"""RC6 (AS9): varreduras simples base x commit nas 4 ligas: clube com 2 jogos no dia, jogo repetido, clube contra
ele mesmo, vice sem campeão, nome com caractere quebrado (jogos e autores). Só leitura.
Uso: python -I revisao/RC6/AS9/varredura.py   Saída: revisao/RC6/AS9/varredura.txt
"""
import collections, csv, io, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIGAS = {"jpn-1": ("69852980b", "5e73b3118"), "kor-1": ("fd24e3485", "92a877e96"),
         "ksa-1": ("e0afcd3af", "a7661e6c0"), "uae-1": ("e0afcd3af", "c7c6d4385")}


def ler(s, r, a):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{r}:data/coleta/{s}/pacote/{a}.csv"], cwd=RAIZ,
                                                          capture_output=True).stdout.decode("utf-8-sig"))))


def achados(s, r):
    par, eds, gols = ler(s, r, "partidas"), ler(s, r, "edicoes"), ler(s, r, "gols")
    out = set()
    dia = collections.Counter()
    for p in par:
        if p["data"]:
            dia[(p["data"], p["mandante"])] += 1
            dia[(p["data"], p["visitante"])] += 1
        if p["mandante"] == p["visitante"]:
            out.add(f"clube contra ele mesmo {p['id']}")
    out |= {f"2 jogos no dia {k}" for k, n in dia.items() if n > 1}
    rep = collections.Counter((p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
    out |= {f"jogo repetido {k}" for k, n in rep.items() if n > 1}
    out |= {f"vice sem campeão {e['temporada']}" for e in eds if e["vice"] and not e["campeao"]}
    for g in gols:
        if re.search(r"[\x00-\x1f\x7f-\x9f�]|Ã.|Â", g["jogador"]):
            out.add(f"nome quebrado {g['partida_id']} {g['jogador']!r}")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    o = []
    for s, (b, n) in LIGAS.items():
        A, B = achados(s, b), achados(s, n)
        o.append(f"== {s}: base {len(A)}, commit {len(B)}; novos {sorted(B - A)}; saíram {sorted(A - B)}")
        o.extend(f"   (já na base) {x}" for x in sorted(A & B))
    txt = "\n".join(o)
    (Path(__file__).parent / "varredura.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
