"""Correções e casos especiais da liga das Ilhas Marianas do Norte, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- TEXTO_TEMPORADA: o que a edição tem de particular (formato, dados que faltam, notas da RSSSF), para a observação.
- TABELA_RSSSF: as diferenças entre a tabela da RSSSF e os jogos (ou a Wikipédia) que ficam, explicadas.
- CLASSIFICACAO_EXTRA: os clubes que entram na classificação sem os números (a tabela final da RSSSF não os tem).
- SEM_VICE: as edições sem vice conhecido (a tabela que há não é a final).
- ARTILHEIRO: o artilheiro publicado, onde duas fontes se conferem (D-75); ARTILHEIRO_FORA: os que ficaram fora.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2012 Fall", 1): ("Wai Wo Lee 42, 87 Li Guang Lin ~65", "Wai Wo Lee 42, 87, Li Guang Lin ~65",
                       "7ª rodada, Tan Holdings 3-0 Wild Bill's: falta a vírgula entre o 2º gol do Wai Wo Lee (87) e o "
                       "autor seguinte (Li Guang Lin, ~65)"),
    ("2024 Fall", 1): ("{Oct 16]", "[Oct 16]",
                       "a data do Men's Development Team 0-5 Kanoa abre com chave (\"{Oct 16]\"); sem a correção, o jogo "
                       "ficaria com a data de cima (13/10)"),
}

TEXTO_TEMPORADA: dict = {
    "2006/07": "o Northern Mariana Islands Invitational Championship de dezembro de 2006 a janeiro de 2007, em turno único "
               "com 8 clubes; o Onwell Manufacturing (\"Thai Squad\") entrou nas férias de fim de ano, depois da 2ª "
               "rodada; os jogos que faltavam não foram jogados (\"remaining matches not played\"): o Real Mariana e o "
               "Independents (o Wild Bill's) ficaram com 5 jogos e o Onwell com 4; o PTI Guardians x Korean One da 2ª "
               "rodada foi abandonado com 0-2 no 2º tempo, e o resultado ficou; a Marcos Alonso Cup de fevereiro de 2007 "
               "fica de fora (copa)",
    "2007": "a liga de julho a setembro de 2007, em turno único com 5 clubes (um de folga por rodada), e o playoff dos 4 "
            "primeiros (semifinal, 3º lugar e final; a RSSSF: \"season to end September with an intra-island derby "
            "between the top two teams\"); o Korean FA virou FC Arirang e o Independents virou Wild Bill's depois da 1ª "
            "rodada; a semifinal FC Arirang x Wild Bill's só tem o vencedor (\"bt\"); a President's Cup de agosto fica "
            "de fora (copa)",
    "2008 Spring": "a Winter (Spring) League de janeiro a abril de 2008, em turno único de 9 rodadas com 6 clubes; a 5ª e a "
                   "9ª rodadas só têm o vencedor (\"bt\", \"drw\"), e o Independents x Ol' Aces da 9ª não tem resultado; "
                   "a classificação: os 3 primeiros pela \"Top of Table\" final (9 jogos, sem os gols); do 4º ao 6º, a "
                   "ordem da última tabela completa (8ª rodada, 7 jogos), sem os números (com 10 pontos, o Independents "
                   "só pode ter acabado em 4º; o Multinational, que perdeu a 5ª e a 9ª rodadas, ficou com 7; o Ol' Aces "
                   "tinha 0 e no máximo 3); o campeão é o Fiesta Inter Saipan (\"Champions: Fiesta Inter Saipan\"), que a "
                   "lista chama de Inter Godfather's; a President's Cup e a Saipan Cup de 2008 ficam de fora (copas)",
    "2008 Fall": "a Fall League de 2008, com 4 clubes: a fase de grupo só tem a ordem final (\"Final Ranking\"; os jogos "
                 "e os números não são conhecidos, nem se foi turno único: \"it is also not known whether teams played "
                 "each other once or twice\", Wikipédia) e o playoff: semifinais, 3º lugar e final (Inter Godfather's 1-1 "
                 "MP United-PTI, 5-4 nos pênaltis; data incerta); a classificação é a do playoff; a ordem da fase de "
                 "grupo está em tabelas_publicadas",
    "2009": "a Men's League de junho a setembro de 2009, em turno e returno com 7 clubes (um de folga por rodada); o FC "
            "Arirang voltou a se chamar Korean FA; o Remington estreou; a Han Nam Market Cup, a President's Cup e o "
            "Yearend Tournament de 2009 ficam de fora (copas)",
    "2010": "a NMIFA Men's Invitational Football League de março a julho de 2010, em turno e returno com 8 clubes (14 "
            "jogos cada): a RSSSF tem só parte dos jogos (a 5ª e a 8ª rodadas em parte só com o vencedor, \"bt\" "
            "[inferred]; a 12ª só com os vencedores, sem os adversários: \"Inter Godfather's bt [?]\", \"[?] bt Young "
            "Guns\"; da 13ª à final, a 13ª e o MP United 5-0 Young Guns de 25/07); a classificação são só os 3 primeiros "
            "da \"Top Final Table\" (o MP United, 13-1-0, 64-8; o Korean Senior e o Inter Godfather's sem os gols), e a "
            "última tabela completa é a da 11ª rodada (em tabelas_publicadas); o Young Guns era o time sub-18 do "
            "Independents (\"the only U-18 team in this adult league\")",
    "2011": "a Division A de março a maio de 2011, em turno e returno com 6 clubes: a RSSSF tem 30 jogos (alguns só com o "
            "vencedor ou o empate, \"bt\"/\"lt\"/\"drw\", e 4 sem resultado), a tabela da 5ª rodada e o campeão "
            "(\"Champions: Inter Godfather's\"): a classificação é só o campeão; o Inter Godfather's 4-2 Paire da 1ª "
            "rodada foi dado depois ao Paire (\"apparently later awarded as a win to Paire\"; a tabela da 5ª rodada "
            "conta a vitória do Paire); a Cup de outubro a dezembro (\"also known as Fall League\", com os clubes das "
            "divisões A e B em 2 grupos e playoff, ganha também pelo Inter Godfather's, 4-1 no Wild Bill's na final de "
            "18/12) fica de fora: a lista de campeões da RSSSF tem um título só em 2011, o da Division A (a que ela "
            "marca \"Champions\"); o torneio de dezembro é uma copa: a RSSSF o chama de \"Cup\" e o Saipan Tribune dá à "
            "mesma final o título \"Inter Godfather's rules FA Cup\" (saipantribune.com/?p=157509; o site está fora do "
            "ar em 30/12/2026, visto só o título na busca); o Marianas Variety de 19/12/2011, citado pela Wikipédia, a "
            "chama de \"men's league title\"; o campeão é o mesmo nos dois torneios)",
    "2012 Spring": "a Spring League (A Division, a 1ª das duas divisões; o nome M-League é de agosto de 2012) de março a "
                   "maio de 2012, em turno e returno com 5 clubes, todos os jogos no Oleai Sports Complex; o SKY FC caiu e "
                   "o Tan Holdings subiu; os jogos entre as divisões de depois (\"Inter-Group Play\", \"only some results "
                   "are known and the goal of the tournament is not clear\") ficam de fora",
    "2012 Fall": "a Fall League (A Division) de setembro a dezembro de 2012, em turno e returno com 5 clubes, no Oleai "
                 "Sports Complex; as rodadas 3 e 4 foram jogadas no fim; no KFAS x Wild Bill's da 8ª rodada, o KFAS saiu "
                 "de campo com 1-1 e o jogo foi dado ao Wild Bill's por 0-3 (os autores do 1-1 em gols_texto); a tabela "
                 "não tem os gols de 2 jogos (\"without goals rd i; Wild Bill's scored 12 goals in both matches "
                 "together\"); o Paire caiu e o MP United subiu",
    "2013 Spring": "a Spring League (M-League Division 1) de 10/03 a 20/05/2013: a RSSSF só tem os 2 primeiros (\"Top "
                   "Final Table\": Wild Bill's, 10 jogos, 8-0-2, 24 pontos; MP United, 10 jogos, 19 pontos), sem os jogos "
                   "nem os outros clubes; o Kanoa subiu da divisão 2 (artigo da temporada vazio na Wikipédia)",
    "2013/14": "a Fall League 2013/14 (M-League Division 1) de setembro de 2013 a junho de 2014, em três turnos com 8 "
               "clubes (21 jogos cada); a RSSSF tem parte dos jogos, por data (alguns com a data incerta, \"[Oct ?]\"), "
               "e a classificação final com os gols de só 3 clubes; o \"Independent\" de 18/05/2014 é o Wild Bill's "
               "(o Wild Bill's Independents)",
    "2014 Fall": "a Fall League de 2014 (Division 1; não houve Spring em 2014): a fase regular em turno único com 6 clubes, "
                 "de outubro a novembro (3 jogos não foram jogados, e 5 resultados são deduzidos pela RSSSF, sem a data: "
                 "\"dates unknown; results inferred\"), e a M-League Cup, o playoff dos 6 (quartas, semifinal e final), "
                 "que deu o título: o MP United, 3º da fase regular, ganhou a final do Inter Godfather's, 1º, nos "
                 "pênaltis (1-1, 4-3), no Oleai Sports Complex",
    "2015 Spring": "a Spring League de 2015 (Division 1), de fevereiro a maio, em turno e returno com 6 clubes; o Fall de "
                   "2015 não foi disputado (tufão Soudelor: \"only youth leagues were organised\")",
    "2016 Spring": "a Spring League de 2016 (Division 1), com 5 clubes: a RSSSF só tem a tabela de 21/04 (6 ou 7 jogos, "
                   "sem os gols, com o Tan Holdings campeão, [C]); sem os jogos, e sem o vice conhecido; o Paire/Inter "
                   "Godfather's é o time conjunto do Paire com o Inter Godfather's (o Paire no pacote)",
    "2016 Fall": "a Fall League de 2016 (Division A) de outubro a novembro, em turno único com 6 clubes; a RSSSF tem 14 "
                 "jogos (3 sem resultado) e a classificação final só com os pontos (o MP United com 7 jogos, 6-0-1, 18 "
                 "pontos; o Tan Holdings, 2º, sem os números); o Matansa e o KFAS caíram",
    "2017 Spring": "a Spring League de 2017 (Division A) de abril a junho, em turno e returno com 6 clubes, no Hopwood "
                   "Middle School; o Teen Ayuyu jogou como \"CNMI U-16 National Team\" (\"in some reports, the CNMI U-18 "
                   "National Team is mentioned instead\"); as rodadas 2 e 3 só têm o vencedor (\"bt\", \"lt\", \"drw\"), "
                   "sem a data; o Sun Palace não foi aos últimos jogos (W.O., \"awarded 3-0\"; \"goal records possibly "
                   "do not include goals from forfeited matches\"); o MP United foi campeão no saldo (22 pontos, como o "
                   "Teen Ayuyu)",
    "2017 Fall": "a Fall League de 2017 (Division A): a fase regular de outubro a novembro, em turno único com 7 clubes "
                 "(o Tan Holdings x Sun Palace da 1ª rodada não foi jogado, \"due to irrelevance\"), e o playoff dos 6 "
                 "primeiros (quartas, semifinal e final), no Hopwood Middle School; o Paire/Hawaiian Rock voltou a se "
                 "chamar Paire; o Teen Ayuyu é a seleção sub-16 e sub-18",
    "2018 Spring": "a Spring League de 2018 (Division A): a fase regular de fevereiro a maio, com 7 clubes (10 rodadas, um "
                   "de folga por rodada; 8 ou 9 jogos cada), e o playoff dos 6 primeiros (quartas, semifinal, 3º lugar e "
                   "final), no Hopwood Middle School; o Winners & Pacific Eco. perdeu 3 jogos por W.O. (\"awarded "
                   "3-0\"); o Teen Ayuyu era a seleção sub-16",
    "2018 Fall": "abandonada, sem campeão: a liga parou depois de 2 rodadas pelos estragos do tufão Yutu (24 e 25/10/2018); "
                 "a tabela é a do abandono; o The Old B Bank é um time novo, \"formed mostly out of former Okadaya "
                 "players\" (clube à parte do Okadaya)",
    "2019 Spring": "a Spring League de 2019 (Division A): a fase regular de março a abril, em turno único com 7 clubes, a "
                   "rodada de playoff (do 2º ao 7º: os 3 vencedores e o Teen Ayuyu, 1º, na \"Final Four\") e a Final Four "
                   "(semifinal, 3º lugar e final); o Teen Ayuyu era a seleção sub-18",
    "2019 Fall": "a Fall League de 2019 (Division A) de setembro a dezembro, em turno e returno com 5 clubes (8 jogos "
                 "cada), sem playoff; o All Blue, a seleção sub-19, foi campeão; 2 jogos só com o vencedor (\"lt\")",
    "2020 Spring": "abandonada, sem campeão: a liga parou em 16/03/2020, depois de 3 rodadas, pela pandemia de covid-19 "
                   "(\"suspended as of Mar 16 and later abandoned\"); a tabela é a do abandono; o Fall de 2020 não foi "
                   "disputado",
    "2021 Spring": "a 1ª Marianas Soccer League, de fevereiro a junho de 2021, em turno e returno com 8 clubes; vale a "
                   "\"skunk rule\" (a vitória conta por no máximo 5 gols: o placar de campo está na observação do jogo); "
                   "o Teen Ayuyu jogou como \"U-18 National Team A\", e o \"U-18 National Team B\" é outro time",
    "2021 Fall": "a fase regular (\"MSL Cup\") de outubro a novembro de 2021, em turno único com 6 clubes, e o playoff "
                 "(1ª rodada, semifinal e final); a RSSSF só tem os 2 primeiros da fase regular (Tan Holdings, 5 jogos, "
                 "5-0-0, 15 pontos; U-18 National Team A, 4-0-1, 12 pontos) e o playoff: os 15 jogos da fase regular e "
                 "a campanha dos outros 4 (Kanoa 3-0-2, Paire 2-0-3, Eleven Tiger 1-0-4, The Old B Bank 0-0-5) são das "
                 "notas do Saipan Tribune e do Marianas Variety republicadas no site da NMIFA (nmifa.com, de 21/10 a "
                 "30/11/2021; cache em data/coleta/nmi-1/nmifa/posts.json), e fecham com a tabela da RSSSF; 5 deles só "
                 "com o vencedor (as notas dão a campanha, não o placar); o campeão é o \"CNMI U-18\" da RSSSF (o Teen "
                 "Ayuyu, \"NMI U18\" nos jogos, que ganhou a final do Tan Holdings nos pênaltis, 2-2 e 4-3; decisão do "
                 "Guilherme de 23/12/2026); a lista de campeões da Wikipédia (\"Marianas Soccer League 1\") dá o título "
                 "ao All Blue; o Eleven Tiger é o Matansa",
    "2022 Spring": "a fase regular de abril a maio de 2022, com 5 clubes (a RSSSF tem 8 jogos e a tabela de 3/06, sem os "
                   "gols), e o playoff dos 5 da divisão A com os 3 primeiros da divisão B (Hana, Matansa B e The Old B "
                   "Bank), do qual a RSSSF só tem a final (Tan Holdings 2-4 Eleven Tiger, 15/06): o Eleven Tiger (o "
                   "Matansa) campeão; a classificação é a tabela de 3/06, com o campeão e o vice em cima",
    "2022 Fall": "a fase regular de outubro a novembro de 2022, em turno único com 5 clubes (um de folga por rodada), e 3 "
                 "jogos finais (\"Final Matches\", 25 e 27/11, sem o formato na RSSSF); o Tan Holdings foi campeão invicto",
    "2023 Spring": "a MSL 1 de março a junho de 2023: a fase regular, em turno e returno com 6 clubes, só tem a tabela de "
                   "5/04 (depois da 4ª rodada) e parte dos jogos (as rodadas 6, 9 e 10 e 2 jogos da 3ª sem resultado); o "
                   "playoff tem as semifinais só com o vencedor (\"bt\"), o 3º lugar e a final (no NMI Soccer Training "
                   "Center); a classificação são os 4 do playoff, sem os números (o 5º lugar, Paire x Hana, não tem "
                   "resultado); o Kanoa 9-0 Eleven Tiger valeu 5-0 e o Hana 0-11 Tan Holdings valeu 0-5 (\"counted as\", "
                   "\"skunk rule\")",
    "2023 Fall": "a MSL 1 de outubro a novembro de 2023, com 6 clubes: a RSSSF tem 11 jogos, a tabela de 6/11 (\"Reported "
                 "Table\", 8 jogos cada; \"two more losses than wins; total goal difference -8\") e o 1º da tabela final "
                 "(Eleven Tiger, 10 jogos, 8-2-0, 26 pontos); o Tan Holdings virou Latte FC; o 2º é o Kanoa (\"Runners-up: "
                 "2023 Fall\", artigo do Kanoa FC na Wikipédia), sem os números; o Eleven Tiger representou as Marianas no "
                 "Marianas Club Championship de 16/12/2023 (fora do pacote)",
    "2024 Spring": "a fase regular de março a maio de 2024, em turno e returno com 5 clubes (a tabela final da RSSSF sem os "
                   "gols; a da Wikipédia tem os gols), e o playoff dos 4 primeiros (semifinal, 3º lugar e final, no NMI "
                   "Soccer Training Center); o Eleven Tiger voltou a se chamar Matansa",
    "2024 Fall": "a fase regular de setembro a novembro de 2024, em turno e returno com 4 clubes, e o playoff dos 4 "
                 "(semifinal, 3º lugar e final)",
    "2025 Spring": "a fase regular de fevereiro a abril de 2025, em turno e returno com 5 clubes, e o playoff (rodada "
                   "preliminar do 4º com o 5º, semifinal, 3º lugar e final); os muitos 5-0 vêm da \"skunk rule\" (a "
                   "Wikipédia dá os placares de campo: Kanoa 42-3 na tabela, 8-0 na semifinal com o Development Team)",
    "2025 Fall": "a Fall League de 2025, de setembro a novembro, em três turnos com 4 clubes (9 jogos cada), sem playoff; "
                 "os 5-0, 6-1 e 7-2 vêm da \"skunk rule\"",
    "2026": "um torneio só em 2026, em três turnos com 5 clubes (12 jogos cada, um de folga por rodada): parado em abril, "
            "depois da 5ª rodada, pelos estragos do tufão Sinlaku, e terminado de setembro a dezembro; os 5-0 e 6-1 vêm "
            "da \"skunk rule\"; o Latte (o antigo Tan Holdings) voltou da MSL 2 ([N])",
}

# as diferenças que ficam explicadas (nas outras edições com jogos, a tabela da RSSSF fecha com os jogos dela):
# temporada -> nota
TABELA_RSSSF: dict = {
    "2008 Spring": "a \"Top of Table\" final (9 jogos) fecha com os jogos, contando os da 5ª e da 9ª rodadas só com o "
                   "vencedor; a tabela da 8ª rodada da RSSSF é igual à \"Latest known full table\" da Wikipédia, e a "
                   "matriz da Wikipédia (um jogo por par) é igual aos jogos dela",
    "2010": "a \"Top Final Table\" (14 jogos) conta os jogos que a página não tem: há 36 dos 56 (5 só com o vencedor); a "
            "matriz \"Known results\" da Wikipédia (um jogo por par) é igual nos 28 jogos que ela tem; o ogol (edição "
            "\"2010\", só com o campeão) dá o Inter Godfather's: erro do ogol (a RSSSF, a Wikipédia e o Saipan Tribune de "
            "27/07/2010, \"MP United rules men's league\", dão o MP United)",
    "2011": "o ogol (edição \"2011\", só com o campeão) dá o MP United: erro do ogol (a RSSSF e o Marianas Variety de "
            "19/12/2011, \"Inter Godfather's bags men's league title\", dão o Inter Godfather's)",
    "2013/14": "a classificação final (\"Final Standings\", 21 jogos de cada clube, os três turnos da divisão 1) conta os "
               "jogos que a página não tem: há 55 dos 84; os jogos com a divisão 2 não entram nela (a conta fecha em 21 "
               "por clube sem eles)",
    "2016 Fall": "a classificação final conta resultados que a página não tem: o MP United com 7 jogos e uma derrota (a "
                 "página tem 6 vitórias e o MP United x Matansa sem resultado, que não pode ser a derrota: o Matansa "
                 "ficou com os 4 pontos dos jogos listados), o Paire com 7 pontos (4 nos jogos listados) e o KFAS com 3 "
                 "(0 nos jogos listados; o KFAS x Matansa da 6ª rodada está sem resultado)",
    "2019 Spring": "o ogol (edição \"2019\", só com o campeão) dá o \"NMI Women National Team\" (a seleção feminina, que "
                   "jogou a divisão B): erro do ogol",
    "2019 Fall": "o ogol (edição \"2019\", só com o campeão) dá o \"NMI Women National Team\": erro do ogol",
    "2022 Spring": "a tabela de 3/06 conta 14 jogos da fase regular; a página tem 8",
    "2023 Fall": "a tabela final conta 10 jogos do Eleven Tiger (o Matansa); a página tem 4 dele",
    "2024 Spring": "a tabela final da RSSSF (sem os gols) conta os 20 jogos da fase regular; a página tem 15; a tabela da "
                   "Wikipédia tem os mesmos números e os gols (Kanoa 29-9, MP United 21-12, Matansa 21-12, Paire 16-28, "
                   "Development Team 6-32)",
    "2025 Spring": "a tabela da RSSSF fecha com os jogos dela; a da Wikipédia (e a matriz) tem os placares de campo, sem a "
                   "\"skunk rule\" (Kanoa 42-3, MP United 34-21, Development Team 2 3-55; MP United 14-0 Development Team "
                   "2, Matansa 7-0 MP United, Development Team 2 2-10 MP United, Development Team 2 0-13 Kanoa), e o MP "
                   "United x Development Team de 30/03 com 2-1 (a RSSSF dá 2-0; o Development Team fica com 6 gols pró na "
                   "Wikipédia e 5 na RSSSF): fica a RSSSF",
}

CLASSIFICACAO_EXTRA: dict = {
    "2008 Spring": [(c, "RSSSF (nmarianas08: a ordem da tabela da 8ª rodada; sem os números finais)")
                    for c in ("Wild Bill's", "Multinational FC", "Ol' Aces")],
    "2023 Fall": [("Kanoa", "Wikipédia (Kanoa FC: \"Runners-up: 2023 Fall\"); sem os números")],
    # a campanha da fase regular no Saipan Tribune de 30/11/2021 ("NMI U18, TanHoldings move to semis", na NMIFA):
    # "No. 3 Kanoa (3-0-2)", "Paire (2-0-3), which was ranked No. 4", "Eleven Tiger (1-0-4)", "No. 6 Old B Bank (0-0-5)";
    # fecha com os jogos de JOGOS_NMIFA (sem os gols: 5 jogos só com o vencedor)
    "2021 Fall": [(c, "NMIFA (Saipan Tribune, 30/11/2021: a campanha da fase regular, sem os gols)",
                   dict(jogos=5, v=v, e=0, d=5 - v, pontos=3 * v))
                  for c, v in (("Kanoa", 3), ("Paire", 2), ("Matansa", 1), ("The Old B Bank", 0))],
}
SEM_VICE = {"2011", "2016 Spring"}

# D-75 (artilheiro só onde duas fontes se conferem), revisto em 30/12/2026: 2009 e 2024 Fall (RSSSF e Wikipédia), 2024
# Fall também na NMIFA ("Jack Unsa", 11); 2025 Spring pela NMIFA e pelo artigo da temporada na Wikipédia (12). Os que
# saíram estão em ARTILHEIRO_FORA (com a fonte única ou a divergência), na observação da edição.
ARTILHEIRO: dict = {
    "2009": [{"jogador": "Joe Miller", "clube": "MP United", "gols": 23,
              "fonte": "RSSSF (nmarianas09: \"Topscorers (Sep 14): 23 Joe Miller (MP United)\") e Wikipédia"}],
    "2024 Fall": [{"jogador": "Tanapon Unsa", "clube": "Matansa", "gols": 11,
                   "fonte": "RSSSF (nmi2024: \"Topscorer: 11 Tanapon Unsa (Matansa)\"), Wikipédia e NMIFA (\"Matansa wins "
                            "MSL 1 title\", 20/11/2024: \"Jack Unsa\", 11 gols)"}],
    "2025 Spring": [{"jogador": "Paul Lizama", "clube": "Kanoa", "gols": 12,
                     "fonte": "NMIFA (\"Marianas Soccer League 1 Finals\", 19/05/2025: \"Golden Boot: Paul Lizama (Kanoa FC) - "
                              "12 goals\") e Wikipédia (\"2025 Marianas Soccer League 1\": 12)"}],
}
# os artilheiros que ficam fora pela D-75 (uma fonte só, ou as fontes não se conferem): temporada -> nota
ARTILHEIRO_FORA: dict = {
    "2010": "artilheiro fora (D-75, uma fonte só): a lista da Wikipédia (\"Marianas Soccer League 1\") dá 15 gols ao Joe "
            "Miller (MP United), citando o Saipan Tribune de 27/07/2010 (fora do ar; o Web Archive recusou em 30/12/2026); "
            "a nota do Marianas Variety (\"MP United Football Club crowned champions\", mvariety.com/?p=119882, lida só "
            "no trecho da busca: o site recusou) dá a Chuteira de Ouro ao Miller com 21",
    "2020 Spring": "artilheiro fora (D-75, uma fonte só): a lista da Wikipédia (\"Marianas Soccer League 1\") dá 8 gols ao "
                   "\"Andrw Omelau\", sem o clube",
    "2024 Spring": "artilheiro fora (D-75, as fontes não se conferem): Markus Toves (Kanoa), 13 gols na lista da Wikipédia "
                   "(\"Marianas Soccer League 1\") e 14 na NMIFA (\"Kanoa FC bags MSL 1 and 2 titles\", 29/05/2024: \"The "
                   "Golden Boot Award winner for MSL 1 was Markus Toves who scored 14 goals\"), a fonte que a Wikipédia "
                   "cita",
}


# jogos de outra fonte que a RSSSF não tem: temporada -> jogos. 2021 Fall: a fase regular ("MSL Cup", turno único com 6
# clubes, 15 jogos), das notas do Saipan Tribune (ST) e do Marianas Variety (MV) republicadas no site da NMIFA (cache em
# data/coleta/nmi-1/nmifa/posts.json; "post" é o id da nota lá). A data sai do dia da nota ("last Sunday", "on Sunday",
# "last Wednesday"); sem o dia, fica sem data e "data_ordem" põe o jogo na ordem. Os 5 jogos sem placar vêm da campanha
# de cada clube nas notas (o "bt" da RSSSF): o NMI U18 tinha 2-0-0 depois de jogar com o Kanoa (21/10) e o Old B Bank; o
# Kanoa, 3-0-2, perdeu só para o NMI U18 e o Tan Holdings; o Paire perdeu para o NMI U18 por W.O. ("won by forfeit", MV
# 18/11/2021); o Tan Holdings acabou 5-0-0 e o Eleven Tiger 1-0-4 (a vitória sobre o Old B Bank). Os gols (lado,
# jogador, minuto, tipo) só onde a nota dá todos; senão o texto da nota fica em gols_texto. Tudo fecha com a "Top Final
# Table" da RSSSF (Tan Holdings 5-0-0, 15; U-18 National Team A 4-0-1, 12) e com a campanha de CLASSIFICACAO_EXTRA.
_ST, _MV = "Saipan Tribune", "Marianas Variety"
_SKUNK = ("placar de campo: a RSSSF não diz se a \"skunk rule\" do Spring de 2021 (a vitória conta por no máximo 5 gols) "
          "valeu no Fall, e o playoff dela tem o Paire 6-0 The Old B Bank sem a regra")
JOGOS_NMIFA: dict = {
    "2021 Fall": [
        dict(mandante="Latte", visitante="The Old B Bank", gm=5, gv=0, data="2021-10-17", post=1790,
             nota=f"{_ST}, 21/10/2021 (\"kicked off last Sunday\")",
             gols=[("m", "Michiteru Mita", 27, "normal"), ("m", "Michiteru Mita", 52, "normal"),
                   ("m", "Michiteru Mita", 66, "normal"), ("m", "Joshua Waldo", 41, "normal"),
                   ("m", "Rakib Hassan", 89, "normal")]),
        dict(mandante="Paire", visitante="Matansa", gm=5, gv=3, data="2021-10-17", post=1790,
             nota=f"{_ST}, 21/10/2021 (\"kicked off last Sunday\"; o Matansa como Eleven Tiger)",
             gols=[("m", "Jireh Yobech", 26, "normal"), ("m", "Ryuto Yanai", 51, "normal"),
                   ("m", "Pete Loken", 57, "normal"), ("m", "Mareko Tekopua", 64, "normal"),
                   ("m", "Steve McKagan", 78, "normal"), ("v", "Nick Holt", 23, "normal"),
                   ("v", "Tanapon Unsa", 87, "normal"), ("v", "Tanapon Unsa", 89, "normal")]),
        dict(mandante="Kanoa", visitante="Teen Ayuyu", esp="vit_v", data=None, data_ordem="2021-10-21", post=1790,
             nota=f"vitória do NMI U18 sem placar conhecido: o {_ST} de 21/10/2021 anuncia o jogo (\"Kanoa will collide "
                  f"against the NMI Boys U18 National Team tonight\"), e o de "
                  f"28/10/2021 dá ao NMI U18 2-0-0 depois do 7-0 no Old B Bank; o Kanoa acabou 3-0-2 (30/11/2021)"),
        dict(mandante="Teen Ayuyu", visitante="The Old B Bank", gm=7, gv=0, data="2021-10-24", post=1780,
             nota=f"{_ST}, 28/10/2021 (\"last Sunday\"; {_SKUNK})",
             gols_texto="NMI U18: Kohtaro Goto (3), Richard Steele (2), Akira Kadokura, Phillip Megino (sem os minutos)"),
        dict(mandante="Latte", visitante="Paire", gm=7, gv=0, data="2021-10-24", post=1780,
             nota=f"{_ST}, 28/10/2021 (\"last Sunday\"; \"hammered Paire Football Club in similar scores\" ao 7-0 do NMI "
                  f"U18, com 6 gols de jogadores e 1 contra listados; {_SKUNK})",
             gols_texto="Tan Holdings: Dylan Mister 17, Martin Jambor 32, Gabriel Arkoh Jr. 44, Rakib Hassan 50, Michiteru "
                        "Mita 64, Richard Castro 79, gol contra no 2º tempo (sem o autor)"),
        dict(mandante="Latte", visitante="Teen Ayuyu", gm=2, gv=1, data="2021-11-07", post=1772,
             nota=f"{_ST}, 10/11/2021 (\"last Sunday\")",
             gols=[("m", "Jersh Angeles", 89, "normal"), ("m", "Michiteru Mita", (90, 5), "penalti"),
                   ("v", "Kohtaro Goto", 37, "normal")]),
        dict(mandante="Kanoa", visitante="Paire", esp="vit_m", data=None, data_ordem="2021-11-07", post=1765,
             nota=f"vitória do Kanoa sem placar conhecido: \"Kanoa, which defeated Paire FC in a previous game\" ({_MV}, "
                  f"18/11/2021), antes de 14/11"),
        dict(mandante="Kanoa", visitante="The Old B Bank", gm=4, gv=1, data="2021-11-14", post=1765,
             nota=f"{_MV}, 18/11/2021 (\"on Nov. 14\")",
             gols=[("m", "Vicente Reyes", 20, "normal"), ("m", "John Canape", 63, "normal"),
                   ("m", "John Canape", None, "normal"), ("m", "Ruben Guerrero", 80, "normal"),
                   ("v", "Akira Kadokura", None, "normal")]),
        dict(mandante="Teen Ayuyu", visitante="Paire", esp="wo_m", data=None, data_ordem="2021-11-14", post=1765,
             nota=f"W.O.: \"Against Paire FC, the NMI U18 team won by forfeit\" ({_MV}, 18/11/2021), entre 8 e 18/11"),
        dict(mandante="Latte", visitante="Matansa", esp="vit_m", data=None, data_ordem="2021-11-16", post=1755,
             nota=f"vitória do Tan Holdings sem placar conhecido: o Tan Holdings tinha 3 vitórias em 18/11 ({_MV}), venceu "
                  f"a 5ª no Kanoa em 21/11 ({_MV}, 25/11/2021) e acabou 5-0-0; o Eleven Tiger (o Matansa) acabou 1-0-4 "
                  f"({_ST}, 30/11/2021)"),
        dict(mandante="Latte", visitante="Kanoa", gm=3, gv=0, data="2021-11-21", post=1757,
             nota=f"{_MV}, 25/11/2021 (\"on Sunday\")",
             gols=[("m", "Martin Jambor", 52, "normal"), ("m", "Martin Jambor", None, "normal"),
                   ("m", "Rakib Hassan", None, "normal")]),
        dict(mandante="Paire", visitante="The Old B Bank", gm=2, gv=1, data="2021-11-21", post=1757,
             nota=f"{_MV}, 25/11/2021 (\"on Sunday\")",
             gols=[("m", "Alex Megino", 74, "normal"), ("m", "Alex Megino", 86, "normal"),
                   ("v", "Albert Bergancia", None, "normal")]),
        dict(mandante="Kanoa", visitante="Matansa", esp="vit_m", data=None, data_ordem="2021-11-23", post=1755,
             nota=f"vitória do Kanoa sem placar conhecido: o Kanoa acabou 3-0-2 (perdeu só para o NMI U18 e o Tan "
                  f"Holdings) e o Eleven Tiger (o Matansa) 1-0-4 ({_ST}, 30/11/2021)"),
        dict(mandante="Teen Ayuyu", visitante="Matansa", gm=15, gv=0, data="2021-11-24", post=1755,
             nota=f"{_ST}, 30/11/2021 (\"last Wednesday\"; o Matansa como Eleven Tiger; {_SKUNK})",
             gols_texto="NMI U18: Brian Lubao (4), Reginald Pascual (3), Akira Kadokura (2), Richard Steele (2) e outros 4 "
                        "(a nota não dá todos)"),
        dict(mandante="Matansa", visitante="The Old B Bank", gm=5, gv=4, data="2021-11-28", post=1755,
             nota=f"{_ST}, 30/11/2021 (\"last Sunday\"; o Matansa como Eleven Tiger)",
             gols_texto="Eleven Tiger: Bada Lee, Tanapon Unsa (3), JC Piring; Old B Bank: Suguru Takahashi e outros (a nota "
                        "não dá todos)"),
    ],
}
# notas de jogos da RSSSF (outra fonte diverge; fica a RSSSF): (temporada, fase, mandante, visitante) -> nota
OBS_JOGO: dict = {
    ("2021 Fall", "Final", "Latte", "Teen Ayuyu"): "autores: a RSSSF dá os 2 gols do Tan Holdings ao Sunjoon Tenorio (81 e "
        "90); o Marianas Variety de 15/12/2021 (na NMIFA) os dá ao Dylan Mister (81 e 90); fica a RSSSF",
}

# a prova de cada rebaixado (o importar.py marca "rebaixado" quem tem "Relegated" na linha da tabela da RSSSF; revisto
# em 30/12/2026 contra a temporada seguinte do pacote e a divisão B da página). Não há outros: a Wikipédia ("Marianas
# Soccer League 1" e "2") diz "there is no regular promotion/relegation between the two competitions", e as outras
# saídas da 1ª divisão (2013/14 Kanoa, 7º, na Division 2 de 2014 com a liga encolhendo de 8 para 6; 2018 Spring
# Okadaya e Winners & Pacific Eco.; 2019 Spring Kanoa e Matansa, na Division B do Fall; 2019 Fall KFAS; 2024 Spring e
# 2025 Spring Paire e Matansa, na MSL 2) não têm "relegated" nem nota de rebaixamento na página: ficam sem a marca.
# (temporada, clube) -> nota
REBAIXADOS_NOTA: dict = {
    ("2012 Spring", "SKY FC"): "rebaixado: \"Relegated\" na tabela final da A Division (RSSSF), abaixo da linha de corte; "
                               "o Tan Holdings (o Latte), 1º da B Division (\"Promoted\"), entra no Fall de 2012",
    ("2012 Fall", "Paire"): "rebaixado: \"Relegated\" na tabela final da A Division (RSSSF), abaixo da linha de corte; o "
                            "MP United, 1º da B Division (\"Promoted\"), entra no Spring de 2013; o Paire volta no "
                            "2013/14, com a divisão 1 de 8 clubes",
    ("2013/14", "Matansa"): "rebaixado: \"Relegated\" na classificação final (RSSSF), abaixo da linha de corte; joga a "
                            "Division 2 de 2014",
    ("2016 Fall", "Matansa"): "rebaixado: \"Relegated\" na classificação final da Division A (RSSSF); o Kanoa e o "
                              "Under-16 (o Teen Ayuyu), \"Promoted\" da Division B, entram no Spring de 2017, e o "
                              "Matansa joga a Division B de 2017",
    ("2016 Fall", "KFAS"): "rebaixado: \"Relegated\" na classificação final da Division A (RSSSF); o Kanoa e o Under-16 "
                           "(o Teen Ayuyu), \"Promoted\" da Division B, entram no Spring de 2017, e o KFAS joga a Division B "
                           "de 2017",
}
