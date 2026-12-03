# Fontes avaliadas — grupo SAA (bol-1, ven-1), 03/12/2026

### Wikipédia es: páginas das temporadas da Bolívia
- **Endereço:** https://es.wikipedia.org/wiki/Liga_de_F%C3%BAtbol_Profesional_Boliviano_1997 ; "Campeonato de Primera División 2003 (Bolivia)" ; "Primera División de Bolivia 2023". A API com `action=parse&prop=wikitext` responde.
- **Cobre:**
  - jogos (Local, Resultado, Visitante, Estadio, Fecha), tabelas, "Goleador" e "subcampeón" da FBF;
  - temporadas: 1977, 1995-2001 (a coleta só usou a es até 1993) e quase todas de 2003 em diante.
- **Como baixar:** em lote, uma página por temporada, em wikitext. O leitor é `revisao/SAA/amostra_es.py`.
- **Amostra:** 217 de 219 placares iguais ao banco (1977, 1997, 1999, 2003, 2010, 2011/12, 2015/16, 2023). Das 2 diferenças, 1 é erro da es (a ESPN confirma o banco). Datas: confirma o defeito de 1995-1998 (12 de 21 diferentes em 1997).
- **Serve a:** coleta-sulamerica. Buscar: as datas de 1995-1998, a segunda opinião de placar e os artilheiros de 1995-2025.

### Wikipédia es: "Primera División de Bolivia" (tabela "Campeonatos por temporada")
- **Endereço:** https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Bolivia#Campeonatos_por_temporada
- **Cobre:** campeão, subcampeão (critério da FBF) e 3º de 1950 a 2025.
- **Como baixar:** em lote, uma página. O leitor é `revisao/SAA/campeoes_es.py`.
- **Amostra:** 93 de 93 campeões iguais; 87 de 93 vices iguais (os 6 diferentes estão em BOL1-005, BOL1-006 e BOL1-010).
- **Serve a:** coleta-sulamerica. Buscar: o vice pelo critério da FBF e o 3º colocado.

### Wikipédia es: "Anexo:Historial de la Primera División de Venezuela"
- **Endereço:** https://es.wikipedia.org/wiki/Anexo:Historial_de_la_Primera_Divisi%C3%B3n_de_Venezuela
- **Cobre:** campeão e vice de 1921 a 2026 (o de 2026 ainda em disputa), ganhadores do Apertura e do Clausura, máximo goleador, número de clubes e títulos por clube.
- **Como baixar:** em lote, uma página. O leitor é `revisao/SAA/campeoes_ven.py`.
- **Amostra:** 106 de 106 campeões iguais; 104 de 105 vices iguais (1966: a es está certa); 15 de 19 artilheiros iguais.
- **Serve a:** coleta-sulamerica. Buscar: os artilheiros de 2008 em diante (a lista da RSSSF acaba em 2007/08) e a contagem de títulos (o Adecuación 2015).

### Wikipédia es: páginas das temporadas da Venezuela
- **Endereço:** https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Venezuela_1961 ; "Torneo Apertura 2013 (Venezuela)" ; "Primera División de Venezuela 2022"
- **Cobre:** jogos de 1957, 1961, 1981 e 1986 (só a fase final), dos torneios Apertura e Clausura de 2010-2026 (páginas "Torneo Apertura/Clausura <ano> (Venezuela)") e de 2022.
- **Não cobre:** 1965, 1975, 1985, 1997-98, 2003-04 e as páginas anuais de 2012-13 e 2016 só têm tabelas.
- **Como baixar:** em lote, uma página por torneio.
- **Amostra:** 140 de 142 placares iguais (1957, 1961, 1981, 1986, 2013/14, 2017, 2022); datas iguais com diferenças de 1 dia.
- **Serve a:** coleta-sulamerica. Buscar: os jogos que faltam (Caroní x Zulia, Clausura 2011; Mineros x Zamora e Carabobo x Aragua, Apertura 2011).

### ESPN (arquivos já baixados pela coleta)
- **Endereço:** `data/coleta/bol-1/espn/bol1_<ano>.json` e `data/coleta/ven-1/espn/` (placar diário da ESPN `bol.1` e `ven.1`).
- **Cobre:** placar, data e hora, estádio, lances e cartões, de 2005 a 2025.
- **Como baixar:** já está no disco. O conferidor é `revisao/SAA/espn_x_banco.py`.
- **Amostra:**
  - bol-1: 4.747 de 4.824 placares iguais (98,4%);
  - ven-1: 5.842 de 5.887 (99,2%). As diferenças da Venezuela são quase todas W.O. (a ESPN dá 0-0).
- **Serve a:** coleta-sulamerica. Buscar: os 63 placares divergentes da Bolívia (`revisao/SAA/espn_diferencas_bol-1.txt`) e refazer o casamento dos torneios com ano errado (BOL1-008).

### Wikipédia en: páginas das temporadas da Bolívia (já no disco da coleta)
- **Endereço:** `data/coleta/bol-1/wikipedia/en_1950.txt` ... `en_1991.txt`
- **Cobre:** só a tabela final; não tem jogos.
- **Amostra:** não serve para conferir placar.
- **Serve a:** nada novo (a coleta já usa).

### transfermarkt
- **Endereço:** https://www.transfermarkt.com/division-profesional/gesamtspielplan/wettbewerb/BO1A/saison_id/2009 (e VZ1L para a Venezuela)
- **Cobre:** só a temporada atual: o `saison_id` foi ignorado e voltou 2026 (Bolívia) e 2023 (Venezuela).
- **Como baixar:** página por temporada, mas o parâmetro da temporada não funcionou do jeito testado.
- **Amostra:** não deu.
- **Serve a:** banco-painel ou coleta-sulamerica, para artilheiros recentes, se achar a URL certa da temporada. Não recomendado por ora.
