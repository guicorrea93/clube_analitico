# Revisão: Campeonato de Saint-Martin (`smn-1`)

Data: 24/12/2026 (1ª revisão). Grupo SMN1. Pacote revisado: `fb33efef` (23/12: "os 6 territórios fora do ranking"). **Não
está no banco local nem no site.**

**Resumo.** Os 52 títulos batem com a Wikipédia en, e 30 deles também com a fr. A diferença é a **2018/19**: a imprensa local
dá o Junior Stars como campeão declarado (**SMN1-001**, alto, decisão SMN1-D1).

Há ainda o "Panam", igual ao "Pan Am" de Aruba pela D-35 (**SMN1-002**). E um jogo em dobro em 2015/16, que trava o teste de
carga comum (**SMN1-003**).

São 5 achados: 1 alto, 1 médio, 1 baixo e 2 `nao-e-erro`.

## Pacote
- Os números são os da ficha: 54 edições, 308 jogos (285 com placar), 22 clubes (20 SMN e 2 SXM) e 2 artilheiros.
- Teste de carga:
  - o comum (`coleta/comum/testar_carga.py`) dá **TRAVADO**, por "jogo em dobro: 2015/16 2016-03-19 FC Concordia x Orléans
    Attackers" (SMN1-003);
  - o da CONCACAF (`coleta/comum-concacaf/testar_carga.py`) dá `smn-1: 54 edições, 308 jogos, 22 clubes novos -> OK`.
- Pontos de 4-2-1 (as colunas `pontos_empate` e `pontos_derrota`): 86 linhas completas, e só 1 não fecha. É o Saint-Louis Stars
  de 2010/11, numa tabela de outro momento: 0-1-9 com 10 pontos, porque o W.O. não dá o ponto da derrota.
- Varredura (`revisao/SMN1/varredura.txt`): os 48 casos do recado.
  - O "posições 1, 2 e 8" de 2002/03 está como a página: "Final Table", com o 1º, o 2º e o 8º.

## A. Edições e títulos
- **Wikipédia en:** 52 de 52 títulos iguais. De 2021–22 em diante ela cita a imprensa (faxinfo) e o globalsportsarchive.
- **Wikipédia fr:** 30 de 30 iguais (1970/71 a 1999/00).
- **2003/04:** a Wikipédia en (2004 CFU Club Championship) confirma o Juventus de Saint-Martin campeão. Fonte independente da
  lista.
- **SMN1-001** (alto, decisão SMN1-D1): 2018/19 está sem campeão. Três fontes falam do título:
  - Le Pélican (03/12/2019): "Junior Stars (Champion 2018/2019)";
  - a Wikipédia en, com essa mesma referência;
  - a RSSSF: "according to some sources Junior were declared champions".

  Recomendação: Junior Stars campeão declarado, como o Roaring Lions de 2021 na aia-1.
- **1970:** sem campeão, sem vice e sem pódio (D-31).
- **Vices:** só a RSSSF.

## B. Classificação
- As classificações escritas à mão (`TOPO_PAGINA`) e as linhas do fim (`FIM_DA_CLASSIFICACAO`) estão como as páginas. Conferi
  1970, 1999/00, 2000/01, 2002/03 e 2010/11.
- O quadrangular de 1999/00 (tabela de confrontos simétrica) está com os ajustes da página.

## C. Jogos
- **ogol** (`revisao/SMN1/comparar_ogol.txt`, SMN1-005, `nao-e-erro`):
  - 2016/17: 42 de 42 iguais;
  - 2020/21: 29 de 30 iguais (1 sem placar no ogol);
  - 2013/14: o ogol não serve. Tem datas de outros meses e jogos sem par, e conferi à mão 6 jogos na frant2014: o pacote segue
    a página.
- **SMN1-003** (baixa): em 2015/16, FC Concordia x Orléans Attackers aparece em 19/03 na 5ª rodada (3-0) e na 10ª (awd 3-0).
  - Provavelmente a página repete o jogo.
  - A tabela final conta os dois.
  - A trava do teste comum barra a carga.

## D. Artilheiros
- 2010/11, John Addi "Cham" e Ryan Steward (14 gols): só a RSSSF. A Wikipédia en não tem 2010-11.
- A Wikipédia en tem 2020-21, 2023-24 e 2024-25 (fonte Pelicans Awards), e o pacote não tem artilheiro nesses anos.
- Pela D-75, nada a acrescentar sem uma 2ª fonte.

## E. Clubes
- **SMN1-002** (médio): "Panam" = "Pan Am" (aru-1) pela D-35.
- Os outros homônimos levam o lugar: Sporting Club, Tigers, Jeunesse, Dynamo, Shell.
- **A.R.C. e Shell (SXM):** um cadastro cada, o mesmo da sxm-1 (ver `sxm-1.md`, SXM1-002 e SXM1-005).
- **Identidades presumidas de 1970** (Juniors = Junior Stars, Concordia = FC Concordia): não há fonte nova.

## F. Painel
- Não se aplica.

## Perguntas ao Guilherme
1. **SMN1-D1:** 2018/19, Junior Stars campeão declarado? (rec.: A; SMN1-001)

## Fontes
- **RSSSF:**
  - https://www.rsssf.org/tabless/stmartinchamp.html ;
  - https://www.rsssf.org/tablesf/frant2014.html , frant2016 e frant2019 (cache em `data/coleta/smn-1/rsssf/`).
- **Le Pélican:** http://www.lepelican-journal.com/saint-martin/sport/Sxm-Unity-Champions-League-une-nouvelle-competition-pour-promouvoir-le-foot-local-18087.html
  (cache em `data/cache/revisao/SMN1/`).
- **Wikipédia:**
  - https://en.wikipedia.org/wiki/Saint-Martin_Senior_League ;
  - https://fr.wikipedia.org/wiki/Championnat_de_Saint-Martin_de_football .
- **ogol:** https://www.ogol.com.br/competicao/liga-sao-martinho-franca/2869 (cache da coleta).
