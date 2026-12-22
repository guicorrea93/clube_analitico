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
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2003/04", 1): ("Hussein Al-Alawna 54}", "Hussein Al-Alawna 54]",
                     "grupo do título, rodada 3: o colchete dos autores fechado com \"}\" engolia o jogo de baixo "
                     "(Al-Wahadat 1-2 Al-Faysali)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA = {
    "2012/13": {15: "a RSSSF dá 20/01/2013 a todos os jogos das rodadas 14 e 15 (cada clube com dois jogos no dia); a 13 é "
                    "de 15 a 17/01 e a 16 de 07/02: a data repetida é a da 15, que fica sem a data"},
}
TABELA_RSSSF: dict = {
    "1984": "os jogos da tabela de confrontos dão ao Al-Nasr 4-9-9, 27-34 e ao Ain Karem 6-7-9, 19-28, e a tabela da RSSSF, "
            "5-8-9, 27-33 e 6-6-10, 18-28 (um dos jogos entre os dois, empatado na tabela de confrontos, vale vitória do "
            "Al-Nasr na tabela); sem outra fonte, ficam os jogos",
    "1998": "a tabela da RSSSF dá 13 jogos ao Shabab Al-Hussein com 3-4-5 (12); os jogos dão 3-5-5; a Wikipédia, 12 jogos",
    "2025/26": "três turnos (27 rodadas): cada par joga três vezes, um dos clubes duas em casa; o ogol põe o Al-Baqa'a em "
               "dois jogos em 31/10/2025 (o da 9ª rodada, adiado, e o da 10ª)",
}
