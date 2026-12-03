# Fontes avaliadas — grupo OCE (Oceania), 03/12/2026

### Wikipédia em francês (palmarès dos campeonatos)
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_Nouvelle-Z%C3%A9lande_de_football (idem "Championnat de Polynésie française / de Nouvelle-Calédonie / des Fidji / de Papouasie-Nouvelle-Guinée / des Salomon / du Vanuatu / des îles Cook / des Samoa de football")
- cobre: campeão de todas as edições (NZ também vice e placar da final; NC placar das finais 1997-2005; PNG vices)
- como baixar: em lote (1 página por país); API action=parse&prop=wikitext
- amostra: NZ 55/55 campeões e vices iguais, 29/30 placares de final (2024 a fr erra: 3-2 x 1-2 da RSSSF e da en); Taiti igual fora 1956/57/61 (decididos); NC igual fora 1963/64 (decididos) e 1961 ausente; Fiji 50/50; PNG 18/18; Salomão igual (rótulos de ano trocados); Vanuatu igual fora 2018 (fr: Erakor); Cook igual fora 1993/1997 (fr segue o ogol); Samoa igual até 2023
- serve a: coleta-oceania; buscar: 3ª opinião de campeão; não é independente da RSSSF (cita a RSSSF como fonte)

### Wikipédia em inglês (artigos de temporada)
- endereço: https://en.wikipedia.org/wiki/2014_Papua_New_Guinea_National_Soccer_League ; https://en.wikipedia.org/wiki/2024_Solomon_Islands_S-League ; as da NZ já estão em data/coleta/nzl-1/wikipedia/
- cobre: tabela (Sports table) quase sempre; matriz de resultados nas temporadas recentes; texto com replays, abandonos
- como baixar: jogo a jogo não; uma página por temporada, wikitexto pela API
- amostra: NZ 442 de 449 linhas de tabela iguais às da RSSSF (1970-2020/21; as 7 diferentes são 1992, já explicado, e casamentos de nome); PNG 2014 achou o replay que falta (PNG1-001); Salomão 2024 bate com a RSSSF
- serve a: coleta-oceania; buscar: replays, jogos abandonados, tabelas de 12 jogos x 11

### Wikipédia em espanhol
- endereço: https://es.wikipedia.org/wiki/Liga_Nacional_de_Samoa
- cobre: campeões de Samoa e tabela da temporada atual
- amostra: 2026 dá o Lupe ole Soaga, sem fonte; a RSSSF tem as 18 rodadas (Vaipuna). Não confiável
- serve a: nada

### ogol (calendários que a coleta já baixou: data/coleta/<slug>/ogol/*.json)
- endereço: https://www.ogol.com.br/jogo/... (json em data/coleta/<slug>/ogol/)
- cobre: placar e data, 2004-2026 conforme a liga
- como baixar: já está no disco (em lote por edição); script revisao/OCE/ogol_x_pacote.py
- amostra (placar igual / casados): nzl-1 1371/1391; tah-1 226/236; ncl-1 1085/1112; fij-1 1083/1102; png-1 558/601 (2024 do ogol com 0-0 de enfeite); sol-1 925/1020 (2024 do ogol inflado); van-1 107/107; cok-1 626/648; sam-1 676/677
- serve a: coleta-oceania; buscar: datas que faltam (NZ 2025 Northern League: 102), replays (PNG 2014); NÃO usar para placar de sol-1 2024 e png-1 2024

### ultimatenzsoccer.com
- endereço: https://www.ultimatenzsoccer.com/
- cobre: a capa responde (200), é quase toda de futebol feminino; o caminho das ligas nacionais antigas que testei deu 404
- como baixar: não testado a fundo
- amostra: nenhuma
- serve a: coleta-oceania (talvez datas da NZ 1970-1995); precisa achar o índice

### transfermarkt
- endereço: https://www.transfermarkt.com/national-league/startseite/wettbewerb/NZ1L
- cobre: redireciona para a página geral de competições (sem a liga)
- amostra: nenhuma; descartado para a Oceania

### oceaniafootball.com
- endereço: https://www.oceaniafootball.com/
- cobre: responde (200); notícias da OFC; não testei temporadas
- serve a: talvez campeões recentes; baixa prioridade
