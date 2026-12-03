# Fontes avaliadas — grupo BRB (Cearense, Goiano, Catarinense, Baiano, Pernambucano), 03/12/2026

### Futebol Nacional (futebolnacional.com.br) — estaduais
- endereço: lista de anos por estado `https://futebolnacional.com.br/siteapp/controller.jsp?module=championshipfederationyear&state=CE&country=BR&lang=pt-br`;
  edições do ano `...module=championshipfederationyearitems&state=CE&country=BR&year=1975&lang=pt-br`; edição
  `...module=championship&code=E6DD8CD1C5225F2723923D3768E593B0&lang=pt-br`; resumo (campeão, vice, artilheiro, código de
  cada edição) pelo link "Resumo" da página da edição (`module=summary&name=<hash>&state=CE&country=BR`).
- cobre: todos os anos dos 5 estaduais (CE 1913-2026, GO 1944-2026, SC 1924-2026, BA 1905-2026, PE 1915-2026): jogos com
  fase, data, placar (às vezes autores na nota), participantes com nome completo e cidade, campeão, vice, artilheiro,
  observações da edição. Tem jogos de edições que o pacote não tem: BA 1922-1935, 1938, 1961-1963, 1969 (202), 1970 (130),
  1991 (117); PE 1984, 1987, 1990-1993; SC 1925, 1926, 1934, 1964-1993 (milhares); GO 1945, 1995; CE 1974, 1995.
- como baixar: em lote (uma página HTML por edição, ~530 páginas para os 5; 2,5 s por pedido, sem bloqueio); texto em
  Latin-1 com trechos UTF-8 (função `conserta` em `revisao/BRB/fn_jogos.py`).
- amostra: campeões batem com o pacote em todas as edições (fora GO 1947 e 1957, que no FN são do estadual amador); jogos:
  40.726 casados, 40.312 com o mesmo placar (99,0%; SC 1982/1991 puxam para baixo); datas dos anos 2000 erram mais que o
  pacote (o ogol confirma o pacote em ~85% das diferenças).
- serve a: coleta-brasil; buscar: jogos das edições sem jogos ou parciais, datas que faltam (CE 635, GO 685, BA 393 só nos
  anos 1970, SC ~1.350), 3ª opinião de vice e artilheiro. Atenção: o FN cita pesquisadores e, nos anos antigos, pode ter a
  mesma origem da RSSSF (mesmo livro); use como fonte, não como prova independente única.

### Wikipédia en (artigo de cada estadual)
- endereço: https://en.wikipedia.org/wiki/Campeonato_Cearense (Goiano, Baiano, Pernambucano; o Catarinense não tem a
  tabela no mesmo formato)
- cobre: campeão e vice de todos os anos (tabela "List of champions").
- como baixar: em lote (1 HTML por estadual).
- amostra: campeões 100%; vices batem na grande maioria; divergências úteis: CE 1979, GO 1958/1985/1990, BA 1991.
- serve a: coleta-brasil; buscar: 3ª opinião de vice.

### Wikipédia pt (artigo de cada edição)
- endereço: https://pt.wikipedia.org/wiki/Campeonato_Cearense_de_Futebol_de_2016 (só existem algumas edições; 1990, 2000,
  2001, 2008 do GO/PE dão 404)
- cobre: rebaixados (infobox), artilheiros, tabelas das edições recentes.
- como baixar: jogo a jogo (1 HTML por edição).
- amostra: rebaixados 2016 e 2024 (CE), 2009 (GO), 2021 (PE) — confirmam que a marca "Relegation Stage" da RSSSF não é queda.
- serve a: coleta-brasil; buscar: rebaixados por edição.

### ogol (calendários já guardados pela coleta, `data/coleta/<slug>/ogol/*.json`)
- endereço: arquivos locais (nada a baixar).
- cobre: jogos dos anos 2000 em diante (e alguns antigos), data e placar.
- como baixar: já está no disco.
- amostra: 3ª opinião em 414 diferenças de placar e 778 de data entre pacote e FN (`revisao/BRB/saida_terceira.txt`).
- serve a: coleta-brasil; buscar: desempate pacote x FN.

### campeoesdofutebol.com.br
- endereço: https://www.campeoesdofutebol.com.br/estaduais.html (páginas "ceara_historia.html", "goias_historia.html"...)
- cobre: história dos estaduais; a lista por estado no endereço óbvio (`cearense.html`) dá 404.
- amostra: não testado a fundo (fica para outra rodada).
- serve a: coleta-brasil; buscar: talvez lista de campeões e vices.
