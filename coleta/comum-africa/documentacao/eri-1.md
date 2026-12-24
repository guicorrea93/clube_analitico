# Campeonato Eritreu (`eri-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/eri-1/pacote/`, do código `coleta/eri-1/` e do relatório `docs/coleta/eri-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 25, de 1994/95 a 2025/26; 13 sem jogos.
- **Jogos:** 338 (332 com placar); **gols:** 924; **gols com autor:** 17 (2%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 25 edições; **tabelas publicadas guardadas para conferência:** 43 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Eritreia desde a independência (a liga da Zona Central, Zoba Maekel, que valeu como nacional na maior parte dos anos; o National Championship de 2004/05 e de 2006; o Eritrean Club Championship entre os clubes das regiões de 2024 em diante), de 1994/95 a 2025/26, como a lista de campeões da RSSSF: 25 campeões. Ficam de fora a era colonial (1936 a 1950), os títulos regionais do GS Asmara como parte da Etiópia (os títulos nacionais dos clubes eritreus de 1948 a 1991 estão no Campeonato Etíope) e os anos sem campeão conhecido (1994, 2015 a 2018 e 2020 a 2022). Até 2014, quase só o campeão e poucos jogos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Eritreia (eri-1): de 1994/95 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato desde a independência, como a lista da RSSSF (tablese/eritchamp.html,
"since independence"; "Number of Titles (25, since 1995; 2015-18 and 2020-22 not known)") e a Wikipédia en ("Eritrean
Premier League"): 25 edições, todas com campeão.
Decisões do Guilherme (24/12, opção A em todas):
- rótulos como o título da página da RSSSF de cada temporada (1995/96 a 2000/01, 2004/05, 2006, 2006/07, 2008, 2009,
  2011 a 2013, 2018/19, 2024, 2025 e 2025/26); nos anos sem página até 2004, as duas metades deduzidas do ano final da
  lista (1995 -> 1994/95, 2002 -> 2001/02, 2003 -> 2002/03, 2004 -> 2003/04); depois, o ano civil (2010, 2014, 2023);
- 2006: o campeão nacional (Al-Nasr, de Keren) e nenhum jogo; o Central Region Championship (Adulis 1º) fica de fora;
- 1994 ("First Division Champions in Agordat", campeão "not known") e 2020 (4 resultados, campeão "not known") ficam de
  fora, como 2015-16 ("not played"), 2017-18 e 2021-22 ("not known") e a 2026/27 (em andamento);
- 2024, 2025 e 2025/26: só o Eritrean Club Championship (a fase nacional); a Maekel League 2025/26 (a liga da Zona
  Central) e o play-off de qualificação de julho de 2026 ficam de fora;
- o Red Sea é o Key Baher do eth-1 (nome de exibição "Key Baher"; ver clubes_eri.py);
- a era colonial (1936 a 1950) e os títulos regionais do GS Asmara "as part of Ethiopia" (1962/63 a 1973/74) ficam de
  fora: os títulos nacionais dos clubes eritreus de 1948 a 1991 estão no eth-1.
Ficam de fora as copas (Eritrea Cup, Independence Cup, City Cup, Martyrs Cup), a 2ª divisão e os torneios regionais.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (erit96 ... erit09, erit2011 ... erit2026). trechos:
[(página, linha inicial, linha final)] (linhas do texto puro da página, rsssf_africa.texto); linha final None: a copa
ou outra competição (FIM_PADRAO). O ogol não tem a 1ª divisão da Eritreia (só a "Taça da Eritrea"; visto em
24/12/2026): a RSSSF é a fonte única dos jogos.
```

**Edições:** 25, de 1994/95 a 2025/26, como a lista de campeões da RSSSF (`eritchamp.html`, "since independence"; "Number of Titles (25, since 1995; 2015-18 and 2020-22 not known)") e a Wikipédia en ("Eritrean Premier League"): todas com campeão. Rótulos como as páginas da RSSSF (decisão 1): duas metades de 1994/95 a 2004/05 (1994/95, 2001/02, 2002/03 e 2003/04, sem página, deduzidos do ano final da lista), 2006, 2006/07, ano civil de 2008 a 2014, 2018/19, 2023, 2024, 2025 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: a temporada inteira só em 2004/05; tabelas e poucos jogos em 1995/96, 1996/97, 2006/07, 2008, 2009 e 2018/19; os torneios nacionais de 2024, 2025 e 2025/26; nos outros anos só o campeão ou os participantes); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão; as listas fr e pt, para conferir). O ogol não tem a liga (só a Taça da Eritrea).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas ("aka"); o Key Baher (Red Sea) e o Asmara Brewery com o mesmo nome do eth-1. Regras em `coleta/eri-1/clubes_eri.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem e pontos; 3 pontos por vitória em todas as tabelas); com os jogos incompletos, a tabela ou a classificação incompleta da página (como ela traz). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp".

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 1.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2004/05.
- **Edições sem tabela para conferir** (23): 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2006, 2006/07, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2018/19, 2023, 2024, 2025.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 6 | 60 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 223 | 88% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 6 | 7 | 29% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 48 | 100% | 0% | 19% | 0% | 0% | 0% | 10% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1994/95: 1 clubes
- 1995/96: 9 clubes
- 1996/97 a 1999/00: 8 clubes
- 2000/01: 10 clubes
- 2001/02 a 2003/04: 1 clubes
- 2004/05: 14 clubes
- 2006: 1 clubes
- 2006/07: 10 clubes
- 2008: 12 clubes
- 2009: 11 clubes
- 2010 a 2012: 1 clubes
- 2013: 11 clubes
- 2014: 1 clubes
- 2018/19: 10 clubes
- 2023: 1 clubes
- 2024: 10 clubes
- 2025: 9 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1994/95: Campeonato Eritreu
- 1995/96 a 1996/97: Zoba Maakel First Division
- 1997/98 a 1999/00: Championship
- 2000/01: Zoba Makeel Club Championship (First Division)
- 2001/02 a 2003/04: Campeonato Eritreu
- 2004/05: National Championship (First Division)
- 2006: National Championship
- 2006/07 a 2008: Central Region Championship - National Championship (First Division)
- 2009: Division A
- 2010 a 2012: Campeonato Eritreu
- 2013: Division A
- 2014: Campeonato Eritreu
- 2018/19: Division A (Eritrea Superdivision Zoba Meakel)
- 2023: Campeonato Eritreu
- 2024 a 2025/26: Eritrean Club Championship

**Formato** (fases na ordem, do edicoes.csv):

- 1994/95: sem jogos (só o campeão)
- 1995/96 a 1996/97: jogos incompletos (só os resultados que a página traz)
- 1997/98 a 1999/00: sem jogos (só o campeão)
- 2000/01: jogos incompletos (só os resultados que a página traz)
- 2001/02 a 2003/04: sem jogos (só o campeão)
- 2004/05: pontos corridos
- 2006: sem jogos (só o campeão)
- 2006/07 a 2009: jogos incompletos (só os resultados que a página traz)
- 2010 a 2011: sem jogos (só o campeão)
- 2012: jogos incompletos (só os resultados que a página traz)
- 2013 a 2014: sem jogos (só o campeão)
- 2018/19: jogos incompletos (só os resultados que a página traz)
- 2023: sem jogos (só o campeão)
- 2024 a 2025: jogos incompletos (só os resultados que a página traz)
- 2025/26: 2 grupos + jogos de classificação + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2024: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (liga); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 15 edições
- RSSSF: 9 edições
- calculada com os jogos que a página traz: 1 edições

**Observações das edições:**

- 1994/95: a RSSSF não tem página da temporada: só o campeão da lista ("1995 Red Sea FC"); o rótulo de duas metades é deduzido (a página de 1994 diz "connection between seasons unclear")
- 1995/96: a Zoba Maakel First Division (a liga de Asmara): a página traz as rodadas 2 a 13 (a 11 só com um jogo; a 1 e de 14 a 18 faltam) e a tabela desses jogos, com os rebaixados (Lalimba, Beilul e Chemical) e o campeão (Adulis)
- 1996/97: a página traz só as rodadas 1, 2, 4 e 6 e a tabela desses jogos; o campeão (Al-Tahrir) é o da página e da lista
- 1997/98: a página só traz os participantes (Red Sea, campeão, Al-Tahrir, Adulis, Asmara Brewery, Awet, Food Factory, Berhan e Dahlak)
- 1998/99: a página só traz os participantes (Red Sea, campeão, Food Factory, Adulis, Asmara Brewery, Al-Tahrir e Tesfa) e os rebaixados (Berhan e Awet); subiram o Hintsa e o Airforce (Kinfi)
- 1999/00: a página só traz os participantes (Red Sea, campeão, Adulis, Hintsa, Asmara Brewery, Tesfa e Food Factory) e os dois últimos (Al-Tahrir e Airforce), que ficaram na 1ª divisão com a liga ampliada para 10 clubes; subiram o Haben e o CH-Star
- 2000/01: a página só traz 5 resultados, o topo da tabela depois de 4 rodadas (Adulis e Asmara Brewery com 10 pontos) e os outros participantes (Airforce, CH-Star, Haben, Hintsa, Red Sea, Al-Tahrir, Tesfa e F.P., o Food Factory); "Hintsa won championship"
- 2001/02: a RSSSF não tem página da temporada: só o campeão da lista ("2002"); o rótulo de duas metades é deduzido do ano final da lista
- 2002/03: a RSSSF não tem página da temporada: só o campeão da lista ("2003"); o rótulo de duas metades é deduzido do ano final da lista
- 2003/04: a RSSSF não tem página da temporada: só o campeão da lista ("2004"); o rótulo de duas metades é deduzido do ano final da lista
- 2004/05: o National Championship (First Division) de 14 clubes, a maior liga da Eritreia
- 2006: o National Championship só tem o vencedor ("Winners: Alneser (Keren) [aka Al-Nasr] (Anseba Region)"); o Central Region Championship (8 clubes, Adulis campeão regional, "the first 4 teams will participate in the nationwide league") fica de fora (decisão 2 do Guilherme)
- 2006/07: o Central Region Championship, que a página chama de "National Championship (First Division)": uns 25 resultados (quase só os do Tesfa) e as tabelas de 4 de junho, da 6ª, da 10ª e da 11ª rodada; a classificação é a última tabela da página (11 de outubro, só jogos e pontos, 15 ou 16 jogos de 18), com o campeão (Al-Tahrir, empatado em pontos com o Denden) em 1º
- 2008: a página traz a tabela final de 12 clubes, com erros ("NB: total goal difference -1"; a linha do Al-Tahrir tem 22 jogos e 9+4+8 = 21 resultados), e 9 jogos do Tesfa; a classificação é essa tabela, como a página traz; o "Ghedem" e o "Hintsa", adversários do Tesfa, não estão nela (ficam com os jogos, fora da classificação)
- 2009: a classificação é a tabela final da página, só com os jogos, o saldo e os pontos; os jogos são 3 do Tesfa
- 2010: a RSSSF não tem página da temporada: só o campeão da lista ("2010")
- 2011: a página só traz o campeão ("Champions: Red Sea FC")
- 2012: a página só traz o campeão e um resultado (Red Sea 4-1 Geza Banda); o "Al-Tahrir 0-0 [?]", sem o adversário, fica de fora
- 2013: a página só traz os 11 participantes da Division A (Adulis, Akria, Al-Tahrir, Asmara Brewery, City Center, Denden, Edaga Hamus, Geza Banda, Maitemenai, Red Sea e Tesfa) e o campeão
- 2014: a RSSSF não tem página da temporada: só o campeão da lista ("2014")
- 2018/19: a Division A ("Eritrea Superdivision Zoba Meakel"): tabelas só com os pontos (30 de maio e 6 de junho) e 6 resultados; a classificação é a tabela de 6 de junho (o jogo de 30 de junho vem depois dela)
- 2023: a RSSSF não tem página da temporada: só o campeão da lista ("2023")
- 2024: o Eritrean Club Championship (10 clubes de todas as regiões, de 10 a 24 de março, em Asmara e em Keren): a página traz a 1ª rodada dos dois grupos, as semifinais e a final; o Nakfa e o Dankalia folgaram na 1ª rodada ("Nakfa bye Dankalia") e ficam sem jogos
- 2025: o Eritrean Club Championship (9 clubes, liga e depois semifinais): a página traz uns poucos jogos da liga, a tabela depois da 5ª rodada (só o saldo), a ordem final da liga ("Final Ranking", só a posição) e o mata-mata; a classificação é essa ordem, com o 3º e o 4º trocados pelo jogo do 3º lugar (Al-Tahrir 2-1 Asmara Brewery)
- 2025/26: o Eritrean Club Championship 2026 (12 clubes, em Keren): os 30 jogos dos dois grupos (2 sem resultado na página: "Dankalia unk LaSalle" e "Anseba unk Senafe [1-1 or 0-2?]", fora do pacote), as semifinais, o 3º lugar e a final (Al-Tahrir x Red Sea, empate e 4-3 nos pênaltis); o play-off de qualificação de julho e a Maekel League 2025/26 (a liga da Zona Central, Red Sea campeão) ficam de fora

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Key Baher: 14
- Al-Tahrir: 3
- Adulis: 2
- Denden: 2
- Hintsa: 1
- Anseba: 1
- Al-Nasr de Keren: 1
- Asmara Brewery: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1994/95 | Key Baher | — |
| 1995/96 | Adulis | — |
| 1996/97 | Al-Tahrir | — |
| 1997/98 | Key Baher | — |
| 1998/99 | Key Baher | — |
| 1999/00 | Key Baher | — |
| 2000/01 | Hintsa | — |
| 2001/02 | Key Baher | — |
| 2002/03 | Anseba | — |
| 2003/04 | Adulis | — |
| 2004/05 | Key Baher | Denden |
| 2006 | Al-Nasr de Keren | — |
| 2006/07 | Al-Tahrir | — |
| 2008 | Asmara Brewery | Denden |
| 2009 | Key Baher | Denden |
| 2010 | Key Baher | — |
| 2011 | Key Baher | — |
| 2012 | Key Baher | — |
| 2013 | Key Baher | — |
| 2014 | Key Baher | — |
| 2018/19 | Key Baher | — |
| 2023 | Key Baher | — |
| 2024 | Denden | Key Baher |
| 2025 | Denden | Key Baher |
| 2025/26 | Al-Tahrir | Key Baher |

**Rebaixados marcados na classificação:** 11 em 3 edições (só onde a tabela publicada marca a queda); quem mais caiu: Lalimba (1), Beilul (1), Chemical de Asmara (1), Hintsa (1), Kinfi (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2008: Mdlaw Megbi -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/eri-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **erit2019 · 27:** «Round 10? [results reported Jun 5]» → «»: a rodada é incerta ("Round 10?") e a data é a da notícia ("results reported Jun 5"), não a dos jogos: os 5 jogos ficam sem rodada e sem data

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **1996/97 · erit97:40:** [abandonado] abandonado ("[abd]" na página) com 1-1; a tabela não conta o jogo (o Food Factory e o Awet com 3 jogos)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2008 · erit08:57:** pedaço da tabela final (linhas 1 a 5): a tabela inteira é a classificação (a linha do Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)
- **2008 · erit08:63:** pedaço da tabela final (linhas 7 a 12): a tabela inteira é a classificação (a linha do Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 6)

- **1995/96:** A tabela da página é a soma dos jogos que ela traz (as rodadas que faltam não entram): os 45 jogos fecham com 8 das 9 linhas; o Awet tem 11 gols pró na tabela e 9 nos jogos (sem terceira fonte para dizer qual placar).
- **1996/97:** A tabela da página é a soma dos 14 jogos com placar (sem o Food Factory x Awet abandonado e sem o "Brewery - Dahlak" sem resultado): fecha em todas as linhas.
- **2008:** A linha do Mdlaw Megbi ("8.Megbie 22 8 5 9 27-29 28") dá 29 pontos pelos resultados e a tabela diz 28, sem nota de punição: fica como a página traz (ajuste de -1 no pacote).
- **2012:** A data do jogo vem com interrogação na página ("Known results [Nov 11?]").
- **2018/19:** Os 5 jogos da "Round 10?" saíram na notícia de 5 de junho de 2019 ("results reported Jun 5"): ficam sem rodada e sem data (ver CONSERTA_TEXTO).
- **2004/05:** Divergências que ficam (sem terceira fonte: o ogol não tem a liga, e a Wikipédia não tem a temporada): a própria tabela final da RSSSF não fecha consigo mesma (516 gols pró e 515 contra), e os 182 jogos somam 518 gols. Seis linhas diferem só nos gols (as vitórias, os empates e as derrotas batem em todas): Adulis (tabela 44-26, jogos 45-29), Mdlaw Megbi, Hintsa, Kinfi, Asmara e Eretro German (um gol cada). Para o Kinfi e o Eretro German e para o Asmara e o Hintsa há dois jogos candidatos cada (abaixo): nenhum é corrigido. A fonte da página é o Tesfa FC.

### Identidade dos clubes

Regras em `coleta/eri-1/clubes_eri.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Eritreia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Adulis", "Al-Tahrir", "Denden", "Tesfa").
- Os clubes eritreus que já estão no eth-1 (os campeões etíopes de Asmara, com país ERI; decisão do Guilherme, 23/12)
  usam o MESMO nome de exibição de lá: "Key Baher" e "Asmara Brewery" (o Tele SC e o Embassoyra não aparecem depois da
  independência).
- Os que mudaram de nome são um só, pelas notas da RSSSF ("aka" nas tabelas e na lista de campeões) e pela decisão do
  Guilherme (24/12, decisão 6, opção A):
  Key Baher = Red Sea FC = Keiyh Bahri = Keih Bahri ("Red Sea FC (Asmara) [aka Keiyh Bahri FC]", 2006 e 2006/07; "Red Sea
  aka Keih-Bahri Club", 2024; a lista etíope da RSSSF: "Key Baher (Asmara; aka Red Sea)"); Asmara Brewery = Brewery =
  Asmara Bira = Asmara Berra = Asmara Beer ("Asmara Bira [aka Brewery or Asmara Beer]", a contagem de títulos da lista;
  "Asmara Berra (Brewery)", 2008; eritfound: "Asmara Birra [founded as Hamassien]"); Al-Tahrir = Police ("[aka Police]",
  1995/96); Awet = Eritrea Shoe Factories ("[aka Eritrea Shoe Factories]", 1995/96; "AWET aka Eritrea Shoes Factory",
  1996/97); Food Factory = F.P. ("F.P. (aka Food Factory)", 2000/01); Kinfi = Air Force = Airforce = Haile Ayer ("Air
  Force [aka Haile Ayer]", 2004/05; "[aka Haile Ayer, Kinfi]", 2006/07; "Kinfi" na tabela de 2008); Mdlaw Megbi = Megbi =
  Megbie; Al-Nasr de Keren = Alneser ("Alneser (Keren) [aka Al-Nasr]", 2006; eritfound: "Al Nasser FC (Keren)").
- Juntados pela grafia (sem nota que os ligue; pendência para a revisão): Edaga Hamus = Edagahmus = Edagahamus; Geza
  Banda = Geza-Banda = Ghezabanda = "Geza Banda Centro" (2006, 2ª divisão); Akria = Akrai; Maitemenai = Maitemanai =
  Maitemenay; Adi Kieh = Adikieh (2024); o "Anseba" do Eritrean Club Championship de 2025 e 2026 (o campeão da zona de
  Anseba) com o Anseba Sports Club (Keren), campeão de 2003.
- Separados: o Denden (de Asmara, do Ministério da Defesa: "Denden represents the Ministry of Defense") e o Denden de
  Keren (2024: "Denden (Asmara) 5-0 Denden (Keren)"); o "Asmara" (2004/05) e o Asmara Brewery (os dois na tabela de
  2004/05); o "Ghedem" e o "Hintsa" de 2008 (adversários do Tesfa que não estão na tabela final) com o nome que a página
  dá.
- Nomes genéricos levam a cidade ou o país: "Al-Nasr de Keren" (há Al-Nasr na Líbia, no Bahrein, na Síria...), "Al-Hilal
  (Eritreia)" (o da zona de Anseba; há Al-Hilal na Arábia Saudita, no Sudão, na Líbia...), "LaSalle (Eritreia)" (há o
  Lasalle de Aruba), "City Center de Asmara" e "Chemical de Asmara".
- Regiões (as seis zonas da Eritreia): Maekel (Asmara), Anseba (Keren), Debub, Gash-Barka, Mar Vermelho Setentrional e
  Mar Vermelho Meridional. Os clubes das ligas da Zona Central (Zoba Maekel) são de Asmara.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1936 a 1950), os títulos regionais do GS Asmara de 1962/63 a 1973/74, 1994, 2015 e 2016 ("not played"), 2017 e 2018 ("not known"; a página erit2018 traz 3 jogos de competição e temporada incertas), 2020 a 2022, a 2026/27, o Central Region Championship de 2006, a Maekel League 2025/26, o play-off de qualificação de 2026, as copas (Eritrea Cup, Independence Cup, City Cup, Martyrs Cup) e a 2ª divisão.
- **Edições sem jogos** (13): 1994/95, 1997/98, 1998/99, 1999/00, 2001/02, 2002/03, 2003/04, 2006, 2010, 2011, 2013, 2014, 2023.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1994/95 a 2014 pela lista de campeões da RSSSF e as poucas páginas de temporada. Há só o campeão em 1994/95, 2001/02 a 2003/04, 2006, 2010, 2011, 2014 e 2023, e o campeão e os participantes em 1997/98 a 1999/00 e 2013. 2000/01 e 2012 trazem 5 e 1 resultados. 1995/96 e 1996/97 trazem parte das rodadas e a tabela desses jogos. 2006/07 tem uns 25 jogos e a tabela de 11 de outubro (jogos e pontos); 2008, a tabela final e 9 jogos do Tesfa; 2009, a tabela só com o saldo e 3 jogos; 2018/19, a tabela só com os pontos e 6 jogos. Só a 2004/05 está completa. Fonte que resolveria: o arquivo da Eritrean National Football Federation (ENFF) ou a imprensa de Asmara (Eritrea Profile, Haddas Eritrea, Shabait).
- Decisões do Guilherme (24/12, opção A em todas). Os rótulos são os das páginas da RSSSF (1994/95, 2001/02, 2002/03 e 2003/04 deduzidos do ano final da lista). 2006 entra com o campeão nacional (Al-Nasr de Keren), sem o Central Region Championship (Adulis). Ficam fora 1994 e 2020 (campeão "not known"). 2024, 2025 e 2025/26 entram só com o Eritrean Club Championship, sem a Maekel League e sem o play-off de qualificação de 2026. O Red Sea é o Key Baher do eth-1 (o mesmo nome de exibição). A era colonial e os títulos "as part of Ethiopia" ficam fora.
- Tabelas conferidas com a soma dos jogos: 2004/05 e os dois grupos de 2025/26, os grupos fechando. Em 2004/05 a tabela não fecha consigo mesma (516 gols pró e 515 contra), e 6 linhas diferem só nos gols, sem terceira fonte. 1995/96 e 1996/97 são tabelas dos jogos conhecidos: a de 1995/96 fecha em 8 das 9 linhas (o Awet tem 2 gols a mais), a de 1996/97 em todas. Em 2008 a linha do Al-Tahrir não soma (22 jogos, 21 resultados), a do Mdlaw Megbi tem 1 ponto a menos, e o Ghedem e o Hintsa jogam com o Tesfa fora da tabela. Ficam sem vice 1995/96, 1996/97, 2006/07 e 2018/19 (tabelas do meio do campeonato). As Wikipédias fr e pt dão o Adulis em 2006 (a RSSSF e a en: Al-Nasr de Keren).
- Artilheiros: nenhum ano (COD1-009: só os de duas fontes; a RSSSF dá o de 2025, sem outra fonte). Autores dos gols só em 3 jogos de 2025/26; cartões, nenhum. Faltam 2 jogos dos grupos de 2025/26, sem resultado na página ("unk").
- Identidade a conferir: Key Baher = Red Sea = Keih Bahri e Asmara Brewery = Brewery = Asmara Bira/Berra/Beer, os mesmos clubes do eth-1. Pelas notas: Al-Tahrir = Police; Awet = Eritrea Shoe Factories; Food Factory = F.P.; Kinfi = Air Force = Haile Ayer; Mdlaw Megbi = Megbi; Al-Nasr de Keren = Alneser. Juntados pela grafia: Edaga Hamus, Geza Banda (com o "Geza Banda Centro"), Akria e Akrai, Maitemenai, Adi Kieh, e o "Anseba" de 2025 e 2025/26 com o Anseba Sports Club. Separados o Denden (Asmara) e o Denden de Keren, e o "Asmara" (2004/05) e o Asmara Brewery. O "Debub" e o "Gash-Barka" de 2025 têm nome de região. O ogol não tem a liga.

## 10. Arquivos e comandos

Código em `coleta/eri-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Confere no ogol se há a 1ª divisão da Eritreia e grava data/coleta/eri-1/ogol/edicoes.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Eritreia para data/coleta/eri-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Eritreia, em inglês ("Eritrean Premier League"), em |
| `clubes_eri.py` | Identidade dos clubes da Eritreia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Eritreia (eri-1): de 1994/95 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da Eritreia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Eritreia e grava o pacote em data/coleta/eri-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Eritreia: trechos das páginas da RSSSF (data/coleta/eri-1/rsssf/) com o |
| `outras_fontes.py` | Outras fontes dos jogos do campeonato da Eritreia (além da RSSSF). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato da Eritreia: as listas de campeões dos artigos da liga (en "Eritrean Premier League", fr |

- Fontes baixadas: `data/coleta/eri-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/eri-1/pacote/`; relatório: `docs/coleta/eri-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/eri-1/baixar_ogol.py
python coleta/eri-1/baixar_rsssf.py
python coleta/eri-1/baixar_wikipedia.py
python coleta/eri-1/importar.py
python coleta/eri-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py eri-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

