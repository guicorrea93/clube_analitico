# Fiji FA Cup Tournament (`fij-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/fij-copa/pacote/`, do código `coleta/fij-copa/` e do relatório `docs/coleta/fij-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1991 a 2026; 0 sem jogos.
- **Jogos:** 518 (514 com placar); **gols:** 1175; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 14; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 246 linhas.
- **No banco:** sim; **último commit do pacote:** e3b124fb2.
- **Observação da competição:** A copa nacional de Fiji (Fiji FA Cup Tournament, ou FF Cup), desde 1991, entre os distritos da 1ª divisão: um torneio de poucos dias numa sede só, com dois grupos, semifinais e final. Não houve em 2021 (covid); em 1997 o título foi dividido entre Ba e Labasa.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
FACT, Fiji FA Cup Tournament (fij-copa): a copa nacional de Fiji, desde 1991, entre os distritos da 1ª divisão (os
mesmos times da fij-1), num torneio de poucos dias numa sede só: dois grupos (de 5 até 2013, de 4 desde então),
semifinais e final (às vezes 3º lugar). Grava o pacote em data/coleta/fij-copa/pacote/ e o relatório em
docs/coleta/fij-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: a FACT de 1991 a 2026 (35 edições; não houve
em 2021, pela covid). Ficam para a fase 4 (outros torneios nacionais) o Inter-District Championship (IDC, desde 1938), a
Battle of the Giants (desde 1978), a Champions versus Champions (supercopa) e o National Club Championship. 1997: título
dividido entre Ba e Labasa (0-0 na final): co-campeões, sem vice (plano de coleta, "Título dividido"). Clubes com os
nomes da fij-1 (coleta/fij-1/clubes_fij.py).

Fontes: RSSSF (páginas de temporada fiji91 a fiji2026: os jogos; fijicuphist: a lista de finais) e Wikipédia ("Fiji FA
Cup Tournament": as finais, para conferir). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo
e gols pró), como nas outras copas.

Uso: python coleta/fij-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2000, 2009, 2012.
- **Edições sem tabela para conferir** (9): 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999.
- **Edições com menos jogos que o esperado:** 1992 (3 de 23), 2002 (22 de 23), 2011 (20 de 23), 2013 (15 de 16).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 9 | 17 | 12% | 0% | 0% | 12% | 29% | 0% | 0% | 0.0 |
| 2000s | 10 | 229 | 90% | 0% | 9% | 30% | 70% | 0% | 0% | 0.0 |
| 2010s | 10 | 174 | 100% | 0% | 60% | 44% | 53% | 0% | 0% | 0.0 |
| 2020s | 6 | 98 | 100% | 0% | 69% | 80% | 80% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991: sem a informação (só o campeão ou só a final)
- 1992: 10 clubes
- 1993 a 1999: sem a informação (só o campeão ou só a final)
- 2000 a 2012: 10 clubes
- 2013 a 2020: 8 clubes
- 2022: 10 clubes
- 2023 a 2026: 8 clubes

**Pontos por vitória:**

- 1991: não se aplica (mata-mata ou sem tabela)
- 1992: 3
- 1993 a 1999: não se aplica (mata-mata ou sem tabela)
- 2000 a 2026: 3

**Nome oficial:**

- 1991 a 2026: Fiji FA Cup Tournament <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1991: jogos incompletos: só as semifinais e a final
- 1992: jogos incompletos (só as tabelas dos grupos): dois grupos de 5, semifinais e final
- 1993 a 1994: só a final (da lista de campeões da RSSSF)
- 1995 a 1996: jogos incompletos: só a final
- 1997: jogos incompletos: só as semifinais e a final
- 1998: jogos incompletos: só a final
- 1999: jogos incompletos: só as semifinais e a final
- 2000 a 2001: dois grupos de 5, semifinais e final
- 2002: jogos incompletos (1 sem resultado na RSSSF): dois grupos de 5, semifinais e final
- 2003 a 2010: dois grupos de 5, semifinais e final
- 2011: jogos incompletos (3 sem resultado na RSSSF): dois grupos de 5, semifinais e final
- 2012: dois grupos de 5, semifinais e final
- 2013: jogos incompletos (1 sem resultado na RSSSF): dois grupos de 4, semifinais, 3º lugar e final
- 2014 a 2015: dois grupos de 4, semifinais, 3º lugar e final
- 2016 a 2018: dois grupos de 4, semifinais e final
- 2019: dois grupos de 4, semifinais, 3º lugar e final
- 2020: dois grupos de 4, semifinais e final
- 2022: dois grupos de 5, semifinais e final
- 2023 a 2026: dois grupos de 4, semifinais e final

