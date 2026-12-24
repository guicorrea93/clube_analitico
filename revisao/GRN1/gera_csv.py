"""Revisão GRN1 (24/12/2026): grava os achados do 2º revisor da grn-1 (ids GRN1-101 em diante, para não colidir com os do revisor "cc") em SCRATCH/RC6/achados_GRN1_rev2.csv (cabeçalho de
docs/revisao/achados.csv). Uso (raiz): python -I revisao/GRN1/gera_csv.py <arquivo de saída>"""
import csv, sys

R = 'https://www.rsssf.org/tablesg/'
OG = 'cache da coleta data/cache/ogol-grn-1/ (https://www.ogol.com.br/edicao/-/<id>)'
SW = 'https://ca.soccerway.com/grenada/premier-division-<temporada>/results/ (cache data/cache/revisao/GRN1/sw_*_results.html)'
WEN = 'https://en.wikipedia.org/wiki/GFA_Premier_League'
A = []


def ach(item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------------------------------------------------------- altos
ach('B rebaixados (repescagem perdida)', '2006; 2007; 2012', 'Morne Jaloux; Hard Rock FC; Chantimelle FC',
    'Pacote (commit 56be6d25): 2006 só o Springs rebaixado (Morne Jaloux 9º sem marca); 2007 só o Police (Hard Rock FC 9º sem marca); '
    '2012 Police e Boca Juniors (Chantimelle FC 8º sem marca). Os três somem da 1ª divisão no ano seguinte (revisao/GRN1/rebaixados.txt).',
    'grenada06: "Relegation Playoff: Morne Jaloux (lost to South Stars)" e "NB: South Stars won promotion playoff against Morne Jaloux"; '
    'grenada07: "NB: Hard Rock lost their promotion/relegation playoff against Ball Dogs" (e "Ball Dogs won their promotion/relegation playoff '
    'against Hard Rock"); grenada2012: "NB: Chantimelle lost a 2-legged promotion/relegation playoff to Five Stars in June 2013". '
    'Os três perderam a repescagem e caíram; a frase não tem a palavra "relegated" e a página não traz o placar da repescagem, então '
    'nem _nomes_rebaixados nem _perdedor_playoff pegam. | SUGESTÃO: marcar rebaixado Morne Jaloux 2006, Hard Rock FC 2007 e '
    'Chantimelle FC 2012; fonte: ' + R + 'grenada06.html, grenada07.html, grenada2012.html; mexer em: '
    'coleta/comum-concacaf/classificacao_comum.py (_nomes_rebaixados: frases "X lost (their|a ...) (promotion/)?relegation playoff '
    '(against|to) Y" e "Relegation Playoff: X (lost to Y)" = X caiu, sem exigir "relegated"; vale para todas as ligas) ou, só aqui, '
    'REBAIXADOS_OUTRAS_FONTES em coleta/grn-1/explicacoes.py (hoje vazio).',
    R + 'grenada06.html ; ' + R + 'grenada07.html ; ' + R + 'grenada2012.html', 'alta', 'coleta-concacaf')
ach('B rebaixados (frases que o leitor não lê)', '1999; 2000; 2002', 'Hurricanes FC; Hard Rock FC; Paradise FC; Eagles Super Strikers',
    'Pacote: 1999 rebaixados Happy Hill, Eagles e Police (o Hurricanes FC, 7º, sem marca, não está em 2000); 2000 nenhum rebaixado (Hard Rock '
    'FC e Paradise FC não estão em 2001); 2002 classificação só com o campeão: os 9 outros clubes jogaram e não estão nela, e o rebaixado da '
    'página fica de fora.',
    'grenada99: "Promotion/Relegation Playoff / Andall Paradise lt Capital Bank Hurricane [apparently Hurricane were relegated and Paradise '
    'promoted nevertheless]" (a tabela de 2000 tem 8 clubes, sem o Hurricane); grenada00: "Promotion/Relegation Playoff 2000 / Dano Eagles '
    'Super Strikers bt Hard Rock" (Hard Rock perdeu; o Paradise, 8º e último, aparece na 2ª divisão em grenada01: "3.Paradise"); '
    'grenada02: "Relegated: Eagles Super Strikers FC". | SUGESTÃO: rebaixado Hurricanes FC 1999 e Hard Rock FC 2000 (Paradise FC 2000 com '
    'observação "provável: está na 2ª divisão em 2001", sem marca, se não houver outra prova); 2002: pôr os 10 clubes que jogaram na '
    'classificação, sem números e sem posição, e o Eagles rebaixado; fonte: ' + R + 'grenada99.html, grenada00.html, grenada01.html, '
    'grenada02.html; mexer em: coleta/grn-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES aceita um clube por edição: virar lista) e '
    'coleta/grn-1/importar.py (2002); no comum, _REL_FRASE não aceita nome depois de palavra minúscula ("apparently Hurricane were '
    'relegated") e _perdedor_playoff não lê "bt/lt".',
    R + 'grenada99.html ; ' + R + 'grenada00.html ; ' + R + 'grenada01.html ; ' + R + 'grenada02.html', 'alta', 'coleta-concacaf')
ach('B rebaixados (tabela fora da edição)', '2021/22', 'SAB Spartans',
    'Pacote: 2021/22 com 3 rebaixados, SAB Spartans (8º), Eagles Super Strikers e Chantimelle FC. O SAB Spartans joga a 2023/24.',
    'grenada2021, "Final Table" (a que vale, depois da punição ao Chantimelle): "8.SAB Spartans SC 18 3 3 12 20-40 12" sem marca, '
    '"9.Eagles Super Strikers ... Relegation Playoff", "10.Chantimelle ... Relegated" e "NB: Happy Hill promoted, Eagles Super Strikers '
    'relegated". O "Relegated" do SAB Spartans está só na "Original Final Table" (linha 219), que o próprio TABELAS_FORA tira da '
    'conferência; o rebaixados_do_ano lê todas as linhas do trecho e não olha o TABELAS_FORA. | SUGESTÃO: SAB Spartans 2021/22 sem '
    'rebaixamento (ficam Eagles e Chantimelle); fonte: ' + R + 'grenada2021.html; mexer em: coleta/comum-concacaf/classificacao_comum.py '
    '(rebaixados_do_ano: pular as linhas das tabelas que estão no TABELAS_FORA da liga) ou NAO_REBAIXADOS["2021/22"] em '
    'coleta/grn-1/explicacoes.py.',
    R + 'grenada2021.html', 'alta', 'coleta-concacaf')
# ---------------------------------------------------------------- médios
ach('C datas (ano errado)', '2021/22', 'vários (40 jogos)',
    'Pacote: as rodadas 2, 3, 4, 5, 6, 8, 10 e 11 de 2021/22 (40 jogos) estão em 2022 (ex.: 2021-22 Paradise FC 6-0 Eagles Super '
    'Strikers em 2022-05-15, rodada 2; a rodada 1 é de 08/05/2021 e a 13 de 26/02/2022).',
    'ogol (edição 183197): os 40 jogos são de 2021, todos exatamente 365 dias antes, com o mesmo placar (revisao/GRN1/comparar_ogol.txt). '
    'Na página a data dessas rodadas está na linha do título ("Round 2 [May 15]", "Round 8 [Jul 24]", "Round 10 [Jul 31]"...), sem o '
    'ano; o CONSERTA_TEXTO pôs 2021 só nas datas em linha própria ("[May 8]", "[Jul 10]"...). O recado de fim de coleta diz "as rodadas '
    '1 a 12 de 2021/22 em 2021". | SUGESTÃO: 2021 nas rodadas 2-6, 8, 10 e 11 (15/05, 22/05, 29/05, 12/06, 19/06, 24/07, 31/07 e '
    '07/08/2021); fonte: ' + R + 'grenada2021.html e o ogol; mexer em: coleta/grn-1/explicacoes.py (CONSERTA_TEXTO: as 8 linhas '
    '"Round N [Mon d]" de grenada2021, linhas 51, 58, 65, 72, 79, 97, 130 e 137 do html, +10 na numeração do CONSERTA_TEXTO; conferir '
    'com ver.py). No comum: a data na linha do título da rodada sem ano deve seguir a mesma regra de ano das datas em linha própria.',
    R + 'grenada2021.html ; ' + OG, 'media', 'coleta-concacaf')
ach('C datas (erro da página)', '2014', 'Happy Hill SC; Fontenoy United; Mount Rich SC; Queens Park Rangers',
    'Pacote: 2014-0048 Happy Hill SC 2-2 Fontenoy United e 2014-0049 Mount Rich SC 4-0 Queens Park Rangers em 2014-04-24 (rodada 10), '
    'antes do 1º jogo da temporada (31/05/2014).',
    'grenada2014 tem "[Apr 24]" entre "[Aug 23]" e "[Sep 10]" na rodada 10 (erro de digitação); o ogol (edição 74995) dá 2014-08-24 aos '
    'dois jogos, com o mesmo placar. | SUGESTÃO: 2014-08-24; fonte: ogol https://www.ogol.com.br/jogo/2014-08-24-happy-hill-fontenoy-united/4239864 '
    'e https://www.ogol.com.br/jogo/2014-08-24-mount-rich-qpr-grenada/4239865 ; mexer em: coleta/grn-1/explicacoes.py (CONSERTA_TEXTO '
    '("grenada2014", 141): "[Apr 24]" -> "[Aug 24]", linha 131 do html).',
    R + 'grenada2014.html ; ' + OG, 'media', 'coleta-concacaf')
ach('E clubes (homônimo de outro país)', '1986', 'Honved',
    'Pacote: "Honved" (GRN), vice de 1986. A chave do nome (sem acento, caixa e pontuação, D-35) é a mesma do "Honvéd" (HUN) do banco e '
    'da hun-1: no banco de teste (testar_carga) ficam dois clubes com a chave "honved" (10415 GRN e 4428 HUN) e o escudo e a cor do '
    'painel saem do mesmo arquivo.',
    'grenada86 ("2.Honved 16 9 5 2 22-11 23"); o Honved de Granada é outro clube (grenada83: Division One "Honved"; grenada2025: '
    '"2.Honved ... Promoted"; em 2026 o "FC Honved" está na Premier, Wikipédia en). A coleta pôs o país só em Boca Juniors, Police e '
    'Shamrock. | SUGESTÃO: "Honved (Granada)"; fonte: ' + R + 'grenada86.html ; ' + WEN + '; mexer em: coleta/grn-1/clubes_grn.py '
    '(CLUBES e REGRAS: "Honved" + _P; e a regra de ano 1980-1990 deve ir até 2100, porque o clube volta em 2026). Rodar '
    'revisao/GRN1/homonimos.py (chave sem acento contra o banco inteiro) em toda liga nova.',
    R + 'grenada86.html ; revisao/GRN1/homonimos.txt', 'media', 'coleta-concacaf')
ach('E clubes (homônimo entre pacotes)', 'todas (2007-2025)', 'Hard Rock FC',
    'Pacote: "Hard Rock FC" (GRN, Plains, 3 títulos). O pacote da zim-1 (9c72ac85, 23/12) tem "Hardrock FC" (ZIM, Kwekwe): a chave '
    '"hardrockfc" é a mesma; quando os dois forem carregados, o painel junta escudo e cor (D-35).',
    'São clubes diferentes (Granada e Zimbábue): ' + R + 'grenadachamp.html ("Hard Rock FC (Plains)"). | SUGESTÃO: o mais novo leva o país: '
    '"Hardrock FC (Zimbábue)" na zim-1 (coleta África), ou "Hard Rock FC (Granada)" aqui; e o teste de carga deve recusar chave repetida '
    'entre pacotes; fonte: data/coleta/zim-1/pacote/clubes.csv; mexer em: coleta/comum-concacaf/testar_carga.py / '
    'futebol/carregar_pacotes.py (conferir chave contra banco + pacotes) e coleta/zim-1 (clubes).',
    'revisao/GRN1/homonimos.txt ; data/coleta/zim-1/pacote/clubes.csv', 'media', 'banco-painel')
ach('C jogos fora ("drw")', '1999; 2003; 2005', "GBSS; Hurricanes FC; Police (Granada); Happy Hill SC; Carenage FC; Queens Park Rangers; Springs; St. John's Sports",
    'Pacote: os 6 empates sem placar ("drw") da 1ª divisão ficaram fora: 1999 Demerara (GBSS) x Hurricane e Police x Happy Hill; 2003 '
    'Carenage x QPR, QPR x Springs e QPR x GBSS; 2005 St Johns Sports x Hurricane (88 de 89 jogos; a tabela diverge).',
    'grenada99 linhas 28 e 31, grenada03 linhas 73, 80 e 92, grenada05 linha 161 ("St John’s Sports drw Hurricane [0-0?, 1-1?, 2-2?]"): '
    'empates sem placar conhecido. Mesmo defeito do ATG1-006 e do VIN1-008 (o revisor "cc" achou os 6, GRN1-004 dele). | SUGESTÃO: '
    'gravar como empate sem placar (resultado_especial próprio ou "wo" com observação "empate sem placar conhecido", como o bt/lt), '
    'para a conta fechar com a tabela; fonte: ' + R + 'grenada99.html, grenada03.html, grenada05.html; mexer em: '
    'coleta/comum-concacaf/rsssf_concacaf.py (_jogo: ler "drw") e coleta/grn-1/explicacoes.py (tirar a explicação de 2005).',
    R + 'grenada05.html ; ' + R + 'grenada03.html ; ' + R + 'grenada99.html', 'media', 'coleta-concacaf')
ach('C derrota para os dois gravada como 0-0', '2018/19', 'Eagles Super Strikers; Happy Hill SC',
    'Pacote: 2018-19-0014 Eagles Super Strikers 0-0 Happy Hill SC, awd, com gols 0 e 0: vira um empate de 0-0 nos totais e na lista de '
    'jogos do site (que mostra os jogos com placar). O placar original ("originally 5-4") foi para a observação do jogo seguinte '
    '(GRN1-111).',
    'grenada2019: "Eagles Super Strikers awd Happy Hill [declared void; awarded as a 0-0 loss to both clubs; originally 5-4]"; a tabela '
    'conta derrota para os dois. Na guf-1 a mesma coleta gravou "awarded loss to both" como awd SEM placar (COMECE-AQUI da coleta '
    'CONCACAF), e na cay-1 2018/19 (Tigers x North Side, "awarded a 0-3 loss against both") também está sem gols. | SUGESTÃO: awd sem gols, observação "derrota para os dois (declared void); jogado 5-4"; fonte: ' + R + 'grenada2019.html; '
    'mexer em: coleta/grn-1/explicacoes.py / importar.py (o caso 2018/19), como na guf-1.',
    R + 'grenada2019.html', 'media', 'coleta-concacaf')
# ---------------------------------------------------------------- baixos
ach('B classificação (excluídos)', '2023/24', 'Sunsetters; Happy Hill SC',
    'Pacote: 2023/24 9º Sunsetters (9 jogos) e 10º Happy Hill SC (9 jogos), sem observação. Saem da liga no ano seguinte sem marca.',
    'grenada2023: "-.Sunsetters 9 2 0 7 15-26 6 [P]" e "-.Happy Hill SC 9 0 0 9 7-51 0 [P]", sem posição; "NB: Happy Hill and Sunsetters '
    'both excluded or withdrew; all their results from the second half of the season were declared void". O Happy Hill joga a 2ª divisão '
    'em 2025 (grenada2025). | SUGESTÃO: observação "excluído ou desistiu no meio da temporada; resultados do 2º turno anulados; a página não '
    'dá posição" nas duas linhas (rebaixado só se a coleta tiver regra para excluídos); fonte: ' + R + 'grenada2023.html; mexer em: '
    'coleta/grn-1/importar.py (nota da linha, classificacao_comum.nota_classificacao).',
    R + 'grenada2023.html', 'baixa', 'coleta-concacaf')
ach('C nota de várias linhas no jogo errado', '2005; 2016; 2018/19; 2023/24', 'vários',
    'Pacote: 2005-0047 QPR x Ball Dogs "abandoned in 67\'; result" e 2005-0048 Hurricanes x Springs "apparently stood]"; 2016-0048 '
    'Fontenoy x Chantimelle sem o fim e 2016-0049 Gouyave x QPR "due to incident]"; 2018-19-0014 sem "clubs; originally 5-4]", que foi '
    'para 2018-19-0015 St. John\'s x Paradise; 2018-19-0029 "abandoned at half-time due to" e 2018-19-0030 Mount Rich x Camerhogne "bad '
    'weather; result stood]"; 2023-24-0062 Hard Rock x Camerhogne sem "result apparently stood]".',
    'Na página o fim da nota está à direita da linha do jogo seguinte (grenada05:123-124, grenada2016:140-141, grenada2019:60-61 e 89-90) '
    'ou depois de uma linha de data (grenada2023:162-163 "[Nov 5] ... result apparently stood]"). O conserto de 56be6d25 (nota recuada em '
    'linha própria) não cobre esse formato. Mesmo defeito do VIN1-010 e do GUY1-003. | SUGESTÃO: juntar o texto que fecha "]" na linha '
    'seguinte à nota aberta do jogo anterior; fonte: ' + R + 'grenada05.html, grenada2016.html, grenada2019.html, grenada2023.html; mexer '
    'em: coleta/comum-concacaf/rsssf_concacaf.py (leitura das notas entre colchetes).',
    R + 'grenada2019.html (linhas 60-61, 89-90)', 'baixa', 'coleta-concacaf')
ach('C datas com "?" que o ogol dá', '2012; 2013; 2016', 'Paradise FC; GBSS; Fontenoy United; Hurricanes FC; Queens Park Rangers; Hard Rock FC; Mount Rich SC',
    'Pacote sem data: 2012-0010 Paradise FC 4-0 GBSS; 2013-0041 Fontenoy United 3-5 Hurricanes FC; 2013-0042 Queens Park Rangers 1-6 '
    'Hard Rock FC; 2016-0010 Mount Rich SC 2-2 Paradise FC.',
    'A página dá "[Jul 4?]" (2012), "[Aug 3?]" (2013) e "[Aug 17?]" (2016). O ogol: 2012-06-17, 2013-08-04 (os dois) e 2016-08-17, com '
    'os mesmos placares. | SUGESTÃO: 2016-08-17 (página e ogol iguais) e 2013-08-04 (ogol; a página põe "?"); 2012 fica sem data (as fontes '
    'divergem); fonte: https://www.ogol.com.br/jogo/2016-08-17-mount-rich-asoms-paradise/5222744 , '
    'https://www.ogol.com.br/jogo/2013-08-04-fontenoy-united-carib-hurricane/3109297 , '
    'https://www.ogol.com.br/jogo/2013-08-04-qpr-grenada-hard-rock-fc/3109298 ; mexer em: coleta/grn-1/importar.py (datas do ogol quando a '
    'página põe "?") ou coleta/grn-1/explicacoes.py (CONSERTA_TEXTO).',
    OG, 'baixa', 'coleta-concacaf')
ach('B classificação (edição abandonada)', '2019/20', 'Paradise FC; SAB Spartans',
    'Pacote: classificação "calculada" com 2 clubes (os do único jogo).',
    'grenada2020 tem a "Table at abandonment" com os 8 clubes (Paradise 3 pontos, os outros 6 com 0 jogos, SAB Spartans 0). Em 2004 e 2010 a '
    'coleta usou a tabela da página. D-31: sem vice nem pódio (certo). | SUGESTÃO: a tabela da página (8 clubes), sem campeão; fonte: '
    + R + 'grenada2020.html; mexer em: coleta/grn-1/importar.py / edicoes.py (2019/20 com a tabela da página).',
    R + 'grenada2020.html', 'baixa', 'coleta-concacaf')
ach('C jogo conhecido fora (dado mínimo)', '1995', 'Queens Park Rangers; Eagles Super Strikers',
    'Pacote: 1995 só com o campeão; a observação diz "a RSSSF não tem os jogos desta temporada".',
    'grenada95: "Known result [just before Oct 18] Queens Park Rangers 1-0 Eagles Super Strikers" (os dois invictos antes do jogo). | '
    'SUGESTÃO: gravar o jogo, sem data (observação "pouco antes de 18/10/1995"), e corrigir a observação; fonte: ' + R + 'grenada95.html; '
    'mexer em: coleta/grn-1/edicoes.py (trecho de 1995) e importar.py.',
    R + 'grenada95.html', 'baixa', 'coleta-concacaf')
ach('E clubes / textos (fonte "wikipedia" e ficha)', '1962; 1997', 'Green Street; Seven Seas Rock City',
    'clubes.csv: "wikipedia:Green Street:1962" e "wikipedia:Seven Seas Rock City:1997". Ficha (seção 3): "campeão e vice, com a lista de '
    'campeões da Wikipédia", mas o WIKI de importar.py está vazio e a coleta não baixou a Wikipédia. outras_fontes.py: "Em Antígua e '
    'Barbuda não há 2ª fonte".',
    'Os dois nomes vêm da lista da RSSSF (grenadachamp.html). Mesmo defeito do VIN1-013 e do VIN1-014. | SUGESTÃO: "rsssf:Green '
    'Street:1962" e "rsssf:Seven Seas Rock City:1997"; texto da conferência sem a Wikipédia; docstring de outras_fontes.py com Granada; '
    'fonte: ' + R + 'grenadachamp.html; mexer em: coleta/grn-1/importar.py (linha ~391, prefixo "wikipedia" dos clubes só da tabela), '
    'coleta/comum-concacaf/documentar.py (texto da seção 3) e coleta/grn-1/outras_fontes.py.',
    R + 'grenadachamp.html', 'baixa', 'coleta-concacaf')
ach('E bandeira e escudos', 'todas', '',
    'País novo GRN (Granada, CONCACAF) no paises.csv; não está no banco (a grn-1 não foi carregada) e não há bandeira em painel/bandeiras/. '
    'Escudos: 25 clubes com o nome do ogol.',
    'Já pedido no recado de fim de coleta (item 4). | SUGESTÃO: na carga, baixar a bandeira de Granada e os escudos (baixar_escudos.py '
    '--ogol) e conferir a folha de contato; o Honved e o Hard Rock FC não podem herdar escudo de outro país (GRN1-106, GRN1-107); fonte: '
    'docs/coleta/pedidos-concacaf.md (recado grn-1, item 4); mexer em: futebol/carregar_pacotes.py, baixar_escudos.py, painel/bandeiras/.',
    'docs/coleta/pedidos-concacaf.md', 'baixa', 'banco-painel')
# ---------------------------------------------------------------- não é erro
ach('A campeões (2ª fonte)', '1962 a 2025 (30 títulos)', '',
    'Pacote: os 30 campeões da lista da RSSSF.',
    '29 de 30 com 2ª fonte: Wikipédia en (lista) igual em 26 (1984, 1986, 1994, 1995, 1997-2003, 2005-2008, 2011-2015, 2017/18, 2018/19, '
    '2021/22, 2023/24, 2024/25 e 2025, que ela chama "2025-26"); o ogol (páginas das edições) dá o campeão de 1975/76, 1981/82 (=1982), '
    '1993/94, 1995/96 (=1996), 1997/98 (=1998), 2000/01, 2001/02, 2004/05, 2006/07, 2008, 2011 e 2017/18, todos iguais; NOW Grenada '
    '(03/2025) dá Paradise 1º e St John\'s 2º em 2024/25, e (10/2013) o Hard Rock "defending champions" (2012). 1996: a Wikipédia dá '
    '"Barba Super Stars", mas grenada97 mostra que o Barba é o campeão da liga regional de Carriacou ("Barba Super Stars were last '
    'season\'s champions", na Carriacou Regional League); o ogol dá QPR em 1995/96 e grenada97 diz "Queens Park Rangers ... won the '
    'championship more than once": fica o QPR. 1962 (Green Street) só a RSSSF tem. | SUGESTÃO: nada a mudar; pode tirar o "[or Barba '
    'Super Stars ?]" das dúvidas.',
    WEN + ' ; ' + R + 'grenada97.html ; https://nowgrenada.com/2025/03/over-340000-in-prize-monies-awarded-to-clubs-by-gfa/ ; '
    'https://nowgrenada.com/2013/10/lime-paradise-edges-closer-capture-premier-league-title/ ; ogol edições 150563, 150562, 120809, 120808, '
    '39279, 75822, 39278, 39275, 39273, 8833, 39862, 142083', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('A edições sem campeão (D-31)', '2004; 2009; 2010; 2016; 2019/20', 'Paradise FC; Hard Rock FC; Hurricanes FC',
    'Pacote: as 5 sem campeão, sem vice e sem "campeao"/"vice" na classificação (D-31 certa). 2016: Paradise em 1º (tabela da fase '
    'regular); o Hard Rock ganhou a semifinal e a final foi cancelada.',
    'Outras fontes divergem: 2010 a Wikipédia en (lista) e o ogol (2009/10) dão Paradise, mas grenada2010 diz "season was abandoned; no '
    'champions were declared but prize money was distributed on league position (Paradise $6,000...)"; 2016 o ogol dá Paradise, a página '
    'da temporada na Wikipédia en dá "Hard Rock (C)" ("By default, Hard Rock won the league title"; St. John\'s "default runner-up") e a '
    'lista da mesma Wikipédia diz "not finished"; 2019/20 a Wikipédia e o ogol dão Hurricanes, que é a GFA Club Championship (fora pelo '
    'escopo A). As fontes se contradizem; a decisão de 16/12 (escopo A) fica. | SUGESTÃO: nada a mudar; em 2010 e 2016 a observação da '
    'edição pode citar as fontes que dão título (Wikipédia en, ogol).',
    R + 'grenada2010.html ; ' + R + 'grenada2016.html ; https://en.wikipedia.org/wiki/2016_GFA_Premier_Division ; ' + WEN +
    ' ; ogol edições 39271, 101919, 160444', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('C placares e datas (fontes novas)', '2007; 2008; 2010 a 2018/19; 2021/22; 2023/24 a 2025', '',
    'Pacote: 1.635 jogos.',
    '1.360 jogos casados com fonte independente (83%): ogol (cache da coleta, 10 edições) 919 e soccerway (fonte nova: 2007, 2010, '
    '2023/24, 2024/25 e 2025) 441. Placar: ogol 911 iguais, 4 sem placar no pacote explicados (abandonado, anulados) e 4 diferentes '
    '(2 são o par de mando trocado de 2013); soccerway 419 iguais, 16 anulados de 2023/24 (o pacote guarda o placar na observação) e 6 '
    'diferentes (2 W.O. com o placar de campo, 2 do par de mando trocado de 2024/25, 1 "also reported 2-0" e 1 de verdade). Diferenças que ficam (fonte única contra a RSSSF, que fecha com a tabela): 2011 Chantimelle 6-0 South Stars (ogol 2-1), '
    '2013 Hurricanes 3-0 Eagles (ogol 2-0), 2025 St. John\'s 1-1 Hard Rock (soccerway 0-0). Mando trocado (o par e o placar batem): '
    '2010 Hard Rock x Paradise e Hurricanes x GBSS, 2011 Hard Rock x Chantimelle, 2013 Five Stars x Paradise (os dois jogos), 2015 GBSS x '
    'New Hampshire, 2024/25 Camerhogne x Mount Rich (os dois). Datas: iguais (até 1 dia) em 2007 90/90, 2008 90/90, 2010 84/84, 2011 '
    '90/90, 2012 89/89, 2013 86/88, 2014 86/90 (GRN1-105), 2015 89/90, 2016 88/89, 2021/22 49/89 (GRN1-104), 2023/24 88/89, 2024/25 88/90, '
    '2025 88/88; em 2017/18 e 2018/19 o ogol dá a data da rodada. Sem 2ª fonte: anos 1990 (36 jogos) e 2000 a 2006 e 2009 (227). | SUGESTÃO: nada a '
    'mudar nesses; o soccerway serve de 2ª fonte para 2007, 2010 e 2023/24 em diante.',
    'revisao/GRN1/comparar_ogol.txt ; revisao/GRN1/soccerway.txt ; ' + SW, 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('B classificação e rebaixados (conferidos)', '1986 a 2025', '',
    'Pacote: 239 linhas de classificação, 36 rebaixados em 17 edições.',
    'Tabelas da Wikipédia en das temporadas 2015, 2016, 2017/18 e 2018/19: 41 de 41 linhas iguais (cópia da RSSSF; a de 2014 é uma versão '
    'antiga da RSSSF, sem o Mount Rich rebaixado). 1986: os pontos fecham com 2 por vitória. Rebaixados: 35 dos 36 batem com a página e '
    'nenhum deles joga a 1ª no ano seguinte (o 36º é o SAB Spartans 2021/22, GRN1-103); 2014 tem 3 rebaixados e 3 promovidos (certo); 2013 '
    'Five Stars e 2017/18 Mount Rich ficaram na repescagem ("both teams remained at former level"); 2018/19 GBSS: repescagem cancelada; '
    '2010: "no teams were promoted or relegated". Acesso: liga de 1ª divisão, nada a marcar. | SUGESTÃO: nada a mudar além de GRN1-101 a '
    '003.',
    'revisao/GRN1/rebaixados.txt ; revisao/GRN1/wiki_tabelas.txt', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('A/B efeitos do commit 56be6d25', '2005', 'Fontenoy United; Springs; Morne Jaloux; Hurricanes FC; Hard Rock FC; Paradise FC; GBSS; Ball Dogs; St. John\'s Sports; Queens Park Rangers',
    'De cce1f03a para 56be6d25 só o partidas.csv mudou, em 5 jogos: a rodada 17 de 2005 perdeu a data 2005-10-29 e ganhou "data entre '
    '29/10/2005 e 30/10/2005 (a página dá só o intervalo)". edicoes, classificacao_final, fases, clubes, tabelas_publicadas e conferencia '
    'iguais; nenhum rebaixado sumiu ou apareceu.',
    'grenada05: "Round 17 [Oct 29,30]": o intervalo está certo. Os outros intervalos das páginas ("[Nov 10-23]" de 2004, "[Oct 20-25]" de '
    '2005, "[Jul 9,10?]" de 2006, "[Nov 26,27]" de 2011) são de torneios fora do escopo (torneio alternativo, 2ª divisão, copa). O VIN1-011 '
    '("[Jul 22-23?]" com o 1º dia) não se repete aqui. | SUGESTÃO: nada.',
    R + 'grenada05.html', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('E clubes (identidade e homônimos)', 'todas', 'Boca Juniors (Granada); Police (Granada); Shamrock (Granada); Paradise FC; Eagles Super Strikers; Queens Park Rangers; St. David\'s United; Hurricanes FC; Fontenoy United; St. John\'s Sports',
    'Pacote: 35 clubes, nomes sem patrocinador (Anchor, Capital Bank, Carib, ASOMS, Demerara Mutual Life, Cable Vision, VanSigns, Dano, '
    'Beacon, D\'Sports... só no nomes_fonte).',
    'Os 35 nomes contra o banco inteiro e os clubes.csv de todos os pacotes (32.089 nomes, chave sem acento): só Honved e Hard Rock FC '
    'colidem (GRN1-106, GRN1-107). Boca Juniors, Police e Shamrock levam "(Granada)" e não colidem com os de Argentina, Ilhas Cayman, '
    'Antígua, Santa Lúcia, Montserrat, Trinidad, Dominica, Nova Zelândia...; Paradise FC não colide com "Paradise" (GUY) nem com "Paradise '
    '(Barbados)"; Queens Park Rangers não colide com "QPR" (ENG); St. David\'s United não colide com "St. David\'s" (BER, ber-1); Eagles '
    'Super Strikers, Hurricanes FC, Fontenoy United e St. John\'s Sports são únicos. Identidades com prova na lista e nas páginas: SAFL = St. '
    'Andrew\'s Football League (grenada99 "Cable Vision SAFL won the championship"; grenada86 "S.A.F.L. (St Andrew\'s Football League)"), '
    'GBSS = Grenada Boys Secondary School, Carenage FC = Dano Carenage United (grenada83), Hurricanes FC = Hurricane, Gouyave FC e St. '
    'John\'s Sports são dois clubes (os dois na 2016). | SUGESTÃO: nada além de GRN1-106 e 007.',
    'revisao/GRN1/homonimos.txt ; ' + R + 'grenada83.html ; ' + R + 'grenada86.html', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('B punição ao Chantimelle', '2021/22', 'Chantimelle FC; Mount Rich SC; Eagles Super Strikers; St. John\'s Sports',
    'Pacote: os três jogos dados aos adversários como awd 0-3 / 3-0 com o placar de campo na observação ("originally 2-1", "originally '
    '1-2", "originally 5-3"); a classificação é a "Final Table" (Chantimelle 10º, 17 2 0 15 10-54 6); ajuste de pontos 0.',
    'grenada2021: "Final Table" igual, linha a linha; "three of their matches (in rounds 5, 6, and 7) were awarded against them". A '
    'punição é de resultados, não de pontos: ajuste 0 certo. Só o rebaixamento do SAB Spartans está errado (GRN1-103). | SUGESTÃO: nada.',
    R + 'grenada2021.html', 'baixa', 'coleta-concacaf', 'nao-e-erro')
ach('D artilheiros', 'todas', '',
    'Pacote: nenhum artilheiro; nenhum gol com autor.',
    'A RSSSF não dá artilheiros nem autores. Artilheiro de uma fonte só (D-75 não deixa entrar): Wikipédia en 2005 (Nigel Bishop, 15), '
    '2018/19 (Keno Alexander e Jose McIntosh Jr, 14), 2021/22 (Rickell Charles, 16), 2023/24 (Jamil Rocastle, 16); NOW Grenada 2024/25 '
    '(Rickel Charles e Romar Frank, Golden Boot). | SUGESTÃO: nada; se aparecer 2ª fonte (GFA), 2024/25 e 2021/22 (Rickell Charles nas '
    'duas) são os primeiros.',
    WEN + ' ; https://nowgrenada.com/2025/03/over-340000-in-prize-monies-awarded-to-clubs-by-gfa/', 'baixa', 'coleta-concacaf', 'nao-e-erro')

out = sys.argv[1]
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for k, (item, ed, cl, pa, fd, fo, g, q, s) in enumerate(A, 1):
        w.writerow([f'GRN1-{100 + k}', 'grn-1', item, ed, cl, pa, fd, fo, g, q, s])
print(len(A), 'achados ->', out)
