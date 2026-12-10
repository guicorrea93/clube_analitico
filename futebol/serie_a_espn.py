"""Acrescenta ao db/brasileirao.db uma temporada da Série A pela ESPN, enquanto o conjunto do adaoduque (data/jogos.csv,
gols.csv, cartoes.csv: a fonte de 2003 a 2025, lida por criar_banco_brasileirao.py) não tem o ano.

- jogos, estádio, gols e cartões: placar diário da ESPN (liga "bra.1"), um dia por vez, como na Série B
  (serie_b/espn.py); guardado em data/serie_a/espn/serie_a_{ano}.json;
- rodada oficial: calendário do ogol (serie_b/ogol.py), guardado em data/serie_a/ogol/serie_a_{ano}.json; o placar do
  ogol confere o da ESPN, jogo a jogo;
- classificação por rodada: a mesma conta do criar_banco_brasileirao.py; a classificação final sai da última rodada e,
  na migração (futebol/migrar_brasileirao.py), a tabela oficial da Wikipédia en (futebol/oficial_serie_a.py) vale sobre ela.

Gols só nos jogos em que os lances da ESPN fecham com o placar (a ESPN às vezes repete um lance; achado SB-011).
Refazer o banco do zero (criar_banco_brasileirao.py --reset) apaga a temporada: rodar este script de novo depois.

Uso: python futebol/serie_a_espn.py 2026        (rodar de novo substitui o ano; os downloads ficam guardados)
"""
from __future__ import annotations

import json
import re
import sqlite3
import sys
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "serie_b"))
sys.path.insert(0, str(RAIZ))
import espn  # noqa: E402
import ogol  # noqa: E402

DB = RAIZ / "db" / "brasileirao.db"
PASTA_ESPN = RAIZ / "data" / "serie_a" / "espn"
PASTA_OGOL = RAIZ / "data" / "serie_a" / "ogol"
OGOL_EDICAO = {2026: 210277}   # ogol, página da competição "brasileirao" (lista de edições)
# nome na ESPN -> nome no dim_clube (o do adaoduque, sem acento); os outros são iguais
NOME_ESPN = {"Atlético-MG": "Atletico-MG", "Botafogo": "Botafogo-RJ", "Grêmio": "Gremio", "Red Bull Bragantino": "Bragantino",
             "São Paulo": "Sao Paulo", "Vasco da Gama": "Vasco", "Vitória": "Vitoria", "Athletico Paranaense": "Athletico-PR"}
# nome no ogol -> nome na ESPN, quando diferem
NOME_OGOL = {"Atlético Mineiro": "Atlético-MG", "Athletico Paranaense": "Athletico-PR", "Athletico": "Athletico-PR",
             "Vasco": "Vasco da Gama", "RB Bragantino": "Red Bull Bragantino", "Bragantino": "Red Bull Bragantino"}
TIPO_GOL = {"contra": "Gol Contra", "penalti": "Penalti", "normal": "Normal"}


def baixar_espn(ano: int) -> list[dict]:
    f = PASTA_ESPN / f"serie_a_{ano}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    espn.URL = espn.URL.replace("/bra.2/", "/bra.1/")
    espn.JANELA[ano] = (date(ano, 1, 1), date(ano, 12, 31))
    jogos = espn.baixar(ano)
    PASTA_ESPN.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
    return jogos


def baixar_ogol(ano: int) -> list[dict]:
    f = PASTA_OGOL / f"serie_a_{ano}.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    ogol.EDICOES = {ano: OGOL_EDICAO[ano]}
    ogol.CACHE = RAIZ / "data" / "cache" / "ogol_serie_a"
    jogos = ogol.calendario(ano)
    PASTA_OGOL.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
    return jogos


def minuto(txt: str | None) -> int | None:
    m = re.match(r"(\d+)", txt or "")
    return int(m.group(1)) if m else None


