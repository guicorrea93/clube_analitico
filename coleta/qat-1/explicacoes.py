"""Correções e casos especiais da liga do Catar, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (ano em que a temporada
  termina, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (ano em que a temporada termina, nome no ogol) ->
  {"clube": clube certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (ano em que a temporada termina, data no ogol,
  mandante e visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a
  mudar, só a observação com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    (2011, 1): ("   Al-Ahli       22   4  3 15", "12.Al-Ahli       22   4  3 15",
                "a RSSSF (qat2011) deixa o Al-Ahli sem posição, empatado em pontos com o Al-Siliya (11º): os dois jogaram o "
                "desempate do rebaixamento (\"Playoff against Relegation\"); sem o número a linha não é lida"),
}
OGOL_CORRIGE: dict = {}

_WIKI = "a tabela de resultados da Wikipédia en ({t} Qatar Stars League)"
AWD = {
    (2026, "Al-Shamal", "Qatar SC"): {
        "gm": 3, "gv": 0, "campo": (0, 2),
        "motivo": "jogo marcado \"DA\" (decisão administrativa) no calendário do ogol; " + _WIKI.format(t="2025–26") +
                  " dá 3-0 com a nota \"Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an "
                  "ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 "
                  "administrative win for Al-Shamal\" (Al Jazeera, 19/04/2026)"},
    (2026, "Qatar SC", "Al-Wakrah"): {
        "gm": 3, "gv": 0, "campo": (1, 4),
        "motivo": "jogo de 03/04/2026 marcado \"DA\" (decisão administrativa) no calendário do ogol; a tabela de resultados "
                  "da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria "
                  "Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC"},
}

JOGO_CORRIGE = {
    (2010, "2009-09-25", "Al-Kharaitiyat", "Al-Sadd"): {
        "mandante": "Al-Sadd", "visitante": "Al-Kharaitiyat",
        "motivo": "o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e " + _WIKI.format(t="2009–10") + " dão Al-Sadd "
                  "1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno)"},
    (2011, "2010-09-20", "Al-Khor", "Qatar SC"): {
        "gm": 3,
        "motivo": "o ogol dá 2-5; " + _WIKI.format(t="2010–11") + " dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a "
                  "tabela da RSSSF (a RSSSF não tem os jogos desta temporada)"},
    (2012, "2012-02-18", "Al-Gharafa", "Al-Wakrah"): {
        "gm": 2,
        "motivo": "o ogol dá 3-1; " + _WIKI.format(t="2011–12") + " dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham "
                  "com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada)"},
    (2011, "2011-02-05", "Al-Sadd", "Al-Sailiya"): {
        "motivo": "o ogol dá este jogo na rodada 12 (7 jogos; a 13 tem 5), no mesmo dia do Al-Sailiya 0-2 Al-Duhail e do "
                  "Al-Rayyan 1-1 Al-Sadd: deve ser da rodada 13, com outra data; sem outra fonte com a data (a RSSSF não tem "
                  "os jogos desta temporada), fica a do ogol"},
    (2017, "2016-11-04", "Umm Salal", "Al-Kharaitiyat"): {
        "mandante": "Al-Kharaitiyat", "visitante": "Umm Salal", "gm": 0, "gv": 2, "data": "2016-11-03",
        "motivo": "o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá "
                  "Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016"},
}
TABELA_RSSSF = {
    2004: "Os jogos da RSSSF dão ao Al-Sadd 1 gol marcado a mais (39) e ao Al-Khor 1 gol sofrido a mais (26) do que a tabela "
          "da RSSSF e a da Wikipédia en (38 e 25): deve ser um dos dois Al-Sadd x Al-Khor (2-0 em 17/10/2003, com os "
          "autores, e 3-0 em 05/02/2004, sem eles; a RSSSF dá o Al-Sadd mandante nos dois). Sem outra fonte com os jogos, "
          "ficam os da RSSSF.",
}
