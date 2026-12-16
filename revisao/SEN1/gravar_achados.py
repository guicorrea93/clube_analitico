"""Revisão SEN1: grava SCRATCH/RC6/achados_SEN1.csv (achados da 1ª revisão da sen-1, 16/12/2026; pacote do commit ecd6e9c8).
Uso (raiz): python -I revisao/SEN1/gravar_achados.py <arquivo_csv>"""
import csv, sys

R = 'https://www.rsssf.org/tabless/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football'
SW = 'https://www.soccerway.com/senegal/ligue-1-'
C = 'sen-1'

# (item, edição, clube, o que está no pacote, prova | SUGESTÃO ..., fonte, gravidade, quem corrige, situação)
A = [
    # 001
    ('B rebaixados (faltam)', '1993/94; 1996',
     'US Ouakam; ASC Mbosse; Dial Diop SC; Casa Sports; ASC Niayes; ASFA; ETICS de Mboro; US Gorée',
     '8 rebaixados sem a marca: 1993/94 US Ouakam e ASC Mbosse (grupo A), Dial Diop SC e Casa Sports (grupo B); 1996 ASC '
     'Niayes e ASFA (grupo A), ETICS de Mboro e US Gorée (grupo B). Nenhum joga a edição seguinte do pacote (o US Ouakam '
     'volta em 1995 como ESO, a fusão com a SOTRAC)',
     'RSSSF sene94 l.73-83 "Relegated: Group A US Ouakam (Grand Dakar) and ASC Mbosse (Kaolack) ... Group B Dial Diop SC '
     '(Dakar) and Casa Sport (Ziguinchor)"; sene96 l.240-245 "Relegated: Group A ASC Niayes (Pikine) and ASFA (Dakar). '
     'Group B ETICS (Mboro) and US Gorée". 2ª fonte para 1996: Wikipédia fr "Championnat du Sénégal de football 1996", '
     'Tableau d\'honneur (relégué1..4 = os mesmos 4). As outras 29 temporadas com rebaixados batem com a fr '
     '(revisao/SEN1/fr_relegues.txt). É o LBY1-001 (a marca só sai da palavra "Relegated" na linha da tabela; aqui a lista '
     '"Relegated:" vem embaixo, por grupo) | SUGESTÃO: marcar "rebaixado" nos 8 (1993/94 depende do SEN1-002: os 4 '
     'entram no fim da classificação incompleta); fonte: https://www.rsssf.org/tabless/sene94.html , '
     'https://www.rsssf.org/tabless/sene96.html ; mexer em: coleta/sen-1/importar.py (SITUACAO_FIXA["1993/94"] e '
     '["1996"]) ou, melhor, no conserto comum do LBY1-001 em coleta/comum-africa/rsssf_africa.py (ler "Relegated:" seguido '
     'de lista por grupo)',
     R + 'sene96.html', 'alta', 'coleta-africa', 'aberto'),
    # 002
    ('B classificação (inventada)', '1993/94', 'todos os 20',
     'classificação de 20 linhas "calculada com os jogos que a página traz": 11 jogos (a 1ª rodada e a final). Do 3º ao 20º '
     'as posições saem de 1 jogo cada: AS Douanes 3º, ASC Jeanne d\'Arc 4º, SOTRAC 5º ... US Ouakam 20º; os rebaixados '
     'Mbosse e Casa ficam em 8º e 10º',
     'RSSSF sene94: "Round 1 [Dec 19] ... No more data." e só "Winners Poule A: ASC Ndiambour; Winners Poule B: US Rail", '
     'a final e a lista dos rebaixados; não há tabela. A coleta faz o mesmo em outras ligas com SO_CAMPEAO (importar.py, '
     '"edição com tão poucos jogos que a classificação calculada não diz nada"), aqui vazio | SUGESTÃO: classificação '
     'incompleta, como a D-142 A (BOT1-003): 1º ASEC Ndiambour (campeão), 2º US Rail (vice, perdeu a final nos pênaltis), '
     'e no fim, sem números, os 4 rebaixados do SEN1-001 (17º a 20º); sem posição para os outros 14 (ou só o campeão e o '
     'vice); fonte: https://www.rsssf.org/tabless/sene94.html ; mexer em: coleta/sen-1/importar.py (SO_CAMPEAO["1993/94"] '
     'ou uma classificação incompleta própria; edicoes.py _POR["1993/94"])',
     R + 'sene94.html', 'alta', 'coleta-africa', 'aberto'),
    # 003
    ('B pontos por vitória', '1991/92', 'todos os 16',
     'pontos_vitoria = 3 e "ajuste_pontos" de -3 a -15 em todos os 16 clubes (ASEC Ndiambour -14, ASC Jeanne d\'Arc -15, '
     'Port Autonome -12 ...); a ficha os lista como "Ajustes de pontos" (punições) e o painel os mostraria assim',
     'a tabela da RSSSF conta 2 pontos por vitória: ASEC Ndiambour 14-13-3 = 41 (2x14+13), Jeanne d\'Arc 15-9-6 = 39, US '
     'Gorée 4-10-16 = 18; cada "ajuste" é igual a menos o número de vitórias. A Wikipédia fr "Championnat du Sénégal de '
     'football 1991-1992": "Victoire : 2 points" (e "Victoire : 3 points" a partir de 1992-1993). O edicoes.py troca para '
     '3-1-0 a partir de ano_inicio 1991 | SUGESTÃO: 2-1-0 em 1991/92 (ajuste 0 em todos); 3-1-0 desde 1992/93; fonte: '
     'https://www.rsssf.org/tabless/sene92.html ; https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_1991-1992 ; '
     'mexer em: coleta/sen-1/edicoes.py ("if _x.ano_inicio <= 1990" -> 1991) e o texto "3-1-0 desde 1991/92" do docstring',
     R + 'sene92.html', 'media', 'coleta-africa', 'aberto'),
    # 004
    ('B classificação (tabela publicada não lida)', '2019/20',
     "ASC Jaraaf; AS Douanes de Dakar; Diambars; ASEC Ndiambour; Génération Foot; ASC Niary Tally",
     'classificação "calculada (fora das tabelas publicadas)": 2º AS Douanes e 3º ASC Jaraaf (os dois com 21 pontos e saldo '
     '+3), 10º ASEC Ndiambour e 11º Diambars (14), 12º ASC Niary Tally e 13º Génération Foot (13). A conferência diz '
     '"sem tabela para conferir"',
     'RSSSF sene2020 l.22 "Halfway Table (and at abandonment)": 2.ASC Jaraaf, 3.AS des Douanes, 10.Diambars de Saly, '
     '11.ASEC Ndiambour, 12.Génération Foot, 13.ASC Niary Tally (os números são os mesmos do pacote). A Wikipédia fr '
     '2019-2020 dá a mesma ordem no topo (Jaraaf 2º, Douanes 3º) | SUGESTÃO: usar a tabela da página (a ordem oficial); '
     'fonte: https://www.rsssf.org/tabless/sene2020.html ; mexer em: coleta/sen-1/importar.py (TABELAS_CLASS["2019/20"] = '
     '["sene2020:22"]) ou o leitor de títulos de tabela ("Halfway Table (and at abandonment)" é a tabela final)',
     R + 'sene2020.html', 'media', 'coleta-africa', 'aberto'),
    # 005
    ('C placar (decisão revogada)', '2023/24; 2025/26', 'ASC Jaraaf; Stade de Mbour; Guédiawaye FC; Sonacos',
     '2 jogos com o placar de uma decisão que caiu: 2023/24 ASC Jaraaf 0-3 Stade de Mbour (30/12/2023, "awd"); 2025/26 '
     'Guédiawaye FC 0-2 Sonacos (30/11/2025, "awd"). Por isso a tabela dos 4 clubes não fecha (conferência: "provável '
     'jogo da diferença")',
     'sene2024 l.157 "Jaraaf 2-2 Stade Mbour [awarded 0-3 in May(!), award revoked in June]"; sene2026 l.102 "Guédiawaye '
     '1-2 Sonacos [abandoned at 1-2 in injury time ...; initially awarded 0-2; on appeal the original result stood]". Com '
     '2-2 e 1-2 as tabelas da página fecham: Jaraaf 10-12-4 28-18 e Mbour 4-14-8 20-23 (sene2024 l.30); Guédiawaye GP 29 '
     'e Sonacos GC 39 (sene2026 l.28). O Soccerway dá Jaraaf x Mbour sem o 0-3 de maio. É o mesmo defeito da frase negada '
     '(LBY1-002): o leitor pega o placar de "awarded" e não vê "revoked"/"stood" | SUGESTÃO: 2023/24 2-2 e 2025/26 1-2, '
     'sem resultado especial, com a nota; fonte: https://www.rsssf.org/tabless/sene2024.html , '
     'https://www.rsssf.org/tabless/sene2026.html ; mexer em: coleta/comum-africa/rsssf_africa.py, oficial() (não usar o '
     'placar dado quando a nota diz "award revoked", "award annulled" ou "original result stood")',
     R + 'sene2024.html', 'media', 'coleta-africa', 'aberto'),
    # 006
    ('C clube errado no jogo', '1999', 'ASEC Ndiambour; ASC Niayes; US Gorée',
     'rodada 24 (05/09/1999): ASEC Ndiambour 0-2 US Gorée. O Ndiambour fica com 27 jogos (2 na rodada 24, também Sonacos '
     '3-0 Ndiambour) e o ASC Niayes com 25; é o 3º Ndiambour x Gorée da temporada (rodadas 2 e 15)',
     'sene99 l.236-243 (rodada 24 sem o Niayes; "Ndiambour 0-2 Gorée" e "Sonacos 3-0 Ndiambour"). Trocando o Ndiambour pelo '
     'Niayes, as duas linhas fecham com a tabela da RSSSF (sene99 l.14) e da Wikipédia fr 1999: Ndiambour 26 13-7-6 27-15 e '
     'Niayes 26 7-12-7 19-21 (hoje 27 13-7-7 27-17 e 25 7-12-6 19-19). O Niayes só tem um jogo com o Gorée (rodada 11, '
     'Gorée 1-1 Niayes) | SUGESTÃO: ASC Niayes 0-2 US Gorée em 05/09/1999 (rodada 24), com a nota do conserto; fonte: '
     'https://www.rsssf.org/tabless/sene99.html ; mexer em: coleta/sen-1/explicacoes.py (CONSERTA_TEXTO sene99:239 '
     '"Ndiambour 0-2 Gorée" -> "Niayes 0-2 Gorée")',
     R + 'sene99.html', 'media', 'coleta-africa', 'aberto'),
    # 007
    ('C datas (cabeçalho sem data ou com texto)', '1993/94; 2008', 'ASEC Ndiambour; US Rail; Guédiawaye FC; CNEPS Excellence; US Gorée; Stade de Mbour',
     '1993/94: a final ASEC Ndiambour 0-0 US Rail (4-3 pên.) com 19/12/1993, a data da rodada 1 (os dois clubes ficam com 2 '
     'jogos no mesmo dia); 2008: Guédiawaye FC 0-1 CNEPS Excellence com 31/07/2008, e o texto do cabeçalho "date? - between '
     'Aug 12 and 22" foi para o gols_texto do jogo de cima (US Gorée 0-0 Stade de Mbour, 31/07), como o "[tba]" do GUI1-007',
     'sene94 l.63-69 "No more data." ... "Championship Final" (sem data); sene08 l.227-229 "Gorée 0-0 Stade Mbour" / '
     '"[date? - between Aug 12 and 22]" / "GFC 0-1 CNEPS [1-2?]". É o BOT1-006 / LBY1-017 (cabeçalho com texto que não zera '
     'a data) | SUGESTÃO: data vazia na final de 1993/94 e no GFC x CNEPS (com a nota "entre 12 e 22/08"); tirar o texto do '
     'Gorée x Mbour; fonte: https://www.rsssf.org/tabless/sene94.html , https://www.rsssf.org/tabless/sene08.html ; '
     'mexer em: coleta/comum-africa/rsssf_africa.py (data_com_texto / cabecalho_sem_dia, conserto comum do BOT1-006)',
     R + 'sene08.html', 'media', 'coleta-africa', 'aberto'),
    # 008
    ('C data (erro da página)', '2009', "ASC Jeanne d'Arc; Casa Sports",
     "rodada 10 do grupo B: ASC Jeanne d'Arc 0-1 Casa Sports com 13/06/2009; o Jeanne d'Arc fica com 2 jogos no mesmo dia "
     "(rodada 7: Jeanne d'Arc 0-0 Sonacos, 13/06)",
     'sene09 l.254-268: a rodada 10 é de 11 a 14/07 ("[Jul 11]", "[Jul 13]", "[Jul 14]", "[Jul 12]") e o último cabeçalho '
     'do grupo B diz "[Jun 13]": erro de digitação de Jul 13 (a rodada 7 é a de 13/06, l.188-197). Não há 3ª fonte (a fr não '
     'tem os jogos; o Soccerway começa em 2010/11) | SUGESTÃO: 2009-07-13, com nota; fonte: '
     'https://www.rsssf.org/tabless/sene09.html ; mexer em: coleta/sen-1/ler_rsssf.py ou explicacoes.py (conserto da data, '
     'com motivo)',
     R + 'sene09.html', 'media', 'coleta-africa', 'aberto'),
    # 009
    ('C mando', '2013', 'ASC Jaraaf; ASC Niary Tally',
     'rodada 24 (10/07/2013): ASC Niary Tally 2-1 ASC Jaraaf (o mesmo mando da rodada 7, 24/02/2013, Niary Tally 1-2 '
     'Jaraaf)',
     'RSSSF sene2013 l.354 "Niary Tally 2-1 Jaraaf" (repete o mando de l.130); ogol (jogo 10227243, '
     'https://www.ogol.com.br/jogo/2013-07-10-asc-jaraaf-ngb-niary-tally/10227243) e Soccerway (2012-2013, rodada 24) dão '
     'ASC Jaraaf 1-2 NGB Niary Tally em 10/07/2013. O Soccerway difere do pacote em mais 2 mandos e 5 placares, mas nesses '
     'o ogol fica com a RSSSF (revisao/SEN1/sw_x_pacote.txt) | SUGESTÃO: ASC Jaraaf 1-2 ASC Niary Tally; fonte: '
     + SW + '2012-2013/results/ ; mexer em: coleta/sen-1/outras_fontes.py ou explicacoes.py (conserto de mando com 2 '
     'fontes)',
     SW + '2012-2013/results/', 'baixa', 'coleta-africa', 'aberto'),
    # 010
    ('B ordem dos eliminados (D-02; como o CIV1-019)', '1995; 2006; 2006/07; 2008; 2009; 2010', 'vários',
     'eliminados dos dois grupos intercalados pela posição no grupo, não pelos pontos: 1995 6º Douanes 24 antes do 7º '
     'ETICS 25, 10º Sonacos 20 < 11º ASFA 21; 2006 6º Guédiawaye 20 antes do 7º Jeanne d\'Arc 26; 2006/07 12º Gorée 16 < '
     '13º Ndiambour 17, 14º DUC 10 < 15º Port 17, 16º Renaissance 10 < 17º HLM 13; 2008 16º DUC 14 < 17º Thiès FC 17; 2009 '
     '4º Jaraaf 24 < 5º Gorée 28, 6º HLM 24 < 7º Guédiawaye 25, 10º Saloum 18 < 11º Douanes 20; 2010 8º Gorée 22 < 9º '
     'Jeanne d\'Arc 23, 12º CSS 18 < 13º Linguère 20, 16º Port 13 < 17º Saloum 14',
     'D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; lista em '
     'revisao/SEN1/varredura.txt ("pontos fora de ordem"; o 2008 4º HLM x 5º Mbour está certo: o HLM jogou o 3º lugar). '
     'Herdado: CIV1-019 / LBY1-016 / GUI1-010 | SUGESTÃO: dentro da mesma fase, pontos, saldo e gols pró; fonte: '
     'docs/revisao/decisoes-guilherme.md (D-02); mexer em: coleta/sen-1/importar.py (classificacao: "os clubes que faltam '
     'vêm depois, pela posição no grupo e pelos pontos") — o mesmo conserto do CIV1-019',
     R + 'sene09.html', 'baixa', 'coleta-africa', 'aberto'),
    # 011
    ('C resultado especial (bt/lt como W.O.)', '1991/92; 1992/93; 1995; 1996; 1997; 2003/04; 2010', '137 jogos',
     '137 jogos com só o vencedor ("bt"/"lt") gravados com resultado_especial "wo": 61 em 1991/92, 17 em 1992/93, 16 em '
     '1995, 33 em 1996, 4 em 1997, 4 em 2003/04, 2 em 2010; o relatório diz "W.O./pontos para o mandante"',
     'a RSSSF usa "bt"/"lt" para vitória com placar desconhecido, não W.O. (ex.: sene92 l.65 "Douane  w-l  Damel  [bt]"). É o '
     'CIV1-014 / GUI1-011 / BOT1-012 | SUGESTÃO: o código de "vitória sem placar" que o conserto do CIV1-014 criar; fonte: '
     'https://www.rsssf.org/tabless/sene92.html ; mexer em: coleta/sen-1/importar.py, especial() e '
     'coleta/comum-africa/rsssf_africa.py (so_vencedor)',
     R + 'sene92.html', 'baixa', 'coleta-africa', 'aberto'),
    # 012
    ('C rodada herdada (mata-mata)', '1993/94; 1995; 1996; 2008; 2009; 2010', '',
     'finais e jogo do 3º lugar com a rodada da 1ª fase: 1993/94 final rodada 1; 1995 final 18; 1996 final 14; 2008 3º '
     'lugar e final 18; 2009 final 18; 2010 final 18',
     'as páginas não dão rodada ao mata-mata ("Championship Final", "Final", "Third Place Match"; sene08 l.508-514, '
     'sene09 l.473, sene2010 l.467). Herdado: CGO1-023 | SUGESTÃO: rodada vazia no mata-mata; fonte: '
     'https://www.rsssf.org/tabless/sene08.html ; mexer em: coleta/comum-africa/rsssf_africa.py (cabeçalho de fase que não '
     'zera a rodada)',
     R + 'sene08.html', 'baixa', 'coleta-africa', 'aberto'),
    # 013
    ('C observação (nota em duas colunas)', '2002/03', "Sonacos; ASC HLM; ASC Jeanne d'Arc; US Rail; AS Douanes de Dakar; Port Autonome",
     'rodada 26 (29/06/2003): Sonacos 2-0 ASC HLM com a observação "as the license showing that name is" e ASC Jeanne '
     'd\'Arc 3-1 US Rail com "unavailable, Douanes will appeal]"; a nota do AS Douanes x Port Autonome termina em '
     '"... formerly known as Jean René Charles Ndiaye;"',
     'sene03 l.309-314: a nota do Douanes x Port corre na coluna da direita, ao lado de 5 jogos. Herdado: RC5-122 | '
     'SUGESTÃO: a nota inteira no Douanes x Port ("... as the license showing that name is unavailable, Douanes will '
     'appeal") e nada nos outros dois; fonte: https://www.rsssf.org/tabless/sene03.html ; mexer em: '
     'coleta/comum-africa/rsssf_africa.py (continuação da nota de várias linhas)',
     R + 'sene03.html', 'baixa', 'coleta-africa', 'aberto'),
    # 014
    ('D artilheiros (D-75)', '2013/14; 2015/16; 2016/17; 2017/18; 2018/19; 2021; 2022/23', 'vários',
     'artilheiros só em 4 temporadas (1991/92, 2000/01, 2002/03, 2003/04: RSSSF + en)',
     'outras temporadas com duas fontes que se conferem: 2013/14 Ibrahima Diop (Jaraaf) 16, 2015/16 Pape Ibnou Ba '
     '(Linguère) 17, 2016/17 Ibrahima Niane (Génération Foot) 19, 2017/18 Amadou Dia Ndiaye (Génération Foot) 16, 2018/19 '
     'Pa Omar Jobe (Ndiambour) 12, 2022/23 Abdoulie Kassama (Casa) 12 (Wikipédia en "Top goalscorers" e fr "Meilleurs '
     'buteurs"; a en escreve "Hassama"); 2021 Jean Louis Barthélémy Diouf (Génération Foot) 12 (RSSSF sene2021 l.354 '
     '"Topscorer" e fr). 2023/24 diverge (en Mbaye Jacques Ndiaye 8, fr Souleymane Cissé 10). Ressalva: a fr pode copiar '
     'a en; 2000 e 2005 a RSSSF dá o nome sem os gols | SUGESTÃO: gravar os 7 pela D-75 (2 fontes), 2023/24 fora; fonte: '
     + FR + '#Meilleurs_buteurs , https://en.wikipedia.org/wiki/Senegal_Premier_League ; mexer em: '
     'coleta/sen-1/wiki_tabelas.py (artilheiros) e importar.py (TOPS: aceitar fr + en e RSSSF + fr)',
     FR, 'baixa', 'coleta-africa', 'aberto'),
    # 015
    ('A nome da época do campeão', '1968; 1979', 'ASC Jaraaf; ASC Police de Dakar',
     '1968: campeão "ASC Jaraaf", sem o nome da época (nomes_fonte do Jaraaf sem "Foyer France"; observação "a RSSSF só '
     'traz o campeão"); 1979: "ASC Police de Dakar" sem o "ASF Police" da lista',
     'senechamp.html: "1968 Foyer France (Dakar)" e "13 ASC Jaraaf (Dakar) [includes Foyer France]"; Wikipédia fr do ASC '
     'Jaraaf: criado em 20/09/1969 "à la suite de la fusion du Foyer France Sénégal (FFS) et des Espoirs de Dakar ... dont '
     'il est l\'héritier" (juntar está certo pela D-29 a 4, SEN1-026); "1979 ASF Police (Dakar)" | SUGESTÃO: observação da '
     'edição 1968 "campeão com o nome Foyer France Sénégal (o ASC Jaraaf nasceu em 1969 da fusão com os Espoirs de Dakar)" e '
     'o nome "Foyer France" no clube (1968), como a D-03; 1979 "ASF Police" na observação; fonte: '
     'https://www.rsssf.org/tabless/senechamp.html , '
     'https://fr.wikipedia.org/wiki/Association_sportive_et_culturelle_Jaraaf_(football) ; mexer em: '
     'coleta/sen-1/clubes_sen.py (grafia "Foyer France" da lista) e edicoes.py (obs)',
     R + 'senechamp.html', 'baixa', 'coleta-africa', 'aberto'),
    # 016
    ('A rótulo da temporada', '1988; 1990', "ASC Jeanne d'Arc; Port Autonome",
     'edições "1990" (ano civil, entre 1988/89 e 1990/91) e "1988" (entre 1987 e 1988/89)',
     'as páginas vizinhas são de duas metades ("Senegal 1988/89", sene89; "Senegal 1990/91", sene91), então a temporada '
     'entre elas é a 1989/90; a lista da RSSSF só dá o ano do fim ("1990", "1988"). O transfermarkt (lista de campeões) '
     'rotula "89/90 UCST Port Autonome" e "87/88 ASC Jeanne d\'Arc", mas ele rotula tudo em duas metades e não decide '
     'sozinho; a sene84 cita a "1987/88 (cup)" | SUGESTÃO: "1989/90" (1989-1990); "1988" pode ficar, com a nota de que '
     'era provavelmente a 1987/88 (sem fonte que diga); fonte: https://www.rsssf.org/tabless/sene91.html , '
     'https://www.transfermarkt.com/senegal-premier-league/erfolge/wettbewerb/SEN1 ; mexer em: coleta/sen-1/edicoes.py '
     '(ROTULO_LISTA "1990")',
     'https://www.transfermarkt.com/senegal-premier-league/erfolge/wettbewerb/SEN1', 'baixa', 'coleta-africa', 'aberto'),
    # 017
    ('B rebaixados (uma fonte só)', '1988/89', 'CSS Richard-Toll; Sonacos',
     'nenhum rebaixado marcado em 1988/89 (classificação só com os pontos)',
     'Wikipédia fr "Championnat du Sénégal de football 1988-1989", Tableau d\'honneur: relégué1 CSS, relégué2 Sonacos; a '
     'RSSSF (sene89) não diz. Os dois (e ASFA e Saltigue) não estão na 1990/91; a 1989/90 não tem página | SUGESTÃO: '
     'deixar sem a marca até uma 2ª fonte (arquivo da FSF, Le Soleil); se marcar, com a nota "só a Wikipédia fr"; fonte: '
     'https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_1988-1989 ; mexer em: '
     'coleta/sen-1/importar.py (SITUACAO_FIXA)',
     'https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_1988-1989', 'baixa', 'coleta-africa', 'aberto'),
    # 018
    ('A observação da edição (faltam notas)', '2002/03; 2006; 2006/07; 2009; 2014/15; 2016/17; 2017/18', '',
     'edições sem observação, embora a página explique o que o painel mostra: 2002/03 (sem rebaixamento; a liga passa de '
     '14 para 20); 2006 (o CSS "finished 9th with 14 points"); 2006/07 (8 clubes excluídos de todas as competições e 4 '
     'rebaixados pela comissão disciplinar, todos de volta em 2008; a nota só está no relatório); 2009 (o CSS "later had a '
     'match awarded ... finished second"); 2014/15 (título no confronto direto: Douanes e Niary Tally com 43 pontos; o '
     'Soccerway põe o Niary Tally como "winner"); 2016/17 (ASC La Linguère "reprieved"; o US Ouakam rebaixado à força e '
     'readmitido no recurso); 2017/18 (por isso 15 clubes)',
     'sene03 (NB do rebaixamento e dos promovidos), sene06 l.33, sene07 l.79-87, sene09 (NB do CSS), sene2015 l.24 '
     '"[2 1 0 1 6-4 3]", sene2017 l.40-42, sene2018 l.132 "Ouakam were readmitted after a successful appeal" | SUGESTÃO: '
     'uma frase em cada observação; fonte: https://www.rsssf.org/tabless/sene2017.html ; mexer em: coleta/sen-1/edicoes.py '
     '(_POR[...].obs) ou explicacoes.py',
     R + 'sene2017.html', 'baixa', 'coleta-africa', 'aberto'),
    # 019
    ('E clubes (cidade e nome)', '1981; 1984; 1988/89', 'Saltigue; Talba; Cassiop; Fatigue; Le Luqator de Mbour',
     'Saltigue sem cidade; Talba, Cassiop e Fatigue sem cidade nem região; "Le Luqator de Mbour" (1984) num cadastro '
     'próprio',
     'sene89 l.26 "Saltigue (Rufisque)". sene84: "8.Le Luqator M bour 23"; a Wikipédia fr 1984 põe o Stade de Mbour nesse '
     '8º lugar, e o Stade de Mbour (10º em 1981) não aparece de outro jeito em 1984; não há 3ª fonte | SUGESTÃO: cidade '
     'Rufisque (região Dakar) no Saltigue; deixar "Le Luqator de Mbour" com a nota de que a fr o chama de Stade de Mbour '
     '(não juntar sem 2ª fonte); fonte: https://www.rsssf.org/tabless/sene89.html , '
     'https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_1984 ; mexer em: coleta/sen-1/clubes_sen.py',
     R + 'sene84.html', 'baixa', 'coleta-africa', 'aberto'),
    # 020
    ('F bandeira', 'todas', '',
     'país novo SEN (pais_id 108 no banco local), sem painel/bandeiras/sn.png',
     'painel/bandeiras/ não tem sn.png (como o GUI1-018 e o BOT1-014) | SUGESTÃO: baixar a bandeira do Senegal (sn.png) '
     'antes de publicar; fonte: painel/bandeiras/ ; mexer em: painel/bandeiras/',
     'painel/bandeiras/', 'baixa', 'banco-painel', 'aberto'),
    # 021
    ('A escopo e títulos (pergunta SEN1-D1)', '1955/56-1958/59; 1962; 1965; 2019/20', 'US Rail; Réveil de Saint-Louis; Saint-Louisienne',
     '64 edições: antes da independência fora; 1961 a 1963 sem edição; 1965 e 2019/20 sem campeão. O recado diz "decisão '
     'do Guilherme, 16/12", sem registro em decisoes-guilherme.md',
     'senechamp.html: "before independence" (1956 Réveil, 1957 Saint-Louisienne, 1958 Réveil, 1959 Saint-Louisienne), '
     '"1961-63 not disputed [*1] some sources list US Rail (Thiès) as 1962 champions", "1965 not awarded", "2020 '
     'abandoned"; a Wikipédia fr (palmarès) e o transfermarkt (lista de campeões, "61/62 US Rail Thies") dão o título de '
     '1962 ao US Rail; a fr não conta 1965 nem 2019/20 (Tableau d\'honneur 2019-20: "non décerné") | SUGESTÃO: ver '
     'SEN1-D1 (recomendação A: confirmar como está, com a nota de 1962 na observação de 1964); fonte: '
     'https://www.rsssf.org/tabless/senechamp.html ; mexer em: coleta/sen-1/edicoes.py (se B)',
     R + 'senechamp.html', 'media', 'coleta-africa', 'aberto'),
    # 022
    ('E identidade (pergunta SEN1-D2)', '1980-2025/26', 'SEIB Diourbel; Sonacos',
     'SEIB Diourbel (campeão de 1980, 1983 e 1987; até 1990/91) e Sonacos (1988/89 e de 1992/93 em diante) em cadastros '
     'separados, porque os dois jogaram a liga de 1988/89',
     'senechamp.html "4 ... Sonacos (Diourbel) [includes SEIB; now called Suneor]"; Wikipédia fr "ASC Sonacos": '
     '"1941-1991 : SEIB Diourbel; 1991-2006 : Sonacos; 2006- Suneor" (fundação 1941) e o palmarès da fr dá 1980, 1983, 1987 '
     'e 1996 ao Sonacos; sene91: SEIB rebaixado em 1990/91; sene92: "Promoted: ... SONACOS (Diourbel)". Contra: sene89 '
     'lista SONACOS e SEIB (os dois de Diourbel) em 1988/89; o transfermarkt separa "SEIB Diourbel" e "SONACOS Diourbel" | '
     'SUGESTÃO: ver SEN1-D2 (recomendação C: o Sonacos de 1992/93 em diante = continuação do SEIB, com o nome da época; o '
     'SONACOS de 1988/89 num cadastro à parte); fonte: https://fr.wikipedia.org/wiki/Association_sportive_et_culturelle_Sonacos ; '
     'mexer em: coleta/sen-1/clubes_sen.py (REGRAS)',
     'https://fr.wikipedia.org/wiki/Association_sportive_et_culturelle_Sonacos', 'media', 'coleta-africa', 'aberto'),
    # 023
    ('E identidade (pergunta SEN1-D3)', '1981-2000/01; 2010-2025/26', 'ASC Niayes; AS Pikine',
     'ASC Niayes (Pikine; 1981 a 2000/01) e AS Pikine (2010 em diante, campeão de 2013/14) em cadastros separados ("sem '
     'fonte que os junte", clubes_sen.py)',
     'Wikipédia fr "Association sportive de Pikine": criado em 1970 por fusão (USAC de Pikine); "L\'équipe des Niayes de '
     '1982"; "L\'équipe connut la descente en 1984" (o ASC Niayes cai em 1984 no pacote); "En 2006 ... le club change de '
     'nom, est prend celui de l\'AS Pikine". Os artigos de temporada da fr ligam o "ASC Niayes-Pikine" (1981, 1984, '
     '1996-2000/01) ao artigo do AS Pikine. Troca só de nome na mesma cidade = mesmo clube (D-29 a 3) | SUGESTÃO: ver '
     'SEN1-D3 (recomendação A: juntar, com "ASC Niayes" como nome da época até 2006); fonte: '
     'https://fr.wikipedia.org/wiki/Association_sportive_de_Pikine ; mexer em: coleta/sen-1/clubes_sen.py (REGRAS)',
     'https://fr.wikipedia.org/wiki/Association_sportive_de_Pikine', 'media', 'coleta-africa', 'aberto'),
    # 024
    ('E identidade (pergunta SEN1-D4)', '2010/11-2013/14; 2014/15-2023/24', 'Touré Kunda; Mbour Petite Côte',
     'Touré Kunda (2010/11 a 2013/14) e Mbour Petite Côte (2014/15 em diante) em cadastros separados ("fusão = clube novo")',
     'sene2015 "[*] Mbour Petite Côte = merger between Touré Kunda and several other clubs in Mbour"; Wikipédia fr '
     '"Mbour Petite-Côte Football Club": fundação "1 octobre 1986 ... 2014 (fusion)" (a data do Touré Kunda), "l\'ASC Touré '
     'Kunda fusionne avec Keur Madior (N1), Diamaguene (N2), Mbour AC (N2) ... pour devenir Mbour Petite-Côte FC"; o Touré '
     'Kunda não caiu em 2013/14 e o MPC ocupa a vaga em 2014/15; o ogol e o Soccerway usam um clube só ("Mbour Petite '
     'Cote" desde 2010/11). Pela D-29 a (4), a fusão continua o clube cuja história ela assume | SUGESTÃO: ver SEN1-D4 '
     '(recomendação A: juntar, com "Touré Kunda" como nome da época); fonte: '
     'https://fr.wikipedia.org/wiki/Mbour_Petite-C%C3%B4te_Football_Club ; mexer em: coleta/sen-1/clubes_sen.py (REGRAS)',
     'https://fr.wikipedia.org/wiki/Mbour_Petite-C%C3%B4te_Football_Club', 'media', 'coleta-africa', 'aberto'),
    # 025
    ('A campeões e vices', 'todas', '',
     '62 campeões da lista da RSSSF; 1965 e 2019/20 sem campeão e sem vice (D-31 A); 1966 Saint-Louisienne (a Wikipédia en '
     'dá o Olympique de Thiès)',
     'os 62 batem com o palmarès da Wikipédia fr (que dá os títulos do SEIB ao Sonacos: SEN1-022); 59 batem com o '
     'transfermarkt (que não tem 1964, 1966 e 1967); 2010/11 a 2025/26 com o Soccerway, fora 2014/15 (o "winner" do '
     'Soccerway é o Niary Tally, empatado com o Douanes em 43 pontos; a RSSSF e a fr dão o Douanes pelo confronto direto: '
     'não é erro). 1966: a fr também dá a Saint-Louisienne; vale a RSSSF com a nota (D-44 A). Vices: os 29 das tabelas '
     'completas batem com as tabelas da fr; os das finais (1993/94, 1995, 1996, 2008, 2009, 2010) e da fase final (2006, '
     '2006/07, 2011/12) conferem com os jogos | SUGESTÃO: nada a mudar; fonte: ' + FR + ' ; '
     'https://www.transfermarkt.com/senegal-premier-league/erfolge/wettbewerb/SEN1',
     FR, 'baixa', 'coleta-africa', 'nao-e-erro'),
    # 026
    ('E identidade (certas)', 'todas', 'ASC Jaraaf; US Ouakam; CSS Richard-Toll; Sonacos; Guédiawaye FC; ASC La Linguère; Thiès FC; Olympique de Thiès; Renaissance de Dakar; RS Yoff; ETICS de Mboro',
     'juntos: ASC Jaraaf = Diaraf = Foyer France; US Ouakam = ESO (Entente Sotrac-Ouakam); CSS = Assur; Sonacos = Suneor; '
     'Guédiawaye FC = GFC = Grand Yoff FC. Separados: ASC La Linguère do Espoir de Saint-Louis e da Saint-Louisienne; '
     'Thiès FC do Olympique de Thiès; Renaissance de Dakar do RS Yoff; ETICS de Mboro do ASC Niayes. "AS Douanes de Dakar" '
     'e "ASC Police de Dakar" com a cidade',
     'Wikipédia fr: o Jaraaf é "héritier" do Foyer France (fusão de 1969); o US Ouakam (fundado em 1951) "fusionne avec '
     'l\'ex-équipe de la SOTRAC en 1994 et prennent le nom de ESO" e volta a USO (sene03 "club formerly known as ESO"); a '
     'La Linguère "naît en 1969 de la fusion de l\'Espoir de Saint-Louis et de la Saint-Louisienne" e o Thiès FC (1980) "de la '
     'fusion entre le Club Olympique de Thiès ... et l\'Olympique Thiès Etudiant Club": fusões de dois clubes sem que um '
     'assuma a história do outro = clube novo (D-29 a 4), embora o palmarès da fr dê 1964 e 1966-67 a esses clubes; ETICS '
     '= "Niayes Football Club" (renomeado em 2023, Mboro), outro clube que o ASC Niayes de Pikine; CSS "change de nom en 2010 '
     '... Assur". Nenhum nome colide com clube de outro país do banco ou de outro pacote (D-35; '
     'revisao/SEN1/clubes_colisao.py) | SUGESTÃO: nada a mudar (as dúvidas estão nas SEN1-D2 a D4); fonte: '
     'https://fr.wikipedia.org/wiki/Union_sportive_de_Ouakam ; '
     'https://fr.wikipedia.org/wiki/Association_sportive_et_culturelle_La_Lingu%C3%A8re_de_Saint-Louis ; '
     'https://fr.wikipedia.org/wiki/Thi%C3%A8s_Football_Club',
     'https://fr.wikipedia.org/wiki/Union_sportive_de_Ouakam', 'baixa', 'coleta-africa', 'nao-e-erro'),
    # 027
    ('D autores (escalação lida como gols)', '2008; 2009; 2010', 'AS Douanes de Dakar; Casa Sports; ASC La Linguère; RS Yoff; Guédiawaye FC',
     'a final de 2008 (AS Douanes 2-1 Casa Sports, 23/11) sem nenhum gol com autor: o gols_texto junta os gols e o começo '
     'da escalação ("Mor Diouf 26, Benoit Toupane 84; Alpha Oumar Sow 52 AS Douanes: Issa Ndiaye, Mor Diouf, ...") e o '
     'leitor descarta tudo; nas finais de 2009 (0-0 e 0-0) o gols_texto é a escalação ("Casa Sports: Moussa Soukouna, ..."); '
     '2010 RS Yoff 1-2 Guédiawaye FC (22/02) sem os 2 autores do Guédiawaye ("? 1-0; Abdoulaye Badiane 70, Mamadou Niang 85")',
     'sene08 l.514-516 "[Mor Diouf 26, Benoit Toupane 84; Alpha Oumar Sow 52]" e, na linha seguinte, "[AS Douanes: Issa '
     'Ndiaye, ..." (a escalação; é nela que está o "Doaunes" do CONSERTA_TEXTO); sene09 l.476-487 e l.490; sene2010 l.280-281 '
     '| SUGESTÃO: 3 gols na final de 2008 (Douanes: Mor Diouf 26, Benoit Toupane 84; Casa: Alpha Oumar Sow 52), gols_texto '
     'vazio nas finais de 2009 e os 2 do Guédiawaye em 2010 (o do RS Yoff fica sem autor); fonte: '
     'https://www.rsssf.org/tabless/sene08.html ; mexer em: coleta/sen-1/autores.py (parar o texto dos gols no fim do '
     'colchete; a linha "[Clube: ..." é escalação) e ler_rsssf.py',
     R + 'sene08.html', 'baixa', 'coleta-africa', 'aberto'),
]

CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
with open(sys.argv[1], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, pac, prova, fonte, grav, quem, sit) in enumerate(A, 1):
        w.writerow([f'SEN1-{i:03d}', C, item, ed, cl, pac, prova, fonte, grav, quem, sit])
print(len(A), 'achados')
