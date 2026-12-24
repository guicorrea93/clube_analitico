# Regressão RC6/OC5: compara o pacote da 1ª revisão (80eeaa61) com o atual, nas 9 copas da Oceania.
# Uso: python revisao/RC6/OC5/regressao.py  (da raiz do projeto)
import csv, io, subprocess, sys, re
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
BASE = "80eeaa61"
SLUGS = ["cok-copa", "tah-copa", "ncl-copa", "tga-copa", "sam-copa", "asa-copa", "tuv-copa", "fij-copa", "sol-copa"]
ARQ = ["edicoes", "partidas", "classificacao_final", "clubes", "artilheiros", "gols", "fases"]


def ler_git(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_atual(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def resumo(ed, pa, cl):
    r = {}
    for e in ed:
        r[e["temporada"]] = dict(campeao=e["campeao"], vice=e["vice"], co=e.get("co_campeao", ""), jogos=0, gols=0, datas_vazias=0, cls=0,
                                 terceiro="", especiais=Counter(), placar_vazio=0)
    for p in pa:
        t = p["temporada"]
        d = r.setdefault(t, dict(campeao="?", vice="?", co="", jogos=0, gols=0, datas_vazias=0, cls=0, terceiro="", especiais=Counter(), placar_vazio=0))
        d["jogos"] += 1
        try:
            d["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            d["datas_vazias"] += 1
        if p["gols_mandante"] == "" and p["gols_visitante"] == "":
            d["placar_vazio"] += 1
        if p["resultado_especial"]:
            d["especiais"][p["resultado_especial"]] += 1
    for c in cl:
        t = c["temporada"]
        if t in r:
            r[t]["cls"] += 1
            if c["posicao"] == "3":
                r[t]["terceiro"] = c["clube"]
    return r


def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])


def main():
    for slug in SLUGS:
        A = {a: ler_git(slug, a) for a in ARQ}
        B = {a: ler_atual(slug, a) for a in ARQ}
        ra = resumo(A["edicoes"], A["partidas"], A["classificacao_final"])
        rb = resumo(B["edicoes"], B["partidas"], B["classificacao_final"])
        print(f"\n######## {slug}")
        print(f"edições {len(A['edicoes'])} -> {len(B['edicoes'])}; jogos {len(A['partidas'])} -> {len(B['partidas'])}; "
              f"classificação {len(A['classificacao_final'])} -> {len(B['classificacao_final'])}; clubes {len(A['clubes'])} -> {len(B['clubes'])}; "
              f"artilheiros {len(A['artilheiros'])} -> {len(B['artilheiros'])}; gols {len(A['gols'])} -> {len(B['gols'])}")
        ea = Counter(x["resultado_especial"] for x in A["partidas"])
        eb = Counter(x["resultado_especial"] for x in B["partidas"])
        print(f"resultado_especial antes {dict(ea)} | agora {dict(eb)}")
        for t in sorted(set(ra) | set(rb)):
            a, b = ra.get(t), rb.get(t)
            if a is None or b is None:
                print(f"  {t}: edição {'nova' if a is None else 'sumiu'}")
                continue
            dif = []
            for k in ["campeao", "vice", "co", "terceiro", "jogos", "gols", "cls", "datas_vazias", "placar_vazio"]:
                if a[k] != b[k]:
                    dif.append(f"{k} {a[k]!r}->{b[k]!r}")
            if a["especiais"] != b["especiais"]:
                dif.append(f"esp {dict(a['especiais'])}->{dict(b['especiais'])}")
            if dif:
                print(f"  {t}: " + "; ".join(dif))
        ca = {c["clube"] for c in A["clubes"]}
        cb = {c["clube"] for c in B["clubes"]}
        if ca - cb:
            print(f"  clubes sumidos: {sorted(ca - cb)}")
        if cb - ca:
            print(f"  clubes novos: {sorted(cb - ca)}")
        for c in B["clubes"]:
            o = next((x for x in A["clubes"] if x["clube"] == c["clube"]), None)
            if o and (o["regiao"], o["cidade"]) != (c["regiao"], c["cidade"]):
                print(f"  clube {c['clube']}: {o['regiao']}/{o['cidade']} -> {c['regiao']}/{c['cidade']}")
        # jogos: por id (temporada+fase+mandante+visitante)
        def k2(p):
            return (p["temporada"], p["mandante"], p["visitante"], p["fase"])
        ia = defaultdict(list)
        for p in A["partidas"]:
            ia[(p["temporada"], frozenset([p["mandante"], p["visitante"]]))].append(p)
        ib = defaultdict(list)
        for p in B["partidas"]:
            ib[(p["temporada"], frozenset([p["mandante"], p["visitante"]]))].append(p)
        for k in sorted(set(ia) | set(ib), key=lambda x: (x[0], sorted(x[1]))):
            la, lb = ia.get(k, []), ib.get(k, [])
            if len(la) != len(lb):
                print(f"  jogos {k[0]} {sorted(k[1])}: {len(la)} -> {len(lb)}")
                continue
            la = sorted(la, key=lambda p: (p["data"], p["fase"], p["id"]))
            lb = sorted(lb, key=lambda p: (p["data"], p["fase"], p["id"]))
            for pa, pb in zip(la, lb):
                dif = []
                for c in ["fase", "data", "mandante", "visitante", "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante",
                          "resultado_especial", "estadio", "cidade", "gols_texto"]:
                    if pa.get(c, "") != pb.get(c, ""):
                        dif.append(f"{c} {pa.get(c,'')!r}->{pb.get(c,'')!r}")
                if pa.get("observacao", "") != pb.get("observacao", ""):
                    dif.append("obs mudou")
                if dif:
                    print(f"    {pb['temporada']} {pb['data'] or '-'} {pb['mandante']} x {pb['visitante']} [{pb['fase']}]: " + "; ".join(dif))
        # artilheiros
        sa = {(x["temporada"], x["jogador"], x["clube"], x["gols"]) for x in A["artilheiros"]}
        sb = {(x["temporada"], x["jogador"], x["clube"], x["gols"]) for x in B["artilheiros"]}
        for x in sorted(sa - sb):
            print(f"  artilheiro saiu: {x}")
        for x in sorted(sb - sa):
            print(f"  artilheiro entrou: {x}")
        # edições: observação/formato
        for e in B["edicoes"]:
            o = next((x for x in A["edicoes"] if x["temporada"] == e["temporada"]), None)
            if o:
                for c in ["formato", "observacao", "num_clubes", "fontes"]:
                    if o.get(c, "") != e.get(c, ""):
                        print(f"  edição {e['temporada']} {c} mudou")


if __name__ == "__main__":
    main()
