"""Correções e casos especiais da liga de Guam, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- JOGO_FORA: linhas de jogo da RSSSF que não entram: (temporada, data, mandante, visitante) -> motivo.
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  data, mandante, visitante) -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos ou as outras fontes que ficam (explicadas), por temporada.
- ARTILHEIRO: o artilheiro publicado (a lista "Topscorers" da RSSSF; a tabela "Top goalscorers" do artigo da liga na
  Wikipédia, que cita as estatísticas da GFA). De 2000 a 2006 a RSSSF dá os artilheiros de um torneio só (a Fall de 2005,
  a Spring de 2006) e a Wikipédia o da Fall de 2006: não entram como artilheiro da edição (vão na observação).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {}
JOGO_FORA: dict = {}
JOGO_CORRIGE: dict = {}
# as diferenças que ficam explicadas
TABELA_RSSSF: dict = {
    "2005": "a tabela da Fall League da RSSSF não fecha (\"W-D-L records do not add up for any teams bar Crushers; 5 more "
            "wins than losses; total goal difference +15\"): parece contar só as vitórias contra as seleções de base "
            "(\"hors concours\"), sem os empates e as derrotas; e a RSSSF só tem 6 dos 15 jogos entre os 5 clubes da "
            "tabela; fica a tabela da RSSSF em tabelas_publicadas; os artilheiros da fase regular da Fall (Randy Espinosa, "
            "da sub-19, e Eric Sotto, da sub-16, com 12) ficam fora da tabela de artilheiros (um torneio só)",
    "2006": "a tabela da Fall League da RSSSF fecha com os 66 jogos; a federação dava outros gols a três clubes (\"[46-12?]\" "
            "ao Quality Distributors, \"[43-44?]\" à sub-15 e \"[6-68?]\" ao Han Ma Um): a RSSSF explica que a GFA contou "
            "a vitória do Quality sobre a sub-15 na 1ª rodada como 2-0 para a sub-15 e o 8-0 sobre o Han Ma Um como 16-0; "
            "ficam os números da RSSSF; artilheiros só de um torneio (a Spring: Zach Pangelinan, do Shipyard, 10; a Fall, "
            "pela Wikipédia: Eric Sotto, da sub-17, 32), fora da tabela de artilheiros",
    "2008/09": "o ogol tem os 60 jogos com os mesmos placares (58 casados pelo par e pela data), mas com a data um dia antes "
               "em todos (o fuso de Guam, UTC+10): fica a data da RSSSF",
    "2009/10": "o ogol dá a data um dia antes em 51 dos 53 jogos casados (o fuso); o ogol repete o Quality Distributors 5-0 "
               "Carpet Masters de 13/12/2009 (duas vezes, com a data de 12/12) e não tem o 9-3 de 09/12 (a conferência casa "
               "a cópia com o 9-3; o 9-3 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF",
    "2012/13": "o ogol dá 0-0 no Strykers 2-4 Quality Distributors de 23/03/2013 (o 0-0 do ogol é o jogo sem o placar "
               "lançado; o 2-4 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF",
    "2014/15": "o ogol dá Quality Distributors 4-6 Rovers em 18/10/2014 (a RSSSF 4-5, que fecha a tabela da RSSSF e a da "
               "Wikipédia): fica a RSSSF",
    "2016/17": "a tabela da Wikipédia vem do Soccerway e difere da RSSSF num jogo: a matriz de resultados da Wikipédia dá "
               "Guam Shipyard 1-2 Quality Distributors no 1º jogo do par (a RSSSF 2-1), por isso o Shipyard 12-0-4 e 86-27 "
               "e o Quality 7-1-8 e 42-45 na Wikipédia (a RSSSF 13-0-3 e 87-26, 6-1-9 e 41-46, que fecham com os jogos "
               "dela); a matriz também põe o 0-10 entre os Strykers e o Rovers com o mando trocado (a RSSSF: NAPA Rovers "
               "10-0 BOG Strykers); fica a RSSSF",
    "2017/18": "o jogo Shipyard Haya x Pago Bay Disasters de 06/04/2018 foi dado como derrota por 0-3 aos dois (\"awarded "
               "0-3 against both, both forfeited\"): entra sem placar (resultado_especial \"awd\"), e a tabela da RSSSF "
               "conta a derrota e os 3 gols contra para os dois (\"2 more losses than draws and overall goal difference "
               "-6\"); o U.O.G. Tritons x BOG Strykers de 26/04 não foi jogado (\"no referees; match apparently "
               "cancelled\"), por isso os dois com 15 jogos",
    "2024": "o ogol dá 0-0 no University of Guam 4-3 Dededo SC de 11/08/2024 (o jogo sem o placar lançado); a RSSSF dá "
            "\"also reported 14-0\" no Rovers 14-2 Islanders e \"also reported 10-0\" no Southern Heat 9-0 DSC: fica a "
            "RSSSF, que fecha as tabelas",
    "2026": "o ogol tem 19 dos 21 jogos (até 23/07/2026), 3 com 0-0 (sem o placar lançado: Strykers 7-1 Southern Heat, "
            "Quality Distributors 0-10 Wings, com o mando trocado, e Rovers 5-0 Sidekick) e o Quality Distributors 3-5 "
            "Strykers de 24/05 com 2-5: fica a RSSSF, que fecha a tabela",
}
# os nomes dos clubes como o pacote (clubes_gum.py)
_W = "Wikipédia (\"Top goalscorers\" do artigo da liga"
ARTILHEIRO: dict = {
    "2007": [{"jogador": "Eric Sotto", "clube": "Guam U-19", "gols": 16, "fonte": f"{_W}: \"Spring 2007\", \"Under-19 National\")"}],
    "2007/08": [{"jogador": "Ashton Surber", "clube": "Southern Cobras", "gols": 20,
                 "fonte": "RSSSF (guam08: \"20 Ashton Surber (Team No Ka Oi)\"; a Wikipédia também)"}],
    "2008/09": [{"jogador": "Min Sung Choi", "clube": "Strykers FC", "gols": 35,
                 "fonte": "RSSSF (guam09: \"35 Min Sung Choi (Paintco Strykers)\"; a Wikipédia também)"}],
    "2009/10": [{"jogador": "Min Sung Choi", "clube": "Strykers FC", "gols": 28,
                 "fonte": "RSSSF (guam2010: \"28 Min Sung Choi (Paintco Stryers)\", empatado; a Wikipédia também)"},
                {"jogador": "Matthew Welton", "clube": "Quality Distributors", "gols": 28, "fonte": "RSSSF (guam2010, idem)"}],
    "2010/11": [{"jogador": "Elias Merfalen", "clube": "Cars Plus FC", "gols": 15,
                 "fonte": "RSSSF (guam2011: \"15 Elias Merfalen (Cars Plus)\"; a Wikipédia também)"}],
    "2011/12": [{"jogador": "Jason Cunliffe", "clube": "Guam Shipyard", "gols": 32,
                 "fonte": "RSSSF (guam2012: \"32 Jason Cunliffe (Guam Shipyard)\", empatado; a Wikipédia também)"},
                {"jogador": "Scott Spindel", "clube": "Quality Distributors", "gols": 32, "fonte": "RSSSF (guam2012, idem)"}],
    "2012/13": [{"jogador": "Scott Spindel", "clube": "Quality Distributors", "gols": 42, "fonte": f"{_W})"}],
    "2013/14": [{"jogador": "Ashton Surber", "clube": "Southern Cobras", "gols": 32, "fonte": f"{_W}, empatados)"},
                {"jogador": "Jason Cunliffe", "clube": "Rovers FC (Guam)", "gols": 32, "fonte": f"{_W}, empatados)"}],
    "2014/15": [{"jogador": "Ian Mariano", "clube": "Rovers FC (Guam)", "gols": 32, "fonte": f"{_W}, que cita a GFA)"}],
    "2015/16": [{"jogador": "Min Sung Choi", "clube": "Guam Shipyard", "gols": 41,
                 "fonte": "RSSSF (guam2016: \"41 Min Sung Choi (Guam Shipyard)\"; a Wikipédia também)"}],
    "2016/17": [{"jogador": "Min Sung Choi", "clube": "Guam Shipyard", "gols": 32,
                 "fonte": f"{_W}, que cita as estatísticas da GFA da 20ª semana)"}],
    "2017/18": [{"jogador": "Ashton Surber", "clube": "Islanders FC (Guam)", "gols": 38,
                 "fonte": f"{_W}, que cita as estatísticas da GFA)"}],
    "2018/19": [{"jogador": "Min Sung Choi", "clube": "Rovers FC (Guam)", "gols": 36,
                 "fonte": f"{_W}, que cita as estatísticas finais da GFA)"}],
    "2019/20": [{"jogador": "Marcus Lopez", "clube": "Strykers FC", "gols": 27, "fonte": f"{_W}; até o abandono)"}],
    "2022/23": [{"jogador": "Marcus Lopez", "clube": "Strykers FC", "gols": 16, "fonte": f"{_W}: \"2023\")"}],
    "2024": [{"jogador": "Ivan Tcheugoue", "clube": "Wings FC", "gols": 37,
              "fonte": f"{_W}; o \"Yvan Tcheugoue\" da final na RSSSF)"}],
    "2025": [{"jogador": "Justin Cruz", "clube": "Rovers FC (Guam)", "gols": 49, "fonte": f"{_W}: \"Napa Rovers\")"}],
}
