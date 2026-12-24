# Campeonato Kiribatiano (`kir-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/kir-1/pacote/`, do código `coleta/kir-1/` e do relatório `docs/coleta/kir-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 17, de 1984 a 2025; 8 sem jogos.
- **Jogos:** 433 (427 com placar); **gols:** 2079; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 53; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 17 edições; **tabelas publicadas guardadas para conferência:** 155 linhas.
- **No banco:** ainda não; **último commit do pacote:** 4fb09f4e.
- **Observação da competição:** O campeonato nacional de Kiribati (Te Runga, desde 1984): torneio entre as seleções das ilhas e dos conselhos de Tarawa, com grupos e mata-mata, parte dos Jogos Nacionais. Uma edição por título da lista da RSSSF (17). Em 2025 jogado por clubes.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Campeonato Kiribatiano (kir-1): o Te Runga, campeonato nacional de Kiribati (desde 1984), torneio entre as seleções das
ilhas e dos conselhos de Tarawa (Betio Town Council, Tarawa/Teinainano Urban Council, North Tarawa/Eutan Tarawa Council),
com grupos e mata-mata, parte dos Jogos Nacionais. Grava o pacote em data/coleta/kir-1/pacote/ e o relatório em
docs/coleta/kir-1.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: uma edição por título da lista de campeões da
RSSSF (tablesk/kirichamp.html): 17 edições, de 1984 a 2025; fora 2014 (campeão desconhecido na RSSSF; a Wikipédia dá o
Christmas, sem fonte) e os anos sem torneio; 2025 com os clubes como a página escreve (campeão DJ Joren Trading; a RSSSF o
conta como TUC); os vices e placares da Wikipédia de 1987 a 2009 (sem fonte) só na observação; todas as tabelas e jogos das
páginas de temporada. Times pelo nome da ilha ou do conselho (as siglas BTC, TUC e ETC por extenso; "Christmas" =
Kiritimati); os segundos times ("Tarawa Urban Council 2", "Arorae 2") à parte. Fora: a KIFF Pro League (2026, sem campeão
ainda), as copas de clubes de Tarawa (Tarawa Cup, BKL Cup, Tarawa Champions League) e os torneios de empresas.

Uso: python coleta/kir-1/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (10): 1984, 1987, 1995, 1996, 1997, 1999, 2000, 2002, 2009, 2019.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 2 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 4 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 5 | 144 | 100% | 0% | 50% | 0% | 100% | 0% | 0% | 0.0 |
| 2010s | 4 | 130 | 93% | 0% | 83% | 0% | 100% | 0% | 0% | 0.0 |
| 2020s | 2 | 158 | 100% | 0% | 0% | 0% | 100% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1984: 2 clubes
- 1987 a 2002: sem a informação (só o campeão ou só a final)
- 2004 a 2006: 23 clubes
- 2009: sem a informação (só o campeão ou só a final)
- 2010: 22 clubes
- 2013: 19 clubes
- 2017: 20 clubes
- 2019 a 2023: 23 clubes
- 2025: 26 clubes

**Pontos por vitória:**

- 1984 a 2002: não se aplica (mata-mata ou sem tabela)
- 2004 a 2006: 3
- 2009: não se aplica (mata-mata ou sem tabela)
- 2010 a 2025: 3

**Nome oficial:**

