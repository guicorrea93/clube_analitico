# Revisão: Campeonato Acreano (`bra-ac-1`)

1ª revisão, 23/12/2026 (RC6, prefixo BRAC1). Pacote no commit `892d9b7f` (`git log --oneline -1 -- data/coleta/bra-ac-1/pacote`;
`e5da83b3` conferiu as 42 páginas do Internet Archive com o site: iguais, sem mudança no pacote). Ids `BRAC1-001` a `014` em
`SCRATCH/RC6/achados_BRAC1.csv`; perguntas em `SCRATCH/RC6/decisoes_BRAC1.md`.

**Resumo.** Campeões certos em todos os anos e todas as fontes. Prova nova: a federação conta os títulos só desde 1947, e o pacote
conta 24 edições de 1919-1946 (`BRAC1-001`, decisão). Os erros se repetem do Piauiense (mesmo código, do Rondoniense): punições,
pênaltis, desempate e rebaixados não lidos, ordem pela última fase (RC5-014), artilheiros de uma fonte. Não está no banco nem no
site.

## O que foi conferido

- **Banco e site:** `bra-ac-1` não está no `db/futebol.db` nem em `painel/dados/`; `https://clubeanalitico.pages.dev/dados/bra-ac-1.js`
  devolve a página inicial. Revisão só no pacote (98 edições, 1.764 jogos, 38 clubes, 2.395 gols).
- **testar_carga:** OK (98 edições, 1.764 jogos, 26 clubes novos; aviso: 3 clubes sem cidade). Banco de teste apagado.

## A. Edições e títulos

- **Amador e profissional:** uma competição só, com "era amadora (o profissionalismo começa em 1989)" em cada edição de
  1919-1988 e na observação da competição; 1919-1920 "Campeonato Riobranquense" com a nota do FN; 1962 em duas edições. É o que as
  três listas fazem (`BRAC1-002`, nao-e-erro).
- **Antes de 1947:** o Campeões do Futebol, pela revista da federação, diz que os títulos "tidos como oficiais" contam desde o
  campeonato da FAD de 1947 (Rio Branco 34); o site da FFAC liga para um texto que conta "43 títulos" da FAD. O escopo só tratou
  1919-1920 (`BRAC1-001`, alta, decisão D1).
- **Campeões:** 97/97 contra o Campeões do Futebol (1919-2025, com a LAET), 98/98 contra a Wikipédia, 18/18 contra o Bola na
  Área (2007-2024). 1930 Militar, 1962 (dois), 1978 Juventus e 2026 Santa Cruz batem.
- **Vices:** 79/92 (CdF), 81/97 (Wikipédia), 18/18 (Bola); as diferenças são grafia, menos 1921 (CdF Ypiranga), 1952 (Na Marca da
  Cal: Rodoviário), 2020 (CdF Rio Branco), que ficam pela regra 2 de 3 (`BRAC1-011`), e 1951 (CdF e Na Marca da Cal: América;
  `BRAC1-010`, D2).

## B. Classificação

- **Punições e bônus:** nenhum `ajuste_pontos`; 2004 Atlético -6 (o recado chama de "erro da tabela"), 2010 Plácido de Castro -6,
  1995 bônus de 2 pontos (`BRAC1-003`).
- **Desempate:** 2003, "Tie-breaking match" Rio Branco 1-0 Vasco dentro da Primeira fase (`BRAC1-006`); 2001 já está como "1º Turno
  - Desempate".
- **D-02 (RC5-014):** 13 inversões em 1991, 1997, 2000, 2003, 2004 e 2023: eliminados na mesma fase pelos pontos da última fase
  (`BRAC1-007`).
- **Rebaixados:** faltam os de 2015, 2016, 2018, 2019, 2024 e 2026 (ADESG e São Francisco), que as páginas dão (`BRAC1-004`, alta;
  não aparece na tela).
- **Fases:** 2022-2024 com "1º/2º Turno" no lugar de primeira fase e hexagonal final (`BRAC1-013`).
- **Tabelas divergentes da ficha (11):** 2004 e 2010 são as punições; as outras (1976, 2012, 1957, 1996, 2001) têm explicação na
  ficha (W.O., anulado); não reabri.

