# Fontes avaliadas — grupo BRA (Carioca, Mineiro, Gaúcho, Paranaense), 4ª rodada (03/12/2026)

A coleta usou RSSSF Brasil, ogol e Wikipédia pt. A revisão usou como fonte independente o Futebol Nacional (todas as
edições dos quatro estaduais baixadas) e, para o Gaúcho de 1918, o site da FGF e o UOL.

### Futebol Nacional (futebolnacional.com.br)
- endereço: resumo de um estadual (campeão, vice, artilheiro e o código de cada edição):
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=CAF3DECC099DB1D10A15062E5DA29A786A90237F8126E74F62C2B9ACAE780838&state=RJ&country=BR
  (MG: name=F816564F...1E6E&state=MG; RS: name=9E5624EA...B97C&state=RS; PR: name=1CA7BEEF...35AF&state=PR; os nomes
  completos estão em revisao/BRA/fn_resumo.py); edição: controller.jsp?module=championship&code=<código>&lang=pt-br
  (ex.: Carioca 2017 code=DE1D7D106023ECDBDBDD9030719ECEC0). Para achar o resumo de outro estado:
  module=championshipfederationyearitems&state=<UF>&country=BR&year=<ano> -> página da edição -> link "summary".
- cobre: todas as edições de Carioca (139 linhas, inclusive as ligas de subúrbio), Mineiro (115), Gaúcho (108) e
  Paranaense (112): campeão, vice (e "dividido"), artilheiro; em cada edição, todos os jogos com fase, data, placar, autores
  dos gols, W.O. ("WO-0"), jogos cancelados marcados "[Cancelado]" e observações (fontes, regulamento). Buracos: Paranaense
  1929-1941, 1963-1964, 1967-1968 (poucos jogos); Gaúcho antes de 1961 inclui os regionais (fora do escopo).
- como baixar: em lote por edição (1 página HTML por edição, 30-250 KB); a página mistura UTF-8 e Latin-1 (leitor
  pronto: revisao/QS/fn_jogos.py, função ler()); 1 pedido a cada 2,5 s, sem bloqueio em 470 pedidos.
- amostra: comparados TODOS os jogos (revisao/BRA/fn_comparar.py): Carioca 13.458 de 14.149 iguais (95%); Mineiro 10.918
  de 11.726 (93%); Gaúcho 8.866 de 12.998 (68%, quase toda a diferença é data que falta no banco); Paranaense 8.659 de
  12.852 (67%, idem). Vices: o FN bate com a Wikipédia pt em todos os casos em que o banco diverge dos dois (15 no Carioca, 4
  no Gaúcho, 2 no Paranaense). Artilheiros: 364 de 389 batem.
- serve a: coleta-brasil; buscar: datas que faltam (Gaúcho 1962-1974, 1995-1997; Paranaense 1955-1996), jogos que faltam
  (Carioca 1912 AFRJ, 1980, 1995; Mineiro 1918-1942; Gaúcho 1962-1978, 1996; Paranaense 1924, 1955, 1980, 1996), vices,
  artilheiros e jogos cancelados. Também serve aos próximos estaduais (o mesmo site tem todos os estados).

### Wikipédia em português (artigos dos estaduais)
- endereço: https://pt.wikipedia.org/wiki/Campeonato_Carioca_de_Futebol (e Mineiro, Gaúcho, Paranaense)
- cobre: campeão e vice de cada ano (no Carioca e no Gaúcho, no quadro de títulos por clube; no Paranaense e no Mineiro,
  na tabela ano a ano), notas de títulos divididos e honoríficos.
- como baixar: já baixada pela coleta (data/coleta/<slug>/wikipedia/pt_lista.txt); não foi baixada de novo.
- amostra: confirma o FN nos 21 vices divergentes; diverge do FN no Paranaense 1924, 1926 e 1941 (Operário/Jacarezinho).
- serve a: coleta-brasil; buscar: o vice oficial, para VICES_MANUAIS (a coleta lia a lista e não usava quando divergia).

### Federação Gaúcha de Futebol (fgf.com.br)
- endereço: https://fgf.com.br/noticia/fgf-entrega-ao-14-de-julho-trofeu-do-titulo-honorifico-do-gauchao-de-1918
- cobre: a posição oficial da FGF sobre 1918 ("título honorífico... não se aplica aos mesmos o título oficial de campeão
  estadual daquele ano").
- como baixar: página a página; HTML.
- amostra: 1 de 1 (a frase também está no UOL de 22/01/2022).
- serve a: coleta-brasil; buscar: decisão D-26.

### UOL Esporte (22/01/2022)
- endereço: https://www.uol.com.br/esporte/futebol/ultimas-noticias/2022/01/22/como-tres-times-viraram-campeoes-gauchos-mais-de-100-anos-apos-o-titulo.htm
- cobre: história do pedido dos três clubes (2018) e do reconhecimento honorífico (dezembro de 2021).
- como baixar: página; HTML.
- amostra: confirma a FGF.
- serve a: coleta-brasil; buscar: D-26.

### Não testadas nesta rodada
- Sites da FERJ, FMF e FPF-PR (listas oficiais de campeões): não testados por tempo; seriam a 3ª fonte para os vices em
  dúvida (Carioca 1933 AMEA, Paranaense 1924 e 1926).
- Bola n@ Área (ranking de artilheiros do Carioca, citado pela Wikipédia pt): não testado.
