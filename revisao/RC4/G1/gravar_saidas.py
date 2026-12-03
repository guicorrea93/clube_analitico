"""RC4/G1: grava reconf_G1.csv e novos_G1.csv no SCRATCH (conferências em serie_a.py, serie_b.py, cdcopa.py, datas.py,
ingles.py, cadastro.py, sc018.py, conflitos.py, regressao.py)."""
import csv
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SCRATCH = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC4")

R = [
 ("SA-016", "aberto", "1986 sem os grupos E-H: banco e site com Criciúma 18 J, Inter de Limeira 18, Treze 16, Central 16 (48 clubes); Joinville x Sergipe segue 1x0 'W.O.' (Joinville 9V 12E 7D 30-30). D-12 aplicada: não. no ar: sim"),
 ("SA-017", "aberto", "Banco e site iguais a 22/11: 1979 Central 0x0 Vasco (15/11), Vasco 7V 5E 2D, River-PI 2V 2E 5D; 1984 Portuguesa 0x0 Botafogo (01/02), Portuguesa 7V 9E 6D 29-24. Nada mudou em corrigir_serie_a. no ar: sim"),
 ("SA-023", "aberto", "Tabela gol e site (ARTC/art) ainda com 'Josiel Da Rocha' (21 em 2007), 'Fernandao' e 'Andre Felipe' (2013), 'Luciano da Rocha Neves' (18 em 2020), 'Alerrandro Barra Mansa Realino de Souza' (15 em 2024), 'Kleber' (2008). no ar: sim"),
 ("SA-024", "aberto", "Avisos no ar: nota de 2005 (Máfia do Apito) e de 2016 (Chapecoense x Atlético-MG não disputado, 379 jogos; D-11 aplicada: sim). Falta: Brasiliense 0x1 Vasco (24/04/2005) sem resultado_especial 'awd' nem observação no banco (só 1999 tem awd). no ar: não"),
 ("SA-025", "aberto", "Banco: 1996 com 24 jogos sem data (Santos x Portuguesa sem data, obs 'Sep 18'); 1997 Vasco 2x0 Atlético-MG em 05/07 (obs 'Nov 4') e Santos 2x0 América-RN em 08/11. Nenhum CSV de datas revisadas na Série A. Site não mostra data. no ar: não"),
 ("SB-013", "aberto", "Tabela artilheiro sem 1971, 1988, 1989 e 1990; 2004 Rinaldo 13 e Kuki 13 empatados; 2016 'Bil' 15. Site (artof) igual. no ar: sim"),
 ("SB-017", "aberto", "Banco igual: sem data 1991 344 jogos, 1994 26, 1985 21, 1997 15, 1990 1; 1998 com 15 jogos em 06/10/1998 (rodadas 1 e 10). DATAS_REVISADAS não existe em serie_b/importar.py. Site não mostra data. no ar: não"),
 ("SC-016", "aberto", "Pacote, banco e site sem mudança (ex.: 1992 Nacional-AM 2x2 Tuna Luso, Rio Branco-MG 0x1 Marília; 1994 Caldas 1x3 Vila Nova-GO). 9 dos 12 a coleta anotou como não-erro (Bola confirma); os 3 de 1992/1994 ficam até jornal, consulta à Hemeroteca não feita. Obs: no 1994 a observação do pacote diz 'RSSSF 0-3 corrigido pelo ogol'. D-13 aplicada: parcial. no ar: sim"),
 ("SC-018", "corrigido", "D-02 A na C (eliminados pela campanha toda): 2008 Duque de Caxias 4º e Águia 5º; 2009 Rio Branco-AC 7º e Paysandu 8º, iguais no pacote, banco e site; Série D 2012 Comercial-PI 29º; 2010 fica pela geral da RSSSF (13º-16º empatados com 10 pts). D-02 aplicada: sim. no ar: sim"),
 ("SC-021", "nao-e-erro", "Prova Bola n@ Área: site/banco com 1995 384 jogos, 2011 106, 2012 194, 2001 1.124 gols e 2008 1.068 gols = soma do Bola; 1999 226 (2 desempates) e 2002 595 explicados no relatório (explicacoes.py); 2002 segue no QC-012. no ar: sim"),
 ("SD-011", "corrigido", "Semifinal 2013: Salgueiro 1x2 Botafogo-PB em 29/09 e Botafogo-PB 2x0 Salgueiro em 06/10/2013 no pacote e no banco (obs com súmula CBF jogo 186); site não mostra data, placares iguais. no ar: n/a (site sem datas)"),
 ("CB-005", "aberto", "1993, 1994, 2000, 2007, 2013 e 2014 já com o placar da fonte (ex.: 4 de Julho 0x2 Palmeiras 1993; ASA 0x2 Flamengo 2013). Ficam por D-13: 1990 América-RN 1x0 Santa Cruz e 1991 Vitória 0x0 Remo (pacote=banco=site), anotados na ficha; jornal não consultado. D-13 aplicada: parcial. no ar: sim"),
 ("CB-007", "corrigido", "1999 Náutico 0x1 Santa Cruz (28/01, Fase preliminar) no pacote/banco/site: 117 jogos e 65 clubes; 2007 sem Rio Branco-PR x Villa Nova-MG (115); 2019 só Aparecidense 2x0 Ponte Preta (120); 2021 Sergipe 0x0 Cuiabá e CRB x Goianésia (92 clubes). D-14 aplicada: sim. no ar: sim"),
 ("CL-023", "aberto", "Nome corrigido: 'Espírito Santo FC' (clube 768) no pacote, banco e site da D 2016-2018 (D-03 aplicada: sim). Falta o escudo: painel/escudos/espirito-santo-fc.webp é o do Gálatas EC (ogol 35176, ogol_auto.json). no ar: sim"),
 ("CL-024", "aberto", "Oeste, União Bandeirante, Rodoviária e Serrano já têm escudo no mapa ESCUDOS do painel/index.html publicado (Ferroviário do Recife também). Falta o Central-RJ (sem escudo). no ar: sim"),
 ("CL-025", "aberto", "Clube 42 segue 'Brasília EC' (nome_completo vazio) no banco e no site; chave 'Brasília EC' em baixar_escudos.py. no ar: sim"),
 ("CL-028", "aberto", "Pacotes certos (Alegrense = Alegre-ES na Copa; Guarani-MG = Divinópolis; Botafogo-DF DF/Guará; AA Araguaia Água Boa) e banco certo para Botafogo-DF e AA Araguaia; banco ainda com Alegrense 'Alegre - Espirito Santo' e Guarani-MG 'Divinopolis' (cidade de clube já existente não atualizada). Cidade não aparece no site. no ar: não"),
 ("CL-029", "aberto", "Das 38 cidades sugeridas, 12 entraram (América-CE, Bonsucesso, Botafogo-BA, Calouros do Ar, Ferroviário-PR, Olímpico-AM, Rodoviária, Serrano, Siderúrgica, Sport Belém, São Domingos, Água Verde); 26 clubes das Séries A/B seguem sem cidade (Aliança, CEUB, Central-RJ, Foz do Iguaçu EC, Santa Cruz-SE...). Cidade não aparece no site. no ar: não"),
 ("TL-002", "aberto", "Série A no banco com clube em 2 jogos no mesmo dia: 1999 12 jogos, 1994 4, 1963 3, 1997 3, 1989 2, 1991 2 (2008-2010 zerados); CSV de datas revisadas não aplicado. Site não mostra data. no ar: não"),
 ("TL-003", "aberto", "Série B: 2009 já sem conflito, mas 1989 (9 jogos, grupo J em 28/10/1989, 'Esportivo Passense' não casado) e 1981 (3) seguem; 1990 34, 1991 46 e 1998 6 (RC-001). Site não mostra data. no ar: não"),
 ("RV-003", "aberto", "1980 semifinais já em 04/05 e 07/05/1980 (ok); falta 1990 Moto Club 3x0 Treze (04/08) e Remo 2x0 Ceará (08/08), ambos da 4ª rodada antes da 1ª, e 1991 (344 jogos sem data; Juventude x Joinville em 03/02 e 03/03). no ar: não"),
 ("RV-005", "aberto", "painel/index.html publicado (dba097f6) sem mudança: .cp-jogo .m com justify-content:flex-end e lado() sem o <i class='nm'>; o nome longo do mandante segue cortado no começo em 420 px. no ar: sim"),
 ("RC-001", "aberto", "Conflitos iguais a 22/11 no banco: B 1990 34 jogos (ex.: Guarani 2 jogos em 18/08/1990), 1991 46 (Ubiratan x Grêmio Maringá ida e volta em 03/02), 1998 6 (rodadas 1 e 10 em 06/10); A 1997 Santos 2x0 América-RN em 08/11. no ar: não"),
 ("RC-002", "aberto", "Escudos trocados seguem: 'Operário-MT' (Op. FC Ltda) mostra o escudo do CEOV (página 'Clube Esportivo Operário Várzea-Grandense' em baixar_escudos.py) e 'EC Operário-MT' mostra o do Várzea Grande EC (ogol 3373); pacote da Copa ainda com 'ogol:Operário-MT:1998' no EC Operário-MT. no ar: sim"),
 ("RC-005", "aberto", "D 2014 segue 200 jogos e 515 gols no pacote, banco e site; os 3 W.O. (awd) somam 9 gols (o certo pela D-15 seria 506; fontes 503). D-15 aplicada: não. no ar: sim"),
 ("QA-001", "aberto", "Banco e site com Bahia 3x1 Ponte Preta (14/10/2001) e Fluminense 2x1 Ponte Preta (quartas, 05/12/2001). no ar: sim"),
 ("QA-002", "aberto", "1959 igual: Atlético-MG 2x0 Rio Branco-ES (site 36 jogos e 102 gols), Bahia 3x1 Santos em 03/03/1960, Ceará 2x1 ABC sem data, mandos/datas de Tuna x Ferroviário-MA, Athletico-PR x Hercílio Luz e Tuna x Sport como antes. no ar: sim"),
 ("QA-003", "aberto", "Banco: 1995 com 89 jogos sem data (Cruzeiro 0x0 Juventude sem data), 1974 12 sem data; 1999 rodada 11 em 18-19/08/1999 (fontes: 18-19/09). Datas revisadas não aplicadas. no ar: não"),
 ("QA-004", "aberto", "1988: 290 jogos, 96 com 'Penaltis: x-y' na observação e 0 com penaltis_mandante; site mostra 0 disputas de pênaltis em 1988. no ar: sim"),
 ("QA-005", "aberto", "1971 Grupo A segue com 12 jogos (ABC 0x0 Ferroviário do Recife 19/09, Campinense 3x3 ABC 10/10...), site 76 jogos e 179 gols e sem aviso na edição (nota vazia; a D-13 pedia aviso). D-13 aplicada: parcial (mantido, sem aviso nem jornal). no ar: sim"),
 ("QA-006", "aberto", "Banco e site: Atlético-BA 0x0 Central (16/09/1972). no ar: sim"),
 ("QA-007", "aberto", "Banco: Flamengo-PI x Remo em 27/01/1981 sem placar ('n/p'); o site não mostra o jogo (198 de 199). no ar: sim"),
 ("QA-008", "aberto", "Placares iguais (1971 Ferroviário-CE 1x1 e 0x1 Itabaiana; 1981 Flamengo-PI 3x1 e Ceará 1x0 Rio Negro-AM; 1991 Independência 0x3 Paysandu); jornal não consultado. D-13 aplicada: parcial (mantido). no ar: sim"),
 ("QA-009", "aberto", "Banco e site: Fortaleza 1x2 Ceará (23/02/1992) e Ceará 0x0 Fortaleza (15/03/1992), mando não invertido. no ar: sim"),
 ("QA-010", "aberto", "Banco e site: Democrata-GV 1x1 Sergipe (24/08/1994). no ar: sim"),
 ("QA-011", "aberto", "1982 América-MG x Uberaba e Criciúma x Athletico-PR seguem 'awd' sem placar (obs em inglês 'victory awarded to...'); o site não mostra os 2 jogos (132 de 134). no ar: sim"),
 ("QA-012", "aberto", "2009 sem conflito, mas Juventude 2x0 Figueirense (rodada 11) segue em 11/07/2009 (fontes: 14/07); 1989 grupo J todo em 28/10/1989 ('Esportivo Passense' não casado); 1981 e 1982 sem as datas da BNA. Site não mostra data. no ar: não"),
 ("QC-001", "corrigido", "As 17 disputas (2011-2021) conferidas por script no pacote, banco e site (ex.: 2014 Rio Branco-AC 1x1 Anapolina pên. 12-13; 2021 Campinense x América-RN 4-2; 2020 Fast-AM x Globo FC 6-5). no ar: sim"),
 ("QC-002", "corrigido", "Script nas listas saida_datas_3fontes e saida_tm_2026: os 58 jogos da C 2010/2013/2015/2019 e os 37 de 2026 com a data nova no pacote e no banco (ex.: 2019-08-08 Juventude 2-0 Tombense; 2010-07-17 Paysandu 6-2 Rio Branco-AC). Site não mostra data; arquivo publicado gerado do banco. no ar: n/a (site sem datas)"),
 ("QC-003", "corrigido", "Script: os 15 jogos da D (2010, 2013, 2021; final Madureira 0-2 América-AM em 27/10/2010; Atlético-AC 0-0 Fast-AM em 27/06/2021) e os 23 de 2026 com a data nova no pacote e no banco. Site não mostra data. no ar: n/a (site sem datas)"),
 ("QC-004", "corrigido", "Script: as 20 datas da Copa (2008, 2014, 2015, 2018, 2024) no pacote e no banco (ex.: 21/10/2015 São Paulo 1-3 Santos; 03/03/2024 Fluminense-PI 0-3 Fortaleza). no ar: n/a (site sem datas)"),
 ("QC-005", "corrigido", "Pacote, banco e site: 1995 Nacional-AM 1x0 Cristal (19/03) e 1998 Bahia 1x2 Botafogo-PB (18/02). no ar: sim"),
 ("QC-006", "corrigido", "Script na lista saida_datas_ogol_bola: os 100 jogos (C 47, D 22, Copa 31) com a data ogol+Bola no pacote e no banco (ex.: C 1981 2ª fase em 28/03; Copa 1990 Flamengo 3-0 Náutico em 13/09). Mas 10 voltas da Copa 2001 da lista foram para 14/03, o dia da ida (erro da própria fonte): regressão em G1-N01. Site não mostra data. no ar: n/a (site sem datas)"),
 ("QC-007", "aberto", "Copa limpa; as 4 observações do achado traduzidas. Sobram: C 1999 Brasil de Pelotas x Serra obs 'Nov 15 - annulled'; gols_texto em inglês em C 2001 Ferroviário-CE x River-PI e C 2003 Americano-RJ x Goytacaz; D 2011 (4 jogos com '[3] Played in Belém-PA... Table:') e D 2013 Tupi x Aparecidense ('[Aparecidense was expelled...]'), no pacote e no banco. Texto não aparece no site. no ar: não"),
 ("QC-008", "corrigido", "Ficha bra-copa-do-brasil.md (seção 9) diz que a preliminar entrou (Náutico 0-1 Santa Cruz, 28/01/1999, D-14 C); pacote, banco e site com 117 jogos. D-14 aplicada: sim. no ar: sim"),
 ("QC-009", "corrigido", "Vice de 1981 = 'Santo Amaro-PE' (clube 686, 'Manchete' no clube_nome 1999-2005) no pacote, banco e site; 'Manchete' não aparece mais no site da C. D-03 aplicada: sim. no ar: sim"),
 ("QC-011", "corrigido", "Pacote, banco e site: ABC 4x0 Vera Cruz-PE (14/07/2007). no ar: sim"),
 ("QC-012", "aberto", "A coleta anotou: só o de 2007 (QC-011) achou 4ª fonte; os outros 16 placares seguem com a RSSSF contra ogol+Bola (ex.: 1995 Itumbiara 0-0 Planaltina; 2003 Uberlândia 1-1 Francana), sem jornal nem tabela da pt conferida. no ar: sim"),
 ("SA-031", "aberto", "Série A 1987 segue com 18 clubes e 128 jogos (Primeira fase 120, Semifinal 4, Final Copa União 2, Final CBF 2), sem o Módulo Amarelo; Sport com 2 jogos. no ar: sim"),
 ("SB-026", "aberto", "Série B sem 1979, 1986 e 2000 (44 edições, nem no banco nem no site); 1987 Azul/Branco foram para a Série C por decisão do Guilherme de 24/11 (pedidos.md). D-10 aplicada: parcial (só a Série C). no ar: sim"),
 ("SC-029", "corrigido", "Série C com '1987 Azul', '1987 Branco' (92 jogos cada) e '2000' (398 jogos): pacote (oficial='não'), banco (edicao.oficial=0) e site (nota de edição não oficial, sem campeão). D-10 aplicada: sim. Ver G1-N02 e G1-N03. no ar: sim"),
 ("TL-005", "corrigido", "Coluna edicao.oficial no banco e regra no gerador (29e7c516): edição não oficial entra com jogos e participações, sem campeão (ED campeao vazio) e com o aviso na nota do Pódio; usado na Série C 1987/2000. As edições da B faltam no SB-026. D-10 aplicada: sim no painel. no ar: sim"),
]

