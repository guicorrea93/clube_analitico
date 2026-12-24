"""Correções e casos especiais da liga do Turcomenistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- NOTA_CLUBE, OBS_LINHA: notas de todas as linhas de um clube e de uma linha da classificação (notas_clube junta as duas).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2003", 1): ("Garagum   0-5 Misa ", "Garagum   0-5 Nisa ",
                  "\"Misa\" no lugar de \"Nisa\" (2ª volta: não há clube Misa; o Nisa é o único que falta jogar com o "
                  "Garagum na rodada)"),
    ("2006", 1): ("Merw     awd Nebitçi           [awarded; Merw dns]",
                  "Merw     awd Nebitçi           [awarded 0-3; Merw dns]",
                  "o jogo dado sem o placar (o Merw não compareceu): as páginas da RSSSF de 2002 a 2011 dão os jogos dados "
                  "por 3-0 (a de 2005 conta os \"AWARDED GOALS: 15\" de 5 jogos), e o Nebitçi é o vencedor"),
    ("2009", 1): (" 9.Bagtyýarlyk (Türkmenabat) 16   1  3 13   6-30   5",
                  " 9.Bagtyýarlyk (Türkmenabat) 16   1  2 13   6-30   5",
                  "a tabela da RSSSF dá ao Bagtyýarlyk (o Lebap) 1-3-13 em 16 jogos (17) e 5 pontos (1 vitória e 2 "
                  "empates); os jogos da RSSSF e a tabela da Wikipédia dão 1-2-13"),
}
# os jogos dados que a página não lista um a um: temporada -> {"clube" (o que perdeu todos), "pro", "contra" (o placar
# dado, do lado dele), "nota" (o texto da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {
    "2003": {"clube": "Lebap", "pro": 0, "contra": 3,
             "nota": "After second leg, Garagum were suspended due to repeated failures to show up. All their 3rd and 4th "
                     "leg games are awarded 0-3 to them.",
             "motivo": "jogo do 3º ou do 4º turno dado 0-3 contra o Garagum (o Lebap), suspenso depois do 2º turno (RSSSF: "
                       "\"All their 3rd and 4th leg games are awarded 0-3 to them\"); a página não lista esses jogos: um "
                       "em cada mando contra cada adversário, sem a data"},
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
_M2015 = ("placar da RSSSF: com os três placares dela juntos (Ahal 0-2 Altyn Asyr em 24/6, Ahal 3-5 FK Aşgabat em 26/9 e "
          "Altyn Asyr 2-1 FK Aşgabat em 25/11) a tabela da RSSSF fecha nos três clubes (Ahal 68-55); com os do ogol (0-1, "
          "2-5 e 3-1), o Ahal fica com 67-54")
JOGO_CORRIGE: dict = {
    ("2012", "2012-04-10", "FK Aşgabat", "Ahal"): {
        "mandante": "Ahal", "visitante": "FK Aşgabat", "gm": 4, "gv": 3,
        "motivo": "mando da RSSSF (Ahal 4-3 FK Aşgabat, 1ª rodada): o ogol dá FK Aşgabat 3-4 Ahal, e com ele o FK Aşgabat "
                  "teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando"},
    ("2012", "2012-10-03", "Altyn Asyr", "Ahal"): {
        "mandante": "Ahal", "visitante": "Altyn Asyr", "gm": 2, "gv": 2,
        "motivo": "mando da RSSSF (Ahal 2-2 Altyn Asyr, 31ª rodada): o ogol dá Altyn Asyr 2-2 Ahal, e com ele o Altyn Asyr "
                  "teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando"},
    ("2015", "2015-06-23", "Ahal", "Altyn Asyr"): {"gm": 0, "gv": 2, "motivo": _M2015},
    ("2015", "2015-09-25", "Ahal", "FK Aşgabat"): {"gm": 3, "gv": 5, "motivo": _M2015},
    ("2015", "2015-11-24", "Altyn Asyr", "FK Aşgabat"): {"gm": 2, "gv": 1, "motivo": _M2015},
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o artilheiro pela lista da página (a soma dos gols com autor fica abaixo): temporada -> (jogador, clube, gols, fonte)
ARTILHEIRO: dict = {
    "2005": ("Berdimyrat Samyradow", "HTTU", 30,
             "RSSSF (turkm05, \"Top scorers\": 30 gols; a soma dos gols com autor dá 27, com a grafia de alguns jogos e 15 "
             "gols sem autor)"),
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1993": "na classificação, o 5º (Turan Daşoguz, 23 pontos nas duas fases) fica acima do 6º (Balkan Nebit-Dag, 30): o "
            "5º é o último do grupo do título e o 6º o primeiro do grupo do rebaixamento, como a RSSSF numera",
    "1992": "a tabela de confrontos da RSSSF não fecha com a tabela final dela em 4 clubes, por 1 gol (3 no Nebitçi): o "
            "Nebitçi tem 96 gols pró na tabela e 93 nos confrontos, e o TSHT Aşgabat, o Lebap e o Umyt Baýramaly, 1 gol "
            "contra a mais na tabela (os três jogaram com o Nebitçi; três casas com 1 gol a menos para o Nebitçi, sem dizer "
            "quais); sem outra fonte (a tabela da Wikipédia é cópia da RSSSF, com o Büzmeýin 63-55 no lugar de 49-37), "
            "ficam os confrontos",
    "1997/98": "a tabela da Wikipédia (28 jogos por clube) não fecha (100 vitórias para 99 derrotas, 386 gols pró para 376 "
               "contra) e cita a RSSSF, que diz \"Final table unavailable\": fica a tabela da RSSSF de 20 rodadas",
    "2003": "a RSSSF dá três dos quatro jogos entre Asudalyk e Şagadam com o Asudalyk em casa (o 3-0 dado da 6ª rodada, \"for "
            "Shagadam's breach of regulations\", o 0-2 da 15ª e o 2-2 da 33ª); um deve ter o mando trocado, sem dizer qual: "
            "fica como na RSSSF (a tabela fecha com os jogos)",
    "2008": "a tabela da Wikipédia tem outros gols no FK Aşgabat (48-4) e no Şagadam (20-19); fica a da RSSSF",
    "2010": "a tabela da Wikipédia dá 15 gols pró ao Şagadam, e a da RSSSF 12 (a da RSSSF fecha com os jogos)",
    "2011": "a RSSSF conta o FK Aşgabat x Altyn Asyr da 7ª rodada como derrota dos dois (\"2 more losses than wins\"), e a "
            "Wikipédia como empate com 1 ponto a menos para cada um: os pontos são os mesmos; fica a RSSSF",
    "2012": "a RSSSF dá o Şagadam x HTTU da 33ª rodada só com o vencedor (\"Şagadam bt HTTU\"; \"[*] missing goals match rd "
            "33\"), e a tabela dela não conta os gols desse jogo: o jogo é o do ogol (1-0), com o qual o HTTU fica com 48-20 "
            "e o Şagadam com 43-39, como na tabela da Wikipédia; a tabela da Wikipédia tem outros gols no Lebap (30-69) e no "
            "FK Aşgabat (28-80)",
    "2013": "a tabela da Wikipédia tem outros gols em 5 clubes (Nebitçi 86-25, Merw 52-37, Şagadam 44-54, Lebap 40-82, Talyp "
            "Sporty 22-108); fica a da RSSSF, que fecha com os jogos",
    "2015": "a tabela da Wikipédia dá ao Ahal 16-10-10 e 67-54, e a da RSSSF 15-10-11 e 68-55 (que fecha com os jogos)",
    "2016": "a tabela da Wikipédia tem 35 jogos do Köpetdag (11-6-18) e 20 gols pró do Şagadam; fica a da RSSSF, que fecha "
            "com os jogos",
    "2017": "a tabela da Wikipédia tem 54 gols pró do Nebitçi e 89 contra do Turan Daşoguz; fica a da RSSSF, que fecha com os "
            "jogos",
    "2026": "a tabela da Wikipédia é de antes da última rodada (26 e 27 jogos por clube); fica a da RSSSF, que fecha com os "
            "jogos",
}
# Khazar ≠ Şagadam (decisão do Guilherme de 24/12/2026): a nota nos dois
_KHAZAR = ("o Şagadam conta o Hazar/Khazar de 1992 e 1993 na sua história (Wikipédias en e ru), mas em 1993 os dois "
           "jogaram ao mesmo tempo, o Khazar na 1ª divisão e o Shagadam na 2ª (RSSSF turkm93; a \"История футбольных "
           "клубов\" traz dois clubes), e em 1994 o Shagadam subiu no lugar do Khazar, que \"disappeared\": dois cadastros "
           "(D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {"Khazar Türkmenbaşy": _KHAZAR, "Şagadam": _KHAZAR}
OBS_LINHA = {
    ("1997/98", "Balkan Nebit-Dag"): "o \"Balkan\" da fase preliminar é o Balkan Nebit-Dag, ex-Arlan e Shazada (a "
                                     "\"История футбольных клубов\": «Балкан» (Небит-Даг) 1992-1998), e não o Nebitçi "
                                     "(decisão do Guilherme de 24/12/2026)",
}


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a da linha (OBS_LINHA) e a do clube (NOTA_CLUBE)."""
    return [n for n in (OBS_LINHA.get((tp, c)), NOTA_CLUBE.get(c)) if n]
