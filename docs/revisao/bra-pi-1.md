# Revisão: Campeonato Piauiense (`bra-pi-1`)

1ª revisão, 23/12/2026 (RC6, prefixo BRPI1). Pacote no commit `e5da83b3` (`git log --oneline -1 -- data/coleta/bra-pi-1/pacote`;
antes `892d9b7f`; `bd6befd9` não mexeu no pacote). Ids `BRPI1-001` a `019` em `SCRATCH/RC6/achados_BRPI1.csv`; perguntas em
`SCRATCH/RC6/decisoes_BRPI1.md`.

**Resumo.** Campeões da Federação (1941-2026) certos em todas as fontes; as 42 ligas contam como estadual (escopo registrado; a
FFP comemorou o centenário em 2016), mas uma 2ª linhagem (Bola na Área e Campeões do Futebol) dá outros campeões em 10 edições de
liga (`BRPI1-001`, decisão). Os erros são do leitor das páginas: prorrogação, pênaltis, W.O./pontos dados fora de campo,
desempates, punições e rebaixados não lidos (`003` a `009`), e uma regressão nos nomes das fases de 2026 (`012`). Não está no
banco nem no site.

## O que foi conferido

- **Banco e site:** `bra-pi-1` não está no `db/futebol.db` nem em `painel/dados/`; `https://clubeanalitico.pages.dev/dados/bra-pi-1.js`
  devolve a página inicial. Revisão só no pacote (128 edições, 3.649 jogos, 39 clubes, 2.264 gols).
- **testar_carga:** OK (128 edições, 3.649 jogos, 25 clubes novos; aviso: 2 clubes sem cidade). Banco de teste apagado.
- **Regressão `892d9b7f` -> `e5da83b3`:** só 2026 mudou (34 jogos da página da RSSSF no lugar do ogol, os mesmos placares, agora com
  autores; final 1-0 e 0-0 contra o Atlético Piauiense = Wikipédia). Mas as fases viraram "2º Turno - Semifinal" e "Terceira
  fase" (`BRPI1-012`).

## A. Edições e títulos

