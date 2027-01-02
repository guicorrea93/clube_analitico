"""Correções e casos especiais da liga uzbeque, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- RSSSF_JOGO: o mesmo para os jogos da RSSSF: chave (temporada, mandante, visitante, já com o nome de exibição).
- MATRIZ_RU: temporadas em que os jogos que a RSSSF não tem entram pela matriz de resultados da Wikipédia ru, sem data
  (D-136), com a explicação do que sobra na conferência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- TABELA_CORRIGE: números errados na tabela da RSSSF, corrigidos na classificação (a tabela publicada fica como a RSSSF
  escreve): chave (temporada, clube) -> {campo: valor, "motivo"}.
- SITUACAO: rebaixamento, permanência e saída fora da regra da tabela, com a nota da linha: chave (temporada, clube) ->
  (situação, observação); situação None = a da regra (só a nota).
- PUNICAO: motivo dos pontos tirados: chave (temporada, clube) -> motivo.
- NOTA_EDICAO, NOTA_CLUBE, OBS_LINHA: notas da edição, de todas as linhas de um clube e de uma linha.
- ARTILHEIRO: artilheiros pela lista da RSSSF conferida com a Wikipédia ru (D-75), no lugar da soma dos gols com autor;
  SEM_ARTILHEIRO: temporadas em que a soma não fecha com nenhuma lista (fica sem).
- NOME_GOL: grafias do mesmo jogador juntadas nos gols: chave (temporada, clube, nome na RSSSF) -> nome.
- GOL_CORRIGE: gols das fontes novas (site da liga, transfermarkt) corrigidos com prova: chave (temporada, mandante,
  visitante, jogador na fonte, minuto, nº do gol dele naquele minuto) -> {campos que mudam ("jogador", "tipo",
  "minuto"), "motivo"}.
- SEGUNDA_FONTE: artilheiros pela soma dos gols com autor conferidos com a Wikipédia (D-75, RC5-316): temporada ->
  [(nome na soma, nome no pacote, gols, a 2ª fonte)]; a montagem para se a soma der outro jogador ou outro número.

Os casos marcados com UZB1-0xx vêm da 1ª revisão de 16/12/2026 (docs/revisao/uzb-1.md), corrigidos em 24/12/2026.
"""
from __future__ import annotations

