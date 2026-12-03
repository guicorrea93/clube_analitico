"""Gera SCRATCH/achados_CCA.csv (grupo CCA: usa-1, mex-1, can-1). Uso: python -I revisao/CCA/gerar_csv.py <pasta_scratch>"""
import csv, sys
from collections import Counter

S = sys.argv[1]
A = []


def a(id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit="aberto"):
    A.append([id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------- usa-1 ----------------
a("USA1-001", "usa-1", "A vice / B classificação", "1926/27", "Fall River Marksmen; Boston Wonder Workers",
  "No ar: vice Fall River Marksmen (24-8-12, 56 pts); Boston Wonder Workers 3º com 55 pts e 'ajuste -2' (punição que não existe).",
  "RSSSF asli 1926/27 ordena por aproveitamento: Boston 25-7-12 .648 em 2º, Fall River .636 em 3º (os '55' da página são erro de digitação: 25V 7E = 57, como o .648). Wikipédia en '1926–27 American Soccer League': 2º Boston 57 pts; lista de campeões da ASL na Wikipédia en: runner-up Boston S.C. | SUGESTÃO: vice Boston Wonder Workers (57 pts, ajuste 0), Fall River 3º; nas edições só com tabela da ASL manter a ordem publicada (aproveitamento) em vez de reordenar por pontos; fonte: https://en.wikipedia.org/wiki/1926%E2%80%9327_American_Soccer_League ; mexer em: coleta/usa-1/importar.py classificacao() (bloco 'conferências / divisões', que ordena por pontos) e explicacoes.py (CORRECOES: Boston 57 pts)",
  "data/coleta/usa-1/rsssf/asli.html (1926/27); https://en.wikipedia.org/wiki/American_Soccer_League_(1921%E2%80%931933)#Champions ; https://clubeanalitico.pages.dev/?c=usa-1#campeonato/classificacao/1926%2F27",
  "alta", "coleta-concacaf")
a("USA1-002", "usa-1", "B classificação (clubes faltando, ASL)", "1921/22; 1922/23; 1925/26; 1926/27; 1928/29; 1929/30; 1930; 1932/33",
  "Harrison; Bethlehem Steel; J&P Coats; Newark Skeeters; Providence Gold Bugs; New York Americans",
  "Clubes fora da tabela ou com a campanha do outro turno: 1921/22 sem Harrison SC (4º); 1922/23 sem Harrison FC (7º); 1925/26 sem Bethlehem Steel (4º, 52 pts) e J&P Coats (8º); 1926/27 sem Newark Skeeters (10º); 1928/29 Providence 11º com a campanha do 2º turno (era 4º do 1º turno); 1929/30 sem Providence (4º); 1930 sem Pawtucket/J&P Coats (9º); 1932/33 New York Americans 10º com o 2º turno (era 3º do 1º turno, 14 pts).",
  "As linhas existem na RSSSF asli e na Wikipédia en de cada temporada (ex.: 1921/22 Harrison 24 8 7 8 45-44 23; 1928/29 Providence 24 13 5 11 53-44 31; 1932/33 NY Americans 11 6 3 3 14). Causa: ler_rsssf.tabelas_texto descarta a linha quando J != V+E+D (erro de soma da própria página). | SUGESTÃO: aceitar a linha mesmo com a soma errada (nota na observação) ou corrigir em CONSERTA_TEXTO com o número da Wikipédia; conferir de novo as 14 edições da ASL; fonte: https://en.wikipedia.org/wiki/1921%E2%80%9322_American_Soccer_League (e as páginas das outras temporadas); mexer em: coleta/usa-1/ler_rsssf.py tabelas_texto() (linha 'if r[\"v\"] + e_ + r[\"d\"] != r[\"j\"]: continue') e importar.py classificacao()",
  "data/coleta/usa-1/rsssf/asli.html; revisao/CCA/linhas_inconsistentes.py; https://en.wikipedia.org/wiki/1932%E2%80%9333_American_Soccer_League",
  "alta", "coleta-concacaf")
a("USA1-003", "usa-1", "B pontos (punições inventadas)", "1921/22; 1923/24; 1924/25; 1925/26; 1928/29; 1930; 1932; 1932/33; 2001",
  "Fall River Marksmen; Jersey City Celtics; outros",
  "1923/24: Fall River Marksmen (campeão) com 14 pts e 'ajuste -30'. Outros 'ajustes' tirados da diferença da tabela: 1924/25 Philadelphia FC -2, 1925/26 Newark -1, 1928/29 Newark -1, 1930 New York Giants +2, 1932 Boston -1, 1932/33 Queens -2, 2001 Colorado Rapids -2. 1921/22 Jersey City Celtics (5 jogos) dentro da tabela.",
  "RSSSF asli 1923/24 traz '14' por erro (19V 6E = 44); Wikipédia en '1923–24 American Soccer League': Fall River 44 pts. A Wikipédia de 1921/22 tira o Celtic FC da tabela oficial ('removed from the official league standings'). Os demais ajustes não têm punição explicada na página (a conferir um a um). | SUGESTÃO: Fall River 1923/24 = 44 pts, ajuste 0; Jersey City Celtics fora da classificação de 1921/22 (ou com nota); ajuste só com punição documentada; fonte: https://en.wikipedia.org/wiki/1923%E2%80%9324_American_Soccer_League ; mexer em: coleta/usa-1/explicacoes.py (CORRECOES) e importar.py (ajuste = pts - conta só quando a página fala de punição)",
  "data/coleta/usa-1/rsssf/asli.html; https://en.wikipedia.org/wiki/1921%E2%80%9322_American_Soccer_League",
  "media", "coleta-concacaf")
a("USA1-004", "usa-1", "C mando de campo", "1996", "todos",
  "Os 160 jogos da fase regular de 1996 com mandante e visitante trocados (ex.: 06/04/1996 'DC United 0x1 San Jose Earthquakes'; 13/04 'DC United 0x4 Columbus Crew').",
  "A página usa96 da RSSSF escreve o VISITANTE primeiro (a estreia, San Jose Clash 1-0 DC United, foi no Spartan Stadium, público 31.683, que a página põe ao lado). Transfermarkt: 160 de 160 jogos com o mando ao contrário do banco. | SUGESTÃO: inverter mandante e visitante (com os gols e autores) nos jogos de 1996 lidos da usa96; aproveitar o público entre parênteses; fonte: https://www.transfermarkt.us/major-league-soccer/gesamtspielplan/wettbewerb/MLS1/saison_id/1995 ; mexer em: coleta/usa-1/ler_rsssf.py linhas() ou edicoes.py (marcar usa96 como 'visitante primeiro')",
  "data/coleta/usa-1/rsssf/usa96.html; revisao/CCA/usa1996_mando.py", "media", "coleta-concacaf")
a("USA1-005", "usa-1", "C datas das fases finais (playoffs)", "1996-2025 (115 jogos com par na ESPN de 2002 a 2025; lista em revisao/CCA/usa-1_fases_finais_datas.txt)", "vários",
  "Jogos de playoffs com a data do último cabeçalho de data: MLS Cup 2019 em 24/10/2019; finais de conferência de 2019 em 24/10; MLS Cup 2003 em 09/11/2003; MLS Cup 1999 e as finais de conferência de 1999 em 23/10 (varredura: 'jogo repetido').",
  "A RSSSF põe a data no título da fase ('Western Conference [Oct 29]', 'MLS Cup [Nov 10, CenturyLink Field, Seattle]'); o leitor só lê data em linha que é só data. ESPN: 115 de 369 jogos de fase final (2002-2025) com data diferente (>1 dia); Wikipédia en: finais de conferência de 2019 em 29 e 30/10, MLS Cup em 10/11. | SUGESTÃO: ler a data entre colchetes de qualquer linha de título que não é jogo; refazer as datas dos playoffs; fonte: https://en.wikipedia.org/wiki/2019_MLS_Cup_playoffs ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler() (bloco 'if fases:': atualizar 'data' com achar_data() do trecho entre colchetes) e reimportar as ligas da CONCACAF",
  "data/coleta/usa-1/rsssf/usa2019.html; data/coleta/usa-1/espn/usa1_*.json; revisao/CCA/playoffs_espn.py", "media", "coleta-concacaf")
a("USA1-006", "usa-1", "C datas (jogos remarcados)", "1999; 2000; 2001; 2002", "vários",
  "Jogos remarcados com a data da rodada anterior: 1999 (7, ex.: Columbus Crew x New England em 13/06 em vez de 16/06), 2000 (15), 2001 (15, até 4 dias), 2002 (11).",
  "As páginas da RSSSF trazem 'Moved Match [Apr 18]' / 'Moved Matches [Jun 16]'; esse título não é lido como data. O transfermarkt confirma as datas dos títulos. | SUGESTÃO: tratar 'Moved Match(es) [data]' como linha de data (a mesma correção do USA1-005); fonte: https://www.transfermarkt.us/major-league-soccer/gesamtspielplan/wettbewerb/MLS1/saison_id/1999 ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py _linha_de_data()/ler()",
  "data/coleta/usa-1/rsssf/usa99.html, usa00.html, usa01.html, usa02.html; revisao/CCA/tm_comparar.py", "media", "coleta-concacaf")
a("USA1-007", "usa-1", "C fase da final (MLS Cup)", "2001; 2002; 2010", "San Jose Earthquakes; Los Angeles Galaxy; Colorado Rapids",
  "No ar: a MLS Cup aparece em outra fase e o ano fica sem 'Final': 2001 SJ 2-1 LA em 'Semifinal de conferência'; 2002 LA 1-0 NE em 'Final de conferência'; 2010 Colorado 2-1 FC Dallas em 'Final de conferência' (3 jogos na aba).",
  "RSSSF: 'MLS Cup Final [Oct 21, Columbus, Ohio]' (2001), 'Final [Oct 20, Foxboro, Mass]' (2002), 'Final [Nov 21, BMO Field, Toronto]' (2010). Em ler_rsssf.FASES o padrão da final de conferência aceita 'Final' sozinho e o da MLS Cup não aceita 'MLS Cup Final'. | SUGESTÃO: '^(MLS Cup( Final)?|Final)( \\[.*)?$' -> 'Final', antes do padrão de conferência, e o de conferência exigir 'Conference'/'Eastern'/'Western'; fonte: https://www.rsssf.org/tablesu/usa2010.html ; mexer em: coleta/usa-1/ler_rsssf.py FASES",
  "https://clubeanalitico.pages.dev/?c=usa-1#campeonato/jogos/2010 ; SCRATCH/CCA/tela_3.png", "media", "coleta-concacaf")
a("USA1-008", "usa-1", "B classificação (1999 e 2002)", "1999; 2002", "DC United; Los Angeles Galaxy",
  "No ar: 1999 e 2002 com a classificação calculada com os jogos dos playoffs (DC United 38 J em 1999; LA Galaxy 34 J em 2002) e, em 1999, pontos 3-1-0 com o shootout contado como empate (DC United 73 pts, LA 71). Nas outras edições da MLS a classificação é a tabela da fase regular.",
  "RSSSF usa99: DC United 32 17 6/3 6 65-43 57 (V, vitórias/derrotas no shootout, D), LA Galaxy 54; usa02 'Overall Table': LA Galaxy 28 13/3 3 6/3 44-33 51. O leitor de tabelas não lê os formatos 'W SOW/SOL L' e 'W/ETW D L/ETL'. | SUGESTÃO: ler essas duas tabelas (ou pôr à mão em explicacoes) e usar a fase regular, como nos outros anos; fonte: https://www.rsssf.org/tablesu/usa99.html ; mexer em: coleta/usa-1/ler_rsssf.py tabelas_texto()/_cabecalho()",
  "data/coleta/usa-1/rsssf/usa99.html; usa02.html; https://clubeanalitico.pages.dev/?c=usa-1#campeonato/classificacao/1999", "media", "coleta-concacaf")
a("USA1-009", "usa-1", "C jogos faltando", "2004", "DC United; New York Red Bulls; New England Revolution",
  "2004 sem 2 jogos: NY Red Bulls 0-1 DC United (fase regular, já anotado como pendência) e a final do Leste DC United 3-3 New England (4-3 nos pênaltis, 06/11/2004). A aba 'Final de conferência' só tem o Oeste.",
  "Transfermarkt (MetroStars 0:1 D.C. United, 01/10/2004 no fuso do site) e Wikipédia en '2004 Major League Soccer season' (Conference finals: 6/11/2004, RFK Stadium, New England 3–3 D.C. United, pênaltis 3–4). | SUGESTÃO: acrescentar os 2 jogos em explicacoes com essas fontes; fonte: https://en.wikipedia.org/wiki/2004_Major_League_Soccer_season ; mexer em: coleta/usa-1/explicacoes.py / outras_fontes.py",
  "https://www.transfermarkt.us/major-league-soccer/gesamtspielplan/wettbewerb/MLS1/saison_id/2003", "media", "coleta-concacaf")
a("USA1-010", "usa-1", "D artilheiros", "1996; 2003; 2004; 2010; 2011; 2014-2023; 2025 (e faltam 1997-2002, 2006, 2007)", "vários",
  "No ar: artilheiro = contagem dos gols com autor, com os playoffs: 2025 Messi 34 (Resumo 'Artilheiro 34 gols'); 2019 Vela 36; 2018 Martínez 34; 2014 Wright-Phillips 30; 2010 Wondolowski e Buddle 19; 2011 só Wondolowski 16; 2020 três com 14; 2022 três com 23; 1996 Preki 10.",
  "Chuteira de Ouro (artilharia da fase regular), Wikipédia en 'MLS Golden Boot': 1996 Roy Lassiter 27; 2010 Wondolowski 18; 2011 De Rosario 16 (por três clubes); 2014 BWP 27; 2015 Giovinco 22; 2018 Martínez 31; 2019 Vela 34; 2020 Diego Rossi 14; 2021 Castellanos 19; 2022 Mukhtar 23; 2023 Bouanga 20; 2025 Messi 29. Bate em 7 de 22. | SUGESTÃO: artilheiro só com os gols da fase regular, somando os clubes do jogador, ou a lista oficial de 1996 a 2025; fonte: https://en.wikipedia.org/wiki/MLS_Golden_Boot ; mexer em: coleta/usa-1/importar.py (artilheiros: filtrar a fase 'Primeira fase' e agrupar por jogador)",
  "https://clubeanalitico.pages.dev/?c=usa-1#campeonato/resumo/2025 ; SCRATCH/CCA/tela_11.png", "media", "coleta-concacaf")
a("USA1-011", "usa-1", "D autores dos gols", "1996", "vários",
  "417 dos 570 gols com autor de 1996 com o nome quebrado pela assistência: 'Lassiter (Valderrama', 'Hurtado (Cienfuegos', 'Galderisi (Lassiter'.",
  "RSSSF usa96 escreve 'Lassiter (Pittman) 25' (autor, assistentes entre parênteses, minuto). | SUGESTÃO: tirar o parêntese de assistência do nome (o primeiro nome é o autor); fonte: https://www.rsssf.org/tablesu/usa96.html ; mexer em: coleta/usa-1/autores.py",
  "db/futebol.db tabela gol (usa-1, 1996)", "media", "coleta-concacaf")
a("USA1-012", "usa-1", "E mesmo clube com dois cadastros (NASL)", "1971-1984", "Toronto Metros-Croatia; Toronto Blizzard",
  "Dois clubes: Toronto Metros-Croatia (1971-1978, campeão 1976) e Toronto Blizzard (1979-1984, vice 1983 e 1984). A docstring de clubes_usa.py põe a passagem entre os que 'mudaram de cidade'.",
  "Wikipédia en 'Toronto Blizzard (1971–1984)': uma franquia só, fundada em 1971, apelidos Metros, Metros-Croatia e Blizzard, sempre em Toronto (vendida e renomeada em 1979). Pela regra da própria coleta (renomeação na mesma cidade = mesmo clube) seria um cadastro. | SUGESTÃO (decisão do Guilherme, D-CCA-1): juntar em 'Toronto Blizzard' (com o nome de época na observação); fonte: https://en.wikipedia.org/wiki/Toronto_Blizzard_(1971%E2%80%931984) ; mexer em: coleta/usa-1/clubes_usa.py REGRAS",
  "coleta/usa-1/clubes_usa.py (docstring e REGRAS)", "media", "coleta-concacaf")
a("USA1-013", "usa-1", "E nomes de época e identidades da ASL", "1923/24-1932/33", "New York Soccer Club; New York Giants; Fall River FC; Boston Wonder Workers; New Bedford Whalers",
  "O New York Giants de 1923-1930 aparece como 'New York Soccer Club' (nome só de 1930) em todas as temporadas; o New York Nationals aparece como 'New York Giants' desde 1927/28 (o 3º de 1928/29 é o Nationals). O Fall River FC de 1931 (ex-Providence) e o de 1932/33 (campeão) estão num cadastro só; o Boston Bears de 1931-32 está junto do Wonder Workers.",
  "RSSSF asli (1930: 'the New York Giants became the New York Soccer Club. The New York Nationals were renamed the New York Giants') e Wikipédia en (lista de clubes da ASL: 'Fall River F.C. (1922–1931)' e 'Fall River F.C. (1932)'; 'Boston Bears (soccer)' à parte do Boston Soccer Club). | SUGESTÃO (D-CCA-3): exibir 'New York Giants (1923)' e 'New York Nationals' (ou o nome de época) e conferir as três identidades com a Wikipédia en; fonte: https://en.wikipedia.org/wiki/American_Soccer_League_(1921%E2%80%931933) ; mexer em: coleta/usa-1/clubes_usa.py REGRAS",
  "data/coleta/usa-1/rsssf/asli.html (1930 Fall)", "baixa", "coleta-concacaf")
a("USA1-014", "usa-1", "B números (NASL)", "1968", "Detroit Cougars",
  "Detroit Cougars 1968: 6-4-21, gols 65-40 (saldo positivo para o último colocado).",
  "Wikipédia en '1968 North American Soccer League season': 48-65; a soma de gols pró e contra da liga no pacote não fecha (941 x 891). | SUGESTÃO: 48-65; fonte: https://en.wikipedia.org/wiki/1968_North_American_Soccer_League_season ; mexer em: coleta/usa-1/explicacoes.py (CORRECOES)",
  "data/coleta/usa-1/rsssf/nasl.html linha 145", "baixa", "coleta-concacaf")
a("USA1-015", "usa-1", "E escudos faltando", "todas", "New York Cosmos; Tampa Bay Mutiny; Miami Fusion; clubes da NASL e da ASL",
  "Só 31 de 134 clubes com escudo (todos da MLS atual, conferidos: certos); sem escudo o New York Cosmos (5 títulos), Tampa Bay Rowdies, Chicago Sting, Tampa Bay Mutiny, Miami Fusion e toda a NASL/ASL.",
  "Escudos da NASL e dos extintos da MLS existem na Wikipédia en e no transfermarkt (Tampa Bay Mutiny 1994-2002, Miami Fusion 1997-2002). | SUGESTÃO: buscar os ~20 clubes com mais temporadas (NASL e MLS extintos); fonte: https://en.wikipedia.org/wiki/New_York_Cosmos_(1970%E2%80%931985) ; mexer em: baixar_escudos.py (PAGINAS)",
  "SCRATCH/CCA/escudos.png; revisao/CCA/folha_escudos.py", "baixa", "banco-painel")
a("USA1-016", "usa-1", "C nomes de fase", "1996; 2020", "vários",
  "1996: todos os jogos de playoffs numa fase 'Playoffs' (quartas, semifinais e MLS Cup juntas); 2020: a rodada eliminatória (play-in: Nashville x Inter Miami, New England x Montréal) numa fase 'Playoffs'.",
  "RSSSF usa96 (Quarterfinals, Semifinals, MLS CUP '96) e usa2020 (Play-In Round). | SUGESTÃO: 'Quartas de final', 'Semifinal de conferência' e 'Final' em 1996; 'Repescagem' no play-in de 2020; fonte: https://www.rsssf.org/tablesu/usa2020.html ; mexer em: coleta/usa-1/ler_rsssf.py FASES",
  "revisao/CCA/varredura.py (saída em SCRATCH/CCA/varredura.txt)", "baixa", "coleta-concacaf")
a("USA1-017", "usa-1", "A campeões e vices", "1921/22-2025 (63)", "—",
  "Campeão da MLS = vencedor da MLS Cup nas 30 edições (a Supporters' Shield fica na observação e aparece logo abaixo do campeão e do vice); NASL = playoffs/Soccer Bowl; ASL = lista da RSSSF.",
  "RSSSF usachamp (Division I) e Wikipédia en (ASL, NASL, MLS Cup): 63 de 63 campeões iguais; vices iguais menos 1926/27 (USA1-001). Escopo (ASL I, 1967, NASL, MLS; sem 1985-1995) documentado em docs/coleta/usa-1.md e no COMECE-AQUI da CONCACAF, seção 6.",
  "data/coleta/usa-1/rsssf/usachamp.html; https://en.wikipedia.org/wiki/American_Soccer_League_(1921%E2%80%931933)", "baixa", "coleta-concacaf", "nao-e-erro")

# ---------------- mex-1 ----------------
a("MEX1-001", "mex-1", "A vice inexistente (edições sem campeão)", "1930/31; 2020 Clausura", "Real Club España; León",
  "No ar: as duas edições sem campeão têm vice: Real Club España em 1930/31 e León no Clausura 2020 (contam em 'Vices' e no Pódio da História).",
  "Wikipédia es (Primera División de México, 'Historial de temporadas'): 1930-31 'Suspendido', Clausura 2020 'Torneo finalizado debido a la pandemia', sem campeão nem subcampeão; RSSSF mexhist 'No championship awarded'. Causa: importar.situacao() marca 'vice' em quem está em 2º mesmo sem campeão. O mesmo acontece em gua-1, hon-1 (1972/73, 2020 Clausura), pan-1, slv-1, jam-1, cuw-1, hai-1 e sur-1 (e em bol-1, nga-1, arg-2). | SUGESTÃO: 'vice' só quando há campeão; no painel, não contar vice em edição sem campeão; fonte: https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_M%C3%A9xico#Historial_de_temporadas ; mexer em: coleta/mex-1/importar.py situacao() (e a cópia nas outras ligas da CONCACAF)",
  "data/coleta/mex-1/pacote/classificacao_final.csv (1930/31 e 2020 Clausura); painel/dados/mex-1.js (ED)", "alta", "coleta-concacaf")
a("MEX1-002", "mex-1", "B pontos (leitura da tabela)", "1910/11; 1912/13; 1924/25; 1937/38; 1961/62; 2020 Clausura", "Guadalajara; América do México; Necaxa; Pachuca e outros (24 linhas)",
  "No ar: pontos errados e 'punição' inventada: 1961/62 Guadalajara (campeão) 3 pts, 'ajuste -38'; 1924/25 América 5, Necaxa 0, España 2 (os 7 clubes); 1937/38 Marte 7, América 13, Atlante 14; 1910/11 Reforma 4, Pachuca 1, British-Popo 0, Club México 0; 1912/13 cinco clubes; 2020 Clausura Pachuca 1, Querétaro 2, San Luis 4, Toluca 2, Tijuana 6, Atlas 7, Monterrey 7.",
  "RSSSF: mex62 'Guadalajara 26 20 1 5 58 17 41 3.41'; mex25 'América 12 10 2 0 21 4 5.25 22' (média antes dos pontos); mex38 'Marte 10 5 0 5 26 33 -7 10' (saldo antes dos pontos); mexhist Clausura 2020 'Pachuca 10 4 2 4 11 12 -1 14'. O leitor pega a média ou o saldo no lugar dos pontos. | SUGESTÃO: 1961/62 Guadalajara 41; 1924/25 22-14-13-11-9-9-6; 1937/38 Marte 10, España/América/Atlante 7; 1910/11 9-5-5-3; Clausura 2020 Pachuca 14, Querétaro 14, San Luis 13, Toluca 10, Tijuana 9, Atlas 9, Monterrey 5; ajuste 0; ler o cabeçalho (GAVG, DIF) antes de atribuir as colunas; fonte: https://www.rsssf.org/tablesm/mexhist.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py linha_tabela() e coleta/mex-1/conferir.py _hist()",
  "data/coleta/mex-1/rsssf/mex62.html, mex25.html, mex38.html, mex1911.html, mexhist.html; https://clubeanalitico.pages.dev/?c=mex-1#campeonato/classificacao/2020%20Clausura ; SCRATCH/CCA/tela_5.png", "media", "coleta-concacaf")
a("MEX1-003", "mex-1", "C jogos de outra competição (Copa Tower)", "1920/21 Liga Mexicana; 1921/22 Liga Mexicana", "Club México; Deportivo Internacional; Asturias; Germania FV; Tranvías",
  "No ar: 1920/21 'Final' Club México 1-0 Deportivo Internacional (17/04/1921), 'Semifinal' Asturias x Dep. Internacional (W.O.), Dep. Internacional 3-0 Germania (03/04/1921, aparece como 'maior goleada') e Morelos x Club México (W.O.) na 'Primeira fase'; 1921/22 'Semifinal' Germania 4-1 Club México e Asturias 0-0 Tranvías, 'Desempate do título' Asturias x Tranvías (W.O.), 'Final' Asturias 2-0 Germania (02/04/1922). O campeão de 1920/21 é o Asturias e a 'Final' é de outros clubes (varredura: pódio x final).",
  "RSSSF mex21 e mex22: esses jogos estão sob 'Copa Tower 1921 (official cup)' e 'Copa Tower 1921-22 (Cup Tournament)', depois da tabela final da liga. | SUGESTÃO: cortar o trecho da Liga Mexicana no título 'Copa Tower' (saem 8 jogos); fonte: https://www.rsssf.org/tablesm/mex21.html ; mexer em: coleta/mex-1/edicoes.py (trechos das edições 'Liga Mexicana' de 1920/21 e 1921/22, ou FIM_PADRAO com '^Copa Tower')",
  "https://clubeanalitico.pages.dev/?c=mex-1#campeonato/jogos/1920%2F21%20Liga%20Mexicana ; SCRATCH/CCA/tela_7.png", "media", "coleta-concacaf")
a("MEX1-004", "mex-1", "B/C playoff do rebaixamento dentro da tabela", "1932/33; 1968/69; 1970/71-1984/85 (14 edições)", "Veracruz; Torreón; Necaxa; Irapuato; Zacatepec; Pachuca e outros",
  "A fase 'Playoff do rebaixamento' não começa por 'Desempate': os jogos entram na classificação calculada (1971/72: Veracruz 36 J, Torreón 37, Necaxa 36, Irapuato 37, com os pontos desses jogos) e na Corrida. Em 1972/73 três jogos do rebaixamento ficaram em fases do título: Laguna de Torreón 3-0 Zacatepec (06/06) e Zacatepec 1-0 Pachuca (23/06) em 'Desempate do título', Pachuca 0-0 Zacatepec (20/06) na 'Final' (varredura: 'Final com jogos demais').",
  "Plano de coleta 2.2 (jogos extras de rebaixamento ficam numa fase que começa por 'Desempate'); RSSSF mex72/mex73 ('Relegation playoffs'). | SUGESTÃO: renomear para 'Desempate do rebaixamento' e corrigir a fase dos 3 jogos de 1972/73; fonte: https://www.rsssf.org/tablesm/mex73.html ; mexer em: coleta/mex-1/ler_rsssf.py FASES (e a regra 'Relegation Final')",
  "docs/coleta/plano-de-coleta.md 2.2; revisao/CCA/varredura.py", "media", "coleta-concacaf")
a("MEX1-005", "mex-1", "C datas das fases finais (liguilla)", "2002 Apertura a 2026 Clausura (96 jogos; lista em revisao/CCA/mex-1_fases_finais_datas.txt); provável também antes de 2002", "vários",
  "Finais, semifinais, repescagem e play-in com a data da rodada anterior: 2024 Clausura, final (ida e volta) em 19/05/2024; 2003 Apertura, final (as duas) em 14/12/2003 e repescagem em 22/11 (varredura: 'jogo repetido Tecos x Cruz Azul').",
  "A RSSSF põe a data no título ('First Leg [Dec 14]', 'Second Leg [Dec 17]'); ESPN: 96 de 465 jogos de fase final de 2002 em diante com data diferente (52 de finais): 2024 Clausura final em 23/05 e 26/05; 2003 Apertura em 17/12 e 20/12. | SUGESTÃO: a mesma correção do USA1-005 (data entre colchetes em linha de título) e reimportar; fonte: https://www.rsssf.org/tablesm/mex2024.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler()",
  "data/coleta/mex-1/espn/mex1_*.json; revisao/CCA/playoffs_espn.py", "media", "coleta-concacaf")
a("MEX1-006", "mex-1", "B critério da classificação", "2002 Apertura-2011 Clausura x 2011 Apertura-2026", "—",
  "Até o Clausura 2011 a classificação é 'calculada' (fase alcançada, com os jogos da liguilla: Monterrey 23 J no Apertura 2010); do Apertura 2011 em diante é a tabela da fase regular da RSSSF com campeão e vice em cima (17 J). O 3º do Pódio muda de sentido (semifinalista x melhor da fase regular; 24 'semifinalista fora do top 4' na varredura).",
  "docs/coleta/mex-1.md (coluna Classificação). | SUGESTÃO: um critério só para todos os torneios curtos (como na usa-1: tabela da fase regular com campeão e vice em cima), dito na observação; mexer em: coleta/mex-1/importar.py classificacao()",
  "docs/coleta/mex-1.md", "baixa", "coleta-concacaf")
a("MEX1-007", "mex-1", "D nomes de artilheiros", "2024 Apertura; 2025 Clausura; 2025 Apertura", "Paulinho (Toluca); Uroš Đurđević",
  "O mesmo jogador com dois nomes: 'Joao Paulo Diaz' (2024 Apertura e 2025 Clausura) e 'Paulinho' (2025 Apertura); 'Uros Durdevic' sem acentos.",
  "Wikipédia en '2024–25 Liga MX season' (Top goalscorers: Paulinho, Toluca; Uroš Đurđević). | SUGESTÃO: 'Paulinho' nas três edições; fonte: https://en.wikipedia.org/wiki/2024%E2%80%9325_Liga_MX_season ; mexer em: coleta/mex-1/importar.py (artilheiros: dicionário de nomes)",
  "revisao/CCA/mex_artilheiros_banco.txt", "baixa", "coleta-concacaf")
a("MEX1-008", "mex-1", "D autores dos gols (texto da fonte no nome)", "1909/10; 1913/14; 1914/15; 1922/23; 1928/29; 1976/77", "—",
  "31 gols com pedaço da fonte no nome do autor: 'J. McConnell (1p', 'Abigail Quiroz (2p', 'Vial (James or John ?'.",
  "RSSSF (anotações entre parênteses depois do nome). | SUGESTÃO: limpar o parêntese ('(1p' = 1º tempo) do nome; mexer em: coleta/mex-1/autores.py",
  "db/futebol.db tabela gol (mex-1)", "baixa", "coleta-concacaf")
a("MEX1-009", "mex-1", "E escudos faltando", "todas", "Real Club España; Asturias; Zacatepec; Oro; Marte; Tampico; Atlético Celaya; Toros Neza e outros",
  "28 de 92 clubes com escudo (os 28 conferidos: certos); sem escudo o Real Club España (14 títulos), Asturias, Zacatepec, Oro, Marte, Tampico, Tampico Madero, Atlético Celaya, Toros Neza, Correcaminos, Atlético Potosino, Laguna.",
  "Há escudos na Wikipédia es e no transfermarkt (Atlético Celaya, Toros Neza, Tampico Madero, Correcaminos). | SUGESTÃO: buscar os ~15 com mais temporadas; mexer em: baixar_escudos.py (PAGINAS)",
  "SCRATCH/CCA/escudos.png", "baixa", "banco-painel")
a("MEX1-010", "mex-1", "C mando e data (era amadora)", "1902/03", "Reforma AC; Mexico Cricket Club; Pachuca; Orizaba AC; British Club",
  "30/11/1902 'Mexico Cricket Club 0x5 Reforma AC'; 01/01/1903 'Orizaba AC 1x0 Pachuca'; British Club x Pachuca em 07/12/1902.",
  "Wikipédia es 'Liga Mexicana de Football Amateur Association 1902-03' (com The Mexican Herald, Hemeroteca da UNAM): Reforma 5-0 México CC; Pachuca 0-1 Orizaba; British x Pachuca em 08/12/1902. | SUGESTÃO: conferir as 3 linhas na página mex1903 da RSSSF e, valendo o jornal, corrigir; fonte: https://es.wikipedia.org/wiki/Liga_Mexicana_de_Football_Amateur_Association_1902-03 ; mexer em: coleta/mex-1/explicacoes.py",
  "revisao/CCA/es_comparar.py", "baixa", "coleta-concacaf")
a("MEX1-011", "mex-1", "E cidade/região de clube que mudou de cidade", "2007 Apertura; 2003-2026", "Atlante; Necaxa",
  "Atlante com cidade 'Ciudad de México' (o título do Apertura 2007 foi em Cancún, Quintana Roo) e Necaxa em Ciudad de México (em Aguascalientes desde 2003). 'Títulos por estado' conta tudo para a capital.",
  "Wikipédia es 'Atlante Fútbol Club' (Cancún 2007-2020) e 'Club Necaxa' (Aguascalientes desde 2003). A identidade (mesmo clube) é a de todas as fontes; o plano diz 'mudança de cidade gera outro clube' (D-CCA-2). | SUGESTÃO: manter um clube só, com a exceção registrada, e anotar a cidade de cada época; mexer em: coleta/mex-1/clubes_mex.py CLUBES",
  "coleta/mex-1/clubes_mex.py", "baixa", "coleta-concacaf")
a("MEX1-012", "mex-1", "A campeões e vices", "1902/03-2026 Clausura (158)", "—",
  "154 de 154 campeões e vices iguais aos da Wikipédia es, tirando nomes de época (Atlético Español 1973/74 = Necaxa). 1920/21 e 1921/22 (4 edições) seguem a decisão de 23/11. Ordem Clausura antes do Apertura e Verano antes do Invierno no mesmo ano: certa (PN4-019).",
  "Wikipédia es, 'Historial de temporadas' (1920-21 e 1921-22: 'Campeón no reconocido'); RSSSF mexchamp conta as duas ligas com a nota (3) 'some references indicate that were annulled': é a mesma informação que a decisão de 23/11 já considerou (sem prova nova).",
  "https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_M%C3%A9xico#Historial_de_temporadas ; revisao/CCA/mex_comparar_campeoes.py", "baixa", "coleta-concacaf", "nao-e-erro")
a("MEX1-013", "mex-1", "B aviso do painel", "1921/22 Liga Nacional", "Tigres (1918)",
  "Tigres (1918) com 1 jogo (Real Club España 3-1 Tigres, 04/12/1921) e fora da classificação, que só tem campeão e vice.",
  "LIMITE DA FONTE: a RSSSF só traz 'known results' da Liga Nacional de 1921/22 (não terminou) e nenhuma tabela; o painel já põe o clube no fim com '—' (PN4-018). Fonte que resolveria: Hemeroteca Nacional Digital (UNAM).",
  "data/coleta/mex-1/rsssf/mex22.html", "baixa", "coleta-concacaf", "nao-e-erro")

# ---------------- can-1 ----------------
a("CAN1-001", "can-1", "B classificação (Vancouver 86ers fora da tabela)", "1987-1992", "Vancouver Whitecaps (86ers)",
  "No ar: em 1987 o Vancouver jogou quartas e semifinal e não está na tabela (aviso); de 1988 a 1991 é o campeão no topo com '—' em tudo; em 1992 é o vice com '—'.",
  "RSSSF csl e Wikipédia en de cada temporada: 1987 9-3-8 37-27 21 (2º do Oeste); 1988 21-6-1 84-30 48; 1989 18-6-2 65-33 42; 1990 17-6-3 69-26 40; 1992 11-3-6 42-28 36. A linha 'Vancouver 86ers' é descartada pelo leitor de tabelas (número no nome). | SUGESTÃO: ler as linhas com '86ers' (como linhas() faz com os nomes com números em Trinidad) e pôr o Vancouver na posição da tabela; fonte: https://en.wikipedia.org/wiki/1988_Canadian_Soccer_League_season ; mexer em: coleta/can-1/ler_rsssf.py (tabelas: nome com número)",
  "data/coleta/can-1/rsssf/csl.html; https://clubeanalitico.pages.dev/?c=can-1#campeonato/classificacao/1988 ; SCRATCH/CCA/tela_8.png", "alta", "coleta-concacaf")
a("CAN1-002", "can-1", "B classificação (York9 fora da tabela)", "2019; 2020", "Inter Toronto (York9 FC)",
  "No ar: 2019 com 6 clubes (FC Edmonton em 3º) e 2020 com 7, sem o York9, que tem os jogos (aviso).",
  "Wikipédia en '2019 Canadian Premier League season' (tabela geral): York9 9-7-12 39-37 34 pts, 3º; 2020 (1ª fase): York9 2-4-1 8-7 10, 5º. A linha 'York 9 FC' é descartada (número no nome). | SUGESTÃO: ler 'York 9 FC' (Inter Toronto) e refazer a ordem; fonte: https://en.wikipedia.org/wiki/2019_Canadian_Premier_League_season ; mexer em: coleta/can-1/ler_rsssf.py (tabelas: nome com número) / clubes_can.py",
  "data/coleta/can-1/rsssf/can2019.html linha 177; can2020.html", "alta", "coleta-concacaf")
a("CAN1-003", "can-1", "B classificação (Toronto Blizzard 1988)", "1988", "Toronto Blizzard (CSL)",
  "No ar: Toronto Blizzard fora da tabela de 1988 (jogou as quartas e a semifinal; aviso).",
  "RSSSF csl 1988 'Toronto Blizzard 28 7 13 7' (soma 27, erro da página: a linha é descartada); Wikipédia en '1988 Canadian Soccer League season': 8-13-7, 44-31, 29 pts, 2º do Leste. | SUGESTÃO: 28 8 13 7 44-31 29 em CORRECOES; fonte: https://en.wikipedia.org/wiki/1988_Canadian_Soccer_League_season ; mexer em: coleta/can-1/explicacoes.py",
  "data/coleta/can-1/rsssf/csl.html", "media", "coleta-concacaf")
a("CAN1-004", "can-1", "B pontos (punições inventadas)", "1987; 1990", "Edmonton Brickmen; Toronto Blizzard (CSL); Winnipeg Fury",
  "Ajustes que não existem: 1987 Edmonton Brickmen -1 (7-7-6), Toronto Blizzard +2 (6-6-8); 1990 Winnipeg Fury -3 (7-11-8), Edmonton Brickmen -8 (6-14-6).",
  "Wikipédia en (temporadas 1987 e 1990 do CSL): 1987 Edmonton 7-6-7 20 pts, Toronto 6-8-6 20; 1990 Winnipeg 7-8-11 22, Edmonton 6-6-14 18 (empates e derrotas trocados na RSSSF). As punições de 1992 (London e Toronto -3) são verdadeiras. | SUGESTÃO: corrigir V/E/D e ajuste 0; fonte: https://en.wikipedia.org/wiki/1990_Canadian_Soccer_League_season ; mexer em: coleta/can-1/explicacoes.py (CORRECOES)",
  "data/coleta/can-1/rsssf/csl.html", "media", "coleta-concacaf")
a("CAN1-005", "can-1", "C datas dos playoffs da CPL", "2019; 2022; 2023; 2024", "vários",
  "Todos os jogos de playoffs com a data do último jogo da fase regular: 2023 em 07/10 (inclusive a final Forge 2-1 Cavalry); 2024 em 19/10; 2022 em 09/10; 2019, final (ida e volta) em 19/10 (varredura: 'jogo repetido Cavalry x Pacific 07/10/2023').",
  "RSSSF can2023: 'Qualifing Round [Oct 11]', 'Semifinal [Oct 21]', 'Final [Oct 28, Hamilton]'. | SUGESTÃO: a mesma correção do USA1-005 (data no título da fase); fonte: https://www.rsssf.org/tablesc/can2023.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler()",
  "data/coleta/can-1/rsssf/can2023.html", "media", "coleta-concacaf")
a("CAN1-006", "can-1", "D artilheiros", "1983-2026", "—",
  "Nenhuma edição com artilheiro (as páginas não têm autores).",
  "A Wikipédia en de cada temporada da CPL (2019-2026) e o canpl.ca têm a artilharia. | SUGESTÃO: importar só o artilheiro da CPL (lista), com a fonte; fonte: https://en.wikipedia.org/wiki/2019_Canadian_Premier_League_season ; mexer em: coleta/can-1/importar.py (artilheiros)",
  "data/coleta/can-1/pacote/artilheiros.csv", "baixa", "coleta-concacaf")
a("CAN1-007", "can-1", "C datas (ogol) e playoffs sem data", "2025; 2026", "Vancouver FC; HFX Wanderers; Inter Toronto; Forge FC",
  "2026 (fase regular do ogol): 4 jogos com 2 dias de diferença para o transfermarkt (Vancouver FC x HFX 05/04 x 03/04; Vancouver FC x Forge 13/04 x 11/04; Inter Toronto x Atlético Ottawa 02/05 x 30/04; Forge x Vancouver FC 08/08 x 06/08). Playoffs de 2025 sem data.",
  "Transfermarkt CPL 2026 (saison_id 2025): 112 de 112 placares iguais; 69 datas iguais, 39 com 1 dia (fuso), 4 com 2 dias. | SUGESTÃO: conferir as 4 no canpl.ca e pôr as datas dos playoffs de 2025 (títulos da RSSSF can2025); mexer em: coleta/can-1/explicacoes.py",
  "https://www.transfermarkt.us/canadian-premier-league/gesamtspielplan/wettbewerb/CDN1/saison_id/2025", "baixa", "coleta-concacaf")
a("CAN1-008", "can-1", "A campeões e vices; avisos", "1983-2026 (15)", "—",
  "15 de 15 campeões e vices iguais. Avisos do painel: 1987 e 2019/2020 = ERRO DO PACOTE (CAN1-001, CAN1-002); 1988 = ERRO DO PACOTE (CAN1-003). Escudos já em CL4-035.",
  "RSSSF canchamp e Wikipédia en (CPSL 1983, temporadas do CSL, 'CPL results by year': 2025 Atlético Ottawa x Cavalry; 2026 Cavalry x Atlético Ottawa).",
  "https://en.wikipedia.org/wiki/Canadian_Premier_League#CPL_results_by_year ; data/coleta/can-1/rsssf/canchamp.html", "baixa", "coleta-concacaf", "nao-e-erro")

with open(f"{S}/achados_CCA.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(A)
sys.stdout.reconfigure(encoding="utf-8")
print(len(A))
for k, v in sorted(Counter((r[1], r[10], r[8]) for r in A).items()):
    print(k, v)