- **Ligas de 1916-1940 (42 edições, sigla na temporada):** escopo aprovado em 22/12 e confirmado em 23/12 (registro em
  `docs/coleta/pedidos.md`, recado item 5 e "Decisões pesquisadas", item 3; sem número D em `decisoes-guilherme.md`). A FFP conta
  desde 1916 (centenário em nov/2016, https://www.campeoesdofutebol.com.br/hist_fut_piaui.html); a FFP não publica a lista de
  campeões no site (https://www.ffp-pi.com.br, "História" vazia). `BRPI1-002` (nao-e-erro).
- **Campeões das ligas:** pacote = RSSSF = Wikipédia = Futebol Nacional nas 42. O Bola na Área (almanaque) e o Campeões do
  Futebol (que cita os sites da FFP) divergem em 1926, 1928, 1929 e 1930 (as duas ligas), 1917, 1919 LSP e 1922 LSP
  (`BRPI1-001`, alta, decisão D1). Os dois contam o Paysandu de 1936 (fora, decisão do Guilherme).
- **Campeões 1941-2026:** 84/84 contra o Bola na Área, 85/85 contra o Campeões do Futebol, 86/86 contra a Wikipédia. 1943
  Flamengo e 1975 dividido (River e Tiradentes, sem vice pela D-07) batem com as três.
- **Vices:** 73/78 (Bola), 74/79 (CdF), 80/83 (Wikipédia). 1969: River em três fontes, o pacote sem vice (`BRPI1-015`, D2);
  1950, 2009, 2015 e 2016 ficam pela regra das duas de três.
- **Amador e profissional:** sem nota (profissionalismo em 1963, pela Wikipédia), ao contrário do Acreano (`BRPI1-017`).

## B. Classificação

- **Punições e bônus:** nenhum `ajuste_pontos` no pacote; 2013 Barras -6 (8º na página, 7º no pacote) e bônus de 1 ponto em
  1964, 1965, 1983, 1984, 1988 e 1995 (`BRPI1-008`).
- **Desempates dentro da fase de liga** (plano 2.2): 1971, 1981, 1984 (5 jogos de "Playoff"), 1991; 1964 "Relegation
  tie-break" como "Torneio de rebaixamento" (`BRPI1-007`). O leitor já acerta 1965, 1970 e 1977.
- **Rebaixados:** faltam os de 2016, 2020, 2023, 2024 (Picos e Corisabbá) e 2026 (Parnahyba), que as páginas dão (`BRPI1-009`,
  alta; a marca "rebaixado" não aparece na tela).
- **D-02:** 1961 e 1963, eliminados na mesma fase pelos pontos da última fase (RC5-014, ainda aberto; `BRPI1-018`).
- **Tabelas divergentes da ficha (52):** a maioria tem causa achada aqui: 1961, 1963, 1983 e 1986 (pontos dados fora de campo,
  `005`), 1990 (jogos suspensos contados, `006`), 1971, 1981, 1984 e 1991 (desempates, `007`), 2013 (punição e prorrogação). A
  explicação "jogo do clube sem conferência no ogol" de 1986 não serve (o ogol começa em 2000).

## C. Jogos

- **Amostra (fontes que a coleta não usou):** Bola na Área 2002-2022: 1.080 jogos casados, 1.053 placares e 985 datas iguais;
  Campeões do Futebol 1962, 1971, 1981 e 2008: 215 jogos, 214 placares, 201 datas (11 sem data em 1962). 3ª opinião, o ogol que a
  coleta guardou: 1.651 jogos, 1.633 placares. Por década: 1960s 86, 1970s 39, 1980s 68, 2000s ~650, 2010s ~470, 2020s ~60; sem
  amostra independente nos anos 1950 e 1990.
- **Prorrogação:** "[Pro x-y]" (7 jogos, 1976-2015) e "(aet x-y)" não somados; "[aet 2-4]" de 2005 somado errado (River 7-3
  Comercial, era 4-2) (`BRPI1-003`).
- **Pênaltis:** 8 jogos sem os pênaltis (1973 final, 1984, 1990, 1991, 1997, 1999) (`BRPI1-004`).
- **Fora de campo:** 9 jogos com o placar de campo em vez do "awd" (1961, 1963, 1973, 1983, 1986, 1995) (`BRPI1-005`); 1990, 2
  jogos suspensos no intervalo contados como 0-0 (`BRPI1-006`).
- **2000:** a página repete "Paysandu 0-3 Cori-Sabbá"; o jogo é Parnahyba 0-3 Picos de 22/05 (FN e ogol) (`BRPI1-010`).
- **Placares:** 3 contra Bola + ogol (2003, 2008, 2009) (`BRPI1-011`); as outras 14 diferenças do Bola o ogol dá como o pacote.
- **Datas:** 1962, 11 sem data que o Campeões do Futebol tem (`BRPI1-016`). Datas fora do ano só em 1950, 1960 e 1963 (edições que
  terminaram no ano seguinte, sem sobreposição): certo. Nenhum jogo em dobro entre edições, nenhuma data impossível.
- **Varredura** (`revisao/BRPI1/varredura.txt`): "Comercial 2 jogos em 21/03/1964" é o n/p (certo); "fase fora de ordem" de 1964,
  1977 e 2006 vem dos desempates e turnos.

## D. Gols e artilheiros

- Gols com autor nunca maiores que o placar. Lixo nos autores: 4 gols falsos em 1988 (notas da correção "won/lost" lidas como
  autores), "[pen]", "?p" (`BRPI1-013`).
- Artilheiros: 89 linhas de uma fonte só (pitops.htm) e 2024 por contagem; sem 2ª lista achada (`BRPI1-014`, D-75).

## E. Clubes

- Coerentes com o banco (`revisao/BRPI1/clubes_banco.txt`): River-PI (185), Flamengo-PI (96), Piauí (171), Parnaíba (165, o
  Parnahyba SC, com os títulos de liga), Tiradentes-PI (213, a SE de 1959; o Tiradentes AC de 1924-1928 à parte), Auto Esporte-PI,
  4 de Julho, Picos, Altos, Corisabbá: o mesmo cadastro das Séries A-D e da Copa. Timon de Teresina (página de 2020) e Paysandu-PI
  (62016) certos. Nomes novos com "-PI" onde o nome já existe (`BRPI1-019`, nao-e-erro).
- SA-017 (River na Série A de 1979) não tem relação: o Piauiense de 1979 não tem jogos (Flamengo campeão, Piauí vice, nas três
  fontes).

## F. Painel

Não está no site; varredura de tela feita no pacote (`revisao/BRPI1/varredura_pacote.py`).

## Perguntas ao Guilherme

- **BRPI1-D1:** campeões das ligas de 1926, 1928-1930 (e 1917, 1919, 1922 em Parnaíba): manter a RSSSF/Wikipédia/FN, com nota
  (recomendado), ou seguir Bola na Área e Campeões do Futebol?
- **BRPI1-D2:** vice de 1969: River (recomendado; FN, Bola e CdF) ou sem vice?

## Fontes

- Bola na Área: https://www.bolanaarea.com/estaduais_pi_ranking.htm e `estaduais_pi_<ano>.htm` (2002-2015, 2021, 2022)
- Campeões do Futebol: https://www.campeoesdofutebol.com.br/piaui.html, `hist_fut_piaui.html`, `piauiense_1962.html`,
  `piauiense_1971.html`, `piauiense_1981.html`, `piauiense_2008.html`
- Wikipédia pt: https://pt.wikipedia.org/wiki/Campeonato_Piauiense_de_Futebol e https://en.wikipedia.org/wiki/Campeonato_Piauiense
- FFP: https://www.ffp-pi.com.br (sem lista de campeões)
- RSSSF (para ver o que o leitor perdeu): https://www.rsssfbrasil.com/tablesfq/pi<ano>.htm
- Scripts: `revisao/BRPI1/` (podio_fontes, comparar_jogos, bola, cdf_jogos, ogol_json, prorrogacao, penaltis, awd, pares_extra,
  d02_campanha, rebaixados, duplos, clubes_banco, varredura_pacote, gera_csv).
