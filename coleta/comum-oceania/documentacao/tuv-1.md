# Campeonato Tuvaluano (`tuv-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tuv-1/pacote/`, do código `coleta/tuv-1/` e do relatório `docs/coleta/tuv-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1980 a 2026; 23 sem jogos.
- **Jogos:** 183 (170 com placar); **gols:** 811; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 13; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 75 linhas.
- **No banco:** ainda não; **último commit do pacote:** 4fb09f4e.
- **Observação da competição:** 1ª divisão de Tuvalu (não filiado à OFC nem à FIFA): o torneio de liga de 1980 a 1990 e a A-Division desde 2001, jogada em Funafuti por clubes que representam as ilhas (Nauti = Funafuti, Tofaga = Vaitupu...). Uma edição por título da lista da RSSSF; jogos completos em 2011-2014, 2020 e 2023.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Campeonato Tuvaluano (tuv-1): a 1ª divisão de Tuvalu (o torneio de liga de 1980 a 1990 e a A-Division desde 2001, hoje
"TNPF League Division A"), jogada em Funafuti por clubes que representam as ilhas. Grava o pacote em
data/coleta/tuv-1/pacote/ e o relatório em docs/coleta/tuv-1.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por título da lista de campeões da
RSSSF (tablest/tuvaluchamp.html): 1980-1990 e 2001-2023 e 2026 (35 edições); fora 1991-1997 (não houve: obra no aeroporto),
1998-2000 e 2024-2025 (campeão desconhecido; a "liga" de 2024 que a Wikipédia conta foi jogada na Nova Zelândia pela
comunidade tuvaluana); 2017 e 2018 pela RSSSF (Manu Laeva e a seleção de Tuvalu; a Wikipédia põe o Manu Laeva em 2018 e o
título de 2017 pode ser dos Tuvalu Games), com a dúvida na observação. Todas as tabelas e jogos das páginas de temporada;
Wikipédia para conferir o campeão. Clubes: o de cada ilha; os segundos times da 1ª divisão (Nauti A2, Tofaga A2, Lakena
United A2) são clubes à parte, e o "A1" é o próprio clube; "Destroyer" (2026) = Niutao; "Nui" = Vaoloa; em 2005 e 2006 a
RSSSF escreve o atol ("Funafuti" = Nauti, "Nanumea" = Lakena United, "Vaitupu" = Tofaga, "Nukufetau" = Tamanuku,
"Nanumaga" = Ha'apai United, "Nui" = Vaoloa). Fora: as divisões B e C, as copas (Independence, NBT, Christmas, Knock-Out),
os Tuvalu Games e os torneios na Nova Zelândia.

Uso: python coleta/tuv-1/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 9.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (26): 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 2001, 2002, 2003, 2004, 2006, 2007, 2008, 2009, 2010, 2015, 2016, 2017, 2018, 2022, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 9 | 89% | 0% | 89% | 0% | 100% | 0% | 0% | 0.0 |
| 2010s | 10 | 100 | 75% | 0% | 100% | 100% | 100% | 0% | 0% | 0.0 |
| 2020s | 5 | 74 | 76% | 0% | 84% | 100% | 100% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1980 a 2004: sem a informação (só o campeão ou só a final)
- 2005: 8 clubes
- 2006 a 2010: sem a informação (só o campeão ou só a final)
- 2011: 7 clubes
- 2012: 8 clubes
- 2013: 6 clubes
- 2014: 8 clubes
- 2015 a 2018: sem a informação (só o campeão ou só a final)
- 2019: 9 clubes
- 2020 a 2021: 8 clubes
- 2022: sem a informação (só o campeão ou só a final)
- 2023: 6 clubes
- 2026: 7 clubes

**Pontos por vitória:**

- 1980 a 2004: não se aplica (mata-mata ou sem tabela)
- 2005: 3
- 2006 a 2010: não se aplica (mata-mata ou sem tabela)
- 2011 a 2014: 3
- 2015 a 2018: não se aplica (mata-mata ou sem tabela)
- 2019 a 2021: 3
- 2022: não se aplica (mata-mata ou sem tabela)
- 2023 a 2026: 3

**Nome oficial:**

- 1980 a 1990: League Tournament <ano>
- 2001 a 2006: A-Division <ano>
- 2007: TNPF Soccer League <ano>
- 2008: Premier League <ano>
- 2009: A-Division <ano>
- 2010: Funafuti League <ano>
- 2011 a 2023: A-Division <ano>
- 2026: TNPF League Division A <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1980 a 2004: só o campeão (sem jogos nem tabela)
- 2005: jogos incompletos: pontos corridos (turno único); 3 pontos por vitória
- 2006: jogos incompletos (só a final): dois grupos e final
- 2007 a 2010: só o campeão (sem jogos nem tabela)
- 2011 a 2014: pontos corridos (turno único); 3 pontos por vitória
- 2015 a 2018: só o campeão (sem jogos nem tabela)
- 2019: jogos incompletos: pontos corridos (turno único); 3 pontos por vitória
- 2020: pontos corridos (turno único); 3 pontos por vitória
- 2021 a 2022: jogos incompletos: pontos corridos (turno único); 3 pontos por vitória
- 2023: pontos corridos (turno único); 3 pontos por vitória
- 2026: jogos incompletos: pontos corridos (turno único); 3 pontos por vitória

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 25 edições
- tabela da RSSSF: 10 edições

**Observações das edições:**

- 1980: o primeiro torneio de liga (RSSSF)
- 2005: a RSSSF dá os times pelo atol ("Funafuti A" = Nauti) e só as rodadas 5 e 7
- 2006: dois grupos ("Poolo") e final; a RSSSF tem só a final (Lakena United bt Nukufetau A, isto é, o Tamanuku)
- 2017: a RSSSF dá o Manu Laeva, mas a página de 2017 só tem os Tuvalu Games (que o Manu Laeva ganhou): o título pode ser dos Jogos
- 2018: a RSSSF dá a seleção de Tuvalu ("Tuvalu National Football Team") como campeã; a Wikipédia dá o Manu Laeva, que ganhou a Independence Cup de 2018 (a página da RSSSF só tem essa copa)
- 2019: a tabela é a da 8ª rodada: a 9ª não tem resultados
- 2021: a tabela é a de 11/04 (depois da 6ª rodada); da 7ª rodada só se conhece Tofaga 6-0 Vaoloa; muitos jogos sem placar
- 2022: a RSSSF tem só 3 resultados
- 2026: a tabela final só com o saldo de gols; das rodadas 5 a 7 só se sabe quem venceu

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nauti: 27
- Niutao: 3
- Lakena United: 2
- Manu Laeva: 1
- Tuvalu (seleção): 1
- Tofaga: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1980 | Nauti | — |
| 1981 | Nauti | — |
| 1982 | Nauti | — |
| 1983 | Nauti | — |
| 1984 | Nauti | — |
| 1985 | Nauti | — |
| 1986 | Nauti | — |
| 1987 | Nauti | — |
| 1988 | Nauti | — |
| 1989 | Nauti | — |
| 1990 | Nauti | — |
| 2001 | Niutao | — |
| 2002 | Niutao | — |
| 2003 | Niutao | — |
| 2004 | Lakena United | — |
| 2005 | Nauti | Lakena United |
| 2006 | Lakena United | — |
| 2007 | Nauti | — |
| 2008 | Nauti | — |
| 2009 | Nauti | — |
| 2010 | Nauti | — |
| 2011 | Nauti | Tofaga |
| 2012 | Nauti | Tamanuku |
| 2013 | Nauti | Tofaga |
| 2014 | Nauti | Tofaga |
| 2015 | Nauti | — |
| 2016 | Nauti | — |
| 2017 | Manu Laeva | — |
| 2018 | Tuvalu (seleção) | — |
| 2019 | Nauti | Tofaga |
| 2020 | Nauti | Tofaga |
| 2021 | Tofaga | Nauti |
| 2022 | Nauti | — |
| 2023 | Nauti | Tofaga |
| 2026 | Nauti | Lakena United |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tuv-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras no próprio `coleta/tuv-1/importar.py` (sem arquivo de clubes à parte; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
(sem docstring)
```

## 8. O que não deu para coletar

- **Edições sem jogos** (23): 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 2001, 2002, 2003, 2004, 2007, 2008, 2009, 2010, 2015, 2016, 2017, 2018.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Uma edição por título da lista da RSSSF: 1980-1990 e 2001-2023 e 2026 (35); fora 1991-97 (não houve), 1998-2000 e 2024-25 (campeão desconhecido; a liga de 2024 da Wikipédia foi jogada na Nova Zelândia).
- Jogos completos em 2011-2014, 2020 e 2023; parciais em 2005, 2006, 2019, 2021, 2022 e 2026 (2026: tabela só com o saldo); só o campeão nos outros anos. 2017 (Manu Laeva) e 2018 (a seleção de Tuvalu) pela RSSSF, com a dúvida.
- Clubes pela ilha; os segundos times da 1ª divisão (Nauti A2, Tofaga A2, Lakena United A2) à parte; Destroyer = Niutao; Nui = Vaoloa; 2005-2006 com os nomes dos atóis.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tuv-1.md`):

- TUV1-001 (media) F aviso de edição incompleta — 2005, 2006, 2019, 2021, 2022, 2026: o plano de coleta manda o formato COMEÇAR por "jogos incompletos"; o painel só marca a edição como incompleta com formato LIKE 'jogos incompletos%' (gerar_dashboard_v2.py, coluna incompleta): as 6 edições entrariam sem o
- TUV1-002 (media) D artilheiros (D-75) — 2019: RSSSF tuvalu2019 ("Topscorers: 15 James Lepaio (Tofaga A1) ...") e Wikipédia en ("Top goalscorers by season": 2019 James Lepaio, Tofaga, 15): duas fontes que se conferem (como o LCA1-002). A de 2020 da Wikipédia (Hosea S
- TUV1-003 (baixa) C W.O. que não houve — 2006, 2022, 2026: a RSSSF diz só "bt" (venceu, placar desconhecido); não houve W.O. (é o CIV1-014 / LCA1-007). A tga-1 deixa esses jogos de fora e a kir-1 também os grava como W.O.: a Oceania trata o "bt" de dois jeitos | SUGESTÃO: um cód
- TUV1-004 (baixa) C observação — 2012: o clube que faltou é o Nui/Vaoloa nos 5 (o placar dado é sempre contra ele) | SUGESTÃO: "W.O.: o Vaoloa não compareceu"; mexer em: coleta/tuv-1/importar.py, linha 145 (o nome da nota não é casado)

## 10. Arquivos e comandos

Código em `coleta/tuv-1/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Campeonato Tuvaluano (tuv-1): a 1ª divisão de Tuvalu (o torneio de liga de 1980 a 1990 e a A-Division desde 2001, hoje |

- Fontes baixadas: `data/coleta/tuv-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tuv-1/pacote/`; relatório: `docs/coleta/tuv-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tuv-1/importar.py
python coleta/tuv-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tuv-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

