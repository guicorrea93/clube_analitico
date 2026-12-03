"""Grava SCRATCH/achados_BRB.csv (achados da 4ª rodada do grupo BRB). Uso: python -I revisao/BRB/achados.py <pasta scratch>"""
import csv
import sys
from collections import Counter
from pathlib import Path

FN = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={}&lang=pt-br"
RS = "https://rsssfbrasil.com/{}"
A = []


def a(id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem="coleta-brasil", sit="aberto"):
    A.append([id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------- Catarinense
a("BRASC1-001", "bra-sc-1", "A vice / F aba Pódio", "1967, 1969, 2004", "Marcílio Dias; América-SC; Hermann Aichinger",
  "painel e banco: vice Guarani-SC (1967), Criciúma (1969), Chapecoense (2004). O edicoes.csv já traz o vice certo, mas a "
  "classificacao_final dá situacao 'vice' ao 2º da tabela, e o painel lê a classificação",
  "pt (predefinição Campeões do Catarinense): 1967 Marcílio Dias, 1969 América, 2004 Atlético de Ibirama (= Hermann Aichinger); "
  "Futebol Nacional (resumo SC): 1967 Marcílio Dias, 1969 América, 2004 Hermann Aichinger | SUGESTÃO: o clube de VICES_MANUAIS "
  "fica com situacao 'vice' (2004: ordem do quadrangular final, Hermann 2º e Chapecoense 3º); 1967 e 1969: o vice entra na "
  "classificação (a página só traz parte da fase) ou a edição leva nota; fonte: "
  "https://pt.wikipedia.org/wiki/Campeonato_Catarinense_de_Futebol_Masculino ; mexer em: coleta/bra-sc-1/pacote.py (linhas_cf: "
  "hoje 'vice' vai para pos 2; usar VICES_MANUAIS)",
  "https://pt.wikipedia.org/wiki/Campeonato_Catarinense_de_Futebol_Masculino ; https://futebolnacional.com.br (resumo SC)", "alta")
a("BRASC1-002", "bra-sc-1", "A vice", "1960", "Marcílio Dias",
  "vice Avaí (o Avaí não jogou a fase final: venceu a Zona Sul e foi substituído pelo Hercílio Luz)",
  "RSSSF sc1960 'Classificação Final': 1º Metropol, 2º Marcílio Dias e Caxias empatados, 4º Comercial; pt: vice Marcílio Dias; "
  "FN: 'Caxias / Marcílio Dias (dividido)' | SUGESTÃO: vice Marcílio Dias, com nota (empatado com o Caxias no quadrangular); a "
  "'Final' Avaí x Metropol é a final da Zona Sul; fonte: https://rsssfbrasil.com/tablessz/sc1960.htm ; mexer em: "
  "coleta/bra-sc-1/importar.py (VICES_MANUAIS['1960']) e rsssf_sc1.py (FASE_ANO de 1960)",
  RS.format("tablessz/sc1960.htm"), "alta")
a("BRASC1-003", "bra-sc-1", "A vice", "1973", "Juventus de Rio do Sul",
  "vice Figueirense (3º do quadrangular final)",
  "RSSSF sc1973 'Final Table: 1. Avaí 10, 2. Juventus 06, 3. Figueirense 03' e 'General Table: 2. Juventus - second place'; pt: "
  "Atlético Alto Vale 'sob o nome de Juventus Atlético Clube'; FN: Juventus(RS) | SUGESTÃO: vice Juventus de Rio do Sul; fonte: "
  "https://rsssfbrasil.com/tablessz/sc1973.htm ; mexer em: coleta/bra-sc-1/importar.py (VICES_MANUAIS['1973'] e o 'Juventus' "
  "de 1973 em NOME_ANO -> rs:Juventus de Rio do Sul)",
  RS.format("tablessz/sc1973.htm"), "alta")
a("BRASC1-004", "bra-sc-1", "A vice / C jogos", "1976", "Juventus de Rio do Sul",
  "vice Figueirense; o pacote tem a final cancelada (Joinville 1-0 Figueirense e Figueirense 0-0 Joinville, os dois com a data "
  "1976-08-22) e não tem os 2 jogos da nova final",
  "RSSSF sc1976: 'o Juventus (RSU) ganhou os pontos da partida contra o Figueirense disputada em 08 Ago... A final entre Joinville "
  "e Figueirense foi cancelada... Nova final: [03 Out 1976] Juventus (RSU) 0-1 Joinville; [10 Out 1976] Joinville 1-0 Juventus "
  "(RSU)'; pt e FN: vice Juventus | SUGESTÃO: final cancelada fora (ou fase 'Desempate' com nota), nova final com os 2 jogos, "
  "Juventus x Figueirense de 08/08 como 'awd' 1-0 Juventus, vice Juventus de Rio do Sul; fonte: "
  "https://rsssfbrasil.com/tablessz/sc1976.htm ; mexer em: coleta/bra-sc-1/rsssf_sc1.py (CORRECOES de sc1976) e importar.py "
  "(JOGOS_ANULADOS, VICES_MANUAIS)",
  RS.format("tablessz/sc1976.htm"), "alta")
a("BRASC1-005", "bra-sc-1", "E clubes", "1949-1999", "Juventus-SC; Juventus de Rio do Sul; Atlético-SC",
  "'Juventus-SC' junta o Juventus de Porto União (1949) e o Juventus AC de Rio do Sul (1957-1995); o mesmo Juventus de Rio do "
  "Sul também é 'Juventus de Rio do Sul' (1976-1978). Em 1998 e 1999 o 'Atlético' da página virou 'Atlético-SC' (clube de "
  "1931-1999) e não o Atlético Alto Vale",
  "RSSSF sc1949 'Juventus (Porto União)'; sc1979 'Juventus Atlético Clube' (Rio do Sul); sc1976 'Juventus (RSU)' e "
  "'Juventus (JGA)'; FN 1998 e 1999: 'Alto Vale' nos jogos que o pacote dá ao Atlético-SC | SUGESTÃO: um cadastro para o "
  "Juventus AC de Rio do Sul em todas as temporadas, outro para o de Porto União (1949), conferindo ano a ano com a lista de "
  "participantes de cada página; 1998-1999 'Atlético' -> Atlético Alto Vale; fonte: https://rsssfbrasil.com/tablessz/sc1979.htm ; "
  "mexer em: coleta/bra-sc-1/importar.py (NOME_CODIGO / NOME_ANO)",
  RS.format("tablessz/sc1949.htm") + " ; " + RS.format("tablessz/sc1998.htm"), "media")
a("BRASC1-006", "bra-sc-1", "C datas", "1948, 1949, 1954, 1957, 1958, 1966, 1976, 1983, 1989", "",
  "ida e volta com a mesma data (páginas em duas colunas), 37 pares: ex. 1966 Metropol 3-1 Comercial e Comercial 4-1 Metropol "
  "em 1967-04-02; 1949 Olímpico 4-2 Atlético e Atlético 2-3 Olímpico em 1950-03-19 (lista em revisao/BRB/saida_repetidos.txt)",
  "datas da página lidas na coluna errada; o FN tem datas diferentes para os dois jogos em parte dos casos | SUGESTÃO: cada "
  "jogo com a data da sua coluna; o que não der, data vazia; fonte: páginas sc<ano>.htm e FN; mexer em: "
  "coleta/bra-sc-1/rsssf_sc1.py (_duas_colunas)",
  "revisao/BRB/saida_repetidos.txt", "media")
a("BRASC1-007", "bra-sc-1", "B classificação / C fases", "1982, 1991", "",
  "1982: 307 jogos, até 4 jogos do mesmo par na mesma fase ('2º Turno' com 131 jogos) e grupos com rótulo da página ('GRUPO 8: "
  "Avaí, Chapecoense e Internacional'); 1991: 332 jogos, 4 jogos por par na 'Segunda fase', sem data",
  "FN 1982: 172 jogos registrados, casados 171, placar igual só 92 (o casamento pega a perna errada porque as fases estão "
  "misturadas); FN 1991: 245 jogos | SUGESTÃO: refazer as fases de 1982 e 1991 pela página (turnos e grupos de cada turno) e "
  "conferir com as tabelas; fonte: https://rsssfbrasil.com/tablessz/sc1982.htm ; mexer em: coleta/bra-sc-1/rsssf_sc1.py "
  "(FASE_ANO de 1982 e 1991)",
  RS.format("tablessz/sc1982.htm"), "media")
a("BRASC1-008", "bra-sc-1", "F aba História", "1933", "",
  "painel: '101 edições' e 1933 fora da lista (edição sem jogos e sem campeão); pacote e banco têm 102",
  "pacote edicoes.csv 1933 (sem campeão, com observação) | SUGESTÃO: o painel mostra a edição sem campeão ('não terminou') ou "
  "o cartão explica; mexer em: gerar_dashboard_v2.py (ED/EDS de edição sem campeão)",
  "https://clubeanalitico.pages.dev/?c=bra-sc-1#historia/podio", "baixa", "banco-painel")
a("BRASC1-009", "bra-sc-1", "D artilheiros", "1973, 2001", "",
  "1973 Toninho (Avaí) 18; 2001 Mahicon Librelato 19",
  "FN: 1973 Toninho 16; 2001 Mahicon Librelato 21 (75 de 77 edições batem) | SUGESTÃO: 3ª fonte (pt da edição); sem ela, "
  "anotar a divergência; mexer em: coleta/bra-sc-1/pacote.py (artilheiros)",
  "revisao/BRB/saida_artilheiros.txt", "baixa")
a("BRASC1-010", "bra-sc-1", "C cobertura", "1925-1945 (sem jogos); 1950-1993", "",
  "edições sem jogos 1925, 1926, 1928, 1934, 1943, 1945; parciais 1964 (24 jogos), 1967 (9), 1974 (17), 1979 (47), 1980 (51) e "
  "outras",
  "Futebol Nacional tem: 1925 14, 1926 19, 1934 20, 1964 186, 1967 65, 1974 95, 1979 298, 1980 365, 1981 237, 1983 301 jogos "
  "(lista em revisao/BRB/saida_fn_CE_GO_SC_BA_PE.txt) | SUGESTÃO: completar pelo FN (uma página por edição, em lote), conferindo "
  "com as tabelas da RSSSF; mexer em: coleta/bra-sc-1 (novo baixar_fn.py)",
  FN.format("3FCF16842251D9FA3D6D1B0A9D3FB678") + " (exemplo: 2015)", "media")
# ---------------- Goiano
a("BRAGO1-001", "bra-go-1", "A vice / B rebaixados / C jogos", "1990", "Mineiros; Itumbiara; Rio Verde-GO",
  "vice Goiânia; pódio no ar: 2º Goiânia, 3º Vila Nova; a 'Fase final' é o grupo do rebaixamento; 6 rebaixados (Vila Nova, "
  "Atlético, Quirinópolis, Jataiense, Itumbiara, Rio Verde); faltam os play-offs das duas fases (146 jogos; FN 158)",
  "RSSSF go1990: 'Finals May 16/20 GOIÁS 4-3 MINEIROS (1-1, 3-2)'; 'FINAL STANDINGS: 2. Mineiros'; só Itumbiara e Rio Verde "
  "'Relegated'; en e FN: vice Mineiros | SUGESTÃO: ler as séries 'May 9/12 A x-y B (a-b, c-d)' (2 jogos cada), fase 'Torneio de "
  "rebaixamento' para o grupo, vice Mineiros, rebaixados Itumbiara e Rio Verde; fonte: https://rsssfbrasil.com/tablesfq/go1990.htm ; "
  "mexer em: coleta/bra-go-1/rsssf_go1.py (CORRECOES e FASE_ANO de 1990) e pacote.py (rebaixados_rsssf)",
  RS.format("tablesfq/go1990.htm"), "alta")
a("BRAGO1-002", "bra-go-1", "B rebaixados", "2000", "Aparecida-GO; Vila Nova-GO",
  "2000: rebaixados só Minaçu, Atlético-GO, Goiatuba e Itumbiara",
  "RSSSF go2000 'Relegation Table': também Aparecida e Vila Nova 'Relegated' (o Vila Nova não foi ao jogo de 24/06 e caiu) | "
  "SUGESTÃO: + Aparecida-GO e Vila Nova-GO; fonte: https://rsssfbrasil.com/tablesfq/go2000.htm ; mexer em: "
  "coleta/bra-go-1/pacote.py (rebaixados_rsssf: o nome do Vila Nova na linha '14.Vila Nova 0 0 ...' não casou)",
  RS.format("tablesfq/go2000.htm"), "alta")
a("BRAGO1-003", "bra-go-1", "A vice", "1958", "Atlético-GO ou Vila Nova-GO",
  "vice Vila Nova-GO (2º da tabela da RSSSF, 18 pontos; Atlético 17)",
  "pt (lista), en e FN: vice Atlético Goianiense; RSSSF go1958: 2. Vila Nova 18, 3. Atlético 17 | SUGESTÃO: decisão D-BRB-02; "
  "recomendação: Atlético-GO, com nota da tabela da RSSSF; mexer em: coleta/bra-go-1/importar.py (VICES_MANUAIS)",
  RS.format("tablesfq/go1958.htm") + " ; https://en.wikipedia.org/wiki/Campeonato_Goiano", "alta")
a("BRAGO1-004", "bra-go-1", "A vice", "1985", "Goiânia ou Goiás",
  "vice Goiânia (2º do hexagonal final)",
  "RSSSF go1985: hexagonal '02. GOIÂNIA', mas 'OVERALL TABLE: 02. GOIÁS 44'; pt: Goiânia; en e FN: Goiás | SUGESTÃO: manter "
  "Goiânia (2º da fase decisiva, como a pt), com nota; decisão D-BRB-03; mexer em: coleta/bra-go-1/importar.py (OBS_EDICAO)",
  RS.format("tablesfq/go1985.htm"), "baixa")
a("BRAGO1-005", "bra-go-1", "E clubes", "1964, 1970", "São Luís/SLMB; São Luís",
  "dois cadastros para o São Luís FC de São Luís de Montes Belos: 'São Luís/SLMB' (1964) e 'São Luís' (1970)",
  "RSSSF go1964 e go1970: 'SÃO LUÍS Futebol Clube (São Luís de Montes Belos)' nas duas | SUGESTÃO: um cadastro só, com a cidade "
  "no nome; o 'São Luís/G' (Goiânia, 1955-1957) fica à parte, com nome sem barra; fonte: https://rsssfbrasil.com/tablesfq/go1970.htm ; "
  "mexer em: coleta/bra-go-1/importar.py (NOME_CODIGO) e clubes_go1.py (MANUAL_NOVO)",
  RS.format("tablesfq/go1964.htm"), "media")
a("BRAGO1-006", "bra-go-1", "E nome de exibição", "1955-1964", "Botafogo/BA; São Luís/G; São Luís/SLMB",
  "nomes com barra e sigla da página no painel ('Botafogo/BA' parece clube da Bahia)",
  "RSSSF go1962/go1964 'Botafogo/BA' (sigla de cidade de Goiás) | SUGESTÃO: nome com a cidade por extenso, depois de achar a "
  "cidade (lista de participantes da página ou FN); mexer em: coleta/bra-go-1/clubes_go1.py (MANUAL_NOVO)",
  RS.format("tablesfq/go1962.htm"), "baixa")
a("BRAGO1-007", "bra-go-1", "C jogo repetido", "1994", "Goiás x Vila Nova-GO",
  "Final de 18/12/1994 Goiás 2-0 Vila Nova-GO duas vezes",
  "FN 1994: um jogo nessa data | SUGESTÃO: tirar o repetido; mexer em: coleta/bra-go-1/importar.py (JOGOS_ANULADOS ou correção "
  "da página go1994 em rsssf_go1.py)",
  RS.format("tablesfq/go1994.htm"), "media")
a("BRAGO1-008", "bra-go-1", "C placar", "2007", "Goiânia x Rioverdense",
  "24/02/2007 Goiânia 1-2 Rioverdense",
  "FN e ogol: 0-2 | SUGESTÃO: 0-2; fonte: FN (Goiano 2007) e data/coleta/bra-go-1/ogol/go1_2007.json; mexer em: "
  "coleta/bra-go-1/importar.py (correção de jogo)",
  "revisao/BRB/saida_terceira.txt", "media")
a("BRAGO1-009", "bra-go-1", "D artilheiros", "1953, 1959", "",
  "1953 Foca (Goiânia) 26; 1959 Laílson (Goiânia) 8",
  "FN: 1953 Foca 23; 1959 Élson (Goiânia) 5 (77 de 80 batem) | SUGESTÃO: 3ª fonte; sem ela, anotar; mexer em: "
  "coleta/bra-go-1/pacote.py",
  "revisao/BRB/saida_artilheiros.txt", "baixa")
a("BRAGO1-010", "bra-go-1", "C cobertura", "1945, 1990, 1995", "",
  "1945 sem jogos; 1995 212 jogos",
  "FN: 1945 14 jogos; 1990 158; 1995 256 | SUGESTÃO: completar pelo FN; mexer em: coleta/bra-go-1 (novo baixar_fn.py)",
  FN.format("F3FB759C6AF330A75D78D666E7A7CA4B") + " (exemplo: 2015)", "baixa")
# ---------------- Cearense
a("BRACE1-001", "bra-ce-1", "C jogo faltando / A vice", "1979", "Fortaleza x Ceará",
  "triangular final sem o W.O. de 19/09/1979 (Fortaleza - Ceará, 'Fortaleza won by W.O.'): a linha foi parar na observação do "
  "jogo anterior; vice Fortaleza",
  "RSSSF ce1979 (o jogo e a tabela: 2. Ceará 3 pts, 3. Fortaleza 3); FN: 'Fortaleza WO-0 Ceará' e 'Ferroviário campeão e Ceará "
  "vice-campeão'; en: vice Ceará; pt: vice Fortaleza ('perdendo por WO e cedendo o vice-campeonato ao rival') | SUGESTÃO: o W.O. "
  "entra como jogo ('awd', vitória do Fortaleza, sem gols); o vice é a decisão D-BRB-01; fonte: "
  "https://rsssfbrasil.com/tablesae/ce1979.htm ; mexer em: coleta/bra-ce-1/rsssf_ce1.py (linha de W.O. sem placar) e importar.py",
  RS.format("tablesae/ce1979.htm"), "media")
a("BRACE1-002", "bra-ce-1", "B rebaixados", "2016, 2024", "",
  "4 rebaixados em cada (2016: Tiradentes, Itapipoca, Icasa, Quixadá; 2024: Horizonte, Caucaia, Barbalha, Atlético Cearense)",
  "pt da edição: 2016 rebaixados Quixadá e Icasa; 2024 Atlético Cearense e Caucaia; a RSSSF marca 'Relegation Stage' nos 4 que "
  "foram ao quadrangular | SUGESTÃO: só os 2 que caíram; fonte: https://pt.wikipedia.org/wiki/Campeonato_Cearense_de_Futebol_de_2016 ; "
  "https://pt.wikipedia.org/wiki/Campeonato_Cearense_de_Futebol_de_2024 ; mexer em: coleta/bra-ce-1/pacote.py (rebaixados_rsssf: "
  "a regex 'relegat' pega 'Relegation Stage')",
  "https://pt.wikipedia.org/wiki/Campeonato_Cearense_de_Futebol_de_2016", "alta")
a("BRACE1-003", "bra-ce-1", "E clubes", "1995-1999", "Esporte Limoeiro = EC Limoeiro",
  "'Esporte Limoeiro' (cadastro novo, Cearense 1995-1999) e 'EC Limoeiro' (banco, Série C 1998, Limoeiro do Norte) são o mesmo "
  "Esporte Clube Limoeiro",
  "banco: clube 663 'EC Limoeiro' (rsssf 'Limoeiro' 1998) e 5467 'Esporte Limoeiro'; a própria coleta diz que 'Esporte', "
  "'Esporte Limoeiro' e 'Limoeiro' de 1995-2000 são o EC Limoeiro | SUGESTÃO: usar o nome do banco 'EC Limoeiro'; mexer em: "
  "coleta/bra-ce-1/importar.py (NOME_CODIGO) e clubes_ce1.py (DE_OUTRAS_COLETAS)",
  "db/futebol.db (clubes 663 e 5467)", "media")
a("BRACE1-004", "bra-ce-1", "C datas", "1928", "",
  "19 jogos de 1928 com o ano 2028 (ex.: 2028-04-15 Guarany de Fortaleza x Ceará)",
  "RSSSF ce1928 e FN: 15/04/1928 | SUGESTÃO: ano 1928; mexer em: coleta/bra-ce-1/rsssf_ce1.py (conversor de data com ano de 2 "
  "dígitos)",
  RS.format("tablesae/ce1928.htm"), "media")
a("BRACE1-005", "bra-ce-1", "C placar", "2011, 2021, 2022", "",
  "20/03/2011 Guarany 2-1 Crato; 15/05/2021 Icasa 2-3 Caucaia; 02/03/2022 Pacajus 5-0 Fortaleza",
  "FN e ogol: 3-1; 3-2; 0-5 (2021 e 2022 parecem o placar invertido) | SUGESTÃO: os placares de FN e ogol; mexer em: "
  "coleta/bra-ce-1/importar.py (correção de jogo)",
  "revisao/BRB/saida_terceira.txt", "media")
a("BRACE1-006", "bra-ce-1", "C jogo repetido / datas", "1961, 1991, 2018, 2020", "",
  "1961 Usina Ceará 1-0 Calouros do Ar em 17/04 duas vezes (ogol e RSSSF); 2020 Atlético Cearense 0-1 Ceará em 08/03 duas vezes; "
  "2018 três pares com um jogo da 1ª e outro da 2ª fase na mesma data (Fortaleza 0-2 e 1-1 Ceará em 04/03); 1991 Icasa x "
  "Fortaleza ida e volta em 27/11",
  "FN: um jogo em cada data | SUGESTÃO: tirar os repetidos (1961, 2020) e corrigir a data da 1ª fase de 2018 e de 1991 pelo FN "
  "e pelo ogol; mexer em: coleta/bra-ce-1/importar.py (RSSSF_FORA e correções de data)",
  "revisao/BRB/saida_repetidos.txt", "media")
a("BRACE1-007", "bra-ce-1", "B classificação", "1992", "Ceará",
  "classificacao_final de 1992 dá situacao 'vice' ao Ceará (co-campeão); o vice é o Guarani de Juazeiro (o painel mostra certo)",
  "pacote edicoes.csv 1992 (co_campeao Ceará / Tiradentes-CE / Icasa; vice Guarani de Juazeiro) | SUGESTÃO: situacao "
  "'campeao' para os co-campeões e 'vice' para o Guarani de Juazeiro; mexer em: coleta/bra-ce-1/pacote.py (linhas_cf)",
  "data/coleta/bra-ce-1/pacote/classificacao_final.csv", "baixa")
a("BRACE1-008", "bra-ce-1", "C cobertura", "1974, 1995", "",
  "1974 94 jogos; 1995 133",
  "FN: 1974 132; 1995 193 | SUGESTÃO: completar pelo FN; mexer em: coleta/bra-ce-1 (novo baixar_fn.py)",
  FN.format("E6DD8CD1C5225F2723923D3768E593B0") + " (exemplo: 1975)", "baixa")
a("BRACE1-009", "bra-ce-1", "E grupo", "1982", "",
  "grupo com a lista dos clubes no nome ('Grupo A: América, Ceará, Ferroviário, Icasa e Guarani')",
  "página ce1982 | SUGESTÃO: 'Grupo A', 'Grupo B'; mexer em: coleta/bra-ce-1/rsssf_ce1.py (FASE_ANO de 1982)",
  RS.format("tablesae/ce1982.htm"), "baixa")
# ---------------- Baiano
a("BRABA1-001", "bra-ba-1", "A vice / C cobertura", "1991", "Fluminense-BA",
  "vice Vitória; 1 jogo só (Bahia 1-1 Vitória, que é a final do 4º turno)",
  "FN: 117 jogos de 1991; final Bahia 2-3 Fluminense (01/12), Fluminense 1-1 Bahia (08/12), Bahia 3-0 Fluminense (12/12); pt, en "
  "e FN: vice Fluminense de Feira | SUGESTÃO: vice Fluminense-BA; jogos de 1991 pelo FN; fonte: futebolnacional.com.br "
  "(Campeonato Baiano 1991, no resumo BA); mexer em: coleta/bra-ba-1/importar.py (VICES_MANUAIS['1991'], OBS_EDICAO) e um "
  "baixar_fn novo",
  "https://futebolnacional.com.br (resumo BA, 1991)", "alta")
a("BRABA1-002", "bra-ba-1", "C datas", "1914, 1917, 1918, 1976", "",
  "1914, 1917 e 1918: 10 jogos com o ano 20xx (ex.: 2017-10-14 Botafogo-BA x Sul América-BA); 1976: ~136 jogos com o ano 1977 "
  "(ex.: Ypiranga 3-0 Redenção em 1976-12-19, Leônico 3-0 Redenção em 1977-02-22)",
  "FN: 19/02/1976 e 22/02/1976; a edição vai de 01/02 a 22/08/1976 | SUGESTÃO: ano certo (1914, 1917, 1918; 1976); mexer em: "
  "coleta/bra-ba-1/rsssf_ba1.py (ano de 2 dígitos e virada de ano na página de 1976)",
  "revisao/BRB/saida_fn_CE_GO_SC_BA_PE.txt", "media")
a("BRABA1-003", "bra-ba-1", "C jogo repetido / datas", "1943, 1946, 1949, 2015", "",
  "vários jogos do mesmo par na mesma data: 1943 Galícia x Botafogo três em 13/04/1944; 1946 Ypiranga x Guarany quatro em "
  "26/01/1947; 1949 Bahia x Ypiranga quatro em 20/11/1949; 2015 Serrano 1-3 e 1-0 Jacobina em 22/03",
  "FN: datas diferentes para cada jogo | SUGESTÃO: datas do FN; 2015: o jogo a mais sai ou ganha a data certa; mexer em: "
  "coleta/bra-ba-1/rsssf_ba1.py",
  "revisao/BRB/saida_repetidos.txt", "media")
a("BRABA1-004", "bra-ba-1", "C cobertura", "1922-1935, 1938, 1961-1963, 1969, 1970, 1982, 1954, 1996", "",
  "edições sem jogos (1922-1935, 1938, 1961-1963, 1969, 1970, 1982); 1954 com 7 jogos; 1996 com 99",
  "FN: 1922 42, 1923 57, 1924 77, ..., 1935 56, 1938 23, 1961 32, 1962 43, 1963 37, 1969 202, 1970 130, 1954 34, 1996 140 jogos | "
  "SUGESTÃO: completar pelo FN (uma página por edição), conferindo campeão e vice; mexer em: coleta/bra-ba-1 (novo baixar_fn.py) "
  "e edicoes.SEM_JOGOS",
  "https://futebolnacional.com.br (resumo BA)", "media")
a("BRABA1-005", "bra-ba-1", "D artilheiros", "1928, 1953", "",
  "1928 Mário Seixas 9; 1953 Quarentinha (Vitória) 13",
  "FN: 1928 Mário Seixas 16; 1953 Juvenal (Vitória) 16 (59 de 61 nomes batem) | SUGESTÃO: 3ª fonte; sem ela, anotar; mexer em: "
  "coleta/bra-ba-1/pacote.py",
  "revisao/BRB/saida_artilheiros.txt", "baixa")
a("BRABA1-006", "bra-ba-1", "B classificação", "1999", "Vitória",
  "classificacao_final de 1999 dá situacao 'vice' ao Vitória (co-campeão); o painel mostra o vice certo (Conquista-BA, D-07)",
  "edicoes.csv 1999: co_campeao Vitória, vice Conquista-BA | SUGESTÃO: 'campeao' para o Vitória e 'vice' para o Conquista; "
  "mexer em: coleta/bra-ba-1/pacote.py (linhas_cf)",
  "data/coleta/bra-ba-1/pacote/classificacao_final.csv", "baixa")
a("BRABA1-007", "bra-ba-1", "E clubes", "1905-1921; 1915-1966", "Internacional de Cricket; Guarany-BA",
  "Internacional de Cricket (1905) junto com o SC Internacional (campeão de 1914); Guarany SC (1915, 1942-1943) junto com a AD "
  "Guarany (1944-1966). A própria coleta pediu revisão",
  "FN chama de 'Internacional' e 'Guarany' nos dois períodos, sem separar; sem prova de linhagem | SUGESTÃO: decisão D-BRB-04 "
  "(manter juntos até prova); mexer em: coleta/bra-ba-1/importar.py (NOME_ANO)",
  "revisao/BRB/saida_clubes.txt", "baixa")
# ---------------- Pernambucano
a("BRAPE1-001", "bra-pe-1", "E nome de exibição / F telas", "1982-1990, 1994-1998", "Paulistano-PE; Vitória-PE",
  "no site, clubes chamados '66985' (Paulistano, 1982-1990, 9 edições) e '16927' (Vitória de Santo Antão, 1994-1998, 5 "
  "edições), 319 jogos; no banco são cadastros novos (6213, 6215) que duplicam 'Vitória-PE' (728) e 'Paulistano-PE' (700)",
  "data/coleta/bra-pe-1/pacote/clubes.csv traz as linhas '16927' e '66985'; o cadastro comum já tem 16927 = 'Vitória-PE' e "
  "66985 = 'Paulistano-PE' (Série C) | SUGESTÃO: o pacote escreve o nome do cadastro comum ('Vitória-PE', 'Paulistano-PE'), não "
  "o código; o testar_carga.py ou o confere_nomes.py devem acusar nome só com dígitos; mexer em: coleta/bra-pe-1/clubes_pe1.py "
  "(DE_OUTRAS_COLETAS com 16927 e 66985) e importar.py (NOME_CODIGO / NOME_ANO)",
  "https://clubeanalitico.pages.dev/?c=bra-pe-1#campeonato/classificacao/1990", "media")
a("BRAPE1-002", "bra-pe-1", "E clubes", "1955-1998", "Ferroviário Recife = Ferroviário do Recife",
  "'Ferroviário Recife' (cadastro novo 6237, Pernambucano 1955-1998) e 'Ferroviário do Recife' (89, Série B 1971-1972) são o "
  "Clube Ferroviário do Recife",
  "banco: clube 89 (clube_nome 'Ferroviário Recife', espn/ogol/wikipedia, 1971) e 6237 (ogol 'Ferroviário Recife' 1976, ficha "
  "18915) | SUGESTÃO: usar o nome do banco 'Ferroviário do Recife' (o agente 1 confere se a Série B de 1972 é o do Cabo); mexer "
  "em: coleta/bra-pe-1/importar.py (NOME_CODIGO '18915') e o cadastro comum",
  "db/futebol.db (clubes 89 e 6237)", "media")
a("BRAPE1-003", "bra-pe-1", "B rebaixados", "2008, 2021", "Santa Cruz (2008)",
  "2008: 6 rebaixados, entre eles o Santa Cruz; 2021: 4 (Retrô, Sete de Setembro, Central, Vitória das Tabocas)",
  "RSSSF pe2008: os 6 estão marcados 'Relegation Stage' (foram ao hexagonal do rebaixamento), não rebaixados; pt 2021: "
  "rebaixados Central e Vitória das Tabocas | SUGESTÃO: só os que caíram; fonte: https://rsssfbrasil.com/tablesfq/pe2008.htm ; "
  "https://pt.wikipedia.org/wiki/Campeonato_Pernambucano_de_Futebol_de_2021 ; mexer em: coleta/bra-pe-1/pacote.py "
  "(rebaixados_rsssf)",
  RS.format("tablesfq/pe2008.htm"), "alta")
a("BRAPE1-004", "bra-pe-1", "C datas", "2000, 2003, 2014, 2015", "",
  "2014: 34 jogos de jan/fev de 2014 com o ano 2013 (ex.: 2013-01-09 Vitória das Tabocas x Chã Grande); 2015: 4 com 2014-02; "
  "2003: 4 com o ano 2033; 2000: data '0000-00-00' (Náutico x Ferroviário Serra Talhada)",
  "FN e ogol: anos 2014, 2015 e 2003 | SUGESTÃO: ano certo; data vazia em vez de 0000-00-00; mexer em: "
  "coleta/bra-pe-1/rsssf_pe1.py (_seculo: o ano fora da página vira o da página, mas a temporada 2014 começa em dez/2013)",
  "revisao/BRB/saida_fn_CE_GO_SC_BA_PE.txt", "media")
a("BRAPE1-005", "bra-pe-1", "C jogo repetido", "2001, 2007, 2014", "",
  "2007: 5 jogos de 31/01-01/02 em dobro (Ypiranga x Serrano, Cabense x Porto, Central x Santa Cruz, Náutico 3-1 e 3-2 Belo "
  "Jardim, Sport x Vera Cruz), um da RSSSF sem ogol e outro com; 2001 Náutico 0-1 Santa Cruz (05/07) do ogol e da RSSSF; 2014: 3 "
  "jogos '0-0' da 2ª fase na data de jogos da 1ª",
  "FN: um jogo em cada data; 2007 Náutico x Belo Jardim 3-2 (FN e ogol) | SUGESTÃO: tirar as cópias; mexer em: "
  "coleta/bra-pe-1/importar.py (casamento RSSSF x ogol; OGOL_IGNORAR / RSSSF_FORA)",
  "revisao/BRB/saida_repetidos.txt", "media")
a("BRAPE1-006", "bra-pe-1", "C placar", "1976, 2014, 2024", "",
  "28/03/1976 Central 0-0 Náutico; 09/01/2014 Vitória das Tabocas 2-2 Chã Grande; 16/03/2024 Sport 1-1 Santa Cruz",
  "FN e ogol: 0-1; 1-1; 0-0 | SUGESTÃO: os placares de FN e ogol; mexer em: coleta/bra-pe-1/importar.py (correção de jogo)",
  "revisao/BRB/saida_terceira.txt", "media")
a("BRAPE1-007", "bra-pe-1", "C cobertura", "1984, 1987, 1990, 1991, 1992, 1993", "",
  "1984 66 jogos; 1987 83; 1990 37; 1991 2; 1992 e 1993 sem jogos",
  "FN: 1984 155, 1987 160, 1990 139, 1991 91, 1992 101, 1993 93 jogos | SUGESTÃO: completar pelo FN; mexer em: coleta/bra-pe-1 "
  "(novo baixar_fn.py) e edicoes.SEM_JOGOS",
  FN.format("85BBC10C1F5A4178BB15FEF33D56D978") + " (exemplo: 2015)", "media")
a("BRAPE1-008", "bra-pe-1", "E nome", "2003", "1° de Maio",
  "nome com o sinal de grau ('1° de Maio', Petrolina); o angolano do banco é '1º de Maio' (ordinal)",
  "banco: clube 6214 '1°' (U+00B0) e 5706 '1º' (U+00BA) | SUGESTÃO: '1º de Maio de Petrolina' (ordinal e cidade, para não "
  "juntar com o de Benguela no painel); mexer em: coleta/bra-pe-1/clubes_pe1.py (MANUAL_NOVO)",
  "db/futebol.db (clube 6214)", "baixa")

saida = Path(sys.argv[1]) / "achados_BRB.csv"
with open(saida, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(A)
print(len(A), sorted(Counter((x[1], x[8]) for x in A).items()))
