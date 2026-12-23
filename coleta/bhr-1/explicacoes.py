"""Correções e casos especiais da liga do Bahrein, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("East Riffa   abd Muharraq      [abandoned at 0-2 in 77']",
                     "East Riffa   0-2 Muharraq      [abandoned at 0-2 in 77'; result stood]",
                     "Championship Playoff, grupo A, 6ª rodada: o jogo abandonado aos 77 minutos com 0-2 conta na tabela da "
                     "RSSSF com esse placar (Muharraq 6 jogos, 4-2-0, 15-8; East Riffa 6 jogos, 3-1-2, 11-8; sem ele os "
                     "dois ficam com 5 jogos e 2 gols a menos): o resultado foi mantido"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {
    ("2025/26", "2025-10-05", "Al-Khaldiya", "Al-Najma de Manama"): {
        "gm": 3, "gv": 0, "data": None,
        "motivo": "o ogol põe o jogo da 11ª rodada (os outros dessa rodada são de 8 a 10/01/2026) em 05/10/2025, às 13:00 e "
                  "com 1-3, o dia, a hora e o placar do Al-Khaldiya 1-3 Malkiya da 4ª rodada (cópia); a matriz de "
                  "resultados da Wikipédia dá 3-0, que fecha a tabela da RSSSF; a data não é conhecida"},
}
# temporadas retomadas no ano seguinte (2019/20: parada em março de 2020 pela covid-19; as rodadas 12 a 18 foram de
# agosto a outubro de 2020, e a página da RSSSF não diz o ano): temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {
    "2019/20": (12, "a temporada parou em março de 2020 pela covid-19 e as rodadas 12 a 18 foram jogadas de 7/8 a "
                    "19/10/2020 (a página da RSSSF dá as datas sem o ano; a matriz da Wikipédia e o ogol, até março, "
                    "conferem os placares)"),
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1999/00": "a tabela da 1ª fase da RSSSF dá 11 pontos ao Qalali com 2 vitórias, 4 empates e 4 derrotas (seriam 10; os "
               "jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com \"1 bonus point?\"; fica o "
               "número da RSSSF, sem explicação",
    "2011/12": "a RSSSF só tem a tabela; a matriz de resultados da Wikipédia tem 86 dos 90 jogos (faltam Al-Hidd x Manama "
               "Club, Al-Hidd x Al-Ahli de Manama, Al-Hala x Al-Ahli de Manama e Al-Hala x East Riffa). Pela tabela da "
               "RSSSF os quatro seriam 1-0, 0-0, 3-1 e 0-1, mas o Al-Hala não fecha (faltariam 1 gol pró e 1 contra) e o "
               "Busaiteen tem nos 86 jogos 1 gol pró e 1 contra a mais que na tabela: há ao menos um placar da matriz "
               "diferente do da RSSSF, e os quatro jogos ficam de fora (a tabela da Wikipédia também difere da da RSSSF "
               "em 3 clubes)",
    "2007/08": "a RSSSF dá 56 pontos ao Al-Muharraq com 16 vitórias, 4 empates e 2 derrotas (seriam 52; os jogos fecham "
               "com as vitórias, os empates e os gols); a Wikipédia copia com \"+4?\"; fica o número da RSSSF, sem "
               "explicação (o título não muda: o 2º tem 42)",
}
