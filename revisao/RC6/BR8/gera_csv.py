"""RC6 BR8: grava SCRATCH/RC6/reconf_BR8.csv e novos_BR8.csv (reconferência de 26/12/2026). Só escreve no SCRATCH."""
import csv, os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
FR = "banco/site: falta recarga"
NA = "no ar: não"

R = [
 # ---------------- Piauiense
 ("BRPI1-001", "corrigido", "D-176 A aplicada: sim; as 10 edições (1917, 1919 e 1922 LSP; 1926, 1928-1930 LPET; 1928-1930 LPST) mantêm o campeão das três listas e ganham na observação a divergência do Bola n@ Área e do Campeões do Futebol (1917 'não houve', 1919 sem a LSP, 1922 fora, 1926/1928 Parnahyba, 1928 Artístico, 1929-1930 Internacional e Tiradentes); " + FR),
 ("BRPI1-003", "corrigido", "os 9 placares com prorrogação estão no pacote: 1976 Flamengo 3-1 Parnaíba e Piauí 1-2 Comercial; 2005 River 4-2 Comercial; 2010 Flamengo 4-1 Picos; 2013 Parnaíba 4-1 Flamengo; 2014 Barras 1-3 Piauí e 4 de Julho 1-0 Flamengo; 2015 Caiçara 0-2 Parnaíba e Flamengo 2-2 Parnaíba (2015 3º passa a Parnaíba, explicado); o caso 'a conferir' de 2009 virou 1-3 e está errado: vai como BR8-N07; " + FR),
 ("BRPI1-004", "corrigido", "os 8 jogos têm os pênaltis: 1973 River 0-0 Tiradentes 3-2 (e a final ganhou o W.O. do River, 'Ríver win by W.O.'); 1984 Tiradentes 1-0 River 1-3; 1990 Tiradentes 2-0 4 de Julho 5-3; 1991 River 0-0 Flamengo 4-1 e Parnaíba 1-1 Picos 2-3; 1997 4 de Julho 0-0 Flamengo 4-2 e River 1-1 Picos 3-5; 1999 4 de Julho 2-1 Picos 4-2; " + FR),
 ("BRPI1-005", "aberto", "nenhum jogo virou awd: 1961 e 1973 só por ajuste de tabela (1961 Caiçara -2, Rio Negro +2, Botafogo +2, sem o -2 do River; 1973 Flamengo -2) com o placar de campo; 1963 Comercial 1-1 Flamengo, 1983 Auto Esporte 3-3 Caiçara e Caiçara 1-1 Flamengo, 1986 Piauí 4-1 Auto Esporte e Parnahyba 1-1 Comercial iguais a 23/12; 1995 River 1-0 Paysandu continua 'abd' (página: awarded 1-0); " + NA),
 ("BRPI1-006", "aberto", "1990-04-08 Auto Esporte 0-0 River e 1990-04-07 Piauí 0-0 Caiçara continuam empates contados, sem resultado_especial (só a observação 'suspended at half-time'); pacote igual ao de 23/12; " + NA),
 ("BRPI1-007", "aberto", "fases iguais às de 23/12: 1971-05-12 Flamengo 3-2 River na Primeira fase, 1981-08-19 River 1-0 Piauí no 1º Turno, os playoffs de 1984 nos turnos, 1991-08-04 River 0-0 Flamengo no 1º Turno - Segunda fase, 1964 'Torneio de rebaixamento'; nenhuma fase '- Desempate'; " + NA),
 ("BRPI1-008", "aberto", "feitos: 2013 Barras -6 (Picos 7º, Barras 8º), 1964 Flamengo +1, 1983 Tiradentes +2 e Piauí +1, 1984 Auto Esporte e Flamengo +1; faltam os bônus de 1965 (River), 1988 (Flamengo, '[Flamengo won one bonus point...]') e 1995 (Caiçara, Cori-Sabbá e Parnaíba, 'gains a bonus point for the Championship Decision'); " + NA),
 ("BRPI1-009", "corrigido", "rebaixados no pacote: 2016 Caiçara e Corisabbá (os dois piores somando os turnos), 2020 Timon e Piauí, 2023 Comercial e Ferroviário, 2024 Picos e Corisabbá (nomes da página), 2026 Parnaíba (nome da página); conferido nas páginas e no log docs/coleta/bra-pi-1.md; " + FR),
 ("BRPI1-010", "aberto", "2000 ainda tem Paysandu 0-3 Corisabbá duas vezes (16/05 e um sem data); o Parnaíba 0-3 Picos de 22/05 entrou só pelo ogol, mas a linha repetida da página não saiu; " + NA),
 ("BRPI1-011", "aberto", "pacote igual ao de 23/12: 2003-07-09 River 3-3 Flamengo, 2008-04-20 4 de Julho 1-0 Piauí, 2009-04-02 Parnaíba 2-1 Flamengo (sem placares_corrigidos.csv no PI; a coleta deixou os casos FN/Bola contra a página para os lotes dos estados); " + NA),
 ("BRPI1-012", "aberto", "2026 continua com 'Primeira fase', '2º Turno - Semifinal' e 'Terceira fase'; " + NA),
 ("BRPI1-013", "aberto", "1988 corrigido (os 4 gols-lixo saíram e os 7 jogos 'won/lost' entraram como awd) e os '?p' de 2010 saíram; faltam 2004-0055 'Esquerdinha [pen]' (tipo normal) e o n/p de 13/11/1988 Flamengo x Parnaíba, ainda na observação do Caiçara 0-0 Piauí; " + NA),
 ("BRPI1-014", "aberto", "artilheiros iguais aos de 23/12: as 89 linhas da pitops.htm sem 2ª fonte e 2024 Felipe Pará 6 pela contagem dos gols com autor; " + NA),
 ("BRPI1-015", "aberto", "D-177 aplicada: não; 1969 continua 'vice indefinido' (D-177 A: vice River); 1950, 2009, 2015 e 2016 ficam como estão; " + NA),
 ("BRPI1-016", "aberto", "1962 continua com 11 jogos sem data; sem datas_corrigidas de 1962; " + NA),
 ("BRPI1-017", "aberto", "nenhuma nota de era amadora nas edições até 1962 nem no competicao.json; " + NA),
 ("BRPI1-018", "aberto", "1961 3º Auto Esporte 14 e 4º Comercial 17; 1963 5º Auto Esporte 12 e 6º Comercial 14: iguais a 23/12 (a parte 6 não mudou a D-02 com fase final de liga); " + NA),
 # ---------------- Acreano
 ("BRAC1-001", "corrigido", "D-178 B aplicada: sim; as 17 edições de 1919-1946 do pacote (1919-1921, 1928, 1930, 1935-1946) têm oficial 'não' e o aviso 'edição não oficial, sem título ... a federação conta os títulos desde 1947'; são todas: a accamp.htm dá 1922/27, 1929 e 1931/34 'not played', então o '24 edições' do achado estava errado (17 é o certo; Rio Branco 14 títulos no período); campeão fica preenchido, como nas outras edições oficial 'não' (o banco não conta título, esquema.sql); " + FR),
 ("BRAC1-003", "aberto", "feitos 1995 Juventus +2 e Atlético +2 e 2010 Plácido de Castro -6; falta 2004 Atlético -6 (o log diz 'fora da ordem da tabela (erro da página?): sem ajuste', mas a nota [1] da página diz 'Six points deducted ... for fielding an irregular player'); " + NA),
 ("BRAC1-004", "corrigido", "rebaixados: 2015 Náuas, 2016 Amax, 2018 São Francisco, 2019 São Francisco e Náuas, 2024 Andirá, Náuas e Atlético (o regulamento da página dá 3: pior de cada grupo e o perdedor do 5ºA x 4ºB, Atlético 0-4 Plácido de Castro em 10/04), 2026 ADESG e São Francisco; 2018 e 2019 pela regra da página mesmo jogando o ano seguinte, como pedido; " + FR),
 ("BRAC1-005", "corrigido", "1996-07-07 Juventus 4-0 Rio Branco pênaltis 4-3 e 2006-04-23 Rio Branco 1-1 ADESG pênaltis 7-8; " + FR),
 ("BRAC1-006", "aberto", "2003-06-05 Rio Branco 1-0 Vasco da Gama continua na Primeira fase (fases de 2003: Primeira fase, Segunda fase); " + NA),
 ("BRAC1-007", "aberto", "classificações de 1991, 1997, 2000, 2003, 2004 e 2023 iguais às de 23/12 (ex.: 2004 3º Independência 16, 4º Andirá 15, 5º Vasco 18, 6º Atlético 17); D-02/D-247 não aplicadas; " + NA),
 ("BRAC1-008", "aberto", "1973 saiu (parte 8, D-75); 2010 Juliano César 12, 2011 Nílton Goiano 12, 2014 Gustavo 10 e 2017 Marcelo Brás 10 continuam (as duas fontes dão 14, Jô e Nilton Goiano 11, 9 e 11); 1989, 1990, 2000, 2002, 2020, 2021 sem marca de fonte única; 2025 sem artilheiro; " + NA),
 ("BRAC1-009", "aberto", "2008-05-25 Náuas 1-0 Plácido de Castro igual (placares_corrigidos.csv só tem 1951 e 1957); " + NA),
 ("BRAC1-010", "aberto", "D-179 aplicada: parcial; o vice Independência fica (D-179 A), mas a observação de 1951 não tem a nota do América (Campeões do Futebol e Na Marca da Cal); " + NA),
 ("BRAC1-012", "aberto", "os '?p'/'?c' saíram (1950 Bararu e Osvaldo agora tipo penalti); ficam 28 autores com U+FFFD em 2004-2006 (Van\ufffdlson, Valcl\ufffdcio, Piti\ufffd, Bab\ufffd, Tat\ufffd, M\ufffdssimo, Juscel\ufffdneo, W\ufffdnderson) e 'GessÃ©' (2022-0018); e entrou lixo novo '(2)' (BR8-N05); " + NA),
 ("BRAC1-013", "aberto", "nomes iguais: 2022 '1º Turno' e '2º Turno'; 2023 '1º Turno' e 'Segunda fase'; 2024 '1º Turno', '2º Turno' e 'Torneio de rebaixamento'; " + NA),
 # ---------------- Capixaba
 ("BRES1-001", "corrigido", "rebaixados: 1988 São Mateus, 2008 CTE Colatina e Pinheiros, 2018 Doze e São Mateus, 2025 Nova Venécia FC e Jaguaré, 2026 Capixaba e Rio Branco de Venda Nova (textos das páginas conferidos); os 'a conferir' 2005, 2017, 2019 e 2020 ficam sem marca (sem regra escrita na página; log); " + FR),
 ("BRES1-002", "corrigido", "1996 sem rebaixado (Mimosense e Vitória saíram, 'rebaixamento cancelado' pela es1997.htm); a nota ficou só no log docs/coleta/bra-es-1.md, não na observação da edição; " + FR),
 ("BRES1-003", "aberto", "D-190 aplicada: não; o 'Santos de Vitória' (rsssf:SANTOS:1942, Vitória) continua separado do 'Santos de Aribiri' (Vila Velha, 1963-1964); " + NA),
 ("BRES1-004", "aberto", "2005-02-19 Estrela do Norte 3-1 Cachoeiro e 2005-04-30 Estrela do Norte 3-0 Jaguaré iguais (FN e Bola: 2-1 e 3-1; sem 3ª fonte); " + NA),
 ("BRES1-005", "aberto", "as datas de 2009 (12 jogos, ex.: Serra 2-1 Desportiva 23/01, Desportiva 0-1 Rio Branco 15/03), 2013 (Aracruz 4-2 Real Noroeste 07/05, final 18/05 e outros) e 2005 (3 jogos de 10/04 e Serra 6-1 Veneciano 01/05) continuam contra FN e Bola; só Real Noroeste 2-0 Aracruz passou a 01/05/2013, como FN e Bola (parte 5); revisao/RC6/BR8/fn_bola.txt; " + NA),
 ("BRES1-006", "aberto", "1982 e 1983 sem a nota 'datas da página, dois jogos no mesmo dia'; " + NA),
 ("BRES1-007", "aberto", "2013 David Dener 14 e 2014 Geraldo 10 e Madison 10 iguais (FN: 9 e 12); " + NA),
 ("BRES1-008", "aberto", "os '/OG' viraram tipo contra (contra 8 -> 32) e o '?' sozinho virou autor vazio; ficam 2012-0041 'Marco Antônio og' (2 gols, tipo normal), 2003-0022 'Marcelo Cabeção)' e 1980-0058 'Aor?'; " + NA),
 ("BRES1-009", "aberto", "clubes.csv igual: 'Sport Capixaba' (Colatina) em 2015 e 2016, sem o nome de época 'Sport Linharense'; " + NA),
 ("BRES1-010", "nao-e-erro", "D-191 A (manter a RSSSF: Comercial de Alegre 1991-1999, de Muqui em 2000); pacote como antes; " + NA),
 # ---------------- Tocantinense
 ("BRTO1-001", "corrigido", "rebaixados: 2009 Juventude, Tocantins FC, Kaburé e Ipiranga (os 4 últimos), 2018 Paraíso, 2020 Sparta e Atlético Cerrado, 2026 Palmas e Guaraí; 2016 Palmas (o Tocantinópolis, 7º, joga 2017); 2013, 2014, 2019 e 2024 sem marca (log; a coleta pede decisão nos casos em que o último joga o ano seguinte); " + FR),
 ("BRTO1-002", "aberto", "D-192 aplicada: não; coleta/bra-serie-c/importar.py ainda tem _INTERCAP = ('3293', ...) e o pacote da Série C tem 'Paraíso' com os nomes rsssf INTERCAP(TO)/Intercap de 1995 (a Série C está no site e mostra 'Paraíso' em painel/dados/bra-serie-c.js); no ar: sim"),
 ("BRTO1-003", "aberto", "2005-04-14 Intercap 0-2 Colinas igual (FN e Bola 1-2); " + NA),
 ("BRTO1-004", "aberto", "2003 continua 6º Tocantins-TO e 7º Interporto (classificação geral publicada); " + NA),
 ("BRTO1-005", "aberto", "2020 Afonso 6 (contagem dos gols com autor) e 2023 sem artilheiro: iguais a 23/12; " + NA),
 ("BRTO1-006", "aberto", "clubes.csv: 'Paraíso' com cidade 'Paraíso' (os outros clubes da cidade estão em 'Paraíso do Tocantins'); " + NA),
 ("BRTO1-007", "corrigido", "2004 Cleomar, Douglas e Rubão com tipo contra e sem o '/OG'; 2014 Deusivan tipo penalti sem o '?p'; '?'/'??' viraram autor vazio (2 gols); nenhum autor com '?' no pacote; " + FR),
 ("BRTO1-009", "nao-e-erro", "D-193 A (manter a decisão 4: um União Atlético de 1993 a 2026); pacote como antes; " + NA),
 # ---------------- Amapaense
 ("BRAP1-001", "corrigido", "rebaixados: 2024 Macapá e São Paulo-AP, 2026 Macapá e Cristal; 2007 sem rebaixado (cancelado; a nota ficou só no log docs/coleta/bra-ap-1.md); " + FR),
 ("BRAP1-002", "aberto", "2008 Independente 1-0 Macapá, Santos 2-1 São Paulo e São Paulo 3-1 Macapá iguais (FN e Bola 2-0, 3-1 e 1-1; sem placares_corrigidos.csv no AP); " + NA),
 ("BRAP1-003", "aberto", "finais de 2005 São José 3-3 Amapá em 10/07 e Amapá 0-1 São José em 17/07, iguais (Bola: 10/08 e 17/08); sem datas_corrigidas.csv no AP; " + NA),
 ("BRAP1-004", "corrigido", "2014 Santana 0-0 Macapá agora em 2014-04-12 (FN e Bola); " + FR),
 ("BRAP1-005", "aberto", "as datas de 2006 (Trem 2-4 São José 24/04 e outras), 2008 (São José 1-0 Cristal 24/04 e outras), 2011 (Trem 0-0 Ypiranga 09/09) continuam contra FN e Bola; só 2016 Santos x Macapá mudou (26/08 -> 22/08, a página); revisao/RC6/BR8/fn_bola.txt; " + NA),
 ("BRAP1-006", "aberto", "D-194 aplicada: não; os 11 anos (1945, 1952, 1960, 1964, 1965, 1969, 1974, 1979, 1981, 1982, 1989) continuam sem vice; " + NA),
 ("BRAP1-007", "aberto", "a observação de 2021 só diz 'sub-judice' e os 2 jogos cancelados do FN; falta a nota da semifinal refeita depois da final; " + NA),
 ("BRAP1-008", "aberto", "1975 Antúsio 12 igual (FN: 11); " + NA),
 ("BRAP1-009", "corrigido", "'??'/'?' viraram autor vazio; 2009 Miro, Marclésio, Lecheva e Patrick Anderson tipo penalti, Azevedo tipo falta, sem o sufixo; 2003 'Demir'; nenhum autor com '?' no pacote; " + FR),
 ("BRAP1-011", "aberto", "1975 continua sem o São José 1-1 Trem de 26/10 (o São José x Trem do pacote é 1-0, sem data); 1973 só o Santana 5-2 Guarany de 12/08 (a página só tem esse); " + NA),
]

