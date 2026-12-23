"""Gera a documentação completa da coleta América do Sul em coleta/comum-sulamerica/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões, vices, rebaixados e ajustes de pontos; artilheiros; conferência com as tabelas publicadas;
- do código (coleta/<slug>/): como as edições foram definidas (docstring de edicoes.py), identidade dos clubes (docstring
  de clubes_<pais>.py) e todas as correções e decisões com o motivo (explicacoes.py: EXTRAS, CONSERTA_TEXTO, CORRIGE,
  TABELAS_FORA, EXPLICACOES);
- do relatório da importação (docs/coleta/<slug>.md): fontes, regras e o que ficou de fora;
- dos achados da revisão (docs/revisao/achados.csv, quem_corrige = coleta-sulamerica) ainda abertos;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum-sulamerica/documentar.py
"""
from __future__ import annotations

import ast
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SAIDA = AQUI / "documentacao"
LIGAS = ["arg-1", "uru-1", "chi-1", "col-1", "par-1", "per-1", "ecu-1", "bol-1", "ven-1", "arg-2", "col-2", "uru-2", "ecu-2", "par-2", "ven-2", "chi-2", "per-2", "bol-2", "arg-3", "uru-3", "col-3", "ecu-3", "par-3", "ven-3", "chi-3", "per-3", "bol-3"]
PAIS = {"arg-1": "arg", "uru-1": "uru", "chi-1": "chi", "col-1": "col", "par-1": "par", "per-1": "per", "ecu-1": "ecu", "bol-1": "bol",
        "ven-1": "ven", "arg-2": "arg2", "col-2": "col2", "uru-2": "uru2", "ecu-2": "ecu2", "par-2": "par2",
        "ven-2": "ven2", "chi-2": "chi2", "per-2": "per2", "bol-2": "bol2", "arg-3": "arg3", "uru-3": "uru3", "col-3": "col3", "ecu-3": "ecu3", "par-3": "par3", "ven-3": "ven3", "chi-3": "chi3", "per-3": "per3", "bol-3": "bol3"}

