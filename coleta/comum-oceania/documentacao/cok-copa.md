# Cook Islands Cup (`cok-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/cok-copa/pacote/`, do código `coleta/cok-copa/` e do relatório `docs/coleta/cok-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 45, de 1950 a 2026; 18 sem jogos.
- **Jogos:** 103 (96 com placar); **gols:** 387; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 8; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 45 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** A copa das Ilhas Cook (o Knock-Out Tournament da federação), entre os clubes da 1ª divisão de Rarotonga. 45 edições com campeão conhecido (1950, 1978-1985, 1991-2026); até 1997 só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Cook Islands Cup (cok-copa): o Knock-Out Tournament da federação das Ilhas Cook (CIFA), entre os clubes da 1ª divisão de
Rarotonga (as outras ilhas têm copas próprias). Grava o pacote em data/coleta/cok-copa/pacote/ e o relatório em
docs/coleta/cok-copa.md.

Escopo aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo: as 45 edições com campeão conhecido na lista da
RSSSF (1950, 1978-1985, 1991-2026; 1951-1977 e 1986-1990 sem campeão conhecido ficam de fora); anos só com o campeão
entram assim; finais "bt" como vitória sem placar ("vit_m"/"vit_v"); todo o mata-mata das páginas de temporada (a final de 2016 com os dois
jogos, o primeiro abandonado); temporada pelo ano da lista ("1998/99" como a RSSSF e a cok-1; a de 1999 teve a final em
29/01/2000, "officially 1999 edition"). Fora: a Air New Zealand Cup (pré-temporada), o Charity Shield, a copa da 2ª
divisão, as copas das outras ilhas, o National Football Championship e os Cook Islands Games. Clubes: os da cok-1
(coleta/cok-1/clubes_cok.py); o "Arorangi B" de 1998/99 é o "Puaikura B" da cok-1.

