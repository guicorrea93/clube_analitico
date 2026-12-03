"""Comparador genérico: jogos de uma fonte independente x jogos do banco (mesma competição e temporada).
Os nomes da fonte são casados com os clubes do banco por votação (data + placar + mando; sem data, placar + mando).
Uso como módulo: comparar(slug, temporada, jogos_fonte) -> dict com contagens e listas de diferenças.
jogos_fonte: lista de (data 'AAAA-MM-DD' ou None, mandante_fonte, visitante_fonte, gm, gv)."""
import sqlite3
from collections import Counter, defaultdict

c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
NOME = dict(c.execute("select clube_id, nome from clube"))


def jogos_banco(slug, temporada):
    return [dict(zip(("data", "m", "v", "gm", "gv", "fase", "esp", "obs"), r)) for r in c.execute(
        """select p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, f.nome, p.resultado_especial, p.observacao
        from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) left join fase f using(fase_id)
        where co.slug=? and e.temporada=?""", (slug, temporada))]


def casar_nomes(fonte, banco):
    voto = defaultdict(Counter)
    idx = defaultdict(list)
    for b in banco:
        idx[(b["data"], b["gm"], b["gv"])].append(b)
    for d, h, a, gh, ga in fonte:
        for b in idx.get((d, gh, ga), []):
            voto[h][b["m"]] += 2; voto[a][b["v"]] += 2
    # segunda passada sem data (placar + mando), pondera menos
    idx2 = defaultdict(list)
    for b in banco:
        idx2[(b["gm"], b["gv"])].append(b)
    for d, h, a, gh, ga in fonte:
        for b in idx2.get((gh, ga), []):
            voto[h][b["m"]] += 0.05; voto[a][b["v"]] += 0.05
    mapa, usados = {}, set()
    for n, cnt in sorted(voto.items(), key=lambda kv: -max(kv[1].values())):
        for cl, _ in cnt.most_common():
            if cl not in usados:
                mapa[n] = cl; usados.add(cl); break
    return mapa


def comparar(slug, temporada, fonte, mapa_fixo=None):
    banco = jogos_banco(slug, temporada)
    mapa = casar_nomes(fonte, banco)
    if mapa_fixo:
        mapa.update(mapa_fixo)
    por_par = defaultdict(list)
    for b in banco:
        por_par[(b["m"], b["v"])].append(b)
    res = {"temporada": temporada, "fonte": len(fonte), "banco": len(banco), "casados": 0, "placar_ok": 0, "data_ok": 0,
           "data_comparada": 0, "dif_placar": [], "dif_data": [], "sem_par": [], "mapa": {k: NOME[v] for k, v in mapa.items()}}
    for d, h, a, gh, ga in fonte:
        m, v = mapa.get(h), mapa.get(a)
        cand = por_par.get((m, v), [])
        if not cand:
            res["sem_par"].append((d, h, a, gh, ga)); continue
        b = min(cand, key=lambda x: (x["data"] != d, (x["gm"], x["gv"]) != (gh, ga)))
        res["casados"] += 1
        if (b["gm"], b["gv"]) == (gh, ga) or (b["esp"] and b["esp"] in ("awd", "wo")):
            res["placar_ok"] += 1
        else:
            res["dif_placar"].append((d, NOME[m], NOME[v], f"fonte {gh}-{ga}", f"banco {b['gm']}-{b['gv']}", b["data"], b["esp"] or ""))
        if d and b["data"]:
            res["data_comparada"] += 1
            if d == b["data"]:
                res["data_ok"] += 1
            else:
                res["dif_data"].append((NOME[m], NOME[v], f"fonte {d}", f"banco {b['data']}"))
    return res


def imprimir(r, max_lin=15):
    print(f"== {r['temporada']}: fonte {r['fonte']} jogos, banco {r['banco']}; casados {r['casados']}; placar ok {r['placar_ok']}; "
          f"data ok {r['data_ok']}/{r['data_comparada']}; sem par {len(r['sem_par'])}")
    for x in r["dif_placar"][:max_lin]: print("   PLACAR", *x)
    for x in r["dif_data"][:max_lin]: print("   DATA", *x)
    if len(r["dif_data"]) > max_lin: print(f"   ... +{len(r['dif_data']) - max_lin} datas")
    for x in r["sem_par"][:5]: print("   SEM PAR", *x)
