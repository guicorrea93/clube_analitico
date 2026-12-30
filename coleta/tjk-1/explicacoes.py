"""Correções e casos especiais da liga do Tajiquistão, com a prova de cada um.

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
- NOTA_CLUBE, CIDADE_EPOCA: notas de todas as linhas de um clube e a cidade de cada época (D-29 a 1), na observação da
  classificação (notas_clube junta as duas).
"""
from __future__ import annotations

_P2026 = ("a tabela da RSSSF numera o Parvoz (18 pontos) como 11º, acima do Sardor (17 pontos), numerado 10º e marcado para "
          "a repescagem (\"Relegation Playoff\", a vaga do 11º): as posições estão trocadas; a tabela da Wikipédia dá o "
          "Parvoz em 10º e o Sardor em 11º")
_M2017 = ("mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): "
          "o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF "
          "o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do "
          "Istiqlol); a tabela não muda")
CONSERTA_TEXTO: dict = {
    ("2006", 1): ("Week 1 [Apr 23]", "Week 1",
                  "a \"Week 1 [Apr 23]\" da RSSSF lista 9 jogos, com o Saroykamar, o Hujand, o Dinamo, o Olimi Karimzod, o "
                  "Oriyono, o Parvoz e o TojikTelecom duas vezes: são jogos de mais de uma rodada sob a mesma data; os 9 "
                  "ficam sem a data"),
    ("2014", 1): ("[Oct 15\nRegar-TadAZ", "[Oct 15]\nRegar-TadAZ",
                  "a data \"[Oct 15\" da 12ª rodada sem o \"]\": a leitura tomava a linha seguinte (Regar-TadAZ 3-0 Vahsh) "
                  "como autores do jogo de cima e perdia o jogo; com ele, a tabela da RSSSF fecha"),
    ("2017", 1): ("Istiqlol     6-0 Barki        ", "Barki        0-6 Istiqlol     ", _M2017),
    ("2017", 2): ("Barki        2-2 Istiqlol     ", "Istiqlol     2-2 Barki        ", _M2017),
    ("2017", 3): ("Regar-TadAZ  0-0 Istiqlol     ", "Istiqlol     0-0 Regar-TadAZ  ", _M2017),
    ("2017", 4): ("Istiqlol     5-1 Vahsh        ", "Vahsh        1-5 Istiqlol     ", _M2017),
    ("2026", 1): ("11.Parvoz (Bobojon Ghafurov)", "10.Parvoz (Bobojon Ghafurov)", _P2026),
    ("2026", 2): ("10.Sardor (Tursunzoda)", "11.Sardor (Tursunzoda)", _P2026),
}
# os jogos dados que a página não lista um a um: temporada -> {"clube" (o que perdeu todos), "pro", "contra" (o placar
# dado, do lado dele), "nota" (o texto da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {}
_DALERON = ("o ogol dá o mesmo código (314221) ao Daleron-Uroteppa de 2014 e 2015 e ao Istaravshan (2017), de 2019 em "
            "diante, e chama os dois de \"Istaravshan\"; a RSSSF (\"Daleron-Öroteppa Istaravshan\") e a Wikipédia (o artigo \"FK "
            "Daleron-Uroteppa\": formado pelos jogadores que saíram do FK Istaravshan, ficou com a vaga dele na liga) o "
            "separam (clubes_tjk.py)")