**Fases e grupos de cada edição com mais de uma fase:**

- 1991: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1992: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 35 edições

**Observações das edições:**

- 1991: primeira edição, em Ba; a RSSSF só tem as semifinais e a final
- 1992: em Labasa, de 16 a 20 de abril; a RSSSF tem as tabelas dos grupos, sem os jogos
- 1993: a RSSSF (lista de campeões) e a Wikipédia dão a final Nadroga 2-0 Tavua; a página da RSSSF de 1993 põe "Ba 1-0 Labasa" como final da FACT, jogo que deve ser de outro torneio (fica de fora)
- 1994: a final vem da lista de campeões da RSSSF (a Wikipédia confirma)
- 1997: título dividido entre Ba e Labasa (0-0 na final): co-campeões
- 1999: final abandonada na prorrogação (o Lautoka saiu de campo com 2-1 para o Labasa); a taça foi dada ao Labasa
- 2000: a RSSSF diz que os jogos tiveram um tempo só, salvo a final; as tabelas publicadas têm dúvidas nos pontos
- 2009: jogos de 2 tempos de 30 minutos, prorrogação de 2x10 (RSSSF)
- 2010: a 1ª rodada (22 e 23 de maio) foi jogada antes do torneio na sede (Churchill Park, Lautoka)
- 2011: a RSSSF não tem o resultado de 3 jogos do grupo 2; as tabelas são "based on known results"
- 2013: a RSSSF não tem o resultado de Nadroga x Labasa; a final foi em 11 de julho, semanas depois das semifinais
- 2020: em Suva e Labasa, em novembro e dezembro (a temporada atrasou pela covid); sem disputa de 3º lugar

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Ba FC: 9
- Nadi: 5
- Labasa: 4
- Suva: 4
- Lautoka: 4
- Navua: 3
- Rewa: 3
- Nadroga: 2
- Tavua: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1991 | Ba FC | Labasa |
| 1992 | Labasa | Nadroga |
| 1993 | Nadroga | Tavua |
| 1994 | Tavua | Suva |
| 1995 | Suva | Labasa |
| 1996 | Nadi | Lautoka |
| 1997 | Ba FC | — |
| 1998 | Ba FC | Nadi |
| 1999 | Labasa | Lautoka |
| 2000 | Lautoka | Nadroga |
| 2001 | Nadroga | Labasa |
| 2002 | Lautoka | Nasinu |
| 2003 | Navua | Rewa |
| 2004 | Ba FC | Suva |
| 2005 | Ba FC | Nadi |
| 2006 | Ba FC | Labasa |
| 2007 | Ba FC | Labasa |
| 2008 | Navua | Labasa |
| 2009 | Navua | Lautoka |
| 2010 | Ba FC | Navua |
| 2011 | Rewa | Labasa |
| 2012 | Suva | Ba FC |
| 2013 | Nadi | Ba FC |
| 2014 | Nadi | Suva |
| 2015 | Labasa | Rewa |
| 2016 | Nadi | Suva |
| 2017 | Rewa | Nadi |
| 2018 | Rewa | Labasa |
| 2019 | Nadi | Suva |
| 2020 | Suva | Nadi |
| 2022 | Suva | Labasa |
| 2023 | Lautoka | Rewa |
| 2024 | Lautoka | Navua |
| 2025 | Labasa | Rewa |
| 2026 | Ba FC | Navua |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/fij-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/fij-1/clubes_fij.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos times de Fiji (fij-1): os times da liga são as associações dos distritos; cada grafia vira um time, com
cidade e ilha (região).

