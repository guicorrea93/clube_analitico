"""Correções e explicações da coleta do campeonato nacional de Madagascar, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- TROCA_FAIXA: grafia curta que, num trecho da página, é um clube certo (o mesmo nome é outro clube em outro grupo):
  (página, linha inicial, linha final) -> [(regex, troca)].
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # 2002, fase final, 6ª rodada: "AS ADEMA      149-0 SOE" (o placar de três algarismos não é lido pelo leitor comum);
    # a tabela conta o 149-0 ("1.AS Adema  6  4  1  1 153-  2 13", "3.Stade Olympique de l'Emyrne  6  1  3  2  5-154")
    "2002": [{"mandante": "AS Adema", "visitante": "SOE", "gm": 149, "gv": 0, "fase": "Fase final", "rodada": 6,
              "data": "2002-10-31", "base": "rsssf", "fonte_id": "rsssf:madag02:123",
              "obs": "o SOE marcou 149 gols contra em protesto contra uma decisão do árbitro (\"SOE scored 149 own goals "
                     "in protest over a refereeing decision\"); a tabela da página conta o placar"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2008, "Carré d'As": os jogos põem o "Varatraza Antsohihy", mas quem ganhou o grupo 2 da 2ª fase e está na tabela
    # final é o Voromaherin'Alaotra ("3.Voromaherin'Alaotra (Alaotra Mangoro)  3  1  0  2  4- 7  3", a campanha exata dos
    # três jogos); o Varatraza foi 2º do grupo 4
    **{("madag08", n): ("Varatraza Antsohihy", "Voromaherin Alaotra",
                        "os jogos do Carré d'As põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o "
                        "Voromaherin'Alaotra (a campanha dos três jogos é a dele na tabela)") for n in (269, 274, 280)},
    # notas entre colchetes na linha de baixo de um jogo, que o leitor comum tomava pelos autores dos gols: saem (o que
    # dizem fica na explicação da edição ou no jogo)
    ("madag98", 15): ("[DSA = Domoina Soavina Atsimondrano]", "", "a nota da sigla não é a lista dos autores"),
    ("madag99", 66): ("Domoina Soavina Atsimondrano", "Domoina Soavina Atsimondrano  [4-3 pen]",
                      "a nota de baixo (\"AS Fortior won 4-3 on penalties\") vai para o jogo, como os pênaltis"),
    ("madag99", 67): ("[AS Fortior won 4-3 on penalties]", "", "a nota dos pênaltis foi para a linha do jogo"),
    ("madag05", 219): ("[no extra time played]", "", "a nota (sem prorrogação) não é a lista dos autores"),
    ("madag05", 226): ("[USJF/Ravinala refused to play, stating several regulations (to", "",
                       "a nota do W.O. não é a lista dos autores (fica na explicação de 2005)"),
    ("madag05", 227): ("have same referees) were not followed; Uscafoot won by default]", "",
                       "a nota do W.O. não é a lista dos autores (fica na explicação de 2005)"),
    # 2000, final: "Lydien (2nd half extra time on penalty)": o leitor tomava a nota pelo nome; o gol foi de pênalti no
    # 2º tempo da prorrogação (sem o minuto)
    ("madag00", 164): ("Lydien (2nd half extra time on penalty)", "Lydien (pen)",
                       "o gol do Lydien foi de pênalti no 2º tempo da prorrogação (a página não dá o minuto)"),
    # 2007, 3ª fase, grupo 1: duas linhas da tabela com 3 jogos e só 2 resultados (V+E+D); os três jogos de cada clube
    # dão uma derrota a mais (o FC Fagnany perdeu de Ajesaia e de Top Sport; o FC Tiko, os três)
    ("madag07", 316): ("3  1  0  1  3- 4", "3  1  0  2  3- 4", "a linha soma 2 resultados em 3 jogos; os jogos do FC "
                                                              "Fagnany dão 1 vitória e 2 derrotas (3-4)"),
    ("madag07", 317): ("3  0  0  2  1- 7", "3  0  0  3  1- 7", "a linha soma 2 resultados em 3 jogos; os jogos do FC "
                                                              "Tiko dão 3 derrotas (1-7)"),
}
TROCA_FAIXA: dict[tuple[str, int, int], list[tuple[str, str]]] = {
    # 2003, 2ª fase: o "FC Jirama" do grupo A é o de Mahajanga (a tabela: "3.FC JIRAMA (Mahajanga)"); o do grupo B, o de
    # Antsirabe ("1.FC JIRAMA (Antsirabe)")
    ("madag03", 120, 138): [(r"\bFC Jirama\b(?! \()", "FC Jirama Mahajanga")],
    ("madag03", 139, 157): [(r"\bFC Jirama\b(?! \()", "FC Jirama Antsirabe")],
    # 2003, final: a escalação do Ecoredipharm, na linha de baixo dos autores, era juntada a eles: sai
    ("madag03", 282, 288): [(r"^.*$", "")],
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2005, 1ª fase: os cinco últimos jogos da lista do grupo F são do grupo B (RFM Mahasolo, AS Fortior, FC Ivato, Ascum,
    # Académie Ny Antsika e TAM Morondava, os clubes do grupo B)
    **{("2005", f"madag05:{n}"): {"grupo": "B", "motivo": "jogo do grupo B listado no fim do grupo F (os dois clubes são "
                                                          "do grupo B)"} for n in (81, 82, 83, 84, 85)},
    # 2005, 1ª fase, grupo F: "USERJ had their matches against ASUT Toliara and USJF/RAVINALA awarded against them for
    # using an ineligible player" (o placar dado não vem; o jogo com o ASUT não está na página)
    ("2005", "madag05:78"): {"esp": "wo_v", "motivo": "a página diz que o jogo foi dado ao USJF/Ravinala (o USERJ usou "
                                                      "um jogador irregular), sem o placar dado"},
    # 2002, 1ª fase: "FCO   awd DSA   [FCO dns, awarded 0-0 win to DSA, cancelled?]": a tabela não conta o jogo (o DSA com 6
    # jogos; o FCO saiu e não está na tabela)
    ("2002", "madag02:35"): {"esp": "anulado", "motivo": "o FCO não compareceu (\"awarded 0-0 win to DSA, cancelled?\") e "
                                                         "a tabela não conta o jogo (o DSA tem 6 jogos)"},
    # 2003, 3ª fase: "DSA   awd Aigles   [Aigles dns]": vitória do DSA sem gols ("[*] w/o goals awarded match round 1")
    ("2003", "madag03:238"): {"esp": "wo_m", "motivo": "o Aigles não compareceu (\"Aigles dns\"): vitória do DSA, que a "
                                                       "tabela conta sem gols (\"w/o goals awarded match round 1\")"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2002": [("FCE de Toamasina", "desistiu durante a 1ª fase (\"FCE apparently withdrew during the competition\"); o "
                                  "jogo com o AS Adema não foi jogado"),
             ("Fortior Club de la Côte Ouest", "não compareceu à 1ª rodada (\"FCO dns\") e saiu (\"FCO replaced by Fortior "
                                               "(Toamasina)?\"); a tabela não conta o jogo")],
    "2006": ("VKT Vangaindrano", "desistiu antes de jogar (\"VKT Vangaindrano withdrew\")"),
    "2007": [("COSMI Itasy", "excluído depois de não comparecer à 1ª rodada (\"COSMI excluded after no show in first "
                             "round\"); a tabela do grupo 4 não conta os três W.O."),
             ("FC Imango", "excluído depois de não comparecer à 1ª rodada (\"FC Imango excluded after no show in first "
                           "round\"); a tabela do grupo 5 não conta os três W.O.")],
    "2010": [("AS Espoir Ambovombe", "desistiu antes de jogar (\"AS Espoir Ambovombe (withdrew)\")"),
             ("PFV Vangaindrano", "desistiu antes de jogar (\"PFV Vangaindrano (withdrew)\")")],
    "2019": [("3FB Betsiboka", "desistiu antes de jogar (\"3FB Betsiboka (withdrew)\")"),
             ("AJSM de Maintirano", "desistiu antes de jogar (\"AJSM (Maintirano) (withdrew)\")")],
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2024/25", "madag2025:149"): "tabela do começo do grupo nacional (\"Table at start\": só o jogo transportado das "
                                  "conferências)",
}
_CNAPS = ("O ogol chama a Disciples FC de \"CNaPS Sport\" (usa a página do clube antigo para o clube da fusão de 2021): "
          "os jogos casam com os da Disciples FC na RSSSF.")
EXPLICACOES: dict[str, list[str]] = {
    "1969": ["Divergência que fica: as Wikipédias fr e en dão o USCA Foot; vale a RSSSF (US Fonctionnaires), com a "
             "Wikipédia pt e o ogol (decisão do Guilherme, 23/12)."],
    "2002": ["Fase final, 6ª rodada: AS Adema 149-0 SOE, o recorde mundial de placar (gols contra do SOE em protesto); a "
             "linha da página tem placar de três algarismos e entra à mão (EXTRAS). USA x DSA, a última partida, não foi "
             "jogada (\"DSA finished second so did not lose this match\")."],
    "2003": ["2ª fase: o \"FC Jirama\" do grupo A é o de Mahajanga e o do grupo B o de Antsirabe, como as tabelas dos "
             "grupos (TROCA_FAIXA). 3ª fase, grupo A: o Lazan'Antalaha desistiu e os cinco jogos dele não foram "
             "jogados; a tabela dá 8 pontos ao FC Jirama de Antsirabe, com 2 vitórias e 1 empate (7): fica a tabela "
             "publicada."],
    "2005": ["1ª fase: a página não traz tabelas (os clubes que não passaram de fase ficam com a campanha calculada) e "
             "lista no grupo F cinco jogos do grupo B (CORRIGE); o jogo do USERJ com o USJF/Ravinala foi dado ao USJF "
             "(jogador irregular), sem o placar dado.",
             "Final: 0-0 em 20/11/2005 (sem prorrogação); o jogo de desempate de 27/11 foi adiado e o de 04/06/2006 não foi "
             "jogado: o USJF/Ravinala se recusou e o USCA Foot ganhou por W.O. (\"Uscafoot won by default\"), campeão como "
             "na lista da RSSSF."],
    "2007": ["3ª fase, grupo 1: as linhas do FC Fagnany e do FC Tiko na tabela somam 2 resultados em 3 jogos; os jogos "
             "dão uma derrota a mais a cada um (CONSERTA_TEXTO). 1ª fase, grupo 5: a tabela dá 1 ponto ao FC JEM, com 1 "
             "jogo e 1 derrota (o W.O. sobre o FC Imango, excluído, não conta): fica a tabela publicada."],
    "2008": ["Carré d'As: os três jogos põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o "
             "Voromaherin'Alaotra (vencedor do grupo 2 da 2ª fase; o Varatraza foi 2º do grupo 4), com a campanha exata "
             "dos três jogos: o nome foi trocado nos jogos (CONSERTA_TEXTO)."],
    "2010": ["Dois empates triplos foram decididos num \"Playoff\" de três clubes em turno único (o grupo F da Phase 1 e "
             "o grupo 2 da Phase 2), com tabela própria (\"all wins counted for 3 points and all losses for 0, whether "
             "after 90 minutes, extra time or penalties\"): ficam como \"Grupo de desempate\"."],
    "2011": ["Divergência que fica (sem terceira fonte independente): na tabela do grupo 2 da Phase 2, o Académie Ny "
             "Antsika tem 2-2 nos gols, mas os três jogos somam 3-3 (2-0 ASJF Capricorne, 1-1 ASCUM, 0-2 FCE; os outros "
             "três clubes do grupo fecham); a Wikipédia fr copia a tabela da RSSSF."],
    "2021": ["O ogol tem 8 jogos de abril e maio de 2021 com o resultado \"ANU\" (não jogados: a RSSSF diz que os jogos "
             "que faltavam não foram disputados); ficam fora do casamento."],
    "2021/22": ["O ogol põe a ida das quartas de final em 17/03/2022, antes do fim das conferências (27/03); fica a data "
                "da RSSSF (10/04), e os 4 jogos não casam (o placar é o mesmo).", _CNAPS],
    "2024": [_CNAPS],
    "2024/25": ["As três conferências do começo (Norte, Centro e Sul, de 30/11 a 15/12/2024) foram anuladas na "
                "reorganização: quatro clubes (3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC) se recusaram a jogar no "
                "formato novo e foram excluídos, e os outros doze foram para um grupo nacional único, com o resultado do "
                "primeiro jogo transportado. Entram, como a RSSSF, o grupo nacional e o playoff; o jogo da 2ª rodada da "
                "conferência Norte (Tsaramandroso Formation 1-2 Fosa Juniors) fica de fora (\"annulled after "
                "reorganisation\").", _CNAPS],
    "2025/26": [_CNAPS],
}
