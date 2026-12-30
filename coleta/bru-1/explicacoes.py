"""Correções e casos especiais da liga do Brunei, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e notas da página da RSSSF que continuam na coluna da direita das linhas de baixo,
  corrigidos antes da leitura: chave (temporada, nº) -> (texto da página, texto corrigido, motivo).
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  data, mandante, visitante) -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos ou as outras fontes que ficam (explicadas), por temporada.
- ARTILHEIRO: o artilheiro publicado (RSSSF ou Wikipédia).
- AUTORES_FORA: trechos da linha de autores da RSSSF que não dá para separar com segurança (ficam em gols_texto).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2005/06", 1): ("DPMM            awd     Wijaya               [awarded 3-0, later annulled; match\n"
                     "Jerudong        4-3     Bandaran              not played, Wijaya did not have \n"
                     "AH United       3-1     Kasuka                enough players]",
                     "DPMM            awd     Wijaya               [awarded 3-0, later annulled; match not played, "
                     "Wijaya did not have enough players]\n"
                     "Jerudong        4-3     Bandaran\n"
                     "AH United       3-1     Kasuka",
                     "8ª rodada: a nota do jogo dado e anulado do DPMM com o Wijaya continua na coluna da direita das "
                     "duas linhas de baixo (Jerudong 4-3 Bandaran e AH United 3-1 Kasuka); juntada à linha dela"),
    ("2007/08", 1): ("Jasni Nasri 23\n[May 6]", "Jasni Nasri 23]\n[May 6]",
                     "16ª rodada, Majra 2-1 Jerudong: o colchete dos autores não fecha antes da data do jogo seguinte "
                     "(\"[May 6]\"), que se perderia"),
    ("2007/08", 2): ("Suhaime Hj Md Yussof l 87", "Suhaime Hj Md Yussof 87",
                     "22ª rodada, MS ABDB 2-2 QAF: um \"l\" solto entre o nome e o minuto do autor"),
    ("2009/10", 1): ("Viban Francis Bayong 15, 51, 78; Md Mardi Mirza", "Viban Francis Bayong 15, 51, 78, Md Mardi Mirza",
                     "2ª rodada, QAF 7-1 Wijaya: o \";\" que separa os lados está também depois do 3º gol do Viban "
                     "Francis Bayong; os 7 autores do QAF (Bayong 3, Mardi Mirza, Adie Arsham, Hardyman, Kamarul "
                     "Ariffin) vêm antes do \";\" do gol do Wijaya (Khairul Fitri Abd Wahab 67)"),
}
JOGO_CORRIGE: dict = {}
# as diferenças que ficam explicadas (a tabela da RSSSF fecha com os jogos da RSSSF em todas as temporadas de tabela
# única); temporada -> nota
TABELA_RSSSF: dict = {
    "2002": "as tabelas da RSSSF dos grupos e da 2ª fase são \"based on known results\" e fecham com os jogos conhecidos, "
            "menos o Army x Kasuka da 2ª fase, que a tabela conta sem os gols (\"[*] w/o goals Army vs Kasuka\"); as "
            "tabelas dos grupos da Wikipédia são iguais às da RSSSF; a da 2ª fase (Pelita Brunei) tem os 7 jogos de "
            "cada clube, que a RSSSF não tem",
    "2003": "a tabela da 2ª fase conta o \"Kota Ranger bt Jerudong\" da 9ª rodada sem os gols: a tabela dos jogos fica com "
            "um jogo a menos para os dois (Kota Ranger 8 jogos, 1-1-6; Jerudong 8 jogos, 1-1-6); o resto fecha, e as três "
            "tabelas da Wikipédia são iguais às da RSSSF",
    "2004": "a tabela da RSSSF fecha com os jogos e é igual à da Wikipédia; a RSSSF anota \"[56-17?]\" no AH United e "
            "\"[35-47?]\" no Kasuka (os gols podem ser outros)",
    "2005/06": "a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 9 clubes; a Wikipédia "
               "põe o DPMM na tabela sem os números",
    "2007/08": "a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 11 clubes; a Wikipédia "
               "põe o Kasuka na tabela sem os números",
    "2011": "a tabela da RSSSF fecha com os 35 jogos e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe também o AH "
            "United, com 0 jogos (a RSSSF não o cita)",
    "2012/13": "a tabela da Wikipédia dá ao MS PPDB 5-1-3, 24-17, e ao Jerudong 1-3-5, 17-17, como se o MS PPDB 1-2 "
               "Jerudong de 26/02/2013 tivesse sido 2-1; a tabela da RSSSF fecha com os jogos dela; fica a RSSSF",
    "2014": "o ogol tem os 72 jogos, mas com as datas marcadas (54 diferentes, até 105 dias), os dois Indera x MS ABDB com "
            "o mando trocado (os mesmos placares) e os placares dos dois QAF x Najip I-Team trocados entre si (ogol: "
            "QAF 1-1 Najip na 6ª rodada e Najip 2-1 QAF na 15ª; RSSSF: QAF 1-2 Najip e Najip 1-1 QAF); a tabela da RSSSF "
            "fecha com os jogos dela e é igual à da Wikipédia (que põe o Majra com 0 jogos); fica a RSSSF",
    "2017/18": "o ogol dá os 110 placares da RSSSF; o Jerudong 0-5 Tabuan Muda da 8ª rodada está no ogol com o ano errado "
               "(20/01/2017; a RSSSF 20/01/2018)",
    "2018/19": "o ogol dá os 89 placares da RSSSF e, em 55 jogos, a data do primeiro jogo da rodada (1 ou 2 dias antes); "
               "ele tem também um Kota Ranger 0-0 MS ABDB em 24/03/2019, e a Wikipédia conta esse jogo como vitória do "
               "Kota Ranger (18 jogos para os dois: MS ABDB 15-1-2, 40-13; Kota Ranger 11-2-5, 50-30); a RSSSF diz que "
               "o jogo, de 30/04/2019, foi abandonado com 1-0 no intervalo e não foi completado nem remarcado, e a tabela "
               "dela (17 jogos para os dois) fecha com os jogos; fica a RSSSF",
    "2020": "o ogol dá os 16 placares da RSSSF (8 com a data um dia antes) e os outros 224 jogos do calendário como "
            "\"ANU\" (não jogados)",
    "2023": "o ogol dá os 126 placares jogados da RSSSF; a tabela da Wikipédia não conta os gols dos três 0-3 dados de "
            "17/11/2023 (Kasuka 88-7, IKLS-MB5 28-36, Panchor Murai 14-53) e tem outros gols no Kota Ranger (39-10) e no "
            "AKSE Bersatu (47-15); a tabela da RSSSF fecha com os jogos dela; fica a RSSSF",
    "2024/25": "o ogol dá Jerudong 2-3 Kuala Belait FC (20/10/2024; a RSSSF 1-4, que fecha a tabela e a Wikipédia "
               "confirma nos gols sofridos do Kuala Belait FC); a tabela da Wikipédia dá um gol a menos ao Kuala Belait "
               "FC e ao Wijaya sofrido (o Kuala Belait FC 1-2 Wijaya de 8/12/2024, que a RSSSF e o ogol dão igual); fica "
               "a RSSSF",
    "2025/26": "os 65 placares da matriz de resultados da Wikipédia batem com os da RSSSF (o MS ABDB 6-0 Wijaya de "
               "18/04/2026 não está na matriz); o ogol tem 6 placares diferentes, todos errados pela matriz (0-0 em três "
               "jogos ainda sem o placar quando a página foi lida, MS PPDB 1-0 MS ABDB, Lun Bawang 6-0 Kota Ranger e Lun "
               "Bawang 3-6 Hawa, o placar de outro jogo); a tabela da Wikipédia dá 34-15 ao MS ABDB (a RSSSF 34-16, que "
               "fecha com os jogos); fica a RSSSF",
}
# o artilheiro publicado: a RSSSF (2004, 2005/06, 2007/08 e 2016) e as listas dos artigos "Brunei Premier League" (2002
# a 2009/10) e "Brunei Super League" (2012/13 em diante) da Wikipédia
ARTILHEIRO: dict = {
    "2002": [{"jogador": "Fadlin Galawat", "clube": "AH United", "gols": 18,
              "fonte": "Wikipédia (Brunei Premier League, \"Top scorers\")"}],
    "2003": [{"jogador": "Ajayi Oluseye", "clube": "DPMM", "gols": 28,
              "fonte": "Wikipédia (Brunei Premier League, \"Top scorers\"; a RSSSF só tem os da 1ª fase: 8 Rafael Patron "
                       "Akakpo (Sabina) e Ajayi Olusey (DPMM))"}],
    "2004": [{"jogador": "Ajayi Oluseye", "clube": "DPMM", "gols": 30,
              "fonte": "RSSSF (brunei04: \"30 Oluseye Ajayi (DPMM)\") e Wikipédia"}],
    "2005/06": [{"jogador": "Viban Francis Bayong", "clube": "QAF", "gols": 33,
                 "fonte": "RSSSF (brunei05: \"33 Viban Francis Bayong (QAF)\") e Wikipédia"}],
    "2007/08": [{"jogador": "Viban Francis Bayong", "clube": "QAF", "gols": 18,
                 "fonte": "RSSSF (brunei08: \"Topscorers (joint): Viban Francis Bayong (QAF FC) and Budiman Jumat (MS "
                          "ABDB)\", sem o número) e Wikipédia (18)"},
                {"jogador": "Budiman Jumat", "clube": "MS ABDB", "gols": 18,
                 "fonte": "RSSSF (brunei08, artilheiros empatados) e Wikipédia (18)"}],
    "2009/10": [{"jogador": "Viban Francis Bayong", "clube": "QAF", "gols": 19,
                 "fonte": "Wikipédia (Brunei Premier League, \"Top scorers\"); o nome confere com os gols com autor da "
                          "RSSSF (18, com 317 dos 364 gols com autor; o 2º tem 7); o número é o da Wikipédia (D-253)"}],
    "2012/13": [{"jogador": "Azwan Ali Rahman", "clube": "Indera", "gols": 17,
                 "fonte": "Wikipédia (Brunei Super League, artilheiros; The Brunei Times)"}],
    "2014": [{"jogador": "Zulkhairy Razali", "clube": "Indera", "gols": 11,
              "fonte": "Wikipédia (Brunei Super League, artilheiros; Pelita Brunei)"}],
    "2015": [{"jogador": "Hardi Bujang", "clube": "Jerudong", "gols": 18,
              "fonte": "Wikipédia (Brunei Super League, artilheiros)"}],
    "2016": [{"jogador": "Abdul Azizi Ali Rahman", "clube": "MS ABDB", "gols": 8,
              "fonte": "RSSSF (brunei2016: \"8 Abdul Azizi Ali Rahman (MS ABDB)\") e Wikipédia"}],
    "2017/18": [{"jogador": "Abdul Azizi Ali Rahman", "clube": "MS ABDB", "gols": 28,
                 "fonte": "Wikipédia (Brunei Super League, artilheiros)"}],
    "2018/19": [{"jogador": "Hanif Aiman Adanan", "clube": "Kasuka", "gols": 16,
                 "fonte": "Wikipédia (Brunei Super League, artilheiros; Borneo Bulletin)"}],
    "2021": [{"jogador": "Andrey Varankow", "clube": "DPMM", "gols": 23,
              "fonte": "Wikipédia (Brunei Super League, artilheiros; a liga foi abandonada)"}],
    "2023": [{"jogador": "Leon Sullivan Taylor", "clube": "Indera", "gols": 31,
              "fonte": "Wikipédia (Brunei Super League, artilheiros)"}],
    "2024/25": [{"jogador": "Willian dos Santos", "clube": "Kasuka", "gols": 35,
                 "fonte": "Wikipédia (Brunei Super League, artilheiros; Borneo Bulletin)"}],
    "2025/26": [{"jogador": "Pedro Alves", "clube": "Kasuka", "gols": 22,
                 "fonte": "Wikipédia (Brunei Super League, artilheiros; a liga, no Instagram)"}],
}
# D-75 (conferência de 30/12/2026): o artilheiro só da lista da Wikipédia, sem outra fonte que o confira, sai (as
# fontes que a Wikipédia cita, Borneo Bulletin e Pelita Brunei, não abrem daqui: 403)
_SO_WIKI = "o artilheiro da lista da Wikipédia ({}) fica de fora: fonte única (D-75)"
ARTILHEIRO_FORA: dict = {
    tp: _SO_WIKI.format(", ".join(f"{a['jogador']}, {a['clube']}, {a['gols']}" for a in ARTILHEIRO[tp]))
    for tp in ("2002", "2003", "2012/13", "2014", "2015", "2017/18", "2018/19", "2021", "2023", "2024/25", "2025/26")
}
ARTILHEIRO_FORA["2003"] += " (a RSSSF só tem os da 1ª fase: 8 Rafael Patron Akakpo, Sabina, e Ajayi Olusey, DPMM)"
AUTORES_FORA: dict = {
    "Md Bahrain Hamidon Budiman Jumat 83, 84": "2007/08, 19ª rodada, Brunei Shell 0-5 MS ABDB: \"Md Bahrain Hamidon Budiman "
                                               "Jumat 83, 84\" parecem dois jogadores (Md Baharain Hamidon e Budiman Jumat, "
                                               "ambos do MS ABDB), sem dizer de quem é cada minuto",
}

# conferência do rebaixamento (30/12/2026): as quedas que a tabela da RSSSF não marca, com a prova: (temporada, clube ou
# posição) -> nota. Conferidas contra a edição seguinte do pacote. Ficam sem a marca: o March United de 2007/08 (a
# repescagem foi cancelada e ele "do not enter at all" em 2009, sem rebaixamento), o QAF de 2014 e o Lun Bawang de
# 2018/19 ("unclear why ... did not enter"), quem desistiu (Kasuka 2007/08, Majra 2014, Panchor Murai 2024/25) e os 2ºs
# turnos sem queda (2003: "no relegation"; 2016: "no clubs were relegated")
_PREMIER_II = ("rebaixado: não passou da 1ª fase; RSSSF: \"top-5 teams from both group to form Premier I for 2004; "
               "bottom-5 of each group relegated to Premier II\"; não joga a 2004")
REBAIXADO: dict = {
    **{("2003", p): _PREMIER_II for p in range(11, 21)},
    ("2009/10", "NBT"): "caiu na repescagem (RSSSF: \"NBT 1-5 Penjara\" em 13/04; \"NB: NBT FC relegated, Penjara "
                        "promoted\"); não joga a 2011",
}
