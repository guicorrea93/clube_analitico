"""Correções e casos especiais da liga da Cisjordânia, com a prova de cada um.

- CONSERTA_TEXTO: erros de forma da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto da
  página, texto corrigido, motivo). Aqui são as notas dos jogos dados ou abandonados que continuam na coluna da direita
  da linha de baixo (a de outro jogo ou a de uma data): a nota volta para o jogo dela.
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}.
- AWD: jogos decididos fora de campo que a RSSSF não marca: chave (temporada, mandante, visitante) -> {"gm", "gv",
  "campo", "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante, visitante) ->
  {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- REBAIXADO_POS: as posições que caem e a tabela não marca, com a prova (conferência do rebaixamento, 30/12/2026):
  temporada -> {posição: nota}. Só 2008/09: a nota da página ("top-10 qualify for Division A, teams 11-20 for Division B,
  bottom-2 clubs relegated to 3rd level"); nenhum dos 12 joga a 2009/10. Nas outras temporadas a tabela da RSSSF já
  marca os que caem ("Relegated") e a temporada seguinte confere; em 2005/06 ("8 clubs to be relegated") o fim não se
  sabe e ninguém fica marcado.
"""
from __future__ import annotations

_NOTA = ("a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o "
         "jogo dela")
CONSERTA_TEXTO: dict = {
    ("2008/09", 1): ("Silwan              1-2 Shabab Al-Am'ari     [abandoned at 1-2 in second half\n"
                     "[Dec 14]                                      due to violence; result stood]",
                     "Silwan              1-2 Shabab Al-Am'ari     [abandoned at 1-2 in second half due to violence; "
                     "result stood]\n[Dec 14]",
                     "17ª rodada, Silwan x Shabab Al-Am'ari: a nota do jogo abandonado continua na coluna da direita da "
                     "linha de baixo, a da data de 14/12: a nota volta para o jogo dela"),
    ("2012/13", 1): ("Al-Thahriyeh        awd Ahli Al-Khalil      [awarded 3-0; abandoned at 2-1,\n"
                     "Jenin               0-1 Markaz Balata        Ahli Al-Khalil walked off]",
                     "Al-Thahriyeh        awd Ahli Al-Khalil      [awarded 3-0; abandoned at 2-1, Ahli Al-Khalil walked off]\n"
                     "Jenin               0-1 Markaz Balata",
                     "Al-Thahriyeh x Ahli Al-Khalil: " + _NOTA),
    ("2015/16", 1): ("Shabab Al-Khalil    awd Silwan              [awarded 3-0; originally 2-1, Silwan\n"
                     "Thagafi Tulkarm     1-3 Shabab Al-Khader     used suspended player]",
                     "Shabab Al-Khalil    awd Silwan              [awarded 3-0; originally 2-1, Silwan used suspended player]\n"
                     "Thagafi Tulkarm     1-3 Shabab Al-Khader",
                     "Shabab Al-Khalil x Silwan: " + _NOTA),
    ("2016/17", 1): ("Shabab Yatta        awd Al-Thahriyeh        [awarded 3-0; originally 0-1, Thahriyeh\n"
                     "Shabab Al-Khalil    2-0 Duwwara              fielded ineligible player]",
                     "Shabab Yatta        awd Al-Thahriyeh        [awarded 3-0; originally 0-1, Thahriyeh fielded ineligible "
                     "player]\nShabab Al-Khalil    2-0 Duwwara",
                     "Shabab Yatta x Al-Thahriyeh: " + _NOTA),
    ("2018/19", 1): ("Markaz Balata        awd Thagafi Tulkarm      [awarded 0-3; abandoned at 2-1 in 80',\n"
                     "Shabab Al-Khalil     0-0 Ahli Al-Khalil        Balata walked off]",
                     "Markaz Balata        awd Thagafi Tulkarm      [awarded 0-3; abandoned at 2-1 in 80', Balata walked off]\n"
                     "Shabab Al-Khalil     0-0 Ahli Al-Khalil",
                     "Markaz Balata x Thagafi Tulkarm: " + _NOTA),
}
# placares (ou mandos) em que o ogol diverge da RSSSF e fica a RSSSF, com a prova: chave (temporada, data, mandante,
# visitante da RSSSF) -> motivo
OGOL_DIVERGE: dict = {
    ("2018/19", "2018-11-08", "Thaqafi Tulkarm", "Markaz Shabab Al-Am'ari"):
        "o ogol dá 1-3; fica o 2-0 da RSSSF, que fecha a tabela dela (com o 1-3 o Thaqafi Tulkarm teria 7 vitórias, e não "
        "8, e o Markaz Shabab Al-Am'ari 8, e não 7) e a do artigo da Wikipédia, igual à da RSSSF nos 12 clubes",
    ("2022/23", "2023-01-20", "Taraji Wadi Al-Nes", "Mosaset Al-Bireh"):
        "o ogol dá 1-3; fica o 1-1 da RSSSF, que fecha a tabela dela (com o 1-3 o Taraji Wadi Al-Nes teria 9 derrotas, e "
        "não 8, e o Mosaset Al-Bireh uma vitória a mais); a temporada não tem artigo na Wikipédia",
    ("2023/24", "2023-10-06", "Taraji Wadi Al-Nes", "Hilal Al-Quds"):
        "o ogol dá Hilal Al-Quds 1-2 Taraji Wadi Al-Nes, com o mando e o vencedor trocados; fica o da RSSSF, que fecha a "
        "tabela do abandono (Hilal Al-Quds 1-1-1 e 3-6, Taraji Wadi Al-Nes 1-1-2 e 3-7)",
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "2008/09": "a tabela do artigo da Wikipédia dá 35 gols contra ao Ahli Al-Khalil (a RSSSF, 32): os jogos da RSSSF fecham "
               "com 32; as rodadas 1 e 2 (de 21 a 31 de agosto, 22 jogos) são de 2008 (a página não dá o ano; até "
               "30/12/2026 iam para 2009, porque o desempate do 10º lugar, de janeiro, vem antes das rodadas na página, "
               "e caíam em cima das rodadas de agosto de 2009 da temporada seguinte)",
    "2009/10": "a tabela do artigo da Wikipédia dá ao Thaqafi Tulkarm 11 vitórias, 2 empates e 6 derrotas (19 jogos, e não "
               "22): erro do artigo; a RSSSF fecha com os jogos",
    "2011/12": "sem os jogos: a tabela do artigo da Wikipédia troca um resultado entre o Jabal Al-Mukaber e o Thaqafi "
               "Tulkarm (Jabal Al-Mukaber 5-4-9 e 17-30, Thaqafi Tulkarm 4-3-11 e 20-37; a RSSSF, 6-4-8 e 18-29, 3-3-12 e "
               "19-38): fica a da RSSSF, que é a fonte da lista de campeões (não muda o rebaixamento: o Thaqafi Tulkarm cai "
               "nas duas)",
    "2017/18": "a tabela do artigo da Wikipédia dá ao Ahli Al-Khalil 12-9-1 e 51-20 e ao Mosaset Al-Bireh 9-5-8 e 28-29 (a "
               "RSSSF, 11-10-1 e 48-19, 9-6-7 e 27-26): é o Ahli Al-Khalil 2-2 Mosaset Al-Bireh da 11ª rodada dado como 5-3; o "
               "ogol dá 2-2, como a RSSSF, e os jogos da RSSSF fecham com a tabela dela",
}
EXTRAS: dict = {}

_DIV_B = ("rebaixado: a nova 1ª divisão (Division A) ficou com os 10 primeiros (o 10º pelo desempate); RSSSF: \"top-10 "
          "qualify for Division A, teams 11-20 for Division B, bottom-2 clubs relegated to 3rd level (Class 1)\"; não "
          "joga a 2009/10")
REBAIXADO_POS: dict = {
    "2008/09": {**{p: _DIV_B.replace("rebaixado:", "rebaixado para a Division B (2ª divisão):") for p in range(11, 21)},
                **{p: _DIV_B.replace("rebaixado:", "rebaixado para a 3ª divisão (Class 1):") for p in (21, 22)}},
}