Fontes: RSSSF (cookcuphist e as páginas de temporada) e Wikipédia ("Cook Islands Cup": os campeões; "2025 Cook Islands
Cup": os jogos de 2025). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/cok-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (45): 1950, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998/99, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 4 | 25% | 0% | 0% | 0% | 25% | 0% | 0% | 0.0 |
| 2000s | 10 | 10 | 60% | 0% | 0% | 0% | 20% | 0% | 0% | 0.0 |
| 2010s | 10 | 54 | 74% | 0% | 0% | 6% | 6% | 0% | 0% | 0.0 |
| 2020s | 7 | 35 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1950 a 1997: sem a informação (só o campeão ou só a final)
- 1998/99: 4 clubes
- 1999 a 2005: sem a informação (só o campeão ou só a final)
- 2006: 6 clubes
- 2007 a 2009: sem a informação (só o campeão ou só a final)
- 2010 a 2011: 7 clubes
- 2012: 4 clubes
- 2013: 7 clubes
- 2014: 4 clubes
- 2015 a 2017: 7 clubes
- 2018 a 2026: 6 clubes

**Pontos por vitória:**

- 1950 a 2026: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1950 a 2026: Cook Islands Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1950 a 1997: só o campeão (lista da RSSSF)
- 1998/99: mata-mata, a partir de: semifinal
- 1999 a 2004: só a final
- 2005: só o campeão (lista da RSSSF)
- 2006: mata-mata, a partir de: quartas de final
- 2007: só a final
- 2008: só o campeão (lista da RSSSF)
- 2009: só a final
- 2010 a 2011: mata-mata, a partir de: quartas de final
- 2012: mata-mata, a partir de: semifinal
- 2013: mata-mata, a partir de: 1ª fase
- 2014: mata-mata, a partir de: semifinal
- 2015: mata-mata, a partir de: quartas de final
- 2016 a 2017: mata-mata, a partir de: 1ª fase
- 2018: mata-mata, a partir de: quartas de final
- 2019 a 2026: mata-mata, a partir de: 1ª fase

**Fases e grupos de cada edição com mais de uma fase:**

- 1998/99: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Quartas de final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: 1ª fase (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 27 edições
- só o campeão: 18 edições

**Observações das edições:**

- 1984: só o campeão: a RSSSF dá a final da copa (Titikaveka 6-1 Arorangi) igual à final da Round Cup (cok-1), sem data; parece o mesmo jogo, que fica só na cok-1 (D-169, 23/12/2026)
- 1985: o campeão aparece como Arorangi FC, hoje Puaikura (a RSSSF soma os títulos)
- 1998/99: a RSSSF chama a edição de "Cup 1998/99"; o Arorangi B (time reserva) jogou a semifinal
- 1999: "officially 1999 edition" (RSSSF); a final foi em 29/01/2000
- 2006: a RSSSF não tem as semifinais
- 2011: 3 jogos só com o vencedor ("bt"/"lt" na RSSSF)
- 2016: a final de 17/12 (16/12 na RSSSF) foi abandonada no 1º tempo (1-0) pelo mau tempo e repetida em 21/12
- 2018: o Titikaveka passou às semifinais como melhor perdedor das quartas
- 2025: a Wikipédia em inglês ("2025 Cook Islands Cup") dá outra 1ª fase (Puaikura 1-0 Titikaveka, Avatiu 1-2 Matavera) e o Puaikura na semifinal; vale a RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nikao Sokattak: 13
- Tupapa Maraerenga: 11
- Avatiu: 11
- Titikaveka: 3
- Puaikura: 3
- Takuvaine: 3
- Matavera: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1950 | Titikaveka | — |
| 1978 | Tupapa Maraerenga | — |
| 1979 | Titikaveka | — |
| 1980 | Matavera | — |
| 1981 | Avatiu | — |
| 1982 | Avatiu | — |
| 1983 | Nikao Sokattak | — |
| 1984 | Titikaveka | — |
| 1985 | Puaikura | — |
| 1991 | Takuvaine | — |
| 1992 | Avatiu | — |
| 1993 | Avatiu | — |
| 1994 | Avatiu | — |
| 1995 | Avatiu | — |
| 1996 | Avatiu | — |
| 1997 | Avatiu | — |
| 1998/99 | Avatiu | Tupapa Maraerenga |
| 1999 | Avatiu | Tupapa Maraerenga |
| 2000 | Avatiu | Nikao Sokattak |
| 2001 | Tupapa Maraerenga | Avatiu |
| 2002 | Nikao Sokattak | Tupapa Maraerenga |
| 2003 | Nikao Sokattak | Tupapa Maraerenga |
| 2004 | Tupapa Maraerenga | Nikao Sokattak |
| 2005 | Nikao Sokattak | — |
| 2006 | Takuvaine | Nikao Sokattak |
| 2007 | Nikao Sokattak | Tupapa Maraerenga |
| 2008 | Nikao Sokattak | — |
| 2009 | Tupapa Maraerenga | Nikao Sokattak |
| 2010 | Nikao Sokattak | Tupapa Maraerenga |
| 2011 | Nikao Sokattak | Tupapa Maraerenga |
| 2012 | Nikao Sokattak | Tupapa Maraerenga |
| 2013 | Tupapa Maraerenga | Puaikura |
| 2014 | Takuvaine | Tupapa Maraerenga |
| 2015 | Tupapa Maraerenga | Nikao Sokattak |
| 2016 | Puaikura | Avatiu |
| 2017 | Puaikura | Takuvaine |
| 2018 | Tupapa Maraerenga | Nikao Sokattak |
| 2019 | Tupapa Maraerenga | Nikao Sokattak |
| 2020 | Nikao Sokattak | Tupapa Maraerenga |
| 2021 | Nikao Sokattak | Tupapa Maraerenga |
| 2022 | Nikao Sokattak | Tupapa Maraerenga |
| 2023 | Tupapa Maraerenga | Puaikura |
| 2024 | Tupapa Maraerenga | Nikao Sokattak |
| 2025 | Tupapa Maraerenga | Nikao Sokattak |
| 2026 | Nikao Sokattak | Avatiu |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cok-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/cok-1/clubes_cok.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes das Ilhas Cook (cok-1): todos de Rarotonga; cada grafia da RSSSF vira um clube, com a vila (cidade)
e a ilha (região).

Decisões aprovadas pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol, federação):
- "Puaikura" = Arorangi FC (renomeado em 2013; a RSSSF soma os títulos: "Puaikura FC [includes Arorangi FC]"; em 2001 a
  página usa os dois nomes);
- "Nikao Sokattak" (Nikao, Sokattack, Sokattack Nikao, Nikao Sokattack);
- "Tupapa Maraerenga" (Tupapa, Tupapa FC);
- "Matavera" = Matavera-Ngatangiia (o nome desde 2019; mesmo código no ogol);
- Avatiu, Takuvaine, Titikaveka; "PTC Coconuts" (campeão de 1995) é clube à parte;
- times B: em 2000 a liga teve times A e B de Nikao, Avatiu e Arorangi; os A são o próprio clube, e os B entram como clubes à
  parte, só nesse ano ("Nikao Sokattak B", "Avatiu B", "Puaikura B").

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (18): 1950, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 2005, 2008.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A Cook Islands Cup (Knock-Out Tournament de Rarotonga): as 45 edições com campeão conhecido (1950, 1978-1985, 1991-2026); até 1997 só o campeão; 1998-2009 quase só a final; 2010-2026 o mata-mata (5 a 7 jogos por ano).
- 2025: a Wikipédia dá outra 1ª fase e uma semifinal diferente; vale a RSSSF. Clubes = os da cok-1 (o Arorangi B de 1998/99 é o Puaikura B).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cok-copa.md`):

- COKC-001 (media) C placares (semifinais) — 2011: Cook Islands News, "Sokattak and Tupapa head to cup final" (segunda-feira 12/12/2011): "Premier Men-Tupapa 5 vs Takuvaine 1" (Matavera School grounds) e "Premier Men-Nikao Sokattak 4 vs Titikaveka 0" (Victoria Park), jog
- COKC-002 (baixa) C W.O. (texto) — 1998/99; 2007; 2011: RSSSF cook99 ("Avatiu FC bt Tupapa FC"), cook07 ("Nikao Sokattak bt Tupapa"), cook2011 ("Titikaveka bt Arorangi"): bt = venceu, placar não conhecido; jogo disputado. É o defeito CIV1-014/LCA1-007, aqui em duas finais | S
- COKC-003 (media) C jogo repetido em duas competições — 1984: RSSSF cook84: "Round Cup (championship) ... Final: Titikaveka 6-1 Arorangi" e logo abaixo "Cup Final 1984: Titikaveka 6-1 Arorangi" (mesmo par, mesmo placar, sem data); o recado de fim de coleta (item 7) já desconfia que
- COKC-004 (baixa) C data (final abandonada) — 2016: Cook Islands News, 19/12/2016 ("Extreme wet weather on Saturday forced a decision on the referee to stop play in the 30th minute of the premier men's final between Puaikura and Avatiu") e 20/12/2016 ("abandoned after hea
- COKC-005 (baixa) C datas que faltam — 2013; 2017: Cook Islands News 09/12/2013 ("Puaikura, Tupapa in knockout cup final"): Puaikura 2-1 Nikao "on Saturday" (07/12/2013), Tupapa 5-0 Matavera "on Friday" (06/12/2013), final "on Saturday December 14"; 18/12/2017 ("Puaikura
- COKC-006 (baixa) D autor do gol — 2011: Cook Islands News 19/12/2011 ("Sokattak win KO Cup"): "a throw in by Kunda Tom found an unmarked Jonathon Rowe to nod the ball past Tupapa's goalkeeper"; Romeo Keu é o capitão citado depois. A RSSSF cook2011 dá [Romeo Ke
- COKC-007 (baixa) C data (final) — 2024: Cook Islands News, sexta-feira 20/12/2024 ("Tupapa-Maraerenga FC creates history"): "The final match of the 2024 CIFA Knockout Competition, played on Wednesday" (= 18/12/2024), placar e pênaltis iguais; a RSSSF cook2024 
- COKC-008 (baixa) B classificação (edições sem fase) — 1950-1997; 2000; 2001; 2004; 2005; 2008: regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha na classificação; a tuv-copa faz assim (2016, 2017, 2019, 2024); dentro da própria cok-copa as finais têm tratamento diferente conforme a 
- COKC-009 (baixa) A ficha gerada (documentação) — todas: coleta/comum-oceania/documentar.py, linhas 471 e 534 (PAIS[slug] -> coleta/<slug>/clubes_<sufixo>.py) | SUGESTÃO: pular a linha quando num_clubes/pontos_vitoria estão vazios; nas copas, ler a docstring do clubes_<pais>.p

## 10. Arquivos e comandos

Código em `coleta/cok-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Guarda em data/coleta/cok-copa/rsssf/ as páginas da RSSSF com a Cook Islands Cup (o Knock-Out Tournament de |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês o artigo "Cook Islands Cup" (lista de campeões) e o da edição de 2025 ("2025 Cook Islands |
| `importar.py` | Cook Islands Cup (cok-copa): o Knock-Out Tournament da federação das Ilhas Cook (CIFA), entre os clubes da 1ª divisão de |
| `ler.py` | Leitor da Cook Islands Cup (o Knock-Out Tournament de Rarotonga) nas páginas da RSSSF (data/coleta/cok-copa/rsssf/). |

- Fontes baixadas: `data/coleta/cok-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/cok-copa/pacote/`; relatório: `docs/coleta/cok-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cok-copa/baixar_rsssf.py
python coleta/cok-copa/baixar_wikipedia.py
python coleta/cok-copa/importar.py
python coleta/cok-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py cok-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

