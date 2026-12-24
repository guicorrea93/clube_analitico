"""Revisão GRN1 (24/12/2026, revisor cc): grava os achados da 1ª revisão da grn-1 em <SCRATCH>/RC6/achados_GRN1.csv
(cabeçalho do docs/revisao/achados.csv). Uso (raiz): python -I revisao/GRN1/cc_gera_csv.py <SCRATCH>"""
import csv, sys

CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tablesg/'
A = [
    ('B rebaixados (faltam)', '1999; 2000; 2002; 2006; 2007; 2012; 2023/24',
     'Hurricanes FC; Hard Rock FC; Paradise FC; Eagles Super Strikers; Morne Jaloux; Chantimelle FC; Happy Hill SC',
     'faltam 8 rebaixados (o pacote só marca o "Relegated" da linha da tabela ou do NB com o nome): 1999 Hurricanes (8º); 2000 Paradise (8º) e Hard Rock (7º, perdeu a repescagem); '
     '2002 Eagles Super Strikers (a classificação só tem o campeão); 2006 Morne Jaloux (9º); 2007 Hard Rock (9º); 2012 Chantimelle (8º); 2023/24 Happy Hill (excluído). '
     'Nenhum deles joga a 1ª divisão no ano seguinte do pacote (revisao/GRN1/sobe_desce.py)',
     'grenada99 l.97 "Paradise lt Hurricane [apparently Hurricane were relegated and Paradise promoted nevertheless]"; grenada00 l.56 "Promotion/Relegation Playoff 2000: '
     'Eagles bt Hard Rock" e grenada01 l.30 "Second Level ... 3.Paradise"; grenada02 l.38 "Relegated: Eagles Super Strikers FC"; grenada06 l.152 "Relegation Playoff: Morne '
     'Jaloux (lost to South Stars)"; grenada07 l.190 "Hard Rock lost their promotion/relegation playoff against Ball Dogs" (e grenada08 l.185, Hard Rock campeão da 2ª); '
     'grenada2012 l.207 "Chantimelle lost a 2-legged promotion/relegation playoff to Five Stars"; grenada2023 l.31 "Happy Hill and Sunsetters both excluded or withdrew" e '
     'grenada2024 l.247 "8.Happy Hill SC ... [R]" na 2ª divisão (o Sunsetters some: sem prova, fica sem a marca) | SUGESTÃO: marcar os 8 como rebaixado; 2002: pôr a linha '
     'do Eagles (sem números) na classificação, como o ATG1-010; fonte: ' + R + 'grenada99.html, grenada00.html, grenada02.html, grenada06.html, grenada07.html, '
     'grenada2012.html, grenada2024.html; mexer em: coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano/_perdedor_playoff: "lost (their) ... playoff '
     'against/to X", "Relegation Playoff: X (lost to Y)", "A bt B" na seção "Promotion/Relegation Playoff", "apparently X were relegated") ou, na liga, um REBAIXADOS_EXTRA '
     'em coleta/grn-1/explicacoes.py aplicado no importar.py',
     R + 'grenada99.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('B rebaixados (a mais)', '2021/22', 'SAB Spartans',
     'SAB Spartans (8º) marcado como rebaixado; ele joga a 2023/24 do pacote (8º, 16 jogos)',
     'a marca vem da "Original Final Table" (grenada2021 l.219 "9.SAB Spartans SC ... Relegated"), que a coleta tirou da conferência (TABELAS_FORA). Na "Final Table" que vale '
     '(l.234) o SAB Spartans é 8º, sem marca; caem o Chantimelle (10º) e o Eagles (repescagem, l.254 "Eagles Super Strikers relegated") | SUGESTÃO: tirar a marca do SAB '
     'Spartans em 2021/22; fonte: ' + R + 'grenada2021.html; mexer em: coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano não deve ler as tabelas de '
     'TABELAS_FORA) ou NAO_REBAIXADOS em coleta/grn-1/explicacoes.py',
     R + 'grenada2021.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('C datas (ano errado)', '2021/22', '40 jogos',
     '40 jogos das rodadas 2, 3, 4, 5, 6, 8, 10 e 11 com data em 2022 (ex.: rodada 2 em 15/05/2022, rodada 11 em 07/08/2022), uma semana depois da rodada 1 de 08/05/2021 '
     'só que um ano depois; as rodadas 7, 9 e 12 estão em 2021',
     'grenada2021 l.51 "Round 2 [May 15]" ... l.137 "Round 11 [Aug 7]": a data está na linha do título, sem o ano; o CONSERTA_TEXTO só pôs o ano nas datas em linha própria '
     '("[May 8]", "[Jul 10]"...). O ogol (cache da coleta, data/cache/ogol-grn-1) tem os 40 jogos em 2021 com os mesmos placares, ex.: 15/05/2021 Paradise 6-0 Eagles '
     'Super Strikers, 07/08/2021 St. John\'s 5-0 Mount Rich | SUGESTÃO: ano 2021 nos 40 jogos (lista em revisao/GRN1/cc_ogol_10dias, saída no SCRATCH); fonte: '
     'https://www.ogol.com.br/jogo/2021-05-15-asoms-paradise-eagles-super-strikers/9943260 e https://www.ogol.com.br/jogo/2021-08-07-st-johns-mount-rich/9943308; '
     'mexer em: CONSERTA_TEXTO em coleta/grn-1/explicacoes.py (os 8 títulos "Round N [Mmm d]" com ", 2021") ou, no comum, o ano da data do título da rodada '
     '(coleta/comum-concacaf/rsssf_concacaf.py)',
     R + 'grenada2021.html', 'media', 'coleta-concacaf', 'aberto'),
    ('C jogos (empates "drw")', '1999; 2003; 2005', '6 jogos',
     'os empates sem placar ("drw") ficam fora do pacote: 1999 Demerara (GBSS) x Hurricane e Police x Happy Hill; 2003 Carenage x QPR, QPR x Springs e QPR x GBSS; 2005 '
     'St. John\'s x Hurricane (este com a explicação). Só o de 2005 está explicado',
     'grenada99 l.30 e l.33; grenada03 l.75, l.82 e l.94; grenada05 l.163 (revisao/GRN1/cc_linhas.py). Em atg-1 e vin-1 o "drw" já entra como "emp" (ATG1-006, VIN1-008); '
     'o recado de 23/12 diz que nas outras ligas ainda fica fora | SUGESTÃO: entrar os 6 como "emp" sem placar, com "empate sem placar conhecido (a página diz só drw)"; '
     'fonte: ' + R + 'grenada99.html e grenada03.html; mexer em: coleta/grn-1/ler_rsssf.py e importar.py (como coleta/atg-1), ou de uma vez no comum',
     R + 'grenada03.html', 'media', 'coleta-concacaf', 'aberto'),
    ('B classificação (D-02)', '2016', 'Hard Rock FC; St. John\'s Sports',
     'a classificação é só a fase regular (Hard Rock 18 J 12-3-3, St. John\'s 18 J 9-6-3); a semifinal (St. John\'s 0-3 Hard Rock e Hard Rock 1-0 St. John\'s) fica fora '
     'dos números, e a ordem não leva em conta a fase alcançada (o Hard Rock passou à final, que não houve)',
     'grenada2016 l.233-243 (semifinais; Paradise x Mount Rich n/p). D-02 A: "números = soma de todos os jogos da edição" e eliminados por fase alcançada | SUGESTÃO: Hard '
     'Rock 20 J 14-3-3 47-19, St. John\'s 20 J 9-6-5 40-33; a ordem do topo depende da GRN1-D1 (sem título: Hard Rock 1º pela fase alcançada, ou Paradise 1º pela fase '
     'regular, com nota); fonte: ' + R + 'grenada2016.html; mexer em: coleta/grn-1/importar.py (classificação da 2016 calculada pela D-02, não a tabela da 1ª fase)',
     R + 'grenada2016.html', 'media', 'coleta-concacaf', 'aberto'),
    ('A título 2016 (decisão)', '2016', 'Hard Rock FC',
     'sem campeão nem vice ("not finished", D-31)',
     'a Wikipédia en da temporada diz "By default, Hard Rock won the league title after beating St. John\'s Sports 4-0 on aggregate in their semifinal series. St. John\'s was '
     'the default runner-up" (infobox: champions Hard Rock), e a página do Hard Rock dá 4 títulos (2011, 2012, 2013, 2016); a lista da mesma Wikipédia e a RSSSF dizem '
     '"not finished" / "it is not clear whether Hard Rock were awarded the title" (grenada2016 l.240-243); nenhuma fonte local achada (GFA sem histórico) | SUGESTÃO: '
     'GRN1-D1 (rec.: como está, sem título, com a frase da en na observação); fonte: https://en.wikipedia.org/wiki/2016_GFA_Premier_Division; mexer em: '
     'coleta/grn-1/edicoes.py (observação)',
     'https://en.wikipedia.org/wiki/2016_GFA_Premier_Division', 'alta', 'coleta-concacaf', 'aberto'),
    ('D artilheiros', '2005', 'Nigel Bishop (GBSS)',
     'o pacote não tem artilheiros (artilheiros.csv vazio)',
     'duas fontes que se conferem (D-75): grenada05 l.220-221 "Topscorers: 15 Nigel Bishop (GBSS)" e a Wikipédia en GFA Premier League, "Top goalscorers": 2005 Nigel Bishop, '
     'GBSS, 15. Os de 2018/19 (Keno Alexander e Jose McIntosh Jr, 14), 2021/22 (Rickell Charles, 16) e 2023/24 (Jamil Rocastle, 16) só a en dá | SUGESTÃO: artilheiro de '
     '2005 Nigel Bishop (GBSS) 15; fonte: ' + R + 'grenada05.html e https://en.wikipedia.org/wiki/GFA_Premier_League; mexer em: coleta/grn-1/importar.py (artilheiros)',
     R + 'grenada05.html', 'media', 'coleta-concacaf', 'aberto'),
    ('E homônimo no banco', '1986', 'Honved',
     '"Honved" (GRN), o vice de 1986, com o nome sem o país',
     'o banco tem "Honvéd" (HUN, hun-1); a chave sem acento é a mesma ("honved", D-35) e o painel junta clubes pelo nome. O FC Honved de Granada segue ativo (GFA Premier '
     'League, "Current teams") | SUGESTÃO: "Honved (Granada)"; fonte: db/futebol.db (clube Honvéd, HUN) e https://en.wikipedia.org/wiki/GFA_Premier_League; mexer em: '
     'coleta/grn-1/clubes_grn.py (homônimos com o país)',
     'db/futebol.db', 'media', 'coleta-concacaf', 'aberto'),
    ('E homônimo noutro pacote', '1999 a 2025', 'Hard Rock FC',
     '"Hard Rock FC" (GRN, 3 títulos)',
     'o pacote do zim-1 tem "Hardrock FC" (ZIM): a chave sem espaço e caixa é a mesma ("hardrockfc"); nenhum dos dois está no banco ainda, mas vão se juntar na tela quando '
     'os dois entrarem | SUGESTÃO: "Hard Rock FC (Granada)" (ou o país no do zim-1, combinando com a coleta África); fonte: data/coleta/zim-1/pacote/clubes.csv; mexer em: '
     'coleta/grn-1/clubes_grn.py',
     'data/coleta/zim-1/pacote/clubes.csv', 'baixa', 'coleta-concacaf', 'aberto'),
    ('B classificação (abandonada)', '2019/20', '6 clubes',
     'classificação com 2 clubes (Paradise e SAB Spartans), calculada do único jogo',
     'grenada2020 l.19-28 "Table at abandonment" com os 8 clubes (Paradise 1 J 3 pts, SAB Spartans 1 J 0, os outros 6 com 0 J), como a classificação da dma-1 2021 e da '
     'atg-1 2019/20 | SUGESTÃO: a classificação é a tabela da parada, com os 8; fonte: ' + R + 'grenada2020.html; mexer em: coleta/grn-1/importar.py (tabela publicada da '
     '2019/20) ou TABELAS_FORA',
     R + 'grenada2020.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A edição (anos)', '2010', '3 jogos',
     'ano_fim 2010, mas 3 jogos são de 22 e 23/01/2011 (Fontenoy x GBSS, Hard Rock 4-0 Eagles, QPR 0-3 Paradise): a varredura acusa "data fora dos anos da edição"',
     'grenada2010 l.180 "[Jan 22]", antes do abandono | SUGESTÃO: ano_fim 2011 (o rótulo fica "2010", como a lista); fonte: ' + R + 'grenada2010.html; mexer em: '
     'coleta/grn-1/edicoes.py',
     R + 'grenada2010.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('C jogos (resultado conhecido)', '1995', 'Queens Park Rangers; Eagles Super Strikers',
     '1995 sem jogos (só o campeão)',
     'grenada95 l.10-13 "Known result [just before Oct 18]: Queens Park Rangers 1-0 Eagles Super Strikers; NB: both teams had been unbeaten prior to this match" (a dma-1 '
     'põe esses jogos soltos) | SUGESTÃO: entrar o jogo, sem data, com a nota "pouco antes de 18/10/1995"; fonte: ' + R + 'grenada95.html; mexer em: coleta/grn-1/ler_rsssf.py '
     'ou EXTRAS no importar.py',
     R + 'grenada95.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A campeões (2ª fonte)', 'todas', '',
     '30 títulos e 5 edições sem campeão',
     'os 30 campeões são os da lista (grenadachamp). Contra a Wikipédia en (lista "Previous winners"): 24 de 27 iguais nos anos que ela tem (não tem 1962, 1975/76 e 1982). '
     'As 3 diferenças estão certas no pacote: 1996 en "Barba Super Stars" = o campeão da liga regional de Carriacou de 1996 (grenada97 l.28 "Barba Super Stars were last '
     'season\'s champions", na seção "Carriacou Regional League"); 2010 en "Paradise" (grenada2010 l.214 "no champions were declared but prize money was distributed"); '
     '2019/20 en "Hurricanes" = a GFA Club Championship, fora pelo escopo A. 2016 en "not finished" igual (ver GRN1-D1). "2025" (en "2025-26") foi jogada de maio a '
     'dezembro de 2025. Sem vice nas 5 sem campeão (D-31). Vices: 2011-2015, 2017/18 e 2018/19 iguais ao 2º das tabelas da en e às páginas dos clubes (Paradise '
     'runners-up 2011, 2012, 2013, 2015, 2017)', 'https://en.wikipedia.org/wiki/GFA_Premier_League', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('B classificação (Wikipédia en)', '2014; 2015; 2016; 2017/18; 2018/19', '',
     'classificações dessas 5 edições',
     '51 de 51 linhas iguais (V-E-D e gols) às tabelas das páginas de temporada da Wikipédia en (a de 2018/19 vem do Soccerway); rebaixados de 2014 a 2018/19 iguais aos da '
     'en (2015 Fontenoy ficou pela repescagem; 2016 Fontenoy caiu na repescagem) (revisao/GRN1/cc_wiki_tabelas.py)',
     'https://en.wikipedia.org/wiki/2015_GFA_Premier_Division', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos (ogol e Wikipédia)', '2008 a 2021/22', '',
     'placares de 2008, 2011 a 2018/19 e 2021/22',
     'ogol (cache da coleta, só usado para escudos): 768 de 773 jogos casados com o mesmo placar (data ±1 dia). As 5 diferenças: 3 de 2017/18 abandonados/anulados, '
     'explicados; 2011 Chantimelle 6-0 South Stars (ogol 2-1) e 2013 Hurricanes 3-0 Eagles (ogol 2-0), em que a tabela da RSSSF fecha com o pacote. Grade de resultados da '
     'en 2018/19 (Soccerway): 72 de 74 iguais; as 2 diferenças são os "awd" (placar de campo na en). Mandos: o ogol repete os mesmos pares que a RSSSF (2016 Boca x '
     'Chantimelle e Hard Rock x Gouyave duas vezes em casa) (revisao/GRN1/cc_ogol.py, cc_wiki_jogos.py)',
     'https://www.ogol.com.br/jogo/2011-09-18-chantimelle-south-stars/2131882', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('C efeitos de 56be6d25', '2005', '5 jogos',
     'a rodada 17 de 2005 ficou sem data, com "data entre 29/10/2005 e 30/10/2005 (a página dá só o intervalo)"',
     'grenada05 l.186 "Round 17 [Oct 29,30]": certo pela regra do intervalo (decisão de 23/12). Foi a única mudança do commit na grn-1 (jogos, edições e classificação iguais '
     'ao cce1f03a; nenhum rebaixado mudou) (revisao/GRN1/cc_regressao.py)', R + 'grenada05.html', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos (derrota para os dois)', '2018/19', 'Eagles Super Strikers; Happy Hill SC',
     'awd 0-0 sem vencedor; a classificação é a tabela da página',
     'grenada2019: "declared void; awarded as a 0-0 loss to both clubs"; certo, como a cay-1 2018/19 (decisão do escopo). Os "bt"/"lt" (2000, 2003, 2005) vão como "wo" com '
     '"vitória do X sem placar conhecido" na observação (os 6)', R + 'grenada2019.html', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
]
with open(sys.argv[1] + '/RC6/achados_GRN1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, pa, fo, url, g, q, s) in enumerate(A, 1):
        w.writerow([f'GRN1-{i:03d}', 'grn-1', item, ed, cl, pa, fo, url, g, q, s])
print(len(A), 'achados')
