"""Correções e explicações da coleta do campeonato da Guiné Equatorial, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# 2023: os dois jogos da última rodada da liguilla que a página deixa sem resultado ("Deportivo Mongomo  -  Fundación Bata",
# "Deportivo Unidad  -  Leones Vegetarianos") estão no ogol (edição 184188, 31/05/2023): entram com a fonte
EXTRAS: dict[str, list[dict]] = {
    "2023": [
        {"mandante": "Deportivo Mongomo", "visitante": "Fundación Bata", "gm": 0, "gv": 0, "fase": "Fase final",
         "rodada": 5, "data": "2023-05-31", "base": "ogol", "fonte_id": "ogol:9975461",
         "obs": "jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)"},
        {"mandante": "Deportivo Unidad", "visitante": "Leones Vegetarianos", "gm": 0, "gv": 0, "fase": "Fase final",
         "rodada": 5, "data": "2023-05-31", "base": "ogol", "fonte_id": "ogol:9975462",
         "obs": "jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)"},
    ],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2010: "Lavis FC de Ekuku  0-10 Sony de  Elá Nguema": o espaço duplo partia o nome do visitante ("Sony de" e uma nota
    # "Elá Nguema")
    ("eqguinea2010", 41): ("Sony de  Elá Nguema", "Sony de Elá Nguema", "espaço duplo no meio do nome do visitante"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2003: "Real Boncoro de Kogo  1-0 Akonanguí FC (or Nato de Akurema?)": a página não sabe quem foi o adversário
    ("2003", "eqguinea03:24"): {"descartar": True, "motivo": "a página não sabe quem foi o adversário do Real Boncoro de "
                                                             "Kogo (\"Akonanguí FC (or Nato de Akurema?)\"): fica de fora"},
}
# 2016/17: os seis clubes desclassificados depois da 2ª rodada por não comparecerem ("Akonanguí FC, Deportivo Mongomo and
# Dragón FC disqualified and relegated and replaced by Atlético Bata, Estrellas del Futuro and Real Bumudi"; o mesmo na
# Insular com Deportivo Ebenezer, Panther e San Pablo de Nsork): os jogos deles não contam nas tabelas (14 jogos por
# clube, com os substitutos jogando a "continuation" das rodadas 1 e 2)
_DESCL = "desclassificado e rebaixado depois da 2ª rodada (não compareceu); os resultados não contam nas tabelas"
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2016/17": [(c, _DESCL) for c in ("Akonanguí FC", "Deportivo Mongomo", "Dragón FC de Bata", "Deportivo Ebenezer",
                                      "The Panther (Luba)", "San Pablo de Nsork")],
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2000", "eqguinea00:51"): "tabela da liguilla depois da 2ª rodada: não é a final",
    ("2012", "eqguinea2012:76"): "tabela depois da 3ª rodada (de 30): não é a final",
    ("2013", "eqguinea2013:93"): "tabela da Região Continental depois da 2ª rodada (de 9): não é a final",
    ("2013", "eqguinea2013:108"): "tabela da Região Insular depois da 2ª rodada (de 9): não é a final",
    ("2016/17", "eqguinea2017:436"): ("tabela da liguilla depois da 1ª rodada, com os pontos da 1ª fase somados (\"point "
                                      "totals first stage carried over\"): não é a final"),
    ("2016/17", "eqguinea2017:472"): ("tabela da liguilla \"based on known results\" (11 dos 18 jogos), com os pontos da 1ª "
                                      "fase somados: não é a final"),
    ("2016/17", "eqguinea2017:483"): ("\"Top Final Table\" da liguilla, só com o campeão e com os pontos da 1ª fase somados "
                                      "(44): não fecha com os jogos da liguilla"),
    ("2023", "eqguinea2023:246"): "tabela da Região Continental depois da 7ª rodada (de 14): não é a final",
    ("2023", "eqguinea2023:333"): "tabela da liguilla depois da 4ª rodada (de 5): não é a final",
}
EXPLICACOES: dict[str, list[str]] = {
    "2014": ["A página dá o artilheiro (\"Topscorer: 14 Marc Kawale (Sony de Ela Nguema)\"), mas não há segunda fonte: fica "
             "fora do pacote (só artilheiros com duas fontes)."],
    "2016/17": ["Divergência que fica (sem terceira fonte): Racing de Micomeseng x Real Bumudi, da 3ª rodada (\"[later]\", "
                "sem data), está 0-1 na página; a tabela da Região Continental fecha com o placar invertido (1-0 para o "
                "Racing).",
                "A liguilla só tem 11 dos 18 jogos e a página não dá a classificação final (só o campeão, Leones "
                "Vegetarianos, com 44 pontos somados aos da 1ª fase): a ordem do 2º ao 6º sai das tabelas da 1ª fase e o "
                "vice fica vazio."],
    "2023": ["A ordem da liguilla sai dos 15 jogos (13 da RSSSF e 2 do ogol): Dragón 11 pontos, Deportivo Unidad 8, Cano "
             "Sport Academy 7, Leones Vegetarianos 6, Deportivo Mongomo 4 e Fundación Bata 2 (ORDEM_FINAL)."],
}