N = [
 ("BR8-N01", "bra-ap-1", "data herdada em jogos sem data (regressão)", "1973", "Trem; Independente-AP; Ypiranga-AP; Guarany-AP; Macapá; São José-AP; Amapá; Treze de Setembro",
  "pacote: os 5 jogos da lista 'JOGOS QUE FALTAM OS RESULTADOS' (Trem x Independente, Ypiranga x Independente, Macapá x Guarany, São José x Trem, Amapá x Treze de Setembro, awd 'placar desconhecido') entraram depois de 23/12 com a data 1973-11-18 do último jogo acima; Trem, Guarany-AP, Ypiranga-AP e Independente-AP ficam com 2 jogos em 18/11/1973 (Santana 5-1 Trem e Ypiranga 0-3 Guarani são desse dia)",
  "a página lista os 6 jogos sem data depois da tabela ('JOGOS QUE FALTAM OS RESULTADOS: Trem - Independente (Trem won) ...'); a data 18.11.1973 é só dos dois jogos de cima | SUGESTÃO: os 5 jogos sem data (vitória de placar desconhecido); fonte: https://www.rsssfbrasil.com/tablesae/ap1973.htm; mexer em: coleta/comum/rsssf.py (título de bloco sem data zera a data corrente) ou coleta/bra-ap-1/rsssf_ap1.py",
  "https://www.rsssfbrasil.com/tablesae/ap1973.htm", "media", "coleta-brasil", "aberto"),
 ("BR8-N02", "bra-es-1", "data herdada em jogos sem data (regressão)", "1998", "Rio Branco-ES; Comercial de Alegre; Mimosense; Estrela do Norte; Rio Branco de Venda Nova; Linhares EC",
  "pacote: os 3 jogos de 'Scores missing' (Rio Branco won Comercial = awd; Mimosense drew Comercial e Estrela do Norte drew Rio Branco-VN = emp) entraram depois de 23/12 com 1998-04-05, a data da rodada 11; Rio Branco-ES, Comercial, Estrela do Norte e Rio Branco de Venda Nova ficam com 2 jogos em 05/04/1998; e o Rio Branco x Linhares 'April 25th and 26th' (awd) ficou com 25/04",
  "a página dá os 3 jogos sem rodada nem data, depois da tabela da 1ª fase ('Scores missing:'); a rodada 5 da 2ª fase é 'April 25th and 26th' (D-228: sem data, com 'data entre 25/04 e 26/04') | SUGESTÃO: os 3 jogos sem data; o Rio Branco x Linhares sem data com a nota da D-228; fonte: https://www.rsssfbrasil.com/tablesae/es1998.htm; mexer em: coleta/comum/rsssf.py (bloco 'Scores missing' e 'Nth and Mth')",
  "https://www.rsssfbrasil.com/tablesae/es1998.htm", "media", "coleta-brasil", "aberto"),
 ("BR8-N03", "bra-es-1", "datas que sumiram (regressão)", "1998", "Linhares EC; Aracruz; Rio Branco de Venda Nova; Mimosense; Vitória-ES; Desportiva-ES; Estrela do Norte; São Mateus",
  "pacote: Linhares 3-1 Aracruz, Rio Branco-VN 1-1 Mimosense, Vitória 1-0 Desportiva e Estrela 1-1 São Mateus (rodada 6 da 1ª fase) perderam a data 1998-03-18 que tinham em 23/12 (agora vazia)",
  "a página põe a data antes do título da rodada: 'March 18th:' e na linha de baixo 'Round 6:' (o recado da parte 4 diz que nenhuma página faz isso; esta faz) | SUGESTÃO: 1998-03-18 nos 4 jogos (a data acima do título vale para a rodada de baixo, ou datas_corrigidas.csv); fonte: https://www.rsssfbrasil.com/tablesae/es1998.htm; mexer em: coleta/comum/rsssf.py (rodada sem data) ou data/coleta/bra-es-1/datas_corrigidas.csv",
  "https://www.rsssfbrasil.com/tablesae/es1998.htm", "media", "coleta-brasil", "aberto"),
 ("BR8-N04", "bra-es-1", "datas e fase da final (regressão)", "2024", "Vitória-ES; Rio Branco de Venda Nova; Rio Branco-ES; Porto Vitória",
  "pacote: semifinais Vitória 0-1 RBVN em 2024-04-23, RBVN 2-1 Vitória e Rio Branco 2-1 Porto Vitória em 2024-04-30 (em 23/12: 23/03, 31/03 e 30/03, do ogol), depois da final RBVN 1-2 Rio Branco (07/04) e Rio Branco 0-1 RBVN (13/04), que passou de 'Final' para 'Semifinal'; fases.csv de 2024 perdeu a 'Final' e a 'Semifinal' virou liga/pontos_corridos",
  "a página tem '23/04' e '30/04' em SEMIFINAIS, mas foi atualizada em 31/03/2024 ('Last updated: 31/03/2024'): é 23/03 e 30/03 (o ogol dá 23/03, 30/03 e 31/03; a página põe '24/03' no outro jogo da mesma rodada) | SUGESTÃO: 2024-03-23 e 2024-03-30 (e 31/03 do ogol para o RBVN x Vitória) em datas_corrigidas.csv; a final de volta na fase 'Final'; fonte: https://www.rsssfbrasil.com/tablesae/es2024.htm e o ogol; mexer em: data/coleta/bra-es-1/datas_corrigidas.csv (a regra da parte 5 'fica a página' não vale para data depois da atualização da página)",
  "https://www.rsssfbrasil.com/tablesae/es2024.htm", "media", "coleta-brasil", "aberto"),
 ("BR8-N05", "bra-ac-1", "autores com a contagem no nome (regressão)", "1950; 2009", "",
  "pacote: 12 autores com '(n)' no nome, gols novos depois de 23/12 (1950 +12, 2009 +45 gols): 'Josa (2)' (2 vezes, 2009-0018), 'Leonardo (2)', 'Artemar (3)', 'Carlinhos (2)', 'Rafael (2)', 'Araújo (2)', 'Aílton (2)', 'Testinha (2)', 'Juliano César (2)', 'Milton Melgar (2)' (2009) e 'Andremedes (2)' (1950), e 11 gols sem jogador ao lado deles",
  "a página escreve 'Leonardo(2) 19, 28' e 'Josa(2) ?, 80' = 2 gols do mesmo jogador; o leitor grava 1 gol com o '(2)' no nome e os outros sem autor | SUGESTÃO: n gols do jogador, sem o '(n)'; fonte: https://www.rsssfbrasil.com/tablesae/ac2009.htm; mexer em: coleta/comum/gols.py (o '(n)' sem minutos ou com '?')",
  "https://www.rsssfbrasil.com/tablesae/ac2009.htm", "baixa", "coleta-brasil", "aberto"),
 ("BR8-N06", "bra-ap-1", "punição com o sinal trocado (regressão)", "1995", "Amapá",
  "pacote: Amapá ajuste_pontos +3 e 4 pontos (classificação final e tabelas_publicadas: 4)",
  "a página: '5.Amapá 8 0 1 7 3-22 -4 +' e '+ - lost 5 points for using an ineligible player' = -4 pontos, ajuste -5; o leitor de tabela perde o sinal de '-4' | SUGESTÃO: ajuste_pontos -5 e pontos -4; fonte: https://www.rsssfbrasil.com/tablesae/ap1995.htm; mexer em: coleta/comum/punicoes.py e o leitor de tabela (pontos negativos)",
  "https://www.rsssfbrasil.com/tablesae/ap1995.htm", "baixa", "coleta-brasil", "aberto"),
 ("BR8-N07", "bra-pi-1", "placar com prorrogação contra duas fontes", "2009", "Comercial-PI; Oeiras AC",
  "pacote: 2009-05-24 Comercial-PI 1-3 Oeiras AC (2º Turno - Segunda fase; '90 minutos: 1-2; prorrogação: 0-1'); em 23/12 era 1-2",
  "Bola n@ Área: 'Comercial 2x1 Oeiras ... Na prorrogação: Comercial 0x1 Oeiras'; ogol 817232: 'Comercial-PI 2-2 (Pro.) Oeiras AC'; a página: '1-2 (aet 0-1)' (o 1-2 não fecha com a regra: com o Oeiras vencendo a ida 1-0, só há prorrogação se o Comercial vence a volta) | SUGESTÃO: 2-2 em placares_corrigidos.csv; fonte: https://www.bolanaarea.com/estaduais_pi_2009.htm e https://www.ogol.com.br/jogo/2009-05-24-comercial-pi-oeiras-ac/817232; mexer em: data/coleta/bra-pi-1/placares_corrigidos.csv",
  "https://www.rsssfbrasil.com/tablesfq/pi2009.htm; https://www.bolanaarea.com/estaduais_pi_2009.htm", "baixa", "coleta-brasil", "aberto"),
 ("BR8-N08", "bra-es-1", "autores com caractere quebrado", "2004-2007", "",
  "pacote: 17 autores com U+FFFD em 2004-2007 (W\ufffdldon, Yom\ufffdsio, \ufffdlcio, Roni\ufffd, Ronni\ufffd, Fai\ufffdli, G\ufffd, Big\ufffd, F\ufffd, Mo\ufffdses, Rafael Zar\ufffd), já em 23/12 (não é regressão)",
  "mesmo defeito do BRAC1-012 (páginas de 2004-2007 em outra codificação) | SUGESTÃO: ler as páginas na codificação certa e travar U+FFFD em gols.csv no testar_carga; fonte: https://www.rsssfbrasil.com/tablesae/es2005.htm; mexer em: coleta/bra-es-1/rsssf_es1.py e coleta/comum/testar_carga.py",
  "https://www.rsssfbrasil.com/tablesae/es2005.htm", "baixa", "coleta-brasil", "aberto"),
]

ids_ent = [r["id"] for r in csv.DictReader(open(os.path.join(SCRATCH, "abertos_BR8.csv"), encoding="utf-8"))]
ids_out = [r[0] for r in R]
assert sorted(ids_ent) == sorted(ids_out), (set(ids_ent) ^ set(ids_out))
for _, s, n in R:
    assert s in ("corrigido", "aberto", "nao-e-erro")
    assert n.endswith(FR) or n.endswith("no ar: não") or n.endswith("no ar: sim)") or n.endswith("no ar: sim"), n[-40:]
with open(os.path.join(SCRATCH, "reconf_BR8.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(os.path.join(SCRATCH, "novos_BR8.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
import collections
c = collections.Counter((i.split("-")[0], s) for i, s, _ in R)
print(sorted(c.items()), len(R), len(N))