# o que falta em cada competição (manter à mão; os achados abertos da revisão entram sozinhos; a ordem geral está em
# COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "arg-1": [
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): campeão e pódio (AR-001 a AR-016, "
        "QU-001), datas (AR-022, QU-002, AR-024), fases (AR-025, AR-026), jogos (AR-018, AR-034: o 1926 Amateurs passou de "
        "43 para 325 jogos), artilheiros (AR-027 a AR-030), clubes (AR-031, AR-032, AR-033) e o Apertura 2026 (AR-043).",
        "Abertos fechados em 24/11: AR-020 (1929 pelas tabelas dos grupos, com os W.O.; Nacional de 1908 no fim; 1965 "
        "explicado), AR-021 (rebaixados pela Wikipédia em espanhol, rebaixados_es.py: 128 marcas novas) e QU-003 (25 "
        "jogos adiados casados com a ESPN pela data dela).",
        "QU-005 (23/12/2026, 3ª fonte): 1977 (Boca x Vélez, 19/08) e 1989/90 (Mandiyú x Boca, 25/03) trocadas pela lista "
        "de jogos do Boca da RSSSF (Walter Duer); 1945 e 1954 ficam com a data da RSSSF (jogos suspensos e completados "
        "depois, pelo Crónicas y Estadísticas; o historiadeboca dá a data em que terminaram). Travas do teste comum, de "
        "antes: 1937 River x Boca em 11/02/1939 e 1939 River x Huracán em 09/11/1941 (desempates; ano a conferir). Para a revisão: em 1912 Asociación os jogos de "
        "Alumni, Estudiantes, Gimnasia de Buenos Aires e Porteño (que saíram da liga) contam no pacote, mas não na tabela.",
        "Decisão do Guilherme pedida pela revisão e já respondida: 1891 só Saint Andrew's (D-07 b; o pacote já era assim).",
    ],
    "uru-1": [
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): classificação pela tabela anual "
        "de 1994 em diante, pódio pela lista da AUF, Supercopa fora, títulos da FUF e de 1926 sem campeão (D-09), clubes da "
        "FUF à parte (D-25 f), 2020 no ano certo, artilheiros (AUF 2013/14-2025; es 1900-1931).",
    ],
    "chi-1": [
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): coluna de bônus das tabelas de "
        "1979-1983, 1988 e 1989, vice pela lista oficial, tabela publicada como classificação em 14 edições, desempates, "
        "liguillas pré-Libertadores fora, 2020 no ano certo, placares de 1990-1995, clubes (D-25 a e b) e artilheiros.",
        "Abertos fechados em 24/11: CH-006 (1984, 1969 e 1970: a ordem da fase final de pontos vem antes da soma do ano, "
        "D-02 A; 1946 e 1951 ficam com a tabela acumulada, como a chilehist), CH-014 (1986: adversários da última rodada), "
        "CH-017 (gol da ESPN sem lado; 'Gabriel 2Vargas'), CH-022 (grupos herdados; 5º lugar do Provincial de 1968), CH-023 "
        "(1969: datas do ogol da fase final fora dos outros jogos; par repetido sem data só casa com placar igual) e CH-028 "
        "(calendário do ogol de 1964, 1971, 1977 e 1982 completo: 918 jogos ganharam data).",
        "Em 23/12/2026: CH-007 (4 placares e 1 mando corrigidos com o La Nación), CH-013 (7 trocas e mais 5 correções de "
        "1986-1990) e CH-028 em parte (17 datas novas; o resto sem fonte).",
        "Sem fonte: o ogol não tem jogos de 1952 a 1957 (calendários vazios na origem); 1986, Everton x Rangers com 2 gols a "
        "menos que a tabela da chilehist (explicado no relatório).",
    ],
    "col-1": [
        "1987 e 1991-1995 sem jogos: nenhuma fonte pública tem (só tabela final e campeão).",
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): vice pela colchamp, ordem por fase "
        "alcançada (D-02 A), tabelas finais de 1987 e 1991-1995 só com a Primera A, rebaixados pela es, 1964 sem jogos "
        "repetidos, Finalización e quadrangulares como fase de pontos, finais do Apertura em nível 0, datas de 1957 e 1971, "
        "artilheiros de 1971, 1977 e 1978.",
        "Abertos fechados em 24/11: CO-004 (3ª e 4ª voltas de 1955-1963 pela Wikipédia: 1955, 1958, 1960, 1961 e 1963 "
        "completos; 1959 com 261 de 264), CO-006 (1989 com as listas 'Fecha N', 242 jogos; hexagonal de 1976 completo), "
        "CO-009 (final de 2025 com {{fecha}} e a ESPN certa), CO-012 (grupos dos quadrangulares pelas tabelas; 1ª fase sem "
        "grupo), CO-013 (1957: octogonal cancelado, hexagonais A e B, desempate do grupo A, final dos hexagonais), CO-015 "
        "(1948 e 1949 pela tabela de confrontos da RSSSF), CO-016 (bônus da fase final na observação), CO-017 (artilheiros "
        "de 2008 em diante pela Wikipédia em espanhol), CO-018, CO-020 (data no título da rodada: 976 jogos) e as chaves "
        "'wiki:' do CORRIGE, que nunca valeram (finais do Apertura de 1974-1982).",
        "Em 23/12/2026: CO-004 (1966 com os 364 jogos, pela tabela de confrontos da Wikipédia), CO-015 (1977 e 1979: 2 "
        "placares corrigidos pela tabela da fase; os 6 da ESPN ficam com a RSSSF, explicados), CO-020 em parte (1562 datas "
        "novas; 1950-1952, 1969-1973, 1976, 1980, 1981 e 1984-1988 sem datas na fonte), CO-022 em parte (jogos que faltavam "
        "em 1953 e 2005 Finalización, desempate de 1972 como fase própria, diagnóstico explicado linha a linha; 139 "
        "divergências sem 2ª fonte) e CO-016 em parte (bônus de 1990 e 1991 na observação; fração de ponto não cabe no "
        "banco, que guarda pontos inteiros).",
        "Ainda abertos: CO-006 (1986 e 1988: a Wikipédia não tem os jogos que faltam); 1995/96 (tabelas de grupo com 18 "
        "jogos e a página com 19); 1956, 1964 e 1975 com clubes duas vezes no mesmo dia.",
    ],
    "par-1": [
        "76 edições sem jogos (1906-1959, 1968-1980, 1982-1995 sem fonte pública): campeão, vice e tabela parcial quando há.",
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): campeão e vice da lista sempre em "
        "1º e 2º (vice da es nos anos de vice duplo, D-22 a), tabelas parciais inteiras, 1982-1995 sem tabela de uma fase só, "
        "pré-temporada de 1962-1966 e copas de 2000, 2004 e 2005 fora, clubes (D-25 c e d), ESPN (gol sem lado, jogador "
        "'2', estádio sem patrocinador) e o Apertura 2026 (D-01).",
        "Abertos fechados em 24/11: PY-008 (1996-2007: fases do Apertura e do Clausura com o nome do torneio, 'Final do "
        "Apertura'; 1981: 1º turno, triangular de desempate e final do ano), PY-012 (rebaixados pelas notas das páginas da "
        "RSSSF, explicacoes.REBAIXADOS: 55 marcas novas), PY-018 (artilheiros de 2011 em diante pela Wikipédia em espanhol, "
        "goleadores_es.py), PY-019 (números da paratops mantidos, divergências explicadas) e PY-031 (textos da ficha).",
        "Rebaixados sem fonte: 2008 (a página não traz a tabela de promedios) e os anos antes de 1981.",
    ],
    "per-1": [
        "1912-1921 (Liga Peruana): pela D-06 (A), as edições ficam com a ordem e os participantes das páginas peru1912-1921 "
        "(sem jogos, salvo os poucos de 1912 que não entram).",
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): tabela do ano inteiro como "
        "classificação (1970-1979, 1998, 2000, 2009, 2012, 2020 pós-TAS, 2021 com o TAS; soma em 2001, 2004, 2005), final de "
        "2021, Jorge Chávez N°1 x do Callao, rebaixado só com 'Relegated', finais do Torneo de Verano, datas de 1990.",
        "Abertos fechados em 23/11: PE-010 (final nacional de 1990 como 'Final', em 3/2/1991; a do Regional II à parte), "
        "PE-012 (1988: liguilla final como 'Fase final' e o jogo do título como 'Final'), PE-014 (rebaixados pela Wikipédia "
        "em espanhol, rebaixados_es.py: 100 clubes em 48 edições), PE-015 (1996: Sáenz e Czornomaz com 20), PE-017 "
        "(placares: fica a RSSSF, explicado ano a ano; Cienciano 1-1 Universitario de 2004 contado; em 23/12/2026 entrou o "
        "Juan Aurich 2-0 Alianza Atlético do Apertura de 1999, que faltava), PE-022 (Deportivo "
        "Bancos em Pucallpa).",
        "Rebaixados de 1984 a 1991 (Regionais): só os que estão na classificação e saem do campeonato; a maior parte dos "
        "clubes regionais desses anos não está na classificação (jogos incompletos).",
    ],
    "ecu-1": [
        "ESPN sem lances de 2014 a 2020: gols com minuto e cartões desses anos só jogo a jogo (outra fonte).",
        "Correções da revisão feitas em 23/11 (ids em docs/coleta/pedidos-sulamerica.md): classificação com a soma de todos "
        "os jogos e a ordem da última fase de liga (D-02 A), disputa de 3º/4º lugar, rebaixados pela es (EC-004, EC-005), "
        "fases de 1963, 1966, 1997 e 1999, jogos repetidos de 1984, 1986 e 1994, W.O. de 1965 e de 2025 (D-20 c), datas.",
        "Abertos fechados em 23/11: EC-013 (gol da ESPN sem lado não entra) e EC-014 (artilheiro de 1988 com 19 gols, pela "
        "página do ano; 1996 e 1999 confirmados pelo El Universo).",
        "EC-017 (23/12/2026): a data de 2006 já estava certa; a de 1988 segue sem 3ª fonte.",
    ],
    "bol-1": [
        "Pedido do agente 1 (22/11, para quando o Guilherme mandar revisar): a classificação final de 1960, 1976, 1990, 1993 "
        "e 1994 deve trazer todos os clubes com jogos (eliminados com a posição da fase em que caíram), como no bra-sp-2.",
        "22 edições sem jogos (1952, 1954-1959 com o 1957 Mixto, 1961, 1963-1965, 1967, 1969, 1970, 1972-1975, 1980, 1981, "
        "1984): nenhuma fonte pública tem; o nacional de 1960-1964 não tem nem tabela (só campeão e vice). Fonte que "
        "resolveria: jornais da época ou um almanaque boliviano (ex.: historiadelfutbolboliviano.com, de Carlos Mesa).",
        "Jogos incompletos em 1951, 1960, 1966, 1968, 1971, 1976, 1978, 1979, 1982, 1983, 1985-1994: só as fases finais (ou "
        "jogos sem a divisão em fases, em 1990-1991). A tabela de confrontos parcial de 1992 ('Partial results', com células "
        "vazias) não foi lida: precisaria de leitura por coluna.",
        "Vice de 1961, 1963, 1964 e 1968: RSSSF e Wikipédia em inglês divergem; ficou o da RSSSF (decisão do agente, explicada "
        "no relatório). Conferir numa terceira fonte.",
        "BOL1-013 (23/12/2026): as tabelas publicadas confirmam os placares do pacote; nada trocado, explicado no relatório.",
        "Nomes que dependem do ano, a conferir: 'Universitario' sozinho de 1971 a 1994 = Universitario de Potosí; 'Litoral' "
        "de 1992 (a tabela da RSSSF diz [Oruro]) = Litoral de La Paz.",
    ],
    "ven-1": [
        "No banco numa versão anterior às correções de 23-24/11 e à decisão C1; recarga pedida ao agente 1 em 24/11.",
        "Decisão C1 do Guilherme (24/11/2026), depois de pesquisa: o Atlético Zulia (1996/97 e 1997/98, campeão de 1997/98) "
        "é o Unicol de Lagunillas renomeado (páginas da RSSSF de 1995/96 e 1996/97, Wikipédia em espanhol, ForoVinotinto); "
        "a nota da lista de campeões da RSSSF que o dava como Universidad de Los Andes não se sustenta.",
        "Era amadora (1921-1956): só 1940, 1955 e 1956 têm todos os jogos; 7 anos sem página (1922, 1924, 1931, 1938, 1939, "
        "1949, 1950) e 26 com jogos parciais ou só a classificação. Fonte que resolveria: jornais de Caracas da época (El "
        "Universal, La Esfera) ou o livro de Eliézer Pérez, autor das páginas da RSSSF.",
        "1993/94 e 1994/95: a Copa Venezuela (Apertura de 1993/94) e o Torneo Iniciación (1994/95) só têm tabelas; 8 jogos "
        "da liga de 1993/94 sem placar e 5 'drw' (empate sem placar) em 1994/95.",
        "Jogos que nenhuma fonte tem: Lara x Zamora (1992/93), Caroní x Zulia (Clausura 2011), Mineros x Zamora e "
        "Carabobo x Aragua (Apertura 2011); a tabela final dá o resultado de cada um (explicado no relatório).",
        "Vice de 1966 e 1975: RSSSF e Wikipédia em inglês divergem; ficou o da RSSSF.",
        "Artilheiros de 1974 e depois de 2007/08 só pela Wikipédia em inglês (a lista da RSSSF não tem).",
        "VEN1-007 (23/12/2026): Luifer Hernández, artilheiro de 2023, com 17 gols (lista oficial da Liga FUTVE; era 18); os "
        "outros anos ficam.",
    ],
    "arg-2": [
        "Coletada em 25/11 e 02/12/2026 (fase 3 do plano único, 1ª 2ª divisão pelo ranking FIFA). No banco desde 02/12 "
        "(agente 1); a promoção contra a 1ª divisão virou fase de desempate no mesmo dia (b2412889).",
        "1970: Ferro Carril Oeste campeão e Almirante Brown vice (D-26, 04/12); o Deportivo Morón, que a lista da RSSSF dá "
        "como campeão, com a nota de 1º da fase regular.",
        "2026 (ARG2-013, 23/12/2026): a temporada inteira pela Wikipédia em espanhol (a RSSSF ainda não tem a 2ª divisão de "
        "2026; D-30), 670 jogos, com a ESPN de prova (668 iguais em placar e data); campeão Godoy Cruz, vice Tristán Suárez.",
        "ARG2-012 (23/12/2026): 5 placares trocados pela Wikipédia em espanhol (1938: 2; 1955: 3), onde só ela fecha a "
        "tabela publicada; nos outros 25, fica a RSSSF (explicado). As 104 datas diferentes da amostra não foram tratadas.",
        "1906: a RSSSF dá o título aos reservas do Estudiantes (Buenos Aires); a Wikipédia, ao Estudiantes. Ficou o da RSSSF.",
        "28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, 1906-1916, Asociación de 1921-1926 e "
        "Amateurs de 1919) e 3 só com a tabela (Amateurs de 1920 a 1922). Pré-1927 com jogos só parciais (tabelas e finais). "
        "Fonte que resolveria: jornais da época.",
        "Divergências que ficam: quase todas de 1 gol ou de um jogo que falta na página (explicadas edição a edição no "
        "relatório); sem 3ª fonte antes de 2008 (a ESPN de 2007 só tem os jogos agendados).",
    ],
    "col-2": [
        "Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão da Colômbia, 3ª no ranking FIFA da CONMEBOL). Ainda não "
        "está no banco.",
        "Vices a confirmar com o Guilherme: 2002 (RSSSF: Deportes Tolima B, finalista; Wikipédia: Alianza Petrolera, que "
        "separa o título da Primera B do torneio de reservas) e 2025 (RSSSF: Cúcuta; Wikipédia: Patriotas). Ficaram os da RSSSF.",
        "Sem jogos: 1993 e 1994 (só a ordem final da RSSSF). Jogos parciais: 1991, 1992 e 1995 (Wikipédia, com tabelas que "
        "não fecham com os próprios resultados), 1995/96 (a RSSSF tem 10 das 13 datas da Copa Concasa I), 1996/97 (jogos "
        "\"Unk\" sem placar; a Concasa II só com tabelas), 1997-1999 (só as fases finais), 2002 e 2004 (rodadas "
        "incompletas). Fonte que resolveria: jornais da época (El Tiempo).",
        "Identidade dos clubes pelo artigo da Wikipédia em espanhol. A RSSSF diz que o Atlético Buenaventura virou o Unicosta "
        "em 1995; a Wikipédia os separa (ficaram separados). Pendência da col-copa: lá Depor FC e Atlético FC de Cali são "
        "dois clubes; o artigo é um só (na col-2 estão juntos); corrigir só com o ok do Guilherme.",
        "Em 2000 e 2001 a 1ª fase (cuadrangulares regionais) fica sem grupo: a página não marca os grupos.",
    ],
    "uru-2": [
        "Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão do Uruguai, 4º no ranking FIFA da CONMEBOL; escopo A: a "
        "2ª divisão de cada época). Ainda não está no banco.",
        "Antes de 1942 só o campeão (listas da Wikipédia em espanhol: Segunda División 1903-1914, Divisional Intermedia, Liga "
        "Amateur 1932-1934). Em 1932-1934 o 2º nível de fato foi a Primera División da Liga Uruguaya de Football Amateur "
        "(com o profissionalismo, os clubes da Intermedia jogaram a liga amadora); a Intermedia da FUF (1923-1925) não tem lista.",
        "Sem jogos de 1942 em diante: 1957-1959, 2005 e 2006 (só tabelas), 1961-1964, 1966-1968, 1971-1982, 1999-2004 e "
        "2006/07-2008/09 (só o campeão). Fonte que resolveria: jornais da época (El País, El Día).",
        "Identidade: o Huracán de 1993 e de 2010-11 a 2016 é o de Paso de la Arena (a RSSSF e os links da Wikipédia), não o "
        "Huracán Buceo; o Artigas de 2025 é o de Montevideo (mando no departamento de Artigas).",
        "A liga uru.2 da ESPN não tem jogos; o ogol só tem a 1ª divisão.",
    ],
    "ecu-2": [
        "Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão do Equador, 5º no ranking FIFA da CONMEBOL; escopo A: o "
        "2º nível de cada época). Ainda não está no banco.",
        "Sem jogos: 1967-1970, 1973-1981, 1983-1999 e 2001 (as páginas da Wikipédia de 1973-2008 têm os moldes de resultados e "
        "de tabela vazios; a RSSSF só tem a Serie B de 2000 em diante): entram com o campeão e o vice (a Segunda de 1983-1988 "
        "e 2001 também com a tabela; 2011 só com tabelas). 2000: o Clausura tem 30 dos 90 confrontos sem placar na RSSSF.",
        "Os promoções contra a 1ª divisão das etapas de 1974-1981 (2 a 3 jogos na Wikipédia) ficaram de fora: a página não diz "
        "de qual etapa são. Fonte que resolveria: jornais da época (El Universo, El Comercio).",
        "Sem autores dos gols (a RSSSF não traz na Serie B); a liga ecu.2 da ESPN não tem jogos; o ogol não tem a 2ª divisão.",
    ],
    "par-2": [
        "Coletada em 09/12/2026 (fase 3 do plano único, 2ª divisão do Paraguai; escopo A: o 2º nível de cada época, 1910-2025). "
        "Ainda não está no banco.",
        "Sem jogos: 1910-1997 (só o campeão e o vice; 1981 com a tabela). Jogos parciais: 1994 (final), 1998 (semifinais e "
        "final), 1999 (5ª rodada da liguilla final), 2000 (65 dos 112 jogos da fase de grupos; a fase final só com tabela) e "
        "2017 (9 das 30 rodadas). Fonte que resolveria: jornais da época (ABC Color, Última Hora) e a APF.",
        "Terceira fonte pedida: qual dos dois Cerro Porteño PF x Deportivo Capiatá de 2011 (os dois 2-1) foi o do protesto (o "
        "ajuste de pontos está só na classificação); o River Plate x 12 de Octubre de 2013 (falta na Wikipédia); o Fernando de "
        "la Mora 0-4 Sport Colombia de 2015 (a tabela pede outro placar); as datas da rodada 28 de 2012 e de uma rodada de "
        "2015 (a Wikipédia repete a de outra rodada: ficaram sem data).",
        "Divergências entre a lista da RSSSF e a página histórica dela (parahist) em 1913, 1920, 1929-1932: ficam as listas.",
        "Marte Atlético (campeão de 1915 e 1916): cidade corrigida para Luque na par-1 em 10/12 (Wikipédia e RSSSF).",
        "Sem autores dos gols de 2011 em diante (a Wikipédia não traz nas tabelas de resultados); a ESPN não tem a Intermedia; "
        "o ogol não tem a 2ª divisão paraguaia.",
    ],    "ven-2": [
        "Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão da Venezuela; escopo A: o 2º nível de cada época, 1944-2026). "
        "Ainda não está no banco.",
        "Sem jogos: 1944-1998/99 (só o campeão e o vice; 1991/92 a 1993/94 com as tabelas). Jogos parciais: 2010/11 (Clausura "
        "pela Wikipédia, com jogos sem placar), 2015, 2016, 2018, 2019, 2024 e 2025 (a fase regular só com tabelas). Fonte que "
        "resolveria: jornais da época (Meridiano, El Nacional) e a FVF.",
        "Terceira fonte pedida: como foi decidido o título de 2026 (1-1 no agregado da final, sem pênaltis na Wikipédia); o "
        "campeão de 1962 (só a Wikipédia); o vice de 1980 (RSSSF Unión Deportiva Valera, Wikipédia Unión Deportiva Lara).",
        "Artilheiros só de 2002/03 a 2016 (ficha da Wikipédia); de 2017 em diante a ficha não traz.",
        "Sem autores dos gols de 2008/09 em diante (a RSSSF e a Wikipédia não trazem); a ESPN e o ogol não têm a 2ª divisão.",
    ],
    "chi-2": [
        "Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão do Chile; escopo A: o 2º nível de cada época, 1935-2026). "
        "Ainda não está no banco.",
        "Sem jogos: 1935-1949 (Serie B e DIVHA, só o campeão), 1984-1986 e 1993-1995 (só as tabelas da RSSSF) e 1992 (só o "
        "campeão). Jogos parciais: 1987-1991 (só as liguillas), 2012 e 2013/14 (só as fases finais), 2018 (143 dos 240 jogos "
        "da fase regular na Wikipédia). Fonte que resolveria: o ogol (zerozero) para 1984-1995 e 2012-2014, não baixado.",
        "Artilheiros só onde a ficha da Wikipédia traz (11 edições); as listas \"Topscorers\" da RSSSF não entraram.",
        "Sem autores dos gols nas edições da Wikipédia (2012 em diante); a ESPN não entra.",
    ],
    "per-2": [
        "Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão do Peru; escopo A: o 2º nível de cada época, 1912-2026; "
        "anos com dois campeões em duas edições). Ainda não está no banco.",
        "Sem jogos: 1912-1997 (o campeão, e o vice até 1934; 1983 e 1993-1997 com as tabelas da RSSSF). Jogos de 1998 a "
        "2026. Fonte que resolveria os anos antigos: jornais de Lima (El Comercio) e a FPF.",
        "Divergências de campeão com a Wikipédia em espanhol (1929, 1936, 1940; campeões em 1937, 1938, 1941, 1942 e 1973, "
        "sem torneio na RSSSF): ficam a RSSSF; terceira fonte pedida.",
        "Artilheiros só onde a ficha da Wikipédia traz (4 edições); as listas da RSSSF não entraram.",
        "A Copa Perú fica de fora (competição à parte; pode entrar depois como per-copa ou como 2º nível da época).",
    ],
    "bol-2": [
        "Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão da Bolívia; escopo A: o 2º nível nacional, 1989-2026, "
        "com todas as fases da Copa Simón Bolívar). Ainda não está no banco.",
        "Sem jogos: 1989-1997 (só o campeão e o vice da lista da RSSSF). Jogos parciais: as etapas departamentais de "
        "2020-2025 só têm as tabelas (os números entram na campanha); 2026: o mata-mata final só pelo chaveamento da "
        "Wikipédia (mando presumido, sem data) e a promoção ainda não jogada (16 e 20/12).",
        "Clubes: 174 novos, 48 só com o departamento (a fonte não dá a cidade). A conferir com uma 3ª fonte: Universidad "
        "Cruceña (bol-2) e Universidad Santa Cruz (bol-1, 1969-1972) podem ser o mesmo clube; o vice de 1996 (\"Universidad\") "
        "e o de 1992 (\"Universidad Católica\") ficaram sem cidade na lista; o 31 de Octubre de 2010 (\"-Huanuni\", Oruro) "
        "ficou como o de La Paz da bol-1 (mudança de cidade).",
        "Na bol-1, três dados que a bol-2 contradiz: Atlético Pompeya é de Trinidad (Beni) na RSSSF de 1998-1999 (a bol-1 põe "
        "Santa Cruz); ABB é de La Paz (a bol-1 põe Sucre); Gualberto Villarroel é de Oruro (a bol-1 põe San José de "
        "Chiquitos). E o \"Francesa\" da bol-1 pode ser a Fancesa.",
        "Artilheiros só onde a ficha da Wikipédia traz (3 edições); autores dos gols da RSSSF de 1998 a 2010.",
        "Fora do escopo: a Copa Bolivia de 2012-2016 (o 3º nível) e as ligas departamentais (Primera A).",
    ],
    "arg-3": [
        "Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão da Argentina; escopo A: o 3º nível de cada "
        "época, 1900-2026, a linha metropolitana da AFA). No banco desde 16/12/2026; a versão com os achados ARG3-001 a "
        "ARG3-025 da revisão corrigidos (23/12/2026) ainda espera a recarga.",
        "Sem jogos de 1900 a 1985 (o campeão da lista da RSSSF e, em 71 edições, o vice da lista da Wikipédia em espanhol, "
        "fonte única). A RSSSF tem as tabelas de 1937-1969 (arg3hist.html, só "
        "pontos), ainda não lidas; a Wikipédia em espanhol pode ter as da Primera C de 1970-1985. Gols com autor só onde a "
        "página traz (167).",
        "Fora do escopo, a ver depois: o 3º nível do interior (Torneo del Interior, Argentino A, Federal A) como "
        "competição paralela; os Torneos Zonales de 1986/87-1992/93; o Torneo Apertura de 1986 da Primera C.",
        "2026: falta a volta da final do reducido (até 19/12/2026). 2014 sem campeão (D-153, como a D-49 da arg-2): Grupo B "
        "com o reducido do ano. 2019/20 sem campeão e o Torneo Transición 2020 à parte (D-154).",
        "Leitor comum (rsssf_sul.py), contornado na arg-3: \"not continued\" lido como \"continued\"; título de grupo com "
        "data (\"Zone B [Aug 20]\") e tabela com a posição sem ponto não são lidos.",
        "Segunda fonte do campeão só em 2012/13 e 2026 (ficha da Wikipédia); nos outros anos, só a lista da RSSSF.",
    ],
    "uru-3": [
        "Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão do Uruguai; escopo A: o 3º nível de cada época, "
        "1913-2026). Ainda não está no banco.",
        "Sem jogos de 1913 a 1995 (só o campeão; 1994 com as tabelas). 1996: a página começa na 3ª rodada. Sem segunda fonte "
        "do campeão (a Wikipédia em espanhol do 3º nível não foi baixada).",
        "Identidade a conferir: \"Italiano\" de 1990 em diante ficou como o Deportivo Italiano (o Sportivo Italiano, campeão "
        "de 1985, é outro); \"Huracán\" de 1954 em diante, o de Paso de la Arena.",
        "2026: falta a última rodada do Torneo Final e o Segundo Ascenso (D-30).",
        "Fora do escopo: os torneios do interior (OFI) e a Divisional D (4º nível).",
    ],
    "col-3": [
        "Coletada em 16/12/2026 (fase 4 do plano único, letra a: 3ª divisão da Colômbia, a Categoría Primera C; escopo A). "
        "Ainda não está no banco.",
        "Quase só campeão e vice: 1991-2010 pela lista da RSSSF, 2021-2026 pela ficha da Wikipédia em espanhol; jogos só de "
        "2000 (o começo de um grupo semifinal) e 2007 (2 jogos do grupo final); 2003 só com a tabela do torneio final.",
        "Divergências com a Wikipédia em espanhol (fica a RSSSF; terceira fonte pedida): campeões em 1992 (Deportes Quindío "
        "B), 2002 (Expreso Rojo) e 2005 (La Tebaida FC), anos \"not played\" na RSSSF; 2000 (El Cerrito FC x Chicó FC).",
        "Identidade a conferir: Chicó FC de 2000 = Boyacá Chicó (como na col-2); Corpereira de 1999 = Deportivo Pereira "
        "(reservas); Ferroclub = Santa Rosa de Cabal FC e Seguros La Equidad = Internacional de Bogotá (regras da col-2).",
        "Fora: os jogos de 2021-2026 (cerca de 200 clubes amadores por ano, na Wikipédia).",
    ],
    "ecu-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Equador, a Segunda Categoría nos anos em que "
        "ela foi o 3º nível; escopo A: 1971-1972, 1974-1982 e 1989-2026). Ainda não está no banco.",
        "Sem jogos de 1971 a 2001 (só o campeão e o vice da lista da RSSSF; 1972 e 1978-1982 sem vice). 2002-2004: só parte dos "
        "Zonales (a RSSSF dá alguns resultados). 2011: só a final (a página da Wikipédia tem os resultados vazios).",
        "Só a etapa nacional: os campeonatos provinciais ficam de fora (centenas de clubes amadores por ano).",
        "Segunda fonte do campeão só de 2011 em diante (ficha da Wikipédia; bate em todos os anos). 2025 e 2026: campeão e "
        "vice só pela Wikipédia.",
        "Identidade a conferir: \"Universidad Técnica de Loja\" (2004) e \"UTP de Loja\" juntos como UT Loja; o Águilas de "
        "Sangolquí (2007) junto do de Santo Domingo; \"Talleres\" de 2011-2017 como o de Santo Domingo (2004); Señor Montúfar "
        "(2026) separado do Inter de Quito, que a Wikipédia linka.",
        "138 clubes sem cidade (quase todos com a província, pela bandeira da Wikipédia).",
    ],
    "par-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Paraguai; escopo A: a Primera B da região de "
        "Assunção, 1939-2026). Ainda não está no banco.",
        "Fora: o torneio do interior, outro 3º nível paralelo (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, "
        "2011-2026), que pode virar uma competição à parte.",
        "Sem jogos de 1939 a 1999 (menos o fim de 1964), em 2001, 2011 e 2014 (só o campeão e o vice; antes de 1951 a lista "
        "não tem vice). Parciais: 2000, 2002-2004, 2012 e 2013.",
        "Divergências jogos x tabela em 10 edições, todas da fonte (explicadas no relatório); 2017 e 2019 com mais de 10 "
        "clubes fora na tabela da Wikipédia (sem outra fonte).",
        "Identidade a conferir: os três General Caballero de Assunção separados (Zeballos Cué, Campo Grande, San Felipe); a "
        "par-copa junta o de Campo Grande ao de Zeballos Cué (\"General Caballero (CG)\" e \"(Campo Grande)\", 2018-2023). "
        "2000: o \"Silvio Pettirossi (Encarnación)\" da RSSSF ficou como o de Assunção.",
        "8 clubes sem cidade (Atlético Juventud, Pilcomayo, 3 de Noviembre, Sport Colonial, Valois Rivarola e Deportivo "
        "Pinozá, como já estavam nos outros pacotes; Peñarol e Sport América, novos).",
    ],
    "ven-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível da Venezuela; escopo A: o 3º nível de cada época, "
        "1999/00-2026: Aspirantes, Segunda División B, Tercera División). Ainda não está no banco.",
        "Sem jogos de 1999/00 a 2003/04 e em 2026 (só o campeão e o vice). 2025 fora (a lista da Wikipédia repete 2024).",
        "Sem campeão único em 2004/05 e de 2012/13 a 2015; sem classificação final também de 2016 a 2018 (as páginas da "
        "Wikipédia têm só parte dos jogos dos grupos).",
        "Tercera de 2019, 2023 e 2024: só a fase nacional (RSSSF); a 1ª fase de ligas estaduais fica de fora.",
        "Identidade a conferir: a Unión Deportiva Valera de 1980 (ven-2) junto do Deportivo Valera de 2005-2007; o UD Lara da "
        "Tercera junto da Unión Deportiva Lara; os dois Hermandad Gallega (Valencia e Caracas) separados; Orinoco FC e "
        "Orinoco SC separados; 2019: campeão Fundación Lara Deportiva (RSSSF) e não a Academia Rey (lista da Wikipédia).",
        "43 clubes sem cidade.",
    ],
    "chi-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Chile; escopo A: o 3º nível de cada época, "
        "1981-2026: Tercera División até 2011, Segunda División Profesional de 2012 em diante). Ainda não está no banco.",
        "De 1983 a 1996 quase só as tabelas (Wikipédia e RSSSF); 1997 e 1998 só parte dos jogos; 2012 e 2026 só as tabelas e a "
        "promoção (a matriz de 2012 não é lida).",
        "Divergências jogos x tabela em 12 edições, quase todas de 1 ou 2 gols na fonte (explicadas no relatório).",
        "Identidade a conferir: o Atlético Caupolicán como o Deportes Rengo (nota da RSSSF); \"Unión Comercio\" (1981-1982) "
        "como o Deportes Santa Cruz e \"Deportes Los Náuticos\" (1991) como o Naval (links da Wikipédia); o Green Cross da "
        "Tercera (1990-2010) como o UDE Temuco (RSSSF: \"aka Green Cross\"), e não o Deportes Temuco da chi-2; os times da "
        "1ª sem o \"B\" na Tercera como reservas.",
        "11 clubes sem cidade.",
    ],
    "per-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Peru; escopo A: o 3º nível de cada época, "
        "2006-2026: Copa Perú até 2024, Liga 3 de 2025 em diante). Ainda não está no banco.",
        "Da Copa Perú, só o mata-mata da Etapa Nacional (opção B, ok do Guilherme em 22/12): a Etapa Regional, a primeira "
        "fase nacional de 50 clubes e as etapas distrital, provincial e departamental ficam de fora (centenas de clubes "
        "amadores por ano), e podem entrar depois numa competição à parte, com a Copa Perú de 1967 a 2005 e a de 2025 em "
        "diante (4º nível).",
        "2023, 2024 e os play-offs da Liga 3 2026 vêm da Wikipédia em espanhol (a RSSSF não os tem ou tem incompletos).",
        "Divergências jogos x tabela só na Liga 3 (2025: o Rauker FC desistiu e a página não lista os jogos dados 3-0; "
        "2026: jogos que faltam nas duas fontes), explicadas no relatório.",
        "Identidade a conferir: UD Ascensión como um clube só (Huancavelica; a RSSSF põe \"(Abancay)\" em 2018 e 2019); "
        "\"Centro Social\" (2024) como o Centro Social Pariacoto; os Maristas de Huacho (CSD, \"Maristas Huacho\", Deportivo) juntos; as "
        "mudanças de nome de 2026 (Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle Sagrado FC, Alto Rendimiento "
        "JVM -> Corazón de León, FCR San Antonio -> Sporting Company) como um clube só; Deportivo Volante e Cultural "
        "Volante (Bambamarca) separados.",
        "40 clubes sem cidade.",
    ],
    "bol-3": [
        "Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível da Bolívia; escopo A: a Copa Bolivia, 2012-2016, "
        "o 3º nível nacional da época da Nacional B). Ainda não está no banco.",
        "2016 só com as tabelas dos grupos (nenhuma fonte tem os jogos); em 2015 e 2016 o 3º lugar e a final foram "
        "cancelados (campeão pelo saldo ou pela campanha).",
        "Fora, e podem virar competições à parte: o Torneo Nacional Interprovincial (2011-2019, rota paralela dos clubes de "
        "província; só a Wikipédia, com jogos em parte dos anos) e as ligas departamentais (Primera A).",
        "Divergências jogos x tabela de 1 ou 2 gols em 2012, 2014 e 2015 (explicadas no relatório); 2015: placar invertido "
        "na Wikipédia (Guaraní de Sucre 3-1 Ramiro Castillo, pelas duas tabelas).",
        "Identidade a conferir: o San Joaquín de 2013 (Guayaramerín) separado do San Joaquín Gota de Oro da bol-2 (a "
        "Wikipédia tem um artigo para cada); \"Universitario\" pelo grupo (Pando em 2012; Cochabamba e Beni em 2013); "
        "\"Mariscal Sucre\" (2016) como o de Cobija e \"Stormers\" como o de Sucre.",
        "1 clube sem cidade (Interfi, de Potosí, como já estava na bol-2).",
    ],
}