- 1984: Inter-Island Tournament <ano>
- 1987 a 2025: Te Runga <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1984: só a final
- 1987 a 2002: só o campeão (sem jogos nem tabela)
- 2004 a 2006: grupos e mata-mata
- 2009: só o campeão (sem jogos nem tabela)
- 2010: jogos incompletos: grupos e mata-mata
- 2013 a 2017: grupos e mata-mata
- 2019: jogos incompletos: grupos e mata-mata
- 2023 a 2025: grupos e mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2004: Fase de grupos (grupos, 4 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Fase de grupos (grupos, 4 grupos); Desempate (jogo repetido) (mata_mata, jogo_unico); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Fase de grupos (grupos, 4 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: Fase de grupos (grupos, 4 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: Fase de grupos (grupos, 4 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Fase de grupos (grupos, 4 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 9 edições
- calculada: 8 edições

**Observações das edições:**

- 1984: o primeiro torneio nacional ("Inter-Island Tournament"); a RSSSF tem só a final
- 1987: a Wikipédia dá a final contra Abemama 1-0 (sem fonte)
- 1995: a Wikipédia dá a final contra Marakei 2-1 (sem fonte)
- 1996: a Wikipédia dá a final contra Banaba 5-1 (sem fonte)
- 1997: a Wikipédia dá a final contra Christmas 4-3 (sem fonte)
- 1999: a Wikipédia dá a final contra Kuria 3-0 (sem fonte)
- 2000: a Wikipédia dá a final contra North Tarawa 1-0 (sem fonte)
- 2002: a Wikipédia dá a final contra Nikunau 3-2 (sem fonte)
- 2004: o primeiro desde 2002; 4 grupos, oitavas, quartas, semifinais, 3º lugar e final
- 2006: 22 conselhos das ilhas; o Tarawa Urban Council mandou dois times (1 = Toyota, 2 = Flying Tigers)
- 2009: a Wikipédia dá a final contra "Temana Team" 2-1 (sem fonte)
- 2025: jogado por clubes com nome de patrocinador; a RSSSF conta o DJ Joren Trading como Tarawa Urban Council (TUC) e o SB Rainbow como Betio Town Council (BTC), mas no mesmo torneio há um "Teinainano Urban Council FC" à parte: aqui ficam os clubes como a página escreve

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Betio Town Council: 6
- Makin: 3
- Tarawa Urban Council: 3
- South Tarawa: 1
- Onotoa: 1
- Arorae: 1
- Nonouti: 1
- DJ Joren Trading: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1984 | South Tarawa | Abaiang |
| 1987 | Makin | — |
| 1995 | Betio Town Council | — |
| 1996 | Tarawa Urban Council | — |
| 1997 | Tarawa Urban Council | — |
| 1999 | Betio Town Council | — |
| 2000 | Onotoa | — |
| 2002 | Arorae | — |
| 2004 | Tarawa Urban Council | Betio Town Council |
| 2006 | Betio Town Council | Tarawa Urban Council |
| 2009 | Betio Town Council | — |
| 2010 | Makin | Marakei |
| 2013 | Makin | Butaritari |
| 2017 | Nonouti | Aranuka |
| 2019 | Betio Town Council | Tarawa Urban Council |
| 2023 | Betio Town Council | Nonouti |
| 2025 | DJ Joren Trading | SB Rainbow |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/kir-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras no próprio `coleta/kir-1/importar.py` (sem arquivo de clubes à parte; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
(sem docstring)
```

## 8. O que não deu para coletar

- **Edições sem jogos** (8): 1987, 1995, 1996, 1997, 1999, 2000, 2002, 2009.
- **Décadas com menos da metade dos gols com autor:** 1980s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- O Te Runga (campeonato nacional, desde 1984): torneio entre seleções das ilhas e dos conselhos de Tarawa, grupos e mata-mata; uma edição por título da lista da RSSSF (17); fora 2014 (campeão desconhecido; a Wikipédia dá o Christmas).
- Jogos completos em 2004, 2006, 2013, 2017, 2023 e 2025; parciais em 2010 e 2019 (grupos sem placar); só o campeão (ou a final de 1984) nos outros anos. 2025 jogado por clubes: campeão o DJ Joren Trading (a RSSSF conta como TUC).
- Os vices da Wikipédia de 1987-2009 (sem fonte) só na observação. A KIFF Pro League (2026) fica de fora até ter campeão.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/kir-1.md`):

- KIR1-001 (alta) B classificação / C W.O. — 2006, 2017, 2023, 2025: a RSSSF dá o vencedor e às vezes o placar dado: kiri2017 "Abemama w/o Butaritari [Butaritari dns]" (o Abemama é o 3º); kiri06 "Makin w/o Nikunau" (a tabela do grupo conta a vitória do Makin); kiri2023 "Maiana awd Kiritim
- KIR1-002 (media) C jogos que faltam — 2006: kiri06: "Tarawa Urban Council 1 19-2 (!)   Tabiteuea South" e "Betio Town Council     26-4 (!)   Teraina"; as tabelas dos grupos contam os dois jogos (TUC 1 42-5; BTC 41-11; Tabiteuea South 7-42; Teraina 8-48). O "(!)" d
- KIR1-003 (media) C jogo repetido — 2006: kiri06 põe o jogo num bloco à parte, ""Rematches" [Sep 2]"; a tabela final do grupo C (Makin 5 4 0 1 22-7) não conta o 9-1 | SUGESTÃO: fase própria que comece por "Desempate" (fora da tabela, regra 2.2 do plano) ou só na
- KIR1-004 (media) B classificação incompleta — 2010, 2019: kiri2010 tem as tabelas finais dos 4 grupos com os 22 times (V, E, D e pontos; algumas linhas sem os gols: o leitor comum não lê linha sem gols); kiri2019 lista os 23 participantes dos 4 grupos (sem placares) | SUGESTÃO:
- KIR1-005 (media) F aviso de edição incompleta — 2010, 2019: o painel só marca a edição como incompleta com formato que COMEÇA por "jogos incompletos" (gerar_dashboard_v2.py, coluna incompleta; plano de coleta, "Fonte fraca") | SUGESTÃO: "jogos incompletos: grupos e mata-mata"; me
- KIR1-006 (media) E identidade 2025 / decisão — 2025: kiri2025: "NB: both finalists from Tarawa atoll; DJ Joren Trading = Tarawa Urban Council = TUC; SB Rainbow = Betio Town Council = BTC"; o DJ Joren é o "formerly Lyke It", clube de Tarawa; o Teinainano Urban Council FC é 
- KIR1-007 (baixa) B pontuação — 1984, 2010, 2019: as tabelas de kiri2010 usam 3-1-0 (Marakei 4 1 0 = 13); as outras edições com jogos têm 3 no pacote | SUGESTÃO: pontos_vitoria 3 em 2010 e 2019 (1984 só a final: pode ficar vazio); mexer em: coleta/kir-1/importar.py (edi
- KIR1-008 (baixa) C data herdada — 2013: kiri2013: "Semifinals [Oct 3]" e depois "Third Place Match" sem data; a final é "[Oct 5]" | SUGESTÃO: 3º lugar sem data, com "data desconhecida (entre 03 e 05/10)" na observação; mexer em: coleta/kir-1/importar.py (CORRI
- KIR1-009 (baixa) C W.O. que não houve — 2006, 2013: kiri06 "Tarawa Urban Council 2  bt  Butaritari"; kiri2013 "Betio Town Council  bt  Arorae": vitória sem placar, não W.O. (CIV1-014, LCA1-007; o mesmo na tuv-1) | SUGESTÃO: o mesmo tratamento do TUV1-003; mexer em: coleta
- KIR1-010 (baixa) C notas perdidas — 2004, 2013, 2019, 2025: a RSSSF diz: 2004 "[by default]"; 2013 "[result inferred from footage]"; 2019 "[Makin on pen]" (o jogo fica empatado sem quem passou); 2025 "[as reported on match sheet; included as 5-3 in reported standings]" e "...as 7

## 10. Arquivos e comandos

Código em `coleta/kir-1/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Campeonato Kiribatiano (kir-1): o Te Runga, campeonato nacional de Kiribati (desde 1984), torneio entre as seleções das |

- Fontes baixadas: `data/coleta/kir-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/kir-1/pacote/`; relatório: `docs/coleta/kir-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/kir-1/importar.py
python coleta/kir-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py kir-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

