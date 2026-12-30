"""Correções com prova e explicações da 1ª divisão da Índia (ind-1).

- CONSERTA_TEXTO: {(arquivo, âncora, nº): (antes, depois, motivo)}: erro de digitação da página da RSSSF, trocado no texto
  antes da leitura (ler_rsssf.secao);
- OGOL_CORRIGE: {(temporada, nome no ogol): {"clube": ...}}: o nome do ogol que aponta para outro clube;
- JOGO_CORRIGE: {(temporada, mandante, visitante, data): {...}}: placar ou data com prova de outra fonte; sem campo de
  troca, só a divergência na observação;
- DERROTA_DUPLA: {(temporada, mandante, visitante): motivo}: o jogo dado como derrota dos dois (sem placar);
- ANULADOS: {(temporada, clube): motivo}: os jogos do clube que desistiu, anulados (a tabela da RSSSF não os conta);
- PONTO_DADO: {(temporada, clube): (pontos, motivo)}: os pontos dados fora de campo, por jogo não disputado, que a
  tabela da RSSSF não conta (a classificação fica com eles, na ordem da tabela oficial);
- ARTILHEIRO_RSSSF: {temporada: (rótulo, [(jogador, clube, gols)])}: o artilheiro que a RSSSF publica ("Topscorer"),
  no lugar da soma dos gols com autor;
- TABELA_RSSSF: {temporada: texto}: o que não fecha entre as fontes (a tabela da RSSSF, a da Wikipédia, os jogos), com
  a explicação.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, str, int], tuple[str, str, str]] = {
    ("india98.html", "nfl1", 1): (
        " 1.Mohun Bagan        18  9  6  2 20-10 34", " 1.Mohun Bagan        18  9  7  2 20-10 34",
        "a tabela da RSSSF dá 9-6-2 (17 jogos) com 18 jogos e 34 pontos: são 7 empates (9 x 3 + 7 = 34; os 18 jogos da "
        "página dão 9-7-2, como a tabela da Wikipédia)"),
}
OGOL_CORRIGE: dict[tuple[str, str], dict] = {}
JOGO_CORRIGE: dict[tuple, dict] = {
    ("2015", "ATK", "FC Goa", "2015-10-07"): {
        "mandante": "FC Goa", "visitante": "ATK",
        "motivo": "mando trocado na lista da RSSSF (\"Atlético de Kolkata 1-1 FC Goa\"): o ogol dá FC Goa 1-1 Atlético de "
                  "Kolkata e o returno foi em Calcutá (ATK 4-0 FC Goa, 22/11/2015, no Salt Lake Stadium, pela tabela de "
                  "público da Wikipédia)"},
    ("1997/98", "Churchill Brothers", "Mahindra United", "1998-01-08"): {
        "motivo": "a RSSSF e o ogol dão 08/01/1998, o mesmo dia do FC Kochin x Mahindra United (4ª rodada); pela rodada "
                  "(a 9ª, de 25 a 30/01) deve ser 28/01, mas fica a data das duas fontes"},
    ("2025/26", "Inter Kashi", "NorthEast United", "2026-05-02"): {
        "motivo": "a matriz de resultados da Wikipédia dá o NorthEast United em casa (3-2); fica o mando do ogol, o único "
                  "com a data (o Inter Kashi mandava os jogos em Calcutá)"},
}
DERROTA_DUPLA: dict[tuple[str, str, str], str] = {
    ("1996/97", "Salgaocar", "Air India"): "abandonado aos 85 minutos com 1-0 para o Salgaocar, quando a torcida invadiu o "
                                           "campo e sete jogadores do Air India se feriram; a federação deu a derrota aos "
                                           "dois (RSSSF: \"awarded as a 0-0 defeat against both teams\")",
}
ANULADOS: dict[tuple[str, str], str] = {}
# D-245 (26/12/2026): jogo da rodada de vários dias (D-228) com o dia dado por outra fonte independente, para o mesmo par
# e placar: (temporada, mandante, visitante, gm, gv) -> (data, fonte). O 1º jogo da NFL (East Bengal 2-1 Mohammedan
# Sporting, 17/12/1996, no Salt Lake Stadium): o artigo da Wikipédia (nfl_1996-97), com a Indian Express de 18/12/1996.
DIA_OUTRA_FONTE: dict[tuple, tuple[str, str]] = {
    ("1996/97", "East Bengal", "Mohammedan de Calcutá", 2, 1): ("1996-12-17", "Wikipédia"),
}
PONTO_DADO: dict[tuple[str, str], tuple[int, str]] = {
    (tp_, c): (1, "o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi "
                  "disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da "
                  "Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos)")
    for tp_, c in (("2018/19 I-League", "Real Kashmir"), ("2018/19 I-League", "Punjab FC"))
}
ARTILHEIRO_RSSSF: dict[str, tuple[str, list[tuple[str, str, int]]]] = {
    "1996/97": ("Topscorer", [("Baichung Bhutia", "JCT", 14)]),
    "1999/00": ("Topscorers", [("Igor Shkvyrin", "Mohun Bagan", 11)]),
    "2000/01": ("Topscorers", [("Jose Barreto", "Mohun Bagan", 14)]),
    "2001/02": ("Topscorers", [("Yakubu Yusif", "Churchill Brothers", 18)]),
    "2002/03": ("Topscorers", [("Yakubu Yusif", "Churchill Brothers", 21)]),
    "2004/05": ("Topscorers", [("MacPherlin Dudu Omagbemi", "Sporting Clube de Goa", 21)]),
    "2005/06": ("Topscorers", [("Ranty Martins Soleye", "Dempo", 13)]),
}
TABELA_RSSSF: dict[str, str] = {
    "2014": "a matriz de resultados da Wikipédia dá ATK 0-1 Chennaiyin (14/11/2014); fica o 0-0 da RSSSF, que fecha a "
            "tabela da RSSSF e a da Wikipédia",
    "2016": "a tabela da Wikipédia dá ao Kerala Blasters 12-14 em gols; a da RSSSF (13-15) fecha com os 56 jogos, que batem "
            "com a matriz de resultados da Wikipédia",
    "2019/20 I-League": "a tabela da Wikipédia não tem o NEROCA x Chennai City (2-2), que a RSSSF e a matriz de resultados "
                        "da Wikipédia têm (a tabela da Wikipédia ficou com 15 e 16 jogos nos dois)",
    "2020/21 I-League": "a tabela da Wikipédia dá um gol a mais contra o Real Kashmir (23-18) e um a favor do Aizawl (21-12) "
                        "na segunda fase; as tabelas da RSSSF fecham com os jogos da RSSSF",
    "2020/21 ISL": "a matriz de resultados da Wikipédia dá Mumbai City 1-1 Hyderabad (16/01/2021); fica o 0-0 da RSSSF, que "
                   "fecha a tabela da RSSSF e a da Wikipédia",
    "2023/24": "a tabela da Wikipédia dá ao NorthEast United 28-32 em gols; a da RSSSF (30-34) fecha com os jogos, que batem "
               "com a matriz de resultados da Wikipédia",
}