# rótulo de cada dicionário de explicacoes.py
DICIONARIOS = {
    "CONSERTA_TEXTO": "Erros de digitação da página da RSSSF corrigidos antes da leitura",
    "CORRIGE": "Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados)",
    "EXTRAS": "Jogos acrescentados à mão (a página traz em texto corrido)",
    "TABELAS_FORA": "Tabelas da página que não são da edição",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
}

CAMPOS_COBERTURA = [("data", "data"), ("hora", "hora"), ("rodada", "rodada"), ("estadio", "estádio"), ("cidade", "cidade"),
                    ("publico", "público")]


def ler(slug: str, nome: str) -> list[dict]:
    arq = RAIZ / "data" / "coleta" / slug / "pacote" / f"{nome}.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def modulo(slug: str, nome: str):
    """Carrega coleta/<slug>/<nome>.py com nome único (os módulos das ligas têm o mesmo nome)."""
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    if not caminho.exists():
        return None
    sys.path.insert(0, str(AQUI))
    spec = importlib.util.spec_from_file_location(f"{slug.replace('-', '_')}_{nome}", caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def docstring(slug: str, nome: str) -> str:
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    return (ast.get_docstring(ast.parse(caminho.read_text(encoding="utf-8"))) or "") if caminho.exists() else ""


def pct(a: int, b: int) -> str:
    return "—" if not b else f"{100 * a / b:.0f}%"


def num(x: str) -> int:
    return int(x) if x not in ("", None) else 0


def texto_chave(k) -> str:
    return " · ".join(str(x) for x in k) if isinstance(k, tuple) else str(k)


def texto_correcao(v) -> str:
    """Valor de CONSERTA_TEXTO ((antes, depois, motivo)) ou de CORRIGE ({esp, gm_of, descartar, motivo})."""
    if isinstance(v, tuple) and len(v) == 3:
        if v[1] is None:   # a linha toda sai (jogo repetido)
            return f"linha de «{v[0].strip()}» apagada: {v[2]}"
        return f"«{v[0].strip()}» → «{v[1].strip()}»: {v[2]}"
    if isinstance(v, dict):
        o_que = []
        if v.get("descartar"):
            o_que.append("descartado")
        if "esp" in v:
            o_que.append({"": "vale o placar de campo", "awd": "decidido fora de campo", "n/p": "não jogado",
                          "anulado": "anulado", "abd": "abandonado"}.get(v["esp"], v["esp"]))
        if "gm_of" in v:
            o_que.append(f"placar oficial {v['gm_of']}-{v['gv_of']}")
        outros = {k: x for k, x in v.items() if k not in ("descartar", "esp", "gm_of", "gv_of", "motivo")}
        o_que += [f"{k} = {x}" for k, x in outros.items()]
        return (f"[{', '.join(o_que)}] " if o_que else "") + str(v.get("motivo", ""))
    return str(v)


def decada(ano: str) -> str:
    return f"{ano[:3]}0s"


def paragrafos(rel: str) -> dict[str, str]:
    """Parágrafos "**Rótulo:** texto" do cabeçalho do relatório (antes da tabela de edições)."""
    cab = rel.split("\n| Temporada")[0]
    saida = {}
    for p in re.split(r"\n\s*\n", cab):
        if m := re.match(r"\*\*(.+?):?\*\*:?\s*(.*)", p.strip(), re.S):
            saida[m.group(1).rstrip(":")] = re.sub(r"\s*\n\s*", " ", m.group(2)).strip()
    return saida


def faixas(ed: list[dict], chave_fn) -> list[list]:
    res, atual = [], None
    for e in ed:
        v = chave_fn(e)
        if atual and atual[0] == v:
            atual[2] = e["temporada"]
        else:
            atual = [v, e["temporada"], e["temporada"]]
            res.append(atual)
    return res


def achados_abertos(slug: str) -> list[dict]:
    arq = RAIZ / "docs" / "revisao" / "achados.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return [x for x in csv.DictReader(f) if x["competicao"] == slug and x["quem_corrige"] == "coleta-sulamerica"
                and x["situacao"] == "aberto"]