Decisões aprovadas pelo Guilherme em 24/11/2026 (pesquisa em docs/coleta/fij-1.md):
- nome do distrito puro, como a RSSSF e a própria liga escrevem ("Nadi", "Lautoka", "Rewa", "Tailevu Naitasiri"...); só o
  "Ba FC" leva o "FC" (o nome curto demais se confunde com outras coisas, como a sigla da Bahia);
- nenhum distrito mudou de identidade: "FC", "FA" e "Football Association" são formas do mesmo nome; "Tailevu-Naitasiri",
  "Tailevu/Naitasiri" = Tailevu Naitasiri; Tailevu North (Northland Tailevu) é outro time e não jogou a 1ª divisão;
- seleções de base que jogaram a liga: "Fiji Olympians" (a seleção olímpica: um time só, 1998-2006, como "Olympians",
  "U-21", "U-23" ou "Fiji U-20" nas páginas), "Fiji U-20" (2010) e "Fiji Youth Teams" (2011: a RSSSF soma numa linha a
  campanha de várias seleções de base).

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A FACT (Fiji FA Cup Tournament), 1991-2026, sem 2021 (covid); fora o IDC, a Battle of the Giants, a supercopa e o National Club Championship (fase 4).
- 1991, 1995-1999: só o mata-mata ou só a final na RSSSF; 1992: grupos só pela tabela; 1993 e 1994: só a final, da lista de campeões (a página de 1993 põe outra final, Ba 1-0 Labasa, que fica de fora).
- 5 jogos sem resultado na RSSSF (2002, 2011, 2013) ficam de fora; tabelas publicadas que não batem com os jogos em 2000, 2009 e 2012 (erros da página). 1997: título dividido (co-campeões Ba e Labasa).
- Autores dos gols só em algumas finais; cartões e público não coletados. Clubes = os da fij-1 (clubes_fij.py).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/fij-copa.md`):

- RC5-472 (baixa) C datas (semifinal com dia de fonte independente; final fora do intervalo) — 2001: Fiji Times, 'Work takes Stallions home', 'Published in The Fiji Times on Tuesday, May 29, 2001': a semifinal Nadroga 1-0 Lautoka (gol de William Work, 42') foi 'yesterday' (segunda, 28/05/2001) em Lawaqa Park, e o Nadrog
- RC5-473 (baixa) C jogos (placar diferente entre duas fontes sem a divergência escrita) — 2004: A coleta diz que o site da Fiji FA (fijifootball.com no Internet Archive) dá Navua 0-2 Labasa, Lautoka 1-1 Rewa e Nadi 2-2 Nasinu (pedidos-oceania 30/12); sem 3ª fonte (a busca da revisão achou só a RSSSF; a Fiji Times d

## 10. Arquivos e comandos

Código em `coleta/fij-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Guarda em data/coleta/fij-copa/rsssf/ as páginas da RSSSF com a FACT (Fiji FA Cup Tournament): a lista de campeões |
| `baixar_wikipedia.py` | Baixa o wikitexto do artigo "Fiji FA Cup Tournament" da Wikipédia em inglês (lista de finais, com a sede) para |
| `importar.py` | FACT, Fiji FA Cup Tournament (fij-copa): a copa nacional de Fiji, desde 1991, entre os distritos da 1ª divisão (os |
| `ler.py` | Leitor da FACT (Fiji FA Cup Tournament) nas páginas de temporada da RSSSF (data/coleta/fij-copa/rsssf/). |

- Fontes baixadas: `data/coleta/fij-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/fij-copa/pacote/`; relatório: `docs/coleta/fij-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/fij-copa/baixar_rsssf.py
python coleta/fij-copa/baixar_wikipedia.py
python coleta/fij-copa/importar.py
python coleta/fij-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py fij-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

