"""Gera a documentação completa da coleta Brasil (agente 2) em coleta/comum/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato ao longo do tempo (clubes,
  pontos por vitória, nome oficial, fases e grupos); campeões, acessos, rebaixados, punições; artilheiros; conferência
  com as tabelas publicadas;
- dos módulos da competição (coleta/<slug>/: importar.py, explicacoes.py, rsssf_*.py, clubes_*.py e os leitores extras):
  todas as correções e decisões, com o motivo (CORRIGE_OGOL, NOME_MANUAL, JOGOS_ANULADOS, AJUSTE_MANUAL, EXPLICACOES,
  MANUAL_NOVO, as correções das páginas da RSSSF...);
- do relatório (docs/coleta/<slug>.md): fontes, regras e o que não deu para coletar;
- do banco (db/futebol.db, só leitura): se a competição já está carregada;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum/documentar.py
"""
from __future__ import annotations

import csv
import importlib
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SAIDA = AQUI / "documentacao"
COMPETICOES = ["bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-1", "bra-sp-2", "bra-rj-1", "bra-mg-1", "bra-rs-1",
               "bra-pr-1", "bra-ce-1", "bra-go-1", "bra-sc-1", "bra-ba-1", "bra-pe-1", "bra-al-1", "bra-pa-1", "bra-mt-1", "bra-am-1",
               "bra-rn-1", "bra-pb-1", "bra-ma-1", "bra-se-1", "bra-ms-1", "bra-df-1", "bra-rr-1", "bra-ro-1",
               "bra-ac-1", "bra-pi-1", "bra-to-1", "bra-ap-1", "bra-es-1"]