NOVOS = [
 ("G1-N01", "bra-copa-do-brasil", "C jogos (datas)", "2001", "URT; Mixto; Comercial-MS; Juventude; Villa Nova-MG; Grêmio; Guajará; Rio Branco-AC; Ceará; Paraná; Goiânia; América-MG; Rio Negro-RR; São Raimundo; Sergipe; Botafogo; Palmas; Gama; Castanhal; Ponte Preta",
  "Pacote e banco: 10 confrontos da Primeira fase com ida e volta no mesmo dia, 14/03/2001 (ex.: URT 2-1 Mixto e Mixto 2-0 URT; Castanhal 0-1 Ponte Preta e Ponte Preta 8-1 Castanhal). As voltas eram 21/03/2001 (RSSSF) e foram para 14/03 pelo QC-006/QC-004 (datas_corrigidas.csv, 24/11)",
  "Regressão: o Bola n@ Área (copa_do_brasil_2001_tabela.htm) e o transfermarkt põem 'Jogos de Ida 14/03/2001' e 'Jogos de Volta 14/03/2001', erro da própria fonte (ida e volta no mesmo dia é impossível); a RSSSF dá 21/03 às voltas | SUGESTÃO: voltar as 10 voltas a 21/03/2001 (Gama 2-0 Palmas, Botafogo 2-1 Sergipe, Ponte Preta 8-1 Castanhal, Juventude 5-0 Comercial-MS, Rio Branco-AC 1-0 Guajará, América-MG 0-1 Goiânia, Grêmio 4-1 Villa Nova-MG, São Raimundo 6-0 Rio Negro-RR, Mixto 2-0 URT, Paraná 2-2 Ceará) e recusar no aplicador comum toda data que ponha os dois jogos de um confronto (ou um clube) no mesmo dia; fonte: https://rsssfbrasil.com/tablesae/cbr2001.htm e https://www.bolanaarea.com/copa_do_brasil_2001_tabela.htm; mexer em: data/coleta/bra-copa-do-brasil/datas_corrigidas.csv (tirar as 10 linhas de 2001-03-14 com 'QC-006') e coleta/comum/datas_corrigidas.py (conferência de conflito)",
  "https://www.bolanaarea.com/copa_do_brasil_2001_tabela.htm", "media", "coleta-brasil"),
 ("G1-N02", "bra-serie-c", "C jogos (datas)", "1987 Branco", "Sobradinho; Mixto; Operário-MS",
  "Banco: Sobradinho com 2 jogos em 25/10/1987 (Operário-MS 4x0 Sobradinho e Mixto 0x0 Sobradinho), Grupo G",
  "Na página do Bola n@ Área o 'Mixto 0x0 Sobradinho - 25/10/1987' vem fora de ordem, entre 08/11 e 12/11/1987 (erro de digitação da fonte; provável 11/11/1987) | SUGESTÃO: confirmar a data numa 2ª fonte (jornal da época ou ogol) e corrigir; até lá, observação no jogo; fonte: https://www.bolanaarea.com/serie_c_1987_md-branco.htm; mexer em: coleta/bra-serie-c/importar.py (montar_bola / dicionário de correção de data)",
  "https://www.bolanaarea.com/serie_c_1987_md-branco.htm", "baixa", "coleta-brasil"),
 ("G1-N03", "bra-serie-c", "E identidade de clube", "1987 Branco", "Operário-MT; CEOV Operário",
  "O Operário de Várzea Grande do Módulo Branco de 1987 aparece como 'Operário-MT' (o Operário FC Ltda, de 2002, hoje Várzea Grande EC); pacote clubes.csv com 'bola:Operário-MT:1987'",
  "Pela CL-007 (pedidos.md, identidade): três clubes, CEOV (1949), EC Operário (1996-2001) e Operário FC Ltda (2002); em 1987 só existia o CEOV | SUGESTÃO: 'CEOV Operário' na Série C 1987 Branco; fonte: https://www.bolanaarea.com/serie_c_1987_md-branco.htm ('OPERÁRIO (Várzea Grande/MT)') e docs/coleta/pedidos.md (CL-007); mexer em: coleta/bra-serie-c/importar.py (MANUAL_BOLA: 'Operário (MT)' de 1987 -> CEOV Operário)",
  "https://www.bolanaarea.com/serie_c_1987_md-branco.htm", "media", "coleta-brasil"),
]

ids_in = [r["id"] for r in csv.DictReader(open(SCRATCH / "abertos_G1.csv", encoding="utf-8"))]
ids_out = [r[0] for r in R]
assert sorted(ids_in) == sorted(ids_out), (set(ids_in) ^ set(ids_out))
with open(SCRATCH / "reconf_G1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"])
    for i in ids_in:
        w.writerow(next(r for r in R if r[0] == i))
with open(SCRATCH / "novos_G1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    for n in NOVOS: w.writerow(list(n) + ["aberto"])
from collections import Counter
print(len(R), Counter(r[1] for r in R))
