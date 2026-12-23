"""Correções e casos especiais da liga das Maldivas, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- JOGO_CORRIGE: jogos do ogol com o mando, o placar ou a data errados: chave (temporada, data no ogol, mandante e
  visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- VICE: o vice que não sai da tabela: temporada -> (vice, motivo).
- PUNICAO: os pontos tirados na tabela, com o motivo: (temporada, clube) -> motivo.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {}
OGOL_CORRIGE: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2025-12-11", "Maziya", "Club Green Streets"): {
        "mandante": "Club Green Streets", "visitante": "Maziya", "gm": 1, "gv": 2,
        "motivo": "o ogol dá o Maziya como mandante nos dois jogos do par (9-0 em 25/10 e 2-1 em 11/12); a tabela de "
                  "confrontos da RSSSF (Green Streets 1-2 Maziya) e a caixa de jogo da Wikipédia de 11/12 dão o Green "
                  "Streets como mandante deste jogo"},
    ("2025/26", "2026-02-05", "New Radiant", "Club Green Streets"): {
        "gm": 2, "gv": 0, "awd": True,
        "motivo": "o ogol dá 3-0; o Green Streets não se apresentou na última rodada e perdeu por W.O., 2-0 (o artigo do "
                  "clube na Wikipédia: \"failed to fulfill their fixture against New Radiant, resulting in a 2-0 forfeit "
                  "loss\"; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 2-0, e a tabela da RSSSF "
                  "fecha com ele)"},
    ("2025/26", "2026-02-06", "Maziya", "Odi Sports Club"): {
        "gm": 1, "gv": 0,
        "motivo": "o ogol dá 2-0; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 1-0, e a tabela da "
                  "RSSSF fecha com ele"},
    ("2025/26", "2025-10-02", "Odi Sports Club", "Victory Sports Club"): {
        "gm": 3, "gv": 2,
        "motivo": "o ogol dá 3-1; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia (com os 5 autores) dão "
                  "3-2, e a tabela da RSSSF fecha com ele"},
}
# rodadas em que a data da RSSSF está errada e vale a da caixa de jogo da Wikipédia (o mesmo par e o mesmo placar):
# temporada -> (da rodada, até a rodada, motivo)
DATA_CAIXA: dict = {
    "2015": (3, 6, "as datas da RSSSF das rodadas 3 a 6 estão uma ou duas rodadas atrasadas: a rodada 3 da RSSSF tem as "
                   "datas da rodada 5 das caixas (21 a 24/06), e a rodada 6 fica de 12 a 16/07; as caixas de jogo da "
                   "Wikipédia dão a data de cada jogo com o relatório do jogo (Sun Online e Maldives Soccer), de 18/05 a "
                   "01/07, na ordem das rodadas, e a rodada 7 das duas fontes começa em 17/10"),
}
TABELA_RSSSF: dict = {
    "2014": "a tabela da Wikipédia dá ao Victory Sports Club 8-2-9 (26 pontos) na classificação final, com os mesmos 30-33 "
            "gols; a da RSSSF, 7-2-10 (23 pontos), que fecha com os jogos dela; sem as caixas de jogo da liga, ficam os da "
            "RSSSF (a ordem dos 6 do playoff do título é a mesma nas duas)",
    "2016": "a matriz da Wikipédia dá um New Radiant 1-2 TC Sports Club que a RSSSF não tem (os três jogos do par na RSSSF: "
            "TC 2-0 New Radiant e mais dois, que casam com a matriz); a tabela da RSSSF fecha com os jogos dela e é igual "
            "à da Wikipédia: fica a RSSSF",
    "2018": "o ogol só tem 34 dos 73 jogos (e dá o Maziya x B. Fehendhoo e o Club Eagles x Nilandhoo SC com o mando "
            "trocado); as caixas da Wikipédia dão outro placar em 4 jogos (Club Eagles 2-2 Maziya em 29/06, 3-2 na caixa; "
            "B. Fehendhoo 0-3 TC Sports Club em 04/07, 3-0 na caixa; Maziya 0-1 New Radiant em 09/07, 1-0 na caixa; TC "
            "Sports Club 3-4 Club Eagles em 30/11, 4-4 na caixa) e a tabela da Wikipédia dá ao TC Sports Club 53 gols pró "
            "(52 na RSSSF); ficam os da RSSSF, que fecham a tabela dela (o 2-2 de 29/06 também no ogol)",
    "2023": "o ogol dá Club Eagles 0-0 Maziya (19/12) e a RSSSF 0-1, que fecha a tabela dela e a da Wikipédia: fica a "
            "RSSSF; os 8 jogos dados dos que desistiram (Club Valencia e Club Green Streets) ficam sem data (\"not "
            "played\")",
    "2025/26": "a matriz da Wikipédia repete a tabela de confrontos da RSSSF, menos 4 casas com outro placar (Buru Sports "
               "Club x TC Sports Club 3-0, Club Green Streets x Club Eagles 2-3, Club Valencia x Club Eagles 0-3 e TC "
               "Sports Club x New Radiant 5-0), que nenhum jogo do par tem no ogol, nas caixas de jogo e na tabela de "
               "confrontos da RSSSF (que fecha a tabela dela): erros da matriz",
}
VICE: dict = {}
PUNICAO: dict = {}
