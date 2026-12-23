"""Revisão VAN2 (23/12/2026): grava os achados da van-2 em <SCRATCH>/RC6/achados_VAN2.csv.
Uso (raiz): python -I revisao/VAN2/gera_csv.py <pasta RC6 do scratchpad>"""
import csv, sys
S = sys.argv[1]
R = 'https://www.rsssf.org/tablesv/'
H = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao']
L = [
    ['VAN2-001', 'van-2', 'B rebaixados', '2012/13', 'Seveners United',
     'pacote: Seveners United 7º de 2012/13 (14 3-2-9 14-32 11) sem marca de rebaixado; sai da liga em 2013/14 (entra o Yatel); o Ifira Black Bird, 8º, fica',
     'RSSSF vanuatu2013 (linhas 22-32): a tabela final de 2012/13 não escreve "Relegated" nem traz nota; RSSSF vanuatu2014 (linhas 333-441): o Seveners United joga a "PVFA Lik - Fes Divisen 2013/14" (a 2ª de Port Vila) e lidera a tabela de 09/03 (13 jogos, 29 pontos). Ele caiu, mas a página não diz como (talvez na repescagem, como em 2009/10) | SUGESTÃO: decisão VAN2-D1; se A, marcar "rebaixado" com a observação "jogou a 2ª divisão de Port Vila em 2013/14 (RSSSF vanuatu2014); a página de 2012/13 não diz como caiu"; fonte: ' + R + 'vanuatu2013.html e ' + R + 'vanuatu2014.html ; mexer em: coleta/van-2/explicacoes.py, dicionário REBAIXADOS ("2012/13": {"Seveners United": ...})',
     R + 'vanuatu2013.html ; ' + R + 'vanuatu2014.html', 'media', 'coleta-oceania', 'aberto'],
    ['VAN2-002', 'van-2', 'C jogos (edição sem jogos)', '2011/12', '56 jogos',
     'pacote: 2011/12 só com a tabela final da RSSSF, sem jogos ("a RSSSF só tem a tabela final")',
     'ogol, "Liga Vanuatu" (1748), edição 33111 ("TVL Premia Divisen 2011-2012"): os 56 jogos, de 29/09/2011 a 17/03/2012 (revisao/VAN2/ogol_33111.csv). A soma deles dá a tabela da RSSSF em 6 dos 8 clubes; Spirit 08 (19-20 x 18-20) e Teouma Academy (13-37 x 13-36) diferem em 1 gol, no mesmo jogo (Spirit 08 4-0 Teouma Academy, 26/11/2011, que pela tabela seria 3-0); pontos e V/E/D iguais nos 8 (revisao/VAN2/ogol_2011_12_tabela.txt). Nas outras 12 edições o ogol deu 841 de 845 placares iguais ao pacote (VAN2-008) | SUGESTÃO: importar os 56 jogos com fonte "ogol", como a D-139 (atg-1) e a D-78; o Spirit 08 x Teouma com a observação "o ogol dá 4-0; a tabela da RSSSF conta 3-0"; datas com a nota "data do ogol" (o ogol às vezes põe a data da rodada); fonte: https://www.ogol.com.br/edicao/tvl-premia-divisen-2011-2012/33111 ; mexer em: coleta/van-2/importar.py (leitura do ogol só para 2011/12, conferida com a tabela como o ler.py faz com a RSSSF)',
     'https://www.ogol.com.br/edicao/tvl-premia-divisen-2011-2012/33111', 'media', 'coleta-oceania', 'aberto'],
    ['VAN2-003', 'van-2', 'B classificação (ordem)', '2022/23', 'Erakor Golden Star; Mauriki',
     'pacote: 7º Erakor Golden Star 22 7-5-10 30-31 26 pontos; 8º Mauriki 22 8-3-11 32-30 27 pontos (a varredura acusa "pontos fora de ordem")',
     'RSSSF vanuatu2023 (linhas 203-204): a página põe o Erakor (26) à frente do Mauriki (27), sem nota de punição; os jogos do pacote fecham com a tabela (Erakor 26, Mauriki 27). É erro de ordem da página, não de pontos | SUGESTÃO: 7º Mauriki e 8º Erakor Golden Star, com a observação "a RSSSF lista o Erakor (26 pontos) à frente do Mauriki (27)"; ou manter a ordem da página com essa observação; fonte: ' + R + 'vanuatu2023.html ; mexer em: coleta/van-2/ler.py (a ordem da tabela publicada só vale quando os pontos estão em ordem) ou coleta/van-2/explicacoes.py',
     R + 'vanuatu2023.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['VAN2-004', 'van-2', 'C W.O. (bt/lt)', '2009/10; 2018/19', 'Spirit 08 x Tupuji Imere; Amicale x Tupuji Imere; Westtan Broncos x Seveners United (2009/10); Tupuji Imere x ABM Galaxy (09/02/2019)',
     'pacote: 4 jogos "A bt B"/"A lt B" (vitória sem placar conhecido) gravados com resultado_especial "wo" (a tela mostra W.O.)',
     'RSSSF vanuatu09 e vanuatu2019 (linha 171, "Tupuji Imere lt Galaxy", e a nota "[*] missing goals of match round 14"): jogos disputados, placar desconhecido; o ogol dá o de 2018/19 como Tupuji Imere 0-1 ABM Galaxy em 30/03/2019 (https://www.ogol.com.br/jogo/2019-03-30-tupuji-imere-abm-galaxy/6893651). É o CIV1-014/LCA1-007 | SUGESTÃO: o código de "vitória sem placar conhecido" do conserto do CIV1-014 (não "wo"); em 2018/19, o 0-1 do ogol pode entrar com a nota "placar do ogol; a RSSSF não tem os gols"; fonte: ' + R + 'vanuatu2019.html ; mexer em: coleta/van-2/importar.py (linhas 76-80, esp = "wo") e coleta/van-2/ler.py (linha 88)',
     R + 'vanuatu09.html ; ' + R + 'vanuatu2019.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['VAN2-005', 'van-2', 'E identidade (Siaraga)', '2016 a 2020/21', 'Siaraga Port Vila',
     'pacote: "Siaraga Port Vila" (liga de Port Vila) é clube à parte do "Siaraga" de Luganville da van-1',
     'Dois clubes na mesma temporada: RSSSF vanuatu2021, o Siaraga FC é 10º da Premia Divisen de Port Vila 2020/21 (linha 127, 18 jogos, rebaixado) e 5º da Luganville Premier League 2020/21 (linha 643, 8 jogos); vanuatu2013: o Siaraga FC joga o Port Vila Shield 2013, grupo D (linha 216), e é o entrante da LFA no nacional de 2013 (linha 239); vanuatu06: "Relegated: North Efate United, Siaraga" em Port Vila e "Siaraga FC (Luganville FA)" no nacional. O ogol junta os dois numa equipe só (id 98035, "Sia Raga Football Club", Port Vila, fundado em 1980) | está certo; aviso ao banco-painel: o escudo do ogol 98035 é de uma equipe só e não deve ir para os dois sem conferir',
     R + 'vanuatu2021.html ; ' + R + 'vanuatu2013.html ; https://www.ogol.com.br/equipe/-/98035', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['VAN2-006', 'van-2', 'A campeões e vices', '2009/10 a 2025/26', '17 edições',
     'pacote: campeões e vices da lista e das tabelas da RSSSF',
     'Wikipédia en ("Port Vila Football League", lista de campeões, que cita a RSSSF e o Soccerway): 16 de 16 campeões e 16 de 16 vices iguais (2009/10 a 2024/25; 2025/26 não está). ogol (lista de edições da "Liga Vanuatu" 1748): 10 vencedores dados, 9 iguais; em 2019/20 o ogol dá o ABM Galaxy, que ganhou o Top-4 (fase à parte), e a RSSSF e a Wikipédia dão o Ifira Black Bird; 2017 e 2020/21 sem vencedor no ogol. A lista "trocada" da Wikipédia é a de antes de 2009 (Tafea em todos os anos de 1994 a 2008/09), fora do escopo | está certo',
     'https://en.wikipedia.org/wiki/Port_Vila_Football_League ; https://www.ogol.com.br/competicao/liga-vanuatu/1748/edicoes', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['VAN2-007', 'van-2', 'B rebaixados (reforma de 2024)', '2024', 'Erakor Golden Star, Pango Green Bird, Tafea, Seveners United, Yatel, Penama',
     'pacote: 7º a 11º "rebaixado" (foram para a Premier League, o novo 2º nível de Port Vila) e o Penama, 12º, rebaixado',
     'RSSSF vanuatu2024 (linhas 118-129): "for the 2024/25 season, the top-6 will enter the new Super League while the remaining clubs (apart from Penama) enter the second level Premier League"; Penama "Relegated". A Super League 2024/25 tem só os 6 primeiros; o Yatel volta em 2025/26 como campeão da Premier League ("Promoted", vanuatu2025 linha 207) | está certo',
     R + 'vanuatu2024.html ; ' + R + 'vanuatu2025.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['VAN2-008', 'van-2', 'C placares e datas (ogol)', '2010/11 a 2022/23', '845 jogos',
     'pacote: jogos da RSSSF',
     'ogol (13 edições da "Liga Vanuatu" 1748, revisao/VAN2/comparar_ogol.txt): 845 jogos casados, 841 placares iguais. Os 4 restantes: o bt de 2018/19 (VAN2-004); Amicale 4-2 Shepherds United (24/06/2016), que o ogol dá 4-1 em 23/06 (a tabela da RSSSF fecha com o 4-2: fica); e 2 de 2014/15 em que o ogol duplica o jogo ("Shepherds 10-0 Amicale" sem data). Datas: 544 iguais, 240 com 1 dia, 61 diferentes (o ogol usa a data da rodada ou erra o ano: 2018-01-18 por 2019-01-18, 2022-03-29 por 2023-03-29). As temporadas de dois anos civis (2019/20, 2021/22, 2022/23) estão com o ano certo, rodada a rodada. 2017/18: o ogol também dá o Erakor x Shepherds (6ª rodada) 0-3, que deu o título ao Tupuji Imere no saldo (+11 x +10) | está certo',
     'https://www.ogol.com.br/edicao/tvl-premier-league-2018/130190', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['VAN2-009', 'van-2', 'A coerência com a van-1', '2009/10 a 2025/26', 'clubes nas duas no mesmo ano',
     'pacote: os mesmos clubes estão na van-2 e na van-1 no mesmo ano (ex.: Amicale, Spirit 08, Tafea, Teouma Academy e Tupuji Imere em 2009/10 e no nacional de 2010)',
     'Não é time B nem erro: a van-1 é o torneio nacional dos classificados das ligas regionais, e a van-2 é a liga de Port Vila que classifica (escopo aprovado em 23/12). Os classificados conferem: 2009/10 a 2011/12 os 5 primeiros, 2012/13 os 3, 2013/14 e 2014/15 os 4 são exatamente os clubes de Port Vila da van-1 do ano seguinte (revisao/TGA2/coerencia_van-2.txt). Nomes e cidades iguais aos da van-1 nos 10 clubes em comum | está certo; o painel não deve ler a presença nas duas como acesso/rebaixamento',
     R + 'vanuatu09.html', 'baixa', 'banco-painel', 'nao-e-erro'],
]
with open(f'{S}/achados_VAN2.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(H); w.writerows(L)
print(len(L), 'achados')
