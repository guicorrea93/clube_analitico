"""Grava SCRATCH/achados_RC4.csv: as regressões achadas pela RC4 (RC4-001...) mais os achados novos dos subgrupos
(SCRATCH/RC4/novos_G*.csv), renumerados. Uso: python -I revisao/RC4/gravar_achados.py <SCRATCH>"""
import csv, glob, sys

S = sys.argv[1]
H = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
R = [
    ("RC4-001", "bra-copa-do-brasil", "C datas (regressão do QC-006)", "2001",
     "América-MG x Goiânia; Botafogo x Sergipe; Gama x Palmas; Grêmio x Villa Nova-MG; Juventude x Comercial-MS; Mixto x URT; Paraná x Ceará; Ponte Preta x Castanhal; Rio Branco-AC x Guajará; São Raimundo x Rio Negro-RR",
     "Os 10 jogos de volta da Primeira fase de 2001 passaram de 21/03/2001 para 14/03/2001, a mesma data do jogo de ida (ex.: Goiânia 1x1 América-MG e América-MG 0x1 Goiânia, os dois em 14/03/2001). Volta o 'ida e volta na mesma data' que o TL-004/SC-020 tinham tirado: 20 jogos de clube com 2 jogos no mesmo dia (0 em 22/11). Pacote e banco (o site não publica datas de jogo).",
     "A lista do QC-006 (revisao/QC/saida_datas_ogol_bola.txt, linhas 84-93) casou o jogo de volta com a data da ida; a Bola n@ Área põe as idas em 'Jogos de Ida 14/03/2001' e repete 14/03 no bloco 'Jogos de Volta' (erro da página); a RSSSF Brasil (base da coleta) dá 21/03 para as voltas. Um clube não joga ida e volta no mesmo dia | SUGESTÃO: tirar as 10 linhas de 2001 (data_pacote 2001-03-21, data_certa 2001-03-14) do data/coleta/bra-copa-do-brasil/datas_corrigidas.csv e voltar à data da RSSSF (21/03/2001); no gerador, recusar troca de data que caia no mesmo dia do outro jogo do confronto; fonte: https://rsssfbrasil.com/tablesae/cbr2001.htm ; mexer em: data/coleta/bra-copa-do-brasil/datas_corrigidas.csv e coleta/comum/datas_corrigidas.py",
     "https://www.bolanaarea.com/copa_do_brasil_2001_tabela.htm ; https://rsssfbrasil.com/tablesae/cbr2001.htm", "media", "coleta-brasil", "aberto"),
    ("RC4-002", "col-1", "C jogos (regressão do CO-005)", "1984; 1988", "",
     "Sumiram 118 jogos desde o commit b8d739d (23/11): 1988 perdeu a fase Finalización inteira (76 jogos; hoje só Apertura 90 e Octogonal final 56; site 146 jogos, eram 222) e 1984 perdeu o grupo A da Copa de la Paz (42 de 140 jogos; site 336, eram 378). A ficha da coleta ainda diz '1988: Finalización com 12 jogos por clube (de 28)'. Pacote, banco e site.",
     "A Wikipédia es de 1988 e de 1984 tem esses jogos em tabela de confrontos (matriz), e a coleta os tinha até 22/11 (fonte_id wikipedia:es_1988:1038...). A regra nova do CO-005 em wikipedia_jogos.py descarta a matriz quando a página tem pelo menos tantos jogos em lista quanto em matriz; isso só valia para 1964 (matriz repetindo a lista) | SUGESTÃO: descartar a matriz só quando os jogos dela repetem os da lista (mesmos pares e placares), ou só em 1964; reimportar 1984 e 1988 (voltam Copa de la Paz 1984 com 140 jogos e Finalización 1988 com 76); fonte: https://es.wikipedia.org/wiki/Campeonato_colombiano_1988 e https://es.wikipedia.org/wiki/Campeonato_colombiano_1984 ; mexer em: coleta/col-1/wikipedia_jogos.py (regra do CO-005)",
     "https://es.wikipedia.org/wiki/Campeonato_colombiano_1988", "media", "coleta-sulamerica", "aberto"),
    ("RC4-003", "col-1", "C datas (regressão do CO-020)", "1975; 1979 (e 1956, 1964)", "",
     "Datas herdadas de outra rodada: 1979 Apertura, rodadas 8 a 13 (42 jogos) todas em 27/05/1979, com 14 clubes jogando 6 vezes no mesmo dia; 1975 Apertura rodadas 1 e 13 em 04/05/1975 e Finalización rodadas 15 e 16 em 05/10/1975. Até 22/11 esses jogos estavam sem data. Também 1956 (rodadas 18 e 26; 23 e 24) e 1964 (19 e 20). Pacote e banco (o site não publica datas de jogo).",
     "Na Wikipédia es cada 'Fecha N' tem a sua data (ou nenhuma); a data de uma rodada não vale para as seguintes. Lista: python -I revisao/RC4/rodadas_mesma_data.py col-1 | SUGESTÃO: usar a data do título só na própria rodada; rodada sem data no título fica sem data; reimportar 1956, 1964, 1975 e 1979; fonte: https://es.wikipedia.org/wiki/Campeonato_colombiano_1979 ; mexer em: coleta/col-1/wikipedia_jogos.py (data do título 'Fecha N', CO-020)",
     "https://es.wikipedia.org/wiki/Campeonato_colombiano_1979", "media", "coleta-sulamerica", "aberto"),
    ("RC4-004", "ita-1", "A vice (eras antigas, IT-017)", "1901; 1902; 1921/22 (CCI); 1923/24", "Juventus; FC Torinese; Ancona; Alba Roma",
     "Vices das edições novas de 1898-1929: 1901 Juventus, 1902 FC Torinese, 1921/22 CCI Ancona e 1923/24 Alba Roma. O código pega o 2º da lista de clubes da edição (clubes_ed[1]), não o finalista. Pacote, banco e site.",
     "Albo d'oro da it.wikipedia (coluna '2º posto'): 1901 Genoa (final Milan 3-0 Genoa), 1902 Milan (final Genoa 2-0 Milan), 1921/22 CCI Fortitudo (finale Pro Vercelli x Fortitudo), 1923/24 Savoia (finalissima Genoa x Savoia). As outras 25 edições batem | SUGESTÃO: vice = 2º posto do albo d'oro (1901 Genoa, 1902 Milan, 1921/22 CCI Fortitudo, 1923/24 Savoia); fonte: https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_italiano_di_calcio ; mexer em: coleta/ita-1/antigo.py, montar() (vice = clubes_ed[1])",
     "https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_italiano_di_calcio", "alta", "coleta-europa", "aberto"),
    ("RC4-005", "ita-1", "C mando (eras antigas, IT-017)", "1900-1928/29 (22 edições)", "",
     "No returno o mando está trocado: o mesmo par aparece duas vezes com o mesmo mandante na mesma fase e grupo em 2.401 casos (ex.: 1914/15 Acqui 0x16 Genoa e Acqui 0x12 Genoa; 1922/23 Inter de Milão 1x1 Casale em 08/10/1922 e Inter de Milão 0x1 Casale em 04/02/1923). Os gols de cada clube estão certos (a tabela fecha), mas o jogo de volta tem o mandante errado (casa/fora, mandos e sequências). Lista: python -I revisao/RC4/ita_pares.py. Pacote, banco e site.",
     "it.wikipedia, 'Calendario': '| 4 ott. || 0-16 ||Acqui-Genoa|| 0-12 || 8 nov.' = ida Acqui 0-16 Genoa; volta em Gênova, Genoa 12-0 Acqui (o placar da volta vem na ordem do rótulo); 1922/23: '8 ott.||1-1 ||Inter-Casale||0-1|| 4 feb.' = volta Casale 1-0 Inter | SUGESTÃO: no jogo de volta (lado 'volta' do calendario()), trocar mandante e visitante e os gols; fonte: https://it.wikipedia.org/wiki/Prima_Categoria_1914-1915 e https://it.wikipedia.org/wiki/Prima_Divisione_1922-1923 ; mexer em: coleta/ita-1/antigo.py (laço que monta 'jogos' a partir de w.calendario(): inverter par e placar quando x['lado']=='volta') e coleta/ita-1/wiki_antigo.py (calendario)",
     "https://it.wikipedia.org/wiki/Prima_Categoria_1914-1915 (Calendario)", "media", "coleta-europa", "aberto"),
    ("RC4-006", "ita-1", "C jogo repetido (eras antigas)", "1912/13", "Pro Vercelli; Casale; Hellas Verona (1907); Vicenza; Milan; Genoa",
     "6 jogos contados duas vezes, na fase 'Torneio do Norte' (seção) e no 'Torneio do Norte · Grupo final': Pro Vercelli 1x0 Casale (03/11/1912) e 0x0 (26/01/1913); Hellas Verona (1907) 4x1 Vicenza (03/11/1912) e 0x1 (26/01/1913); Milan 4x0 Genoa (19/01/1913) e 1x4 (23/02/1913). A tabela da edição tem também 'Verona' (13º, sem jogo) e 'Hellas Verona (1907)' (14º). Pacote, banco e site.",
     "Na it.wikipedia de 1912/13 os jogos das seções regionais e os do girone finale são jogos diferentes; o mesmo jogo (data, clubes e placar) não pode estar nas duas fases | SUGESTÃO: tirar do 'Grupo final' os 6 jogos que são da seção (ou ler o calendário certo do girone finale); conferir se 'Verona' e 'Hellas Verona (1907)' são o mesmo clube em 1912/13; fonte: https://it.wikipedia.org/wiki/Prima_Categoria_1912-1913 ; mexer em: coleta/ita-1/antigo.py (edicao(): seções x grupo final)",
     "https://it.wikipedia.org/wiki/Prima_Categoria_1912-1913", "media", "coleta-europa", "aberto"),
    ("RC4-007", "ita-1", "C datas (eras antigas)", "1906-1924/25 (14 edições)", "",
     "713 jogos das edições de 1898-1929 estão sem data (1914/15: 221; 1921/22 CCI: 163; 1911/12: 102; 1909/10: 72; 1923/24: 54; 1924/25: 44...), embora o calendário da it.wikipedia traga a data da rodada (ex.: 1914/15 '4 ott.' e '8 nov.' na linha Acqui-Genoa). Pacote e banco (o site não publica datas).",
     "it.wikipedia, Prima Categoria 1914-1915, Calendario: data de ida e de volta em cada linha | SUGESTÃO: ler a data das duas pontas da linha também nesse formato de calendário; fonte: https://it.wikipedia.org/wiki/Prima_Categoria_1914-1915 ; mexer em: coleta/ita-1/wiki_antigo.py (calendario(), d_ida/d_volta)",
     "https://it.wikipedia.org/wiki/Prima_Categoria_1914-1915", "baixa", "coleta-europa", "aberto"),
    ("RC4-008", "ita-1", "F nomes e ordem de fase (eras antigas)", "1902; 1909; 1912/13; 1913/14; 1919/20 a 1923/24", "",
     "Nomes de fase com italiano: 'Eliminatoria inter-regional lígure-lombarda', 'Eliminatórias piemontesa · Secondo turno regional', 'Eliminatórias pre-campionato · Lazio · Primo turno / Secondo turno', 'Eliminatórias liguri', 'Eliminatoria lombarda'; e 12 edições com fases fora de ordem na tela (ex.: 1923/24 'Liga Norte · Eliminatórias interdivisionali' de ago-set/1923 depois da 'Liga Norte').",
     "Regra da casa: fases em português e na ordem da competição | SUGESTÃO: traduzir 'Primo/Secondo turno' (1º/2º turno), 'pre-campionato' (pré-campeonato), 'liguri' (lígures), 'interdivisionali' (interdivisionais), 'Eliminatoria' (Eliminatória) e ordenar as fases pela data de início; fonte: varredura (python -I revisao/RC4/varredura.py); mexer em: coleta/ita-1/antigo.py (nome_fase() e a ordem de fases_unicas)",
     "revisao/RC4/varredura.py", "baixa", "coleta-europa", "aberto"),
    ("RC4-009", "bra-sp-1", "F ordem das fases (regressão do SP-007)", "1924; 1966; 1978; 1980; 1990; 1998; 2002", "",
     "Desde as correções do SP-007, 'Repescagem', 'Torneio de rebaixamento' e 'Desempate' têm ordem 1 no fases.csv e aparecem ANTES da fase principal na tela (1998: Torneio de rebaixamento, Primeira fase, Segunda fase...; 2002: Repescagem, Fase única; 1924: Desempate, 1º Turno, 2º Turno; 1990: Repescagem, 1º Turno...). Pacote, banco e site.",
     "O ORDEM do importar.py dá nível 0 a essas fases (certo para o pódio), e o pacote.py ordena as fases por esse nível | SUGESTÃO: ordenar as fases pela data de início (ou pôr as de nível 0 depois das do mesmo período), sem mudar o nível usado no pódio; fonte: varredura (fase fora de ordem: 4 em 22/11, 12 hoje); mexer em: coleta/bra-sp-1/pacote.py (sorted(por_fase, key=ORDEM...))",
     "revisao/RC4/varredura.py", "baixa", "coleta-brasil", "aberto"),
    ("RC4-010", "per-1", "F nome de fase (regressão do PE-011)", "1987; 1988", "",
     "A liguilla final do Regional virou a fase 'Final do Regional', com 17 jogos e 6 clubes (1987) e 15 jogos (1988): na tela, nome de final de mata-mata para uma fase de pontos (varredura: 'Final com jogos demais').",
     "RSSSF peru87/peru88: 'Regional Final' é um grupo de pontos corridos | SUGESTÃO: chamar 'Fase final do Regional' (ou 'Liguilla do Regional'); fonte: https://www.rsssf.org/tablesp/peru87.html ; mexer em: coleta/per-1/edicoes.py (1987 e 1988: 'Final do Regional')",
     "https://www.rsssf.org/tablesp/peru87.html", "baixa", "coleta-sulamerica", "aberto"),
]
n = len(R)
mapa = []
PULAR = {"G1-N01": "RC4-001"}   # já registrado pela RC4 (mesmo achado)
for f in sorted(glob.glob(S + "/RC4/novos_G*.csv")):
    for x in csv.DictReader(open(f, encoding="utf-8")):
        if not x.get("id"): continue
        if x["id"] in PULAR:
            mapa.append((x["id"], PULAR[x["id"]])); continue
        n += 1
        novo = f"RC4-{n:03d}"
        mapa.append((x["id"], novo))
        R.append((novo,) + tuple(x[k] for k in H[1:]))
with open(S + "/achados_RC4.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(H); w.writerows(R)
print(len(R), "achados;", "renumerados:", mapa)
