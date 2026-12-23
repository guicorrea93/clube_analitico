# Coleta: FACT, Fiji FA Cup Tournament (`fij-copa`)

Gerado por `python coleta/fij-copa/importar.py`. Pacote em `data/coleta/fij-copa/pacote/`.

## Resumo

- 35 edições (1991 a 2026; não houve em 2021, pela covid), 518 jogos, 1174 gols.
- Escopo aprovado pelo Guilherme em 16/12/2026 (docstring de `coleta/fij-copa/importar.py`): a FACT, copa nacional de Fiji, entre os distritos da 1ª divisão (os times da `fij-1`). Ficam para a fase 4 o Inter-District Championship (IDC), a Battle of the Giants, a Champions versus Champions (supercopa) e o National Club Championship.
- 1997: título dividido entre Ba e Labasa (0-0 na final): co-campeões, sem vice.

## Fontes

- **RSSSF** (`data/coleta/fij-copa/rsssf/`, `baixar_rsssf.py`): páginas de temporada fiji91 a fiji2026 (seção da FACT: jogos, tabelas dos grupos e mata-mata) e fijicuphist (lista de finais). fiji91, fiji95 e fiji96 foram baixadas agora; as outras vêm de `data/coleta/fij-1/rsssf/`.
- **Wikipédia** ("Fiji FA Cup Tournament", `baixar_wikipedia.py`): a tabela de finais, para conferir o campeão. As sedes dela às vezes diferem das da RSSSF (2008: Suva x Nadi); vale a RSSSF.
- A FBC News publica contagens de títulos por distrito que não batem com as finais; não foi usada.

## Edição a edição

| Ano | Jogos | Esperados | Gols | Campeão | Vice | 3º | Tabelas ok/div | Formato |
|---|---|---|---|---|---|---|---|---|
| 1991 | 3 | - | 4 | Ba FC | Labasa | - | 0/0 | só as semifinais e a final (jogos incompletos) |
| 1992 | 3 | 23 | 6 | Labasa | Nadroga | - | 0/0 | dois grupos de 5, semifinais e final (jogos incompletos: só as tabelas dos grupos) |
| 1993 | 1 | - | 2 | Nadroga | Tavua | - | 0/0 | só a final (da lista de campeões da RSSSF) |
| 1994 | 1 | - | 1 | Tavua | Suva | - | 0/0 | só a final (da lista de campeões da RSSSF) |
| 1995 | 1 | - | 4 | Suva | Labasa | - | 0/0 | só a final (jogos incompletos) |
| 1996 | 1 | - | 4 | Nadi | Lautoka | - | 0/0 | só a final (jogos incompletos) |
| 1997 | 3 | - | 5 | Ba FC e Labasa | - | - | 0/0 | só as semifinais e a final (jogos incompletos) |
| 1998 | 1 | - | 3 | Ba FC | Nadi | - | 0/0 | só a final (jogos incompletos) |
| 1999 | 3 | - | 4 | Labasa | Lautoka | - | 0/0 | só as semifinais e a final (jogos incompletos) |
| 2000 | 23 | 23 | 34 | Lautoka | Nadroga | - | 0/2 | dois grupos de 5, semifinais e final |
| 2001 | 23 | 23 | 49 | Nadroga | Labasa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2002 | 22 | 23 | 34 | Lautoka | Nasinu | - | 2/0 | dois grupos de 5, semifinais e final (jogos incompletos: 1 sem resultado na RSSSF) |
| 2003 | 23 | 23 | 40 | Navua | Rewa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2004 | 23 | 23 | 49 | Ba FC | Suva | - | 2/0 | dois grupos de 5, semifinais e final |
| 2005 | 23 | 23 | 50 | Ba FC | Nadi | - | 2/0 | dois grupos de 5, semifinais e final |
| 2006 | 23 | 23 | 40 | Ba FC | Labasa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2007 | 23 | 23 | 72 | Ba FC | Labasa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2008 | 23 | 23 | 49 | Navua | Labasa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2009 | 23 | 23 | 43 | Navua | Lautoka | - | 1/1 | dois grupos de 5, semifinais e final |
| 2010 | 23 | 23 | 41 | Ba FC | Navua | - | 2/0 | dois grupos de 5, semifinais e final |
| 2011 | 20 | 23 | 31 | Rewa | Labasa | - | 2/0 | dois grupos de 5, semifinais e final (jogos incompletos: 3 sem resultado na RSSSF) |
| 2012 | 23 | 23 | 45 | Suva | Ba FC | - | 0/2 | dois grupos de 5, semifinais e final |
| 2013 | 15 | 16 | 33 | Nadi | Ba FC | Rewa | 2/0 | dois grupos de 4, semifinais, 3º lugar e final (jogos incompletos: 1 sem resultado na RSSSF) |
| 2014 | 16 | 16 | 40 | Nadi | Suva | Labasa | 2/0 | dois grupos de 4, semifinais, 3º lugar e final |
| 2015 | 16 | 16 | 50 | Labasa | Rewa | Lautoka | 2/0 | dois grupos de 4, semifinais, 3º lugar e final |
| 2016 | 15 | 15 | 33 | Nadi | Suva | - | 2/0 | dois grupos de 4, semifinais e final |
| 2017 | 15 | 15 | 46 | Rewa | Nadi | - | 2/0 | dois grupos de 4, semifinais e final |
| 2018 | 15 | 15 | 24 | Rewa | Labasa | - | 2/0 | dois grupos de 4, semifinais e final |
| 2019 | 16 | 16 | 69 | Nadi | Suva | Lautoka | 2/0 | dois grupos de 4, semifinais, 3º lugar e final |
| 2020 | 15 | 15 | 56 | Suva | Nadi | - | 2/0 | dois grupos de 4, semifinais e final |
| 2022 | 23 | 23 | 70 | Suva | Labasa | - | 2/0 | dois grupos de 5, semifinais e final |
| 2023 | 15 | 15 | 47 | Lautoka | Rewa | - | 2/0 | dois grupos de 4, semifinais e final |
| 2024 | 15 | 15 | 29 | Lautoka | Navua | - | 2/0 | dois grupos de 4, semifinais e final |
| 2025 | 15 | 15 | 24 | Labasa | Rewa | - | 2/0 | dois grupos de 4, semifinais e final |
| 2026 | 15 | 15 | 43 | Ba FC | Navua | - | 2/0 | dois grupos de 4, semifinais e final |

