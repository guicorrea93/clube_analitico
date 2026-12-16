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
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    ("2001", 1): ("Zarafshon       0.2     Pakhtakor", "Zarafshon       0-2     Pakhtakor",
                  "a RSSSF (oez01, rodada 17) escreve o placar com ponto (\"0.2\"); com 0-2 a tabela da RSSSF fecha para "
                  "os dois clubes"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
_MANDO = ("o ogol inverte o mando ({o}); a RSSSF (rodada {r}) dá {c}, e com o mando do ogol o par {o2} jogaria duas "
          "vezes em casa e o outro nenhuma")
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
}
# temporadas em que a tabela da RSSSF conta os jogos dados (W.O., "awarded" 3-0) sem os gols: a conferência da tabela
# conta esses jogos com 0-0 de gols (o pacote fica com o placar dado, 3-0)
AWD_SEM_GOLS = {"1992", "1994", "1995"}
_SEM_GOLS = ("a tabela da RSSSF conta os jogos dados (W.O., \"awarded\") sem os gols: o pacote fica com o placar dado "
             "(3-0) e a conferência da tabela conta esses jogos sem gols")
TABELA_RSSSF = {
    "1992": _SEM_GOLS + " (10 jogos dados)",
    "1994": _SEM_GOLS + " (1 jogo dado, Orol 3-0 Guliston)",
    "1995": _SEM_GOLS + " (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais "
                        "na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) tem a "
                        "mesma data do Neftchi 3-1 Politotdel (28/10, rodada 24), como na RSSSF; os jogos com \"[?]\" "
                        "na página ficam sem data",
    "1996": "a RSSSF não tem 3 jogos (Neftchi x Kosonsoy, MHSK x Neftchi e Andijon x Navbahor)",
    "1999": "a RSSSF não tem o Yangiyer x Metallurg",
    "2000": "a RSSSF não tem 10 jogos (\"other matches still to be played\" na rodada 32 e \"Zarafshon lt. Traktor\", "
            "derrota sem placar)",
    "2001": "a RSSSF não tem 11 jogos (adiados, \"ppd\", sem o jogo depois, e \"Traktor ??? Sugdiyona\"); 4 pares têm "
            "o mesmo mando duas vezes, e o Academia (rodada 33) e o Neftchi (rodada 34) têm dois jogos cada um na mesma "
            "rodada, com a data dela (um deles é jogo adiado); \"Surkhon +:- Semurg\" (vitória dada sem placar) fica 3-0",
    "2005": "a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos "
            "da própria RSSSF (sem outra fonte com os jogos; fica a lista de jogos)",
    "2011": "a tabela da RSSSF dá 1 gol a mais ao Bunyodkor e 1 a menos ao Qizilqum que os jogos do ogol e a matriz de "
            "resultados da Wikipédia (Qizilqum 1-3 Bunyodkor e Bunyodkor 3-1 Qizilqum nas duas): ficam os jogos",
    "2012": "a tabela da RSSSF dá 1 gol a mais ao Buxoro contra o Andijon que os jogos do ogol e a matriz da Wikipédia "
            "(Andijon 1-2 Buxoro e Buxoro 1-0 Andijon nas duas): ficam os jogos",
}