_MATRIZ = "a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt)"
CONSERTA_TEXTO = {
    ("2001", 1): ("Zarafshon       0.2     Pakhtakor", "Zarafshon       0-2     Pakhtakor",
                  "a RSSSF (oez01, rodada 17) escreve o placar com ponto (\"0.2\"); com 0-2 a tabela da RSSSF fecha para "
                  "os dois clubes"),
    # UZB1-002: os jogos trocados de 2001 (com eles e os 12 que faltam, a tabela dos jogos fecha com a da RSSSF em 17
    # dos 18 clubes; o Nasaf fica com 2 gols a menos e 2 a menos sofridos, como na matriz)
    ("2001", 2): ("Semurg          0-2     Nawbahor \nTraktor         ???", "Traktor         ???",
                  "a RSSSF repete na rodada 2 o \"Semurg 0-2 Nawbahor\" da rodada 1 (" + _MATRIZ + ": um Angren 0:2 "
                  "Navbahor só; o outro jogo do par é Navbahor 6:1 Angren, na rodada 36): a linha repetida sai"),
    ("2001", 3): ("Pakhtakor       3-1     Nawbahor", "Traktor         3-1     Nawbahor",
                  "rodada 10: a RSSSF dá \"Pakhtakor 3-1 Nawbahor\", mas o Pakhtakor tem o \"Turon ppd Pakhtakor\" na mesma "
                  "rodada e o Pakhtakor 2-1 Nawbahor na 34, e o Traktor não joga na rodada 10; " + _MATRIZ + " tem "
                  "Traktor 3:1 Navbahor"),
    ("2001", 4): ("Dustlik         3-4     Neftchi", "Dustlik         3-4     Nasaf",
                  "rodada 34: a RSSSF dá \"Dustlik 3-4 Neftchi\", mas o Neftchi joga o \"Academia 1-0 Neftchi\" na mesma "
                  "rodada e o Dustlik 2-1 Neftchi é da 19; " + _MATRIZ + " tem Dustlik 3:4 Nasaf"),
    ("2001", 5): ("Zarafshon       3-2     Kimyogar", "Zarafshon       2-3     Kimyogar",
                  "rodada 26: " + _MATRIZ + " tem Zarafshon 2:3 Kimyogar, e a tabela da RSSSF fecha com 2-3 para os dois"),
    ("2001", 6): ("Dustlik         3-2     Turon", "Turon           4-3     Dustlik",
                  "rodada 26: a RSSSF dá \"Dustlik 3-2 Turon\", o 2º Dustlik x Turon em casa (o 1º é o 4-1 da rodada 12); "
                  + _MATRIZ + " tem Orol 4:3 Dustlik, e com ele a tabela da RSSSF fecha para os dois"),
    ("2001", 7): ("Zarafshon       0-3     Nasaf", "Zarafshon       1-3     Nasaf",
                  "rodada 6: " + _MATRIZ + " tem Zarafshon 1:3 Nasaf (o Nasaf 3:0 Zarafshon é o do returno); com 1-3 a "
                  "tabela da RSSSF fecha para o Zarafshon"),
    # UZB1-003
    ("2000", 1): ("Sogdiana    3-2 Bukhoro     [Alikulov", "Sogdiana    3-2 Zarafshon   [Alikulov",
                  "rodada 26: a RSSSF dá \"Sogdiana 3-2 Bukhoro\", o 3º Sogdiana x Bukhoro (os outros são 0-1 na rodada 16 "
                  "e Bukhoro 3-2 Sogdiana na 23); o Kasymov, que marca no jogo, é do Zarafshon (rodadas 20, 24 e 30 da "
                  "página) e a matriz de resultados da Wikipédia ru tem Sogdiana 3:2 Zarafshon"),
    # UZB1-004: mando invertido na RSSSF (o par ficava com o mesmo mandante nos dois turnos); a matriz de resultados da
    # Wikipédia ru dá o outro mando com o mesmo placar; a tabela não muda
    ("2002", 1): ("Pakhtakor   6-0 Zarafshon", "Zarafshon   0-6 Pakhtakor",
                  "rodada 9 (jogada depois): a RSSSF dá \"Pakhtakor 6-0 Zarafshon\" e \"Pakhtakor 4-2 Zarafshon\" na 22; a "
                  "matriz de resultados da Wikipédia ru tem Zarafshon 0:6 Pakhtakor"),
    ("2002", 2): ("Qyzylqum    1-2 Qoqon", "Qoqon       2-1 Qyzylqum",
                  "rodada 30: a RSSSF dá \"Qyzylqum 1-2 Qoqon\" e \"Qyzylqum 3-0 Temiryulchi\" na rodada 1; a matriz de "
                  "resultados da Wikipédia ru tem Kokand 2:1 Qizilqum"),
    ("2005", 1): ("Mash'al    2-0 Metallurg", "Metallurg  0-2 Mash'al",
                  "rodada 20: a RSSSF dá \"Mash'al 2-0 Metallurg\" e \"Mash'al 3-1 Metallurg\" na rodada 7; a matriz de "
                  "resultados da Wikipédia ru tem Metallurg 0:2 Mash'al (os dois gols são do Mirjalol Qosimov, do Mash'al)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
_MANDO = ("o ogol inverte o mando ({o}); a RSSSF (rodada {r}) dá {c}, e com o mando do ogol o par {o2} jogaria duas "
          "vezes em casa e o outro nenhuma")
# UZB1-008: o ogol inverte o mando nos dois jogos do par; a coleta trocava os placares, e as datas ficavam trocadas
_MANDO2 = ("o ogol inverte o mando nos dois jogos do par ({o}); {c}")
JOGO_CORRIGE = {
    ("2017", "2017-06-30", "Metallurg Bekabad", "Lokomotiv Tashkent"): {
        "mandante": "Lokomotiv Tashkent", "visitante": "Metallurg Bekabad", "gm": 3, "gv": 1,
        "motivo": _MANDO.format(o="Metallurg 1-3 Lokomotiv", r=3, c="Lokomotiv 3-1 Metallurg", o2="Metallurg x Lokomotiv")},
    ("2017", "2017-11-09", "Shurtan Guzar", "Nasaf"): {
        "mandante": "Nasaf", "visitante": "Shurtan Guzar", "gm": 3, "gv": 0,
        "motivo": _MANDO.format(o="Sho'rtan 0-3 Nasaf", r=28, c="Nasaf 3-0 Sho'rtan", o2="Sho'rtan x Nasaf")},
    ("2019", "2019-04-26", "Bunyodkor", "Bukhara"): {
        "mandante": "Bukhara", "visitante": "Bunyodkor",
        "motivo": _MANDO.format(o="Bunyodkor 2-2 Buxoro", r=6, c="Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia)",
                                o2="Bunyodkor x Buxoro")},
    ("2019", "2019-05-02", "Kokand 1912", "Lokomotiv Tashkent"): {
        "mandante": "Lokomotiv Tashkent", "visitante": "Kokand 1912",
        "motivo": _MANDO.format(o="Qo'qon 1912 2-2 Lokomotiv", r=7,
                                c="Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia)", o2="Qo'qon 1912 x Lokomotiv")},
    # UZB1-008
    ("2011", "2011-03-20", "Metallurg Bekabad", "Bunyodkor"): {
        "mandante": "Bunyodkor", "visitante": "Metallurg Bekabad", "gm": 3, "gv": 1,
        "motivo": _MANDO2.format(o="20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg",
                                 c="o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 "
                                   "Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1")},
    ("2011", "2011-10-22", "Bunyodkor", "Metallurg Bekabad"): {
        "mandante": "Metallurg Bekabad", "visitante": "Bunyodkor", "gm": 2, "gv": 1,
        "motivo": _MANDO2.format(o="20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg",
                                 c="o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 "
                                   "Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1; a data "
                                   "fica a do ogol (22/10: o transfermarkt dá 23/10, sem outra fonte)")},
    ("2019", "2019-05-18", "Kokand 1912", "Nasaf"): {
        "mandante": "Nasaf", "visitante": "Kokand 1912", "gm": 2, "gv": 0,
        "motivo": _MANDO2.format(o="18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912",
                                 c="a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon "
                                   "1912 e 27/08 Qo'qon 1912 1-0 Nasaf")},
    ("2019", "2019-08-27", "Nasaf", "Kokand 1912"): {
        "mandante": "Kokand 1912", "visitante": "Nasaf", "gm": 1, "gv": 0,
        "motivo": _MANDO2.format(o="18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912",
                                 c="a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon "
                                   "1912 e 27/08 Qo'qon 1912 1-0 Nasaf")},
    # UZB1-005: placar do ogol (e da matriz da Wikipédia en) contra o transfermarkt, a Wikipédia ru e a tabela da RSSSF
    ("2011", "2011-05-15", "Qizilqum", "Bunyodkor"): {
        "gm": 1, "gv": 4,
        "motivo": "o ogol e a matriz da Wikipédia en dão 1-3; o transfermarkt (15/05/2011) e a matriz da Wikipédia ru dão "
                  "1-4, e com 1-4 a tabela da RSSSF (Bunyodkor 51-14, Qizilqum 23-40) fecha com os jogos"},
    ("2012", "2012-11-17", "Bukhara", "Andijon"): {
        "gm": 2, "gv": 0,
        "motivo": "o ogol e as matrizes da Wikipédia en e ru dão 1-0; o transfermarkt (17/11/2012) e a lista de jogos da "
                  "Wikipédia ru dão 2-0, e com 2-0 a tabela da RSSSF (Buxoro 25-31, Andijon 29-53) fecha com os jogos"},
    # pendências de fonte de 25/12/2026 (o Lokomotiv x Bunyodkor de 2017 com três datas, UZB1-006): o jogo do ogol de
    # 04/12 é a final da copa
    ("2017", "2017-12-04", "Lokomotiv Tashkent", "Bunyodkor"): {
        "gm": 3, "gv": 2, "data": "2017-11-25",
        "motivo": "o ogol põe na rodada 30 o Lokomotiv 1-0 Bunyodkor de 04/12/2017, que é a final da copa (Wikipédia en, "
                  "\"2017 FC Bunyodkor season\": final em 04/12, 1-0); o jogo da liga é o Lokomotiv 3-2 Bunyodkor de "
                  "25/11/2017 (RSSSF, rodada 30 [Nov 25], e a mesma página da Wikipédia en: 25/11, 14:00, Lokomotiv "
                  "Stadium, 2.063 pagantes); o transfermarkt dá 26/11"},
}
RSSSF_JOGO = {
    # UZB1-022
    ("1995", "Bukhara", "Neftchi Fergana"): {
        "data": None,
        "motivo": "a RSSSF põe o Nurafshon 0-3 Neftchi dado (rodada 29) em 28/10, o mesmo dia do Neftchi 3-1 Politotdel "
                  "(rodada 24, jogado depois): o Neftchi teria dois jogos no dia; o dia do jogo dado não é conhecido (a "
                  "Wikipédia ru não tem as datas de 1995)"},
    # RC5-319: o Academia com dois jogos em 07/11/2001
    ("2001", "Akademiya Tashkent", "Pakhtakor"): {
        "data": None, "manter_ordem": True,
        "motivo": "jogo adiado da rodada 26 [Sep 11] (RSSSF oez01: \"Pakhtakor ppd Academia\"), que a página põe na rodada "
                  "33 [Nov 7], com o Bukhoro 0-2 Academia no mesmo dia; a lista de jogos da Wikipédia ru 2001 dá o Bukhara "
                  "0:2 Akademiya em 07/11 e não tem este jogo: fica sem data (a página põe os dois em 07/11)"},
    # UZB1-016: a Wikipédia ru dá outro placar; a RSSSF tem jogos e tabela coerentes: fica a RSSSF até uma 3ª fonte
    ("1994", "Pakhtakor", "Neftchi Fergana"): {
        "motivo": "a matriz e a tabela da Wikipédia ru dão 1:1 (Neftchi 21-9-0); fica o 2-0 da RSSSF, com o qual os jogos "
                  "fecham com a tabela dela, até uma 3ª fonte"},
    ("2002", "Mash'al Mubarek", "Zarafshon Navoiy"): {
        "motivo": "a matriz e a tabela da Wikipédia ru dão 1:0; fica o 0-1 da RSSSF, com o qual os jogos fecham com a tabela "
                  "dela, até uma 3ª fonte"},
    ("2002", "Nasaf", "Traktor Tashkent"): {
        "motivo": "a matriz e a tabela da Wikipédia ru dão 3:0; fica o 2-0 da RSSSF, com o qual os jogos fecham com a tabela "
                  "dela, até uma 3ª fonte"},
}
# UZB1-014 (D-136 A): os jogos que faltam na RSSSF entram pela matriz de resultados da Wikipédia ru, sem data, nas
# temporadas em que com eles a tabela dos jogos fecha com a da RSSSF (revisao/UZB1/ru_matriz_tabela.txt)
MATRIZ_RU = {
    "1996": "com eles a tabela dos jogos fecha com a da RSSSF nos 16 clubes",
    "1997": "as rodadas 1 a 7, que a página da RSSSF não tem; com eles a tabela dos jogos fecha com a da RSSSF nos 18 "
            "clubes (com as derrotas do Khorazm e do Atlaschi corrigidas, TABELA_CORRIGE)",
    "1999": "com ele a tabela dos jogos fecha com a da RSSSF nos 16 clubes",
    "2000": "com eles a tabela dos jogos fecha com a da RSSSF em pontos, vitórias, empates e derrotas nos 20 clubes; ficam "
            "5 diferenças de 1 gol (Bukhara, Pakhtakor, Andijon, Khorazm e Kokand) entre a tabela da RSSSF e os jogos da "
            "própria RSSSF, que a matriz da Wikipédia ru também tem",
    "2001": "com eles e os jogos trocados corrigidos (CONSERTA_TEXTO) a tabela dos jogos fecha com a da RSSSF em 17 dos 18 "
            "clubes; o Nasaf fica com 80-45 (a RSSSF dá 82-47; a matriz da Wikipédia ru também dá 80-45)",
}
# temporadas em que a tabela da RSSSF conta os jogos dados (W.O., "awarded" 3-0) sem os gols: a conferência da tabela
# conta esses jogos com 0-0 de gols (o pacote fica com o placar dado, 3-0). 2001: o "Surkhon +:- Semurg" (vitória dada
# sem placar) era 3-0; agora é W.O. sem gols (wo_m; código comum a, D-15 e D-229, RC5-658), e a tabela fecha sem ele aqui
AWD_SEM_GOLS = {"1992", "1994", "1995"}
_SEM_GOLS = ("a tabela da RSSSF conta os jogos dados (W.O., \"awarded\") sem os gols: o pacote fica com o placar dado "
             "(3-0) e a conferência da tabela conta esses jogos sem gols")
TABELA_RSSSF = {
    "1992": _SEM_GOLS + " (10 jogos dados)",
    "1994": _SEM_GOLS + " (1 jogo dado, Orol 3-0 Guliston)",
    "1995": _SEM_GOLS + " (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais "
                        "na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) fica sem "
                        "data (RSSSF_JOGO); os jogos com \"[?]\" na página ficam sem data",
    "2001": "\"Surkhon +:- Semurg\" (vitória dada sem placar) fica 3-0; " + _SEM_GOLS + "; o Academia tem dois jogos na "
            "rodada 33 [Nov 7] (Academia 2-1 Pakhtakor e Bukhoro 0-2 Academia): o Bukhoro x Academia fica em 07/11 (a "
            "Wikipédia ru dá o mesmo dia) e o Academia x Pakhtakor, adiado da rodada 26, sem data (RSSSF_JOGO)",
    "2005": "a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos "
            "da própria RSSSF (a matriz de resultados da Wikipédia ru tem os mesmos jogos; fica a lista de jogos)",
}
# UZB1-015: 1997, a tabela da RSSSF tem V+E+D diferente dos 34 jogos
TABELA_CORRIGE = {
    ("1997", "Atlaschi"): {"d": 26, "motivo": "a RSSSF dá 6-2-25 em 34 jogos (soma 33); a tabela e a matriz de resultados "
                                              "da Wikipédia ru dão 26 derrotas (pontos e gols iguais)"},
    ("1997", "Khorazm"): {"d": 18, "motivo": "a RSSSF dá 13-3-19 em 34 jogos (soma 35); 34 jogos e 42 pontos só fecham com "
                                             "13-3-18, que é o que dá a matriz de resultados da Wikipédia ru (a tabela da "
                                             "ru repete o 19)"},
}
_DIVIDA = ("excluído da liga de 2004 por não pagar as dívidas com a federação (taxas de 2003): \"excluded for being "
           "unable to pay their debts to the UFF\" (RSSSF oez04; Wikipédia ru 2004)")
_DESISTIU07 = ("desistiu da liga de 2008 por problemas financeiros: \"withdrew because of financial problems\" (RSSSF "
               "oez07 e oez08)")
_LICENCA17 = ("abaixo da linha (a liga de 2018 ficou com 12 clubes), ficou na liga porque o Mash'al e o Sementchi "
              "Quvasoy, campeão da 2ª divisão, tiveram a licença negada (RSSSF oez2017: \"... were denied a license, "
              "So'g'diyona Jizzax and Neftchi Farg'on[a] remained at the top level\"); rebaixado em campo (D-319)")
_PROVINCIA = ("escapou do rebaixamento pela regra de pelo menos um clube de cada província na 1ª divisão (RSSSF oez96: "
              "\"A.S.K. Termiz and presumably DINAMO Urganch escaped relegation\")")
# UZB1-001, UZB1-011, UZB1-012 e UZB1-018 (D-18: rebaixado é o que a fonte chama de queda). D-319 (02/01/2027): quem
# caiu em campo e ficou na 1ª divisão pela desistência ou exclusão de outro (licença negada, vaga de outro) fica COM a
# marca e a nota (2001, 2004, 2007, 2008, 2011 e 2017); sem a marca só o salvo por ampliação ou por rebaixamento
# revogado (nenhum caso aqui; 1996 é a regra de um clube por província, do regulamento, e fica sem a marca). A regra da tabela (importar.classificacao): "Relegated" = rebaixado; "Relegation Playoff" (ou
# "play-off") = rebaixado só se o clube não está na edição seguinte
SITUACAO = {
    ("1996", "Mash'al Mubarek"): (None, "saiu da liga (14º); a RSSSF não marca a queda: o 15º (Dinamo Urganch) e o 16º "
                                        "(A.S.K. Termiz) ficaram pela regra de um clube por província (oez96)"),
    ("1996", "Khorazm"): (None, _PROVINCIA),
    ("1996", "Surkhon Termez"): (None, _PROVINCIA),
    ("1999", "Yangiyer"): (None, "16º; nenhum rebaixado (RSSSF oez99: \"No teams were relegated\"); a RSSSF diz que o "
                                 "clube \"moved to Gulistan and renamed FK Gulistan\", mas o Guliston de 2000 fica no "
                                 "cadastro do Guliston (D-135 c)"),
    ("2001", "Surkhon Termez"): ("rebaixado", "rebaixado em campo (15º); ficou na 1ª divisão de 2002 no lugar do Academia, "
                                              "que saiu da liga: \"the open place is taken by Surkhon Termiz, presumably as "
                                              "the best relegated club 2001\" (RSSSF oez02; D-319)"),
    ("2001", "Akademiya Tashkent"): (None, "saiu da liga (5º): \"Academia Toshkent were replaced by an Olympic club ... "
                                           "however, this club were dissolved\" (RSSSF oez02)"),
    ("2003", "Kokand"): (None, _DIVIDA),
    ("2003", "Dustlik"): (None, _DIVIDA),
    ("2004", "Surkhon Termez"): ("rebaixado", "caiu para a Birinchi Liga de 2005: a RSSSF não marca na tabela de 2004, mas "
                                              "na 2ª divisão de 2005 o põe com \"[-]\", a marca dos rebaixados (oez05)"),
    ("2004", "Dinamo Samarqand"): ("rebaixado", "rebaixado em campo (13º; RSSSF oez04: \"Relegated\"; Wikipédia ru 2004: "
                                                "\"выбывшие команды\" Самарканд e Андижан); ficou na Oliy Liga de 2005 (está "
                                                "na tabela de 2005) e quem caiu no lugar dele foi o Surkhon, 12º com os mesmos "
                                                "20 pontos (oez05); o motivo não está nas fontes (D-319)"),
    ("2005", "Shurtan Guzar"): (None, "ficou na Oliy Liga pelo torneio de promoção e rebaixamento (13 a 17/11, em "
                                      "Tashkent): \"Remained in Oliy Liga\" (RSSSF oez05)"),
    ("2005", "Sogdiana Jizzakh"): (None, "ficou na Oliy Liga pelo torneio de promoção e rebaixamento (13 a 17/11, em "
                                         "Tashkent): \"Remained in Oliy Liga\" (RSSSF oez05)"),
    ("2007", "Traktor Tashkent"): (None, _DESISTIU07),
    ("2007", "To'palang Sariosiyo"): (None, _DESISTIU07),
    ("2007", "Metallurg Bekabad"): ("rebaixado", "rebaixado em campo (15º, abaixo da linha); ficou na liga pela desistência "
                                                 "do Traktor e do To'palang: \"Metallurg remained at the top level\" (RSSSF "
                                                 "oez07; D-319)"),
    ("2008", "Bukhara"): ("rebaixado", "rebaixado em campo (15º, abaixo da linha); ficou na liga pela desistência do "
                                       "Dostlik, promovido: \"Buxoro escaped relegation due to the withdrawal of promoted "
                                       "club Dostlik\" (RSSSF oez08; D-319)"),
    ("2011", "Qizilqum"): ("rebaixado", "rebaixado em campo (13º, abaixo da linha); ficou na liga porque o Guliston, "
                                        "promovido, teve a licença negada em janeiro de 2012: \"Qizilqum remained at the top "
                                        "level\" (RSSSF oez2011; D-319)"),
    ("2017", "Mash'al Mubarek"): ("rebaixado", "licença negada: foi para a Pro Liga de 2018 (RSSSF oez2017: \"Denied "
                                               "License\"; Wikipédia ru 2017: \"Выбывание в Про-лигу 2018\")"),
    ("2017", "Obod"): (None, "desistiu depois da 23ª rodada; os jogos que faltavam ficaram como derrotas dadas (RSSSF "
                             "oez2017)"),
    ("2017", "Sogdiana Jizzakh"): ("rebaixado", _LICENCA17),
    ("2017", "Neftchi Fergana"): ("rebaixado", _LICENCA17),
    ("2021", "Mash'al Mubarek"): (None, "perdeu a repescagem para o Olimpik Toshkent (1-3, 02/12/2021; RSSSF oez2021: "
                                        "\"Mash'al Muborak relegated\")"),
    ("2022", "Lokomotiv Tashkent"): (None, "perdeu a repescagem para o Turon Yaypan (1-2, 25/11/2022; RSSSF oez2022: "
                                           "\"Lokomotiv relegated\")"),
    ("2024", "Olympic Tashkent"): (None, "perdeu a repescagem (0-1 para o Sho'rtan em 04/12 e 1-2 para o Metallurg em "
                                         "09/12/2024; RSSSF oez2024: \"Olimpik relegated\")"),
    ("2024", "Metallurg Bekabad"): ("", "ganhou a repescagem (\"Metallurg keep their place\", RSSSF oez2024), mas desistiu "
                                        "da liga de 2025 \"due to the failure to find a private investor\" e foi "
                                        "substituído pelo Xorazm (RSSSF oez2025)"),
}
# UZB1-019
_TAXA = ("3 pontos tirados por não pagar a taxa de participação (RSSSF oez04: \"3 points deducted for non-payment of "
         "participation fees\"; Wikipédia ru 2004)")
PUNICAO = {
    ("2004", "Surkhon Termez"): _TAXA,
    ("2004", "Bukhara"): _TAXA,
    ("2016", "Shurtan Guzar"): "3 pontos tirados, motivo não informado (RSSSF oez2016: \"Sho'rtan 3 points deducted\"; a "
                               "Wikipédia ru também só diz \"снято 3 очка\")",
}
# UZB1-018
NOTA_EDICAO = {
    "1999": "nenhum rebaixado (RSSSF oez99: \"No teams were relegated\"); a liga passou a 20 clubes em 2000",
    "2014": "nenhum rebaixado: a liga passou a 16 clubes em 2015 (RSSSF oez2014: \"no clubs relegated as league was "
            "extended to 16 clubs for 2015\")",
}
# UZB1-024 (D-135 a): refundação, dois clubes; a nota nos dois
_KOKAND = ("o Kokand 1912 de hoje se diz o mesmo clube (fundado em 1912; Wikipédias en e ru), mas o clube \"deixou de "
           "existir\" em 2010-2011 e foi \"revivido\" em 2012: dois cadastros pela regra da refundação (D-29 a; D-135 a)")
NOTA_CLUBE = {"Kokand": _KOKAND, "Kokand 1912": _KOKAND}
# UZB1-025 (D-135 c)
OBS_LINHA = {
    ("2000", "Guliston"): "a RSSSF (oez99) diz que o FK Yangiyer \"moved to Gulistan and renamed FK Gulistan\"; as "
                          "Wikipédias en e ru contam 2000 como temporada do Guliston, e é onde ele fica (D-135 c)",
}
# UZB1-013 e UZB1-021 (D-75: artilheiro só onde duas fontes se conferem)
ARTILHEIRO = {
    "1995": [("Oleg Shatskix", "Navbahor Namangan", 26, "RSSSF oez95 (\"Oleg Shatskix [POLITOTDEL-2, NAVBAHOR-24] 26\") e "
                                                        "Wikipédia ru 1995 (26 gols; D-75)")],
    "2000": [("Ja'far Irismetov", "Dustlik", 45, "RSSSF oez00 (\"Irismetov (Dustlik) 45\") e Wikipédia ru 2000 (Джафар "
                                                 "Ирисметов, 45 gols; D-75)")],
    # 2003 (pendências de fonte de 25/12/2026): a página da temporada (oez03) dá 25 e 21; a lista de artilheiros da
    # própria RSSSF (oeztops, Sardorbek Yusupov, 2008) e a Wikipédia ru dão os dois com 26, e a Wikipédia en (lista de
    # campeões e artigo do jogador) dá o Idiatullin com 26: ficam os dois com 26 (3 fontes contra a página da temporada)
    "2003": [("Marsel Idiatullin", "Qizilqum", 26, "RSSSF oeztops (\"2003 Marsel Idiatullin Qizilqum 26 / Shuhrat "
                                                   "Mirxoldirshayev Navbahor 26\"), Wikipédia ru 2003 e Wikipédia en (26 "
                                                   "gols; D-75); a página oez03 dá 25"),
             ("Shuhrat Mirxoldirshoyev", "Navbahor Namangan", 26, "RSSSF oeztops e Wikipédia ru 2003 (26 gols; D-75); a "
                                                                  "página oez03 dá 21")],
    "2004": [("Shuhrat Mirxoldirshoyev", "Navbahor Namangan", 31, "RSSSF oez04 e Wikipédia ru 2004 (31 gols; D-75); a soma "
                                                                  "dos gols com autor dá 29")],
    "2005": [("Anvar Soliyev", "Pakhtakor", 29, "RSSSF oez05 e Wikipédia ru 2005 (29 gols; D-75)")],
    # RC5-316: a soma dos gols com autor (transfermarkt) dá 26; as Wikipédias ru e en dão 27
    "2017": [("Marat Bikmaev", "Lokomotiv Tashkent", 27, "Wikipédia ru e en 2017 (27 gols; D-75); a soma dos gols "
                                                         "com autor (transfermarkt) dá 26")],
    "2024": [("Dragan Ćeran", "Pakhtakor", 13, "RSSSF oez2024 e Wikipédia ru 2024 (13 gols; D-75)")],
}
# RC5-316 (D-75): a 2ª fonte dos artilheiros pela soma dos gols com autor (Wikipédia ru e en, artigo da temporada); RC5-318:
# uma grafia só por jogador nos artilheiros (a da Wikipédia en: Dragan Ćeran, Igor Sergeyev)
SEGUNDA_FONTE = {
    # D-324 (02/01/2027): os artilheiros que eram só pela soma ganham a lista que confere (a soma cobre 95% ou mais e a
    # temporada tem todos os jogos; a lista não é a página dos jogos: a oeztops da RSSSF é outra página, de Sardorbek
    # Yusupov, e as Wikipédias ru e en, os artigos da temporada)
    "1992": [("Valeriy Kechinov", "Valeriy Kechinov", 24, "RSSSF oeztops (\"1992 Valeriy Kechinov Paxtakor 24\") e "
                                                          "Wikipédia ru 1992 (\"Бомбардиры\": Валерий Кечинов, 24; D-324); "
                                                          "a Wikipédia en dá 22")],
    # 1993 (D-324 regra 3, D-253): a soma cobre 711 de 714 gols e dá 24, como a Wikipédia ru e a tabela "Top scorer" da en;
    # a oeztops da RSSSF e a caixa da Wikipédia en dão 26: fica o da soma
    "1993": [("Rustam Do'rmonov", "Rustam Do'rmonov", 24, "Wikipédia ru 1993 (\"Бомбардиры\": Рустам Дурманов, 24) e "
                                                          "Wikipédia en 1993 (tabela \"Top scorer\": Rustam Durmonov, 24; "
                                                          "D-324); a RSSSF oeztops e a caixa da Wikipédia en dão 26 (D-253: "
                                                          "fica o da soma, que cobre 711 de 714 gols)")],
    "2006": [("Pavel Solomin", "Pavel Solomin", 21, "RSSSF oeztops (\"2006 Pavel Solomin Traktor 21\"), Wikipédia ru e en "
                                                    "2006 (21 gols; D-324)")],
    "2007": [("Ilhom Mo'minjonov", "Ilhom Mo'minjonov", 21, "RSSSF oeztops (\"2007 Ilhom Mo'minjonov Lokomotiv-5, "
                                                            "Quruvchi-16 21\"), Wikipédia ru e en 2007 (21 gols; D-324)")],
    "2008": [("Server Jeparov", "Server Jeparov", 19, "RSSSF oeztops (\"2008 Server Jeparov Bunyodkor 19\"), Wikipédia ru "
                                                      "e en 2008 (19 gols; D-324)")],
    "2022": [("Dragan Ćeran", "Dragan Ćeran", 20, "Wikipédia ru e en 2022 (20 gols; D-324)")],
    "2023": [("Dragan Ćeran", "Dragan Ćeran", 13, "Wikipédia ru e en 2023 (13 gols; D-324)")],
    "2025": [("Igor Sergeyev", "Igor Sergeyev", 20, "Wikipédia ru e en 2025 (20 gols; D-324)")],
    "2026": [("Ljupčo Doriev", "Ljupčo Doriev", 16, "Wikipédia ru e en 2026 (16 gols, os dois; D-324)"),
             ("Temurxo'ja Abduxoliqov", "Temurxo'ja Abduxoliqov", 16, "Wikipédia ru e en 2026 (16 gols, os dois; D-324)")],
    "2009": [("Rivaldo", "Rivaldo", 20, "Wikipédia ru e en 2009 (20 gols; D-75)")],
    "2010": [("Nosir Otakuziev", "Nosir Otakuziev", 13, "Wikipédia ru e en 2010 (13 gols; D-75)"),
             ("Alisher Kholikov", "Alisher Kholikov", 13, "Wikipédia ru e en 2010 (13 gols; D-75)")],
    "2013": [("Oleksandr Pyshchur", "Oleksandr Pyshchur", 19, "Wikipédia ru e en 2013 (19 gols; D-75)")],
    "2014": [("Artur Gevorkyan", "Artur Gevorkyan", 18, "Wikipédia ru 2014 (18 gols; D-75; a en não dá o artilheiro)")],
    "2015": [("Igor Sergeyev", "Igor Sergeyev", 24, "Wikipédia ru 2015 (24 gols; D-75); a Wikipédia en dá 23")],
    "2019": [("Dragan Ćeran", "Dragan Ćeran", 23, "Wikipédia ru e en 2019 (23 gols; D-75)")],
    "2020": [("Dragan Ćeran", "Dragan Ćeran", 20, "Wikipédia ru e en 2020 (20 gols; D-75), com o gol contra do 2020-0138 "
                                                  "(GOL_CORRIGE)")],
    "2021": [("Dragan Ćeran", "Dragan Ćeran", 16, "Wikipédia ru e en 2021 (16 gols; D-75)")],
}
# pendências de fonte de 25/12/2026: temporadas em que a soma dos gols com autor (transfermarkt e site da liga) não fecha
# com nenhuma lista de artilheiros: fica sem artilheiro
SEM_ARTILHEIRO = {
    "2011": "a soma dos gols com autor (445 de 452) dá Milos Trifunovic com 16; a lista de campeões da Wikipédia en dá 17 "
            "e a ru não tem a lista",
    "2012": "a soma dos gols com autor (455 de 460) dá Anvar Berdiev com 18; a lista de campeões da Wikipédia en dá 19 e "
            "a ru não tem a lista",
}
# UZB1-013: a RSSSF escreve "Soliyev" em 13 gols do Pakhtakor de 2005 e "Anvar Soliyev" em 16; 13 + 16 = 29, o total do
# artilheiro na RSSSF e na Wikipédia ru
NOME_GOL = {("2005", "Pakhtakor", "Soliyev"): "Anvar Soliyev"}
# RC5-348 (revisão de 29/12/2026): uma grafia só por jogador também nos gols e nos cartões, a dos artilheiros (Wikipédia
# en; RC5-318), em todas as temporadas: "Dragan Cheran" (site da liga, 2019-2021) e "Dragan Ceran" (transfermarkt, Nasaf 2016-2018) são
# o Dragan Ćeran (o mesmo jogador 35976 do transfermarkt de 2015 a 2025 e 344 do site de 2019 a 2025; em 2024 o site e a
# RSSSF dão os mesmos gols como "Dragan Cheran" e "Dragan Ćeran"); "Igor Sergeev" (transfermarkt e site, 2013-2020) é o
# Igor Sergeyev (o mesmo jogador 185372 do transfermarkt de 2012 a 2024 e 2975 do site de 2019 a 2025; em 2025 o site dá
# "Igor Sergeev" e a RSSSF, "Igor Sergeyev")
NOME_UNICO = {"Dragan Cheran": "Dragan Ćeran", "Dragan Ceran": "Dragan Ćeran", "Igor Sergeev": "Igor Sergeyev"}
# RC5-315 e RC5-317
GOL_CORRIGE = {
    ("2020", "Surkhon Termez", "Pakhtakor", "Dragan Cheran", 43, 1): {
        "jogador": "Asror Gafurov", "tipo": "contra",
        "motivo": "o 2º gol (43') do Surkhon 0-6 Pakhtakor, que o site da liga dá ao Dragan Cheran, é gol contra do Asror "
                  "Gafurov (grafia do site nos lances), do Surkhon: notícia do próprio site de 22/12/2020 (\"Dragan Cheran hisobiga yozilgan ikkinchi "
                  "gol ... avtogol deb topildi\"; \"Asror G‘ofurov, 43 avtogol (0:2)\"; "
                  "https://web.archive.org/web/20221005223851/https://pfl.uz/uzb/news/detail/12881, cópia em "
                  "data/coleta/uzb-1/pfl/noticia_12881.txt), citada pela Wikipédia en 2020 (Ćeran com 20 gols)"},
    ("2017", "Pakhtakor", "Qizilqum", "Jamshid Iskanderov", 74, 2): {
        "minuto": None,
        "motivo": "o transfermarkt dá os dois gols de pênalti do Jamshid Iskanderov (2-1 e 3-1) no mesmo minuto (74'): o 2º "
                  "fica sem minuto"},
}
# D-259 (29/12/2026): jogo suspenso e completado depois, do minuto em que parou: um jogo só, com o placar final e a data
# do início. 2019, rodada 26 (RSSSF oez2019): os dois jogos pararam pela neblina em 30/11/2019 (Andijon x Qizilqum aos
# 52', 0-0; Qo'qon x Navbahor no intervalo, 1-1) e foram completados em 01/12/2019 ("[remaining 38']", "[second half]").
# O id segue a ordem pela data do complemento (a de antes); sai a nota da escolha da data (era a do complemento) e o
# "[second half]" lido como autores. Chave (temporada, data do complemento, mandante, visitante) -> data do início
SUSPENSOS = {
    ("2019", "2019-12-01", "Andijon", "Qizilqum"): "2019-11-30",
    ("2019", "2019-12-01", "Kokand 1912", "Navbahor Namangan"): "2019-11-30",
}
