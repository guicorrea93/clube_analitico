import csv
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
FR = "banco/site: falta recarga"
R = [
("BRDF1-001", "corrigido", "os 11 W.O. entram como awd sem gols com o vencedor na nota: 1970 Coenge x Grêmio; 1973 os 6 (Jaguar x Humaitá, CEUB x Carioca, Jaguar x Carioca, América x Carioca, Atlético x Carioca, CEUB x Luziânia); 1974 Unidos x Luziânia; 1975 Canarinho x Humaitá; 1988 Gama x Planaltina e Guará x Ceilândia (placar desconhecido); 1973 agora CEUB 20 J 31, RE 25, Atlético 19, Jaguar 18, Unidos 17, Humaitá 17 = CLASSIFICAÇÃO FINAL; rsssf.parar_se_perdeu ligado no rsssf_df1.ler; " + FR),
("BRDF1-002", "corrigido", "1974 = CLASSIFICAÇÃO FINAL da df1974.htm: 1º Taguatinga (Pioneira) 12 J 9-2-1 20, 2º Jaguar 16, 3º CEUB 9, 4º Humaitá 8, 5º Relações Exteriores 7, 6º Unidos 0, 7º Luziânia 0; jogos com o placar de campo; nota da reversão na observação da edição e na fonte da classificação (não em cada jogo); " + FR),
("BRDF1-003", "aberto", "pacote igual ao de 23/12: 1976 CEUB 8º com 13 J 11-1-1 23 p, jogos do CEUB com o placar de campo e sem nota de anulado, 8 clubes (Canarinho incluso); a coleta não tratou (o recado da parte 3 prometia junto com os altos do DF); no ar: não"),
("BRDF1-004", "corrigido", "2006 voltou o Ceilândia 1-2 Luziânia da Fase final (05/03/2006), além do de 12/02 da Primeira fase; conferência 52 jogos = 52 esperados (parte 5, 3f5782ec); " + FR),
("BRDF1-005", "aberto", "pacote igual: 08/04/2012 Luziânia 3-0 Brasiliense; a coleta deixou para os lotes dos estados (partes 9 a 11, caso FN e Bola contra a página); no ar: não"),
("BRDF1-006", "corrigido", "1987 desempate Brasília 0-0 Ceilândia pênaltis 4-3 e 2012 Gama 0-0 Formosa pênaltis 4-5 (parte 1, 09984b23); " + FR),
("BRDF1-007", "aberto", "parcial: os 24 empates dos três turnos de 1989 têm os pênaltis (os 3 do 2º turno sem pênaltis são os da liminar, como a página); falta a regra de pontos dos turnos (3-2-1-0): pontos_vitoria 2, observação da edição vazia, bônus de 1 ponto dos campeões de turno fora do ajuste_pontos, conferência de 1989 ainda com 6 tabelas divergentes; no ar: não"),
("BRDF1-008", "aberto", "pacote igual: 1982 só 1º Turno (48), 1º Turno - Segunda fase (27), - Fase final (6), - Final (2); 1984 4º Turno - Fase final; 1988 2º Turno - Semifinal/Final; no ar: não"),
("BRDF1-009", "aberto", "D-187 aplicada: não. clubes.csv ainda com Dom Pedro (rsssf 1996-2012, ogol 2001-2012) e Real Brasília (2017-2026), dois cadastros; nada no pedidos.md nem no código; o cadastro comum também (Série C com Dom Pedro, Série D com Real Brasília e a Copa com os dois); no ar: sim (Série C, Série D e Copa do Brasil no site com dois clubes)"),
("BRDF1-010", "corrigido", "1997 semifinais 13/07 e 20/07 e finais 27/07 e 03/08/1997, pela linha do título (parte 4, d8d84365); 0 jogos sem data; " + FR),
("BRDF1-011", "aberto", "pacote igual: 1967 Luizinho (Rabello-DF) 9, só dftops.htm; FN dá Cid 10; sem nota nem retirada (D-75); no ar: não"),
("BRDF1-012", "aberto", "parcial: 1979 Wanner agora tipo contra (sem o /OG); continuam 'Paulinho -' (1971), 'Aderbal -' (1976) e 'Wander -' (1981) com o traço no nome; no ar: não"),
("BRDF1-013", "aberto", "parcial: tabelas repetidas de 20 para 4 temporadas (1962, 1987, 1998 e 2010; 2010 com a linha inteira repetida na Fase final); a coleta só descartou as repetidas; o rótulo de fase/grupo pela posição na página não foi refeito; no ar: não"),
("BRDF1-014", "aberto", "pacote igual: ano_fim = ano_inicio em 1960, 1962, 1970, 1973 e 1975 (jogos até 1961, 1963, 1971, 1974 e 1976); no ar: não"),
("BRMS1-001", "aberto", "D-188 aplicada: parcial. vice 1986 Comercial-MS (certo pela D-188 A), mas a observação continua a de 22/12, sem a nota de que a Bola n@ Área e o Campeões do Futebol dão o Corumbaense; no ar: não"),
("BRMS1-002", "corrigido", "D-02 A: 2000 3º Corinthians (Bataguassu), 4º Paranaibense; 2011 3º Comercial, 4º Naviraiense, 5º Maracaju, 6º Águia Negra, 7º Ivinhema, como a sugestão (parte 6, f416554f); " + FR),
("BRMS1-003", "aberto", "pacote igual: 1999 com 95 jogos da página e os 13 placares diferentes do FN; a coleta deixou para os lotes dos estados; no ar: não"),
("BRMS1-004", "aberto", "pacote igual: 10/04/2005 Maracaju 1-3 Operário-MS (FN e Bola 1-2); a coleta deixou para os lotes dos estados (partes 9 a 11); no ar: não"),
("BRMS1-005", "corrigido", "1997 finais Operário 2-0 Comercial 06/07 e 0-0 13/07/1997 (linha do título, parte 4); 0 sem data; " + FR),
("BRMS1-006", "corrigido", "por script (gols.csv): nenhum autor com '?', '??', '?p' ou '/OG'; 2004 Edinho (Comercial) tipo contra, 2009 Jeferson tipo penalti; gols contra 14 -> 16 (parte 8, e9559478); " + FR),
("BRMS1-007", "aberto", "parcial: tabelas repetidas de 17 para 7 temporadas (1980, 1981, 2001, 2007, 2009, 2021, 2022); 2011 continua com o grupo B sem rótulo (8 linhas sem grupo + 7 do 'Grupo A'): o rótulo pela página não foi feito; no ar: não"),
("BRRR1-001", "corrigido", "2005 São Raimundo 1-1 Atlético Roraima pênaltis 4-3; 2005 Atlético Roraima x Baré 4-4 com pênaltis 3-1 (os 3-3 + prorrogação 1-1 no placar); 2008 Progresso 2-2 Atlético Roraima pênaltis 5-4 (parte 1); " + FR),
("BRRR1-002", "aberto", "parcial: saíram 1953 (3 com 5), 1954 Caveira, 1970 (Roberto, Augusto, Nelson), 1977 Palhetinha e 1978 Dias (parte 8, D-75); falta 2022: continuam Branco (Rio Negro), Rian e Randerson Fininho com 5; a coleta deixou para o lote do RR; no ar: não"),
("BRRR1-003", "aberto", "pacote igual: 04/06/2005 Rio Negro 5-1 GAS (página 'also reported 6-1', FN e Bola 6-1); a coleta deixou para os lotes dos estados; no ar: não"),
("BRRR1-004", "corrigido", "2023: a rodada sem data não herda (parte 4); agora pelo ogol, com hora: São Raimundo 3-0 Rio Negro 25/04, Atlético 0-0 São Raimundo 28/04, GAS 4-0 Progresso 10/05 (= FN); Real 3-0 Atlético 26/04 e São Raimundo 3-0 GAS 02/05 ficam com o ogol, um dia antes do FN (25/04 e 03/05; a página não tem data); São Raimundo sem 2 jogos no mesmo dia; " + FR),
("BRRR1-005", "aberto", "parcial: os '??' saíram dos autores; continuam 'Toinho;unknown dates' (1986, jogo 1986-0038) e os nomes com o caractere de substituição: Tói, Marinélson, Macalé, Tomáz, Rônei (2005) e Leás (2006) (_ACENTOS_PERDIDOS sem mudança); no ar: não"),
("BRRR1-006", "aberto", "pacote igual: ano_fim 1970 e 1978 (jogos em 17/01/1971 e 06 a 28/01/1979); no ar: não"),
("BRRR1-007", "aberto", "parcial: tabelas repetidas de 6 para 1 temporada; resta 2004, duas tabelas 'Primeira fase' quase iguais (São Raimundo 18 e 19 gols pró) com o mesmo rótulo; no ar: não"),
("BRRO1-001", "corrigido", "os 8 W.O. 'W0-0' entram como awd com o vencedor da esquerda (1992 Operário x Pinheiros, Colorado x Operário, União Cacoalense x Pinheiros; 1993 Pimentense x Vilhena; 1994 Flamengo x Pimentense; 1995 SE Ariquemes x Jaru FC; 1996 Ariquemes AC x União Cacoalense e x Grêmio); 1996 = Final Standings (4º Ariquemes AC 8 J 2-3-3 9, 5º União Cacoalense 5); tabelas de 1992-1995 passam a conferir (0 divergentes); " + FR),
("BRRO1-002", "corrigido", "2011 Ariquemes 1-0 Espigão pênaltis 5-6 (campeão Espigão); 1992 Ji-Paraná 2-1 Flamengo pênaltis 5-4; 2012 Vilhena 3-1 Ji-Paraná pênaltis 3-4 (parte 1); " + FR),
("BRRO1-003", "corrigido", "1999 semifinal Genus 1-1 Pinheiros 17/10 e 2ª final Pinheiros 1-1 Ji-Paraná 31/10/1999 (linha do título, parte 4; = FN); " + FR),
("BRRO1-004", "aberto", "pacote igual: 17/05/2003 Genus 0-3 Ji-Paraná (Primeira fase, sem grupo) e CFA 3-1 Genus no mesmo dia; a Bola dá Genus 0x3 CFA em 20/04/2003; no ar: não"),
("BRRO1-005", "aberto", "pacote igual: 2023 Léo Mineiro, Rennã, William Amendoim e Luan Viana com 3 (contagem; FN e Bola: Léo Mineiro 4); 2025 Ariel 10 (contagem; FN 11); 1986 Santos 9 só rotops.htm; no ar: não"),
("BRRO1-006", "aberto", "D-189 aplicada: parcial. vice 1996 Cruzeiro-RO (certo pela D-189 A), mas a observação de 1996 está vazia: falta a nota de que FN, Bola n@ Área e Campeões do Futebol dão o Ariquemes; no ar: não"),
("BRRO1-007", "aberto", "pacote igual: 1967 sem vice, observação sem a nota de que FN e Bola dão o Ypiranga (de outra liga); no ar: não"),
("BRRO1-008", "aberto", "parcial: gols.csv sem '?' (autor vazio) e sem '/OG' (gols contra 23 -> 29); continuam nos artilheiros 'Ademir[zinho?]' (1992) e 'Fábio [Fabinho?]' (1994); no ar: não"),
("BRRO1-009", "aberto", "pacote igual: ano_fim = ano_inicio em 1975, 1983 e 1984; no ar: não"),
("BRRO1-010", "aberto", "parcial: tabelas repetidas de 14 para 4 temporadas (1986, 1994, 1995 e 2010; 2010 com a linha inteira repetida); rótulo pela página não refeito; no ar: não"),
]
ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_BR7.csv", encoding="utf-8"))]
assert [x[0] for x in R] == ids, (set(ids) ^ {x[0] for x in R})
with open(S + r"\reconf_BR7.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)

C = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
N = [
("BR7-N01", "bra-df-1", "D artilheiros (D-75) tirados com duas fontes", "1971; 1972; 1973; 1974; 1975", "CEUB; Serviço Gráfico; Relações Exteriores; Taguatinga (Pioneira)",
 "pacote: a parte 8 (e9559478) tirou 1971 Dinarte (CEUB) 8, 1972 Celino (Serviço Gráfico) 8, 1973 Humberto (Relações Exteriores) 12 e 1975 Lucas (CEUB) 11, que eram 'contagem dos gols com autor'; 1974 só Nemias (Taguatinga) 6",
 "as páginas da RSSSF de cada ano têm a seção 'ARTILHEIROS' (df1971: 1º Dinarte (Ceub) 8; df1972: Celino (Serviço Gráfico) 8; df1973: Humberto (Relações Exteriores) 12; df1975: Lucas (Ceub) 11; df1974: Nemias e Boy (Pioneira) 6) e o resumo do Futebol Nacional dá os mesmos (Dinarte 8, Celino 8, Humberto 12, Lucas 11; 1974 Boy e Nemias 6): duas fontes que se conferem, como pede a D-75. Regressão de 23/12 | SUGESTÃO: voltar 1971 Dinarte 8, 1972 Celino 8, 1973 Humberto 12 e 1975 Lucas 11 com fonte 'RSSSF (página do ano) + Futebol Nacional', e pôr Boy (Taguatinga) 6 em 1974; fonte: https://www.rsssfbrasil.com/tablesae/df1973.htm (e df1971, df1972, df1974, df1975) e https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=FF88639175B9D71CA5BA0FEB60F78214D3D4EF4A0D3FD13CACE493CACD2EF205&state=DF&country=BR; mexer em: coleta/bra-df-1/pacote.py (artilheiros: ler a seção 'ARTILHEIROS' da página como fonte e a contagem só quando nenhuma das duas existe)",
 "https://www.rsssfbrasil.com/tablesae/df1973.htm", "media", "coleta-brasil", "aberto"),
("BR7-N02", "bra-df-1", "B ajuste de pontos sem nota (erro de digitação da tabela vira bônus/punição)", "2004; 2007; 2002", "Sobradinho; Luziânia; Candango EC",
 "pacote (parte 3, 4ae9a3fa): 2004 Sobradinho ajuste +3 (16 p, sobe de 8º para 6º; Unaí e Luziânia descem); 2007 Luziânia -3 (7 p); 2002 Candango EC -2 (62 p); observação 'punição de pontos (Wikipédia)'",
 "nenhuma das três páginas fala em pontos (df2004 Grupo B: 'Sobradinho 5 0 2 3 5-10 5', 0 V e 2 E = 2 p: a soma do grupo dá 45 contra 42 dos jogos); a Bola n@ Área dá Sobradinho 2 p no grupo e 13 p no total (7º, atrás do Unaí) e Luziânia 2007 com 10 p (14 J 2-4-8), sem punição; 2002 sem 2ª fonte no cache | SUGESTÃO: sem ajuste em 2004 e 2007 (classificação de 2004: 6º Unaí, 7º Sobradinho 13 ou a ordem de 23/12) e 2002 só com nota ou 2ª fonte; regra: a diferença de pontos sem nota na página vira ajuste só com uma 2ª fonte (Bola/FN) que dê os mesmos pontos; fonte: https://www.rsssfbrasil.com/tablesae/df2004.htm e https://www.bolanaarea.com/estaduais_df_2004.htm, https://www.bolanaarea.com/estaduais_df_2007.htm; mexer em: coleta/comum/punicoes.py",
 "https://www.bolanaarea.com/estaduais_df_2004.htm", "media", "coleta-brasil", "aberto"),
("BR7-N03", "bra-ms-1", "B ajuste de pontos sem nota (erro de digitação da tabela vira bônus/punição)", "2002; 2008; 2001; 2021", "Ponta Porã; Misto; Moreninhas; Costa Rica EC",
 "pacote (parte 3): 2002 Ponta Porã -1 (2ª fase, Grupo H), 2008 Misto +2 (vice, 48 p), 2001 Moreninhas -3, 2021 Costa Rica EC -3 (campeão, fase final); observação 'punição de pontos (Wikipédia)'",
 "nenhuma das páginas fala em pontos nesses anos; a Bola n@ Área dá Ponta Porã 8 p no grupo da 2ª fase (4 J 2-2-0, sem punição) e Misto 17 p na 1ª fase (12 J 5-2-5) e 46 no total, sem bônus; 2001 e 2021 sem 2ª fonte achada (o 2002 Moreninhas +1 a Bola confirma) | SUGESTÃO: sem ajuste em 2002 Ponta Porã e 2008 Misto; 2001 e 2021 só com nota ou 2ª fonte; fonte: https://www.bolanaarea.com/estaduais_ms_2002.htm e https://www.bolanaarea.com/estaduais_ms_2008.htm; mexer em: coleta/comum/punicoes.py",
 "https://www.bolanaarea.com/estaduais_ms_2008.htm", "media", "coleta-brasil", "aberto"),
("BR7-N04", "bra-ro-1", "B ajuste de pontos sem nota ou diferente da nota", "2008; 1976; 2018", "União Cacoalense; EC Rondônia; Guajará",
 "pacote (parte 3): 2008 União Cacoalense +2 (11 p), 1976 EC Rondônia -1 (1 p), 2018 Guajará -6 (17 p)",
 "ro2008 e ro1976 não falam em pontos; a Bola n@ Área dá União Cacoalense 2008 com 9 p (14 J 1-6-7), sem bônus; ro2018 diz 'Genus 1-3 Guajará (O Guajará perdeu 3 pontos neste partida)', e o pacote tira 6 pela tabela | SUGESTÃO: sem ajuste em 2008; 1976 só com nota ou 2ª fonte; 2018 conferir -3 (nota) x -6 (tabela) e pôr a nota da página na observação; fonte: https://www.bolanaarea.com/estaduais_ro_2008.htm e https://www.rsssfbrasil.com/tablesr/ro2018.htm; mexer em: coleta/comum/punicoes.py",
 "https://www.bolanaarea.com/estaduais_ro_2008.htm", "baixa", "coleta-brasil", "aberto"),
("BR7-N05", "bra-rr-1", "B ajuste de pontos sem nota (campeão)", "2009", "Atlético Roraima",
 "pacote (parte 3): 2009 Atlético Roraima (campeão) -1, 22 p ('classificação geral da página: 22 pontos com 7 V e 2 E')",
 "rr2009 não fala em pontos; a Bola n@ Área dá Atlético Roraima 23 p (10 J 7-2-1), sem punição | SUGESTÃO: sem ajuste (23 p); fonte: https://www.bolanaarea.com/estaduais_rr_2009.htm; mexer em: coleta/comum/punicoes.py",
 "https://www.bolanaarea.com/estaduais_rr_2009.htm", "baixa", "coleta-brasil", "aberto"),
("BR7-N06", "bra-df-1", "B observação do ajuste com a fonte errada (27 estaduais)", "todas com ajuste", "",
 "pacote: toda linha com ajuste_pontos diferente de 0 tem a observação fixa 'punição de pontos (Wikipédia)' (DF 5, MS 14, RR 4, RO 8; 29 classificacao_final.csv), também nos bônus (+1 dos campeões de turno)",
 "os ajustes vêm das tabelas da RSSSF (coleta/comum/punicoes.py), não da Wikipédia, e metade são bônus; o brief pede o ajuste com a nota da página | SUGESTÃO: observação com a origem e a nota da página (ex.: 'bônus de 1 ponto do campeão de turno (página)', 'perdeu 6 pontos por escalar jogador irregular (página)'); fonte: https://www.rsssfbrasil.com/tablesfq/ms2007.htm; mexer em: coleta/bra-*-1/pacote.py (o texto fixo 'punição de pontos (Wikipédia)' perto da linha 160 dos 27 pacote.py e da Copa)",
 "https://www.rsssfbrasil.com/tablesfq/ms2007.htm", "baixa", "coleta-brasil", "aberto"),
("BR7-N07", "bra-ms-1", "B D-247 (26/12) ainda não aplicada: eliminados em grupos de tamanhos diferentes", "2000; 2001; 2003; 2008 (MS); 2000; 2003; 2020 (RO)", "",
 "pacote: eliminados na 1ª fase ordenados por pontos crus; ex.: MS 2000 CENE 12 p/10 J antes de Taveirópolis 11/8; MS 2008 Aquidauanense 9/16 antes de Rio Verde-MS 9/12; RO 2020 Guaporé 5/9 antes de Barcelona-RO 5/8 (o mesmo na bra-ro-1)",
 "D-247 (26/12, regra comum): D-02 com grupos de tamanhos diferentes compara por pontos por jogo; decidida depois do pacote de 25/12, e a bra-ro-1 tem os mesmos casos (2000, 2003, 2020) | SUGESTÃO: aplicar a D-247 no classificacao() dos estaduais e conferir a lista de revisao/RC6/BR7/d247_saida.txt; fonte: docs/revisao/decisoes-guilherme.md D-247; mexer em: coleta/bra-ms-1/importar.py e coleta/bra-ro-1/importar.py classificacao() (e o copiado nos outros estaduais)",
 "docs/revisao/decisoes-guilherme.md", "baixa", "coleta-brasil", "aberto"),
]
with open(S + r"\novos_BR7.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(C)
    w.writerows(N)
print(len(R), len(N))