## Decisões

- 1991: primeira edição, em Ba; a RSSSF só tem as semifinais e a final.
- 1992: em Labasa, de 16 a 20 de abril; a RSSSF tem as tabelas dos grupos, sem os jogos.
- 1993: a RSSSF (lista de campeões) e a Wikipédia dão a final Nadroga 2-0 Tavua; a página da RSSSF de 1993 põe "Ba 1-0 Labasa" como final da FACT, jogo que deve ser de outro torneio (fica de fora).
- 1994: a final vem da lista de campeões da RSSSF (a Wikipédia confirma).
- 1997: título dividido entre Ba e Labasa (0-0 na final): co-campeões.
- 1999: final abandonada na prorrogação (o Lautoka saiu de campo com 2-1 para o Labasa); a taça foi dada ao Labasa.
- 2000: a RSSSF diz que os jogos tiveram um tempo só, salvo a final; as tabelas publicadas têm dúvidas nos pontos.
- 2009: jogos de 2 tempos de 30 minutos, prorrogação de 2x10 (RSSSF).
- 2010: a 1ª rodada (22 e 23 de maio) foi jogada antes do torneio na sede (Churchill Park, Lautoka).
- 2011: a RSSSF não tem o resultado de 3 jogos do grupo 2; as tabelas são "based on known results".
- 2013: a RSSSF não tem o resultado de Nadroga x Labasa; a final foi em 11 de julho, semanas depois das semifinais.
- 2020: em Suva e Labasa, em novembro e dezembro (a temporada atrasou pela covid); sem disputa de 3º lugar.
- Jogos em que a RSSSF diz só quem venceu ("bt", "lt") entram como vitória sem placar (`vit_m`/`vit_v`), com a observação; o empate sem placar ("drw") entra como "emp".
- Grafias erradas da RSSSF: "Nvua" = Navua, "Suwa" = Suva, "Drekati" = Dreketi, "Rew" = Rewa, "Nadi?" = Nadi.
- 2003: as duas tabelas da página se chamam "Pool A"; a segunda vira grupo B.

## Tabelas publicadas que não batem com os jogos

- 2000: as tabelas da página têm dúvidas marcadas pela própria RSSSF ("[7?]", "[9?]", "[0?]") e o placar Ba 1-0 Nadroga vem com "?? - probably Nadroga win"; Suva, Rewa, Nadroga e Ba não batem.
- 2009: o Lautoka aparece com 10 pontos, mas 2 vitórias e 2 empates dão 8 (erro de conta da tabela).
- 2012: grupo 1: a tabela conta Labasa x Tavua como vitória do Labasa (os jogos dão 0-0) e um gol a mais pró e contra para o Nadroga; grupo 2: a tabela conta Nadi 4-0 Savusavu (o placar "also reported") mas o Suva com 1 gol contra, e com 4-0 o Nadi não fecha; os jogos ficam como a página dá.

## Jogos sem resultado na RSSSF (ficam de fora)

- 2002: Nadi x Nasinu (fase de grupos, 2002-05-26)
- 2011: Lautoka x Savusavu (fase de grupos, 2011-06-09)
- 2011: Lautoka x Nadi (fase de grupos, 2011-06-10)
- 2011: Suva x Nadroga (fase de grupos, 2011-06-10)
- 2013: Nadroga x Labasa (fase de grupos, 2013-06-21)

## Conferência das finais (lista da RSSSF e Wikipédia)

- As 35 finais batem com a lista de campeões da RSSSF e as 34 com campeão único batem com a Wikipédia.

## O que não deu para coletar

- Os grupos de 1991, 1993 a 1999 (a RSSSF tem só o mata-mata, ou só a final) e os jogos dos grupos de 1992 (só as tabelas).
- Autores dos gols só em algumas finais (no `gols_texto`), sem minutos na maioria; cartões e público.