# o que falta em cada competição (manter à mão; a ordem geral está em COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "bra-serie-c": [
        "Revisão de 03/12, feita em 09/12: RC4-012 (o Operário de Várzea Grande do Módulo Branco de 1987 é o CEOV, "
        "MANUAL_BOLA); QC-007 (textos de gols); 1999: os dois jogos da 2ª fase de 07/11 que a página diz anulados "
        "(Anapolina 2-0 São Raimundo, Brasil 0-1 Serra) saem (JOGOS_FORA). Ficam: RC4-011 (Mixto 0x0 Sobradinho em 25/10/1987, fora de ordem no Bola: observação no jogo até "
        "uma 2ª fonte), QC-012 (16 placares, só com 4ª fonte), SC-016 (3 jogos de 1992 e 1994, D-13: o jornal) e CL-028 "
        "(pacote certo; o banco sai na recarga do agente 1).",
        "Achados da revisão SC-001 a SC-023 e CL-002/CL-004/CL-005/CL-012: tratados (docs/coleta/pedidos.md, partes 2 e 4, "
        "edições de 2026 e identidade). A revisão ainda não reconferiu (docs/revisao/achados.csv segue com 'aberto').",
        "Autores dos gols antes de 2012 e cartões: só jogo a jogo, pela ficha do ogol (~8 mil pedidos, ~3 h). Prioridade "
        "baixa (cartões, mais baixa ainda), decisão do Guilherme (20/11/2026).",
    ],
    "bra-serie-d": [
        "Achados da revisão SD-001 a SD-021: tratados (docs/coleta/pedidos.md, parte 3, parte 4 e edições de 2026). A "
        "revisão ainda não reconferiu.",
        "Cartões: só jogo a jogo, pela ficha do ogol (prioridade baixa).",
    ],
    "bra-copa-do-brasil": [
        "2026 incluída em 09/12/2026 (final em 06/12, Grêmio 1-2 Palmeiras): a página da RSSSF (atualizada em 14/07) vai até "
        "a 5ª fase; oitavas, quartas, semifinais e final só do ogol (155 jogos, 126 clubes); campeão conferido com a "
        "Wikipédia pt (a lista da RSSSF, cbrcamp.htm, ainda não tem 2026). Quando a RSSSF completar a página, baixar de novo "
        "(baixar_rsssf.py 2026 --de-novo) e reimportar.",
        "Revisão de 03/12: RC4-001 feito no bloco \"Errado no ar\"; QC-007 (notas em inglês nos textos de gols de C, D e "
        "Copa: observacao.limpar_gols_texto) feito em 09/12; CB-005 (1990 e 1991) espera o jornal (D-13).",
        "Achados da revisão CB-001 a CB-015: tratados (docs/coleta/pedidos.md, partes 1 e 4). Plano da revisão (24/11): "
        "QC-005, QC-004 (datas_corrigidas.csv), CB-007 e QC-008 (D-14 C), CL-028 (Alegrense). A revisão ainda não reconferiu.",
        "Jogo preliminar de 1999: entrou Náutico 0-1 Santa Cruz em 28/01/1999, pelo Futebol Nacional (D-14 C); a Wikipédia "
        "pt dá o mando ao contrário (Santa Cruz 1-0). Conferir no Diario de Pernambuco de 29/01/1999 só se o Guilherme pedir.",
        "CB-005 (D-13): 1990 (volta Santa Cruz x América-RN) e 1991 (Vitória x Remo) ficam como estão até um jornal da época.",
        "Autores dos gols antes de 2013 e cartões: jogo a jogo, pela ficha do ogol (prioridade baixa).",
    ],
    "bra-sp-1": [
        "Plano da revisão (docs/revisao/plano-coleta-brasil.md) concluído em 24/11, em 5 commits (ERRADO NO AR, jogos, FPF e "
        "2026, pacote.py, pódio); detalhes em docs/coleta/pedidos.md.",
        "Revisão de 03/12, feita em 09/12: RC4-014 (clube da A2 só da repescagem fora da classificação), RC4-009 (fases de "
        "nível 0 na ordem da data), SP-003 (3º dividido na RSSSF em 1927 LAF, 1928 LAF e 1930: vale a ordem da página, "
        "EMPATE_PELA_TABELA), SP-018 (1929 LAF: três \"0 x WO\" e um placar pelo FN), SP-021 (7 datas pelo FN), SP-024 "
        "(artilheiros de 1927 APEA, 1928 LAF e 1936 LPF pelo FN).",
        "Ficam como estão, com o motivo: 3º lugar de 1917 (a RSSSF dá o Corinthians, como o pacote; a pt, o Santos), 1954 "
        "(Santos 34 x São Paulo 33; só a pt dá o São Paulo) e 1959 (empate sem tabela publicada); 1971 pelo saldo (a "
        "Portuguesa, +12, é 4ª; a ordem da pt, Santos 4º, só sai com menos derrotas, sem o regulamento); 1929 LAF: o "
        "Paulista 1-0 SC Internacional (14/07) está na página e não na tabela dela, e o Independência tem 2 pontos a mais na "
        "tabela; 1929 LAF artilheiro: a sptops.htm dá Friedenreich 29, o FN dá 29 em 1928 LAF e 16 (Friedenreich e Nabor) "
        "em 1929; 36 casos de clube com dois jogos no mesmo dia em que o FN tem o mesmo dia (sem 2ª fonte).",
        "Autores dos gols e cartões nos anos sem RSSSF com autores: jogo a jogo, pela ficha do ogol (prioridade baixa).",
    ],
    "bra-sp-2": [
        "Revisão de 03/12, feita em 09/12: A2-018 (2004 com a 2ª fase, Grupos 3 e 4; 3º Taquaritinga, 4º Flamengo), A2-024 "
        "(empate de posição e pontos na página: a ordem da página, não a alfabética; 1954 Botafogo 4º, 1966 Ponte Preta 4º; "
        "muda a ordem de empatados em umas 25 edições antigas), RC4-013 (3 notas em português, observacao.TRADUCOES), "
        "A2-009 (o pacote já não tem os acessos; sai do site com o RC4-014 do Paulista). Ficam: 1993 (a página dá o 3º "
        "dividido entre vários; a pt dá União Barbarense e Francana), 2010 e 2012 (o pacote ordena os semifinalistas "
        "eliminados pelos pontos; a pt põe primeiro o de menos pontos).",
        "Plano da revisão concluído em 24/11 (ERRADO NO AR, A2-001 e as partes A, B e C); detalhes em docs/coleta/pedidos.md.",
        "1967-1984: só os jogos que a Wikipédia traz (finais e fases finais); os jogos dos campeões nas páginas da RSSSF "
        "de 1968, 1969, 1971, 1976, 1980 e 1984 ainda não entraram. Clubes novos a conferir pela revisão: Vasco da Gama (1969) "
        "e Americana (1976), os dois de Americana; Presidente Prudente FC (1974).",
        "Datas que a própria página dá impossíveis (1985, 1986, 1987 e 1988, A2-027): sem 2ª fonte; ficam anotadas.",
        "Jogos que faltam (1947-1966 fora o que a Wikipédia traz; 1988: 69 sem placar; 1989: 2ª e 3ª fases; 1990: 1ª a 3ª; "
        "1991: 1ª fase; 1992: 1ª fase; 1993 e 1994): só em jornais da época (Hemeroteca Digital, acervos do Estadão e da "
        "Folha), em imagem. Só se o Guilherme pedir.",
    ],
    "bra-rj-1": [
        "Autores dos gols: só 3.383 (quase todos de 2010 em diante). Nas outras décadas a página não traz os autores ou traz "
        "num formato que o leitor ainda não junta ao jogo (\"Gols: ...\" na linha de baixo, nos anos 1900).",
        "127 tabelas divergentes a explicar (ou corrigir) uma a uma no relatório; jogos avulsos do fim das páginas (súmulas sem "
        "par na lista: 1915, 1917-1919, 1924 AMEA, 1925, 1938, 1944, 1959, 1976) a conferir.",
        "Artilheiros de 2015 em diante: a lista da RSSSF (rjtops.htm) parou em 2014; a Wikipédia em português tem a tabela "
        "ano a ano (pt_lista.txt), ainda não lida.",
    ],
    "bra-mg-1": [
        "196 tabelas divergentes a explicar no relatório. Boa parte não é erro de jogo: a tabela publicada conta o W.O. "
        "com gols (D-15: sem gols), traz um turno por tabela quando a página junta os jogos (1983-1987), ou erra a soma "
        "(RSSSF e ogol com os mesmos placares).",
        "Vices em que as fontes discordam: 1934 (pacote Tupynambás, que perdeu a final estadual; RSSSF Palestra Itália; "
        "Wikipédia Tupynambás no estadual e Atlético na cidade), 1942 (RSSSF América; Wikipédia e pacote Palestra Mineiro, "
        "o Cruzeiro) e 1950 (RSSSF Cruzeiro; Wikipédia e pacote Siderúrgica).",
        "1924 e 1925 incompletos na própria fonte (1924: \"Incomplete scores\"; 1925: 4 jogos, campeonato anulado na época "
        "e título homologado pela FMF em 2012). Pontos extras de 1975 (Atlético e Cruzeiro, +1 na fase final) não entram "
        "na classificação calculada.",
        "Autores dos gols: 24.324 de 31.081; cartões: só jogo a jogo, pela ficha do ogol (prioridade baixa).",
    ],
    "bra-rs-1": [
        "1918 (campeonato suspenso pela gripe espanhola): edição sem jogos, com os três campeões honoríficos que a FGF "
        "reconheceu em 2021 (Brasil de Pelotas em campeao; Cruzeiro e 14 de Julho em co_campeao, que o carregador ainda não "
        "aceita com dois clubes). Decisão do Guilherme em 25/11, a mesma das edições sem jogos do Cearense.",
        "De 1925 a 1976 o ogol não tem os jogos: a identidade dos clubes vem dos nomes (importar.NOME_CODIGO e NOME_ANO; "
        "\"Riograndense\", \"Guarany\", \"Guarani\", \"Cruzeiro\" e \"Nacional\" sem cidade mudam de clube conforme a "
        "época). As páginas dos anos 1960-1990 vêm de texto escaneado (grafias em rsssf_rs1.GRAFIAS).",
        "Identidade a revisar: SE São Borja (241325, antes de 2009) x AE São Borja (70071) - as fontes discordam se é a "
        "mesma linhagem; Flamengo de Alegrete com ficha de 1963 e jogos em 1961-1962; AE Santo Ângelo (antes da fusão de "
        "1989) separado da SER Santo Ângelo.",
        "Vices de 1986 e 1993: o pacote segue a classificação publicada/final; a Wikipédia dá o Internacional.",
        "Tabelas divergentes a explicar no relatório (muitas nos anos de página escaneada, 1963-1996). Autores dos gols: as "
        "páginas quase não trazem (cerca de 12% dos gols). Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-pr-1": [
        "CL4-022 (08/12): Guarani-PR é o de Ponta Grossa; em 1961, 1963 e 1964 a página tem dois ou três Guaranis (Ponta "
        "Grossa, Bandeirante, Arapoti) e os jogos do mesmo ano não se separam pelo nome (NOME_ANO é por ano); o de 1938 é o "
        "Guarany de Rebouças (clube próprio). Independente-PR: a página dá Mandaguari (1961) e Mandaguaçu (1962), fica sem "
        "cidade até uma 3ª fonte.",
        "2002 Supercampeonato: edição não oficial (coluna oficial = \"não\"), com os clubes da Copa Sul-Minas; o Athletico "
        "conta o título, mas a lista oficial da FPF não foi achada. 1980: título dividido (Colorado e Cascavel, co_campeao).",
        "De 1915 a 2000 o ogol não tem os jogos (só 1965 e 1967): a identidade dos clubes vem dos nomes (importar.NOME_CODIGO "
        "e NOME_ANO). \"Paraná\" (Paraná SC até 1926, Paraná EC de Londrina em 1968-1969, Paraná Clube de 1990), "
        "\"Cascavel\" (Cascavel FC em 1971-1972, Cascavel EC de 1980 a 2000, Cascavel CR de 2003), \"Maringá\" (Grêmio "
        "Maringá até 1996, Maringá FC 1995 em 1997-1998, Maringá FC de 2010), \"Toledo\", \"Foz do Iguaçu\", \"Arapongas\", "
        "\"Cianorte\" (CAFE até 2001) e \"Nacional\" mudam de clube conforme a época.",
        "Identidade a revisar: o EC Água Verde (39780: Savóia, Savóia Água Verde, EC Brasil e Água Verde, 1916-1971) e o EC "
        "Pinheiros (17224, 1972-1989) são a mesma linhagem (RSSSF, prcamp.htm), mas o ogol, o cadastro comum e o banco os "
        "separam; o pacote segue o cadastro. O Palestra Itália leva os nomes da II Guerra (Paranaense 1942, Comercial "
        "1943-1945, Palmeiras 1946-1949). Cambaraense (1952-1962) e Cambará (1963-1965) ficam separados.",
        "Vices diferentes da Wikipédia: 1923-1926 e 1940 (a Wikipédia dá o Operário Ferroviário; as páginas da RSSSF não têm "
        "jogo com ele) e 1941 (a página dá a final Coritiba 6-1 Antoninense; a Wikipédia, Jacarezinho). Fica o da página.",
        "Fora do pacote: o jogo de 24/08/1924 \"Atlético 2-1 Atlético\" (a página não diz o adversário) e a Final do "
        "Interior de 2015 e 2016 (título à parte, como o Troféu do Interior do Gaúcho).",
        "Tabelas divergentes a explicar no relatório (225, contra 209 que batem). Autores dos gols: as páginas quase não "
        "trazem (6% dos gols; 2021-2026 sem autor). Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-ce-1": [
        "D-60 (09/12): 1974 e 1995 vêm do Futebol Nacional (a RSSSF tinha 94 de 132 e 133 de 193 jogos; "
        "edicoes.FUTEBOL_NACIONAL, coleta/comum/futebol_nacional.py); nesses anos não há tabela publicada para conferir.",
        "17 edições sem jogos em nenhuma fonte (1916-1919, 1924-1927, 1929-1932, 1934-1938) entram só com campeão e vice "
        "(importar.PODIO_SEM_JOGOS; decisão do Guilherme em 25/11). 1915 tem só a final. O Orion, campeão de 1930, só "
        "aparece nessas edições.",
        "1992: título dividido entre Fortaleza, Ceará, Tiradentes e Icasa. `co_campeao` traz os três outros separados por "
        "\" / \"; o carregador aceita um clube só (pedido ao agente 1). 2004: sem final (liminar; o STJD deu o título ao "
        "Fortaleza); a linha \"n/p\" da página fica fora.",
        "A RSSSF Brasil parou de responder em 25/11: 87 páginas vieram do Internet Archive (rsssfbrasil/origem.json). Sem "
        "página: 2025 e 2026 (jogos só do ogol). As páginas de 1988-1990 perderam os acentos (rsssf_ce1._acentos).",
        "Identidade a revisar: \"Iguatu 1996\" (o Iguatu de 1996-1997; a ficha do ogol é de 2010), \"América-R\" (1996) e "
        "\"Russas\" (1997), talvez o mesmo clube; Esporte Clube Limoeiro (1995-2000) separado do Limoeiro do ogol (2001).",
        "Fora do pacote: a Taça Padre Cícero de 2012 (título à parte). Tabelas divergentes a explicar no relatório (95, contra "
        "185 que batem). Autores dos gols: 11% (as páginas quase não trazem). Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-go-1": [
        "D-60 (09/12): 1945 (14 jogos; o vice Goiás é o \"Goiaz\" da página) e 1995 (a RSSSF tinha 212 de 256 jogos) vêm do "
        "Futebol Nacional (edicoes.FUTEBOL_NACIONAL); nesses anos não há tabela publicada para conferir.",
        "7 edições sem jogos (1946, 1950, 1951, 1960, 1963, 1965, 1966) entram só com campeão e vice "
        "(importar.PODIO_SEM_JOGOS). Ficam fora os campeonatos de Goiânia de 1940 e 1943 e o \"Campeonato Estadual de "
        "Goiás\" amador, que a FGF não reconhece.",
        "Vices diferentes da Wikipédia: 1958 (pacote Vila Nova, pela tabela; Wikipédia Atlético) e 2000 (pacote Vila Nova, "
        "que perdeu as duas finais de turno para o Goiás; Wikipédia Anapolina, talvez pela campanha geral).",
        "Jogos corrigidos pela tabela de confrontos (a página dá o mesmo clube aos dois lados): 1978 Anápolis 1-0 Anapolina "
        "e 1993 Mineiros 2-1 Anapolina. Outros confrontos trocados na 1ª fase de 1993 (CRAC x Goiânia duas vezes, Itumbiara "
        "x Mineiros duas vezes) ficam como a página traz.",
        "Fora do pacote: os dois amistosos de 1995 e a repetição sem data da final de 2021. Tabelas divergentes a explicar "
        "no relatório (99, contra 180 que batem). Autores dos gols: 13%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-sc-1": [
        "D-60 (09/12): 17 edições vêm do Futebol Nacional, onde a RSSSF tinha menos de 90% dos jogos dele (1964-1970, 1974, "
        "1976, 1979-1981, 1983, 1984, 1989, 1990, 1993; edicoes.FUTEBOL_NACIONAL, fases pelo edicoes.FASES_FN). Campeões e "
        "vices não mudaram. 1980 começa na 3ª fase (a página não tem as duas primeiras). Grafias: \"Juventus(RS)\" (Rio do "
        "Sul), \"Juventus(PU)\" (Porto União), \"Juventus\" (Jaraguá). Datas a conferir (clube com dois jogos no mesmo "
        "dia): 1964 Guarani, 1965 Guarany, 1981 Chapecoense. 1925, 1926 e 1934 (sem jogos) têm 14, 19 e 20 jogos no Futebol "
        "Nacional, fora do pedido da D-60. A sigla da cidade do Futebol Nacional separa os de mesmo nome (Guarani de "
        "Blumenau, de Lages e de São Miguel do Oeste; Guarany de Xaxim; Botafogo de Canoinhas; Tamandaré de Porto União); "
        "o \"Atlético(C)\" (1964-1966) fica sem cidade. A revisar: o Guarani-SC (Palhoça) ainda junta o \"Guarani\" da "
        "RSSSF de 1962 a 2016, que nesses anos é mais de um clube.",
        "CL4-022 (08/12): o Atlético de 1969 (um jogo, contra o Metropol) pode ser o de Joaçaba ou o de Rio do Sul (a página "
        "lista os dois) e fica no Atlético-SC, de São Francisco do Sul. 1976: o \"1º Turno\" do pacote tem de 13 a 22 jogos "
        "por clube; a rever.",
        "7 edições sem jogos (1925, 1926, 1928, 1933, 1934, 1943, 1945): a página só traz participantes, campeão e um ou outro "
        "jogo solto; entram com o pódio (importar.PODIO_SEM_JOGOS). 1933 não terminou: sem campeão nem vice. Muitas edições "
        "antigas (até os anos 1970) só trazem a fase estadual e as decisões de zona.",
        "Identidade a revisar: o EC Ferroviário de Tubarão (campeão de 1970) aparece na Wikipédia como \"Tubarão\"; fica "
        "separado do Tubarão FC (ficha de 1992). O Atlético Catarinense de Florianópolis (campeão de 1934) é outro clube que o "
        "de Criciúma (2020). Blumenau EC = Brasil FC e Palmeiras EC.",
        "Vices: 1967, 1969 e 2004 dados à mão (importar.VICES_MANUAIS). Diferentes da Wikipédia: 1960 (a final da página é "
        "Metropol x Avaí; a Wikipédia dá o Marcílio Dias) e 1973 e 1976 (a Wikipédia dá o Atlético Alto Vale, fundado em 1995).",
        "Fora do pacote: o Torneio Início, os amistosos com clubes de outros estados (1941), as linhas de classificação lidas "
        "como jogo e as notas lidas como jogo (1938, 1963, 1998). Tabelas divergentes a explicar (90, contra 114 que batem). "
        "Autores dos gols: 16%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-ba-1": [
        "D-60 (09/12): 1922-1935, 1961-1963, 1969, 1970 e 1991 vêm do Futebol Nacional (a RSSSF Brasil não tem as páginas; "
        "1991 tinha só um jogo). Vices pelo Futebol Nacional: 1922 Bahiano de Tênis (com a tabela) e 1923 Yankee (perdeu a "
        "final); a Wikipédia dá a AA da Bahia nos dois. Grafias: \"Victoria\" = Vitória, \"CF Ypiranga\" = Ypiranga, "
        "\"Associação\" = AA da Bahia, \"Fluminense(S)\" = de Salvador, \"Cruzeiro(I)\" = Vitória de Ilhéus. Clubes novos dos anos 1920-1930 (Auto Bahia, "
        "Democrata, Royal, São Cristóvão Auto, Antárctica) e de 1969-1970 (Feira EC, Ilhéus FR, Monte Líbano); o Ilhéus FR "
        "fica separado do Ilhéus de 1972-1973 até haver prova. Os W.O. dos clubes que desistiram ficam no dia da desistência.",
        "4 edições sem jogos entram só com campeão e vice (importar.PODIO_SEM_JOGOS): 1938 (o Futebol Nacional tem os jogos "
        "de um dos dois campeonatos do cisma; o título dividido da D-07 continua sem jogos), 1971 e 1974 (o Futebol "
        "Nacional não tem jogos) e 1982 (só 6 jogos soltos).",
        "Títulos divididos (D-07): 1938 (Bahia e Botafogo, sem jogos) e 1999 (Bahia e Vitória; vice o Conquista, pela "
        "tabela; a Wikipédia dá o Poções). 1991: vice o Fluminense de Feira (a final pelo Futebol Nacional). "
        "1946: campeão (Guarany) e vice (Ypiranga) à mão, como a página dá.",
        "Mesmo nome, clubes diferentes, separados por ano (importar.NOME_ANO): \"Atlético\" (Atlético FC de Salvador, o "
        "ex-Santos Dumont, até 1969; o Alagoinhas Atlético Clube depois), \"Fluminense\" (de Salvador até 1940; o de Feira "
        "depois), \"Conquista\" (1960-1977, antes do Conquista FC do ogol) e \"São Francisco\" (1996-1998). O Vitória de "
        "Ilhéus (1967-1968) é outro clube que o Vitória. Juntos até aparecer fundação diferente (D-63 a, 09/12): o Guarany SC "
        "de 1915 e o de 1942-1943 com a AD Guarany (1944-1966; \"Guarani\" em 1944 e 1964-1966), e o Internacional de "
        "Cricket (1905) com o SC Internacional (campeão de 1914).",
        "A RSSSF Brasil parou de responder: 43 páginas vieram do Internet Archive (rsssfbrasil/origem.json). As páginas de "
        "1951 a 1994 perderam os acentos (rsssf_ba1._acentos). 1975-1996: turnos com fases dentro; o turno vai na frente "
        "do título (rsssf_ba1._turno_nos_titulos).",
        "Fora do pacote: o Torneio Início e as preliminares. Tabelas divergentes a explicar (121, contra 241 que batem; "
        "a maioria em 1976-1977, 1984-1988 e 1996, turnos com mais de uma fase). Autores dos gols: 14%. Cartões: só jogo a "
        "jogo, pela ficha do ogol.",
    ],
    "bra-pe-1": [
        "D-60 (09/12): 1990-1993 vêm do Futebol Nacional (a RSSSF tinha 37 dos 139 jogos de 1990 e não tem 1991-1993; o "
        "ogol só a final de 1991). 1990: Sport 2-1 Santa Cruz interrompido aos 88 min, pontos ao Santa Cruz (vitória sem "
        "gols; o placar de campo na observação). \"AD Vitória\" = Vitória-PE (16927). Datas a conferir: o Náutico com dois "
        "jogos no mesmo dia em 1991 (13/10) e 1993 (14/02 e 30/06). A edição 2026/27 (Turno Forró em 2026, Turno Frevo em "
        "2027) fica de fora até terminar.",
        "1915: cinco jogos só com o vencedor (\"awd\", placar desconhecido, como no Mineiro); o empate América x Peres, "
        "sem placar na RSSSF, entra com o 0-0 do ogol, que fecha com a tabela. 1976: a página traz turno e returno lado a "
        "lado, com as datas misturadas; as datas vêm do ogol.",
        "Identidade, pelo ogol: a AA Santo Amaro, o \"Recife\" da RSSSF (1997-2004) e o Manchete são o mesmo clube "
        "(ficha 3422). A revisar: \"Vitória\" até 1998 é o Vitória de Santo Antão do cadastro (16927) e depois o Vitória "
        "das Tabocas (18691, que o ogol diz fundado em 2008); o Varzeano FC (1919-1921) e o Varzeano SC (1933) ficam juntos.",
        "Páginas da RSSSF incompletas: 2023 para na 4ª rodada e 2025 não tem a final (o resto vem do ogol). Formatos de um ano "
        "só, cada um com o seu conversor (rsssf_pe1): 1974, 1976, 1981, 2022, 2024 e 2025. 1978-1997: turnos com fases "
        "dentro (rsssf_pe1.ANOS_TURNOS).",
        "Tabelas divergentes a explicar (132, contra 241 que batem; a maioria nos turnos de 1979-1998). Autores dos gols: "
        "8%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-al-1": [
        "1918-1926: os campeonatos da Liga, títulos do CRB reconhecidos pela CBF em 2026 (Resolução da Diretoria nº 01/2026); "
        "a lista da RSSSF começa em 1927. Ficam de fora 1931, 1932, 1934, 1943 e o Torneio Centenário de 1922.",
        "57 edições sem jogos, só com campeão e vice (importar.PODIO_SEM_JOGOS): 1918-1926 (os jogos só no PDF escaneado da "
        "FAF), 30 anos de 1928 a 1989 sem página da RSSSF, 12 em que a página só traz a tabela final (1933, 1946, 1960-1962, "
        "1964-1970; a tabela não entra), 1953 (só a final por W.O.) e 1990-1994 (só rodadas soltas; o ogol começa em 1995).",
        "1953: título dividido entre ASA e Ferroviário (lista da FAF); a RSSSF dá só o ASA. Sem vice: 1918, 1920, 1922 e 1953. "
        "1985 só tem a 2ª fase; em 1988 seis empates sem placar ficam fora e as vitórias sem placar entram como \"awd\".",
        "Fora do pacote: o artilheiro de 1954 (Catenga, do EC Alagoas, que não está na final, o único jogo de 1954). Identidade "
        "a revisar: Guarani (1972-1973) e Guarany (1977) separados; o Sete de Setembro de 1995-2017 é o \"Sporting FC\" do "
        "banco (ficha 389393, hoje em Teotônio Vilela).",
        "Tabelas divergentes a explicar (69, contra 113 que batem). Autores dos gols: 27%. Cartões: só jogo a jogo, pela ficha "
        "do ogol.",
    ],
    "bra-pa-1": [
        "37 edições sem jogos (1910-1967, sem página da RSSSF: 404 no site), só com campeão e vice pela lista da RSSSF, que traz "
        "os dois (importar.PODIO_SEM_JOGOS). Ficam de fora 1906 (não oficial), 1907, 1909, 1911, 1912, 1935, 1946 e 2027.",
        "Vices: 1916 e 1933 pela Wikipédia (a lista da RSSSF não traz); 1908, 1924 e 1971 dados à mão pela lista da RSSSF "
        "(importar.VICES_MANUAIS). 1928: a RSSSF dá o Remo e a Wikipédia o União Sportiva; fica o da RSSSF.",
        "Identidade: o \"Grupo do Remo\" (1913) é o Remo; o \"Time Negra\" (2009-2014) é o Carajás, como o ogol; o "
        "\"Independente\" dos anos 1987-2010 é o de Tucuruí. A revisar: Brasil, Brazil e Brasil Sport juntos (Brasil-PA).",
        "Páginas: 2025 só traz o calendário (os jogos vêm do ogol); 2008 e outras perderam as letras acentuadas "
        "(rsssf_pa1.GRAFIAS: \"guia\" = Águia, \"S o Raimundo\"). O ogol tem jogos de 2001 em diante (sem 2010).",
        "Tabelas divergentes a explicar (149, contra 239 que batem; a maioria nos turnos dos anos 1970-1990). Autores dos "
        "gols: 26%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-mt-1": [
        "26 edições sem jogos (16 anos sem página da RSSSF, de 1955 a 1993, e 10 páginas com uns poucos jogos soltos), só com "
        "campeão (lista da RSSSF) e vice (Wikipédia) (importar.PODIO_SEM_JOGOS). 1944 sem campeão (importar.SEM_CAMPEAO). "
        "1936-1942 entram como oficiais (a Wikipédia começa em 1943).",
        "Campeão: 1950 e 1960 pela RSSSF Brasil (a Wikipédia põe \"ou\"); 2002 \"Esporte Clube Operário\" (RSSSF), a "
        "Wikipédia dá o CEOV. Vice: 2001 dado à mão (o Mixto não foi à final); 1945, 1949 e 1979 pelas páginas (a Wikipédia "
        "dá outro); 1960 o Dom Bosco, o outro clube da disputa.",
        "Identidade: o Operário de Várzea Grande pela lista de participantes de cada página e pela revisão CL-007 (CEOV até "
        "1995 e em 2004; EC Operário 1996-2003; Operário FC Ltda, hoje Várzea Grande, 2005-2013). O Palmeiras de Cuiabá é "
        "o Mato Grosso EC (página de 1979). Operário, Comercial e Ubiratan de 1974-1978 com as fichas do MS. A revisar: o "
        "EC Operário em 2002-2003 (a CL-007 dizia 1996-2001) e o Atlético de 1984-1987 junto com o de 1949-1953. 1994, 1995 e "
        "1997: fica a página de cada ano (CEOV, CEOV, EC Operário), com nota na edição (D-63 c, 09/12).",
        "Páginas: 1988 com data \"03/04\" e jogos só com \"won\"/\"drew\" (rsssf_mt1._al1988; os empates sem placar saem); "
        "2024 só com o calendário (os jogos vêm do ogol); 2025 sem página. O ogol tem jogos de 2003 em diante.",
        "Tabelas divergentes a explicar (78, contra 183 que batem; 2004 e 2007, com repescagem, e 1994). Autores dos gols: "
        "21%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-am-1": [
        "43 edições sem jogos (1916-1962, fora 1958: sem página da RSSSF e sem jogos no ogol), só com campeão (lista da RSSSF) "
        "e vice (tabela ano a ano da Wikipédia) (importar.PODIO_SEM_JOGOS); 1930 e 1931 sem vice. Ficam de fora 1924-1926 e "
        "2027.",
        "Vice: em 1921, 1928, 1929, 1937, 1940 e 1947 a tabela de títulos por clube da Wikipédia dá outro vice que a tabela "
        "ano a ano (fica a ano a ano, com nota).",
        "Base do ogol: 1914 (a página da RSSSF só tem 2 jogos) e 2018 (a página só tem o começo, em todas as cópias); 2025 sem "
        "página. 1999: a Copa Amazonas (pré-temporada) sai; 2020: o 2º turno cancelado (pandemia) sai e o título é do 2º "
        "campeonato. 1976 e 1991: 4 jogos que só o ogol tem ficaram de fora.",
        "RSSSF: o site ficou fora do ar em 02/12 (a cópia do Internet Archive de 1963 era uma página de verificação de robô); "
        "as páginas do pacote vieram do site depois que ele voltou.",
        "Tabelas divergentes a explicar (68, contra 175 que batem; a maioria em 1976-1987). Autores dos gols: 26%. Cartões: "
        "só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-rn-1": [
        "Escopo de 16/12/2026: 1919 a 2026, 107 edições (fora 1918, não terminado, 1942, cancelado pela guerra, e 2027). 12 "
        "edições sem jogos (1921-1926, 1935-1938, 1940, 1946), só com campeão e vice (importar.PODIO_SEM_JOGOS). 1925: título "
        "dividido entre Alecrim e ABC (D-07). 1941 e 1945 pelo Futebol Nacional (D-60; sem página da RSSSF).",
        "Vice pela maioria das três listas (RSSSF, Futebol Nacional e Wikipédia): VICE_PELA_WIKI, VICE_PELA_TABELA e "
        "VICES_MANUAIS (1997, 1998, 2002). 1921 e 1924 sem vice (dividido ou sem acordo).",
        "Identidade: o Centro Esportivo Natalense é o Atlético Potiguar; três Potiguar (Mossoró, Parnamirim e o Potyguar "
        "Seridoense, de Currais Novos); o Santa Cruz de Natal até 1966 e o Força e Luz de 1932-1941 são clubes à parte (as "
        "fichas do ogol são de 1965 e 1966); o CAP de 2000-2004 é o Atlético Piranhas. A revisar: o Natal Sport Club (1927) "
        "e o Sport Club Natal (1928-1936), separados sem fonte que os junte.",
        "Base do ogol: 2015, 2016, 2018-2023 (páginas da RSSSF incompletas; 2019 é a cópia de um site) e 2025 (sem página). "
        "O ogol tem jogos de 2001 em diante.",
        "Tabelas divergentes a explicar (131, contra 229 que batem; mais em 1981, 1987, 1988 e 1994). 45 casos de clube com 2 "
        "jogos no mesmo dia. Autores dos gols: 15%. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-pb-1": [
        "Escopo de 16/12/2026: 1919 a 2026, 104 edições (fora 1908-1918, não oficiais; 1922, o Torneio Centenário, decisão do "
        "Guilherme; 1930, abandonado; 1951, não realizado; 1985, não concluído; e 2027). 6 edições sem jogos (1920, 1921, "
        "1924-1927), só com campeão (importar.PODIO_SEM_JOGOS). 1975: título dividido entre Treze, Campinense e Botafogo, sem "
        "vice. 1929 pelo Futebol Nacional (D-60; sem página da RSSSF).",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a classificação da página da RSSSF): VICE_PELA_WIKI, "
        "VICE_PELA_TABELA e VICES_MANUAIS. 2001 sem vice (o Treze ganhou os dois turnos; sem acordo entre as fontes).",
        "Identidade: os América, Santa Cruz e Internacional de João Pessoa dos anos 1920-1930 são clubes à parte dos de mesmo "
        "nome do ogol (Caaporã, 1944; Santa Rita, 1939 e 1959); dois Nacionais (Patos e Cabedelo) e dois Atléticos "
        "(Cajazeiras e Sousa); o Botafogo de Cajazeiras (1974) e o América de Esperança (1975-1979) à parte.",
        "A revisar: 1929 (Futebol Nacional): Vasco x Palmeiras de 21/07 com um 2-2 e dois W.O., um para cada lado; 1986: as "
        "datas da página se repetem entre os turnos (sem 2ª fonte); 1933 e 1937: os W.O. depois do abandono de clubes, todos "
        "num dia só. 33 casos de clube com 2 jogos no mesmo dia; 18 jogos sem data.",
        "Tabelas divergentes a explicar (142, contra 278 que batem; mais em 1982, 1983, 1988 e 1994). Autores dos gols: 11%. "
        "O ogol tem jogos de 2001 em diante. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-ma-1": [
        "Escopo de 16/12/2026: 1918 a 2026, 105 edições (fora 1929, 1936 e 1939, não disputados; 1931, suspenso; e 2027). 38 "
        "edições sem jogos, só com campeão e vice (importar.PODIO_SEM_JOGOS; 1926 e 1976 entraram aí na coleta: a página de "
        "1926 só traz a tabela e a de 1976 não existe). Futebol Nacional em 1920, 1933 (8 jogos, ok do Guilherme), 1934, "
        "1935, 1947 e 1967 (D-60).",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela da página da RSSSF); 1935 e 1953 sem vice "
        "(o Futebol Nacional o dá dividido) e mais 11 edições sem jogos sem acordo entre as fontes (OBS_EDICAO).",
        "Identidade: o Boa Vontade é o Lago Verde do ogol; o Americano é de Bacabal (a ficha do ogol dava São Luís: "
        "registro.FICHA_COMUM); o São José de São Luís (1972-1985) e o Nacional de São Luís (1962-1964) à parte dos de mesmo "
        "nome do ogol; Tupan/Tupan SC e Fênix/Fênix FC juntos; o Caxias (1978) não é a Caxiense.",
        "A revisar: 287 jogos sem data (1973, 1989 e 1990, sem Futebol Nacional); 13 casos de clube com 2 jogos no mesmo dia; "
        "a página de 1993, que quebra as palavras em linhas (corrigida à mão em rsssf_ma1._POR_PAGINA).",
        "Tabelas divergentes a explicar (145, contra 226 que batem; mais em 1989, 1993, 1999 e 2009). Autores dos gols: 26%. "
        "O ogol tem jogos de 2000 em diante. Cartões: só jogo a jogo, pela ficha do ogol.",
    ],
    "bra-se-1": [
        "Escopo de 22/12/2026: 1918 a 2026, 103 edições (fora 1919, 1925, 1926, 1930, 1931 e 1938, não disputados, e 2027). "
        "25 edições sem jogos (as do escopo; 1990, 1991 e 1997 entram com os jogos das páginas, baixadas do site em "
        "23/12/2026). 1982 dividido entre Itabaiana e Sergipe; 2000: Sergipe com nota (sub judice). Futebol Nacional em 1918 e "
        "1968-1971 (D-60).",
        "As páginas da RSSSF vieram do Internet Archive (o site estava fora do ar em 22/12) e foram conferidas com o site em "
        "23/12/2026: iguais. As de 1990, 1991, 1997, 2005, 2007, 2010 e 2022 vieram do site em 23/12 (antes, só pódio ou "
        "ogol). 1997: o Olímpico de Carmópolis, depois Lagarto, é o 15728 (o de 1996, de Itabi); a revisar se é o "
        "\"Olímpico Lagartense\" de 1998 (3323).",
        "Identidade: três Olímpicos (o de Aracaju, hoje Pirambu, 15728; o de Itabaianinha, 3372; os dois em 1996); o "
        "\"Olimpico Lagartense\" de 1998 é o Atlético Lagartense; o Lagarto EC (até 1998) não é o Lagarto FC (2009); o São "
        "Cristóvão de Carmópolis (até 2003) à parte do de 2006; 1994-1995: Olímpico sem cidade na página (a revisar).",
        "Tabelas divergentes a explicar (137, contra 169 que batem; mais em 1978, 1989, 2004 e 2011; 14 novas com as páginas de 1990, 1991 e 1997). 140 jogos sem data "
        "(1972: 83). 18 casos de clube com 2 jogos no mesmo dia. Autores dos gols: 16%. O ogol tem jogos de 2001 em diante.",
    ],
    "bra-df-1": [
        "Escopo de 22/12/2026: 1959 a 2026, 71 edições (68 anos; em 1964, 1965 e 1966 o campeonato amador é a edição "
        "\"<ano> Amador\", só com campeão e vice, decisão do Guilherme). 13 edições sem jogos (1964, 1965, 1968, 1969, 1983, "
        "1985, 1990-1993 e os três amadores). Futebol Nacional em 1959, 2013, 2016 e 2022 (D-60); 2025 pelo ogol (sem página "
        "da RSSSF); 2026 pela página da RSSSF (o site voltou em 22/12).",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela da página); 1976 Grêmio Brasiliense (Futebol "
        "Nacional e a página); 1964 amador Dínamo, com nota (o Futebol Nacional divide com o Nacional); 1960 sem vice (vice "
        "dividido entre Guará e Planalto nas três fontes).",
        "Identidade: o Grêmio Brasiliense (1959-1977) à parte do Brasiliense FC (2000); o Pioneira é o Taguatinga EC e o "
        "Campineira é o Sobradinho EC; a AD Bandeirante (3136) é a Desportiva Bandeirante de 1977-1980, o Comercial de "
        "1994-1997 e o Bandeirante de 2000-2005; o GE Tiradentes é o Tiradentes-DF (20112; \"Flamengo\" em 1996); o Unaí EC "
        "duplicado no ogol (3508 = 64527, CORRIGE_OGOL); o CFZ de Brasília é o \"Candango EC\" do cadastro comum; o Sobradinho "
        "de 1961, o Botafogo Sobradinho (1996-1998) e os dois Flamengos (Taguatinga e Cruzeiro) à parte.",
        "A revisar: o AD Guará do ogol em 2001 (a página dá só \"Guará\"); o Ceilandense e o Atlético Ceilandense, que o ogol "
        "junta (3184); o Itapuã de 1998 e o SE Unaí Itapuã de 2003-2008; 12 jogos sem data (1959 e 1997, sem data no Futebol "
        "Nacional). Tabelas divergentes a explicar (48, contra 139 que batem; mais em 1984 e 1989). Autores dos gols: 36%. O "
        "ogol tem jogos de 2001 em diante.",
    ],
    "bra-ms-1": [
        "Escopo de 22/12/2026: 1979 a 2026, 48 edições (o campeonato começa com a divisão do estado; antes, os clubes jogavam o "
        "Mato-Grossense). 7 edições sem jogos (1984, 1986, 1989-1993). Vice de 1987: Corumbaense (decisão do Guilherme); "
        "vices de 1986, 1989, 1990 e 1991 só pela Wikipédia, com nota; 1984 só com o pódio, com nota (final jogada de novo em "
        "1985). Futebol Nacional em 1998, 2020 e 2023 (D-60) e em 2025 (sem página); 2026 pela página da RSSSF (baixada "
        "do site em 23/12/2026).",
        "As páginas da RSSSF vieram do Internet Archive (o site estava fora do ar em 22/12) e foram conferidas com o site em "
        "23/12/2026: iguais. A de 2025 não existe (404).",
        "Identidade: os Operários de Campo Grande (3374) e de Dourados (o Operário Atlético Clube, rs-mt1-operario-de-dourados "
        "do Mato-Grossense; jogou 2023 em Caarapó como Operário Caarapoense; o ogol o tem como 110995: CORRIGE_OGOL); "
        "Comercial de Campo Grande, de Ponta Porã (1982-1988) e de Jardim (1998); Ladário FC = Ladário Pantanal = Pantanal FC "
        "(15593); Mundo Novo EC (2000-2003) à parte do URSO (2004); clubes antigos à parte dos de hoje pela fundação do ogol: "
        "EC Aquidauana, Dourados EC, SE Nova Andradina, Naviraiense 1994, Ivinhema FC 1994 / EC / AC, Costa Rica 1998.",
        "Tabelas divergentes a explicar (28, contra 191 que batem). 8 jogos sem data (1988 e 1997, sem Futebol Nacional). "
        "1987: Operário x Aquidauana sem placar (\"bt\", vitória do Operário) no mesmo dia de outro jogo do Aquidauana. "
        "1988: 5 vitórias sem placar (\"won\"/\"lost\") e os empates sem placar fora. Autores dos gols: 25%. O ogol tem jogos de "
        "2008 em diante.",
    ],
    "bra-rr-1": [
        "Escopo de 22/12/2026: 1946 a 2026, 73 edições (1946, 1948-1956, 1960-1965, 1967-1970 e 1974-2026; fora o campeonato "
        "da cidade de Boa Vista, 1943-1945, 1947, 1957-1959, 1966, 1971 (cancelado), 1972 (campeão incerto), 1973, o amador "
        "de 1995 e 2027). 29 edições sem jogos (27 com 0 a 2 jogos em todas as fontes, mais 1989 e 1994, com 5 e 3 jogos "
        "soltos). 1946 com nota (antes da federação); campeão de 1954 e 1967 o Baré (duas das três listas), 1976 o Atlético "
        "Roraima, com nota. Futebol Nacional em 1954, 1983, 1984, 2021, 2024 e 2025 (D-60).",
        "As páginas da RSSSF vieram do Internet Archive (o site não respondeu em 22/12; origem.json) e foram conferidas com o "
        "site em 23/12/2026: iguais. As de 2023 e 2026 vieram do site em 23/12 (antes, Futebol Nacional); a de 2023 traz "
        "um mandante errado (Baré no lugar do Real, rsssf_rr1._POR_PAGINA). A de 2025 não existe (404).",
        "Vice por duas das três fontes; 2003: Baré (Wikipédia, Futebol Nacional e a ficha da final do Bola na Área; a "
        "RSSSF dá o São Raimundo por desempate nos gols sofridos; pesquisa e decisão do Guilherme de 23/12/2026); 1986 Náutico (Wikipédia e Futebol Nacional, sem final); 2023 GAS (Wikipédia e Futebol "
        "Nacional; o São Raimundo venceu os dois turnos). Vice indefinido em 1954, 1974, "
        "1975, 1979, 1985, 1988, 1989, 1992 e 1994 (só uma fonte ou nenhuma) e em mais 15 edições sem jogos.",
        "Identidade: o River (15722, fundado em 1973) entra pelo ogol desde 1974; Flamengo, Operário, Rio Branco, São Francisco "
        "e São Paulo só pela RSSSF (rs-rr1-, nunca casados com os de outros estados); o GAS e o Náutico são de Boa Vista (registro.FICHA_COMUM; a "
        "ficha do ogol diz Caracaraí, que eles só representaram, jogando em Boa Vista: Náutico 2012-2015, GAS 2018-2022; "
        "pesquisa e decisão do Guilherme de 23/12/2026); o Rio Negro representou Mucajaí em 2006.",
        "Tabelas divergentes a explicar (16, contra 80 que batem; 1986: a página diz que faltam resultados; 1999, 2000, 2006 "
        "e 2012: os W.O. contam como vitória sem gols). 30 jogos sem data (1961: 17; 1974: 7). Autores dos gols: 49%. O ogol "
        "tem jogos de 2008 em diante.",
    ],
    "bra-ro-1": [
        "Escopo de 22/12/2026: 1945 a 2026, 82 edições. 1945-1990 é a era amadora (até 1981, a liga de Porto Velho, a lista "
        "mais usada; de 1982 a 1990, o estadual amador, com 1988 e 1990, que a RSSSF diz não disputados: decisão do "
        "Guilherme). 33 edições sem jogos (só o pódio; nenhum vice nelas tem duas fontes). 1987 só com o Ferroviário (decisão "
        "do Guilherme). Fora: 1923-1926 e o Torneio Territorial. Futebol Nacional em 1982-1984 e 1987 (sem página), 2023 "
        "(D-60) e 2025 (sem página); 2024 e 2026 pelas páginas da RSSSF.",
        "Páginas da RSSSF do site (parou de responder no começo da construção e voltou), menos a ro1998 e a ro1999: no "
        "site são o \"Rondônia - Feminino\" e ficam as cópias antigas do Internet Archive (rsssfbrasil/origem.json). Sem "
        "página: 2025 (404; Futebol Nacional). A de 2023 só tem 12 jogos (Futebol Nacional, D-60).",
        "Vice por duas das três fontes: 1946 e 1955 sem vice (sem acordo ou só uma fonte); 1985 Ferroviário (Futebol Nacional "
        "e a classificação final da página); 1992 Grêmio, 1993 Porto Velho FC e 1996 Cruzeiro (VICE_PELA_WIKI).",
        "Identidade: os Ariquemes (SE Ariquemes 214025 em 1992-2001, Ariquemes AC em 1996, Ariquemes FC 11647 de 2008); o "
        "CA Vilhenense e o EC Colorado de 1991 no lugar das fichas mais novas do ogol (CORRIGE_OGOL); o Porto Velho FC "
        "(1993-2000) à parte do Porto Velho EC (234449, \"Gazin Porto Velho\" no Futebol Nacional); o Jaru FC à parte do "
        "Jaruense; os Grêmios de Pimenta Bueno (1984-1985) e de Espigão do Oeste (1992-2000); Real Desportivo = Real "
        "Ariquemes (62320); o Ajax de 1982 (Futebol Nacional, sem cidade) à parte do de Vilhena (2000-2001).",
        "A revisar: 2000 (rodadas com várias datas: 29 jogos sem data, o Futebol Nacional não tem os placares); 1 caso de "
        "clube com 2 jogos no mesmo dia (Genus, 17/05/2003); 1975 e 1976 (tabelas que não fecham, jogos anulados, W.O.); "
        "tabelas divergentes (42, contra 104 que batem). Autores dos gols: 34%. O ogol tem jogos de 2007 em diante (e 1991).",
    ],
    "bra-ac-1": [
        "Escopo de 22/12/2026: 1919 a 2026, 98 edições em 96 anos (1919-1988 é a era amadora; 1962 em duas edições, \"1962 "
        "Territorial\" e \"1962 Estadual\"). Fora: 1922-1927 e 1931-1934 (não disputados), 1929 (só a Wikipédia dá um "
        "campeão) e 2027. 1919 e 1920 (Campeonato Riobranquense) entram com nota (o Futebol Nacional não os considera "
        "oficiais). 1978: Juventus, com nota (a página da RSSSF de 2010 dá o Rio Branco por decisão fora de campo). 42 "
        "edições sem jogos (só o pódio). Futebol Nacional em 1919, 1920, 1950, 1958 e 2025 (sem página) e em 1978, 1993, "
        "2009, 2016, 2022 e 2024 (D-60); 2026 pela página da RSSSF.",
        "Páginas da RSSSF: o site caiu e voltou várias vezes em 22/12; as de 1973, 1976, 1978, 1980, 1984 e 1988-2024 (42) "
        "são as cópias do Internet Archive (rsssfbrasil/origem.json; a de 1992 é a de 07/12/2023, a mais nova é a tela "
        "\"Bot Verification\"), conferidas com o site em 23/12/2026: iguais. A de 2025 não existe (404). Nomes de jogadores com o caractere de substituição "
        "nessas cópias (2000-2009): os de grafia sem dúvida corrigidos (rsssf_ac1._ACENTOS_PERDIDOS), os outros ficam.",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela da página): VICE_PELA_WIKI em 1919, 1946, "
        "1957, 1992 e 2022; 1958 Rio Branco (Wikipédia e Futebol Nacional, fora dos 4 jogos); sem vice 1940, 1941 e "
        "1943-1945 (nenhuma fonte).",
        "Identidade: os clubes antigos de Rio Branco só pela RSSSF (rs-ac1-, com \"-AC\" quando o nome já existe): Ypiranga, "
        "Acreano SC, AA Acreana, AA Militar (1930) à parte do Militar FBC (vice de 1938), América, Fortaleza, Comercial, Duque "
        "de Caxias, Grêmio Sampaio (1967) e o Grêmio Acreano (Sena Madureira, 1994-1996). O calendário do ogol de 2001 não é o "
        "do campeonato (importar.OGOL_FORA). Sem cidade: Catuaba (1920, só no Futebol Nacional), Comercial e Militar FBC (só "
        "no pódio).",
        "A revisar: 1957 (o jogo final de 24/11 que os jornais contam e a federação não); 1976 (Juventus 1-1 Rio Branco, que a "
        "tabela conta como vitória do Juventus, \"[awd 1-0?]\" na página); o 3º lugar de 2026 (Galvez 3-1 Humaitá) só no "
        "ogol; tabelas divergentes (11, contra 102 que batem). 32 jogos sem data (1951: os 13 \"n/p\"; 1994: 10, só a "
        "campanha do Rio Branco). Autores dos gols: 40%. O ogol tem jogos de 2002 em diante.",
    ],
    "bra-pi-1": [
        "Escopo de 22/12/2026: 1916 a 2026, 128 edições: as 86 da Federação (1941-2026) e as 42 das ligas de cidade de "
        "1916-1940 (19 de Parnaíba e 23 de Teresina), uma edição por liga, com a sigla da liga na temporada (\"1918 LSP\", "
        "\"1918 DPET\"), só com o campeão (nenhum vice com duas fontes). Fora: 1936 em Parnaíba (o Paysandu, só a "
        "Wikipédia), os outros anos sem campeão conhecido em Parnaíba e 2027. 70 edições só com o pódio (as 42 das ligas, 27 "
        "da Federação e 1982, com 3 jogos). 1975: título dividido (River e Tiradentes). 1943: Flamengo (RSSSF e Wikipédia; o "
        "Futebol Nacional dá o Botafogo). Futebol Nacional em 1950 (sem página), 1978, 1980 e 2022 (D-60); 2025 só do ogol (a "
        "página não existe, 404); 2026 pela página da RSSSF (baixada do site em 23/12/2026).",
        "As páginas de ano da RSSSF vieram do Internet Archive (o site não respondeu em 22/12; origem.json) e foram "
        "conferidas com o site em 23/12/2026: iguais.",
        "Vice por duas das três fontes; sem vice: 1943, 1945, 1947, 1969 (sem acordo) e 1975 (título dividido); 2025: "
        "Fluminense (o resumo do Futebol Nacional dá o Altos, por erro); 1960, 1974 e 1976 pela Wikipédia e pelo Futebol "
        "Nacional (VICE_PELA_WIKI).",
        "Identidade: o Parnahyba SC é o Parnaíba do ogol (3384, de 1913; \"Parnaíba Sport Club\" nas páginas de 1973-2002); "
        "o Paysandu de Parnaíba (1928) é o 62016 do ogol (\"Paysandu-PI\"); o Ferroviário de 1964-1965 é o de Parnaíba "
        "(112470, o mesmo de 2023); os clubes antigos de Teresina (Botafogo, Artístico, Auto Esporte, Rio Negro, Santa Cruz, "
        "Cruzeiro, Militar, Theresinense, Tiradentes AC, Palmeiras) e de Parnaíba (Belga, International, Piauhy, Artístico, "
        "Fluminense e Flamengo de Parnaíba) só pela RSSSF; o Timon é de Teresina pela ficha do ogol e pela página de 2020 (o "
        "escopo supunha Timon-MA).",
        "A revisar: tabelas divergentes (52, contra 212 que batem; mais em 1986, 1963, 1990, 1988 e 2001); 24 jogos sem "
        "data (1962: "
        "11, \"[unknown dates]\" na página; 1955: 10, só os jogos do Ríver); as fases dos anos de turnos (1964, 1965, "
        "1975-2006, 2009 e 2011). Autores dos gols: 23%. O ogol tem jogos de 2000 em diante.",
    ],
    "bra-to-1": [
        "Escopo de 22/12/2026 (versão 2, refeita com a RSSSF): 1993 a 2026, 34 edições, as profissionais, que a Federação "
        "Tocantinense reconhece. Fora: as 4 amadoras de 1989-1992, a \"Tocantins Cup\" de 1997 (na mesma página da RSSSF) e "
        "2027. Nenhum título dividido; nenhuma edição só com o pódio. RSSSF em 31 edições (1993-2008, 2010-2023 e 2026); "
        "Futebol Nacional em 2009 e 2024 (D-60) e 2025 (sem página).",
        "Páginas da RSSSF: as de ano e a lista de campeões vieram do site em 22/12 (pesquisa do escopo); a lista de "
        "artilheiros (totops.htm) é a cópia do Internet Archive de 04/08/2025 (o site estava fora do ar em 23/12; "
        "origem.json), conferida com o site em 23/12/2026: igual.",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela ou a final da página): 1993 Intercap "
        "(VICE_PELA_TABELA; a Wikipédia dá o Gurupi); as três concordam nos outros anos.",
        "Identidade: o Intercap (1993-2006) à parte do Paraíso EC do ogol (3293, de 2007; \"Intercap\" nas linhas de 2010 e "
        "2012 e no Futebol Nacional de 2009 é ele); o Paraíso EC de 1999 é clube próprio (\"Paraíso EC (1999)\"); o Clube "
        "Atlético Tocantinense (2002-2005) é o Tocantins FC (15739, de Palmas); \"Tocantins\" é o Tocantins EC, de Miracema "
        "(94479), menos em 2008-2013 (o Tocantins FC; em 2006 e 2007 \"Tocantins/M\" e \"Tocantins/P\"); o Miracema EC é "
        "outro clube; Ricanato (2016) = Capital FC e NC Paraíso "
        "(2021-2022) = Nova Conquista, como no ogol. O ogol de 2015 dá o Tocantins FC no lugar do de Miracema "
        "(importar.CORRIGE_OGOL). Na Série C de 1995 o Intercap está no código 3293 (\"Paraíso\"): conferir na revisão.",
        "A revisar: tabelas divergentes (11, contra 97 que batem: 1999, 2018 e 2023 pelos W.O. sem gols, D-15; 2006; erros da "
        "página em 2001 e 2005); os 4 jogos dados contra o Paraíso excluído em 1999 entram como W.O.; as punições de pontos "
        "(2008, 2010, 2023, 2025) não entram na classificação calculada. Autores dos gols: 36%. O ogol tem jogos de 2008 em "
        "diante (2010 vazio).",
    ],
    "bra-ap-1": [
        "Escopo de 22/12/2026 (versão 2, com a RSSSF): 1944 a 2026, 81 edições (1944-1990 é a era amadora, 46 edições; "
        "profissional desde 1991). Fora: 1949 (a Wikipédia, pelo site da federação, diz \"Não disputado\"; a RSSSF e o "
        "Futebol Nacional dão o Macapá), 1996 (não disputado) e 2027. 1972: Santana campeão e São José vice (Wikipédia e "
        "Futebol Nacional; a RSSSF dá título dividido), com nota. 37 edições só com o pódio (32 sem jogos e as de 3 a 9 jogos "
        "no Futebol Nacional sem a final: 1963, 1972, 1977, 1988 e 1989). Futebol Nacional em 1962, 1964 e 2025 (sem "
        "página) e em 1965, 1974, 2010, 2012, 2021 e 2024 (D-60).",
        "Páginas da RSSSF: todas do site (origem.json vazio); as de 1945, 1955, 1958, 1984 e 1986, ligadas nas páginas "
        "vizinhas, dão 404 (23/12), e 2025 também. 2015: a última linha da página diz \"Trem are champions\" (erro; a final "
        "e a lista dão o Santos).",
        "Vice por duas das três fontes (Wikipédia, Futebol Nacional e a tabela ou a final da página): todos os 48 vices "
        "concordam; sem vice em 33 edições (16 em que só a Wikipédia o dá, entre elas 1964, 1965 e 1974, anos do Futebol "
        "Nacional, SEM_VICE, e 17 em que nenhuma lista o dá).",
        "Identidade: o Panair (1944) é o Macapá (15303; a ficha do ogol dá a fundação em 18/11/1944, o nome novo) e o Trem "
        "Beneficente é o Trem; o \"Guarani\" das páginas é o Guarany Atlético Clube; os clubes antigos de Macapá só pela "
        "RSSSF ou pelo Futebol Nacional (rs-ap1-): Construção e Cumaú (1944), Juventus, CEA Clube, América, Atlético Latitude "
        "Zero e Municipal (Futebol Nacional de 1962-1965), Guarany, Treze de Setembro, União, Londrina, Aliança (Santana), "
        "Mazagão e Ruy Barbosa (Ferreira Gomes). Sem cidade: Municipal (só no Futebol Nacional de 1964 e 1965). A página de "
        "1991 põe o Independente em Macapá (é o de Santana).",
        "A revisar: 2005, as finais com as datas de 10/07 e 17/07 na página, dentro do 2º turno (10 a 30/07; o São José e o "
        "Amapá com dois jogos em 10/07; o Futebol Nacional só tem o 1º turno); 2008, o Macapá 1-1 Santos de 12/05 tirado "
        "(cancelado no Futebol Nacional; a tabela ainda não fecha); tabelas divergentes (14, contra 103 que batem; 3 em "
        "2008 e 2 em 1975, 1993 e 2001: resultados que faltam na página e os pênaltis em colunas das tabelas de 2001); 22 jogos sem data (1962: 12, só a campanha do Santana no "
        "Futebol Nacional). Autores dos gols: 37%. O ogol tem jogos de 2012 em diante.",
    ],
    "bra-es-1": [
        "Escopo de 22/12/2026 (versão 2, com as páginas da RSSSF): 1917 a 2026, 110 edições (1917-1929 é a Taça Cidade de "
        "Vitória, que a federação reconhece como estadual; 1930-1961, o campeão da capital, com a Taça Estadual contra o "
        "campeão do Sul em 1930, 1936, 1944 e 1950-1953). 27 edições só com o pódio. Futebol Nacional em 14 edições (1921, "
        "1926, 1955 e 1964 sem página; 1917, 1919, 1927, 1929, 1951, 1956, 1969 e 1971 com 3 a 9 jogos, decisão do Guilherme; "
        "1957 e 1990, D-60) e nos 2 jogos que a página não traz em 1958 e 1975 (importar.JOGOS_DO_FN). 2014 pela RSSSF, sem "
        "os 18 W.O. do Aracruz, com nota (decisão do Guilherme).",
        "Mudou em relação ao escopo: o Rio Branco 15-0 América de 1945 (Futebol Nacional) fica de fora, com nota (o América "
        "foi eliminado e os pontos cancelados; as tabelas da página e do Futebol Nacional não o contam); o \"Capixaba\" de "
        "2025-2026 é o Capixaba Sport Club de Guaçuí (ogol 43253, de 1917), o mesmo de 1997 (o escopo o dava como novo).",
        "Vice por duas das três fontes: VICE_PELA_WIKI em 1945 (Caxias) e 2001 (Estrela do Norte); 1951 Comercial de Alegre (Futebol "
        "Nacional, decisão do Guilherme); 1985 Desportiva (a tabela incompleta da página dá o Estrela do Norte); "
        "25 edições sem vice (só a Wikipédia dá, ou nenhuma fonte).",
        "Identidade: os dois Rio Branco (o AC de Vitória, \"Rio Branco FC\" até 1941 e \"Rio Branco/C\" em Cariacica, e o FC "
        "de Venda Nova, \"/VN\", \"VNI\", \"F.C\"); os dois Linhares (o EC em 1991-2002, o FC de 2006 em diante); a AA Colatina "
        "(1978-1996) à parte do Colatina SE (2011-2014); o Vilavelhense dos anos 1940 à parte do de hoje (ogol 3534, de 2002); "
        "o América de Vitória (até 1944) à parte do de Linhares (1973-1982); três Comerciais (Castelo, Alegre, com o de 1951, "
        "e Muqui); três Santos (Vitória, Aribiri, Barra de São Francisco); em 2002 e 2003 o \"Nova Venécia\" é o SE Veneciano "
        "(nota das páginas); Conilon = Botafogo de Jaguaré (2012-2014). cidades dos clubes antigos pelo Futebol Nacional "
        "(participantes e fichas; pesquisa de 23/12/2026); sem cidade só o Vasco da Gama de 1940; o Mariano (1994) fica em "
        "Aracruz (Futebol Nacional), mas a página da RSSSF escreve São Silvano (Colatina): a revisar.",
        "A revisar: tabelas divergentes (57, contra 119 que batem; mais em 2001, 1996, 1985, 1982, 1997 e 1981); 1983 (a "
        "página repete a 7ª rodada da 1ª fase no lugar da última da 2ª: os 4 jogos repetidos saem, e a 2ª fase fica com 51 "
        "jogos); 1983 e 1982 com clubes em dois jogos no mesmo dia (datas da página, sem 2ª fonte); 2020: Estrela do Norte "
        "0-1 Vitória nas quartas (o ogol e o Futebol Nacional dão 1-0; ficou a página). 38 jogos sem data (1940 e 1944: só "
        "os jogos do campeão, sem data também no Futebol Nacional). Autores dos gols: 25%. O ogol tem jogos de 2006 em "
        "diante.",
    ],
}

# dicionários de decisões dos módulos de cada competição -> rótulo da seção
DICIONARIOS = {
    "BASE_OGOL": "Temporadas com o ogol como base dos jogos",
    "TABELAS_PARCIAIS": "Tabelas publicadas parciais (fora da conferência)",
    "SO_CLASSIFICACAO": "Temporadas sem os jogos na RSSSF (só as tabelas)",
    "WIKI_JUNTAR": "Temporadas completadas com jogos da Wikipédia",
    "FORMATO_INCOMPLETO": "Temporadas com parte dos jogos",
    "OBS_EDICAO": "Observações das edições",
    "CORRIGE_OGOL": "Clube trocado pelo ogol numa temporada (código -> código)",
    "CORRIGE_OGOL_JOGO": "Clube trocado pelo ogol num jogo",
    "NOME_MANUAL": "Nome da página casado à mão com o clube",
    "NOME_MANUAL_GRUPO": "Nome da página casado à mão, por grupo",
    "MANUAL_ANTIGO": "Clube das edições antigas casado à mão",
    "NOME_ANTIGO": "Nome curto das fases seguintes casado à mão (edições antigas)",
    "NOME_WIKI": "Nome da Wikipédia casado à mão",
    "NOME_CORRIGIDO": "Grafias da página corrigidas",
    "CIDADES": "Cidades abreviadas nas tabelas antigas",
    "CIDADE_DO_CLUBE": "Cidade de um clube corrigida",
    "CIDADE_DA_LINHA": "Cidade de uma linha de tabela corrigida",
    "JOGOS_FORA": "Jogos que ficam fora",
    "JOGOS_ANULADOS": "Jogos anulados",
    "RSSSF_FORA": "Clubes com todos os jogos fora",
    "OGOL_IGNORAR": "Jogos do ogol ignorados",
    "PLACAR_MANUAL": "Placares e jogos corrigidos à mão",
    "CORRECAO_JOGO": "Jogos corrigidos (placar, data, mando)",
    "AJUSTE_MANUAL": "Punições em pontos",
    "AJUSTE_FORA": "Punições que não valem",
    "FASE_ANO": "Fases da página renomeadas (por temporada)",
    "GRUPO_ANO": "Grupos montados à mão (por temporada)",
    "FASE": "Seções da Wikipédia -> fase e grupo",
    "EXPLICACOES": "Ocorrências explicadas, por temporada",
    "MANUAL_DB": "Clube do ogol casado à mão com o nome do banco",
    "MANUAL_NOVO": "Nome de exibição de clube novo, dado à mão",
    "FICHA_CORRIGIDA": "Fichas do ogol com cidade ou estado errados",
    "ANOS_A_PARTE": "Anos com torneio à parte na página (fica fora)",
    "TURNOS": "Anos com turnos (Taça Guanabara, Taça Rio) nos títulos das fases",
    "LETRAS": "Letras trocadas na página da RSSSF",
    "SEM_VICE": "Edições sem vice",
    "NOME_CODIGO": "Nomes da página casados à mão com o clube (todas as temporadas)",
    "NOME_ANO": "Nomes ambíguos casados à mão, por temporada",
    "GRAFIAS": "Grafias erradas da página (texto escaneado)",
    "CAMPEOES_DIVIDIDOS": "Títulos divididos (D-07)",
}

CAMPOS_COBERTURA = [("data", "data"), ("hora", "hora"), ("rodada", "rodada"), ("estadio", "estádio"), ("cidade", "cidade"),
                    ("publico", "público")]


def ler(slug: str, nome: str) -> list[dict]:
    arq = RAIZ / "data" / "coleta" / slug / "pacote" / f"{nome}.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def modulos(slug: str) -> list:
    """Carrega os módulos de coleta/<slug>/ sem rodar a importação. Os módulos das competições têm os mesmos nomes
    (importar, edicoes, pacote...) e o leitor comum da RSSSF guarda as correções de quem o carregou: limpa entre uma e
    outra."""
    pasta = RAIZ / "coleta" / slug
    nomes = {p.stem for d in COMPETICOES for p in (RAIZ / "coleta" / d).glob("*.py")} | {"rsssf", "gols", "ogol", "registro"}
    for m in [m for m in sys.modules if m in nomes]:
        del sys.modules[m]
    sys.path[:] = [p for p in sys.path if Path(p).name not in COMPETICOES]
    sys.path.insert(0, str(pasta))
    if str(AQUI) not in sys.path:
        sys.path.insert(1, str(AQUI))
    saida = []
    for arq in sorted(pasta.glob("*.py")):
        if arq.stem.startswith("baixar") or arq.stem in ("pacote",):
            continue
        saida.append(importlib.import_module(arq.stem))
    return saida


def pct(a: int, b: int) -> str:
    return "—" if not b else f"{100 * a / b:.0f}%"


def num(x) -> int:
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def texto_valor(v) -> str:
    """Valor de um dicionário de decisões: o motivo (texto mais longo) e os códigos/números curtos antes."""
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        motivo = v.get("motivo", "")
        resto = ", ".join(f"{k}={x}" for k, x in v.items() if k != "motivo")
        return (f"[{resto}] " if resto else "") + str(motivo)
    if isinstance(v, (tuple, list)):
        textos = [x for x in v if isinstance(x, str)]
        motivo = max(textos, key=len) if textos else ""
        outros = [str(x) for x in v if x is not None and not (isinstance(x, str) and x == motivo)]
        return (f"[{', '.join(outros)}] " if outros else "") + motivo
    return str(v)


def texto_chave(k) -> str:
    return " · ".join(str(x) for x in k) if isinstance(k, tuple) else str(k)


def decada(t: str) -> str:
    return f"{t[:3]}0s"


def no_banco(slug: str) -> str:
    """Edições e jogos da competição no db/futebol.db (só leitura)."""
    con = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    r = con.execute("SELECT (SELECT count(*) FROM edicao e WHERE e.competicao_id = c.competicao_id), (SELECT count(*) FROM partida p "
                    "JOIN edicao e ON p.edicao_id = e.edicao_id WHERE e.competicao_id = c.competicao_id) FROM competicao c "
                    "WHERE c.slug = ?", (slug,)).fetchone()
    con.close()
    return f"sim ({r[0]} edições, {r[1]} jogos)" if r else "não"


def paragrafo(rel: str, rotulo: str) -> str | None:
    m = re.search(rf"\*\*{rotulo}:\*\*\s*(.*?)\n\s*\n", rel, re.S)
    return re.sub(r"\s*\n\s*", " ", m.group(1)).strip() if m else None


def ficha(slug: str) -> tuple[str, dict]:
    mods = modulos(slug)
    comp = json.loads((RAIZ / "data" / "coleta" / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    ed, part, gols, cart = ler(slug, "edicoes"), ler(slug, "partidas"), ler(slug, "gols"), ler(slug, "cartoes")
    clf, fases, art, conf = ler(slug, "classificacao_final"), ler(slug, "fases"), ler(slug, "artilheiros"), ler(slug, "conferencia")
    clubes, pub, rod = ler(slug, "clubes"), ler(slug, "tabelas_publicadas"), ler(slug, "classificacao_rodada")
    temporada_de = {p["id"]: p["temporada"] for p in part}
    gols_por_t = Counter(temporada_de.get(g["partida_id"]) for g in gols)
    cart_por_t = Counter(temporada_de.get(c["partida_id"]) for c in cart)
    total_gols = sum(num(p["gols_mandante"]) + num(p["gols_visitante"]) for p in part)
    jogos_t = Counter(p["temporada"] for p in part)
    copa = comp.get("tipo") == "copa" or "copa" in slug
    banco = no_banco(slug)

    out = [f"# {comp['nome']} (`{slug}`) — documentação", "",
           f"Gerado por `python coleta/comum/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/` e dos módulos de "
           f"`coleta/{slug}/`. O relatório da importação, com as ocorrências temporada a temporada, está em "
           f"`docs/coleta/{slug}.md`.", ""]

    # ---- 1. o que temos
    sem_jogos = [e["temporada"] for e in ed if not jogos_t.get(e["temporada"])]
    incompletas = [e["temporada"] for e in ed if "incomplet" in (e["formato"] or "") and jogos_t.get(e["temporada"])]
    out += ["## 1. O que temos", "",
            f"- **Edições:** {len(ed)}, de {ed[0]['temporada']} a {ed[-1]['temporada']}"
            + (f"; sem nenhum jogo: {', '.join(sem_jogos)}" if sem_jogos else "")
            + (f"; com parte dos jogos: {', '.join(incompletas)}" if incompletas else "") + ".",
            f"- **Jogos:** {len(part)}; **gols:** {total_gols}; **gols com autor:** {len(gols)} ({pct(len(gols), total_gols)}); "
            f"**cartões:** {len(cart)}.",
            f"- **Clubes:** {len(clubes)}; **artilheiros:** {len({a['temporada'] for a in art})} temporadas com artilheiro "
            f"({len(art)} linhas, com empates).",
            f"- **Classificação final:** {len({c['temporada'] for c in clf})} temporadas; **rodada a rodada:** "
            f"{len({r['temporada'] for r in rod})} temporadas.",
            f"- **Tabelas publicadas guardadas para conferência:** {len(pub)} linhas.",
            f"- **No banco (`db/futebol.db`):** {banco}.",
            f"- **Observação da competição:** {comp.get('observacao') or '—'}", ""]

    # ---- 2. fontes e regras (do relatório)
    rel = (RAIZ / "docs" / "coleta" / f"{slug}.md").read_text(encoding="utf-8")
    out += ["## 2. Fontes e regras", ""]
    for rot in ("Temporadas", "Fontes", "Regras", "Desempate", "Edições sem os jogos"):
        if (p := paragrafo(rel, rot)):
            out += [f"**{rot}:** {p}", ""]

    # ---- 3. conferência
    ok = sum(num(c["tabelas_conferidas"]) for c in conf)
    div = sum(num(c["tabelas_divergentes"]) for c in conf)
    com_div = [c["temporada"] for c in conf if num(c["tabelas_divergentes"]) > 0]
    sem_tab = [c["temporada"] for c in conf if not num(c["tabelas_conferidas"]) and not num(c["tabelas_divergentes"])]
    faltam = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
              if c["jogos_esperados"] and num(c["jogos"]) < num(c["jogos_esperados"])]
    out += ["## 3. Conferência", "",
            f"- Cada temporada é comparada com as tabelas publicadas ({'RSSSF; Wikipédia em 1965 e 1990' if slug == 'bra-sp-2' else 'RSSSF'}): {ok} tabelas "
            f"fecham com os jogos e {div} divergem (cada divergência é explicada no relatório, na temporada).",
            f"- Temporadas com alguma tabela divergente: {', '.join(com_div) or 'nenhuma'}.",
            f"- Temporadas sem tabela para conferir: {', '.join(sem_tab) or 'nenhuma'}.",
            f"- Temporadas com menos jogos do que o ogol: {', '.join(faltam) or 'nenhuma'}.", ""]

    # ---- 4. cobertura por década
    por_dec = defaultdict(list)
    for p in part:
        por_dec[decada(p["temporada"])].append(p)
    gols_dec, golsaut_dec, cart_dec = Counter(), Counter(), Counter()
    for p in part:
        gols_dec[decada(p["temporada"])] += num(p["gols_mandante"]) + num(p["gols_visitante"])
    for t, n in gols_por_t.items():
        if t:
            golsaut_dec[decada(t)] += n
    for t, n in cart_por_t.items():
        if t:
            cart_dec[decada(t)] += n
    out += ["## 4. Cobertura de cada campo, por década", "",
            "Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).", "",
            "| Década | Jogos | " + " | ".join(r for _, r in CAMPOS_COBERTURA) + " | gols c/ autor | cartões/jogo |",
            "|" + "---|" * (len(CAMPOS_COBERTURA) + 4)]
    for d in sorted(por_dec):
        ps = por_dec[d]
        cel = [pct(sum(1 for p in ps if p.get(c)), len(ps)) for c, _ in CAMPOS_COBERTURA]
        out.append(f"| {d} | {len(ps)} | " + " | ".join(cel) + f" | {pct(golsaut_dec[d], gols_dec[d])} | {cart_dec[d] / len(ps):.1f} |")
    fontes_j = Counter(p["fonte"] for p in part)
    out += ["", "**Fonte de cada jogo:** " + "; ".join(f"{f or '—'}: {n}" for f, n in fontes_j.most_common()) + ".", ""]

    # ---- 5. formato ao longo do tempo
    def faixas(chave_fn):
        res, atual = [], None
        for e in ed:
            v = chave_fn(e)
            if atual and atual[0] == v:
                atual[2] = e["temporada"]
            else:
                atual = [v, e["temporada"], e["temporada"]]
                res.append(atual)
        return res
    out += ["## 5. Formato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v} clubes" for v, a, b in faixas(lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(lambda e: e["pontos_vitoria"])]
    out += ["", "**Nome oficial:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(lambda e: e["nome_oficial"])]
    out += ["", "**Formato de cada edição** (fases na ordem; grupos; mata-mata):", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(lambda e: e["formato"])]
    por_t = defaultdict(list)
    for f in fases:
        por_t[f["temporada"]].append(f)
    nomes_fases = Counter(f["fase"] for f in fases)
    out += ["", "**Fases que aparecem** (número de temporadas): " + "; ".join(f"{f} ({n})" for f, n in nomes_fases.most_common()) + "."]
    crit = Counter(f["criterio"] for f in fases if f["criterio"])
    if crit:
        out += ["", "**Critério de desempate:** " + "; ".join(f"{c} ({n} fases)" for c, n in crit.most_common()) + "."]
    obs = [(e["temporada"], e["observacao"]) for e in ed if e["observacao"]]
    out += ["", "**Observações das edições:**", ""]
    out += [f"- {t}: {o}" for t, o in obs] or ["- nenhuma"]
    out.append("")

    # ---- 6. campeões, acessos, rebaixados e punições
    camp = Counter(e["campeao"] for e in ed if e["campeao"])
    sem_campeao = [e["temporada"] for e in ed if not e["campeao"]]
    sit = defaultdict(Counter)
    for c in clf:
        if c["situacao"]:
            sit[c["situacao"]][c["clube"]] += 1
    puni = [(c["temporada"], c["clube"], c["ajuste_pontos"]) for c in clf if c["ajuste_pontos"] not in ("", "0")]
    out += ["## 6. Campeões, acessos, rebaixados e punições", "", "**Títulos:**", ""]
    out += [f"- {c}: {n}" for c, n in camp.most_common()]
    if sem_campeao:
        out += [f"- Sem campeão: {', '.join(sem_campeao)}"]
    for s, rot in (("acesso", "Acessos"), ("rebaixado", "Rebaixamentos")):
        if sit.get(s):
            out += ["", f"**{rot}:** {sum(sit[s].values())} no total; quem mais teve: "
                    + ", ".join(f"{c} ({n})" for c, n in sit[s].most_common(8)) + "."]
        elif not copa:
            out += ["", f"**{rot}:** nenhum marcado no pacote."]
    out += ["", "**Punições em pontos:**", ""]
    out += [f"- {t}: {c} {a}" for t, c, a in puni] or ["- nenhuma"]
    out.append("")

    # ---- 7. correções e decisões
    out += ["## 7. Correções e decisões (com o motivo)", "",
            f"Registradas nos módulos de `coleta/{slug}/`; cada uma também aparece no relatório, na temporada.", ""]
    achou = False
    for nome, rotulo in DICIONARIOS.items():
        for mod in mods:
            v = getattr(mod, nome, None)
            if not v or not isinstance(v, (dict, set, frozenset, list)):
                continue
            achou = True
            out += [f"### {rotulo} (`{mod.__name__}.{nome}`)", ""]
            if isinstance(v, dict) and len(v) > 40 and all(isinstance(k, tuple) and str(k[0])[:4].isdigit() for k in v):
                # muitas entradas por temporada (faixas de anos geradas): uma linha por valor, com os anos juntos
                grupos: dict[tuple, list] = {}
                for k, x in v.items():
                    grupos.setdefault((k[1:], texto_valor(x)), []).append(int(str(k[0])[:4]))
                for (resto, valor), anos in grupos.items():
                    anos = sorted(set(anos))
                    faixa = f"{anos[0]}-{anos[-1]}" if len(anos) > 1 and anos[-1] - anos[0] + 1 == len(anos) else \
                        ", ".join(map(str, anos))
                    out += [f"- **{faixa} · {' · '.join(map(str, resto))}:** {valor}"]
            elif isinstance(v, dict):
                for k, x in v.items():
                    if isinstance(x, list) and all(isinstance(i, str) for i in x):
                        out += [f"- **{texto_chave(k)}:** " + " / ".join(x)]
                    elif isinstance(x, dict) and "motivo" not in x:
                        out += [f"- **{texto_chave(k)}:** " + "; ".join(f"{a} → {b}" for a, b in x.items())]
                    else:
                        out += [f"- **{texto_chave(k)}:** {texto_valor(x)}"]
            else:
                out += [f"- {', '.join(map(str, sorted(v)))}"]
            out.append("")
            break
    rs = sys.modules.get("rsssf")
    if rs is not None and getattr(rs, "CORRECOES", None):
        out += [f"### Páginas da RSSSF corrigidas na leitura (`rsssf.CORRECOES`, registradas em `coleta/{slug}/rsssf_*.py`)", ""]
        for arq, lista in sorted(rs.CORRECOES.items()):
            motivos = list(dict.fromkeys(m for *_, m in lista if m))
            out += [f"- **{arq}:** " + "; ".join(motivos)]
        out.append("")
        achou = True
    if not achou:
        out += ["- nenhuma", ""]

    # ---- 8. limites e pendências
    m = re.search(r"## O que não deu para coletar\s*\n(.*?)(?:\n## |\Z)", rel, re.S)
    out += ["## 8. O que não deu para coletar", "", (m.group(1).strip() if m else "- (ver relatório)"), "",
            "## 9. Pendências e próximos passos", ""]
    out += [f"- {p}" for p in PENDENCIAS.get(slug, [])] or ["- nenhuma"]

    # ---- 10. arquivos e comandos
    pasta = RAIZ / "coleta" / slug
    def doc1(arq: Path) -> str:
        m = re.match(r'\s*(?:from __future__[^\n]*\n\s*)?"""(.*?)(?:\n\n|""")', arq.read_text(encoding="utf-8"), re.S)
        return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    out += ["", "## 10. Arquivos e comandos", "", "| Arquivo | O que faz |", "|---|---|"]
    out += [f"| `coleta/{slug}/{a.name}` | {doc1(a)[:220]} |" for a in sorted(pasta.glob("*.py"))]
    fontes_dir = sorted(p.name for p in (RAIZ / "data" / "coleta" / slug).iterdir() if p.is_dir() and p.name != "pacote")
    baixar = sorted(a.name for a in pasta.glob("baixar*.py"))
    out += ["",
            f"- Fontes baixadas: `data/coleta/{slug}/` ({', '.join(fontes_dir)}). Pacote: `data/coleta/{slug}/pacote/`. "
            f"Relatório: `docs/coleta/{slug}.md`.",
            "- Código comum: `coleta/comum/` (`rsssf.py` leitor das páginas da RSSSF Brasil, `ogol.py` calendários e fichas, "
            "`gols.py` autores dos gols, `registro.py` cadastro comum de nomes `data/coleta/comum/clubes_ogol.json`, `baixar.py` "
            "download educado).",
            "- Refazer do zero (da raiz do `clube_analitico`, logs no scratchpad):",
            ""]
    out += [f"  - `python coleta/{slug}/{b}` (ver o docstring)" for b in baixar]
    out += [f"  - `python coleta/{slug}/importar.py` (grava o pacote e o relatório; `importar.py <ano>` só mostra, sem gravar)",
            f"  - `python coleta/comum/testar_carga.py {slug} <pasta temporária>` (deve terminar com `-> OK`)",
            "  - `python coleta/comum/documentar.py`", ""]
    resumo = {"slug": slug, "nome": comp["nome"], "edicoes": len(ed), "de": ed[0]["temporada"], "ate": ed[-1]["temporada"],
              "jogos": len(part), "gols_autor": len(gols), "cartoes": len(cart), "clubes": len(clubes), "tabelas_ok": ok,
              "tabelas_div": div, "pendencias": len(PENDENCIAS.get(slug, [])), "banco": banco}
    return "\n".join(out) + "\n", resumo


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    SAIDA.mkdir(exist_ok=True)
    resumos = []
    for slug in COMPETICOES:
        txt, r = ficha(slug)
        (SAIDA / f"{slug}.md").write_text(txt, encoding="utf-8")
        resumos.append(r)
        print(f"{slug}: {r['edicoes']} edições, {r['jogos']} jogos", flush=True)
    idx = ["# Coleta Brasil (agente 2) — documentação", "",
           "Gerado por `python coleta/comum/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, a cobertura "
           "de cada campo década a década, o formato ao longo do tempo, campeões, acessos, rebaixados e punições, todas as "
           "correções e decisões com o motivo, o que não deu para coletar, as pendências e os comandos para refazer.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-brasil`).", "",
           "| Competição | Temporadas | Jogos | Gols c/ autor | Cartões | Clubes | Tabelas ok / div. | No banco | Pendências | Ficha |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in resumos:
        idx.append(f"| {r['nome']} | {r['edicoes']} ({r['de']}–{r['ate']}) | {r['jogos']} | {r['gols_autor']} | {r['cartoes']} | "
                   f"{r['clubes']} | {r['tabelas_ok']} / {r['tabelas_div']} | {r['banco']} | {r['pendencias']} | "
                   f"[{r['slug']}]({r['slug']}.md) |")
    idx += ["", "Fora das fichas: `bra-serie-a-artilheiros` (artilheiros oficiais da Série A, 1937-2025, pedido do agente 1; "
            "`coleta/bra-serie-a-artilheiros/montar.py`, relatório `docs/coleta/bra-serie-a-artilheiros.md`). A Série A e a "
            "Série B são do agente 1 (`serie_b/`).", "",
            "## Pendências de todas as competições", ""]
    for slug in COMPETICOES:
        for p in PENDENCIAS.get(slug, []):
            idx.append(f"- **{slug}:** {p}")
    idx += ["", "## Próximas competições", "",
            "- Ordem dada pelo Guilherme (22/11/2026): Mineiro (`bra-mg-1`), Gaúcho (`bra-rs-1`), Paulista A3 (`bra-sp-3`). "
            "Cada uma com o ok dele.", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
