"""RC6/BR4: varreduras simples no pacote de 10/12 (773deb0b) e no atual; mostra só as linhas novas e as que saíram.
Só leitura. Uso: python -I revisao/RC6/BR4/varr_diff.py [slug ...]; grava varr_diff_saida.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import regressao as R
SLUGS = sys.argv[1:] or ["bra-rj-1", "bra-rs-1", "bra-pr-1", "bra-mg-1", "bra-sc-1", "bra-go-1"]
out = []
for s in SLUGS:
    A, ca, pa, cfa, ea = R.resumo(R.ler_git, s)
    B, cb, pb, cfb, eb = R.resumo(R.ler_atual, s)
    va, vb = set(R.varrer(s, pa, cfa, ea, ca)), set(R.varrer(s, pb, cfb, eb, cb))
    out.append(f"# {s}: antes {len(va)}, agora {len(vb)}, novas {len(vb - va)}, saíram {len(va - vb)}")
    out += ["  NOVA " + x for x in sorted(vb - va)]
    out += ["  FICA " + x for x in sorted(vb & va)]
(Path(__file__).resolve().parent / "varr_diff_saida.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(x for x in out if not x.startswith("  FICA")))
