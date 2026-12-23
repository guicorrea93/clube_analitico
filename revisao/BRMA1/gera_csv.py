"""Revisão BRMA1 (23/12/2026): grava SCRATCH/RC6/achados_BRMA1.csv (primeira revisão do Maranhense, bra-ma-1, pacote de
dbab141b). Uso (raiz): python -I revisao/BRMA1/gera_csv.py <SCRATCH>"""
import csv, sys
from pathlib import Path

C = 'bra-ma-1'
RS = 'https://www.rsssfbrasil.com/tablesfq/ma{}.htm'
FNR = ('https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name='
       '40BB76BAA72B75D2F7EAC21ECFDA62D541FE189105AADEF2244DF3E2A9B40A36&state=MA&country=BR')
FN = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={}&lang=pt-br'
CDF = 'https://www.campeoesdofutebol.com.br/maranhao.html'
BOLA = 'https://www.bolanaarea.com/estaduais_ma_{}.htm'
L = [
    ('A vice', '1980', 'Moto Club; Maranhão',
     "vice Moto Club (edicoes.csv) e Moto Club 2º na classificação; a fase '3º Turno - Final' junta a final do 3º turno "
     "(26/11 Sampaio 1-0 Moto) com o triangular final (28-30/11: Maranhão 1-0 Moto, Sampaio 1-0 Maranhão, Moto 1-1 Sampaio)",
     "a página tem a FINAL STAGE à parte: Sampaio 3 pts, Maranhão 2, Moto 1, e a 'Final standings' dá 2.Maranhão ('Final "
     "stage 2nd place; Taça de Prata 1981') e 3.Moto Club; o resumo do Futebol Nacional e o campeoesdofutebol/Bola n@ Área "
     "dão vice Maranhão (só a Wikipédia dá o Moto) | SUGESTÃO: vice Maranhão, 2º Maranhão e 3º Moto Club; fase 'Fase final' "
     f"(triangular) separada do '3º Turno - Final'; fonte: {RS.format(1980)} (FINAL STAGE e Final standings); {FNR}; {CDF}; "
     "mexer em: coleta/bra-ma-1/rsssf_ma1.py (título 'FINAL STAGE' vira fase própria) e importar.py (ORDEM/TURNO_ALCANCE; "
     "VICE_PELA_TABELA['1980'] se a regra da Wikipédia insistir)", RS.format(1980), 'alta'),
    ('B fases / classificação', '1977', 'São José (São Luís); Maranhão; Sampaio Corrêa',
     "'4º Turno' com 43 jogos de 22/06 a 01/10 (junta a 'Fifth Stage', 28 jogos, e a 'Final Phase', 15 jogos); o desempate "
     "do grupo A do 2º turno dentro do '2º Turno Grupo A'; classificação: 3º Sampaio, 4º Maranhão, 8º São José",
     "a página tem 'Fifth Stage' e 'Final Phase' (6 clubes, com pontos de bônus: 1 Moto, 2 Bacabal, 3 Maranhão, 4 Sampaio, 5 "
     "Ferroviário, 6 São José) e 'Group A Tiebreaker' | SUGESTÃO: fases '5º Turno', 'Fase final' e '2º Turno - Desempate'; "
     f"classificação pela fase final (D-02): 3º Maranhão, 4º Sampaio, 6º São José; fonte: {RS.format(1977)}; mexer em: "
     "coleta/bra-ma-1/rsssf_ma1.py (títulos 'Fifth Stage', 'Final Phase', 'Group A Tiebreaker') e importar.py (ORDEM)",
     RS.format(1977), 'media'),
    ('B punições', '1988; 1996; 2010; 2012; 2024', 'Tocantins-MA; Tuntum; outros',
     "nenhuma punição no pacote (ajuste_pontos 0 em todas as linhas; importar.py: 'ajustes = {}'); 2024: Tuntum 5º com 19 "
     "pontos (5V 4E)",
     "as páginas dão: 1988 'Tocantins lost 10 points' (jogadores irregulares); 1996 '* Lost 5 points for using an ineligible "
     "player against Maranhão AC'; 2010 'o Bacabal não compareceu e perdeu 6 pontos'; 2012 '6 points deducted' e '3 points "
     "deducted'; 2024 '6.Tuntum 14 -6 5 4 5 19-23 13' (escalou Wadson irregular, perdeu 6 pontos em 18/04) | SUGESTÃO: "
     "ajuste_pontos pela página (2024: Tuntum -6, 13 pontos, 6º atrás do Pinheiro); fonte: "
     f"{RS.format(1988)}, {RS.format(1996)}, {RS.format(2010)}, {RS.format(2012)}, {RS.format(2024)}; mexer em: "
     "coleta/bra-ma-1/importar.py (dicionário de punições por edição no lugar de 'ajustes = {}'; mesmo defeito nos 27 "
     "estaduais)", RS.format(2024), 'media'),
    ('C jogos que faltam', '1975', 'Sampaio Corrêa; Ferroviário-MA; Moto Club',
     "42 jogos (dois turnos); a fase final não existe (o 'FINAL STAGE:' da página está vazio)",
     "o Futebol Nacional tem a Fase Final: 07/08/1975 Sampaio Corrêa 1-0 Ferroviário [Acir 89], 10/08 Ferroviário 1-0 Moto "
     "Club [Gojobinha 55], 13/08 Sampaio Corrêa 1-0 Moto Club [Acir 73] | SUGESTÃO: incluir os 3 jogos como 'Fase final' "
     f"(D-60); fonte: {FN.format('790ECF524F7EA7315E7CA8B7DBF8D31D')}; mexer em: coleta/bra-ma-1/importar.py "
     "(completar pelo futebol_nacional, como em FUTEBOL_NACIONAL)", FN.format('790ECF524F7EA7315E7CA8B7DBF8D31D'), 'media'),
    ('C datas, placares e mando', '1982; 2005; 2008', 'vários',
     "2005-01-05 Imperatriz 1-1 Sampaio (2º turno); 2005-04-15 Maranhão 1-2 Moto e 2005-04-18 Moto 1-0 Maranhão; "
     "2005-05-08 Santa Inês 3-2 Sampaio Corrêa; 2008-06-29 Chapadinha 1-3 São José e Nacional 1-1 Imperatriz; 2008-09-07 "
     "Chapadinha 0-0 Nacional; 2008-09-21 Imperatriz 2-3 São José, Itinga 0-1 Sampaio, Moto 1-1 Maranhão, Nacional 1-0 "
     "Bacabal (5 clubes com 2 jogos em 21/09); fase final 2008: 14/08 Moto 1-2 Sampaio e 28/08 Sampaio 1-2 Moto; 1982 "
     "(3º turno) Tocantins x Expressinho em 1981-11-23",
     "Futebol Nacional e Bola n@ Área concordam entre si: 2005-05-05; 2005-04-14 e 04-17; 2005-05-08 Santa Inês 3-2 MOTO "
     "CLUB; 2008-06-28; 2008-09-06 (Bola 09-04); 2008-09-28 nos 4 jogos; 14/08 Sampaio 1-2 Moto e 28/08 Moto 1-2 Sampaio "
     "(no pacote o vencedor de cada jogo está trocado); 1982: a página escreve '23.11.1981' entre 21.11.1982 e 24.11.1982 | "
     f"SUGESTÃO: as datas, o adversário e o mando das fontes; fonte: {FN.format('91FDF3B4D3139E0D2B5A006A9BDC4E90')}, "
     f"{FN.format('3212ADBC6196ECE5C5CF14A064A3758B')}, {BOLA.format(2005)}, {BOLA.format(2008)}, {RS.format(1982)}; mexer em: "
     "data/coleta/bra-ma-1/datas_corrigidas.csv e coleta/bra-ma-1/rsssf_ma1.py (_POR_PAGINA); lista em "
     "revisao/BRMA1/tres_fontes.txt", FN.format('3212ADBC6196ECE5C5CF14A064A3758B'), 'media'),
    ('B classificação', '1999', 'Pindaré; Açailândia; Imperatriz; Lago Verde',
     "Pindaré 12º (último) com 32 pontos (9V 5E 9D), atrás de Açailândia (15), Imperatriz (19) e Lago Verde (22), que jogaram "
     "as mesmas fases (Primeira, Segunda, Repescagem); a 'Repescagem' (grupos F e G de março) vem depois da 'Segunda fase'",
     "a página divide em 'First Round - First Phase', 'First Round - Second Phase' (grupo E e 'Repescagem' F/G, em paralelo) "
     "e as fases seguintes; com as mesmas fases, a ordem sai dos pontos (D-02) | SUGESTÃO: refazer as fases de 1999 pela "
     f"página (a Repescagem é do 1º turno) e recalcular; fonte: {RS.format(1999)}; mexer em: coleta/bra-ma-1/rsssf_ma1.py e "
     "importar.py (ORDEM/FORA_DO_ALCANCE de 'Repescagem')", RS.format(1999), 'media'),
    ('A vice', '1927; 1928', 'Sampaio Corrêa; Luso Brasileiro-MA',
     "sem vice: OBS_EDICAO 'vice indefinido: só a Wikipédia dá (Sampaio Corrêa)' e '(Luso Brasileiro)'",
     "o resumo do Futebol Nacional tem duas linhas nesses anos: '1927 (FMS)' (não concluído) e '1927 (AMEA)' Luso Brasileiro / "
     "vice Sampaio Corrêa; '1928 (AMEA)' Vasco da Gama / vice Luso Brasileiro; a coleta leu a linha sem campeão. 1927 tem "
     "ainda campeoesdofutebol e Bola n@ Área (Sampaio) | SUGESTÃO: vice 1927 Sampaio Corrêa e 1928 Luso Brasileiro-MA "
     f"(Wikipédia + Futebol Nacional); fonte: {FNR}; {CDF}; mexer em: coleta/bra-ma-1/importar.py (leitura do resumo do FN: "
     "usar a linha com campeão quando o ano se repete; PODIO_SEM_JOGOS/OBS_EDICAO)", FNR, 'media'),
    ('A vice (edições sem jogos)', '1941; 1944; 1946; 1955', 'Sampaio Corrêa; Maranhão',
     "sem vice (OBS_EDICAO: Wikipédia e Futebol Nacional divergem)",
     "o campeoesdofutebol.com.br (pesquisa de Sidney Barbosa, Sandro Vieira e Manuel Amaral; a Bola n@ Área repete) desempata: "
     "1941 Sampaio Corrêa (= FN), 1944 Sampaio Corrêa (= FN), 1946 Maranhão (= FN), 1955 Sampaio Corrêa (= Wikipédia) | "
     f"SUGESTÃO: se o Guilherme aceitar a fonte (BRMA1-D1), vice por 2 fontes; fonte: {CDF}; {FNR}; mexer em: "
     "coleta/bra-ma-1/importar.py (PODIO_SEM_JOGOS e OBS_EDICAO)", CDF, 'baixa'),
    ('E clubes (identidade)', '1930; 1933-1935', 'Sírio-MA; Syrio Brasileiro',
     "dois cadastros: 'Sírio-MA' (campeão de 1930, São Luís) e 'Syrio Brasileiro' (1933-1935, sem cidade); a coleta: 'sem "
     "fonte que os junte'",
     "o resumo do Futebol Nacional chama o campeão de 1930 de 'Sírio Brasileiro' e os jogos de 1933-1935 têm 'Syrio "
     "Brasileiro'; o campeoesdofutebol credita o escudo do 'SC Sirio' ao 'Sírio Brasileiro' | SUGESTÃO: juntar num cadastro "
     f"(D-29 a, troca só de grafia), se o Guilherme aceitar (BRMA1-D2); fonte: {FNR}; {CDF}; mexer em: "
     "coleta/bra-ma-1/clubes_ma1.py / importar.py (_nomes do Sírio)", FNR, 'media'),
    ('C W.O. (D-59)', '1996; 2001', 'Caxiense; Bacabal; Sampaio Corrêa',
     "3 jogos 'awd' com gols: 1996-04-07 Caxiense 1-0 Expressinho; 1996-07-27 Coroatá 0-1 Bacabal ('resultado 0-1 dado no "
     "tribunal'); 2001-06-06 Viana 0-1 Sampaio Corrêa ('awarded 0-1'); a observação do de 1996 traz lixo ('Round 2 ... road "
     "to Caxias')",
     f"D-59: W.O. dos estaduais sem gols (os outros 11 'awd' do pacote estão sem gols) | SUGESTÃO: 'awd' sem gols nos 3; "
     f"observação limpa; fonte: docs/revisao/decisoes-guilherme.md (D-59); {RS.format(1996)}; {RS.format(2001)}; mexer em: "
     "coleta/bra-ma-1/rsssf_ma1.py (placar 'awarded 1-0' -> awd)", RS.format(1996), 'baixa'),
    ('D artilheiros (D-75)', '1953; 1967; 2017; 2020; 1990; 2025; 2026', '',
     "1953 Henrique Santos 13 (só a matops; Wikipédia Quarentinha 13, FN Juvenal 16); 1967 Ferreirinha 8; 2017 Ulisses 14; "
     "2020 Ancelmo e Índio Potiguar 5; sem artilheiro em 1990, 2025 e 2026",
     "Futebol Nacional: 1967 Ferreirinha 9; 2017 Ulisses 15; 2020 Índio Potiguar e Alexsandro (Pinheiro) 6; 1990 Bacabal "
     "(Sampaio) 19; 2025 Papel (Imperatriz) 8; 2026 Jean e Emerson Carioca 5. 90 de 93 anos batem com o FN | SUGESTÃO: "
     f"1953 sem artilheiro (três fontes, três nomes: D-75); os outros só com uma 2ª fonte; fonte: {FNR}; mexer em: "
     "coleta/bra-ma-1/importar.py (artilheiros)", FNR, 'baixa'),
    ('A edições (anos)', '1935; 1947; 1962; 1978; 1990', '',
     "ano_fim = ano_inicio, mas há jogos no ano seguinte: 1935 (7 em 1936), 1947 (2 em 1948), 1962 (16 em 1963), 1978 (32 "
     "em mar-mai/1979), 1990 (5 em 1991)",
     f"datas das páginas (ex.: 1978 '4. 3.1979' a '... 5.1979') | SUGESTÃO: ano_fim do último jogo; fonte: {RS.format(1978)}; "
     "mexer em: coleta/bra-ma-1/pacote.py (ano_fim)", RS.format(1978), 'baixa'),
    ('F competição (texto)', '', '',
     "competicao.json: observacao '1ª divisão do Rio Grande do Norte, de 1919 a 2026 (sem 1918...). Título dividido em 1925 "
     "(Alecrim e ABC)' (texto do Potiguar); a ficha (documentacao/bra-ma-1.md, seção 1) repete",
     "é o texto do bra-rn-1; o mesmo erro está no bra-pb-1 (já no banco: competicao.observacao), bra-se-1, bra-ms-1 e "
     "bra-rr-1 | SUGESTÃO: 'Campeonato Maranhense, 1ª divisão do Maranhão, de 1918 a 2026...'; fonte: "
     "data/coleta/bra-rn-1/pacote/competicao.json; mexer em: coleta/bra-ma-1/pacote.py (linha 78, 'observacao')",
     'data/coleta/bra-ma-1/pacote/competicao.json', 'baixa'),
    ('C jogos (uma fonte só)', '2000', 'Lago Verde; Moto Club; Maranhão',
     "2000-05-02 Lago Verde 2-0 Expressinho; 2000-06-07 Moto Club 1-2 Maranhão; FN tem 4 jogos de 17-18/06 (2º turno) sem par",
     "Futebol Nacional: 2000-05-02 Boa Vontade 0-2 Expressinho; 2000-06-07 Maranhão 3-1 Moto Club; 17/06 Expressinho 1-2 "
     "Viana, 18/06 Açailândia 1-1 Ferroviário, Bacabal 3-3 Pindaré, Boa Vontade 0-2 Americano (o FN de 2000 é 'com "
     f"pendências') | SUGESTÃO: conferir com o ogol/imprensa antes de mexer; fonte: {FN.format('ADFF467882D98FA72E78956069330418')}; "
     "mexer em: coleta/bra-ma-1/rsssf_ma1.py (_POR_PAGINA), se confirmar", FN.format('ADFF467882D98FA72E78956069330418'), 'baixa'),
    ('C datas (Leg [data])', '1997', 'Moto Club; Sampaio Corrêa',
     "3 jogos da final de 1997 sem data",
     "a página dá 'First Leg [Dec 7]' Moto Clube 1-0 Sampaio Correa e 'Second Leg [Dec 10]'... (o leitor não lê a data no "
     f"título 'First Leg [..]') | SUGESTÃO: datas da página; fonte: {RS.format(1997)}; mexer em: coleta/comum/rsssf.py "
     "(IGNORAR_TITULO descarta 'first leg' com a data; o mesmo defeito do Sergipano, BRSE1-006)", RS.format(1997), 'baixa'),
    ('E clubes (homônimo no banco)', '', 'Moto Club; Moto Club de Cobija',
     "o Moto Club (São Luís) do pacote é o cadastro 150 do banco (Séries A-D e Copa do Brasil): certo. Mas o Moto Club de "
     "Cobija (9636, bol-2) tem 'Moto Club' como nome de época (clube_nome: rsssf, 2021-2024)",
     "o painel junta clubes pelo nome; com o Maranhense carregado, 'Moto Club' passa a ter centenas de jogos nos dois | "
     "SUGESTÃO: conferir no painel depois da carga que o 'Moto Club' de Cobija não aparece com o nome do de São Luís (ou "
     "exibir 'Moto Club de Cobija'); também: o Maranhão tem cidade 'São Luis' sem acento (banco 143 e pacote); fonte: "
     "db/futebol.db (clube_nome de 9636 e 150); mexer em: carregador (nomes de época) / painel", 'db/futebol.db', 'baixa'),
]
saida = Path(sys.argv[1]) / 'achados_BRMA1.csv'
with open(saida, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for i, (item, ed, cl, pac, fonte_diz, fonte, grav) in enumerate(L, 1):
        qc = 'banco-painel' if item.startswith('E clubes (homônimo') else 'coleta-brasil'
        w.writerow([f'BRMA1-{i:03d}', C, item, ed, cl, 'PACOTE (não está no banco nem no site): ' + pac, fonte_diz, fonte, grav, qc, 'aberto'])
    n = len(L)
    w.writerow([f'BRMA1-{n + 1:03d}', C, 'A campeões', 'todas (105)', '',
                'PACOTE: campeões das 105 edições; 1977 vice Bacabal; 2024 sem os 4 jogos anulados (Tuntum, final de 16/04)',
                'campeoesdofutebol 105/105, Futebol Nacional 105/105, Wikipédia en 103/103, Bola n@ Área 103/103; 1977: a '
                '"Final Phase" da página dá 2.Bacabal (= FN e Wikipédia); 2024: a página e o FN marcam os jogos como '
                '"Cancelled" | conferido, sem correção', CDF, 'baixa', 'coleta-brasil', 'nao-e-erro'])
print(saida)