def importar(ano: int) -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    es = [j for j in baixar_espn(ano) if j["situacao"] == "STATUS_FULL_TIME"]
    og = [o for o in baixar_ogol(ano) if o["gols_mandante"] is not None]
    con = sqlite3.connect(DB)
    clube = {}
    for n in {j[k] for j in es for k in ("mandante", "visitante")}:
        r = con.execute("SELECT clube_id FROM dim_clube WHERE nome = ?", (NOME_ESPN.get(n, n),)).fetchone()
        if not r:
            raise SystemExit(f"clube da ESPN sem dim_clube: {n} (pôr em NOME_ESPN)")
        clube[n] = r[0]
    pares = Counter((j["mandante"], j["visitante"]) for j in es)
    if len(es) != len(clube) * (len(clube) - 1) or max(pares.values()) > 1:
        raise SystemExit(f"{ano}: {len(es)} jogos encerrados para {len(clube)} clubes (turno e returno pede {len(clube) * (len(clube) - 1)})")
    # rodada e conferência do placar pelo ogol (o par mandante-visitante é único nos pontos corridos)
    por_par = {}
    for o in og:
        m, v = NOME_OGOL.get(o["mandante"], o["mandante"]), NOME_OGOL.get(o["visitante"], o["visitante"])
        if m not in clube or v not in clube:
            raise SystemExit(f"clube do ogol sem casar: {o['mandante']} x {o['visitante']} (pôr em NOME_OGOL)")
        por_par[(m, v)] = o
    dif = [(j["mandante"], j["gols_mandante"], j["gols_visitante"], j["visitante"], por_par.get((j["mandante"], j["visitante"])))
           for j in es if (o := por_par.get((j["mandante"], j["visitante"]))) is None or o["rodada"] is None
           or (int(j["gols_mandante"]), int(j["gols_visitante"])) != (o["gols_mandante"], o["gols_visitante"])]
    if dif:
        raise SystemExit(f"{ano}: {len(dif)} jogos sem rodada no ogol ou com placar diferente: {dif[:5]}")

    # apaga o ano (o script pode rodar de novo)
    for t in ("fato_gol", "fato_cartao", "fato_stats_time", "fato_classificacao_rodada", "fato_classificacao_final_nacional"):
        con.execute(f"DELETE FROM {t} WHERE temporada_id = ?", (ano,))
    con.execute("DELETE FROM fato_partida WHERE temporada_id = ?", (ano,))
    con.execute("DELETE FROM dim_edicao_nacional WHERE temporada_id = ?", (ano,))
    con.execute("DELETE FROM dim_temporada WHERE temporada_id = ?", (ano,))

    (comp,) = con.execute("SELECT competicao_id FROM dim_competicao WHERE divisao = 1").fetchone()
    local = lambda j: datetime.strptime(j["data_hora"][:16], "%Y-%m-%dT%H:%M") - timedelta(hours=3)   # a ESPN dá a hora em UTC
    datas = sorted(local(j).strftime("%Y-%m-%d") for j in es)
    con.execute("INSERT INTO dim_temporada (temporada_id, competicao_id, data_inicio, data_fim, num_clubes, num_rodadas, num_jogos) VALUES (?,?,?,?,?,?,?)",
                (ano, comp, datas[0], datas[-1], len(clube), max(o["rodada"] for o in por_par.values()), len(es)))
    jogador = lambda nome: (con.execute("INSERT OR IGNORE INTO dim_jogador (nome) VALUES (?)", (nome,)),
                            con.execute("SELECT jogador_id FROM dim_jogador WHERE nome = ?", (nome,)).fetchone()[0])[1]
    (prox,) = con.execute("SELECT coalesce(max(partida_id), 0) + 1 FROM fato_partida").fetchone()
    partidas, sem_autor = [], 0
    for j in sorted(es, key=lambda j: j["data_hora"]):
        o = por_par[(j["mandante"], j["visitante"])]
        m, v, gm, gv = clube[j["mandante"]], clube[j["visitante"]], int(j["gols_mandante"]), int(j["gols_visitante"])
        arena = None
        if j["estadio"]:
            con.execute("INSERT OR IGNORE INTO dim_arena (nome) VALUES (?)", (j["estadio"],))
            (arena,) = con.execute("SELECT arena_id FROM dim_arena WHERE nome = ?", (j["estadio"],)).fetchone()
        uf = lambda c: con.execute("SELECT uf FROM dim_clube WHERE clube_id = ?", (c,)).fetchone()[0]
        pid, prox = prox, prox + 1
        con.execute("""INSERT INTO fato_partida (partida_id, temporada_id, competicao_id, rodada, data, hora, mandante_id, visitante_id, arena_id,
                       gols_mandante, gols_visitante, vencedor_id, uf_mandante, uf_visitante) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (pid, ano, comp, o["rodada"], local(j).strftime("%Y-%m-%d"), local(j).strftime("%H:%M"), m, v, arena, gm, gv,
                     m if gm > gv else v if gv > gm else None, uf(m), uf(v)))
        partidas.append((pid, ano, o["rodada"], m, v, gm, gv))
        lado_id = {"home": m, "away": v}
        gols = [l for l in j["lances"] if l["gol"]]
        por_lado = Counter(l["lado"] for l in gols)
        if gols and por_lado == Counter({"home": gm, "away": gv}) - Counter() and all(l["jogadores"] for l in gols):
            for l in gols:   # o lado do lance é o do clube que ganhou o gol (no gol contra também, como no adaoduque)
                tipo = "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"
                con.execute("INSERT INTO fato_gol (partida_id, temporada_id, rodada, clube_id, jogador_id, minuto, tipo) VALUES (?,?,?,?,?,?,?)",
                            (pid, ano, o["rodada"], lado_id[l["lado"]], jogador(l["jogadores"][0]), minuto(l["minuto"]), TIPO_GOL[tipo]))
        elif gm + gv:
            sem_autor += 1
        for l in j["lances"]:
            if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_id and l["jogadores"]:
                con.execute("INSERT INTO fato_cartao (partida_id, temporada_id, rodada, clube_id, jogador_id, tipo, minuto) VALUES (?,?,?,?,?,?,?)",
                            (pid, ano, o["rodada"], lado_id[l["lado"]], jogador(l["jogadores"][0]), "Vermelho" if l["vermelho"] else "Amarelo",
                             minuto(l["minuto"])))
    # classificação por rodada: a conta do criar_banco_brasileirao.py
    import pandas as pd
    from criar_banco_brasileirao import calcular_classificacao
    df = pd.DataFrame(partidas, columns=["partida_id", "temporada_id", "rodada", "mandante_id", "visitante_id", "gols_mandante", "gols_visitante"])
    tab = calcular_classificacao(df)
    con.executemany("""INSERT INTO fato_classificacao_rodada (temporada_id, rodada, clube_id, posicao, pontos, jogos, vitorias, empates, derrotas,
                       gols_pro, gols_contra, saldo_gols, aproveitamento, pontos_mand, pontos_vis, jogos_mand, jogos_vis, zona)
                       VALUES (""" + ",".join(["?"] * 18) + ")", tab.itertuples(index=False, name=None))
    # edição e classificação final (última rodada; a tabela oficial entra na migração)
    obs = "classificação final pela última rodada (ESPN); a tabela oficial (Wikipédia en) vale na migração"
    fonte = "ESPN (jogos, gols e cartões) + ogol (rodada e conferência do placar)"
    (eid,) = con.execute("SELECT coalesce(max(edicao_nacional_id), 0) + 1 FROM dim_edicao_nacional").fetchone()
    con.execute("""INSERT INTO dim_edicao_nacional (edicao_nacional_id, edicao_id, temporada_id, competicao_nome, tipo, fonte_principal, observacao,
                   num_clubes, pontos_vitoria) VALUES (?,?,?,?,?,?,?,?,?)""", (eid, str(ano), ano, "Campeonato Brasileiro", "brasileirao", fonte, obs, len(clube), 3))
    ult = int(tab["rodada"].max())
    for _, r in tab[tab["rodada"] == ult].iterrows():
        con.execute("INSERT INTO fato_classificacao_final_nacional (edicao_nacional_id, temporada_id, clube_id, posicao, fonte, observacao) VALUES (?,?,?,?,?,?)",
                    (eid, ano, int(r["clube_id"]), int(r["posicao"]), fonte, obs))
    con.commit()
    ng = con.execute("SELECT count(*) FROM fato_gol WHERE temporada_id = ?", (ano,)).fetchone()[0]
    nc = con.execute("SELECT count(*) FROM fato_cartao WHERE temporada_id = ?", (ano,)).fetchone()[0]
    lider = con.execute("""SELECT c.nome, f.pontos FROM fato_classificacao_rodada f JOIN dim_clube c USING (clube_id)
                           WHERE f.temporada_id = ? AND f.rodada = ? AND f.posicao = 1""", (ano, ult)).fetchone()
    print(f"{ano}: {len(es)} jogos, {sum(p[5] + p[6] for p in partidas)} gols ({ng} com autor; {sem_autor} jogos sem autor), "
          f"{nc} cartões, {ult} rodadas, 1º {lider[0]} ({lider[1]} pontos)")
    con.close()


if __name__ == "__main__":
    for a in [int(x) for x in sys.argv[1:]]:
        importar(a)
