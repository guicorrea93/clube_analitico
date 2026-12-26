"""RC6 (AS9): regressão base -> commit das 4 ligas (jpn-1, kor-1, ksa-1, uae-1). Só leitura (git show).

Por liga: edições (campeão, vice, demais campos), classificação (linhas mudadas), clubes, artilheiros; partidas por id
(id sumido/novo, identidade do jogo, campo a campo); por temporada: jogos, gols, autores, pênaltis, gols contra, cartões,
estádio, público, hora, rodada, datas vazias; gols por jogo x placar no commit; varreduras.

Uso: python -I revisao/RC6/AS9/regressao.py   (da raiz do projeto)
Saída: revisao/RC6/AS9/regressao_<slug>.txt
"""
from __future__ import annotations

import collections
import csv
import io
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIGAS = {"jpn-1": ("69852980b", "5e73b3118"), "kor-1": ("fd24e3485", "92a877e96"),
         "ksa-1": ("e0afcd3af", "a7661e6c0"), "uae-1": ("e0afcd3af", "c7c6d4385")}


def ler(slug, arq, rev):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ, capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


def por_temporada(par, gols, cart):
    tem = {p["id"]: p["temporada"] for p in par}
    r = collections.defaultdict(collections.Counter)
    for p in par:
        c = r[p["temporada"]]
        c["jogos"] += 1
        try:
            c["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        for k in ("data", "hora", "estadio", "publico", "rodada", "penaltis_mandante", "resultado_especial", "observacao"):
            if p.get(k):
                c["com_" + k] += 1
    for g in gols:
        c = r[tem.get(g["partida_id"], "?")]
        c["autores"] += 1
        c["tipo_" + (g["tipo"] or "vazio")] += 1
        if not g["jogador"]:
            c["autor_vazio"] += 1
    for k in cart:
        r[tem.get(k["partida_id"], "?")]["cartoes"] += 1
    return r


def soma_gols(par, gols):
    """partida_id -> problemas na soma dos gols do pacote contra o placar (só nos jogos com algum autor)."""
    g = collections.defaultdict(collections.Counter)
    for x in gols:
        g[x["partida_id"]][x["clube"]] += 1
    out = []
    for p in par:
        if p["id"] not in g:
            continue
        c = g[p["id"]]
        try:
            gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        except ValueError:
            continue
        extra = set(c) - {p["mandante"], p["visitante"]}
        if extra or c[p["mandante"]] > gm or c[p["visitante"]] > gv:
            out.append((p, dict(c), "a mais" if not extra else f"clube estranho {extra}"))
        elif c[p["mandante"]] < gm or c[p["visitante"]] < gv:
            out.append((p, dict(c), "incompleto"))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for slug, (rb, rn) in LIGAS.items():
        o = [f"######## {slug}  base {rb} -> commit {rn}"]
        B = {a: ler(slug, a, rb) for a in ("edicoes", "partidas", "gols", "cartoes", "artilheiros", "classificacao_final", "clubes")}
        N = {a: ler(slug, a, rn) for a in B}
        for a in B:
            o.append(f"  {a}: {len(B[a])} -> {len(N[a])}")
        # edições
        o.append("\n  == edições (campos mudados)")
        eb = {e["temporada"]: e for e in B["edicoes"]}
        en = {e["temporada"]: e for e in N["edicoes"]}
        for t in sorted(set(eb) | set(en)):
            a, b = eb.get(t, {}), en.get(t, {})
            dif = [f"{k}: {a.get(k)!r} -> {b.get(k)!r}" for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
            if dif:
                o.append(f"  {t}: " + " | ".join(dif))
        # classificação
        o.append("\n  == classificação final (linhas mudadas)")
        kb = {(c["temporada"], c["clube"]): c for c in B["classificacao_final"]}
        kn = {(c["temporada"], c["clube"]): c for c in N["classificacao_final"]}
        for k in sorted(set(kb) | set(kn)):
            a, b = kb.get(k, {}), kn.get(k, {})
            dif = [f"{x}: {a.get(x)!r} -> {b.get(x)!r}" for x in sorted(set(a) | set(b)) if a.get(x) != b.get(x)]
            if dif:
                o.append(f"  {k}: " + " | ".join(dif))
        # clubes
        o.append("\n  == clubes (linhas mudadas)")
        cb = {c["clube"]: c for c in B["clubes"]}
        cn = {c["clube"]: c for c in N["clubes"]}
        for k in sorted(set(cb) | set(cn)):
            a, b = cb.get(k, {}), cn.get(k, {})
            dif = [f"{x}: {a.get(x)!r} -> {b.get(x)!r}" for x in sorted(set(a) | set(b)) if a.get(x) != b.get(x)]
            if dif:
                o.append(f"  {k}: " + " | ".join(dif)[:600])
        # artilheiros
        o.append("\n  == artilheiros (novos / sumidos / mudados)")
        ab = {(a["temporada"], a["jogador"]): a for a in B["artilheiros"]}
        an = {(a["temporada"], a["jogador"]): a for a in N["artilheiros"]}
        for k in sorted(set(ab) | set(an)):
            a, b = ab.get(k), an.get(k)
            if a != b:
                o.append(f"  {k}: {a and (a['clube'], a['gols'], a['fonte'])} -> {b and (b['clube'], b['gols'], b['fonte'])}")
        # partidas por id
        o.append("\n  == partidas por id")
        pb = {p["id"]: p for p in B["partidas"]}
        pn = {p["id"]: p for p in N["partidas"]}
        sumiu, novo = sorted(set(pb) - set(pn)), sorted(set(pn) - set(pb))
        o.append(f"  ids sumidos {len(sumiu)}: {sumiu[:20]}")
        o.append(f"  ids novos {len(novo)}: {novo[:20]}")
        ident = [i for i in pb if i in pn and (pb[i]["temporada"], {pb[i]["mandante"], pb[i]["visitante"]}) !=
                 (pn[i]["temporada"], {pn[i]["mandante"], pn[i]["visitante"]})]
        o.append(f"  ids que mudaram de jogo (temporada/clubes): {len(ident)} {ident[:20]}")
        campo = collections.Counter()
        exemplos = collections.defaultdict(list)
        por_t_campo = collections.defaultdict(collections.Counter)
        for i in pb:
            if i not in pn:
                continue
            for k in pn[i]:
                if pb[i].get(k) != pn[i].get(k):
                    campo[k] += 1
                    por_t_campo[k][pn[i]["temporada"]] += 1
                    if len(exemplos[k]) < 8:
                        exemplos[k].append(f"{i} {pn[i]['mandante']} x {pn[i]['visitante']}: {pb[i].get(k)!r} -> {pn[i].get(k)!r}")
        for k, n in campo.most_common():
            o.append(f"  campo {k}: {n} jogos; por temporada: " + ", ".join(f"{t}:{c}" for t, c in sorted(por_t_campo[k].items())))
            for e in exemplos[k]:
                o.append(f"      {e[:300]}")
        # placares mudados (todos)
        o.append("\n  == placares, mandos e datas mudados (todos)")
        for i in sorted(pb):
            if i in pn:
                a, b = pb[i], pn[i]
                for k in ("mandante", "visitante", "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante",
                          "data", "resultado_especial"):
                    if a[k] != b[k]:
                        o.append(f"  {i} {b['temporada']} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} "
                                 f"({a['data']}, pen {a['penaltis_mandante']}-{a['penaltis_visitante']}) -> {b['mandante']} "
                                 f"{b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} ({b['data']}, pen "
                                 f"{b['penaltis_mandante']}-{b['penaltis_visitante']}) | obs: {b['observacao'][:200]}")
                        break
        # por temporada
        o.append("\n  == por temporada (só mudanças)")
        tb, tn = por_temporada(B["partidas"], B["gols"], B["cartoes"]), por_temporada(N["partidas"], N["gols"], N["cartoes"])
        for t in sorted(set(tb) | set(tn)):
            ks = sorted(set(tb[t]) | set(tn[t]))
            dif = [f"{k} {tb[t][k]}->{tn[t][k]}" for k in ks if tb[t][k] != tn[t][k]]
            if dif:
                o.append(f"  {t}: " + ", ".join(dif))
        # soma dos gols
        o.append("\n  == soma dos autores por jogo x placar (commit)")
        sb = {p["id"]: x for p, _, x in soma_gols(B["partidas"], B["gols"])}
        sn = soma_gols(N["partidas"], N["gols"])
        cont = collections.Counter(x if x in ("a mais", "incompleto") else "clube estranho" for _, _, x in sn)
        o.append(f"  base: {collections.Counter(sb.values())}; commit: {cont}")
        for p, c, x in sn:
            if x != "incompleto" or p["id"] not in sb:
                o.append(f"    {x}: {p['id']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} autores {c}"
                         + ("" if p["id"] in sb else "  <- novo"))
        # autores: nomes estranhos e gols de jogadores nos dois clubes no mesmo jogo
        o.append("\n  == autores novos: nomes suspeitos")
        gb = collections.Counter((g["partida_id"], g["clube"], g["jogador"], g["minuto"]) for g in B["gols"])
        gn = collections.Counter((g["partida_id"], g["clube"], g["jogador"], g["minuto"]) for g in N["gols"])
        novos = [g for g in N["gols"] if gb[(g["partida_id"], g["clube"], g["jogador"], g["minuto"])] == 0]
        o.append(f"  gols (linha inteira) novos: {len(novos)}; sumidos: {sum((gb - gn).values())}")
        sus = collections.Counter()
        for g in novos:
            j = g["jogador"]
            if (not j or re.search(r"\d|[\(\)\[\]/;:|]|\b(og|pen|o\.g\.)\b|�|Ã", j, re.I) or len(j) < 3 or len(j) > 40):
                sus[j] += 1
        o.append(f"  suspeitos ({sum(sus.values())}): {sus.most_common(40)}")
        o.append("  tipos dos novos: " + str(collections.Counter(g["tipo"] for g in novos)))
        o.append("  fontes dos novos: " + str(collections.Counter(g["fonte"] for g in novos)))
        o.append("  minutos fora de 1..130 nos novos: " + str([(g["partida_id"], g["jogador"], g["minuto"]) for g in novos
                                                              if not g["minuto"].isdigit() or not 1 <= int(g["minuto"]) <= 130][:15]))
        # mudanças de tipo em gols que já existiam
        kb2 = {(g["partida_id"], g["minuto"], g["clube"]): g for g in B["gols"]}
        mt = collections.Counter()
        ex = []
        for g in N["gols"]:
            a = kb2.get((g["partida_id"], g["minuto"], g["clube"]))
            if a and (a["tipo"] != g["tipo"] or a["jogador"] != g["jogador"]):
                mt[(a["tipo"], g["tipo"], "nome" if a["jogador"] != g["jogador"] else "")] += 1
                if len(ex) < 25:
                    ex.append(f"{g['partida_id']} {g['minuto']}' {g['clube']}: {a['jogador']!r}/{a['tipo']} -> {g['jogador']!r}/{g['tipo']}")
        o.append("  gols que existiam e mudaram (tipo antigo, novo, nome): " + str(mt.most_common()))
        for e in ex:
            o.append("      " + e)
        txt = "\n".join(o)
        (Path(__file__).parent / f"regressao_{slug}.txt").write_text(txt, encoding="utf-8")
        print(f"{slug}: {len(txt.splitlines())} linhas")


if __name__ == "__main__":
    main()
