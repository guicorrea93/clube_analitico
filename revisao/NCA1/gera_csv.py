"""Revisão NCA1 (24/12/2026): grava os achados da 1ª revisão da nca-1 em <SCRATCH>/RC6/achados_NCA1.csv.
Uso (raiz): python -I revisao/NCA1/gera_csv.py <SCRATCH>"""
import csv, sys

CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
R = 'https://www.rsssf.org/tablesn/'
A = [
    ('B rebaixados', '1998/99; 2006/07; 2007/08; 2013/14', 'Matagalpa FC; Scorpión; América de Managua; San Marcos FC',
     'Sem a marca de rebaixado (pacote, banco e site; a sub-aba Participantes mostra "ficou"/sem "caiu"): 1998/99 Matagalpa FC (10º, 12 pts); '
     '2006/07 Scorpión; 2007/08 América de Managua (o San Marcos, do mesmo playoff, está marcado); 2013/14 San Marcos FC. No ar: sim (as 4).',
     'nica99 l.243: "First six (after 27 rounds) qualify for Hexagonal, bottom team relegated" (o último é o Matagalpa; Bautista e '
     'Masachapa "apparently withdrew", não caíram); nica07 l.397-399: "-.Scorpión (Chinandega) 27 7 2 18 37-84 23 Relegated" e "NB: '
     'Scorpión forcibly relegated to third level"; nica08 l.660-661: "NB: Xilotepelt and Managua FC (on away goals) promoted, America and / '
     'San Marcos relegated" (frase em duas linhas: só o 2º nome foi lido); nica2014 l.679-701: "9.San Marcos ... Relegation Playoff", '
     'Fox Villa 1-0 e 1-0, "NB: Fox Villa promoted, San Marcos relegated" (o bloco do playoff começa com um "NB:" de 6 linhas, e '
     '_perdedor_playoff para nele). Confirma: La Prensa 16/06/2026 diz que o San Marcos voltou "luego de 12 años de ausencia" (2014-2026). '
     'É o defeito comum CUB1-002/LCA1-001 (regra escrita no texto, linha "-." de tabela com números, frase em duas linhas, playoff com nota). '
     '| SUGESTÃO: marcar os 4 como rebaixados; fonte: ' + R + 'nica99.html, nica07.html, nica08.html, nica2014.html; mexer em: '
     'coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano: juntar a nota "NB:" de várias linhas antes de _nomes_rebaixados; '
     '_nomes_rebaixados: linha "-.Clube <números> Relegated"; _perdedor_playoff: pular as linhas "NB:" entre o título e os jogos; '
     '"bottom team relegated" = último da tabela) ou, na falta, coleta/nca-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES)',
     R + 'nica07.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('B rebaixados', '2026 Clausura', 'Real Madriz',
     'Real Madriz 10º sem a marca de rebaixado (pacote, banco e site). No ar: sim.',
     'A página nica2026 da RSSSF não tem tabela anual nem nota de rebaixamento, mas: La Prensa 26/04/2026 ("el Real Madriz descendió una '
     'temporada después de haber regresado a la máxima categoría"; "La UNAN quedó en el penúltimo lugar de la tabla general y peleará la '
     'permanencia"); Wikipédia es, Torneo Apertura 2026 (Nicaragua), "Descendidos a Segunda División: 10.° Real Madriz"; e o Real Madriz não '
     'joga o 2026 Apertura (entrou o San Marcos). | SUGESTÃO: marcar Real Madriz rebaixado em 2026 Clausura; fonte: '
     'https://www.laprensani.com/2026/04/26/deportes/3683390-conoce-al-campeon-goleador-y-los-cuatro-equipos-que-lucharan-por-dos-cupos-a-semifinal ; '
     'mexer em: coleta/nca-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES["2026 Clausura"] = ("Real Madriz", "La Prensa, 26/04/2026"))',
     'https://www.laprensani.com/2026/04/26/deportes/3683390-conoce-al-campeon-goleador-y-los-cuatro-equipos-que-lucharan-por-dos-cupos-a-semifinal',
     'alta', 'coleta-concacaf', 'aberto'),
    ('B classificação', '2006/07', 'Scorpión; Deportivo Bluefields',
     'Scorpión 9º e Deportivo Bluefields 10º (23 pts cada). No ar: sim.',
     'nica07 l.384-399 (Aggregate Table): "9.Deportivo Bluefields ... 23 Relegation Playoff" e, abaixo da linha, "-.Scorpión ... 23 Relegated"; '
     '"due to this, Bluefields (who had otherwise finished last on goal difference) will enter the playoffs" | SUGESTÃO: Bluefields 9º e '
     'Scorpión 10º (com a marca de rebaixado, NCA1-001); fonte: ' + R + 'nica07.html; mexer em: coleta/nca-1/importar.py (linha "-." da '
     'tabela acumulada vai para o fim) ou classificacao_comum.py',
     R + 'nica07.html', 'media', 'coleta-concacaf', 'aberto'),
    ('C jogos', '2026 Apertura', 'San Marcos FC; Matagalpa FC',
     'San Marcos FC 0-3 Matagalpa FC em 24/10/2026, "awd" ("awarded 0-3; originally 0-0"). No ar: não (a edição não está no site).',
     'Wikipédia es, Torneo Apertura 2026 (Nicaragua): matriz "partido_SMA_MAT = 0-0" e tabela (fonte ligaprimera.com, atualizada em '
     '03/12/2026) com San Marcos 5-3-10 18-28 e Matagalpa 3-1-14 9-41, isto é, o 0-0 de campo; a RSSSF (nica2027 l.165) dá o W.O. A ordem '
     'final não muda (San Marcos 7º, Matagalpa 10º). Não achei 3ª fonte (La Prensa e buscas sem resultado). | SUGESTÃO: manter o W.O. da '
     'RSSSF e anotar na observação "a Liga Primera (tabela de 03/12) conta 0-0"; conferir em https://www.ligaprimera.com quando der; mexer em: '
     'coleta/nca-1/explicacoes.py (EXPLICACOES["2026 Apertura"])',
     'https://es.wikipedia.org/wiki/Torneo_Apertura_2026_(Nicaragua)', 'media', 'coleta-concacaf', 'aberto'),
    ('D artilheiros', '2008/09; 2009/10; 2010/11; 2013/14', 'Xilotepelt; Diriangén; Real Estelí',
     'Artilheiros da "contagem dos gols com autor" (fonte única): 2008/09 Emilio Palacios 17, 2009/10 Milton Bustos 16, 2010/11 Herbert '
     'Cabrera 18, 2013/14 Juan Barrera 16 (aparecem como artilheiro oficial na aba Artilharia do site). No ar: sim.',
     'D-75: artilheiro só onde duas fontes se conferem. As páginas nica09, nica2010, nica2011 e nica2014 não têm lista de artilheiros; a '
     'Wikipédia es (Liga Primera de Nicaragua, "Máximo goleador") só tem de 2017 Apertura em diante, e sem 2ª fonte. A nica07 tem "Topscorer: '
     '32 Elmer Mejía (Real Estelí)" (2006/07), sem 2ª fonte. Mesmo caso do CUB1-013. | SUGESTÃO: apagar as 4 linhas; mexer em: '
     'coleta/nca-1/importar.py (bloco da contagem de artilheiros)',
     'https://es.wikipedia.org/wiki/Liga_Primera_de_Nicaragua', 'media', 'coleta-concacaf', 'aberto'),
    ('A edições', '1951; 1956; 1961; 1965; 1977; 1980', 'Aduana; Diriangén; Santa Cecilia; UCA (Nicarágua); Búfalos',
     'Edições de um ano só, como a lista da RSSSF; 1952, 1957, 1962-64 e 1978-79 "not played", sem edição.',
     'Wikipédia es (Liga Primera de Nicaragua, tabela de campeões e Palmarés) e en (Liga Primera, List of champions) dão 1951-52, '
     '1956-57, 1961-62, 1964-65, 1977-78 e 1979-80 para os mesmos campeões; a en "List of Liga Primera seasons" segue a RSSSF. Os campeões '
     'batem. | SUGESTÃO: manter o rótulo da lista (escopo A) e anotar na observação dessas 6 edições "a Wikipédia es/en chama de 1951-52 '
     '(...)"; mexer em: coleta/nca-1/edicoes.py (observação das edições só com o campeão)',
     'https://es.wikipedia.org/wiki/Liga_Primera_de_Nicaragua', 'baixa', 'coleta-concacaf', 'aberto'),
    ('C jogos', '2023 Apertura; 2025 Clausura', 'San Francisco Masachapa; Real Estelí; Matagalpa FC; Club Sport Sébaco; UNAN Managua',
     'Tabela da fase regular calculada dos jogos (= tabela da RSSSF): 2023 Apertura SF Masachapa 6-3-9 18-32, Real Estelí 13-3-2 37-9, '
     'Matagalpa 4-5-9 23-27; 2025 Clausura Sébaco 19-23 e UNAN 20-28.',
     'Wikipédia es (Torneo Apertura 2023 e Torneo Clausura 2025 (Nicaragua), tabelas com fonte ligaprimera.com): 2023 Apertura SF Masachapa '
     '5-3-10 16-35, Real Estelí 13-2-3 37-10, Matagalpa 5-4-9 24-27; 2025 Clausura Sébaco 18-22 e UNAN 19-27 (os 90 jogos de 2025 Clausura '
     'batem com a matriz da mesma página: a tabela da wiki é que não fecha). Sem 3ª fonte. | SUGESTÃO: manter a RSSSF; conferir 2023 Apertura '
     'no ligaprimera.com ou soccerway; mexer em: nada por ora (anotar em coleta/nca-1/explicacoes.py se a 3ª fonte confirmar a RSSSF)',
     'https://es.wikipedia.org/wiki/Torneo_Apertura_2023_(Nicaragua)', 'baixa', 'coleta-concacaf', 'aberto'),
    ('F site', 'todas (2004 Apertura, 2005 Clausura, 2005/06, 2006/07, 2009/10, 2014/15, 2026 Apertura)', '',
     'Site = painel/dados/nca-1.js local = banco = pacote de 16/12 (e3514d61): 94 edições e 4.678 jogos. Falta o pacote atual (81bd364e): '
     'o 2026 Apertura (98 jogos, campeão Real Estelí); os 105 jogos com "data entre ... (a página dá só o intervalo)" (no site ainda com o '
     '1º dia: 2004 Apertura 35, 2005 Clausura 10, 2005/06 35, 2006/07 25); a ordem nova da D-02 (DOM1-002) em 2005/06 (Bluefields 8º -> 6º), '
     '2009/10 (Diriangén 4º -> 3º) e 2014/15 (Juventus 6º -> 5º).',
     'revisao/NCA1/pacote_banco_site.txt (pacote x banco x site, jogos por temporada + data + clubes) | SUGESTÃO: recarregar a nca-1 '
     '(já pedido no recado de 23/12) depois dos consertos dos altos NCA1-001 e NCA1-002; mexer em: carga do banco e gerador do painel',
     'https://clubeanalitico.pages.dev/dados/nca-1.js', 'media', 'banco-painel', 'aberto'),
    ('E clubes', 'várias (1933-1986)', 'Aduana; Alas; Búfalos; Club Atlético de Managua; Colegio C-A; Deportivo Masaya; Ferrocarril de Managua; Flor de Caña; La Nica; La Salle (Nicarágua); Lido; Santa Cecilia; UCA (Nicarágua)',
     'clubes.csv, nomes_fonte: "wikipedia:Aduana:1950-1955" e o mesmo nos 13 clubes que só aparecem na lista de campeões.',
     'A coleta não usou a Wikipédia (só a RSSSF; não há data/coleta/nca-1/wikipedia/); o nome vem da lista da RSSSF (nicachamp.html). '
     '| SUGESTÃO: rótulo "rsssf-lista:" em vez de "wikipedia:"; mexer em: coleta/nca-1/importar.py (so_tabela, l.368: f"wikipedia:{...}")',
     R + 'nicachamp.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('F site', '1997/98', '',
     'O site (EDS, tab) traz gols pró e contra 0 e 0 para os 10 clubes de 1997/98; no pacote os gols são vazios (a tabela publicada não '
     'tem os gols).',
     'nica98 (tabela de 27 rodadas sem os gols); classificacao_final.csv do pacote com gols_pro/gols_contra vazios | SUGESTÃO: mostrar "—" '
     'onde o pacote não tem o número; mexer em: gerador do painel (tabela da edição)',
     'https://clubeanalitico.pages.dev/dados/nca-1.js', 'baixa', 'banco-painel', 'aberto'),
    ('A títulos', 'todas', '',
     '95 campeões e os vices da lista da RSSSF.',
     'Wikipédia es (Liga Primera de Nicaragua: tabela de campeões, Apertura e Clausura e Palmarés): os 95 campeões iguais (com os rótulos do '
     'NCA1-006); vices iguais nas 19 edições de 2017 Apertura a 2026 Apertura e nas finais de 2005/06, 2009/10, 2010/11, 2014/15 e '
     '2015/16; Diriangén 34 e Real Estelí 23 títulos, como no pacote. A es conta o Apertura 2015 do UNAN como título (96 no total), mas não '
     'conta as outras Aperturas de 2005/06 a 2016/17: inconsistência da própria página. Wikipédia en (Liga Primera e List of Liga Primera '
     'seasons): os mesmos campeões. Vices de 2007/08, 2008/09, 2011/12, 2012/13, 2013/14 e 2016/17 (temporadas em que o Real Estelí ganhou os '
     'dois torneios) seguem a lista ou a D-02 (finalistas pelos pontos): certo. | nada a mudar',
     'https://es.wikipedia.org/wiki/Liga_Primera_de_Nicaragua', 'alta', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos', '2026 Apertura', 'Real Estelí; Managua FC; Diriangén; San Marcos FC',
     '98 jogos; campeão Real Estelí, vice Managua FC; final Real Estelí 1-2 Managua (12/12) e Managua 1-2 Real Estelí (19/12, aet, 3-4 pen); '
     'Diriangén 3-0 San Marcos "awd" (17/07, "originally 1-1"); classificação Real Estelí, Managua, Diriangén, UNAN, Walter Ferretti, Sébaco, '
     'San Marcos, ART Jalapa, Rancho Santana, Matagalpa.',
     'Wikipédia es, Torneo Apertura 2026 (Nicaragua): 87 de 90 jogos da fase regular iguais; o W.O. de 17/07 também é 3-0 na wiki; os 8 '
     'jogos do mata-mata iguais (datas, placares e os pênaltis 4-3 do Real Estelí); campeão e vice iguais. Das 3 diferenças, uma é o '
     'NCA1-004 e duas são erro da matriz da wiki (Rancho Santana x ART Jalapa 3-2 / wiki 3-4; ART Jalapa x San Marcos 0-1 em 26/11 / wiki '
     '3-1): a tabela da própria wiki fecha com o pacote. Ordem da fase final (D-02): semifinalistas Diriangén (44) e UNAN (31) pelos pontos, '
     'depois os da repescagem: certo. | nada a mudar',
     'https://es.wikipedia.org/wiki/Torneo_Apertura_2026_(Nicaragua)', 'alta', 'coleta-concacaf', 'nao-e-erro'),
    ('E clubes', '1995/96-2013/14; 2026 Apertura', 'San Marcos FC',
     'O San Marcos que subiu em 2026 é o San Marcos FC de 1995/96 a 2013/14.',
     'La Prensa 16/06/2026: "regresó a la Liga Primera luego de 12 años de ausencia" e "El San Marcos es un equipo con historia en la Primera '
     'División de Nicaragua, pero llevaba 12 años deambulando entre la Liga 2 y la Liga Ascenso"; a última temporada antes foi 2013/14 '
     '(rebaixado no playoff contra o Fox Villa, nica2014). Wikipédia es "FC San Marcos" (fundado em 1982). | nada a mudar (a marca de '
     'rebaixado de 2013/14 é o NCA1-001)',
     'https://www.laprensani.com/2026/06/16/deportes/3716956-san-marcos-fc-acusacion-lavado', 'media', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos', '2018 Apertura a 2026 Clausura', '',
     'Jogos da fase regular e dos mata-matas.',
     'Wikipédia es (páginas Torneo Apertura/Clausura AAAA (Nicaragua), 2018 a 2026): 2025 Clausura, 2025 Apertura e 2026 Clausura com os '
     '270 jogos da matriz iguais (e as tabelas da wiki de 2025 Apertura e 2026 Clausura iguais); 108 das 112 fichas {{Partido}} de 2018 a '
     '2026 com o mesmo jogo e placar no pacote; as 4 que faltam são playoffs de acesso e rebaixamento (2021 Clausura Sébaco x Chinandega; '
     '2022 Clausura Junior x ART Jalapa), que ficam fora da tabela (plano 2.2). Script e saída: revisao/NCA1/wiki_lote.py e .txt. | nada a mudar',
     'https://es.wikipedia.org/wiki/Torneo_Clausura_2026_(Nicaragua)', 'media', 'coleta-concacaf', 'nao-e-erro'),
    ('B rebaixados', '2009/10; 1999/00', 'VCP Chinandega; Chinandega FC',
     'VCP Chinandega sem a marca de rebaixado em 2009/10; o Chinandega de 1999/00 também sem (revogado).',
     'A Wikipédia en (List of Liga Primera seasons) dá "2010 Clausura: relegated Chinandega FC, VCP Chinandega", mas a RSSSF (nica2010 '
     'l.587) diz que o VCP não se inscreveu para 2010/11 ("America were later promoted because of VCP Chinandega\'s failure to register"): '
     'não foi rebaixado em campo. 1999/00: "Chinandega\'s relegation apparently revoked" (nica00 l.235), e jogou 2000/01. | nada a mudar',
     R + 'nica2010.html', 'alta', 'coleta-concacaf', 'nao-e-erro'),
]
saida = sys.argv[1].rstrip('/\\') + '/RC6/achados_NCA1.csv'
with open(saida, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit) in enumerate(A, 1):
        w.writerow([f'NCA1-{i:03d}', 'nca-1', item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit])
print(saida, len(A))
