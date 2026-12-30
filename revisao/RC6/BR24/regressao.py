"""Regressão RC6 BR24: base (6121ddd97; ou outra pela variável BASE_RC6) contra fa589a5a9, 7 estaduais.

Uso (da raiz do projeto): python revisao/RC6/BR24/regressao.py > revisao/RC6/BR19/regressao.txt
Só leitura (git show).
"""
import csv, io, subprocess, sys, collections, re

import os
BASE = os.environ.get("BASE_RC6", "6121ddd97")
if os.environ.get("SLUGS_RC6"):
    pass
NOVO = os.environ.get("NOVO_RC6", "f0a64d701")
SLUGS0 = ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]
SLUGS = os.environ["SLUGS_RC6"].split(",") if os.environ.get("SLUGS_RC6") else SLUGS0


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}"
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True)
        if r.returncode:
            return []
        txt = r.stdout.decode("utf-8")
    else:
        return ler(slug, arq, NOVO)
    return list(csv.DictReader(io.StringIO(txt)))


def chave_jogo(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])


def resumo_part(ps):
    d = collections.defaultdict(lambda: [0, 0, 0])
    for p in ps:
        t = d[p["temporada"]]
        t[0] += 1
        try:
            t[1] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            t[2] += 1
    return d


def main():
    out = sys.stdout
    for slug in SLUGS:
        print(f"\n##################### {slug}", file=out)
        # edicoes
        eo = {r["temporada"]: r for r in ler(slug, "edicoes.csv", BASE)}
        en = {r["temporada"]: r for r in ler(slug, "edicoes.csv")}
        print(f"edições: {len(eo)} -> {len(en)}", file=out)
        for t in sorted(set(eo) | set(en)):
            a, b = eo.get(t), en.get(t)
            if not a or not b:
                print(f"  EDIÇÃO {'nova' if b else 'sumiu'}: {t}", file=out)
                continue
            for c in ("campeao", "vice", "co_campeao", "oficial", "num_clubes", "nome_oficial", "ano_inicio", "ano_fim", "formato"):
                if a.get(c) != b.get(c):
                    print(f"  {t} {c}: {a.get(c)!r} -> {b.get(c)!r}", file=out)
            if a.get("observacao") != b.get("observacao"):
                print(f"  {t} observacao mudou: +{b.get('observacao','')[len(a.get('observacao','')):][:200]!r}" if b.get('observacao','').startswith(a.get('observacao',''))
                      else f"  {t} observacao: {a.get('observacao','')[:150]!r} -> {b.get('observacao','')[:250]!r}", file=out)
        # classificação
        co = collections.defaultdict(list); cn = collections.defaultdict(list)
        for r in ler(slug, "classificacao_final.csv", BASE): co[r["temporada"]].append(r)
        for r in ler(slug, "classificacao_final.csv"): cn[r["temporada"]].append(r)
        print("classificação:", file=out)
        for t in sorted(set(co) | set(cn)):
            a = sorted(co.get(t, []), key=lambda r: int(r["posicao"] or 999))
            b = sorted(cn.get(t, []), key=lambda r: int(r["posicao"] or 999))
            top_a = [r["clube"] for r in a[:3]]; top_b = [r["clube"] for r in b[:3]]
            if top_a != top_b:
                print(f"  {t} pódio: {top_a} -> {top_b}", file=out)
            ra = sorted(r["clube"] for r in a if r["situacao"] == "rebaixado")
            rb = sorted(r["clube"] for r in b if r["situacao"] == "rebaixado")
            if ra != rb:
                print(f"  {t} rebaixados: {ra} -> {rb}", file=out)
            aa = {r["clube"]: r["ajuste_pontos"] for r in a if r["ajuste_pontos"] not in ("", "0")}
            ab = {r["clube"]: r["ajuste_pontos"] for r in b if r["ajuste_pontos"] not in ("", "0")}
            if aa != ab:
                print(f"  {t} ajustes: {aa} -> {ab}", file=out)
            oa = [r["clube"] for r in a]; ob = [r["clube"] for r in b]
            if set(oa) != set(ob):
                print(f"  {t} clubes classif: -{sorted(set(oa)-set(ob))} +{sorted(set(ob)-set(oa))}", file=out)
            elif oa != ob and top_a == top_b:
                difs = [(i + 1, x, y) for i, (x, y) in enumerate(zip(oa, ob)) if x != y]
                print(f"  {t} ordem: {difs}", file=out)
            sa = {r["clube"]: r["situacao"] for r in a}; sb = {r["clube"]: r["situacao"] for r in b}
            for c in sorted(set(sa) & set(sb)):
                if sa[c] != sb[c] and "rebaixado" not in (sa[c], sb[c]):
                    print(f"  {t} situação {c}: {sa[c]} -> {sb[c]}", file=out)
        # partidas
        po = ler(slug, "partidas.csv", BASE); pn = ler(slug, "partidas.csv")
        ro, rn = resumo_part(po), resumo_part(pn)
        print(f"partidas: {len(po)} -> {len(pn)}", file=out)
        for t in sorted(set(ro) | set(rn)):
            if ro.get(t) != rn.get(t):
                print(f"  {t} jogos/gols/sem-data: {ro.get(t)} -> {rn.get(t)}", file=out)
        # casamento por temporada + clubes (multiconjunto) + data
        def idx(ps):
            d = collections.defaultdict(list)
            for p in ps:
                d[(p["temporada"], p["mandante"], p["visitante"])].append(p)
            return d
        io_, in_ = idx(po), idx(pn)
        campos = ("data", "fase", "gols_mandante", "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial")
        for k in sorted(set(io_) | set(in_)):
            a = sorted(io_.get(k, []), key=lambda p: p["data"]); b = sorted(in_.get(k, []), key=lambda p: p["data"])
            # casa iguais primeiro
            sa = [tuple(p[c] for c in campos) for p in a]; sb = [tuple(p[c] for c in campos) for p in b]
            ra = list(sa); rb = list(sb)
            for x in sa:
                if x in rb:
                    rb.remove(x); ra.remove(x)
            if not ra and not rb:
                continue
            # casa pelo mesmo dia / mesmo placar
            pares = []
            for x in list(ra):
                cand = [y for y in rb if y[0] == x[0] and x[0]] or [y for y in rb if y[2:4] == x[2:4]]
                if cand:
                    y = cand[0]; rb.remove(y); ra.remove(x); pares.append((x, y))
            for x, y in pares:
                difs = [f"{c}:{u!r}->{v!r}" for c, u, v in zip(campos, x, y) if u != v]
                print(f"  MUDOU {k[0]} {k[1]} x {k[2]} [{x[0]}]: {'; '.join(difs)}", file=out)
            for x in ra:
                print(f"  SAIU {k[0]} {k[1]} x {k[2]} {x}", file=out)
            for y in rb:
                print(f"  ENTROU {k[0]} {k[1]} x {k[2]} {y}", file=out)
        # partida_id que mudaram de jogo
        ido = {p["id"]: p for p in po}; idn = {p["id"]: p for p in pn}
        trocou = [i for i in ido if i in idn and (ido[i]["mandante"], ido[i]["visitante"], ido[i]["temporada"]) != (idn[i]["mandante"], idn[i]["visitante"], idn[i]["temporada"])]
        print(f"  partida_id com outro jogo: {len(trocou)} {trocou[:15]}", file=out)
        print(f"  ids sumidos: {sorted(set(ido)-set(idn))[:30]} novos: {sorted(set(idn)-set(ido))[:30]}", file=out)
        obsm = [i for i in ido if i in idn and ido[i]["observacao"] != idn[i]["observacao"]]
        print(f"  observação de partida mudou: {len(obsm)}", file=out)
        for i in obsm[:40]:
            print(f"    {i} {idn[i]['mandante']} x {idn[i]['visitante']}: {ido[i]['observacao'][:90]!r} -> {idn[i]['observacao'][:160]!r}", file=out)
        # gols
        go = ler(slug, "gols.csv", BASE); gn = ler(slug, "gols.csv")
        def gres(gs):
            c = collections.Counter(g["tipo"] for g in gs)
            return len(gs), dict(c), sum(1 for g in gs if not g["jogador"]), sum(1 for g in gs if "?" in g["jogador"] or "�" in g["jogador"] or "Ã" in g["jogador"] or "/OG" in g["jogador"].upper())
        print(f"gols (n, tipos, sem jogador, com ?/U+FFFD/Ã/OG): {gres(go)} -> {gres(gn)}", file=out)
        # artilheiros
        ao = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(slug, "artilheiros.csv", BASE)}
        an = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(slug, "artilheiros.csv")}
        for x in sorted(ao - an): print(f"  artilheiro SAIU {x}", file=out)
        for x in sorted(an - ao): print(f"  artilheiro ENTROU {x}", file=out)
        # clubes
        clo = {r["clube"]: r for r in ler(slug, "clubes.csv", BASE)}; cln = {r["clube"]: r for r in ler(slug, "clubes.csv")}
        for c in sorted(set(clo) - set(cln)): print(f"  clube SUMIU {c}", file=out)
        for c in sorted(set(cln) - set(clo)): print(f"  clube NOVO {c} ({cln[c]['cidade']})", file=out)
        for c in sorted(set(clo) & set(cln)):
            if clo[c]["cidade"] != cln[c]["cidade"]:
                print(f"  clube {c} cidade {clo[c]['cidade']!r} -> {cln[c]['cidade']!r}", file=out)
        # varreduras simples no atual
        print("varreduras (atual):", file=out)
        dia = collections.defaultdict(list); rep = collections.Counter()
        for p in pn:
            if p["mandante"] == p["visitante"]:
                print(f"  CLUBE x ELE MESMO {p['id']} {p['mandante']}", file=out)
            if p["data"]:
                dia[(p["data"], p["mandante"])].append(p); dia[(p["data"], p["visitante"])].append(p)
                rep[(p["data"], frozenset((p["mandante"], p["visitante"])))] += 1
                if p["data"].startswith("0000"):
                    print(f"  ANO 0000 {p['id']}", file=out)
                ano = int(p["data"][:4]); t0 = int(p["temporada"][:4])
                if not (t0 <= ano <= t0 + 1):
                    print(f"  DATA FORA {p['id']} {p['temporada']} {p['data']}", file=out)
        for k, v in rep.items():
            if v > 1: print(f"  REPETIDO {k[0]} {sorted(k[1])} x{v}", file=out)
        # 2 jogos no mesmo dia: comparar com o base
        diao = collections.defaultdict(list)
        for p in po:
            if p["data"]:
                diao[(p["data"], p["mandante"])].append(p); diao[(p["data"], p["visitante"])].append(p)
        novos2 = [k for k, v in dia.items() if len(v) > 1 and len(diao.get(k, [])) < 2]
        velhos2 = [k for k, v in dia.items() if len(v) > 1]
        print(f"  clube com 2 jogos no mesmo dia: {len(velhos2)} (novos desde {BASE}: {novos2})", file=out)
        for t, r in en.items():
            if r["vice"] and not r["campeao"]:
                print(f"  VICE SEM CAMPEÃO {t}", file=out)
        for c in cln:
            if re.fullmatch(r"\d+", c) or "�" in c or "Ã" in c:
                print(f"  NOME QUEBRADO {c!r}", file=out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
