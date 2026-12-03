# Fontes avaliadas — grupo AFA (egy-1, mar-1, alg-1, tun-1), 03/12/2026

### Wikipédia em francês — artigos de temporada
- endereço: https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_1974-1975 (também "Championnat du Maroc / de Tunisie / d'Égypte de football AAAA-AAAA")
- cobre: tabela final ({{Foot classement}}) de 67 temporadas do Egito, 80 do Marrocos, 60 da Argélia e 79 da Tunísia; tabela de confrontos completa ({{Foot résultat}}, placar sem data) em 63 temporadas da Argélia (1962/63 a 2025/26), 32 do Marrocos (1941/42, 1946/47, 1956/57 a 1967/68, 1980/81, 1989/90, 1990/91, 1995/96, 2010/11 a 2025/26), 48 da Tunísia (inclui 1955/56, 1956/57, 1962/63, 1981/82 e 1983/84 a 1986/87, que o pacote não tem) e 7 do Egito (2009/10 em diante); tabelas de Marrocos 1970/71, 1973/74 e 1981/82 (o pacote só tem campeão e vice)
- como baixar: em lote, API (action=query&prop=revisions&rvslots=main, 50 títulos por pedido; 6 pedidos para as 4 ligas); wikitexto. Script: revisao/AFA/baixar_temporadas_fr.py; leitores: comparar_tabelas_fr.py e matrizes_fr.py
- amostra: tabelas: egy 35/67 edições idênticas, mar 35/80, alg 8/60 (gols diferentes da RSSSF), tun 52/79; confrontos: alg 14.175/15.235 células, mar 6.157/6.394, tun 1987/88-1995/96 1.635/1.638, egy 1.633/1.701. Achou os erros MAR1-001, MAR1-002, ALG1-002, EGY1-002, EGY1-003 e os 16 jogos de ALG1-003
- serve a: coleta-africa; buscar: jogos das 8 edições da Tunísia sem jogos (TUN1-002), rodadas copiadas da Argélia 1974/75 e 1975/76, tabelas do Marrocos 1970/71, 1973/74, 1981/82; terceira opinião nas tabelas 1964-1999 da Argélia. Cuidado: parte é cópia da RSSSF (Marrocos 1956-1968, Egito) e parte não diz a fonte (D-AFA-03)

### Wikipédia em francês — páginas das ligas (listas)
- endereço: https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football (Palmarès par saison, com vice); https://fr.wikipedia.org/wiki/Bilan_par_ann%C3%A9e_du_championnat_d%27Alg%C3%A9rie_de_football (campeão, vice, 3º, pontos); Championnat de Tunisie / d'Égypte (campeões, artilheiros do Egito)
- cobre: campeão de todas as edições das 4 ligas; vice do Marrocos e da Argélia; artilheiros do Egito
- como baixar: em lote (4 páginas); wikitexto (revisao/AFA/campeoes_fr.py)
- amostra: campeões 100% iguais desde as independências; Marrocos colonial 4 divergências (MAR1-004); vice Argélia 2 divergências (ALG1-001, ALG1-002)
- serve a: coleta-africa; buscar: segunda fonte de campeão e vice (o plano pede duas)

### Transfermarkt — calendário completo da temporada
- endereço: https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2015 (MAR1 = botola-pro-inwi, ALG1 e TUN1 = ligue-professionnelle-1)
- cobre: data, hora, placar e rodada de todos os jogos; Egito desde ~2000/01, Tunísia desde ~2000/01, Argélia desde ~2005/06, Marrocos desde ~2008/09 (antes devolve a temporada atual)
- como baixar: em lote (1 página por temporada, ~800 KB, HTML); revisao/AFA/transfermarkt.py
- amostra: egy 1.298/1.311 placares; mar 781/784 placares e 731 datas; alg ~1.027/1.030 placares (sem o MC Alger, que o script não ligou); tun 1.087/1.101 placares. Achou o defeito do ano (EGY1-001, TUN1-001)
- serve a: coleta-africa; buscar: datas (para refazer o ano) e conferência de placar; a ficha de cada jogo tem autores e cartões

### Wikipédia em inglês — listas de campeões e artigos de temporada
- endereço: https://en.wikipedia.org/wiki/List_of_Algerian_football_champions ; https://en.wikipedia.org/wiki/2019%E2%80%9320_Algerian_Ligue_Professionnelle_1
- cobre: campeão, vice, 3º e artilheiro; tabelas (Module:Sports table)
- como baixar: já está no cache da coleta (data/coleta/<slug>/wikipedia/)
- amostra: a coleta usa, mas não conferiu o vice contra ela: Argélia 1999/00 e 2019/20, Marrocos 1973/74 divergem do pacote
- serve a: coleta-africa; buscar: vice (já baixado; basta comparar)

### RSSSF (páginas da Tunísia 1984 e 1985)
- endereço: https://www.rsssf.org/tablest/tun85.html
- cobre: nada (404)
- como baixar: —
- amostra: 0 de 2
- serve a: —; a fr cita essa página, mas os jogos vêm de kawarji.com

### kawarji.com (base tunisiana)
- endereço: https://www.kawarji.com/confrontations/ligue1
- cobre: confrontos da Ligue 1 tunisiana (citada pela fr como fonte das tabelas de confrontos)
- como baixar: responde (120 KB), mas o conteúdo vem por JavaScript; não testado a fundo
- amostra: 0 (só a página inicial)
- serve a: coleta-africa; buscar: fonte primária dos jogos 1955-1987 da Tunísia

### Sites oficiais e kooora
- endereço: https://www.frmf.ma/ (403), https://lfp.dz/ (sem resposta), https://www.kooora.com/ (sem resposta), https://www.ftf.org.tn/ (responde: site de notícias)
- cobre: nada útil por curl em 03/12/2026
- como baixar: —
- amostra: —
- serve a: —
