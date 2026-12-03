# Fontes avaliadas — grupo SAC (7 copas da América do Sul), 03/12/2026

### Wikipédia em espanhol — páginas de edição ("Copa Chile 2014-15", "Copa Argentina 2018-19"...)
- endereço: https://es.wikipedia.org/w/api.php?action=parse&page=Copa_Chile_2012-13&prop=wikitext&format=json
- cobre: 110 páginas de edição das 7 copas (falta a Copa Venezuela antes de 1995 e a Copa Chile 1960 e 1978); jogos do mata-mata (chaves RDn-team/score, tabelas "ida/vuelta/global" e modelos {{Partido}}/{{Partidos}} com data, estádio e pênaltis); notas de desempate.
- como baixar: em lote, uma página por edição; wikitext (API). Leitor de amostra: revisao/SAC/compara_wiki.py (tolerante, dá falso positivo em tabelas de agregado e de pontos; conferir à mão).
- amostra: jogos de mata-mata da RSSSF com par na página: arg 770 de 809 (2011-2025), chi 989 de 1.626, col 650 de 697, ecu 161 de 193, par 219 de 296, uru 204 de 217, ven 689 de 906 iguais; diferenças conferidas uma a uma viraram ARGCOPA-001, COLCOPA-001/002/004, CHICOPA-003, ECUCOPA-001, URUCOPA-001, VENCOPA-001.
- serve a: coleta-sulamerica; buscar: placares que mudam quem passou, pênaltis (campo "resultado penalti"), datas das fases sem data na RSSSF, a edição Copa Polla Gol 1983.

### ESPN (cache da própria coleta, data/coleta/<slug>/espn/)
- endereço: arquivos data/coleta/arg-copa/espn/arg.copa_<ano>.json (e chi, col)
- cobre: Copa Argentina, Chile e Colômbia de ~2011 em diante: placar, data/hora, estádio.
- como baixar: já baixado pela coleta (baixar_espn_copa.py); JSON.
- amostra: 2.759 jogos ligados batem 100% (a ligação exige placar igual); dos jogos não ligados com par na ESPN, 43 têm placar diferente (14 arg, 7 chi, 22 col), dos quais 9 confirmados como erro do pacote pela Wikipédia es; o resto é ruído da ESPN (pênaltis somados, mando trocado).
- serve a: coleta-sulamerica; buscar: lista de divergências de placar não ligadas (revisao/SAC/espn_nao_ligados.py).

### RSSSF — listas de campeões (chilecuphist, venezcuphist, argcuphist)
- endereço: https://www.rsssf.org/tablesc/chilecuphist.html ; https://www.rsssf.org/tablesv/venezcuphist.html
- cobre: campeão, vice, placar da final e notas (liguillas de 1982 e 1983 do Chile; vices das edições sem jogos da Venezuela).
- como baixar: em lote; HTML (cópias da coleta em data/coleta/chi-copa/rsssf e data/coleta/ven-copa/rsssf).
- amostra: Chile 45 de 45 campeões batem; vice de 1983 diverge do banco (O'Higgins x Naval). Venezuela: 65 de 66 campeões e 64 de 66 vices batem (1970 decidido; 1971 diverge).
- serve a: coleta-sulamerica; buscar: 1983 (Chile) e 1971 (Venezuela).

### Wikipédia em inglês — artigos das copas
- endereço: https://en.wikipedia.org/wiki/Copa_Paraguay (tabela com 3º e 4º), https://en.wikipedia.org/wiki/Copa_Chile, Copa_Argentina, Copa_Venezuela
- cobre: campeão, vice, placar da final; na Copa Paraguay também 3º e 4º.
- como baixar: uma página por copa; wikitext.
- amostra: campeões 100% iguais ao banco (fora a decisão C3); vices 1 diferença no Chile (1983) e na Venezuela erros da própria en (1963, 1972); 3º/4º do Paraguai: 2 de 7 edições diferentes do banco (PARCOPA-001).
- serve a: coleta-sulamerica; buscar: 3º e 4º das copas com disputa de 3º lugar. Atenção: a en já lista a Copa Argentina 2026 (Boca 3-0 Platense) e a Copa Venezuela 2026 (Deportivo Táchira), edições que o pacote ainda não tem.

### Wikipédia em espanhol — artigos de clube (identidade)
- endereço: https://es.wikipedia.org/wiki/Liga_Deportiva_de_Cuenca
- cobre: nomes antigos e fundação.
- como baixar: uma página por clube.
- amostra: 1 de 1 confirmou o caso (Liga de Cuenca = LDU de Cuenca).
- serve a: coleta-sulamerica; buscar: clubes "só da copa" com nome parecido a um da liga (lista em revisao/SAC/clubes.py).
