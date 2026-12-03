# Fontes avaliadas — grupo CCB (hon-1, crc-1, gua-1, slv-1, pan-1), 03/12/2026

### transfermarkt (gesamtspielplan: todos os jogos da temporada numa página)
- endereço: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/<COD>/saison_id/<ano> — códigos: HO1A (Honduras Apertura), CRPD (Costa Rica Apertura/Invierno), GU1A/GU1C (Guatemala), SL1A/SL1C (El Salvador), PN1A/PN1C (Panamá). saison_id = ano de início (GU1C 2014 = Clausura 2015). Não achei o código do Clausura de Honduras nem da Costa Rica.
- cobre: fase regular (sem mata-mata), data e placar; Honduras de 2013, Costa Rica de 2008, Guatemala de 2004, El Salvador de 2012, Panamá de 2009 (Clausura 2010). Página de jogo tem árbitro, público, autores e cartões.
- como baixar: em lote (uma página por torneio); HTML. Leitor: revisao/CCB/tm_jogos.py; comparação: revisao/CCB/comparar_tm.py.
- amostra: 2.378 jogos casados com o pacote (hon 281, crc 488, gua 799, slv 444, pan 366); placares iguais em 2.370 (8 diferenças: 6 de mando trocado, 1 de pareamento, 1 jogo abandonado que o pacote trata certo); data com ±1 dia (o site mostra a data europeia nos jogos noturnos) e erro de um mês em 10 jogos de El Salvador out/2012.
- serve a: coleta-concacaf; buscar: fase regular de 2010 Apertura (Invierno 2010) da Costa Rica (95 jogos, falta no pacote), fases regulares de 2010/11 e 2011/12 dos outros países se houver, árbitro/público/cartões jogo a jogo, 3ª opinião de placar. Não serve para data exata (±1 dia).

### Wikipédia es — páginas das ligas (Historial / Campeones)
- endereço: https://es.wikipedia.org/wiki/Liga_Nacional_de_F%C3%BAtbol_Profesional_de_Honduras ; .../Primera_Divisi%C3%B3n_de_Costa_Rica ; .../Liga_Nacional_de_F%C3%BAtbol_de_Guatemala ; .../Primera_Divisi%C3%B3n_de_El_Salvador
- cobre: campeão, subcampeão e placar da final de todas as temporadas; Honduras também o descendido de cada ano; Costa Rica o máximo goleador de cada ano; Guatemala o líder da fase regular e da tabela acumulada.
- como baixar: em lote (1 página por país, API action=parse); leitor revisao/CCB/wtabela.py.
- amostra: Honduras 89 de 89 campeões e vices iguais ao pacote; Costa Rica 123/122 de 123; Guatemala 100 campeões, 63 vices (os 37 diferentes são erro do pacote, conferidos nos jogos da final e na RSSSF); El Salvador 109/108 de 110/109.
- serve a: coleta-concacaf; buscar: vices dos torneios com fase final (Guatemala), rebaixados de Honduras, artilheiros da Costa Rica.

### Wikipédia en — List of Salvadoran football champions / Liga Panameña de Fútbol (Results by year)
- endereço: https://en.wikipedia.org/wiki/List_of_Salvadoran_football_champions ; https://en.wikipedia.org/wiki/Liga_Paname%C3%B1a_de_F%C3%BAtbol
- cobre: campeão e vice por torneio; nota com a fonte da retirada do título do Once Deportivo (2020).
- como baixar: em lote; wikitexto.
- amostra: Panamá 66 de 66 (vices da LINFUNA trocados na Wikipédia); El Salvador igual à es.
- serve a: coleta-concacaf; buscar: títulos retirados/cancelados.

### El Gráfico (El Salvador)
- endereço: https://www.elgrafico.com/futbol/FESFUT-ya-no-reconoce-al-Once-Deportivo-como-campeon-y-congela-el-descenso-y-ascenso-20200429-0024.html (citado pela Wikipédia en; não aberto por mim)
- cobre: decisão da FESFUT sobre o Clausura 2020.
- serve a: coleta-concacaf (SLV1-001).

### ESPN (arquivos já baixados pela coleta, data/coleta/<slug>/espn)
- endereço: placar diário da ESPN (hon.1, crc.1, gua.1, slv.1), 2006 em diante.
- cobre: placar, hora, estádio; lances em parte.
- como baixar: já em cache; revisao/CCB/espn_x_pacote.py.
- amostra: 16.016 jogos casados; 134 placares diferentes (0,8%); onde o transfermarkt cobre, a ESPN é que erra (0-0 de enchimento, W.O.); nos mata-matas com data herdada o casamento pega o jogo errado (CRC1-009).
- serve a: coleta-concacaf; não usar para placar; casar só depois de consertar as datas do mata-mata.

### RSSSF — tabelas acumuladas do ano (Aggregate Table / Tabla Anual) nas páginas já baixadas
- endereço: https://www.rsssf.org/tablesc/cos2019.html (idem hond2019, guat2019, elsal2019, panama2019)
- cobre: tabela do ano com "Relegated" — a fonte dos rebaixados que faltam (HON1-003, CRC1-012, GUA1-007, SLV1-006, PAN1-005).
- como baixar: já está no cache da coleta.
- serve a: coleta-concacaf.
