"""BR16: grava SCRATCH/RC6/reconf_BR16.csv e novos_BR16.csv (reconferência de fa589a5a9; MT por bcd2cd73c)."""
import csv, sys
S = sys.argv[1]
ids = [r["id"] for r in csv.DictReader(open(f"{S}/abertos_BR16.csv", encoding="utf-8"))]
FS = "banco/site: falta recarga"
R = {
 "SC-016": ("aberto", "Série C fa589a5a9: os 12 jogos iguais ao 6121ddd97 (só nomes Dom Pedro/Paraíso/Atl. Três Corações mudaram); 1981 Izabelense 1-1 Santo Amaro-PE, 1992 Nacional-AM 2-2 Tuna Luso e Rio Branco-MG 0-1 Marília, 1994 Caldas 1-3 Vila Nova-GO esperam jornal (D-13 C); D-13 aplicada: sim; no ar: sim"),
 "CB-005": ("aberto", "Copa fa589a5a9: placares iguais (só Dom Pedro -> Real Brasília em 2000 e 2009 e notas); 1990 América-RN 1-0 Santa Cruz e 1991 Vitória 0-0 Remo esperam jornal (D-13 C); D-13 aplicada: sim; no ar: sim"),
 "SP-018": ("aberto", "SP 1929 LAF igual ao 6121ddd97: falta o Paulista 11º com 13 pts e 21 j (tabela publicada 12º, 11 pts, 20 j); no ar: sim"),
 "SP-021": ("aberto", "SP: 36 casos clube-dia antes e agora, nenhum novo (as 16 datas do RC5-275 não criam caso); falta 2ª fonte; no ar: não (o site não mostra a data)"),
 "A2-024": ("aberto", "A2 fa589a5a9 só mudou o ano_fim (RC5-359): 1993 com 14 clubes em 3º; 2010 3º Guaratinguetá e 4º São Bernardo; 2012 3º Atlético Sorocaba e 4º Penapolense; a coleta deixou aberto; no ar: sim"),
 "QC-012": ("aberto", "Série C: os 16 jogos iguais (1995 Itumbiara 0-0 Planaltina, 1998 Icasa 2-1 EC Limoeiro, 2003 Uberlândia 1-1 Francana, 2005 Operário-MS 1-3 Cianorte); falta 4ª fonte; no ar: sim"),
 "RC4-011": ("aberto", "igual: Série C 1987 Branco Mixto 0-0 Sobradinho em 1987-10-25 ('data a conferir'), Sobradinho com 2 jogos no dia; falta 2ª fonte; no ar: não (o site não mostra a data)"),
 "BRASC1-010": ("aberto", "SC fa589a5a9: 1925, 1926, 1928, 1934, 1943 e 1945 seguem com 0 jogos e a nota 'edição sem jogos em nenhuma fonte' (o FN tem 14, 19 e 20 jogos de 1925, 1926 e 1934); D-60 aplicada: parcial; no ar: sim"),
 "CL4-022": ("aberto", "sistemático: no período só mudaram nomes e cidades de MG (Hellênico-MG e Ipanema em Belo Horizonte, BRAMG1-009), o Intercap da Série C 1995 (Paraíso do Tocantins, D-192) e o 3º Distrito novo do MT (Várzea Grande); os ambíguos seguem; no ar: sim"),
 "BRARJ1-009": ("aberto", "RJ fa589a5a9: placares iguais; só saiu o Botafogo 4-1 Fluminense de 23/02/1997 que vinha só do ogol (junta com o Fluminense 1-4 Botafogo da página, RC5-276); esperam jornal (D-13); D-13 aplicada: sim (mantém); no ar: sim"),
 "BRAMG1-003": ("aberto", "MG fa589a5a9: placares iguais ao 6121ddd97 (só nomes e a data de 1933); 116 diferenças do FN como em 26/12; D-13 aplicada: sim (mantém); no ar: sim"),
 "BRAMG1-009": ("corrigido", "clubes.csv de MG: '13 de Maio', 'Atlético Três Corações' (também na Série C 2001) e 'Nacional de Muriaé' nos 14 anos (1970-1994), Hellênico-MG e Ipanema em Belo Horizonte; Christovam Colombo, Progresso-BH e Syrio Horizontino já com BH; nenhum jogo mudou; agente 1 renomeia os clubes 1484, 1495 e 1532; " + FS),
 "BRAL1-005": ("aberto", "AL: casos clube-dia 27 -> 27 (saem os 4 de 20/04/2008 e entram 4 em 13/04/2008, RC5-279); as datas só do Bola seguem (D-13); D-13 aplicada: sim; no ar: não (o site não mostra a data)"),
 "BRPA1-008": ("aberto", "PA 1917 e 1938 iguais (29 e 13 jogos; Tuna Luso 1-2 Nacional-PA 26/06/1938); falta 3ª fonte (D-13); no ar: sim"),
 "BRAM1-005": ("aberto", "AM 1979 igual (Nacional-AM 4-0 Sul América 20/06; 2-0 Fast 12/09; desempate 1-0 Rio Negro 23/09); falta 3ª fonte (D-13); no ar: sim"),
 "BRC-001": ("corrigido", "AL 2025: Igaci 8º (7 J, 0 V, 0 p) rebaixado; os 7 W.O. sem gols com 'vencedor pela tabela publicada' (bate com a tabela da 1ª fase da página: Penedense 15, CSA 14, ASA 13, CRB 12, Coruripe 8, Murici 6, CSE 5, Igaci 0); CSA x CSE de 02 e 06/04 em 'Torneio extra', como em 2022; nota na edição; " + FS),
 "RC5-017": ("aberto", "PE fa589a5a9: 1924 (41 x 48), 1941 (35 x 42), 1946 (27 x 31) iguais, sem os W.O. por desistência que a página conta; D-60 aplicada: parcial; no ar: sim"),
 "RC5-100": ("aberto", "parcial: casos clube-dia 6121ddd97 -> fa589a5a9 (minha contagem): RS 37->21 (1979, RC5-143), AM 8->5 (2020), PR 33->31 (1963), PE 18->17 (2000), AL 27->27 (troca 20/04 por 13/04/2008), BA 21, GO 8, MG 6, MT 16, PA 3, SC 9, A2 16, Série C 3, nenhum novo além do AL; falta 2ª fonte; no ar: não (o site não mostra a data)"),
 "RC5-142": ("corrigido", "PR fa589a5a9: 1980 33 jogos do 'Toledo FC' e 1996 9 do 'Toledo FC' e 24 do 'Maringá FC 1995'; o 'Toledo' (2006-2021) e o 'Maringá' (2014-2026) sem jogos desses anos; clubes.csv com fn:Toledo FC:1980, fn:Toledo EC:1996 e fn:Maringá FC:1996 nos cadastros antigos; mesmos ids; " + FS),
 "RC5-143": ("corrigido", "RS 1979: os 9 jogos em 04/04 (Brasil de Pelotas 1-0 Bagé, Caxias 1-1 Esportivo, Estrela 1-1 Gaúcho) e 05/04 (Grêmio 3-1 Farroupilha, Novo Hamburgo 1-0 14 de Julho e outros 4); 9 jogos ficam em 01/04, sem clube com 2 jogos; " + FS),
 "RC5-144": ("corrigido", "PR 1963: o 2º Guarani (Bandeirantes) 1-3 Cambará sem data; entram os dois Cambará W-0 Santa Mariana (29/09 e o do bloco '[date unknowed]', sem data), como a página; o Cambará fica com 10 J e 9 V no returno, como a tabela da página; 133 ids de 1963 mudam de jogo; " + FS),
 "RC5-146": ("corrigido", "SP fa589a5a9: +454 gols, 0 jogos com dois colchetes; 2001/2003/2004 ida e volta com os seus autores (ex.: 2001 Ponte Preta 3-3 Botafogo-SP: Washington 15', 29', Piá; César, Augusto, Leandro pen, como a página sp2001); 117 de 121 jogos de 2022/2024/2025 com os gols lidos, todos com a conta igual ao placar; amostra contra a página (sp2022 Botafogo 1-1 Corinthians Helinho Paraíba/Raul Gustavo; sp2024 Ituano 1-1 Mirassol Pablo Diogo/Isaque) certa; ficam 4 com o texto ('e (penâlti) 69'' e 'do 2º'); " + FS),
 "RC5-179": ("aberto", "Série C 1987 Azul/Branco e 2000 iguais (classificação sem mudança): falta 'acesso' de quem subiu pelo regulamento; no ar: sim"),
 "RC5-242": ("aberto", "não feito; motivo verdadeiro: o painel não mostra o rótulo das tabelas publicadas (gerar_dashboard_v2 só usa tabela_publicada para saber se a edição tem dados) e jogos/classificação não mudam; Série D 2015 B4 como 'Primeira fase, Grupo A5' e B5 como 'Oitavas de final'; no ar: não"),
 "RC5-243": ("corrigido", "Copa 1999: 0 jogos com a nota de intervalo (eram 56); " + FS),
 "RC5-244": ("corrigido", "Copa 1994 quartas: 1994-06-04, 06-14 e 06-19 com 'dia do ogol, fora do intervalo que a página dá (05/06 a 12/06)'; os 3 de dentro com 'data entre 05/06 e 12/06 (a página dá só o intervalo; dia do ogol)'; D-245 aplicada: sim; " + FS),
 "RC5-271": ("corrigido", "nos 14 estaduais do grupo, as 246 linhas com ajuste dizem 'bônus de N pontos' ou 'desconto de N pontos' (tabela ou nota da página) com o sinal certo (ex.: SC 2015 Avaí -6, PA 28 linhas); Séries C e D 'punição de pontos (Wikipédia)'; a A2 2001 Sãocarlense -5 'ver o relatório da coleta'; " + FS),
 "RC5-272": ("corrigido", "AM 2020: os 13 jogos da 2ª fase, semifinais, 3º lugar e final em 2021-02-15..2021-03-01; ano_fim 2021; casos clube-dia do AM 8 -> 5; " + FS),
 "RC5-274": ("corrigido", "PE 2000: 2000-0070 Ferroviário Serra Talhada 0-3 Vitória das Tabocas (22/04, rodada 5) no lugar do 0-3 Santa Cruz; Santa Cruz 29 J 52 p, Vitória das Tabocas 18 J 16 p; " + FS),
 "RC5-275": ("corrigido", "SP: as 16 datas iguais às de cbd8bd23 (1995 nove: Corinthians 0-0 Santos 15/03, Ponte Preta 2-2 São Paulo 29/03...; 1969 Santos 2-1 América 19/03; 1988; 1994; 1998 dois; 2004; 2014); 350 ids do SP mudam de jogo pela nova ordem das datas; " + FS),
 "RC5-276": ("corrigido", "RJ 1997-1998: os 21 jogos com a data do fim da linha (Vasco 1-0 Bangu 18/01/1998, Vasco 5-0 Americano 01/02/1998, Fluminense 1-4 Botafogo 23/02/1997...), todos iguais à lista do BR9; sai o Botafogo 4-1 Fluminense só do ogol; 165 ids de 1997-1998 mudam de jogo; " + FS),
 "RC5-277": ("corrigido", "RS 1995: Primeira fase Ypiranga-RS 1-0 Internacional em 15/04 e Fase final em 19/07; " + FS),
 "RC5-278": ("corrigido", "BA 1999 Bahia 1-1 Camaçari 15/05 e Vitória 1-0 Poções 16/05; 1997 Juazeiro 1-1 Bahia e Poções 0-4 Vitória 29/05, Bahia 4-2 Juazeiro 01/06, Vitória 2-1 Poções 02/06; " + FS),
 "RC5-279": ("aberto", "parcial: 2004 ida Coruripe 3-2 Corinthians-AL sem data e volta 09/05 (certo); 2008 voltas das semis em 13/04 (página), mas o mesmo 13/04 é o da rodada 10 na página e no ogol: ASA, CRB, CSA e Coruripe com 2 jogos em 13/04 (o conflito só mudou de dia); 1927 falta: CRB e Tiradentes W.O. Flamengo-AL seguem em 1927-09-11 (a correção de rsssf_al1.py procura 'WO-0', mas a página escreve 'W0-0', com zero, e linhas CRLF); no ar: não (o site não mostra a data)"),
 "RC5-280": ("corrigido", "MG 1933: América-MG 4-1 Retiro em 1934-01-21 (e os 8 autores do Sport-MG 3-5 Tupynambás agora lidos, sem o '[1934, Jan 21]'); " + FS),
 "RC5-281": ("corrigido", "SC 2016: Guarani-SC 9º e Camboriú 10º rebaixados, Avaí 8º; " + FS),
 "RC5-282": ("corrigido", "RJ 2015: Nova Iguaçu x Boavista em 'Torneio de rebaixamento'; Boavista-RJ 14º, Nova Iguaçu 15º rebaixado, Barra Mansa 16º rebaixado; " + FS),
 "RC5-355": ("corrigido", "BA 1951: Guarany-BA 6º, 10 pts, ajuste -2, com a nota da edição (as duas tabelas da página); " + FS),
 "RC5-356": ("corrigido", "RS 1989: Passo Fundo 24 pts sem ajuste; Inter de Santa Maria -5 (15 pts, rebaixado), Aimoré +2, Esportivo +1, com a nota da página na edição; " + FS),
 "RC5-357": ("aberto", "não feito; motivo verdadeiro: o FN de 1997 tem 0 jogos no arquivo da revisão (revisao/BRC/fn_jogos.json) e não há ogol de 1997; MT (bcd2cd73c) 1997 Mixto 2-2 Barra do Garças e Sorriso EC 3-1 Mixto em 06/05, com a nota na edição com as duas datas; no ar: não (o site não mostra a data)"),
 "RC5-358": ("corrigido", "PR 2022-0002 FC Cascavel x Rio Branco-PR sem gols, 'awd', nota 'W.O.: vitória do FC Cascavel; placar dado 3-0'; D-59 aplicada: sim; " + FS),
 "RC5-359": ("corrigido", "A2: ano_fim = ano do último jogo nas 17 edições (1948->1949 ... 1986->1987); Série C 1987 Branco ano_fim 1988; " + FS),
}
assert set(R) == set(ids), (set(ids) - set(R), set(R) - set(ids))
with open(f"{S}/reconf_BR16.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"])
    for i in ids: w.writerow([i, *R[i]])
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
N = [
 ["BR16-N01", "bra-rs-1", "B punição tirada contra a página (regressão do RC5-363)", "2003", "Palmeirense",
  "pacote fa589a5a9: Palmeirense 16º, 26 J 5 V 6 E 15 D, 21 pts, ajuste 0 (no 6121ddd97, no site: 19 pts, ajuste -2)",
  "a tabela da página rs2003 dá '13.Palmeirense 26 5 6 15 25-52 19 Relegated': 5 V e 6 E fecham com 21, a página dá 19, logo a tabela da página NÃO fecha sem ajuste e a regra nova do RC5-363 não vale aqui | SUGESTÃO: voltar o -2 (19 pts) com a nota 'desconto de 2 pontos (tabela da página)'; conferir os outros da mesma regra: GO 1976, GO 2002, PE 2004, PR 1972, RJ 2004, RS 1996 e CE 1994 fecham (conferi); fonte: https://rsssfbrasil.com/tablesr/rs2003.htm (cache data/coleta/bra-rs-1/rsssfbrasil/rs2003.htm); mexer em: coleta/comum/punicoes.py (regra do RC5-363: só tirar quando a tabela geral fecha)",
  "https://rsssfbrasil.com/tablesr/rs2003.htm", "media", "coleta-brasil", "aberto"],
 ["BR16-N02", "bra-sp-1; bra-rj-1; bra-pr-1; bra-ba-1; bra-rs-1; bra-al-1", "C partida_id que mudaram de jogo (não ditos no recado)", "SP 1969, 1988, 1994, 1995, 1998, 2004, 2014; RJ 1997, 1998; PR 1935, 1963; BA 1953, 1960, 1999; RS 1995; AL 2004", "",
  "pacote fa589a5a9 x 6121ddd97 (casando pelo conteúdo): 747 ids com outro jogo: SP 350, RJ 165, PR 141, BA 65, RS 24, AL 2 (mais MT 1942: 13, no bcd2cd73c); vêm das datas novas (RC5-275, 276, 277, 278, 279) e dos W.O. que entraram (BA 1953/1960, PR 1935/1963), que reordenam os ids da edição",
  "o recado da parte C diz 'partida_id que mudam de jogo: só AP 1975 (6 jogos)'; as partes A e B não dizem nada | SUGESTÃO: dizer ao agente 1 a lista por edição (revisao/RC6/BR16/jogos_saida.txt); nada a mexer nos dados; fonte: revisao/RC6/BR16/jogos.py; mexer em: docs/coleta/pedidos.md (recado)",
  "revisao/RC6/BR16/jogos_saida.txt", "baixa", "coleta-brasil", "aberto"],
 ["BR16-N03", "bra-rj-1; bra-go-1; bra-ba-1", "D nomes de jogadores com caractere quebrado", "RJ 2003, 2004; GO 2001; BA 2003, 2004", "vários",
  "pacote fa589a5a9 gols.csv: RJ 68 autores com U+FFFD (2003 55, 2004 13; 6 novos do leitor de dois colchetes: 'Adem�lson', 'L�o Lima', 'Z� Carlos', 'F�bio Bala'), GO 2001 123 ('T�lio', 'Ara�jo', '�nderson', 'M�rio S�rgio'), BA 2003-2004 29 ('Z� Roberto', 'N�dson'); fora dos RC5-268/364 e BRAC1-012",
  "as páginas dessas edições vêm com a codificação quebrada | SUGESTÃO: a mesma leitura do BRAC1-012/RC5-364 (uma só leitura por nome, ou o nome do ogol/FN do mesmo jogo); fonte: https://rsssfbrasil.com/tablesr/rj2003.htm; mexer em: coleta/comum/observacao.py ou o leitor de autores (rsssf.py)",
  "https://rsssfbrasil.com/tablesr/rj2003.htm", "baixa", "coleta-brasil", "aberto"],
 ["BR16-N04", "bra-pe-1; bra-sc-1", "B rebaixado que falta (regra escrita '2 últimos')", "PE 2020; SC 2015", "Petrolina; Hermann Aichinger",
  "pacote fa589a5a9: PE 2020 só o Decisão rebaixado (novo; no 6121ddd97 nenhum), Petrolina 8º sem marca; SC 2015 só o Marcílio Dias rebaixado (novo; no 6121ddd97 nenhum)",
  "PE 2020: a página diz 'os dois últimos são rebaixados' e o Quadrangular de Descenso termina Sport 9, Vitória 4, Petrolina 2, Decisão 1; nem Petrolina nem Decisão jogam o PE 2021 do pacote. SC 2015: a página diz 'Os dois últimos são rebaixados'; Hermann Aichinger e Marcílio Dias não jogam o SC 2016 do pacote (o quadrangular dá Guarani 9 e Hermann 10: o 2º rebaixado precisa de fonte) | SUGESTÃO: PE 2020 Petrolina rebaixado; SC 2015 o 2º rebaixado pela Wikipédia/FN; fonte: https://rsssfbrasil.com/tablesfq/pe2020.htm, https://rsssfbrasil.com/tablessz/sc2015.htm; mexer em: coleta/comum/rebaixamento.py (com a ordem da D-247 os 'últimos' da classificação não são os do quadrangular) ou rebaixado manual",
  "https://rsssfbrasil.com/tablessz/sc2015.htm", "baixa", "coleta-brasil", "aberto"],
]
with open(f"{S}/novos_BR16.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(CAB); w.writerows(N)
print(len(ids), "ids;", len(N), "novos")
