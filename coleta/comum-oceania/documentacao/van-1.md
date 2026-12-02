# Campeonato Vanuatuense (`van-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/van-1/pacote/`, do código `coleta/van-1/` e do relatório `docs/coleta/van-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 16, de 2010 a 2026; 2 sem jogos.
- **Jogos:** 259 (259 com placar); **gols:** 1230; **gols com autor:** 57 (5%); **cartões:** 0.
- **Clubes:** 78; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 16 edições; **tabelas publicadas guardadas para conferência:** 119 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 1ª divisão de Vanuatu desde 2010: o campeonato nacional de clubes (National Soccer League, National Super League, VFF Champions League), uma edição por título, como na lista de campeões da RSSSF. Torneio curto (grupos e mata-mata quase sempre) com os clubes de Port Vila e das províncias; não houve em 2017 nem em 2022 e houve dois em 2023. A liga de Port Vila (desde 1975) não entra aqui.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Vanuatu (van-1): o campeonato nacional de clubes, National Soccer League (2010-2012), National
Super League (2013-2019) e VFF Champions League (2021 em diante), uma edição por título, como na lista de campeões da RSSSF
(vanuatuchamp.html, "National Soccer League/Champions League"). Escopo: recomendação mandada ao Guilherme em 26/11/2026,
depois de pesquisa a fundo; ele respondeu "continue" em 02/12/2026:
- é o título nacional que a federação reconhece e o que dá a vaga na Liga dos Campeões da OFC; a liga de Port Vila (desde
  1975; 1ª divisão de fato até 2009, classificatória desde 2010) fica para depois, como torneio regional (fase 4 do plano);
- fora: a Bred Cup e a VFF Cup (2004-2009, classificatórias para a OFC, que a RSSSF põe entre as copas; a Wikipédia conta
  Tafea 2005 e 2009 e Port Vila Sharks 2008 como títulos nacionais) e a VFF National League de 2020-2021 (seleções);
