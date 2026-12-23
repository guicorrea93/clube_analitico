"""Correções com prova e explicações da liga de Mianmar (mya-1), usadas pelo ler_rsssf.py, pelo fontes.py e pelo
importar.py.

- CONSERTA_TEXTO: {(temporada, n): (texto da página, texto certo, motivo)}: erro de digitação na página da RSSSF, com a
  prova no motivo.
- OGOL_CORRIGE: {(temporada, nome no ogol): {"clube": nome de exibição}}: o nome do ogol que não é o clube da regra.
- AWD: {(temporada, mandante, visitante): {"gm", "gv", "motivo", "campo"}}: jogo decidido fora de campo que a fonte não
  marca.
- JOGO_CORRIGE: {(temporada, data, mandante, visitante): {campos novos, "motivo"}}: o jogo do ogol corrigido com prova.
- RETOMADA, AWD_SEM_GOLS, SEM_DATA_RODADA: casos do modelo (vazios aqui).
- VICE: {temporada: (vice, motivo)}: o vice que não é o 2º da tabela.
- TABELA_RSSSF: {temporada: texto}: o que não fecha na tabela da RSSSF, explicado.
- LINHAS_EXTRA: {temporada: [(pos, nome, jogos, v, e, d, gp, gc, pontos, obs)]}: a linha que a RSSSF dá sem os números.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2014", 1): ("2-1 Nay Pyi Taw          \nGFA                  0-1 Magwe",
                  "2-1 Nay Pyi Taw          \nMagwe                1-0 GFA",
                  "rodada 20 (14/09/2014): a RSSSF dá \"GFA 0-1 Magwe\", o mesmo mando e o mesmo placar do jogo da rodada 8 "
                  "(23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
LISTA_WIKI: dict = {}
TABELA_RSSSF: dict = {
    "2007/08": "a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm "
               "de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa \"1 more win than "
               "loss; odd number of matches; total goal difference +1\"; o Ministry of Commerce aparece com 5 pontos a "
               "menos (\"[-5]\"); o campeão é o Finance and Revenue, como na lista de campeões",
}
LINHAS_EXTRA: dict = {
    "2004/05": [(16, "Padamya Naga", 15, None, None, None, None, None, None,
                 "a RSSSF dá a linha sem os números (\"Padamya Naga (= Ruby Dragon) ?\"); pela nota da página (\"12 more "
                 "wins than losses, overall goal difference 48\"), 12 derrotas a mais que vitórias e saldo de -48")],
}
