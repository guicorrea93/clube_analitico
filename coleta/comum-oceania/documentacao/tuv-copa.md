# Independence Cup de Tuvalu (`tuv-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tuv-copa/pacote/`, do código `coleta/tuv-copa/` e do relatório `docs/coleta/tuv-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 28, de 1988 a 2024; 4 sem jogos.
- **Jogos:** 86 (84 com placar); **gols:** 333; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 8; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 28 edições; **tabelas publicadas guardadas para conferência:** 28 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** A copa do dia da independência de Tuvalu (1º de outubro), jogada em Funafuti desde 1988 pelos clubes que representam as ilhas; só a Divisão A (primeiros times). Desde 2020 os times jogam com o nome da ilha (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United, Nukulaelae = Manu Laeva...): aqui contam para o clube. Títulos pela lista da RSSSF, que separa as ilhas: Nauti 7, Lakena United 6, Tofaga 5, Manu Laeva 4, Vaitupu 2, Haapai 1, Nanumea 1, Nukulaelae 1, Tamanuku 1; somados por clube: Lakena United 7, Nauti 7, Tofaga 7, Manu Laeva 5, Ha'apai United 1, Tamanuku 1. Quase só finais; grupos e mata-mata em 2012, 2013 e 2020-2023.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Independence Cup de Tuvalu (tuv-copa): a copa de 1º de outubro (dia da independência), jogada em Funafuti desde 1988
pelos clubes que representam as ilhas. Grava o pacote em data/coleta/tuv-copa/pacote/ e o relatório em
docs/coleta/tuv-copa.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (fase 2 que ficou para trás; pontas soltas de 23/12, item 14):
- 28 edições, as da lista de copas da RSSSF (tablest/tuvalucuphist.html): 1988, 1990, 1998-2013 e 2015-2024; só a
  Divisão A (primeiros times);
- a) mapa próprio ilha = clube em todos os anos (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United,
  Nukulaelae = Manu Laeva, Nanumaga/Nanumanga = Ha'apai United, Nukufetau = Tamanuku, Nui = Vaoloa, Niutao = Niutao;
  "Manu Leava" = Manu Laeva), com os clubes e nomes da tuv-1; a contagem de títulos da lista (que separa "Vaitupu",
  "Nanumea", "Nukulaelae") vai na observação;
- b) o "Vaitupu" de 2015 = Tofaga, com a dúvida na observação (a NBT Cup de 2015 é de um "All White (Vaitupu)");
- c) 2018 só o lado "A" de Funafuti (os 4 jogos da 1ª rodada), campeão Manu Laeva; a "Overall Final" e as Outer Islands
  só na observação;
- d) 2023 só os grupos "Taulaga" (Funafuti); o "Outer Island" fora;
- e) "bt" (finais de 2020 e 2023) como resultado sem placar, igual à tuv-1; fora o 3º lugar de 2012 (sem placar), o
  "n/p" de 2021 e os grupos de 2022 (sem placar);
- f) datas só onde a página dá (nada de supor o 1º de outubro);
- g) final de 2022 2-0, com o "also reported 1-0" na observação;
- h) fora as copas dos B-Teams, das Outer Islands, a Overall e a Tutokotasi Cup (jogada na Nova Zelândia).

Fontes: RSSSF, a lista de copas (tuvalucuphist), a página de 2002 (tuvalucup02) e as páginas de temporada da tuv-1
(tuvalu2012, 2013, 2018, 2020-2023), copiadas para data/coleta/tuv-copa/rsssf/. Finais sem página: pela lista (o
vencedor à esquerda, sem data). Classificação calculada nas edições com grupos (fase alcançada; depois pontos, 3 por
vitória, saldo e gols pró); edições só com o campeão: uma linha.

Uso: python coleta/tuv-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 4.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (24): 1988, 1990, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2015, 2016, 2017, 2018, 2019, 2022, 2024.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 1 | 1 | 0% | 0% | 0% | 0% | 100% | 0% | 0% | 0.0 |
| 1990s | 3 | 3 | 0% | 0% | 0% | 0% | 100% | 0% | 0% | 0.0 |
| 2000s | 10 | 10 | 10% | 0% | 0% | 0% | 100% | 0% | 0% | 0.0 |
| 2010s | 9 | 31 | 90% | 0% | 13% | 97% | 100% | 0% | 0% | 0.0 |
| 2020s | 5 | 41 | 71% | 0% | 71% | 100% | 100% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1988 a 2011: sem a informação (só o campeão ou só a final)
- 2012: 8 clubes
- 2013: 6 clubes
- 2015 a 2017: sem a informação (só o campeão ou só a final)
- 2018: 8 clubes
- 2019: sem a informação (só o campeão ou só a final)
- 2020: 8 clubes
- 2021 a 2023: 7 clubes
- 2024: sem a informação (só o campeão ou só a final)

