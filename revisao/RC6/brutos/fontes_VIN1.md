# Fontes avaliadas: vin-1 (16/12/2026)

### Searchlight (jornal de São Vicente)
- endereço: https://www.searchlight.vc/sports/AAAA/MM/DD/<titulo>/ (ex.: https://www.searchlight.vc/sports/2005/02/25/nemwil-hope-back)
- cobre: campeão, vice e pódio de quase todas as temporadas de 2004 a 2026, às vezes as posições finais (2016), alguns placares e os artilheiros (2009/10 e 2016)
- como baixar: matéria a matéria, em HTML (o texto está em `<div class="entry-content">`). Responde por curl, e o cache está em data/cache/revisao/VIN1/searchlight_*.html. Para achar as matérias, use a busca na web
- amostra: 14 matérias. Bateram os campeões de 2009/10, 2010/11, 2012, 2013/14, 2016 e 2024/25, os vices de 2009/10, 2013/14, 2016 e 2024/25 e os 3 placares de 2014 do ogol. Mostraram a troca de 2003/04 a 2005/06 (VIN1-001)
- serve a: coleta-concacaf; buscar: vices e posições das edições só com o campeão (2010/11, 2012), a ordem final de 2016 e o Super 8 de 2013/14

### ogol (cache da coleta)
- endereço: data/cache/ogol-vin-1/<id>.json (https://www.ogol.com.br/jogo/...)
- cobre: 2014/15 (77 jogos), 2017 (66), 2019/20 (132) e 2022/23 (72). As outras edições estão vazias
- como baixar: em lote (a coleta já baixou), em JSON
- amostra: 270 de 270 placares e mandos iguais à RSSSF. As datas são as da rodada: só 72 de 72 iguais em 2022/23
- serve a: coleta-concacaf; buscar: os jogos de 2014/15 (VIN1-005)

### Wikipédia en
- endereço: https://en.wikipedia.org/wiki/SVGFF_Premier_Division ; 2018–19_SVGFF_Premier_Division ; 2019–20_SVGFF_Premier_Division
- cobre: a lista de campeões desde 1998-99 (cita a RSSSF e, em 2003-04, o Searchlight), as tabelas de 2018/19 e 2019/20 e os artilheiros de 4 temporadas
- como baixar: pela API (wikitext); deu 1 resposta 429
- amostra: 15 de 16 campeões iguais (2003-04 dá Samba) e 24 de 24 linhas de tabela iguais. Os números copiam a RSSSF
- serve a: coleta-concacaf; buscar: os artilheiros, só junto com uma 2ª fonte (D-75)

### annsvg.com
- endereço: https://annsvg.com/index.php/2026/06/22/system-3-fc-crowned-inaugural-vincy-soccer-premier-league-champions/
- cobre: o campeão de 2026 (VSPL)
- como baixar: matéria a matéria (não abri; vi só o título pela busca)
- amostra: 1 (o campeão bate)
- serve a: coleta-concacaf
