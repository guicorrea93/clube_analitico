# RC6/OC6: observações e gols_texto que mudaram de 80eeaa61 para hoje, por tipo: acréscimo (a nova contém a antiga),
# perda (a antiga some) ou troca. Mostra as perdas e trocas para explicar. Só leitura.
import sys, re, collections
sys.path.insert(0, "revisao/RC6/OC6"); sys.stdout.reconfigure(encoding="utf-8")
from lib import ler, REV
LIGAS = ["fij-2", "ncl-2", "van-2", "tah-2", "asa-2", "tga-2", "sam-2", "tah-1", "ncl-1", "fij-1", "png-1", "cok-1", "sam-1", "van-1", "sol-1", "nzl-1"]
for s in LIGAS:
    k = lambda p: (p["temporada"], p["fonte_id"] or p["id"])
    A = {k(p): p for p in ler(s, rev=REV)}
    B = {k(p): p for p in ler(s)}
    tipos = collections.Counter()
    for x in A.keys() & B.keys():
        for col in ("observacao", "gols_texto"):
            a, b = A[x][col], B[x][col]
            if a == b: continue
            a0 = re.sub(r"^decidido fora de campo; ?|^jogo não disputado: placar dado pela federação; ?", "", a)
            if a and (a in b or a0 and a0 in b): t = "acréscimo"
            elif not b: t = "perda"
            else: t = "troca"
            tipos[(col, t)] += 1
            if t != "acréscimo":
                print(f"{s} {col} {t} {x}: {a[:120]!r} -> {b[:160]!r}")
    print(f"== {s}", dict(tipos))