OGOL_CORRIGE: dict = {
    ("2014", "Istaravshan"): {"clube": "Daleron-Uroteppa", "motivo": _DALERON},
    ("2015", "Istaravshan"): {"clube": "Daleron-Uroteppa", "motivo": _DALERON},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o artilheiro pela lista da página (a soma dos gols com autor fica abaixo): temporada -> (jogador, clube, gols, fonte)
ARTILHEIRO: dict = {
    # 2020: a soma das súmulas do transfermarkt (263 de 278 gols) fica abaixo dos 95%, mas as três fontes dão o mesmo
    "2020": ("Ilkhomdzhon Barotov", "Istaravshan (2017)", 18,
             "lista \"Topscorers\" da RSSSF (\"18 Ilhom Barotov (Istaravşan)\") e Wikipédia (\"top_goalscorer = Ilhomjon "
             "Barotov (18 goals)\"), que se conferem; a soma dos gols das súmulas do transfermarkt (87 de 90 jogos) também "
             "dá 18"),
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1993": "a tabela da RSSSF dá 30 jogos ao Khulbuk Vose (o Hulbuk Vose), mas 7-6-15 somam 28, e a soma da tabela tem 2 "
            "vitórias a mais que derrotas (205 e 203): faltam 2 derrotas do Khulbuk, provavelmente dois jogos dados aos "
            "adversários; a Wikipédia dá 28 jogos com os mesmos números; fica a tabela da RSSSF como está",
    "2011": "os jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 3 clubes: Barkchi Hisor (o Energetik) "
            "79-63 nos jogos e 78-64 na tabela; Khayr Vahdat 16-3-21 e 59-63 x 17-3-20 e 61-59; CSKA Pamir 17-4-19 e 68-68 x "
            "16-4-20 e 65-69; a busca dos placares mostra que a tabela fecha com o CSKA Pamir 3-0 Khayr de 19/10 como 0-1 e "
            "mais um jogo do Khayr com o Energetik trocado (três combinações possíveis), mas não há outra fonte com os jogos "
            "(a RSSSF só tem a tabela, a Wikipédia não tem a matriz): ficam os placares do ogol",
    "2015": "a matriz da Wikipédia dá Daleron-Uroteppa 0-3 Khayr Vahdat (a RSSSF e o ogol, 3-0) e Khayr Vahdat 3-0 Barkchi "
            "Hisor (a RSSSF, 1-0); fica a RSSSF, que fecha a tabela",
    "2016": "a matriz da Wikipédia dá Khayr Vahdat 0-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF",
    "2017": "a tabela da Wikipédia dá ao Hosilot Farkhor 17-55 (a RSSSF, 16-52, que fecha com os jogos); o ogol dá Istiqlol "
            "5-4 CSKA Pamir em 25/11 (a RSSSF e a matriz da Wikipédia, 2-0): fica a RSSSF",
    "2019": "a RSSSF e o ogol dão os três jogos entre Istiqlol e Vakhsh (Khatlon) na casa do Istiqlol (3-1, 5-0 e 2-2); a "
            "matriz da Wikipédia põe o 2-2 na casa do Vakhsh: fica a RSSSF, com o ogol",
    "2018": "o ogol dá o outro mando, com o placar espelhado, em 5 jogos (Istiqlol x Regar-TadAZ em 1/4, Istiqlol x Kuktosh em "
            "4/4, Vakhsh x Istiqlol em 19/8, Istiqlol x CSKA Pamir e Kuktosh x Regar-TadAZ em 7/11); a lista da RSSSF e as "
            "matrizes da Wikipédia (3 turnos, em duas matrizes) têm os mesmos jogos de cada mando, menos um (a matriz dá "
            "Istiqlol 3-1 Vakhsh; a RSSSF, Vakhsh 0-1 Istiqlol): fica a RSSSF, que fecha a tabela",
    "2020": "o ogol tem 7 placares diferentes da RSSSF, quase todos trocados entre os jogos do mesmo par (Istiqlol 7-0 "
            "Dushanbe-83 em 8/4 e Dushanbe-83 1-2 Istiqlol em 4/10 no ogol estão nas datas trocadas); fica a RSSSF, que "
            "fecha a tabela e bate com a matriz da Wikipédia nos 90 jogos",
    "2022": "a tabela da fase regular da Wikipédia dá ao Ravshan Kulob 19-16 (a RSSSF, 20-17) e ao Ravshan Zafarobod 20-35 "
            "(a RSSSF, 19-34); a matriz dá Ravshan Kulob 3-0 Regar-TadAZ (a RSSSF, 2-0, com os dois autores); fica a RSSSF, "
            "que fecha as tabelas",
    "2024": "a tabela da Wikipédia dá ao Istiqlol 59-11 (a RSSSF, 62-11) e ao Eskhata 34-31 (a RSSSF, 34-34), e a matriz dá "
            "CSKA Pamir 5-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF, que fecha a tabela",
    "2025": "a matriz da Wikipédia dá Regar-TadAZ 2-1 FK Khujand (a RSSSF e o ogol, 1-0, com o autor do gol); fica a RSSSF",
    "2026": "a Wikipédia põe o Ravshan Kulob em 6º, o Vakhsh em 7º e o Barkchi em 8º (os três com 30 pontos); a RSSSF os "
            "ordena pelo confronto direto (Vakhsh 7, Barkchi 5, Ravshan 4 pontos entre eles): fica a ordem da RSSSF",
}
# refundação, dois clubes (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a, e o Pamir Dushanbe; decisão do Guilherme de
# 24/12/2026): a nota nos dois
_ISTARAVSHAN = ("o Istaravshan de hoje, o Istaravshan (2017), se diz o mesmo clube do Istaravshan de 1992 a 2013 (o artigo "
                "\"FC Istaravshan\"), mas o clube deixou de existir por falência no fim de 2013 e voltou em 2017 (Wikipédia "
                "ru: \"прекратил существование из-за банкротства\", \"В 2017 году клуб вновь вернулся\"; a vaga foi para o "
                "Daleron-Uroteppa): dois cadastros pela regra da refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
_HULBUK = ("o Hulbuk de hoje, o Hulbuk (2005), se diz o mesmo clube do Hulbuk Vose de 1993 a 1999 (o artigo \"FC Hulbuk\"), "
           "mas o clube foi dissolvido no fim de 1999 e reativado em 2005 (Wikipédias en e tg: \"the club was dissolved. It "
           "was reactivated in 2005\"; footballfacts: \"Ликвидирован\" em 2000): dois cadastros pela regra da refundação "
           "(D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {"Istaravshan": _ISTARAVSHAN, "Istaravshan (2017)": _ISTARAVSHAN, "Hulbuk Vose": _HULBUK,
              "Hulbuk (2005)": _HULBUK}
# D-29 a 1: cidade de cada época (o clubes.csv tem a última): clube -> [(de, até, cidade, prova)]
CIDADE_EPOCA = {
    "Saykhun Chkalovsk": [(1992, 1992, "Khujand", "RSSSF 1992: \"Saikhun Khodjent\"; Wikipédia ru \"Сайхун\": \"1992 — "
                                                  "«Сайхун» (Худжанд). 1993-1995 — «Сайхун» (Чкаловск)\"; o mesmo clube, "
                                                  "decisão do Guilherme de 24/12/2026")],
}
# a conferência do rebaixamento (parecer da revisão de 30/12/2026): o leitor só via "relegat" na linha da tabela; aqui,
# por prova, quem entra ou sai da marca, conferido contra a temporada seguinte: (temporada, clube) -> (rebaixado, nota)
REBAIXAMENTO = {
    ("1995", "Shukhrat"): (False, "sem a marca de rebaixado: a RSSSF põe \"[relegated?]\" (com interrogação) e o clube "
                                  "acima da linha de corte, que fica entre o 14º e o 15º; a Wikipédia marca só o Saykhun "
                                  "(\"status_SC=R\"); o Shukhrat não está em 1996, mas nenhuma fonte prova a queda"),
    ("1999", "Lokomotiv Dushanbe"): (False, "sem a marca de rebaixado: a RSSSF de 1999 dá \"Relegated\", mas o clube "
                                            "jogou a 1ª divisão de 2000 (RSSSF e Wikipédia de 2000, 10º): o rebaixamento "
                                            "não valeu"),
    ("1999", "Vakhsh Bokhtar"): (False, "sem a marca de rebaixado: a RSSSF de 1999 dá \"Relegated\" ao Nuri Vakhsh, mas o "
                                        "clube jogou a 1ª divisão de 2000 (RSSSF e Wikipédia de 2000: Vakhsh Qorghonteppa, "
                                        "7º): o rebaixamento não valeu"),
    ("2006", "Dinamo Dushanbe"): (True, "rebaixado pela RSSSF (\"Relegated\") e pela Wikipédia (\"status_DD=R\"); em 2007 o "
                                        "Dinamo fica na 1ª divisão pela fusão com o Oriyono (RSSSF 2007: \"Oriyono Dushanbe "
                                        "were renamed Dinamo Dushanbe\"; a Wikipédia \"Dynamo Dushanbe\": \"merged with "
                                        "Oriyono Dushanbe, keeping their name\")"),
    ("2009", "Guardia Dushanbe"): (True, "rebaixado: a Wikipédia de 2009 (\"relegated = Guardia Dushanbe\", "
                                         "\"status_GVA=R\") e a RSSSF de 2010, que põe o Guardia na Liga Avval (a 2ª "
                                         "divisão, 13º)"),
    ("2025", "Hulbuk (2005)"): (True, "rebaixado: perdeu a repescagem (\"Promotion/Relegation Playoff\") para o Sardor "
                                      "Tursunzoda (2-2 e 0-2 na prorrogação; RSSSF: \"Sardor (Tursunzoda) promoted, Hulbuk "
                                      "(Vose) relegated\"); em 2026 está na 2ª divisão"),
}


# D-75: a segunda fonte que confere o artilheiro da soma dos gols com autor (a RSSSF, jogo a jogo): temporada -> texto
ARTILHEIRO_CONFERE = {
    "2022": "confere com a Wikipédia (\"top_goalscorer = Manuchekhr Dzhalilov (16 goals)\" e a tabela \"Top scorers\"); "
            "a lista \"Top scorers\" da RSSSF, com 12, vem antes do grupo do título e do rebaixamento (só a fase regular)",
    "2025": "confere com a lista \"Top scorers\" da RSSSF (\"Paul Seun Komolafe (Xujand/Istiqlol) 12\") e a Wikipédia "
            "(\"top_goalscorer = Paul Komolafe (12)\")",
    "2026": "confere com a lista \"Top scorers\" da RSSSF (\"Muhammadjon Rahimov (Istiqlol) 12\") e a Wikipédia "
            "(\"top_goalscorer = Mukhammadzhon Rakhimov (12)\")",
    # 2023 e 2024: os gols com autor são os das súmulas do transfermarkt (pendência de 30/12/2026)
    "2023": "os gols com autor são os das súmulas do transfermarkt; confere com a Wikipédia (\"top_goalscorer = Alisher "
            "Dzhalilov (13 goals)\")",
    "2024": "os gols com autor são os das súmulas do transfermarkt; confere com a Wikipédia (\"top_goalscorer = "
            "Manuchekhr Dzhalilov (17)\")",
}
# (2021 fica sem artilheiro: a soma das súmulas do transfermarkt dá Manuchekhr Dzhalilov com 19 e a Wikipédia, 18; D-75)


def rebaixamento(tp: str, c: str, caiu: bool) -> tuple[bool, list[str]]:
    """A marca de rebaixado da linha, com a correção por prova (REBAIXAMENTO) e a nota dela."""
    if (tp, c) in REBAIXAMENTO:
        v, nota = REBAIXAMENTO[(tp, c)]
        return v, [nota]
    return bool(caiu), []


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a do clube (NOTA_CLUBE) e a cidade da época (CIDADE_EPOCA)."""
    a = int(tp[:4]) if tp[:4].isdigit() else 0
    notas = [NOTA_CLUBE[c]] if c in NOTA_CLUBE else []
    notas += [f"cidade do clube nesta temporada: {cid} ({prova})" for de, ate, cid, prova in CIDADE_EPOCA.get(c, [])
              if de <= a <= ate]
    return notas