**Pontos por vitória:**

- 1988 a 2011: não se aplica (mata-mata ou sem tabela)
- 2012 a 2013: 3
- 2015 a 2017: não se aplica (mata-mata ou sem tabela)
- 2018: 3
- 2019: não se aplica (mata-mata ou sem tabela)
- 2020 a 2021: 3
- 2022: não se aplica (mata-mata ou sem tabela)
- 2023: 3
- 2024: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1988: Independence Cup <ano> (TATI tournament)
- 1990 a 2001: Independence Cup <ano>
- 2002: Independence Soccer Cup <ano>
- 2003 a 2011: Independence Cup <ano>
- 2012: Mackenzie Trading Independence Cup <ano>
- 2013 a 2017: Independence Cup <ano>
- 2018: MTL/Government Independence Cup <ano>
- 2019: Independence Cup <ano>
- 2020 a 2022: Independence Cup <ano> (Tutokotasi Tournament)
- 2023 a 2024: Independence Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1988 a 2011: só a final
- 2012: jogos incompletos (a disputa do 3º lugar sem placar): grupos e mata-mata, a partir de: fase de grupos
- 2013: grupos e mata-mata, a partir de: fase de grupos
- 2015: só a final
- 2016 a 2017: só o campeão (lista de copas da RSSSF)
- 2018: jogos incompletos (só a 1ª rodada dos grupos): grupos e mata-mata, a partir de: fase de grupos
- 2019: só o campeão (lista de copas da RSSSF)
- 2020 a 2021: grupos e mata-mata, a partir de: fase de grupos
- 2022: jogos incompletos (os grupos, sem placar, ficam de fora): mata-mata, a partir de: semifinal
- 2023: grupos e mata-mata, a partir de: fase de grupos
- 2024: só o campeão (lista de copas da RSSSF)

**Fases e grupos de cada edição com mais de uma fase:**

- 2012: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 23 edições
- lista de copas da RSSSF: 5 edições

**Observações das edições:**

