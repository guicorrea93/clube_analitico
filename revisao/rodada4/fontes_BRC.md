# Fontes avaliadas — grupo BRC (Alagoano, Paraense, Mato-Grossense, Amazonense), 03/12/2026

### Futebol Nacional (resumo da competição por estado)
- endereço: `https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=<código>&state=<UF>&country=BR`.
  Códigos (o `name` é o nome da competição cifrado; acha-se no link "Resumo" de qualquer edição):
  AL `E0ACAE26CE5936ADFE7AB2F450A493E358846ECD1D58A8685F2E3A0EA0F45B00`;
  PA `B29F63942225494AB383CBE1E0C681649248C6B1D26811774DB5AFD43B0DDCE2`;
  MT `37D214FB4927117EDF6A4CFE5E82E978D9F66173BAD3E5FAAAD6A6087CD3760A`;
  AM `2FFF41678E7D69BE6A31262557CBC85E1601B0B90AAC99048A06093A59F180DA`.
  Para achar o código de outro estadual: `controller.jsp?module=championshipupdates&older=Y&lang=pt-br` lista edições
  recentes com o código; ou a página `module=retrospect&code=<clube>` lista as edições que o clube jogou.
- cobre: todas as edições (AL desde 1927, PA desde 1906, MT desde 1943, AM desde 1914), com campeão, vice, artilheiro e
  situação ("Finalizado e sem pendências" = tem os jogos). Jogos com data, fase, placar, pênaltis e autores nas edições
  completas (AL 1927, 1938, 1947, 1973, 1977, 2006, 2015, 2022, 2024...; PA 1917, 1923, 1938, 1953, 1969, 1973, 2003,
  2015, 2023...; MT 1943, 1950, 1978, 2011, 2018, 2024...; AM 1914, 1958, 1963, 1976, 1979, 2001, 2008, 2017, 2023...).
  Edições "com pendências" (a maioria dos anos 1980-1990) só têm participantes.
- como baixar: em lote; 1 página de resumo por estado + 1 por edição (HTML, UTF-8 no cabeçalho e Latin-1 nos jogos).
  Leitores `revisao/BRC/fn_resumo.py` e `revisao/BRC/fn_jogos.py`.
- amostra: campeão igual em todas as edições em comum (~370), fora grafias, o Operário de Várzea Grande de 1994-1995
  ("EC Operário") e o MT 1944 (FN dá Dom Bosco; RSSSF e en, sem campeão); placar AL 386/402, PA 354/362, MT 306/349 (1978 tem as datas do pacote
  erradas), AM 557/561; artilheiro 273/297.
- serve a: coleta-brasil; buscar: campeão/vice/artilheiro de todos os estaduais (segunda opinião independente da RSSSF),
  jogos das edições que a RSSSF não tem ou tem copiadas (PA 1971 não tem; AL 1984 não tem), datas de 1973 no Alagoano.

### Bola n@ Área (estaduais)
- endereço: `https://www.bolanaarea.com/estaduais_<uf>.htm` (índice), `estaduais_<uf>_<ano>.htm` (edição),
  `estaduais_<uf>_ranking.htm` (campeões ano a ano, só AL e PA).
- cobre: AL 2002-2016 e 2020-2024; PA 2002-2015, 2021-2022; MT 2003-2015, 2021-2022; AM 2003-2015, 2022, 2024: todos os
  jogos com data, hora, estádio e placar; artilheiros; campeão e vice ano a ano (AL e PA). Também 2ª divisão e copas.
- como baixar: em lote, 1 página por edição (HTML windows-1252). Leitor `revisao/BRC/bola.py`.
- amostra: placar AL 1.582/1.599, PA 1.146/1.252 (as diferenças vêm do ano errado do pacote), MT 1.390/1.412,
  AM 988/997; datas AL 1.357, MT 1.337, AM 935 (AM 2009: erro da Bola, 1º turno em 2008).
- serve a: coleta-brasil; buscar: datas de 2002-2024 (desempatar RSSSF x ogol), jogos anulados, vices antigos (lista ano
  a ano). Cuidado: a lista de campeões do AL é anterior a 2026 (CRB com 34 títulos, sem 1918-1926).

### Wikipédia em inglês (listas de campeões)
- endereço: `https://en.wikipedia.org/wiki/Campeonato_Alagoano` (e `_Paraense`, `_Mato-Grossense`, `_Amazonense`).
- cobre: campeão e vice de quase todos os anos (o MT desde 1936).
- como baixar: em lote, API `action=parse&prop=wikitext`. Leitor em `revisao/BRC/podio_fontes.py`.
- amostra: campeão bate em todos; vice bate com o FN no MT (a en cita o FN) e com a Wikipédia pt no AL e no PA.
- serve a: coleta-brasil; buscar: terceira opinião do vice. Não é independente do FN (MT) nem da pt (AL, PA).

### RSSSF Brasil (no ar, conferência da página copiada)
- endereço: `https://www.rsssfbrasil.com/tablesfq/pa1971.htm` (título "Pará 1970").
- cobre: é a fonte da coleta; serviu para provar que a página de 1971 é a de 1970 e que al1984.htm repete al1983.htm.
- serve a: coleta-brasil; buscar: comparar páginas de anos seguidos antes de importar (teste simples: mais de 30% dos
  jogos iguais entre duas edições = página copiada).

### Descartadas
- campeoesdofutebol.com.br (história do futebol em AL, PA, MT, AM): texto corrido, sem lista de campeão e vice por ano.
- futebolnacional federationdetails (`module=federationdetails&state=<UF>`): não lista as competições.
