"""RC6 / CC4: rebaixados que entraram ou saíram entre 773deb0b e o pacote atual, nas 8 ligas, com a frase da página da RSSSF
que justifica cada um (linha com "relegat" e o nome do clube como a RSSSF o escreve, de clubes.csv nomes_fonte).
Também: o clube joga a edição seguinte? (quem caiu não deveria jogar).
Uso: python revisao/RC6/CC4/rebaixados_frase.py [slug ...] -> revisao/RC6/CC4/rebaixados_frase_saida.txt  (só leitura)"""
import csv
import io
import os
import re
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")
REF = "773deb0b"
COMPS = sys.argv[1:] or ["mex-1", "usa-1", "can-1", "cuw-1", "crc-1", "hon-1", "gua-1", "slv-1"]
SAIDA = os.path.join("revisao", "RC6", "CC4", "rebaixados_frase_saida.txt")


def ler(slug, arq, ref=None):
    if ref:
        r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []
    return list(csv.DictReader(open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="")))


def chave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


out = []
for slug in COMPS:
    sys.path[:0] = [os.path.abspath(f"coleta/{slug}"), os.path.abspath("coleta/comum-concacaf")]
    for m in [m for m, v in list(sys.modules.items()) if (getattr(v, "__file__", "") or "").replace("\\", "/").find("/coleta/") >= 0
              and "comum-concacaf" not in (getattr(v, "__file__", "") or "")]:
        sys.modules.pop(m, None)
    try:
        import ler_rsssf
    except Exception as ex:  # noqa: BLE001
        out.append(f"===== {slug}: sem ler_rsssf ({ex})")
        continue
    out.append(f"===== {slug}")
    ed = ler(slug, "edicoes")
    ordem = [e["temporada"] for e in ed]
    cls, old = ler(slug, "classificacao_final"), ler(slug, "classificacao_final", REF)
    part = ler(slug, "partidas")
    jogou = {}
    paginas = {}
    for p in part:
        jogou.setdefault(p["temporada"], set()).update([p["mandante"], p["visitante"]])
        if p["fonte_id"].startswith("rsssf:"):
            paginas.setdefault(p["temporada"], set()).add(p["fonte_id"].split(":")[1])
    for c in cls:
        jogou.setdefault(c["temporada"], set()).add(c["clube"])
        for pg in re.findall(r"RSSSF \(([a-z0-9\-]+)\)", c["fonte"]):
            paginas.setdefault(c["temporada"], set()).add(pg)
    alias = {}
    for c in ler(slug, "clubes"):
        ns = {c["clube"]}
        for nf in c["nomes_fonte"].split("|"):
            parts = nf.split(":")
            if len(parts) >= 2 and parts[0] == "rsssf":
                ns.add(parts[1])
        alias[c["clube"]] = {chave(n) for n in ns if len(chave(n)) >= 3}
    novo = {(c["temporada"], c["clube"]) for c in cls if c["situacao"] == "rebaixado" or "rebaixado" in c["observacao"]}
    velho = {(c["temporada"], c["clube"]) for c in old if c["situacao"] == "rebaixado" or "rebaixado" in c["observacao"]}
    out.append(f"  rebaixados: {len(velho)} -> {len(novo)}; saíram {len(velho - novo)}, entraram {len(novo - velho)}")
    cache = {}

    def frase(t, cl):
        achou, rel = [], []
        for pg in sorted(paginas.get(t, set())):
            if pg not in cache:
                try:
                    cache[pg] = ler_rsssf.linhas(pg)
                except Exception:  # noqa: BLE001
                    cache[pg] = ()
            for i, l in enumerate(cache[pg]):
                if re.search(r"relegat|descend", l, re.I):
                    rel.append(f"{pg}:{i + 1}: {l.strip()[:150]}")
                    k = " " + chave(l) + " "
                    if any(f" {a} " in k for a in alias.get(cl, {chave(cl)})):
                        achou.append(f"{pg}:{i + 1}: {l.strip()[:150]}")
        return achou, rel

    def seguinte(t, cl):
        i = ordem.index(t)
        return ", ".join(f"{x}:{'joga' if cl in jogou.get(x, set()) else 'não'}" for x in ordem[i + 1:i + 3])

    for tag, conj in (("SAIU", velho - novo), ("ENTROU", novo - velho)):
        for t, cl in sorted(conj):
            a, rel = frase(t, cl)
            out.append(f"  {tag} rebaixado: {t} {cl} | seguinte: {seguinte(t, cl)}")
            for x in a[:3]:
                out.append(f"      frase: {x}")
            if not a:
                out.append("      SEM FRASE COM O NOME; linhas 'relegat' das páginas da edição:")
                for x in rel[:8]:
                    out.append(f"        {x}")
open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(out), "linhas em", SAIDA)
