"""Correções e decisões da coleta da Chatham Cup (nzl-copa), sempre com o motivo.

- CORRIGE: ref do jogo ("wikipedia:1923:120") -> ({campo: valor}, motivo), ou None para descartar o jogo;
- EXTRAS: ano -> jogos que a fonte principal não tem, de outra fonte (com a fonte, a ref e o motivo);
- EXPLICACOES: ano -> texto das divergências entre as fontes que ficam.
"""
from __future__ import annotations

CORRIGE: dict[str, tuple[dict, str] | None] = {
    # NZLC-005 (busca de 30/12/2026): o adversário do Eastern Suburbs na 2ª eliminatória de Auckland de 1999 é o West
    # Harbour, que eliminou o Otahuhu United (5-3) antes; as três fontes do pacote copiam "Otahuhu"
    "unzs:1999:41:5": ({"visitante": "West Harbour"},
                       "o adversário é o West Harbour, não o Otahuhu United (que caiu antes, 5-3 para o West Harbour): NZ Herald "
                       "(Terry Maddaford, \"Soccer: Chatham Cup cakewalk for champions Central\", maio de 1999): \"Suburbs "
                       "should go at least another round after being drawn against non-league West Harbour\""),
    # o Ultimate NZ Soccer põe o Palmerston North End, que caiu na fase anterior (0-1 Brooklyn Northern, nas duas fontes); a
    # RSSSF nz00 dá "Palm Nth Marist 0-2 Wairarapa United"
    "unzs:2000:32:1": ({"mandante": "Marist Palmerston North"},
                       "o mandante é o Palmerston North Marist, como na RSSSF (nz00: \"Palm Nth Marist 0-2 Wairarapa "
                       "United\"); o Ultimate NZ Soccer escreve Palmerston North End, que caiu na fase anterior"),
    "wikipedia:1925:491": ({"especial": "wo_v"}, "\"RSA won by default\": W.O. a favor do Palmerston North RSA"),
    "wikipedia:1925:571": ({"especial": "wo_v"}, "\"RSA won by default\": W.O. a favor do Palmerston North RSA"),
    "wikipedia:1928:384": ({"especial": "wo_v"}, "\"Thistle withdrawn by N.Z.F.A\", \"Ponsonby win by default\": W.O. a favor "
                                                "do Ponsonby (o Auckland Thistle foi tirado da copa pela federação)"),
    "wikipedia:1929:237": ({"especial": "wo_m"}, "W.O. sem o vencedor na página: o Gisborne Thistle jogou as quartas de "
                                                "final"),
    "wikipedia:1933:131": ({"especial": "anulado", "nota": ""},
                           "\"Match result void after protest by Swifts\": resultado anulado depois do protesto do Swifts (o "
                           "jogo foi jogado de novo); não conta"),
    "wikipedia:1949:148": ({"grupo": "Wellington", "nota": "jogo repetido (de novo 1-1)"},
                           "a RSSSF dá dois empates em 1-1 entre Petone e Waterside na eliminatória de Wellington e o Petone "
                           "passando nos escanteios (1-0) no segundo; a Wikipédia só tem um dos jogos"),
    "wikipedia:1952:75": ({"fase": "Quartas de final", "grupo": ""},
                          "a página põe todos os jogos em \"Results\", sem a fase; o Mangakino (Bay of Plenty) contra o North Shore "
                          "(Auckland) uma semana antes da final da ilha Norte é o jogo entre as zonas (quartas de final); a "
                          "página dá o Mangakino como representante da federação da Bay of Plenty"),
    "wikipedia:1963:384": ({"gm": 3, "nota": ""},
                           "a Wikipédia dá 4-1, mas lista só 3 autores do North Shore; o Ultimate NZ Soccer e a RSSSF dão 3-1"),
    # revisão de 23/12/2026: homônimos de outra região (NZLC-002) e vencedor que não bate com a fase seguinte (NZLC-005)
    # revisão de 25/12/2026 (RC5-211): "Whangarei 1-5 Kerikeri" (RSSSF nz04, 2ª rodada Northern) é o Marist Whangarei 1-5
    # Kerikeri do Ultimate NZ Soccer (2004-0069): o casamento falhou pelo nome e o jogo entrava de novo, na 4ª fase
    "rsssf:nz04:1384": None,
    # revisão de 24/12/2026 (RC5-165 e RC5-164)
    "unzs:1965:42:1": ({"visitante": "Western Suburbs (Wanganui)"}, "RSSSF nz65, seção de Wanganui: \"Final: Wanganui United 1-0 "
                                                                    "Western Suburbs\"; o Western Suburbs de Wellington já tinha caído na 2ª "
                                                                    "fase (Northern (Wellington) 6-2 Western Suburbs)"),
    "unzs:1968:13:1": ({"visitante": "Northern (Wellington)"}, "o \"Northern\" do Lower Hutt City (Wellington) é o Northern de "
                                                               "Wellington (1965-1971), não o Northern AFC de Dunedin, que joga a 3ª fase"),
    "rsssf:nz05:384": ({"fase_certa": "2ª fase"}, "RSSSF nz05: \"Navy lbd Three Kings United\" no \"Round 1\" Northern, que é a 2ª fase "
                                                  "do pacote (a 1ª é a preliminar do Ultimate NZ Soccer); o Three Kings joga a 3ª fase"),
    "unzs:1966:3:1": ({"mandante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1966:17:5": ({"visitante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1967:38:5": ({"mandante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1967:48:1": ({"mandante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1967:53:5": ({"visitante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1968:36:5": ({"mandante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1968:42:1": ({"visitante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1968:50:1": ({"visitante": "Western Suburbs (Wanganui)"}, "o Western Suburbs de Wanganui (o Ultimate NZ Soccer escreve o de Wellington 'Western Suburbs (Well.)'; a RSSSF de 1967, 'Western Suburbs of Wanganui'; os adversários são de Wanganui e Manawatu)"),
    "unzs:1969:13:5": ({"visitante": "Shamrock (Hawke's Bay)"}, "o Shamrock de Napier (RSSSF nz69: \"Napier Shamrock\", na liga de Hawke's Bay), não o de Christchurch, que joga em Canterbury no mesmo ano"),
    "unzs:2023:21:1": ({"mandante": "Central SC (Blenheim)"}, "o \"Central\" do Ultimate NZ Soccer é o Central SC da RSSSF (o jogo é no A&P Showgrounds de Blenheim), não o Central United de Auckland"),
    "unzs:1979:15:1": ({"mandante": "Porirua City"}, "RSSSF nz79: \"Porirua City 1-13 Victoria University\" (o Porirua United segue na copa: o Ultimate NZ Soccer trocou os nomes)"),
    "unzs:1987:30:1": ({"gm": None, "gv": None, "especial": "vit_m"}, "RSSSF nz87: \"Massey University bt Red Sox\" (o Massey joga a 3ª fase); o Ultimate NZ Soccer dá 1-2"),
    "wikipedia:1947:97": ({"prorrogacao": True}, "RSSSF nzcuphist: \"2-1 *aet\"; a Wikipédia: \"The only goal of extra time "
                                               "came through Waterside's Toby Janes\" (NZLC-012)"),
    "wikipedia:1962:124": ({"nota": "o St Kilda passou nos escanteios"}, "Wikipédia: \"* Won on corners by St. Kilda\" (NZLC-018)"),
    "wikipedia:1962:360": ({"nota": "o Nelson Rangers passou nos escanteios"}, "Wikipédia: \"*Won on corners by Nelson\" (NZLC-018)"),
    "wikipedia:1976:638": ({"nota": "empate; houve jogo repetido"}, "a semifinal Blockhouse Bay 2-2 Christchurch United foi "
                                                                   "repetida (0-1) (NZLC-018)"),
    "unzs:1976:77:1": ({"nota": "jogo repetido"}, "o jogo repetido da semifinal, depois do 2-2 (NZLC-018)"),
    "unzs:2023:45:5": ({"nota": "em campo, 2-2 e 8-9 nos pênaltis para o Papakura City, desclassificado depois"},
                       "a Wikipédia e a RSSSF dão \"w/o\" a favor do West Auckland; o Ultimate NZ Soccer, 3-0 (NZLC-003)"),
    # finais de ida e volta (1986-1988): o Ultimate NZ Soccer dá o agregado numa linha só; entram os dois jogos da RSSSF e
    # da Wikipédia
    "unzs:1986:78:1": None, "unzs:1987:79:1": None, "unzs:1988:80:1": None,
    "wikipedia:2014:676": ({"mandante": "FC Nelson"},
                           "a Wikipédia dá \"Nelson Suburbs\", mas a lista de participantes da própria página dá o FC Nelson, e o "
                           "Ultimate NZ Soccer e a RSSSF dão FC Nelson 0-3 Richmond Athletic (o FC Nelson e o Nelson Suburbs são "
                           "dois clubes: correção de 23/12/2026)"),
    # parte 2: jogos da RSSSF e da Wikipédia corrigidos antes de casar com o Ultimate NZ Soccer
    "wikipedia:1965:407": ({"especial": "anulado", "nota": ""},
                           "o primeiro jogo (3-2 para o Nelson Suburbs) foi anulado e jogado de novo (4-2), como diz o Ultimate "
                           "NZ Soccer (\"replayed after Nelson won first game 3-2\")"),
    "rsssf:nz66:554": ({"mandante": "Dunedin Technical", "visitante": "Otago University"},
                       "\"Technical OB 2-0 University\" na eliminatória de Otago é o King Edward Tech. OB (Dunedin Technical) "
                       "contra o Otago University, como no Ultimate NZ Soccer"),
    "rsssf:nz77:90": ({"mandante": "Tauranga City"}, "a RSSSF dá \"Takapuna\"; o Ultimate NZ Soccer dá Tauranga City 1-5 Rotorua "
                                                    "City, na eliminatória do Norte"),
    "rsssf:nz79:121": ({"especial": "wo_m", "fase_certa": "2ª fase", "nota": "placar em campo 1-3; o Ellerslie foi desclassificado"},
                       "\"Ellerslie disqualified\": passou o Cornwall (que joga a 3ª fase no Ultimate NZ Soccer, que não tem "
                       "este jogo)"),
    "rsssf:nz79:136": ({"especial": "wo_v", "fase_certa": "2ª fase", "nota": "placar em campo 2-0; o Petone foi desclassificado"},
                       "\"Petone disqualified\": passou o Seatoun (3ª fase no Ultimate NZ Soccer, que não tem este jogo)"),
    "rsssf:nz79:176": ({"especial": "wo_m", "fase_certa": "3ª fase", "nota": "placar em campo 2-3; o Wellington City foi "
                                                                          "desclassificado"},
                       "\"City disqualified\": passou o Porirua United (4ª fase no Ultimate NZ Soccer, que não tem este jogo)"),
    "rsssf:nz79:181": ({"especial": "wo_v", "fase_certa": "3ª fase", "nota": "placar em campo 4-2 depois da prorrogação; o "
                                                                          "Halswell United foi desclassificado"},
                       "\"Halswell disqualified\": passou o Christchurch Technical (4ª fase no Ultimate NZ Soccer, que não "
                       "tem este jogo)"),
    "wikipedia:1979:63": None,    # o mesmo jogo da RSSSF (rsssf:nz79:181), sem placar
    "wikipedia:1979:183": None,   # o mesmo jogo da RSSSF (rsssf:nz79:176), sem placar
    "rsssf:nz79:216": ({"visitante": "Manawatu United"}, "a RSSSF dá \"Manurewa\"; o Ultimate NZ Soccer dá Wellington Diamond "
                                                         "United 4-3 Manawatu United (o Manurewa joga outro jogo na mesma fase)"),
    "rsssf:nz82:163": ({"mandante": "North Wellington"}, "o \"Northern\" da eliminatória Central é o North Wellington do "
                                                         "Ultimate NZ Soccer (North Wellington 1-0 Island Bay United)"),
    "rsssf:nz82:191": ({"especial": "wo_m", "fase_certa": "4ª fase",
                        "nota": "placar em campo 1-1 depois da prorrogação, 7-8 nos pênaltis; resultado invertido pela "
                                "federação (o Gisborne City usou jogador irregular)"},
                       "\"Result reversed after NZFA upheld Stop Out protests\": passou o Stop Out (5ª fase no Ultimate NZ "
                       "Soccer, que não tem este jogo)"),
    "wikipedia:1982:400": None,   # o mesmo jogo da RSSSF (rsssf:nz82:191), sem placar
    "rsssf:nz83:152": ({"visitante": "Woolston"}, "o \"Wellington WMC\" da eliminatória do Sul é o Woolston WMC (Ultimate NZ "
                                                  "Soccer: New Brighton 2-3 Woolston WMC)"),
    "rsssf:nz84:135": ({"especial": "wo_m", "fase_certa": "2ª fase", "nota": "placar em campo 1-4; o Dunedin Technical foi "
                                                                          "desclassificado (jogador irregular)"},
                       "\"Technical disqualified for playing an ineligible player\": passou o Green Island (3ª fase no "
                       "Ultimate NZ Soccer, que não tem este jogo)"),
    "rsssf:nz85:142": ({"especial": "wo_v", "fase_certa": "2ª fase", "nota": "placar em campo 2-1; o Island Bay United foi "
                                                                          "desclassificado (jogador irregular)"},
                       "\"Island Bay disqualified for playing an ineligible player\": passou o Tawa (3ª fase no Ultimate NZ "
                       "Soccer, que não tem este jogo)"),
    "wikipedia:1991:99": ({"mandante": "Roslyn-Wakari"}, "a Wikipédia dá \"Dunedin City\"; o Ultimate NZ Soccer dá Roslyn-Wakari "
                                                         "1-0 Halswell United"),
    "wikipedia:1991:439": ({"mandante": "Roslyn-Wakari"}, "a Wikipédia dá \"Dunedin City\"; o Ultimate NZ Soccer dá Roslyn-Wakari "
                                                          "0-2 Green Island"),
    "wikipedia:1991:291": ({"visitante": "St Patrick's Athletic"},
                           "a Wikipédia dá o St Patrick's College; o Ultimate NZ Soccer, que tem os dois clubes em 1991, dá o "
                           "St Patrick's Athletic"),
    "wikipedia:1995:280": ({"especial": "wo_m"}, "W.O. sem o vencedor na página: o Otahuhu United jogou a 4ª fase"),
    "rsssf:nz77:66": None,   # "Waitemata City 1-1 East Coast Bays [sic]": a própria RSSSF duvida; fica o 0-1 do Ultimate NZ Soccer
    "rsssf:nz80:125": ({"gm": 2, "gv": 2, "prorrogacao": True},
                       "a RSSSF dá 7-6, a soma do 2-2 com os pênaltis (5-4, como no Ultimate NZ Soccer)"),
    "wikipedia:1988:336": None,   # Wikipédia: Tawa 0-3 Lower Hutt City; o Ultimate NZ Soccer dá 2-1 e o Tawa na 3ª fase
                                  # (onde perdeu de 0-3 para o Nelson United): a Wikipédia trocou os jogos
    # parte 3
    "rsssf:nz99:558": None,   # RSSSF: North Shore 5-5 Papakura City (North Shore nos pênaltis); o Ultimate NZ Soccer e a
                              # Wikipédia dão 5-2
    "unzs:2014:47:1": ({"visitante": "Hamilton Wanderers", "nome_v": "Hamilton Wanderers", "gm": 3, "gv": 3, "pen_m": 5,
                        "pen_v": 4, "especial": "wo_v",
                        "nota": "o Mangere United ganhou nos pênaltis (3-3, 5-4), mas usou jogador irregular; passou o "
                                "Hamilton Wanderers"},
                       "a nota grudou no nome (\"Hamilton Wanderers Mangere won tie 5-4 on pens after 3-3 draw, but fielded "
                       "ineligible player\") e o placar é o dado (0-3*); a RSSSF dá o mesmo (3-3, 5-4, Mangere desclassificado)"),
    "rsssf:nz2014:267": ({"visitante": "Hamilton Wanderers", "mandante": "Mangere United"}, "o mesmo jogo do Ultimate NZ Soccer"),
    "wikipedia:2017:115": ({"visitante": "Bohemian Celtic"},
                           "a Wikipédia dá o Uni-Mount Bohemian Celtic; o Ultimate NZ Soccer dá Warkworth 2-0 Bohemian Celtic, e "
                           "o Uni-Mount Bohemian joga a 2ª e a 3ª fase"),
    "unzs:2026:80:1": None,   # página de 2026 do Ultimate NZ Soccer: "Cashmere Technical 1-3 Eastern Suburbs", contra as próprias
                              # semifinais; a página de finais dele e a Wikipédia dão Cashmere Technical 1-2 Fencibles United
    "unzs:2013:12:1": ({"especial": "awd", "gm": None, "gv": None,
                        "nota": "os dois foram desclassificados (jogadores sem registro): nenhum passou; em campo, 4-1 "
                                "(derrota para os dois; revisão de 23/12, NZLC-016); data entre 11 e 12/05 (a página dá só "
                                "o intervalo)"},   # a Wikipédia dá "11/12 May 2013" (RC5-224)
                       "o Ultimate NZ Soccer marca só a desclassificação do University of Canterbury, mas o FC Twenty 11 também "
                       "não joga a fase seguinte; a RSSSF: \"both sides used unregistered players and were disqualified\""),
    "rsssf:nz2023:269": ({"visitante": "Uni-Mount Bohemian"},
                         "a RSSSF dá \"Bohemian Celtic\"; o Ultimate NZ Soccer dá Otumoetai 4-2 Uni-Mount Bohemian (o Bohemian "
                         "Celtic perdeu de 0-9 para o Tauranga City na mesma fase)"),
    "rsssf:nz2023:334": ({"visitante": "FC Western"}, "o \"Western\" da RSSSF é o FC Western (Ultimate NZ Soccer: Petone 3-0 FC "
                                                      "Western)"),
    "wikipedia:2026:311": ({"visitante": "Blenheim Rangers"}, "o \"Rangers\" da Wikipédia é o Blenheim Rangers (Ultimate NZ "
                                                              "Soccer: Golden Bay 0-5 Blenheim Rangers)"),
    "wikipedia:2026:960": ({"visitante": "Blenheim Rangers"}, "o \"Rangers\" da Wikipédia é o Blenheim Rangers (o mesmo de "
                                                              "Golden Bay 0-5 Blenheim Rangers)"),
}

# jogos que a Wikipédia não tem; cada um com a fonte, a ref e o motivo
EXTRAS: dict[int, list[dict]] = {
    1949: [{"fonte": "rsssf", "ref": "rsssf:nz1949:113", "fase": "Fase regional", "grupo": "Wellington", "mandante": "Petone",
            "visitante": "Wellington Marist", "gm": 7, "gv": 1,
            "motivo": "eliminatória de Wellington que a Wikipédia não tem, pela RSSSF (sem data)"},
           {"fonte": "rsssf", "ref": "rsssf:nz1949:116", "fase": "Fase regional", "grupo": "Wellington", "mandante": "Petone",
            "visitante": "Waterside", "gm": 1, "gv": 1, "nota": "o Petone passou nos escanteios (1-0)",
            "motivo": "o segundo 1-1 entre Petone e Waterside (\"1-1, 1-1 [1-0 on corners]\"), que a Wikipédia não tem, pela "
                      "RSSSF (sem data)"}],
    1961: [{"fonte": "rsssf", "ref": "rsssf:nz61:180", "fase": "Fase regional", "grupo": "Canterbury", "mandante": "Western AFC",
            "visitante": "Christchurch City AFC", "gm": 4, "gv": 1,
            "motivo": "semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data; a final dela, "
                      "Western x Nomads, só com o vencedor)"},
           {"fonte": "rsssf", "ref": "rsssf:nz61:181", "fase": "Fase regional", "grupo": "Canterbury", "mandante": "Nomads United",
            "visitante": "Shamrock (Christchurch)", "gm": 5, "gv": 2,
            "motivo": "semifinal da eliminatória de Canterbury que a Wikipédia não tem, pela RSSSF (sem data)"}],
    1952: [{"fonte": "unzs", "ref": "unzs:finais_ilhas:1952:S", "fase": "Semifinal", "mandante": "Western AFC",
            "visitante": "Roslyn-Wakari", "gm": 6, "gv": 2,
            "motivo": "a final da ilha Sul, que a Wikipédia não tem (ela só traz o caminho do North Shore), pelo Ultimate NZ "
                      "Soccer (sem data nem local); a RSSSF dá o Roslyn-Wakari como o representante de Otago"}],
}

# divergências entre as fontes que ficam (vale o jogo da Wikipédia, que tem data e estádio e cita os jornais da época
# no Papers Past; a RSSSF não tem esses jogos)
EXPLICACOES: dict[int, str] = {
    1923: "final da ilha Norte: Wellington YMCA 2-0 Huntly pela Wikipédia; 4-1 contra o Huntly Thistle pelo Ultimate NZ "
          "Soccer (a RSSSF só diz que o YMCA venceu); final da ilha Sul: Seacliff 7-0 Oamaru Rangers pela Wikipédia, "
          "\"bye\" do Seacliff pelo Ultimate NZ Soccer e pela RSSSF (\"Seacliff played no matches before the final\")",
    1925: "final da ilha Sul: Seacliff 2-0 Nomads pela Wikipédia; 2-1 pelo Ultimate NZ Soccer",
    1930: "final da ilha Sul: Western 2-0 Port Chalmers pela Wikipédia; 2-1 pelo Ultimate NZ Soccer",
    1931: "final da ilha Norte: Tramurewa 2-0 Petone pela Wikipédia; 2-1 pelo Ultimate NZ Soccer",
    1934: "final da ilha Sul: Christchurch Thistle 3-0 Dobson pela Wikipédia; 1-0 contra o Northern pelo Ultimate NZ Soccer "
          "(a RSSSF dá o Northern como representante de Otago, sem o jogo)",
    1935: "final da ilha Sul: 0-0 e, no jogo repetido, Western 2-1 Millerton All Blacks pela Wikipédia; 8-1 no jogo "
          "repetido pelo Ultimate NZ Soccer",
    1936: "final da ilha Sul: Western 2-1 Millerton All Blacks pela Wikipédia; W.O. do Maori Hill (2-0) pelo Ultimate NZ "
          "Soccer (a RSSSF dá o Maori Hill como representante de Otago, sem o jogo)",
    1964: "final da ilha Sul: Dunedin Technical 4-1 Nelson Rangers pela Wikipédia; o Ultimate NZ Soccer põe o Christchurch "
          "Technical, mas a final dele mesmo e a RSSSF dão o Dunedin Technical (\"Tech Old Boys (Dunedin)\") como finalista",
}
