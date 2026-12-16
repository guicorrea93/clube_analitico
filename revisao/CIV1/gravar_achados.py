"""Revisão CIV1 (16/12/2026): grava os achados da primeira revisão da civ-1 em <SCRATCH>/RC6/achados_CIV1.csv.
Uso (raiz): python -I revisao/CIV1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RSF = 'https://www.rsssf.org/tablesi/'
FR = "https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football_"
SW = 'https://int.soccerway.com/ivory-coast/ligue-1-'
C = 'civ-1'
Q = 'coleta-africa'

A = [
    ('B pódio (vice)', '2000', 'Africa Sports; Sabé Sports',
     'vice Sabé Sports; Africa Sports 3º (ordem da tabela da Super Division, os dois com 16 pts); o "Desempate do 2º lugar" '
     '(Africa 2-2 Sabé, 3-0 nos pênaltis, 28/11) está no pacote mas não muda a ordem; em fases.csv o desempate vem antes da fase final',
     'RSSSF ivo00 linhas 329-332: "NB: Sabé and Africa are to play off for second place (and CAF Cup qualification)" / '
     '"Second Place Playoff [Nov 28] Africa Sport 2-2 Sabé [3-0 on pen]"; Wikipédia fr 2000, "Qualifications continentales '
     '2001": Coupe de la CAF = Africa Sports | SUGESTÃO: vice Africa Sports, Sabé Sports 3º (números da fase final como estão; '
     'o desempate fica fora da tabela, plano 2.2); fases.csv: "Desempate do 2º lugar" com ordem 3, depois da "Fase final"; '
     f'fonte: {RSF}ivo00.html e {FR}2000 ; mexer em: coleta/civ-1/importar.py (ORDEM_FINAL["2000"] = ASEC, Africa, Sabé...) '
     'e coleta/civ-1/edicoes.py (fases da 2000)', f'{RSF}ivo00.html', 'alta'),
    ('B rebaixados', '2001', 'Toumodi FC; Réveil Club de Daloa',
     'os dois marcados "rebaixado" (11º e 12º), mas os dois jogam a 2002 (Toumodi 8º, Daloa 12º)',
     'RSSSF ivo01 marca "Relegated", mas a liga passou de 12 para 16 clubes: Wikipédia fr 2001, "Promotions et '
     'relégations": "Relégués en 2e division: Aucun (passage de 12 à 16 clubs)"; os dois estão na tabela da RSSSF ivo02 | '
     'SUGESTÃO: tirar a marca, com a observação "rebaixado em campo; ficou com o aumento para 16 clubes em 2002" (como a '
     f'D-18 d); fonte: {FR}2001 e {RSF}ivo02.html ; mexer em: coleta/civ-1/importar.py (SITUACAO_FIXA)',
     f'{FR}2001', 'alta'),
    ('E clube (identidade) / B rebaixado', '1997', 'USC Bassam (1997: "Bassam")',
     'o "Bassam" da 1ª fase de 1997 (7º do grupo B, rebaixado) está como USC Bassam, que aparece rebaixado em 1997 e na '
     'Super Division de 1998 no ano seguinte',
     'Wikipédia fr 1997: o rebaixado é o "JS Bassam" ("Relégués: Réveil Club de Daloa, Lazer, JS Bassam, AS Oumé"; '
     '"Promus: USC Bassam, Alliance Bouaké, CO Korhogo, RFC Daoukro"); Wikipédia fr do USC Bassam: "retrouve la première '
     'division après avoir remporté le championnat de deuxième division en 1997, devant l\'Alliance Bouaké" | SUGESTÃO '
     '(decisão D-CIV1-1): clube próprio "JS Bassam" (Grand-Bassam) na 1997, com o rebaixamento; USC Bassam sem a 1997; '
     f'fonte: {FR}1997 e https://fr.wikipedia.org/wiki/Union_sportive_des_clubs_de_Bassam ; mexer em: '
     'coleta/civ-1/clubes_civ.py (REGRAS: "Bassam" em 1997) e CLUBES', f'{FR}1997', 'media'),
    ('B classificação (1ª fase)', '1999; 1997', 'Séwé Sport, RFC Daoukro, Satellite FC, ASC Bouaké, AS Indenié, SC Gagnoa, '
     'Réveil Club de Daloa, Issia Wazi, AS Oumé',
     '1999, 7º a 20º "calculada" com os jogos (171 dos 180 da 1ª fase): Daoukro 7º (26) antes de Séwé 10º (24); ASC Bouaké '
     '11º antes de Satellite 12º; Daloa 15º (16 pts) antes de Indenié 16º e Gagnoa 18º; 1997: Séwé 18 pts e Daloa 12',
     'RSSSF ivo99 linhas 14-45 (ordem oficial dos grupos, com pontos no grupo A): A 4 Séwé 27, 5 Daoukro 26, 6 Alliance 20, '
     '7 Man 16, 8 ASI 16, 9 Gagnoa 15, 10 Daloa 13; B 4 SOA, 5 Stella, 6 Satellite, 7 ASC Bouaké, 8 Issia, 9 Oumé, 10 Rio '
     '("Missing results ... which change final points"); 1997 (ivo97 linhas 15-39): San Pedro 16, Daloa 13 | SUGESTÃO: os '
     'eliminados na ordem e com os pontos publicados (tabela parcial, como a 1986/87), sem os números calculados que a página '
     f'diz incompletos; fonte: {RSF}ivo99.html , {RSF}ivo97.html ; mexer em: coleta/civ-1/importar.py (classificacao: '
     'TABELAS_CLASS/parcial para os grupos de 1997 e 1999) e coleta/civ-1/ler_rsssf.py (parcial)', f'{RSF}ivo99.html', 'media'),
    ('C jogos (cobertura) / A formato', '1999', '',
     'jogos 201 (esperados 201); formato "2 grupos + fase final"; a ficha diz "Edições com menos jogos que o esperado: nenhuma"',
     'a 1ª fase tem 2 grupos de 10 (ida e volta = 180 jogos) e o pacote tem 171: faltam 9 (Gagnoa, Man, Stella e Sabé com 16 '
     'jogos; a RSSSF marca as rodadas sem resultado: "[*15,18]"...) | SUGESTÃO: esperados 210 e formato "jogos incompletos '
     f'(faltam 9 jogos da 1ª fase)"; fonte: {RSF}ivo99.html ; mexer em: coleta/civ-1/edicoes.py (incompleta da 1999)',
     f'{RSF}ivo99.html', 'baixa'),
    ('C jogos (mando)', '1998; 1999; 2000; 2001', 'vários (14 jogos)',
     'o mesmo mandante duas vezes no par (turno e returno): 1998 USC Bassam 0-2 Issia (r12); 1999 Super Division ASEC 6-0 '
     'Bassam (r7), Stade 2-0 Bassam (r8), Africa 2-0 Korhogo (r9), Africa 2-0 Sabé (r7), Sabé 0-1 Bassam (r9), Stade 1-2 '
     'Korhogo (r2); 2000 Man 0-3 Africa (r7), Africa 3-3 Satellite (r8), Satellite 0-0 Korhogo (r14), SOA 2-3 Stella (r14), '
     'Bassam 0-0 Toumodi (r7); 2001 Stade 1-3 ASEC (r14), Africa 3-1 Stade (r18)',
     'matrizes de resultados da Wikipédia fr 1998, 1999, 2000 e 2001 dão o jogo com o mando invertido (ex.: 2000 "Africa '
     'Sports x Man 3-0", "Stella x SOA 3-2"; 2001 "ASEC x Stade 3-1", "Stade x Africa 1-3"; 1999 "Bassam x ASEC 0-6"); '
     'saída em revisao/CIV1/comparar_frmatriz.txt | SUGESTÃO: inverter o mando desses 14 jogos (placar do ponto de vista '
     'do novo mandante), com a observação "mando pela Wikipédia fr (a RSSSF repete o mandante)"; as tabelas não mudam; '
     '1998 Super Division (campo neutro) fica; fonte: ' + FR + '2000 (e 1998, 1999, 2001); mexer em: '
     'coleta/civ-1/explicacoes.py (CORRIGE, troca de mando)', f'{FR}2000', 'media'),
    ('C placar', '1999', 'CO Korhogo; USC Bassam',
     'Super Division, r10 (30/11): CO Korhogo 4-1 USC Bassam (a coleta já suspeitava: com 1-4 as duas linhas fecham)',
     'matriz da Wikipédia fr 1999 (Poule nationale): "CO Korhogo x USC Bassam 1-4"; a tabela da RSSSF (Bassam 8-21, '
     'Korhogo 8-26) só fecha com 1-4 | SUGESTÃO: CO Korhogo 1-4 USC Bassam, com a observação "RSSSF 4-1; tabela e '
     f'Wikipédia fr 1-4"; fonte: {FR}1999 e {RSF}ivo99.html ; mexer em: coleta/civ-1/explicacoes.py (CORRIGE ivo99:440 '
     'gm=1, gv=4; tirar a divergência de EXPLICACOES 1999)', f'{FR}1999', 'media'),
    ('C placar / B classificação', '2023/24', 'SOL FC; AS Indenié; CO Korhogo',
     'última rodada (01/06/2024): SOL FC 2-0 AS Indenié; classificação: CO Korhogo 9º e SOL 10º (40 pts, saldo 0, 31 gols)',
     'Soccerway (resultados 2023-2024): "SOL 3-0 ASI d\'Abengourou" em 01/06/2024; tabela da Wikipédia fr 2023-2024: SOL '
     '9º 40 pts 32-31, Korhogo 10º 31-31, ASI 27-47 (fecha com 3-0) | SUGESTÃO: SOL FC 3-0 AS Indenié e SOL 9º, Korhogo '
     f'10º (SOL 32-31, ASI 27-47); fonte: {SW}2023-2024/results/ e {FR}2023-2024 ; mexer em: coleta/civ-1/explicacoes.py '
     '(CORRIGE ivo2024:440 gm=3) e coleta/civ-1/importar.py (ORDEM_FINAL["2023/24"], porque a tabela da RSSSF segue o 2-0)',
     f'{SW}2023-2024/results/', 'media'),
    ('C jogo abandonado', '1999', 'CO Korhogo; Stella Club d\'Adjamé',
     '1999-05-29 CO Korhogo 1-0 Stella como jogo normal (conta na tabela), com a observação "abandoned"',
     'RSSSF ivo99 linha 194: "Korhogo 1-0 Stella [abandoned]" (sem "result stood" nem placar dado) | SUGESTÃO: '
     'resultado_especial "abd" (não vale), como os outros abandonados; ou manter com a nota "abandonado; resultado '
     f'mantido?" se outra fonte disser que valeu; fonte: {RSF}ivo99.html ; mexer em: coleta/civ-1/explicacoes.py '
     '(CORRIGE ivo99:194 esp "abd") e coleta/civ-1/ler_rsssf.py (nota "[abandoned]" sozinha = abd)',
     f'{RSF}ivo99.html', 'media'),
    ('C grupos / A formato', '2020/21', 'AFAD, San-Pédro, ES Bafing, Gagnoa, USC Bassam, AS Indenié, Africa Sports',
     'os 85 jogos da 1ª fase estão no grupo "B" (os 42 do grupo A também); fases.csv: "Primeira fase" tipo "liga" sem '
     'grupos; formato "pontos corridos + fase final"',
     'RSSSF ivo2021 linhas 22-45: "decided to play in a group format" (Group A e Group B, 7 clubes cada; a coleta guardou as '
     'duas tabelas com grupo A e B) | SUGESTÃO: grupo A nos 42 jogos do grupo A; fase "Primeira fase" tipo grupos, 2 '
     f'grupos; formato "2 grupos + fase final"; fonte: {RSF}ivo2021.html ; mexer em: coleta/civ-1/edicoes.py (fases e '
     'nomes da 2020/21) e coleta/civ-1/ler_rsssf.py (título de grupo da 2021)', f'{RSF}ivo2021.html', 'media'),
    ('C grupos', '2003; 2002', 'JCA, ES Bingerville, RFC Daoukro, Africa, Sabé, Toumodi, Stella, Daloa',
     '2003, rodada 7: 4 jogos do grupo B (JCA 2-1 Bingerville, Daoukro 0-1 Africa, Sabé 0-0 Toumodi, Stella 1-1 Daloa) com '
     'grupo "A"; 2002: jogos com grupo "A"/"B" e tabelas_publicadas com grupo "1"/"2"',
     'RSSSF ivo03 linhas 180-187: "Poule B" vem na mesma linha da continuação da nota ("Poule B for Stade stood]") e não '
     'troca o grupo | SUGESTÃO: grupo B nesses 4 jogos; 2002 com o mesmo rótulo nos jogos e nas tabelas (A/B); fonte: '
     f'{RSF}ivo03.html ; mexer em: coleta/civ-1/ler_rsssf.py (título de grupo depois do resto da nota) e '
     'coleta/civ-1/importar.py (grupo das tabelas da 2002)', f'{RSF}ivo03.html', 'baixa'),
    ('C datas (data na nota)', '1997; 1999; 2000; 2001', 'vários (11 jogos + 6 da rodada 6 de 2001)',
     'ficam com a data do cabeçalho: 1997 ASEC x Issia 15/03 ("played Mar 18"), Bassam x Man 05/04 ("played Apr 10"), '
     'Stade x Bassam 17/05 ("played May 21"), Daloa x Issia 31/05 ("played Jun 4"), Africa x Sabé 15/03, Stade x Sabé 05/04 '
     'e Stella x Bassam 19/04 ("played later"); 1999 SOA x Issia 29/05 ("Jun 3 - inferred"), Daoukro 0-2 Stade 22/05 ("[Aug '
     '19 *]": o replay; a nota "* Replay on Aug 19..." foi para o Korhogo x Anyama), Daloa x Stade 17/07 ("played later"); '
     '2000 Africa x JCA 01/04 ("later"); 2001 rodada 6 inteira em 07/03, entre a rodada 5 (31/03-06/04) e a 7 (14/04)',
     'RSSSF ivo97 linhas 84, 90, 101, 102, 126, 172, 191; ivo99 154, 164-167, 196, 245; ivo00 145; ivo01 64-84 ("Round 6 '
     '[Mar 7-9]", erro de digitação provável de Apr 7-9) | SUGESTÃO: a data da nota (18/03, 10/04, 21/05, 04/06/1997; '
     '03/06 e 19/08/1999); sem data nos "played later"/"later"; a nota do replay no Daoukro x Stade; 2001 r6 sem data ou '
     f'07-09/04 com a nota; fonte: {RSF}ivo97.html , ivo99, ivo00, ivo01 ; mexer em: coleta/comum-africa/rsssf_africa.py '
     '(nota do jogo "played <mês> <dia>" e "played later"/"later" como em cabecalho_sem_dia; vale para as 14 ligas) e '
     'coleta/civ-1/explicacoes.py (CORRIGE data de 2001 r6)', f'{RSF}ivo97.html', 'media'),
    ('C datas (2ª fonte)', '2007 a 2024/25', 'vários (39 jogos)',
     'datas da RSSSF; 39 dos 1.883 jogos casados com o Soccerway têm outra data: 24 com 1 a 4 dias, 9 com cerca de um mês '
     '(2017/18 ASEC x SOA 11/04, San-Pédro x WAC 11/04, WAC x Bassam 10/05, Indenié x Gagnoa 17/02; 2019/20 SOL x Tanda '
     '07/01; 2024/25 ISCA x SOL 18/12) e 2008 Issia x Stella com o mando invertido nos dois jogos',
     'Soccerway (feed da página de resultados, 2º turno de 2007 a 2025/26): 11/03, 12/03, 12/04, 17/01/2018; 07/02/2020; '
     '16/02/2025 (0-0); 2008: Stella 1-2 Issia em 14/06 e Issia 1-1 Stella em 23/11; lista em revisao/CIV1/sw_x_pacote.txt; '
     '2007 r26: a RSSSF (29/11) é a certa (o replay ASEC x SOA foi em 25/11) | SUGESTÃO: manter a RSSSF; olhar os 9 de um '
     f'mês numa 3ª fonte (Fraternité Matin, FIF) antes de mudar; fonte: {SW}2017-2018/results/ ; mexer em: '
     'coleta/civ-1/explicacoes.py (CORRIGE data) só com a 3ª fonte', f'{SW}2017-2018/results/', 'baixa'),
    ('C W.O. (texto)', '1997; 2001; 2002', 'vários (25 jogos)',
     'os "w-l"/"l-w" da RSSSF (vitória com placar desconhecido) saem como "W.O.: vitória do X (a tabela conta a vitória sem '
     'gols); +3 GD": 22 em 1997, 1 em 2001, 2 em 2002; os 28 de 1999 já saem como "vitória do X sem placar conhecido"',
     'RSSSF ivo97 linha 52 "Stade w-l Abengourou [+3 GD]": jogo disputado, a tabela da RSSSF conta o saldo (+3); ivo02 '
     'linha 133 "Rio w-l Daoukro [bt; by 2 goals]" | SUGESTÃO: o mesmo texto dos de 1999 ("vitória do X sem placar '
     f'conhecido (a página diz só quem venceu); +3 GD"), sem "W.O."; fonte: {RSF}ivo97.html ; mexer em: '
     'coleta/civ-1/ler_rsssf.py / importar.py (observação de so_vencedor para "w-l" sem "bt")', f'{RSF}ivo97.html', 'baixa'),
    ('D autores', '1999; 2008', 'ASEC Mimosas, Africa Sports, Stade d\'Abidjan, Sabé Sports',
     '1999 Super Division: ASEC 5-0 Bassam, ASEC 6-0 Bassam e Sabé 1-4 ASEC sem autores (gols_texto com "Aruna (2/1 pen.)"); '
     'Africa 1-0 ASEC sem o Fadel Kéita (gols_texto "Fadel Kéita 28\'; att: 50,000"); Oumé 0-0 Rio com gols_texto "* The '
     'match originally ended in a 0-0 tie; Gagnoa" (nota do Gagnoa x Séwé); apóstrofo vira espaço em ~12 nomes ("N Da '
     'Kouadio", "Alli N Dri", "N Goran"); o mesmo jogador com 3 grafias ("Gohi Bi Zoro Cyriac", "Gohi Bi Cyriac", "Gogi Bi '
     'Zoro Cyriac", artilheiro de 2008)',
     'RSSSF ivo99 linhas 381, 421, 428, 439 e 281-285; ivo08 linha 357 | SUGESTÃO: ler "(2/1 pen.)" (2 gols, 1 de pênalti) e '
     'cortar "att: ..." (público); a nota do asterisco no Gagnoa x Séwé (decidido fora: 0-0 em campo, derrota do Gagnoa por '
     'jogador irregular); manter o apóstrofo nos autores ("N\'Da Kouadio"); unificar "Gohi Bi Zoro Cyriac"; fonte: '
     f'{RSF}ivo99.html ; mexer em: coleta/civ-1/autores.py e coleta/civ-1/ler_rsssf.py (linhas: o apóstrofo só sai da linha '
     'do jogo)', f'{RSF}ivo99.html', 'baixa'),
    ('D artilheiros', '2001; 2016/17; 2017/18; 2018/19; 2022/23', '',
     'sem artilheiro nessas temporadas (regra: só onde a RSSSF ou a página da temporada confere com a Wikipédia en)',
     'a Wikipédia fr (infobox "meilleur buteur" da temporada) dá o mesmo que a en: 2001 Jean-Marc Bénie (Stella) 20; '
     '2016/17 Aristide Bancé (ASEC); 2017/18 William Togui (SC Gagnoa) 23; 2018/19 Mohamed Sylla (SC Gagnoa) 13; 2022/23 '
     'Diby (San-Pédro) | SUGESTÃO: entrar com "Wikipédia en e fr" (duas fontes, regra do COD1-009), avisando que a fr pode '
     f'copiar a en; fonte: {FR}2001 , {FR}2017-2018 ; mexer em: coleta/civ-1/wiki_tabelas.py / importar.py (TOPS)',
     f'{FR}2001', 'baixa'),
    ('B punição (motivo)', '2004', 'Africa Sports',
     'Africa Sports 2º com ajuste -6 e a observação "punição/bônus de pontos (tabela publicada)", sem o motivo',
     'RSSSF ivo04 linha 33: "NB: Africa Sports deducted 6 points by demand of FIFA for non-payment"; Wikipédia fr 2004: '
     '"pénalité de 6 points à la demande de la FIFA pour ne pas avoir réglé le salaire de leur entraîneur suisse, Christian '
     'Zermatten" | SUGESTÃO: observação "-6 pts por decisão da FIFA (salário do técnico não pago)"; fonte: '
     f'{RSF}ivo04.html ; mexer em: coleta/civ-1/importar.py (observação do ajuste) ou explicacoes.py', f'{RSF}ivo04.html', 'baixa'),
    ('A edição (nota)', '2019/20', 'Racing Club d\'Abidjan',
     'edição com 140 jogos (20 de 26 rodadas), pontos corridos, sem observação',
     'Wikipédia fr (palmarès, nota de 2020): "Coronavirus : Le Racing Club Abidjan sacré champion" (L\'Équipe, 26/06/2020); '
     'RSSSF ivo2020 (tabela com 20 jogos) | SUGESTÃO: observação "interrompido em março de 2020 (Covid-19) depois de 20 '
     'rodadas; a federação deu o título ao líder"; fonte: https://www.lequipe.fr/Football/Actualites/Coronavirus-le-racing-'
     'club-abidjan-sacre-champion/1147099 ; mexer em: coleta/civ-1/edicoes.py (observação da 2019/20)',
     'https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football', 'baixa'),
    ('B ordem dos eliminados (D-02)', '1998; 2002; 2003; 2020/21', 'AS Indenié, Rio Sports, CO Bouaflé, RFC Daoukro, '
     'Réveil Daloa, ES Bingerville, USC Bassam, Stella',
     'eliminados na 1ª fase (dois grupos) intercalados pela posição no grupo: 1998 Indenié 10º (15) antes de Rio 11º (16); '
     '2002 Bouaflé 10º (15) antes de Daoukro 11º (16) e Daloa 12º (14) antes de Rio 13º (15); 2003 Bouaflé 8º (18) antes '
     'de Bingerville 9º (19); 2020/21 Bassam 10º (12) antes de Stella 11º (13)',
     'D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda" (a D-74 só '
     'troca os números: tabela da última fase) | SUGESTÃO: dentro da mesma fase, pontos, saldo e gols pró; fonte: '
     'docs/revisao/decisoes-guilherme.md (D-02, D-74); mexer em: coleta/civ-1/importar.py (classificacao: chave do sort de '
     '"resto"; o mesmo código está nas outras 13 ligas da África)', 'docs/revisao/decisoes-guilherme.md', 'baixa'),
    ('A edição (participantes)', '1993; 1987/88', '',
     '1993 e 1987/88 só com o campeão na classificação (1987/88 com 15 clubes que jogaram fora da tabela)',
     'RSSSF ivo93 linhas 12-50: os 16 participantes (grupos A e B) e os 8 da fase final ("Championship Playoff: 1. ASEC; '
     'Other participants: Africa, AS Bouaké, Sabé, Sacraboutou, SC Gagnoa, SOA, Stella"); ivo88: os 16 clubes das rodadas 2 '
     'e 16 | SUGESTÃO: classificação parcial sem números (1º ASEC; 2º a 8º os da fase final, em ordem alfabética, sem vice; '
     '9º a 16º os eliminados), com a nota "ordem desconhecida" (D-37); 1987/88: os 15 na lista "jogaram nesta edição" (D-38, '
     f'painel); fonte: {RSF}ivo93.html ; mexer em: coleta/civ-1/importar.py (SO_CAMPEAO/parcial da 1993)',
     f'{RSF}ivo93.html', 'baixa'),
    ('E clube (identidade)', '1976; 1981', 'Gonfreville Alliance de Bouaké; Alliance Bouaké; ASC Bouaké',
     '1976: vice "Gonfreville Alliance de Bouaké" num cadastro só dele; 1981: "Bouaké" (6º) como ASC Bouaké (regra "Bouaké '
     'sozinho até 2013")',
     'RSSSF ivochamp: "1976 SC Gagnoa [runners-up: Gonfreville Alliance de Bouaké]"; Wikipédia fr do Alliance Bouaké: '
     'finalista da Copa de 1977 (o clube já existia com esse nome); Wikipédia fr 1981 dá "Alliance Bouaké" na tabela (sem '
     'fonte própria; a RSSSF ivo81 diz só "Bouaké") | SUGESTÃO (decisão D-CIV1-2): Gonfreville Alliance de Bouaké = '
     'Alliance Bouaké (troca de nome na mesma cidade, D-29 a), com o nome da época na observação; 1981 fica ASC Bouaké até '
     'outra fonte; fonte: https://fr.wikipedia.org/wiki/Alliance_Bouak%C3%A9 , ' + RSF + 'ivochamp.html ; mexer em: '
     'coleta/civ-1/clubes_civ.py (REGRAS)', f'{RSF}ivochamp.html', 'baixa'),
    ('C observação (local)', '1998', 'Super Division',
     'observações cortadas com o local do jogo: "San Pedro)", "Bouake", "Champroux", "Champroux]   (also reported 1-1)", '
     '"Daloa" (25 dos 30 jogos)',
     'RSSSF ivo98 (Super Division em campo neutro: "played in San Pedro", "played at Stade Champroux, Abidjan") | '
     'SUGESTÃO: o local na coluna cidade/estadio (San-Pédro, Bouaké, Daloa; Abidjan, Stade Champroux / Félix '
     f'Houphouët-Boigny) e a observação "campo neutro"; fonte: {RSF}ivo98.html ; mexer em: coleta/civ-1/ler_rsssf.py '
     '(nota de local na Super Division de 1998)', f'{RSF}ivo98.html', 'baixa'),
    ('C jogos (cobertura: fonte nova)', '2011; 2012', '',
     'edições "sem jogos (só a tabela final)"',
     'Soccerway tem 105 jogos de 2011 (05/06 a 23/11, rodadas 1-14: quase toda a 1ª fase e o grupo do título) e 106 de 2012 '
     '(18/03 a 01/09), com data e rodada; nos outros anos o mesmo feed bateu 1.872 de 1.883 placares com o pacote | '
     'SUGESTÃO (decisão D-CIV1-3): importar 2011 e 2012 do Soccerway, conferindo com as tabelas da RSSSF que o pacote já '
     f'tem, e "jogos incompletos" onde faltar; fonte: {SW}2011/results/ , {SW}2012/results/ ; mexer em: novo '
     'coleta/civ-1/baixar_soccerway.py + importar.py (EXTRAS com fonte, como a D-61)', f'{SW}2011/results/', 'baixa'),
    ('C placares (2ª fonte)', '2007; 2008; 2015/16; 2018/19; 2024/25', '',
     'Soccerway dá outro placar em 2007 Gagnoa 1-1 ASEC (0-0), 2008 SOA 4-0 Daloa (0-0), 2015/16 JCA 1-3 Stade (2-3), '
     '2024/25 ISCA 1-2 SOL (0-0 em 16/02/2025); a tabela da Wikipédia fr 2018/19 tem outros números (SOA 53, AFAD 5º)',
     'as tabelas da RSSSF fecham com os placares do pacote (e a fr 2024-25 também); 2015/16 já tem "also reported 2-3"; a '
     'matriz da fr 2018-2019 difere do pacote em 5 jogos e o Soccerway confirma o pacote nos 2 do 2º turno (Tanda 1-0 AFAD, '
     'SOA 2-3 Racing): a tabela fr segue esses placares | SUGESTÃO: nada; fonte: '
     f'{SW}2008/results/ ; {FR}2018-2019', f'{SW}2008/results/', 'baixa', 'nao-e-erro'),
]


def main():
    os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
    arq = os.path.join(SCRATCH, 'RC6', 'achados_CIV1.csv')
    with open(arq, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                    'gravidade', 'quem_corrige', 'situacao'])
        for i, a in enumerate(A, 1):
            item, ed, cl, painel, fonte_diz, fonte, grav = a[:7]
            sit = a[7] if len(a) > 7 else 'aberto'
            w.writerow([f'CIV1-{i:03d}', C, item, ed, cl, painel, fonte_diz, fonte, grav, Q, sit])
    print(arq, len(A))


main()
