"""Revisão BRSE1 (23/12/2026): grava SCRATCH/RC6/achados_BRSE1.csv (primeira revisão do Sergipano, bra-se-1, pacote de
51da2c55 + e5da83b3). Uso (raiz): python -I revisao/BRSE1/gera_csv.py <SCRATCH>"""
import csv, sys
from pathlib import Path

C = 'bra-se-1'
RS = 'https://www.rsssfbrasil.com/tablessz/se{}.htm'
FNR = ('https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name='
       'ACD23E375E5EF923D85C183DDB89150ED8465DAC539BE5271BE0784626716A9C&state=SE&country=BR')
FN = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={}&lang=pt-br'
CDF = 'https://www.campeoesdofutebol.com.br/sergipe.html'
BOLA = 'https://www.bolanaarea.com/estaduais_se_{}.htm'
WP = 'https://pt.wikipedia.org/wiki/{}'
L = [
    ('E clube duplicado', '1947-1990', 'Santa Cruz (Estância); Santa Cruz-SE',
     "clube novo 'Santa Cruz (Estância)' (campeão de 1959, vice de 1955, 1947-1990)",
     "o banco já tem o 'Santa Cruz-SE' (clube 191, Estância, SE), com os jogos da Taça Brasil de 1960 e 1961 (bra-serie-a): "
     "é o mesmo EC Santa Cruz de Estância; é o único clube de SE do banco que o pacote não usa | SUGESTÃO: usar o nome "
     "'Santa Cruz-SE' (regra: clube que já está no futebol.db usa o mesmo nome); fonte: db/futebol.db (clube 191); mexer em: "
     "coleta/bra-se-1/importar.py (_nomes('rs:Santa Cruz (Estância)', ...) -> o cadastro do banco)", 'db/futebol.db', 'media'),
    ('E clube errado', '1998', 'Lagarto EC; Lagartense',
     "1998-0054 Itabaiana 2-0 Lagarto EC (sem data): o Lagarto EC tem 1 jogo e fica 9º; o Lagartense 18 jogos (os outros 19)",
     "a 1ª rodada (February 15th) escreve 'Itabaiana 2-0 Lagarto'; nas outras 13 rodadas o mesmo clube é 'Lagartense' "
     "(8 clubes; a tabela: '1.Olimpico Lagartense 14 ...') | SUGESTÃO: Itabaiana 2-0 Lagartense em 1998-02-15; o Lagarto EC "
     f"sai de 1998; fonte: {RS.format(1998)}; mexer em: coleta/bra-se-1/importar.py (_anos do 'Lagarto' em 1998 -> 3323) e "
     "rsssf_se1.py (data 'February 15th')", RS.format(1998), 'media'),
    ('A vice (título dividido, D-07)', '1982', 'Confiança',
     "edicoes.csv: campeão Itabaiana, co_campeao Sergipe e vice Confiança; classificação: Confiança 3º com 'vice'",
     "título dividido sem vice (D-07; RC5-005/006, corrigidos no RJ e MG); o Futebol Nacional e o campeoesdofutebol não dão "
     "vice em 1982 | SUGESTÃO: vice vazio e ninguém 'vice' em 1982; fonte: docs/revisao/decisoes-guilherme.md (D-07); "
     f"{FNR}; mexer em: coleta/bra-se-1/importar.py (SEM_VICE['1982'] ou vice vazio quando há CAMPEOES_DIVIDIDOS) e "
     "pacote.py", FNR, 'media'),
    ('B punições', '1990; 2005; 2009; 2010; 2012; 2015', 'Estanciano; Maruinense; São Domingos-SE; Coritiba-SE; outros',
     "nenhuma punição no pacote (ajuste_pontos 0; importar.py 'ajustes = {}')",
     "as páginas: 1990 'Estanciano ... had 5 points deducted'; 2005 'Maruinense had 3 points deducted'; 2009 '[1] Lost 6 "
     "points for fielding a suspended player'; 2010 '[2] Lost 3 points, but got them back', '[3] Lost 3 points but filed an "
     "appeal', '[4] Lost 3 points'; 2012 'São Domingos lost 3 points'; 2015 'Coritiba lost 3 points' | SUGESTÃO: "
     f"ajuste_pontos pela página (2010 [2] fica 0); fonte: {RS.format(1990)}, {RS.format(2005)}, {RS.format(2009)}, "
     f"{RS.format(2010)}, {RS.format(2012)}, {RS.format(2015)}; mexer em: coleta/bra-se-1/importar.py (punições por edição no "
     "lugar de 'ajustes = {}'; o mesmo nos 27 estaduais)", RS.format(2009), 'media'),
    ('C datas (ano no fim da linha)', '1950; 1952', 'Passagem; Paulistano-SE; Cotinguiba',
     "1950 Final: 1950-03-04 Paulistano 1-3 Passagem e 1950-03-11 Passagem 5-1 Paulistano (antes da fase regional de "
     "jun-out/1950); 1952 Final: 1952-04-12 Cotinguiba 3-2 Passagem e 1952-05-03 Cotinguiba 4-1 Passagem (os outros dois "
     "jogos em 1953)",
     "a página escreve '[Mar 04 and 11, 1951]' e '[Apr 12, 19 and 26, 1953]' e depois '[May 03]'; o Futebol Nacional dá "
     "1951-03-04/11 e 1953-04-12 e 1953-05-03 (o 4º jogo, 'Desempate', 5-1 no FN e 4-1 na página) | SUGESTÃO: 1951-03-04, "
     f"1951-03-11, 1953-04-12, 1953-05-03; fonte: {RS.format(1950)}; {RS.format(1952)}; {FN.format('C4397994A7D035DEF38E96B51F4DE1FD')}; "
     f"{FN.format('DF7B5D4B84775978CCAA01D36D75E5F0')}; mexer em: coleta/comum/rsssf.py (o ano no fim de '[Mar 04 and 11, "
     "1951]' vale para todas as datas da linha e para as seguintes)", RS.format(1950), 'media'),
    ('C datas (Leg [data])', '1945-1958; 1982; 1991; 1992', 'vários',
     "jogos sem data que a página data: finais da Divisão Principal e do Interior de 1945-1958 (33 jogos: 1945 5, 1946 1, "
     "1948 3, 1949 1, 1950 3, 1951 2, 1952 2, 1953 2, 1954 5, 1956 5, 1957 1, 1958 3), finais de turno de 1982 (9), 1991 (4) "
     "e 1992 (3)",
     "a página escreve 'Leg 1 [Mar 15, 1953]', 'Leg 2 [Mar 22]', 'Leg 1 [Jun 16]' (1982); o leitor descarta o título 'Leg n "
     f"[data]' | SUGESTÃO: data do título 'Leg'; fonte: {RS.format(1952)}; {RS.format(1982)}; mexer em: coleta/comum/rsssf.py "
     "(IGNORAR_TITULO 'first leg...' e os 'Leg n [..]': ler a data antes de ignorar)", RS.format(1982), 'media'),
    ('C datas (data herdada)', '1997', 'vários',
     "a 5ª rodada do 1º turno (Confiança 4-1 Olímpico-SE, Vasco 1-1 Guarany, Maruinense 1-1 Sergipe, Itabaiana 2-0 Pirambu) "
     "com 1997-03-16, a data da 4ª: 9 clubes com 2 jogos em 16/03; 'Vasco n/p Itabaiana' (adiado) com 1997-10-23",
     "a página (nova em e5da83b3) escreve 'Round 4 [Mar 16]' e 'Round 5' sem data; 'Postponed Match - Vasco n/p Itabaiana' "
     f"sem data | SUGESTÃO: data vazia nos 5 (ou a do Futebol Nacional, que não tem 1997); fonte: {RS.format(1997)}; mexer em: "
     "coleta/comum/rsssf.py (rodada sem data não herda a anterior)", RS.format(1997), 'media'),
    ('C datas e placares', '2005; 2009; 2015; 2018', 'vários',
     "2005-02-13 Riachuelo 2-2 Olímpico-SE; 2005-05-01 Itabaiana 1-0 Riachuelo; 2009-01-25 São Domingos 2-0 Guarany; 2009 2ª "
     "fase 04-23 (2 jogos) e 04-30 (2), final 05-02; 2015: 11 jogos um dia depois (03-08, 03-15, 03-22, 04-09, 04-23, "
     "04-24); 2018: 1º jogo da final Itabaiana 1-1 Sergipe em 2018-05-06 (ogol) e o hexagonal dentro da 'Primeira fase'",
     "Futebol Nacional e Bola n@ Área concordam: Riachuelo 1-1 Olímpico; 2005-04-30; São Domingos 3-0 Guarany; 2009-04-25 e "
     "04-29, final 2009-05-03; 2015 um dia antes; 2018: Wikipédia pt ('Final Ida' 7 de abril, Etelvino Mendonça) e FN "
     "(2018-04-07; '2ª Fase - Hexagonal') | SUGESTÃO: os valores das duas fontes; 2018: final em 2018-04-07 e fase "
     f"'Hexagonal'; fonte: {FN.format('E5218D8EF60F2FC7883FD8DBF106C53B')}, {FN.format('496659E4F8EBB0E7A7541B2F191280EC')}, "
     f"{FN.format('FF6395D84380F539913ACF4D901AA804')}, {WP.format('Campeonato_Sergipano_de_Futebol_de_2018')}, {BOLA.format(2009)}; "
     "mexer em: data/coleta/bra-se-1/datas_corrigidas.csv e coleta/bra-se-1/rsssf_se1.py (_POR_PAGINA); lista em "
     "revisao/BRSE1/tres_fontes.txt", FN.format('496659E4F8EBB0E7A7541B2F191280EC'), 'media'),
    ('C regressão de e5da83b3', '2010; 2022', 'vários',
     "2010: 22 datas trocadas do ogol pela página nova; 4 pioraram: Olímpico x Sergipe 01-28 -> 01-27, Sergipe 5-4 América "
     "02-25 -> 02-23, Itabaiana x São Domingos 03-07 -> 03-06, Itabaiana x Olímpico 05-06 -> 05-05; 2022: semifinal vira "
     "'2º Turno - Semifinal' e final vira 'Terceira fase' (eram 'Semifinal' e 'Final')",
     "Futebol Nacional (os 4) e Bola n@ Área (3) dão a data antiga; as outras 18 trocas de 2010 batem com o FN (melhoraram). "
     "FN 2022: '2ª Fase - Semifinal' e '3ª Fase - Final'. Nenhum jogo sumiu, nenhum placar mudou, campeões e vices iguais "
     "(revisao/BRSE1/regressao.txt) | SUGESTÃO: as 4 datas pelo FN (datas_corrigidas.csv) e as fases de 2022 'Semifinal' e "
     f"'Final'; fonte: {FN.format('F95366F11E73D441574A1880B40236B8')}; {FN.format('C7BE5B3ED29788386A41CA6FCA19711B')}; "
     "mexer em: data/coleta/bra-se-1/datas_corrigidas.csv e coleta/bra-se-1/importar.py (ORDEM/nomes de fase de 2022)",
     FN.format('F95366F11E73D441574A1880B40236B8'), 'baixa'),
    ('A vice (edições sem jogos)', '1962-1967; 1983', 'Vasco-SE; Sergipe; Santa Cruz (Estância); América-SE; Confiança; Estanciano',
     "sem vice: 1962-1967 'vice indefinido: só a Wikipédia dá'; 1983 SEM_VICE (a página dá o Itabaiana 2º, a Wikipédia o "
     "Estanciano)",
     "o campeoesdofutebol.com.br (que cita a Federação Sergipana) dá os mesmos vices da Wikipédia pt: 1962 Vasco, 1963 "
     "Sergipe, 1964 Santa Cruz, 1965 América, 1966 Confiança, 1967 Confiança, 1983 Estanciano | SUGESTÃO: se o Guilherme "
     f"aceitar a fonte (BRSE1-D1), vice por 2 fontes; fonte: {CDF}; mexer em: coleta/bra-se-1/importar.py (PODIO_SEM_JOGOS, "
     "OBS_EDICAO, SEM_VICE['1983'])", CDF, 'baixa'),
    ('C jogos que faltam', '1955', 'Sergipe; Santa Cruz (Estância)',
     "1955 só com o pódio (sem página da RSSSF)",
     "o Futebol Nacional ('Finalizado e sem pendências') tem os 3 jogos da final: 1955-12-16 Sergipe 1-2 Santa Cruz, "
     "1955-12-25 Sergipe 2-1 Santa Cruz, 1956-01-14 Sergipe 2-1 Santa Cruz | SUGESTÃO: os 3 jogos pela D-60 (só a final; "
     f"dizer no escopo); fonte: {FN.format('B3AB4A5AA430AAE54733344862A64CA1')}; mexer em: coleta/bra-se-1/edicoes.py "
     "(FUTEBOL_NACIONAL) e importar.py", FN.format('B3AB4A5AA430AAE54733344862A64CA1'), 'baixa'),
    ('E clubes (cidade de época)', '1943-2008', 'Pirambu',
     "um cadastro 'Pirambu' (cidade Pirambu) para o Olímpico FC de Aracaju (1943-1992, 2000; campeão de 1946 e 1947), de "
     "Itabi (1996), de Carmópolis e Lagarto (1997) e o Olímpico Pirambu (2006-2008)",
     "Wikipédia pt: Siqueira Campos FC (1931) -> Olímpico FC (1939), Aracaju; 1996 Itabi; 1997 Carmópolis e, no meio do "
     "torneio, Lagarto; rebaixado; volta em 2000; hoje em Pirambu. A identidade está certa (D-29 a: mudança de cidade = "
     "mesmo clube), mas a regra pede a cidade de cada época na observação | SUGESTÃO: observação do clube com as cidades "
     f"(Aracaju até 1995 e em 2000, Itabi 1996, Carmópolis/Lagarto 1997, Pirambu desde 2006); nome de época 'Olímpico' até "
     f"2000 (D-03); fonte: {WP.format('Olímpico_Pirambu_Futebol_Clube')}; mexer em: coleta/bra-se-1/importar.py (_anos do 15728)",
     WP.format('Olímpico_Pirambu_Futebol_Clube'), 'baixa'),
    ('D artilheiros (D-75)', '1918; 1922; 1939; 1944; 1955; 2013; 2021-2024', '',
     "sem artilheiro nesses anos (46 dos anos com artilheiro batem com o Futebol Nacional)",
     "o Futebol Nacional dá: 2021 Felipe Alves (Lagarto) 7; 2022 Renan Gorne (Confiança) 11; 2023 Neto Oliveira (Falcon) 6; "
     "2024 Gustavo Schutz (Itabaiana) 8; 1922 Alcides Oliveira 8; 1939 Antenor, Charuto e Vavá 8; 1955 Nilson 4 | SUGESTÃO: "
     f"só com uma 2ª fonte (D-75: Wikipédia de cada edição); fonte: {FNR}; mexer em: coleta/bra-se-1/importar.py "
     "(artilheiros)", FNR, 'baixa'),
    ('A edições (anos)', '1943-1961; 1968; 1971; 1974; 1978', '',
     "ano_fim = ano_inicio, mas 214 jogos caem no ano seguinte (ex.: 1960 com 38 jogos em 1961, 1978 com 46 em 1979)",
     f"datas das páginas e do Futebol Nacional | SUGESTÃO: ano_fim do último jogo; fonte: {RS.format(1960)}; mexer em: "
     "coleta/bra-se-1/pacote.py (ano_fim)", RS.format(1960), 'baixa'),
    ('F competição (texto)', '', '',
     "competicao.json: observacao do Potiguar ('1ª divisão do Rio Grande do Norte ... Título dividido em 1925 (Alecrim e "
     "ABC)')",
     "texto do bra-rn-1 copiado (o mesmo no bra-ma-1, BRMA1-013) | SUGESTÃO: texto do Sergipano (1918 a 2026; título "
     "dividido em 1982; 2000 com nota); fonte: data/coleta/bra-rn-1/pacote/competicao.json; mexer em: "
     "coleta/bra-se-1/pacote.py ('observacao')", 'data/coleta/bra-se-1/pacote/competicao.json', 'baixa'),
]
NAO = [
    ('E clubes (identidade, D-29 a)', '1997; 1998', 'Pirambu (Olímpico FC); Lagartense',
     "1997 'Olímpico-Car' e 'Olímpico-Lag' no 15728 (Pirambu, o Olímpico FC de 1996, de Itabi); o 'Olimpico Lagartense' "
     "campeão de 1998 no 3323 (Lagartense), separados",
     "Wikipédia pt 'Olímpico Pirambu Futebol Clube': em 1997 foi para Carmópolis e, no meio do torneio, para Lagarto, "
     "terminou em último, foi rebaixado e voltou em 2000 (o cabeçalho de 2000 da RSSSF: 'OLÍMPICO Futebol Clube (Aracaju)'); "
     "Wikipédia pt 'Atlético Clube Lagartense': fundado em 11/08/1992, entrou na 1ª divisão em 1998 na vaga do Gararu e foi "
     "campeão em 1998; os dois jogam o mesmo estadual em 2000 e 2006-2007. Nenhuma fonte liga o Olímpico ao título de 1998 "
     f"(caso Pas Hamedan: separados) | conferido: como está; fonte: {WP.format('Atlético_Clube_Lagartense')}; "
     f"{WP.format('Olímpico_Pirambu_Futebol_Clube')}; {RS.format(2000)}", WP.format('Atlético_Clube_Lagartense')),
    ('A campeões', 'todas (103)', '',
     "campeões das 103 edições (1946 e 1947 com o nome do cadastro, 'Pirambu')",
     "Futebol Nacional 100/103 e campeoesdofutebol 100/103 (as diferenças são 1946 e 1947 'Olímpico' = o Pirambu do pacote, "
     "e 2000 sub judice, com nota pela decisão do Guilherme de 22/12); Wikipédia en 99/101 | conferido",
     CDF),
    ('C jogos (fonte com erro)', '1976', '',
     "1976 do pacote com o Lagarto EC",
     "o Futebol Nacional de 1976 troca nomes (o Lagarto aparece como 'Santa Cruz' e 'Confiança'; há 'Confiança 3x0 Confiança' "
     "em 23/06): as 35 diferenças de 1976 são do FN | limite da fonte, sem correção", FN.format('59C87E8F36F69D229CC33FFCDB53679A')),
]
saida = Path(sys.argv[1]) / 'achados_BRSE1.csv'
with open(saida, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    i = 0
    for item, ed, cl, pac, fd, fonte, grav in L:
        i += 1
        w.writerow([f'BRSE1-{i:03d}', C, item, ed, cl, 'PACOTE (não está no banco nem no site): ' + pac, fd, fonte, grav, 'coleta-brasil', 'aberto'])
    for item, ed, cl, pac, fd, fonte in NAO:
        i += 1
        w.writerow([f'BRSE1-{i:03d}', C, item, ed, cl, 'PACOTE: ' + pac, fd, fonte, 'baixa', 'coleta-brasil', 'nao-e-erro'])
print(saida)