def ficha(slug: str, no_banco: set[str], commits: dict[str, str]) -> tuple[str, dict]:
    comp = json.loads((RAIZ / "data" / "coleta" / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    ed, part, gols, cart = ler(slug, "edicoes"), ler(slug, "partidas"), ler(slug, "gols"), ler(slug, "cartoes")
    clf, fases, art, conf = ler(slug, "classificacao_final"), ler(slug, "fases"), ler(slug, "artilheiros"), ler(slug, "conferencia")
    clubes, pub = ler(slug, "clubes"), ler(slug, "tabelas_publicadas")
    ano_de = {e["temporada"]: e["ano_inicio"] for e in ed}
    temporada_de = {p["id"]: p["temporada"] for p in part}
    com_placar = [p for p in part if p["gols_mandante"] != ""]
    total_gols = sum(num(p["gols_mandante"]) + num(p["gols_visitante"]) for p in com_placar)
    sem_jogos = [c["temporada"] for c in conf if num(c["jogos"]) == 0]
    rel = (RAIZ / "docs" / "coleta" / f"{slug}.md").read_text(encoding="utf-8")
    par = paragrafos(rel)

    out = [f"# {comp['nome']} (`{slug}`) — documentação", "",
           f"Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/`, do "
           f"código `coleta/{slug}/` e do relatório `docs/coleta/{slug}.md` (que tem o detalhe edição a edição).", ""]

    # ---- 1. visão geral
    out += ["## 1. O que temos", "",
            f"- **Edições:** {len(ed)}, de {ed[0]['temporada']} a {ed[-1]['temporada']}; {len(sem_jogos)} sem jogos.",
            f"- **Jogos:** {len(part)} ({len(com_placar)} com placar); **gols:** {total_gols}; **gols com autor:** {len(gols)} "
            f"({pct(len(gols), total_gols)}); **cartões:** {len(cart)}.",
            f"- **Clubes:** {len(clubes)}; **artilheiros:** {len({a['temporada'] for a in art})} edições com artilheiro "
            f"({len(art)} linhas, com empates).",
            f"- **Classificação final:** {len({c['temporada'] for c in clf})} edições; **tabelas publicadas guardadas para "
            f"conferência:** {len(pub)} linhas.",
            f"- **No banco:** {'sim' if slug in no_banco else 'ainda não'}; **último commit do pacote:** "
            f"{commits.get(slug) or 'nenhum (pacote ainda não commitado)'}.",
            f"- **Observação da competição:** {comp.get('observacao') or '—'}", ""]

    # ---- 2. definição das edições, fontes e regras
    out += ["## 2. Edições, fontes e regras", "", "**Como as edições foram definidas** (docstring de `edicoes.py`):", "",
            "```", docstring(slug, "edicoes"), "```", ""]
    for rot in par:
        if rot in ("Fontes", "Regras", "Clubes", "Edições") or rot.startswith(("Até", "Tabela anual", "1912")):
            out += [f"**{rot}:** {par[rot]}", ""]

    # ---- 3. conferência
    ok = [c["temporada"] for c in conf if num(c["tabelas_conferidas"]) > 0 and num(c["tabelas_divergentes"]) == 0]
    div = [c["temporada"] for c in conf if num(c["tabelas_divergentes"]) > 0]
    sem_conf = [c["temporada"] for c in conf if c["temporada"] not in ok and c["temporada"] not in div]
    # PY-031: "menos" e "mais" à parte (1965 do par-1 tinha mais jogos que o esperado e aparecia como "menos")
    incompletas = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
                   if num(c["jogos"]) and c["jogos_esperados"] and num(c["jogos"]) < num(c["jogos_esperados"])]
    a_mais = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
              if num(c["jogos"]) and c["jogos_esperados"] and num(c["jogos"]) > num(c["jogos_esperados"])]
    out += ["## 3. Conferência", "",
            "Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a "
            "lista de campeões da Wikipédia.", "",
            f"- **Edições em que todas as tabelas fecham com os jogos:** {len(ok)}.",
            f"- **Edições com alguma tabela divergente** ({len(div)}; motivo no relatório, na edição): {', '.join(div) or 'nenhuma'}.",
            f"- **Edições sem tabela para conferir** ({len(sem_conf)}): {', '.join(sem_conf) or 'nenhuma'}.",
            f"- **Edições com menos jogos que o esperado:** {', '.join(incompletas) or 'nenhuma'}.",
            f"- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): "
            f"{', '.join(a_mais) or 'nenhuma'}.", ""]

    # ---- 4. cobertura por década
    por_dec = defaultdict(list)
    for p in part:
        por_dec[decada(ano_de[p["temporada"]])].append(p)
    gols_dec, golsaut_dec, cart_dec = Counter(), Counter(), Counter()
    for p in com_placar:
        gols_dec[decada(ano_de[p["temporada"]])] += num(p["gols_mandante"]) + num(p["gols_visitante"])
    for g in gols:
        golsaut_dec[decada(ano_de[temporada_de[g["partida_id"]]])] += 1
    for c in cart:
        cart_dec[decada(ano_de[temporada_de[c["partida_id"]]])] += 1
    ed_dec = Counter(decada(e["ano_inicio"]) for e in ed)
    out += ["## 4. Cobertura de cada campo, por década", "",
            "Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início "
            "da edição.", "",
            "| Década | Edições | Jogos | " + " | ".join(r for _, r in CAMPOS_COBERTURA) + " | gols c/ autor | cartões/jogo |",
            "|" + "---|" * (len(CAMPOS_COBERTURA) + 5)]
    for d in sorted(ed_dec):
        ps = por_dec.get(d, [])
        cel = [pct(sum(1 for p in ps if p[c]), len(ps)) for c, _ in CAMPOS_COBERTURA]
        out.append(f"| {d} | {ed_dec[d]} | {len(ps)} | " + " | ".join(cel) + f" | {pct(golsaut_dec[d], gols_dec[d])} | "
                   + (f"{cart_dec[d] / len(ps):.1f}" if ps else "—") + " |")
    out += ["", "Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em "
            "lote tem.", ""]

    # ---- 5. formato
    out += ["## 5. Formato do campeonato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v} clubes" for v, a, b in faixas(ed, lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["pontos_vitoria"])]
    out += ["", "**Nome oficial:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: re.sub(r"\d{4}(/\d{2,4})?", "<ano>", e["nome_oficial"]))]
    out += ["", "**Formato** (fases na ordem, do edicoes.csv):", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["formato"])]
    por_t = defaultdict(list)
    for f in fases:
        por_t[f["temporada"]].append(f)
    out += ["", "**Fases e grupos de cada edição com mais de uma fase:**", ""]
    out += [f"- {t}: " + "; ".join(f"{f['fase']} ({f['tipo']}" + (f", {f['num_grupos']} grupos" if f["num_grupos"] else "")
                                   + (f", {f['formato_serie']}" if f["tipo"] == "mata_mata" else "") + ")" for f in fs)
            for t, fs in por_t.items() if len(fs) > 1] or ["- nenhuma"]
    out += ["", "**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos "
            "os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` "
            "do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.", ""]
    fonte_clf = Counter(re.sub(r"\(.*", "", c["fonte"]).strip() for c in clf if c["posicao"] == "1")
    out += [f"- {f}: {n} edições" for f, n in fonte_clf.most_common()]
    obs = [(e["temporada"], e["observacao"]) for e in ed if e["observacao"]]
    out += ["", "**Observações das edições:**", ""]
    out += [f"- {t}: {o}" for t, o in obs] or ["- nenhuma"]
    out.append("")

    # ---- 6. campeões, rebaixados e ajustes
    camp = Counter(e["campeao"] for e in ed if e["campeao"])
    sem_campeao = [e["temporada"] for e in ed if not e["campeao"]]
    reb = [(c["temporada"], c["clube"]) for c in clf if c["situacao"] == "rebaixado"]
    ajuste = [(c["temporada"], c["clube"], c["ajuste_pontos"]) for c in clf if c["ajuste_pontos"] not in ("", "0")]
    out += ["## 6. Campeões, rebaixados e ajustes de pontos", "", "**Títulos:**", ""]
    out += [f"- {c}: {n}" for c, n in camp.most_common()]
    if sem_campeao:
        out += [f"- Sem campeão: {', '.join(sem_campeao)}"]
    out += ["", "**Campeão e vice de cada edição:**", "", "| Edição | Campeão | Vice |", "|---|---|---|"]
    out += [f"| {e['temporada']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |" for e in ed]
    rb = Counter(c for _, c in reb)
    out += ["", f"**Rebaixados marcados na classificação:** {len(reb)} em {len({t for t, _ in reb})} edições (só onde a "
            "tabela publicada marca a queda)" + (("; quem mais caiu: " + ", ".join(f"{c} ({n})" for c, n in rb.most_common(5)))
                                                if rb else "") + ".", "",
            "**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de "
            "pênaltis):", ""]
    out += [f"- {t}: {c} {'+' if not a.startswith('-') else ''}{a}" for t, c, a in ajuste] or ["- nenhum"]
    out.append("")

    # ---- 7. correções e decisões
    exp = modulo(slug, "explicacoes")
    out += ["## 7. Correções e decisões (com o motivo)", "",
            f"Registradas em `coleta/{slug}/explicacoes.py`; cada uma também aparece no relatório, na edição.", ""]
    for nome, rotulo in DICIONARIOS.items():
        v = getattr(exp, nome, None)
        if not v:
            continue
        out += [f"### {rotulo} (`{nome}`, {sum(len(x) if isinstance(x, list) else 1 for x in v.values())})", ""]
        for k, x in v.items():
            if isinstance(x, list):
                for i in x:
                    out.append(f"- **{texto_chave(k)}:** " + (f"{i['mandante']} {i['gm']}-{i['gv']} {i['visitante']} "
                                                              f"({i.get('fase', '')}, {i.get('fonte_id', '')}) {i.get('obs', '')}"
                                                              if isinstance(i, dict) else str(i)))
            else:
                out.append(f"- **{texto_chave(k)}:** {texto_correcao(x)}")
        out.append("")
    clu = docstring(slug, f"clubes_{PAIS[slug]}")
    out += ["### Identidade dos clubes", "", f"Regras em `coleta/{slug}/clubes_{PAIS[slug]}.py` (docstring abaixo; os nomes de "
            "cada fonte estão na coluna `nomes_fonte` do clubes.csv).", "", "```", clu, "```", ""]

    # ---- 8. o que não deu para coletar
    out += ["## 8. O que não deu para coletar", ""]
    for rot in par:
        if rot.startswith(("Edições sem jogos", "Edições com jogos incompletos", "Fora do pacote")):
            out += [f"- **{rot}:** {par[rot]}"]
    sem_aut = [d for d in sorted(ed_dec) if gols_dec[d] and golsaut_dec[d] < 0.5 * gols_dec[d]]
    sem_cart = [d for d in sorted(ed_dec) if por_dec.get(d) and cart_dec[d] == 0]
    out += [f"- **Edições sem jogos** ({len(sem_jogos)}): {', '.join(sem_jogos) or 'nenhuma'}.",
            f"- **Décadas com menos da metade dos gols com autor:** {', '.join(sem_aut) or 'nenhuma'}.",
            f"- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): {', '.join(sem_cart) or 'nenhuma'}.",
            "- Árbitro e estatísticas de jogo: nenhuma fonte em lote.", ""]

    # ---- 9. pendências
    ach = achados_abertos(slug)
    out += ["## 9. Pendências e próximos passos", ""]
    out += [f"- {p}" for p in PENDENCIAS.get(slug, [])] or ["- nenhuma"]
    if ach:
        out += ["", f"**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/{slug}.md`):", ""]
        out += [f"- {x['id']} ({x['gravidade']}) {x['item']} — {x['edicao']}: {x['o_que_a_fonte_diz'][:220]}" for x in ach]
    out.append("")

    # ---- 10. arquivos e comandos
    arquivos = sorted(p.name for p in (RAIZ / "coleta" / slug).glob("*.py"))
    baixar = [a for a in arquivos if a.startswith("baixar")]
    out += ["## 10. Arquivos e comandos", "", f"Código em `coleta/{slug}/`:", "", "| Arquivo | O que faz |", "|---|---|"]
    for a in arquivos:
        d = docstring(slug, a[:-3]).split("\n")[0]
        out.append(f"| `{a}` | {d} |")
    out += ["", f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); "
            "cache da ESPN em `data/cache/espn-sulamerica/`" + (f", do ogol em `data/cache/ogol-{slug}/`" if (RAIZ / "data" / "cache" / f"ogol-{slug}").exists() else "") + ".",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            "- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):", "", "```"]
    out += [f"python coleta/{slug}/{a}" for a in baixar]
    out += [f"python coleta/{slug}/importar.py", f"python coleta/{slug}/conferir.py [-v temporada]   # divergências",
            f"python coleta/comum-sulamerica/testar_carga.py {slug} <scratchpad>", "python coleta/comum-sulamerica/documentar.py",
            "```", ""]
    resumo = {"slug": slug, "nome": comp["nome"], "edicoes": len(ed), "de": ed[0]["temporada"], "ate": ed[-1]["temporada"],
              "sem_jogos": len(sem_jogos), "jogos": len(part), "gols_autor": len(gols), "cartoes": len(cart),
              "clubes": len(clubes), "ok": len(ok), "div": len(div), "pendencias": len(PENDENCIAS.get(slug, [])),
              "achados": len(ach), "banco": slug in no_banco, "commit": commits.get(slug, "")}
    return "\n".join(out) + "\n", resumo