## C. Jogos

- **Amostra:** Bola na Área 2002-2022: 860 jogos casados, 852 placares e 832 datas iguais; Campeões do Futebol 1947 e 2013: 26
  jogos, 25 placares. Por década: 1940s 20, 2000s ~420, 2010s ~360, 2020s ~80; sem amostra independente de 1950 a 1999 (o Bola começa
  em 2002 e o CdF só tem 1947 entre as antigas). 3ª opinião (ogol da coleta): 1.115 jogos, 1.107 placares.
- **Placar:** 2008 Náuas 1-0 Plácido de Castro (Bola e ogol: 0-1) (`BRAC1-009`).
- **Pênaltis:** 1996 (4-3) e 2006 (7-8, final do 1º turno do ano da ADESG) não lidos (`BRAC1-005`).
- **Fora de campo:** W.O. e anulados certos (1950, 1957, 1997, 1951 n/p, 2012 n/p; 1976 como decidido pela coleta).
- **Datas:** fora do ano só em 1973 e 1980 (a final em fevereiro do ano seguinte; certo). Nenhum jogo em dobro.

## D. Gols e artilheiros

- Gols com autor nunca maiores que o placar. Nomes quebrados (U+FFFD) em 2004-2006, "JoÃ£o Paulo" e "GessÃ©" em 2022, "?p" em
  1950 (`BRAC1-012`); o testar_carga não olha os nomes dos jogadores.
- Artilheiros (RSSSF actops.htm, uma fonte): o Bola e o CdF concordam contra o pacote em 2010, 2011, 2014 e 2017; só o CdF difere
  em 1989, 1990, 2000, 2002, 2020 e 2021; 1973 tem três "artilheiros" com 1 gol do único jogo; falta 2025 (`BRAC1-008`).

## E. Clubes

Coerentes com o banco (`revisao/BRAC1/clubes_banco.txt`): Rio Branco-AC, Atlético-AC, Juventus-AC (o Atlético Clube Juventus,
separado do Atlético Acreano), Independência, Plácido de Castro, Vasco da Gama-AC, ADESG, Galvez EC, SC Humaitá, Náuas, Andirá-AC
e São Francisco FC-AC com o mesmo cadastro das Séries B-D e da Copa; os 26 novos (era amadora) com "-AC" onde o nome já existe
(`BRAC1-014`, nao-e-erro).

## F. Painel

Não está no site; varredura no pacote (`revisao/BRAC1/varredura.txt`): "vice não é 2º" em 1958 é o vice fora dos 4 jogos
(conhecido); "pontos fora de ordem" são o `BRAC1-003` e o `BRAC1-007`.

## Perguntas ao Guilherme

- **BRAC1-D1:** 1919-1946 contam título (como hoje) ou entram como não oficiais (D-10), já que a federação conta desde 1947?
- **BRAC1-D2:** vice de 1951: Independência (recomendado, com nota) ou América?

## Fontes

- Campeões do Futebol: https://www.campeoesdofutebol.com.br/acre.html, `acre_laet.html`, `acre_historia.html`,
  `acre_artilheiros.html`, `acre_1947.html`, `acreano_2013.html`
- Na Marca da Cal (ligado pelo site da FFAC): https://namarcadacal.com.br/futebol-acreano-criacao-da-fad-43-titulos-disputados-e-muitos-clubes-e-craques/
- Bola na Área: https://www.bolanaarea.com/estaduais_ac_ranking.htm e `estaduais_ac_<ano>.htm` (2002-2016, 2020-2022)
- Wikipédia pt: https://pt.wikipedia.org/wiki/Campeonato_Acriano_de_Futebol; FFAC: https://www.ffac.com.br/
- RSSSF (para ver o que o leitor perdeu): https://www.rsssfbrasil.com/tablesae/ac<ano>.htm
- Scripts: `revisao/BRAC1/` (os mesmos do BRPI1, com o slug na linha de comando).