- 1988: a 1ª edição, no 10º aniversário da independência ("TATI tournament"); só a final, pela lista de copas da RSSSF ("Manu Leava" = Manu Laeva)
- 1990: a 2ª edição; só a final, pela lista de copas da RSSSF; de 1991 a 1997 não houve futebol em Funafuti (obra no aeroporto)
- 1998: só a final, pela lista de copas da RSSSF (sem data)
- 1999: só a final, pela lista de copas da RSSSF (sem data)
- 2000: só a final, pela lista de copas da RSSSF (sem data)
- 2001: só a final, pela lista de copas da RSSSF (sem data)
- 2002: só a final (página tuvalucup02: "Lakena United A 2-0 Nanumanga A", em 1º de outubro)
- 2003: só a final, pela lista de copas da RSSSF (sem data)
- 2004: só a final, pela lista de copas da RSSSF (sem data)
- 2005: só a final, pela lista de copas da RSSSF (sem data)
- 2006: só a final, pela lista de copas da RSSSF (sem data)
- 2007: só a final, pela lista de copas da RSSSF (sem data)
- 2008: só a final, pela lista de copas da RSSSF (sem data)
- 2009: só a final, pela lista de copas da RSSSF (sem data)
- 2010: só a final, pela lista de copas da RSSSF (sem data)
- 2011: só a final, pela lista de copas da RSSSF (sem data)
- 2012: dois grupos de 4, semifinais e final; a disputa do 3º lugar (Lakena United x Manu Laeva, 29/09) está sem placar e fica de fora
- 2013: dois grupos de 3, semifinais e final
- 2015: só a final, pela lista de copas da RSSSF, que dá o campeão como "Vaitupu" (a ilha do Tofaga): contado como Tofaga; dúvida: a NBT Cup de 2015 foi de um "All White (Vaitupu)", que pode ser outro time da ilha
- 2016: só o campeão (lista de copas da RSSSF)
- 2017: só o campeão (lista de copas da RSSSF)
- 2018: a RSSSF tem só a 1ª rodada dos grupos do lado "A" de Funafuti (times de quem mora na capital); as rodadas 2 e 3, as semifinais (22/09) e a final (29/09) estão sem resultado; os grupos são os da tabela da RSSSF, que marca "Pool A?" e "Pool B?"; o Manu Laeva ganhou o lado de Funafuti e a "Overall Final" de 1º de outubro contra o campeão das ilhas de fora (Tamanuku, pela lista de copas); as Outer Islands e a final geral ficam de fora
- 2019: só o campeão (lista de copas da RSSSF)
- 2020: dois grupos de 4, semifinais e final; os times com o nome da ilha (Funafuti = Nauti, Vaitupu = Tofaga...); a final (10/10) só com o vencedor ("Vaitupu bt Nukulaelae"); a Divisão B fica de fora
- 2021: dois grupos (de 4 e de 3), semifinais e final; Nanumea x Funafuti (3ª rodada do grupo B) não foi jogado ("n/p") e fica de fora; a final pela página ("Funafuti 2-2 Nanumea, 3-4 pen"; a lista escreve ao contrário)
- 2022: os jogos dos grupos estão sem placar na RSSSF e ficam de fora; semifinais e final; a final 2-0, que a RSSSF diz ter sido noticiada também como 1-0
- 2023: só os grupos "Taulaga" (os times de Funafuti), semifinais e final (30/09, só o vencedor: "Haapai bt Tofaga"); o torneio "Outer Island" fica de fora
- 2024: só o campeão (lista de copas da RSSSF)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nauti: 7
- Tofaga: 7
- Lakena United: 7
- Manu Laeva: 5
- Tamanuku: 1
- Ha'apai United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1988 | Nauti | Manu Laeva |
| 1990 | Nauti | Manu Laeva |
| 1998 | Tofaga | Nauti |
| 1999 | Nauti | Niutao |
| 2000 | Lakena United | Niutao |
| 2001 | Lakena United | Ha'apai United |
| 2002 | Lakena United | Ha'apai United |
| 2003 | Nauti | Manu Laeva |
| 2004 | Lakena United | Nauti |
| 2005 | Tamanuku | Lakena United |
| 2006 | Tofaga | Manu Laeva |
| 2007 | Lakena United | Nauti |
| 2008 | Nauti | Tofaga |
| 2009 | Nauti | Tofaga |
| 2010 | Tofaga | Lakena United |
| 2011 | Manu Laeva | Tamanuku |
| 2012 | Tofaga | Nauti |
| 2013 | Tofaga | Nauti |
| 2015 | Tofaga | Manu Laeva |
| 2016 | Manu Laeva | — |
| 2017 | Nauti | — |
| 2018 | Manu Laeva | — |
| 2019 | Lakena United | — |
| 2020 | Tofaga | Manu Laeva |
| 2021 | Lakena United | Nauti |
| 2022 | Manu Laeva | Tofaga |
| 2023 | Ha'apai United | Tofaga |
| 2024 | Manu Laeva | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tuv-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras no próprio `coleta/tuv-copa/importar.py` (sem arquivo de clubes à parte; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
(sem docstring)
```

## 8. O que não deu para coletar

- **Edições sem jogos** (4): 2016, 2017, 2019, 2024.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A Independence Cup (só a Divisão A) pela lista de copas da RSSSF: 28 edições. Quase só finais: 1988-2011 e 2015 só com a final da lista, sem data e com mando desconhecido (salvo 2002); 2016, 2017, 2019 e 2024 só com o campeão.
- 2018 só com a 1ª rodada do lado 'A' de Funafuti (campeão Manu Laeva pela lista); grupos de 2022 e 3º lugar de 2012 sem placar; finais de 2020 e 2023 só com o vencedor ('bt').
- Ilha = clube em todos os anos (a lista separa 'Vaitupu', 'Nanumea' e 'Nukulaelae'); o 'Vaitupu' de 2015 contado como Tofaga, com dúvida (NBT Cup de 2015 do 'All White (Vaitupu)').
- Artilheiros de 2020 pela linha 'Topscorers' (5 gols), que não bate com os autores dos jogos (Kelesoma 6).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tuv-copa.md`):

- TUVC-001 (media) D artilheiros (D-75) — 2020: fonte única (D-75: artilheiro só com duas fontes que se conferem) e a própria página se contradiz: os autores dos jogos da tuvalu2020 dão Kelesoma 6 (19, 33 contra Nanumea; 48, 54 contra Nukufetau; 47, 62 contra Vaitupu 
- TUVC-002 (baixa) C W.O. (texto) — 2020; 2023: RSSSF tuvalu2020 "Final [Oct 10] Vaitupu bt Nukulaelae" e tuvalu2023 "Haapai bt Tofaga": vitória sem placar conhecido, finais disputadas | SUGESTÃO: o mesmo código de "vitória sem placar" do COKC-002, não "wo"; fonte: ht

## 10. Arquivos e comandos

Código em `coleta/tuv-copa/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Independence Cup de Tuvalu (tuv-copa): a copa de 1º de outubro (dia da independência), jogada em Funafuti desde 1988 |

- Fontes baixadas: `data/coleta/tuv-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tuv-copa/pacote/`; relatório: `docs/coleta/tuv-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tuv-copa/importar.py
python coleta/tuv-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tuv-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