def main() -> None:
    import sqlite3
    import subprocess
    sys.stdout.reconfigure(encoding="utf-8")
    SAIDA.mkdir(exist_ok=True)
    con = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    no_banco = {r[0] for r in con.execute("select slug from competicao")}
    commits = {}
    for slug in LIGAS:
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--", f"data/coleta/{slug}/pacote"], cwd=RAIZ,
                           capture_output=True, text=True)
        commits[slug] = r.stdout.strip()
    resumos = []
    for slug in LIGAS:
        txt, r = ficha(slug, no_banco, commits)
        (SAIDA / f"{slug}.md").write_text(txt, encoding="utf-8")
        resumos.append(r)
        print(f"{slug}: {r['edicoes']} edições, {r['jogos']} jogos", flush=True)
    idx = ["# Coleta América do Sul — documentação", "",
           "Gerado por `python coleta/comum-sulamerica/documentar.py`. Uma ficha por competição, com tudo o que o pacote "
           "tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, "
           "o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o "
           "que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-sulamerica/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-sulamerica.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-sulamerica`).", "",
           "| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | "
           "Commit | Achados abertos | Ficha |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in resumos:
        idx.append(f"| {r['nome']} | {r['edicoes']} ({r['de']}–{r['ate']}) | {r['sem_jogos']} | {r['jogos']} | {r['gols_autor']} | "
                   f"{r['cartoes']} | {r['clubes']} | {r['ok']} / {r['div']} | {'sim' if r['banco'] else 'não'} | "
                   f"{r['commit'] or '—'} | {r['achados']} | [{r['slug']}]({r['slug']}.md) |")
    idx += ["", "## Pendências de todas as competições", ""]
    for slug in LIGAS:
        for p in PENDENCIAS.get(slug, []):
            idx.append(f"- **{slug}:** {p}")
    idx += ["", "## Próximas competições", "",
            "- 2ªs divisões, na ordem do guia geral, só quando o Guilherme pedir. Como fazer: "
            "`COMECE-AQUI.md`, seção 4.", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
