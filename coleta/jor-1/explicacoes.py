"""Correções e casos especiais da liga jordaniana, com a prova de cada um.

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
- DATA_SOCCERWAY: rodadas da RSSSF com a data errada que ficam com a data do Soccerway; REBAIXADO: rebaixado que a
  tabela não marca (pendências de fonte, 25/12/2026).
- DATA_INCERTA: os jogos com o dia marcado com "?" na página da RSSSF (D-246, 30/12/2026): fica o dia, com "data incerta
  (a página: DD/MM?)"; chave (temporada, data, mandante, visitante).
- NOTA_LINHA: nota na linha da classificação final, com a prova: temporada -> {clube: nota} (2º parecer da revisão,
  30/12/2026).
- NOME_JOGADOR: a mesma pessoa com outra grafia nos autores da RSSSF: grafia da página -> (grafia que fica, prova).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2003/04", 1): ("Hussein Al-Alawna 54}", "Hussein Al-Alawna 54]",
                     "grupo do título, rodada 3: o colchete dos autores fechado com \"}\" engolia o jogo de baixo "
                     "(Al-Wahadat 1-2 Al-Faysali)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
# 2025/26 (JOR1-004, 2º parecer da revisão de 30/12/2026): o ogol põe os dois jogos na data marcada antes do adiamento;
# o transfermarkt (calendário da Jordanian Pro League, data/cache/tm-jor-1/2025.html) dá a data em que foram jogados,
# com o mesmo placar; a hora do ogol (a do dia marcado) sai
_TM = "transfermarkt, calendário JO1L 2025 (data/cache/tm-jor-1/2025.html)"
JOGO_CORRIGE: dict = {
    ("2025/26", "2025-10-31", "Al-Wehdat", "Al-Baqa'a"): {
        "data": "2026-01-20", "hora": None,
        "motivo": f"data do {_TM}: 4:2 em 20/01/2026 (rodada 9 adiada); o ogol dá 31/10/2025, o dia em que o Al-Baqa'a "
                  "jogou a rodada 10 com o Al-Sarhan"},
    ("2025/26", "2025-09-02", "Shabab Al-Ordon", "Al-Ahli de Amman"): {
        "data": "2025-09-25",
        "motivo": f"data do {_TM}: 2:0 em 25/09/2025 (rodada 8); o ogol dá 02/09/2025"},
}
AWD_SEM_GOLS: set = set()
# D-246: 1999, rodada 13 ("[Nov 4?]" em cima do jogo); o Al-Jazeera joga de novo no dia 5 e o Al-Tura também (rodada
# 14), sem 2 jogos no mesmo dia; sem outra fonte com o jogo (o ogol não tem 1999)
DATA_INCERTA = {("1999", "1999-11-04", "Al-Jazeera de Amman", "Al-Tura")}
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# rodadas da RSSSF com a data errada que ficam com a data do Soccerway (o mesmo mando e o mesmo placar; pendências de
# fonte, 25/12/2026): temporada -> {rodada: motivo}. Antes a 15 de 2012/13 ficava sem a data (SEM_DATA_RODADA).
_R14_15 = ("a RSSSF repete \"[Jan 20]\" em cada dia das rodadas 14 e 15 de 2012/13 (cada clube com dois jogos em "
           "20/01/2013); o Soccerway, que dá a mesma data da RSSSF nos outros 92 jogos com data que as duas têm, põe a 14 "
           "de 20 a 22/01 e a 15 de 25 a 28/01")
DATA_SOCCERWAY = {"2012/13": {14: _R14_15, 15: _R14_15}}
# rebaixado que a tabela não marca (a nota da linha é "Relegation Playoff"): temporada -> {clube: motivo}
REBAIXADO = {
    # 2º parecer da revisão (30/12/2026): a tabela de 1996/97 é a da Wikipédia (a da RSSSF só tem os pontos) e não lia a
    # marca da RSSSF; 2005/06, "Expelled" na RSSSF
    "1996/97": {"Kfarsoum": "RSSSF (jord97): \"9.Kfarsum 18 15 Relegated\"; Wikipédia: \"relegated = Kufrsoum\"; fora de "
                            "1997",
                "Al-Qawqazi": "RSSSF (jord97): \"10.Al Qawqazi 18 7 Relegated\"; Wikipédia: \"relegated = Al-Qawqazi\"; fora "
                              "de 1997"},
    "2005/06": {"Shabab Al-Hussein": "excluído da liga (RSSSF: \"8.Shabab Al-Hussein ... Expelled\"; Wikipédia: na lista dos "
                                     "rebaixados, \"(expelled)\"); fora de 2006/07"},
    "2010/11": {"Al-Hussein de Irbid": "perdeu a repescagem para o Kfarsoum (3-1, 25/04/2011; RSSSF: \"Hussein relegated\"; "
                                       "Wikipédia ar: rebaixado)"},
}
TABELA_RSSSF: dict = {
    "1984": "os jogos da tabela de confrontos dão ao Al-Nasr 4-9-9, 27-34 e ao Ain Karem 6-7-9, 19-28, e a tabela da RSSSF, "
            "5-8-9, 27-33 e 6-6-10, 18-28 (um dos jogos entre os dois, empatado na tabela de confrontos, vale vitória do "
            "Al-Nasr na tabela); sem outra fonte, ficam os jogos",
    "1998": "a tabela da RSSSF dá 13 jogos ao Shabab Al-Hussein com 3-4-5 (12); os jogos dão 3-5-5; a Wikipédia, 12 jogos",
    "2025/26": "três turnos (27 rodadas): cada par joga três vezes, um dos clubes duas em casa; o ogol põe o Al-Baqa'a em "
               "dois jogos em 31/10/2025 (o da 9ª rodada, adiado, e o da 10ª): o da 9ª fica com a data do transfermarkt, "
               "20/01/2026 (JOGO_CORRIGE)",
}
# 1986 (JOR1-005): o título no desempate abandonado (o jogo fica fora: não há placar dado)
NOTA_LINHA = {
    "1986": {"Al-Faisaly de Amman": "campeão num desempate com o Al-Wehdat (os dois com 25 pontos), abandonado com 2-0 para o "
                                    "Al-Faisaly no 1º tempo por briga na torcida (RSSSF: \"Faysali won championship after a "
                                    "playoff against Wahdat, which was abandoned after serious crowd disturbances with the "
                                    "score 2-0 to Faysali in the first half\"); o jogo fica fora (sem placar final)"},
}
# JOR1-009: o atacante do Al-Faisaly (RSSSF "Jeries Tadros" de 1999 a 2001, os anos com mais gols; "Jerus Tadrus" no
# desempate de 1996/97 e "Jeris Tadros" na lista de artilheiros de 1993/94; Wikipédia "Jeris Tadrus" nos três)
NOME_JOGADOR = {
    "Jerus Tadrus": ("Jeries Tadros", "a mesma pessoa (Al-Faisaly; Wikipédia: Jeris Tadrus)"),
    "Jeris Tadros": ("Jeries Tadros", "a mesma pessoa (Al-Faisaly; Wikipédia: Jeris Tadrus)"),
}