- 2017 e 2022 não houve; em 2023 houve duas edições (a da temporada 2022/23, em fevereiro, e a de 2023/24, em novembro);
- 2016, 2018 e 2019 (os clubes de Port Vila não jogaram): o campeão é o da lista da RSSSF e da Wikipédia (Nalkutan, Malampa
  Revivors, Malampa Revivors); a decisão do "título geral" com o vencedor de Port Vila (VFF TVL Cup 2017, "VFF NSL Grand
  Final" de 2018 e 2019) entra como fase "Desempate do título", fora da tabela, com o vencedor na observação.

A RSSSF nomeia a página pelo ano em que termina a temporada de Port Vila; o nacional do ano Y está na página vanuatuY
(o de 2010 na vanuatu09, o de 2016 na vanuatu2017). Pontuação 3-1-0.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 12.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2013.
- **Edições sem tabela para conferir** (3): 2011, 2012, 2019.
- **Edições com menos jogos que o esperado:** 2013 (32 de 33).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 9 | 149 | 99% | 0% | 57% | 0% | 0% | 0% | 8% | 0.0 |
| 2020s | 7 | 110 | 100% | 0% | 44% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2010 a 2012: 5 clubes
- 2013 a 2014: 12 clubes
- 2015: 18 clubes
- 2016: 15 clubes
- 2018: 6 clubes
- 2019: 5 clubes
- 2020 a 2024: 8 clubes
- 2025: 7 clubes
- 2026: 8 clubes

**Pontos por vitória:**

- 2010 a 2026: 3

**Nome oficial:**

- 2010 a 2012: National Soccer League <ano>
- 2013 a 2018: National Super League <ano>
- 2019: 7 Member Associations Championship <ano>
- 2020: VFF National Super League <ano>
- 2021 a 2026: VFF Champions League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2010: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2011 a 2012: só a tabela final (sem jogos); 3 pontos por vitória
- 2013: fase de grupos (12 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2014: jogos incompletos: fase de grupos (4 clubes) + quartas de final + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2015: jogos incompletos: fase de grupos (8 clubes) + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2016: fase de grupos (14 clubes) + grupo do título (6 clubes) + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2018: pontos corridos (5 clubes) + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2019: jogos incompletos: semifinais + final + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2020 a 2024: fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2025: fase de grupos (7 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2026: fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 2013: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Fase de grupos (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Fase de grupos (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: Fase de grupos (liga); Grupo do título (liga); Desempate do título (mata_mata, jogo_unico)
- 2018: Fase única (liga); Desempate do título (mata_mata, jogo_unico)
- 2019: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Desempate do título (mata_mata, jogo_unico)
- 2020: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022/23: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023/24: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2026: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 15 edições
- lista de campeões da RSSSF: 1 edições

**Observações das edições:**

- 2010: os 5 primeiros da liga de Port Vila, em turno e returno
- 2011: os 5 primeiros da liga de Port Vila, em turno e returno; a RSSSF só tem a tabela final
- 2012: os 5 primeiros da liga de Port Vila, em turno e returno; a RSSSF só tem a tabela final
- 2013: clubes de Port Vila e das províncias
- 2014: 18 clubes em 4 grupos, cada um numa ilha; a RSSSF não traz os resultados dos grupos A e B (só o calendário, sem placar) nem as tabelas deles
- 2015: a RSSSF só tem parte dos resultados dos grupos A e B ("known results") e dá dois jogos das quartas só com o vencedor, sem placar
- 2016: sem os clubes de Port Vila; a decisão do título geral (VFF TVL Cup, 17/02/2017, em Lenakel) foi do Erakor Golden Star, campeão de Port Vila, 1-0 sobre o Nalkutan
- 2018: sem os clubes de Port Vila; a decisão do título geral ("VFF NSL Grand Final", 09/06) foi do Erakor Golden Star, vencedor do Top-4 de Port Vila, nos pênaltis sobre o Malampa Revivors
- 2019: sem os clubes de Port Vila; o Malampa Revivors ganhou também a decisão do título geral ("VFF NSL Grand Final", 3-1 sobre o Galaxy, vencedor do Top-4 de Port Vila); a RSSSF só tem a fase final
- 2022/23: a da temporada 2022/23, jogada em fevereiro de 2023 (a RSSSF a chama de 2023)
- 2023/24: a da temporada 2023/24, jogada em novembro de 2023 (a RSSSF também a chama de 2023)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Amicale: 4
- ABM Galaxy: 4
- Ifira Black Bird: 3
- Tafea: 2
- Malampa Revivors: 2
- Nalkutan: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2010 | Amicale | Tafea |
| 2011 | Amicale | Tafea |
| 2012 | Amicale | Tafea |
| 2013 | Tafea | Amicale |
| 2014 | Tafea | Amicale |
| 2015 | Amicale | Malampa Revivors |
| 2016 | Nalkutan | Vaum United |
| 2018 | Malampa Revivors | Vaum United |
| 2019 | Malampa Revivors | Fenua Temanu Bakou |
| 2020 | ABM Galaxy | Malampa Revivors |
| 2021 | ABM Galaxy | RueRue |
| 2022/23 | Ifira Black Bird | Siaraga |
| 2023/24 | Ifira Black Bird | Classic |
| 2024 | Ifira Black Bird | Classic Kapalpal |
| 2025 | ABM Galaxy | M3 United |
| 2026 | ABM Galaxy | Classic |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2010: Tupuji Imere -1
- 2026: ABM Galaxy -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/van-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **vanuatu2015 · 94:** «Final Table (Jul 18):» → «Final Table:»: a data ao lado da tabela final do grupo fazia o leitor tomá-la por tabela do meio da fase
- **vanuatu2017 · 116:** «Final Table (Jul 18):» → «Final Table:»: data errada (copiada do grupo B de 2015) ao lado da tabela final do grupo C; o leitor a tomava por tabela do meio da fase

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **vanuatu2017 · 184:** ({'data': '2017-02-17'}, 'a decisão do título geral da edição de 2016 (VFF TVL Cup) foi jogada em 17/02/2017, como diz a página ("[Feb 17, 2017; ...]")')

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2013:** um jogo da 1ª rodada do grupo A está na página só como vitória, sem placar ("Santos FC bt Green Perrut FC [inferred]"); a tabela o conta ("missing goals rd 1") e ele fica de fora dos jogos

### Identidade dos clubes

Regras em `coleta/van-1/clubes_van.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Vanuatu (van-1): cada grafia da RSSSF vira um clube, com cidade e província (região).

Decisões (recomendação mandada ao Guilherme em 26/11/2026, aceita com o "continue" de 02/12/2026; o resto pela regra do
plano único: na mesma cidade, troca de nome é o mesmo clube):
- a associação de cada clube vem das listas de participantes da RSSSF: PVFA = Port Vila (província de Shefa), LFA =
  Luganville (Sanma), SFA = Sanma, SHFA = Shefa, MFA = Malampa, PFA = Penama, TFA = Tafea, TOFA = Torba;
- "ABM Galaxy" (o Galaxy FC de Port Vila, do Au Bon Marché; o banco já tem outros Galaxy); "Amicale" (Port Vila; o
  "Amicale Sola", de Torba, é outro); "Classic" (Luganville) e "Classic Kapalpal" (Tafea) separados; "Siaraga" (o de
  Luganville, o único que jogou o nacional: 2013 e 2022/23); "Malampa Revivors" (Luganville) e "Malampa FC" (East Malo,
  Sanma) separados; "Spirit 08" (Port Vila), "Spirit 11" (Torba) e "Spirit FC" (Penama) separados;
- grafias do mesmo clube: "Highlands" ("Hi-Lands", Tafea), "Mangde" ("Magde", Torba), "Eastern Star" ("Easthern Star",
  Sanma), "Amicale" ("Amical");
- dois Rainbow: o de Sanma (2016) e o de Torba (2022/23 e 2024): "Rainbow Sanma" e "Rainbow Torba";
- homônimos de clubes de outros países já no banco: "Santos Luganville" (o Santos é do Brasil), "Rangers (Vanuatu)" (Penama,
  cidade desconhecida; o Rangers é da Escócia), "Red Star (Vanuatu)" (Shefa, cidade desconhecida; o Red Star é da França) e
  "AS Concord" (o nome da tabela; o Concord é da Nigéria).

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (2): 2011, 2012.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2011 e 2012 só com a tabela final; 2019 só com a fase final; 2014 e 2015 com parte dos grupos e das quartas sem placar na RSSSF.
- 2016, 2018 e 2019: campeão pela lista da RSSSF e da Wikipédia; a RSSSF chama de "VFF NSL Grand Final" a decisão de 2018 e 2019 com o campeão de Port Vila (Erakor venceu as de 2016 e 2018): a confirmar com o Guilherme qual conta como título nacional.
- A liga de Port Vila (1975-2026) fica para a fase 4 (torneio regional); a Bred Cup e a VFF Cup (2004-2009) fora.
- Cidade desconhecida da maioria dos clubes das províncias (fica só a província).
- Autores dos gols só em poucas edições; artilheiros, cartões, estádio e público não coletados.

## 10. Arquivos e comandos

Código em `coleta/van-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_ogol.py` | Baixa os calendários do ogol do campeonato nacional de Vanuatu ("National Super League do Vanuatu", competição 2638) |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF de Vanuatu para data/coleta/van-1/rsssf/ (lista de campeões e páginas por temporada). Cada |
| `baixar_wikipedia.py` | Baixa o wikitexto da página "VFF Champions League" (antes National Super League) da Wikipédia em inglês (lista de campeões) para |
| `clubes_van.py` | Identidade dos clubes de Vanuatu (van-1): cada grafia da RSSSF vira um clube, com cidade e província (região). |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão de Vanuatu (van-1): o campeonato nacional de clubes, National Soccer League (2010-2012), National |
| `explicacoes.py` | Correções e decisões da coleta de Vanuatu (van-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão de Vanuatu (o campeonato nacional) e grava o pacote em data/coleta/van-1/pacote/ e o |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/van-1/rsssf/), trecho a trecho (edicoes.py), |

- Fontes baixadas: `data/coleta/van-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-van-1/`.
- Pacote: `data/coleta/van-1/pacote/`; relatório: `docs/coleta/van-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/van-1/baixar_ogol.py
python coleta/van-1/baixar_rsssf.py
python coleta/van-1/baixar_wikipedia.py
python coleta/van-1/importar.py
python coleta/van-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py van-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

