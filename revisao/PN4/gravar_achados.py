"""PN4: grava SCRATCH/achados_PN4.csv (achados do painel nas 100 competições). Uso: python -I -X utf8 revisao/PN4/gravar_achados.py"""
import csv
from collections import Counter

S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad"
SITE = "https://clubeanalitico.pages.dev/"
L = []


def a(comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit="aberto"):
    L.append([f"PN4-{len(L) + 1:03d}", comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


a("sur-1", "F Por clube/Participações (medalhas)", "1930/31 a 2025/26 (82 edições)", "todos (ex.: Transvaal de Paramaribo)",
  "As medalhas (ouro/prata/bronze) do Por clube (trajetória, selos de pódio, Campanhas) e da História/Participações (quadro e corrida) estão "
  "deslocadas uma edição a partir de 1930/31. Transvaal: o cartão diz 17 títulos, mas há 16 selos de ouro e um ponto de ouro no 6º lugar em "
  "1936; os selos marcam anos em que o clube não foi campeão.",
  "Causa: a edição 1929 (sem classificação no banco; torneio sem título) não entra em ED, porque campeoes() monta as edições a partir da "
  "classificação; ED tem 86 itens e EDS/EDP 87, e medalha(i, c) usa ED[i] pelo índice de EDS. | SUGESTÃO: montar ED com uma linha por "
  "edição de dim_edicao_nacional (mesma ordem temporada_id, edicao_nacional_id), mesmo sem classificação (campeao null), e parar o gerador "
  "quando len(ED) != len(EDP); fonte: painel/dados/sur-1.js (ED x EDS) e a tela; mexer em: gerar_dashboard_v2.py campeoes() (e uma "
  "conferência em main)",
  SITE + "?c=sur-1#clube/resumo/transvaal-de-paramaribo", "alta", "banco-painel")
a("uae-1;ecu-2", "F Por campeonato/Resumo (pódio) e Classificação", "uae-1 1982/83, 1985/86, 1989/90; ecu-2 1988",
  "Al-Wasl, Al-Nasr de Dubai, Al-Shabab de Dubai; Delfín",
  "O Por campeonato mostra no pódio, em ouro e '1º', o 1º da tabela (Sharjah em 1982/83 e 1985/86, Al-Wasl em 1989/90, 9 de Octubre no "
  "ecu-2 1988) e pinta 1º-3º na classificação; a História mostra o campeão oficial (Al-Wasl, Al-Nasr, Al-Shabab, Delfín). Em 1985/86 o "
  "pódio ainda traz '0V·0E·0D' e o cartão 'Pontos por vitória: null'.",
  "O campeão oficial (e.of) não está na tabela, e o JS só troca o pódio quando ele está (ofi = e.of ? tp.find(...)). | SUGESTÃO: quando "
  "e.of existe e não está na tabela: pódio com o campeão oficial (escudo, nome, 'campeão oficial') e o vice oficial (campo novo ofv), sem "
  "cores de pódio na tabela, e nota automática 'A tabela é parcial (ou de uma fase); o título foi decidido fora dela'; fonte: "
  "docs/revisao/avisos-do-painel.md seção 2 (Ásia e Agente 4) e as telas; mexer em: painel/index.html mostrar() (ofi, med, cp-podio) e "
  "gerar_dashboard_v2.py edicoes_detalhe() (campo ofv)",
  SITE + "?c=uae-1#campeonato/resumo/1985/86 ; " + SITE + "?c=ecu-2#campeonato/resumo/1988", "alta", "banco-painel")
a("varias (56 competições)", "F Por clube/Resumo (tela quebrada)", "—",
  "803 clubes (usa-1 101, gha-1 76, bra-sp-2 72, nor-1 47, uru-1 35, gua-1 29, crc-1 27, per-1 27, rsa-1 27, irn-1 24...)",
  "Erro de JavaScript 'Cannot read properties of undefined (reading 1)' e tela vazia (só os títulos Trajetória e Destaques) no Por clube de "
  "todo clube que tem participação e nenhum jogo no banco. Entre eles o Fall River Marksmen (usa-1, o clube com mais títulos) e o "
  "Independencia (uru-1).",
  "cabecalho() lê VITc[c] (só existe para quem tem jogo) e usa x[1]. | SUGESTÃO: x = VITc[c] || [c, 0, 0, 0, 0, 0, 0]; nos cartões "
  "Jogos/Aproveitamento/Gols, '—' quando x[1] = 0; em resumo(), proteger js vazio e campanhas sem jogos; lista dos clubes na seção 1 do "
  "relatório; mexer em: painel/index.html (aba Por clube: cabecalho(), resumo())",
  SITE + "?c=usa-1#clube/resumo/fall-river-marksmen ; " + SITE + "?c=uru-1#clube/resumo/independencia", "media", "banco-painel")
a("bra-serie-a;bra-serie-b;arg-1;arg-2;col-1", "F Por campeonato/Participantes (subiu e caiu)",
  "bra-serie-a 2025, bra-serie-b 2025, arg-2 2025, arg-1 2019/20 e 2021, col-1 1996/97 e 1998", "todos da tabela",
  "'No ano seguinte' (ou 'Chegou') com '—' para a tabela inteira ('não jogou nenhuma série do banco em 2026'), e somem os cartões 'Caíram "
  "para a Série B' e 'Subiram'. Ex.: a Série A 2025 não mostra Ceará, Fortaleza, Juventude e Sport rebaixados; a arg-1 2019/20 dá '—' aos "
  "24 clubes.",
  "movimentos() usa como 'ano seguinte' o próximo ano de QUALQUER divisão do sistema: as Séries C e D já têm 2026 e a A e a B não; a arg-1 "
  "não tem 2020 e a arg-2 tem; a col-2 tem 1997 e a col-1 pula de 1996/97 para 1998. | SUGESTÃO: ano seguinte/anterior = a próxima/"
  "anterior edição da PRÓPRIA competição; só dizer 0 ('—') quando todas as divisões do sistema têm aquele ano; se faltar alguma, null (em "
  "branco); fonte: painel/dados/*.js campo mv e a tela; mexer em: gerar_dashboard_v2.py movimentos()",
  SITE + "?c=bra-serie-a#campeonato/participantes/2025", "media", "banco-painel")
a("varias (18 competições)", "F Por campeonato/Participantes e Resumo ('nullº', 'NaN', 'null')",
  "120 edições com clube fora da tabela (sur-1 35, cuw-1 14, tri-1 12, sam-1 10, cok-1 8, pan-1 7...); 180 edições sem pontos por vitória "
  "(ncl-1 48, tah-1 48, cok-1 25, ksa-1 19, fij-1 14, uae-1 11, sam-1 10, sol-1 3, jpn-1 2)", "clubes fora da classificação",
  "Aparece 'nullº' (Participantes: posição do clube fora da tabela; Resumo: 'Lanterna nullº e último lugar' com um clube que nem está na "
  "classificação, 'Melhor ataque · nullº colocado'), 'NaN por jogo' (Melhor defesa em tabela só de posições) e 'null' no cartão 'Pontos "
  "por vitória'. Na varredura: 92 telas de 23 competições (37 de Participantes, 37 de Resumo).",
  "participantes() usa x.pos + 'º' sem tratar null; resumo() calcula lanterna e destaques sobre t (com os clubes fora) e divide por J = 0; "
  "o cartão usa e.pv nulo. | SUGESTÃO: participantes(): (x.pos == null ? '—' : x.pos + 'º'); resumo(): lanterna e destaques só sobre tp "
  "com J > 0 e sem linha parcial (r[10]); cartão: e.pv == null -> '—' 'sem pontos na fonte'; fonte: revisao/PN4/telas_saida.csv (colunas "
  "ruins e contexto); mexer em: painel/index.html participantes(), resumo() e os cartões de mostrar()",
  SITE + "?c=sur-1#campeonato/resumo/2025/26 ; " + SITE + "?c=uae-1#campeonato/resumo/1982/83", "media", "banco-painel")
a("par-1;mar-1;ksa-1;cmr-1;gha-1;uae-1;mli-1;irn-1", "F Classificação, Resumo e Por clube (linhas só com J e pontos)",
  "par-1 1906-1930 (140 linhas), mar-1 (67), ksa-1 (50), cmr-1 1985/86 (47), gha-1 (11), uae-1 1985/86 (9), mli-1 (7), irn-1 (4)",
  "ex.: Olimpia (par-1)",
  "Linhas cuja fonte só tem jogos e pontos aparecem como '0 V · 0 E · 0 D', GP 0, GC 0 (os pontos vêm do ajuste) e entram nos destaques: "
  "o Por clube do Olimpia diz 'Pior campanha 0,0% de aproveitamento · 1911 · 5º · 0 V · 0 E · 0 D'; pódio '0V·0E·0D'; 'Mais vitórias 0'; "
  "Campanhas com 'Aprov. 0,0%'.",
  "O gerador só marca a linha como parcial (r[10]) quando J é nulo; com J preenchido e V/E/D nulos, troca nulo por 0. | SUGESTÃO: marcar "
  "parcial quando V, E ou D são nulos na tabela publicada (mostrar '—') e tirar as linhas parciais dos destaques da edição e do Por clube "
  "(melhor/pior campanha, aproveitamento); fonte: painel/dados/par-1.js (1915: Cerro Porteño 10 J, 0/0/0, ajuste 12); mexer em: "
  "gerar_dashboard_v2.py edicoes_detalhe() (publicada, r[10]) e painel/index.html resumo() e tabela() do Por clube",
  SITE + "?c=par-1#clube/resumo/olimpia", "media", "banco-painel")
a("par-1;cuw-1;uru-1;uru-2;ven-1;bra-go-1", "E escudos (mesmo arquivo para clubes diferentes)", "—",
  "Olimpia (PAR), Hercules (CUW), Independencia (URU), Falcón FC (VEN), Botafogo/BA (GO)",
  "O Olimpia do Paraguai (48 títulos) aparece com o escudo do Olímpia-SP (e a cor azul tirada dele); o Hercules de Curaçao com o do "
  "Hércules de Alicante; o Independencia uruguaio com o do Independência-AC; o Falcón FC venezuelano com o do Falcon FC-SE; o Botafogo/BA "
  "do Goiano com o do Botafogo-BA.",
  "baixar_escudos.arquivo() tira os acentos: 'Olimpia' e 'Olímpia' viram olimpia.png (o mesmo vale para as cores de cores_auto()). | "
  "SUGESTÃO: nome de arquivo único por clube (sufixo do país ou da UF quando colide, ex.: olimpia-par.png) e um aviso no gerador quando "
  "dois clubes do painel caem no mesmo arquivo; lista em revisao/PN4/escudos_colisao.txt; mexer em: baixar_escudos.py arquivo(), "
  "gerar_dashboard_v2.py escudos() e cores_auto()",
  SITE + "?c=par-1#clube/resumo/olimpia", "baixa", "banco-painel")
a("varias", "E escudos novos do ogol (mesmo escudo para clubes que o plano separa)", "—",
  "Sanjoanense (BRA); Polokwane City x Bay United; Royal AM x Bloemfontein Celtic; Legon Cities x Wa All Stars; Green Cross de Santiago x "
  "Deportes Temuco; Benfica de Luanda x Rangol; Universidad x USAC (GUA)",
  "Mesmo escudo para clubes diferentes: a Sanjoanense brasileira (Paulista A2) com o escudo da AD Sanjoanense de Portugal (erro claro); "
  "clubes que compraram a vaga de outro (Polokwane/Bay United, Royal AM/Bloemfontein Celtic, Legon Cities/Wa All Stars) e o Green Cross "
  "de Santiago com o do Deportes Temuco. Na amostra de 160 dos 1.651 escudos novos desde 22/11, 158 certos (os 2 restantes são linhagem).",
  "ogol_auto.json liga dois nomes ao mesmo id de equipe do ogol (o ogol junta a linhagem); o plano de coleta (2.2, Identidade) diz que "
  "compra de vaga e refundação geram outro clube. | SUGESTÃO: tirar do ogol_auto.json (ou sobrepor em PAGINAS) a Sanjoanense (BRA) e "
  "decidir os casos de linhagem (decisão PN4-D5); lista completa (30 pares) em revisao/PN4/escudos_colisao.txt; mexer em: "
  "data/escudos/ogol_auto.json e baixar_escudos.py PAGINAS",
  "data/escudos/ogol_auto.json ; painel/escudos/sanjoanense.webp", "baixa", "banco-painel")
a("arg-1;arg-2;col-1;col-2;ecu-1;ecu-2;uru-1;uru-2;col-copa;arg-copa;ecu-copa;uru-copa", "F textos de subir e cair (divisões estrangeiras)",
  "—", "—",
  "Cartões com 'Subiram da Colombiano 2ª div.', 'Caíram para a Uruguaio 2ª div.', 'Subiram para a Argentino' e, na copa, 'Da Colombiano' e "
  "'Da Colombiano 2ª div.'.",
  "CONF.niveis usa o nome_curto da competição ('Argentino', 'Colombiano 2ª div.'), que só soa bem no Brasil ('Série B'). | SUGESTÃO: fora "
  "do Brasil, niveis = '1ª divisão', '2ª divisão' ('Subiram da 2ª divisão', 'Caíram para a 2ª divisão', 'Da 1ª divisão'); mexer em: "
  "gerar_dashboard_v2.py textos() (conf['niveis'])",
  SITE + "?c=uru-1#campeonato/participantes/2023", "baixa", "banco-painel")
a("gdr-1;tch-1", "F textos da História", "—", "—",
  "'44 edições, de 1948 a hoje' (Alemanha Oriental, extinta em 1991) e '68 edições, de 1925 a hoje' (Tchecoslováquia, até 1993); o mesmo "
  "'a hoje' nas legendas de Jogos e Gols.",
  "textos() escreve sempre 'de {ano0} a hoje'. | SUGESTÃO: quando a competição acabou, 'de 1948 a 1990/91'; mexer em: "
  "gerar_dashboard_v2.py textos() (pt-info, jv-info, gl-info)",
  SITE + "?c=gdr-1#historia/podio", "baixa", "banco-painel")
a("varias (30 competições com duas edições no ano)", "F História/Pódio e Por clube (selos)",
  "426 pares de edições no mesmo ano (mex-1, crc-1, slv-1, hon-1, gua-1, pan-1, hai-1, col-1, par-1, arg-1...)",
  "ex.: América do México 2024; Olimpia 2011 a 2024",
  "Duas edições do mesmo ano ganham o mesmo rótulo: no Pódio da História o América tem '2024' '2024' e o Toluca '2025' '2025'; nos selos do "
  "Por clube o Olimpia tem '2011 2011', '2016 2016', '2018 2018'...; no Haiti, '20/21' duas vezes. Só a dica (mouse) diz qual é qual. A "
  "ordem está certa (PN4-019).",
  "bloco() usa e.t || e.ano e os selos usam EDS[i].ano. | SUGESTÃO: com mais de uma edição no ano, acrescentar a inicial do torneio "
  "('2024 C', '2024 A'; 'O', 'Cl'; 'Ap', 'F') no Pódio e nos selos; mexer em: painel/index.html desenhar() (bloco) e resumo() do Por "
  "clube (pods)",
  SITE + "?c=mex-1#historia/podio ; " + SITE + "?c=par-1#clube/resumo/olimpia", "baixa", "banco-painel")
a("bra-rj-1", "F fases em inglês (aba Jogos)", "1973, 1983, 1991, 1997, 2004, 2009", "—",
  "Nomes de fase em inglês e frases da fonte: 'First Round' (1973), 'Taça Rio de Janeiro winner qualified to the final playoff' (1983), "
  "'Second Place Playoff' (1991), 'Championship Playoff' (1997), 'Vasco da Gama won the 2nd stage' (2004), 'LEAGUE FINALS (if needed)' (2009).",
  "Texto da RSSSF copiado como nome de fase. | SUGESTÃO: 'Primeira fase', 'Final', 'Desempate do vice', 'Desempate do título' etc. (o "
  "revisor do Carioca confirma cada uma); fonte: revisao/PN4/checar_dados_saida.txt; mexer em: coleta/bra-rj-1 (nomes de fase do importador)",
  SITE + "?c=bra-rj-1#campeonato/jogos/2004", "baixa", "coleta-brasil")
a("tur-1", "F fases em inglês (aba Jogos)", "1924, 1927, 1945, 1949, 1951, 1957/58", "—",
  "'First round', 'First round · Resumed matches', 'Qualification play-off · First round / Semifinal / Final / Play-off final', "
  "'Second round'.",
  "Texto da fonte em inglês. | SUGESTÃO: 'Primeira fase', 'Primeira fase · jogos retomados', 'Eliminatória · Primeira fase / Semifinal / "
  "Final', 'Segunda fase'; mexer em: coleta/tur-1 (nomes de fase)",
  SITE + "?c=tur-1#campeonato/jogos", "baixa", "coleta-europa")
a("varias (75 competições)", "C jogos sem placar fora da aba Jogos", "—", "—",
  "2.949 jogos sem placar não aparecem em lugar nenhum do painel: 931 W.O., 502 decididos no tribunal sem gols, 8 W.O. de um lado, 1.041 "
  "não disputados e 467 abandonados. Maiores: arg-1 709, arg-2 356, cod-1 160, mli-1 142, sur-1 115, tan-1 112, uru-1 97, ang-1 90, "
  "nga-1 72, bra-pe-1 72, mex-1 66, bra-mg-1 63, hai-1 60. A observação do jogo (57.901 jogos têm) também não vai para o painel. As "
  "tabelas ficam certas (vêm do pacote), mas a lista de jogos e o Por clube não batem com elas.",
  "gerar_dashboard_v2.py filtra gols_mandante IS NOT NULL. | SUGESTÃO (prioridade média): levar ao painel os decididos (wo, awd, wo_m, "
  "wo_v) com 'W.O.' no lugar do placar e o vencedor destacado, e os não disputados e abandonados numa linha cinza ('não disputado', "
  "'abandonado: não vale'); observação como dica (ícone i) no jogo; cartão Jogos '1.234 disputados + 12 W.O.'; resumo, duelo, goleadas, "
  "mando e totais do clube continuam só com placar; contagem em revisao/PN4/jogos_sem_placar.txt; mexer em: gerar_dashboard_v2.py "
  "edicoes_detalhe() (jogos) e painel/index.html jogos() e Jogos do Por clube",
  "db/futebol.db tabela partida (resultado_especial, observacao)", "media", "banco-painel")
a("varias (60 competições estrangeiras)", "F História/Curiosidades ('Títulos por estado')", "—", "—",
  "O bloco se chama 'Títulos por estado' também nas ligas estrangeiras (províncias, departamentos, regiões, ilhas: 'Ciudad de Buenos "
  "Aires', 'Rarotonga', 'Viti Levu'). Não há '?' em nenhuma das 100 (conferido nos dados). A arg-2 tem 140 títulos e o bloco soma 138 (2 "
  "campeões sem região).",
  "O rótulo é fixo. | SUGESTÃO: fora do Brasil, 'Títulos por região'; fonte: revisao/PN4/titulos_por_estado.txt; mexer em: "
  "gerar_dashboard_v2.py (parteCampeoes, bloco 'Títulos por estado')",
  SITE + "?c=arg-1#historia/curiosidades", "baixa", "banco-painel")
a("chi-1", "E região do clube", "—", "campeão com região 'Metropolitana'",
  "Em 'Títulos por estado' aparecem 'Metropolitana de Santiago' (86) e 'Metropolitana' (1): a mesma região com dois nomes.",
  "clube.regiao diferente entre clubes de Santiago. | SUGESTÃO: 'Metropolitana de Santiago' em todos; fonte: "
  "revisao/PN4/titulos_por_estado.txt; mexer em: coleta/chi-1 (clubes.csv, coluna regiao)",
  SITE + "?c=chi-1#historia/curiosidades", "baixa", "coleta-sulamerica")
a("bra-rs-1", "E nomes de clube", "1927 a 1975 (12 edições); 1935", "SÃO PAULO-RS; Osório(???) - D. Pedrito",
  "Clube com nome quebrado 'SÃO PAULO-RS' (codificação errada), separado do São Paulo-RS e usando o escudo dele, em 12 edições (1927, "
  "1928, 1930-1933, 1935, 1968, 1969, 1971, 1972, 1975); e um clube 'Osório(???) - D. Pedrito' em 1935.",
  "Cadastro duplicado e nome com codificação errada no pacote. | SUGESTÃO: juntar 'SÃO PAULO-RS' ao São Paulo-RS (o revisor do Gaúcho "
  "confirma) e dar nome ao de 1935; mexer em: coleta/bra-rs-1 (nomes de clube; ler a fonte em UTF-8)",
  SITE + "?c=bra-rs-1#historia/participacoes", "media", "coleta-brasil")
a("varias (18 competições)", "F Classificação (clubes com jogos e fora da tabela)", "120 edições (lista no avisos-do-painel.md, seção 2)", "—",
  "Os clubes que jogaram e não estão na classificação aparecem no fim da tabela com '—' em tudo, e o cartão diz 'N sem posição na fonte', "
  "também quando são da repescagem ou da 2ª divisão (cuw-1 S.U.B.T., bel-1 2016/17 a 2018/19, slv-1, gua-1, crc-1, tri-1 1976 FC "
  "Phoenix), o que dá a entender que a fonte esqueceu a posição.",
  "edicoes_detalhe() acrescenta os 'fora' ao fim da tabela. | SUGESTÃO: tirar esses clubes da tabela e mostrar embaixo 'Jogaram nesta "
  "edição, fora da classificação final: A, B, C', com nota automática 'Classificação parcial' quando a fonte só tem parte; repescagem e "
  "promoção continuam sendo da coleta (fase 'Desempate'); ver a seção 4 do relatório; mexer em: gerar_dashboard_v2.py edicoes_detalhe() "
  "(fora) e painel/index.html mostrar()",
  SITE + "?c=cuw-1#campeonato/classificacao/2018/19", "baixa", "banco-painel")
a("varias", "F ordem das edições do mesmo ano (mudança de 02/12)", "mex-1, crc-1, slv-1, hon-1, gua-1, pan-1, hai-1, col-1, par-1, arg-1", "—",
  "Clausura antes do Apertura no México e na América Central; Ouverture antes de Clôture no Haiti; Apertura antes de Finalización na "
  "Colômbia; no seletor, nas setas e na Corrida (que conta por ano).",
  "Ordem certa: no México e na América Central o Clausura (jan-mai) vem antes do Apertura (jul-dez) no mesmo ano; no Haiti, Ouverture e "
  "depois Clôture. Conferido nos dados (426 pares) e nas telas mex-1 2025, crc-1 2025, slv-1 2006/2007, hai-1 2020/21. Só o rótulo "
  "repete (PN4-011).",
  "painel/dados/*.js; telas em SCRATCH/PN4/telas", "baixa", "banco-painel", "nao-e-erro")
a("varias", "F subiu e caiu com a 2ª divisão no banco (mudança de 02/12)",
  "col-1 2019, 2023, 2024; col-2 2023; ecu-1 2019, 2023; uru-1 2019, 2023; uru-2 2019, 2023; arg-2 2010/11, 2018/19, 2022", "—",
  "Subiram e caíram conferem com as fontes nas 14 amostras (ex.: ecu-1 2019 caíram América de Quito e Fuerza Amarilla; uru-1 2023 caíram "
  "Montevideo City Torque, Plaza Colonia e La Luz; arg-2 2010/11 subiram Atlético Rafaela, Unión, San Martín de San Juan e Belgrano).",
  "Wikipédia es (infobox 'Ascendidos/Descendidos'). Os torneios Apertura e Clausura argentinos da mesma temporada dão o mesmo resultado. O "
  "defeito está só nos anos fora de sincronia (PN4-004).",
  "https://es.wikipedia.org/wiki/Serie_A_de_Ecuador_2019 ; https://es.wikipedia.org/wiki/Serie_A_de_Ecuador_2023 ; "
  "https://es.wikipedia.org/wiki/Campeonato_Uruguayo_de_Primera_Divisi%C3%B3n_2019 ; "
  "https://es.wikipedia.org/wiki/Campeonato_Uruguayo_de_Primera_Divisi%C3%B3n_2024", "baixa", "banco-painel", "nao-e-erro")
a("varias", "E países, bandeiras e nomes (mudanças de 02/12)", "—", "—",
  "76 países no banco, todos com nome e confederação (nenhum só com o código); 69 bandeiras olhadas uma a uma, todas certas (Nova "
  "Caledônia com a bandeira kanak, uma das duas oficiais; Tchecoslováquia com a bandeira tcheca, que é a mesma); NOMES_EXIBICAO vazia: "
  "não sobrou nome sem acento ('Gremio', 'Sao Paulo', 'Botafogo-RJ'); nenhum nome de clube repetido entre países no banco; dados do site "
  "iguais aos locais nas 100 competições; nenhum 404 nem imagem quebrada nas 1.621 telas.",
  "db/futebol.db (pais, clube), painel/bandeiras, painel/index.html (COMPS) e dados baixados do site pelo Playwright (sha256).",
  "SCRATCH/PN4/bandeiras.png ; revisao/PN4/telas_site_x_local.json", "baixa", "banco-painel", "nao-e-erro")

with open(S + "/achados_PN4.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(L)
print(len(L), Counter((r[8], r[10]) for r in L))
for r in L:
    print(r[0], r[8], r[9], r[10], r[2][:60])
