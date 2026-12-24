# 2ª Divisão Fijiana (`fij-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/fij-2/pacote/`, do código `coleta/fij-2/` e do relatório `docs/coleta/fij-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 26, de 1985 a 2026; 3 sem jogos.
- **Jogos:** 526 (522 com placar); **gols:** 1617; **gols com autor:** 17 (1%); **cartões:** 0.
- **Clubes:** 18; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 207 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** 2º nível da liga dos distritos de Fiji (Senior Division, Premier League (Second Level), Premier Division e, desde 2015, Senior League), nos 26 anos com fonte entre 1985 e 2026: as zonas regionais (Norte, Oeste e Sul; Viti Levu e Vanua Levu) são os grupos da 1ª fase, e o campeão sai da final entre os campeões das zonas (ou de um triangular/quadrangular). Até 2012 o campeão jogava a repescagem com o último da 1ª divisão (fora da competição, só na observação); desde 2014 sobe direto. Jogos completos em 2013 e de 2019 a 2026 (menos 2022); RSSSF, a plataforma de resultados da federação e da OFC e a Wikipédia.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
2ª divisão de Fiji (fij-2): o 2º nível da liga dos distritos (Senior Division, Premier League (Second Level), Second
Division, NFL Premier Division, Premier Division Football League e, desde 2015, a Senior League: Galaxy, Vodafone,
Digicel, Extra). Grava o pacote em data/coleta/fij-2/pacote/ e o relatório em docs/coleta/fij-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Fiji", inclusive as decisões menores):
- 26 edições, só os anos em que o 2º nível em si (zonas ou final) aparece numa fonte: 1985, 1986, 1998, 1999, 2003-2010 e
  2013-2026; ficam fora os 9 anos em que só se conhece quem jogou a repescagem (1982, 1984, 1991, 1993, 1994, 1996, 2001,
  2011, 2012) e os anos sem nada;
- as zonas (Norte, Oeste e Sul; Viti Levu Sul e Oeste e Vanua Levu; Viti Levu e Vanua Levu) são os grupos da 1ª fase; as
  finais de zona, o quadrangular/triangular e a final nacional são as fases seguintes; o campeão é o vencedor da final,
  mesmo quando não subiu (2013, Dreketi); 2021 = Tailevu Naitasiri (não houve final: Vanua Levu desistiu); 2018 = Nasinu
  (só se sabe que subiu); 2004 = Tailevu Naitasiri (ganhou o confronto no tribunal); 1999 = Nadroga (o Rewa, 2º, também
  subiu);
- a repescagem com o último da 1ª divisão fica fora, como na fij-1: só na observação da edição ("promovido" ou "perdeu a
  repescagem");
- fontes: RSSSF (as páginas da fij-1, data/coleta/fij-1/rsssf/), a plataforma de resultados da federação e da OFC
  (2019 Vanua Levu, 2020, 2025 e 2026, com data, hora e estádio; 2024 só para conferir e completar hora e estádio) e a
  Wikipédia (matriz de Viti Levu de 2019; vencedores das zonas desde 2014, para conferir o campeão);
- clubes: os distritos da fij-1 com o mesmo nome (clubes_fij.py) e 9 novos: Bua, Nadogo, Seaqaqa, Taveuni, Lami, Levuka,
  Nalawa, Vatukoula e Tailevu North (= Northland Tailevu; outro time, separado do Tailevu Naitasiri);
- fora: as seções "Senior/Premier Division" do Inter-District Championship (copa), a "Premier League Section" do Battle
  of the Giants (1999), a "Senior (2nd level) competition" do campeonato de clubes de 2005, o "Second Level Tournament" de
  2004 (torneio de pools), as ligas locais e distritais e a Division B de 1968.

Decisões desta coleta (sem recomendação na pesquisa): em 2003 a RSSSF escreve "Naitasiri" e "Tailevu" na zona Sul: são
o Tailevu Naitasiri (a mesma página o chama assim no jogo de 12/11; ele estava no 2º nível desde 1982, como diz a página
de 2004) e o Tailevu North (os dois Tailevu jogam a zona Sul em 1985, 1986 e 2007-2010); 2021, Dreketi x Nadogo ("possibly
cancelled due to irrelevance") entra como "n/p"; 2019, Dreketi x Bua sem placar na OFC entra como W.O. 3-0 (Wikipédia:
"3-0 (WO)"; fecha a tabela); 1998 (só os pontos) com 3 pontos por vitória, como a 1ª divisão.

Uso: python coleta/fij-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 12.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2026.
- **Edições sem tabela para conferir** (13): 1985, 1998, 1999, 2004, 2005, 2006, 2008, 2009, 2014, 2015, 2017, 2018, 2022.
- **Edições com menos jogos que o esperado:** 1986 (3 de 55), 1999 (12 de 26), 2014 (2 de 74), 2015 (6 de 35), 2016 (3 de 49), 2022 (2 de 50).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 2 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2 | 12 | 83% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 7 | 61 | 100% | 0% | 7% | 54% | 56% | 0% | 7% | 0.0 |
| 2010s | 8 | 151 | 80% | 20% | 28% | 44% | 23% | 0% | 1% | 0.0 |
| 2020s | 7 | 299 | 100% | 66% | 96% | 69% | 4% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1985 a 1986: 14 clubes
- 1998 a 1999: 6 clubes
- 2003: 7 clubes
- 2004: 9 clubes
- 2005: 2 clubes
- 2006: 4 clubes
- 2007: 13 clubes
- 2008: 12 clubes
- 2009: 11 clubes
- 2010: 12 clubes
- 2013: 10 clubes
- 2014 a 2016: 13 clubes
- 2017: 2 clubes
- 2018: 1 clubes
- 2019: 12 clubes
- 2020: 11 clubes
- 2021: 12 clubes
- 2022 a 2026: 10 clubes

**Pontos por vitória:**

- 1985 a 1986: 2
- 1998 a 2026: 3

**Nome oficial:**

- 1985 a 1986: Senior Division <ano>
- 1998 a 1999: Premier League (Second Level) <ano>
- 2003: Senior Division <ano>
- 2004: Premier League (Second Level) <ano>
- 2005: Senior Division <ano>
- 2006: Premier League (Second Level) <ano>
- 2007: Senior/Premier New World National Football League <ano>
- 2008: New World National Football League (Second Level) <ano>
- 2009: Premier League (Second Level) <ano>
- 2010: National Football League Premier Division <ano>
- 2013 a 2014: Premier Division Football League <ano>
- 2015: Galaxy Senior League <ano>
- 2016 a 2023: Vodafone Senior League <ano>
- 2024: Digicel Senior League <ano>
- 2025 a 2026: Extra Senior League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1985: só as tabelas (sem jogos)
- 1986: jogos incompletos: zonas (Zona Norte: 5 clubes, Zona Oeste: 4 clubes, Zona Sul: 5 clubes) + fase final (3 clubes); 2 pontos por vitória
- 1998: só a tabela final (só os pontos)
- 1999: jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória
- 2003: jogos incompletos: zonas (Viti Levu Sul: 4 clubes) + playoff de Viti Levu (4 clubes) + final nacional; 3 pontos por vitória
- 2004 a 2005: jogos incompletos: final nacional; 3 pontos por vitória
- 2006: jogos incompletos: final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória
- 2007: jogos incompletos: zonas (Viti Levu Oeste: 3 clubes, Viti Levu Sul: 4 clubes) + final de Viti Levu + final nacional; 3 pontos por vitória
- 2008: jogos incompletos: zonas (Viti Levu Oeste: 3 clubes, Viti Levu Sul: 3 clubes) + final de Viti Levu + final nacional; 3 pontos por vitória
- 2009: jogos incompletos: zonas (Viti Levu Centro-Leste: 2 clubes, Viti Levu Oeste: 3 clubes) + final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória
- 2010: jogos incompletos: zonas (Vanua Levu 1: 3 clubes, Vanua Levu 2: 3 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 3 clubes) + final de Viti Levu + semifinais de Vanua Levu + final de Vanua Levu + final nacional; 3 pontos por vitória
- 2013: zonas (Vanua Levu: 5 clubes, Viti Levu: 5 clubes) + final nacional; 3 pontos por vitória
- 2014: jogos incompletos: zonas (Vanua Levu: 6 clubes, Viti Levu: 7 clubes) + final nacional; 3 pontos por vitória
- 2015: jogos incompletos: zonas (Vanua Levu A: 3 clubes, Vanua Levu B: 3 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 4 clubes) + final de Viti Levu + final de Vanua Levu + final nacional; 3 pontos por vitória
- 2016: jogos incompletos: zonas (Vanua Levu: 5 clubes, Viti Levu Oeste: 3 clubes, Viti Levu Sul: 5 clubes) + triangular de acesso (3 clubes); 3 pontos por vitória
- 2017: jogos incompletos: final nacional; 3 pontos por vitória
- 2018: só o campeão (sem jogos nem tabela)
- 2019: zonas (Vanua Levu: 6 clubes, Viti Levu: 6 clubes) + quadrangular de acesso (4 clubes); 3 pontos por vitória
- 2020: zonas (Vanua Levu: 6 clubes, Viti Levu: 5 clubes) + final nacional; 3 pontos por vitória
- 2021: zonas (Vanua Levu: 6 clubes, Viti Levu: 6 clubes); 3 pontos por vitória
- 2022: jogos incompletos: zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória
- 2023 a 2026: zonas (Vanua Levu: 6 clubes, Viti Levu: 4 clubes) + final nacional; 3 pontos por vitória

**Fases e grupos de cada edição com mais de uma fase:**

- 1985: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1986: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 1 grupos); Playoff de Viti Levu (liga); Final (mata_mata, ida_volta)
- 2006: Final de Viti Levu (mata_mata, ida_volta); Final de Vanua Levu (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007: Primeira fase (grupos, 2 grupos); Final de Viti Levu (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008: Primeira fase (grupos, 2 grupos); Final de Viti Levu (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009: Primeira fase (grupos, 2 grupos); Final de Viti Levu (mata_mata, ida_volta); Final de Vanua Levu (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 4 grupos); Final de Viti Levu (mata_mata, ida_volta); Semifinal de Vanua Levu (mata_mata, jogo_unico); Final de Vanua Levu (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2013: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2014: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2015: Primeira fase (grupos, 4 grupos); Final de Viti Levu (mata_mata, ida_volta); Final de Vanua Levu (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016: Primeira fase (grupos, 3 grupos); Triangular de acesso (liga)
- 2019: Primeira fase (grupos, 2 grupos); Quadrangular de acesso (liga)
- 2020: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2022: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2023: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2024: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2025: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2026: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 26 edições

**Observações das edições:**

- 1985: três zonas e o triangular final entre os campeões; só as tabelas (a RSSSF escreve "Tailevu-Naitisiri"); as notas da RSSSF dizem que o saldo das zonas não fecha (Norte +5, Oeste -4, Sul +1)
- 1986: três zonas e o triangular final (Championship Playoff); das zonas só as tabelas; na zona Oeste o Vatukoula, 1º, perdeu pontos depois por escalar jogadores sem registro e o Tavua foi ao triangular; repescagem com o último da 1ª divisão (fora da edição): o Navua empatou 1-1 com o Nasinu (último da 1ª) e perdeu nos pênaltis (2-3): os dois ficaram onde estavam
- 1998: a RSSSF tem só os pontos da tabela de 21/09 (6 clubes); a pontuação (3 por vitória, como a 1ª divisão) não dá para conferir; acesso: o Nasinu subiu
- 1999: liga única de 6 clubes; a RSSSF tem 12 dos 24 jogos (2 deles abandonados, sem o replay) e a tabela; acesso: o Nadroga e o Rewa subiram
- 2003: zonas Sul e Oeste de Viti Levu (o Norte, Vanua Levu, sem dados: o Dreketi foi o representante), o playoff de Viti Levu (Tailevu Naitasiri, Lami, Rakiraki e Nalawa) e a final; da zona Sul só 2 jogos, da Oeste nenhum, a última rodada do playoff e a ida da final sem placar; a RSSSF escreve "Naitasiri" (Tailevu Naitasiri) e "Tailevu" (Tailevu North); repescagem com o último da 1ª divisão (fora da edição): o Rakiraki perdeu a ida da repescagem para o Nasinu (1-3); a volta não é conhecida, e o Rakiraki ficou na 2ª
- 2004: grupos Norte (Savusavu, Nadogo, Dreketi, Bua, Seaqaqa) e Sul (Rakiraki, Lami, Levuka, Tailevu Naitasiri), sem jogos na RSSSF, e a final (Second Division Final); depois de 1-1 e 0-0, o jogo-desempate de 03/10 em Nadi não se sabe se foi jogado: o Tailevu Naitasiri ganhou o confronto e o título no tribunal (o Savusavu escalou um jogador irregular, vindo do Rakiraki); o "Second Level Tournament" da mesma página (três pools, vencedor Rakiraki) é outro torneio e fica fora; repescagem com o último da 1ª divisão (fora da edição): o Tailevu Naitasiri perdeu a repescagem para o Labasa (0-1 e 0-2)
- 2005: só a final (as duas em Suva); o Taveuni foi à final depois de ganhar um protesto contra o Savusavu; repescagem com o último da 1ª divisão (fora da edição): o Tailevu Naitasiri perdeu a repescagem para o Suva (0-0, 0-0 e 0-2 na prorrogação do jogo extra)
- 2006: só os mata-matas: a final de Viti Levu (campeões das zonas Oeste, Rakiraki, e Sul, Lami), a de Vanua Levu e a final; repescagem com o último da 1ª divisão (fora da edição): o Savusavu perdeu a repescagem para o Nadroga (1-3 e 0-2)
- 2007: zonas Sul e Oeste de Viti Levu completas; da zona de Vanua Levu (Taveuni, Savusavu, Nadogo, Seaqaqa, Bua, Dreketi; 2 e 3/09) só o vencedor, o Savusavu; o Rakiraki protestou contra 3 jogadores do Savusavu na final (negado); repescagem com o último da 1ª divisão (fora da edição): o Savusavu perdeu a repescagem para o Nadroga (3-2 e 1-5, em janeiro de 2008)
- 2008: zonas Sul (o Lami foi excluído) e Oeste de Viti Levu com parte dos jogos; a zona de Vanua Levu (Bua, Dreketi, Nadogo, Savusavu, Seaqaqa, Taveuni) foi em mata-mata e só se sabe o campeão, o Dreketi; repescagem com o último da 1ª divisão (fora da edição): o Tailevu Naitasiri perdeu a repescagem para o Nadroga (1-1 e 1-2)
- 2009: zonas Centro-Leste (o Levuka e o Lami foram descredenciados) e Oeste de Viti Levu; Vanua Levu em dois grupos de 3 (sem os jogos: o Savusavu venceu o Nadogo e o Seaqaqa duas vezes, o Dreketi venceu o Bua duas vezes por 2-0) e a final de Vanua Levu; repescagem com o último da 1ª divisão (fora da edição): o Savusavu perdeu a repescagem para o Nasinu (1-2 e 1-2)
- 2010: zonas Sul (o Lami desistiu) e Oeste de Viti Levu (3 jogos da Oeste sem placar); Vanua Levu num dia só (31/07 e 01/08): dois grupos de 3, semifinais e final; a final nacional teve um jogo extra (2-0 na prorrogação); acesso: o Savusavu ganhou a repescagem do Nasinu (1-0 e 0-0) e subiu
- 2013: o Dreketi ganhou a final (jogo extra 3-1 em Ba, depois de 1-1 e 1-1), mas ninguém subiu: a 1ª divisão foi reduzida a 8 clubes em 2014
- 2014: das zonas só as tabelas (o "Northland Tailevu" da RSSSF é o Tailevu North); acesso: o Tailevu Naitasiri subiu
- 2015: quatro subzonas (só as tabelas; a Oeste com um jogo a menos), as finais de Viti Levu e de Vanua Levu e a final; o Dreketi foi campeão pelo gol fora de casa (2-2 e 0-0); acesso: o Dreketi subiu
- 2016: três zonas (só as tabelas) e o triangular de acesso entre os campeões; acesso: o Rakiraki subiu
- 2017: das zonas só os vencedores (Viti Levu: Tavua; Vanua Levu: Seaqaqa) e a final; acesso: o Tavua subiu
- 2018: a RSSSF só diz "Promoted: Nasinu" (fiji2018, linha 163) e a Wikipédia dá o Nasinu como vencedor de Viti Levu e promovido; o acesso foi decidido num triangular de ida e volta entre Nasinu, Lami e Savusavu (Fiji Village, 13 e 21/08/2018: Nasinu 1-0 Savusavu, Nasinu 1-0 Lami; a FBC dá o 1-1 com o Lami em Nausori, que deu o acesso); a ordem do Lami e do Savusavu não é conhecida (FIJ2-003); acesso: o Nasinu subiu
- 2019: zonas de Viti Levu (jogos da matriz da Wikipédia, sem data) e de Vanua Levu (jogos da plataforma da OFC, com data e estádio) e o quadrangular de acesso entre os dois primeiros de cada zona (RSSSF); acesso: o Navua subiu
- 2020: jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; acesso: o Nadroga subiu
- 2021: não houve final: os times de Vanua Levu abriram mão do mata-mata com o campeão de Viti Levu, e o Tailevu Naitasiri subiu direto; o Nasinu, 2º de Viti Levu, também subiu (a 1ª divisão passou a 10 clubes); Vanua Levu em turno único
- 2022: das zonas só as tabelas (Viti Levu com 4 times em turno triplo); acesso: o Tavua subiu
- 2023: acesso: o Nasinu subiu
- 2024: jogos da RSSSF; hora e estádio da plataforma da federação (os placares batem); acesso: o Tavua subiu
- 2025: jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; acesso: o Tailevu Naitasiri subiu
- 2026: jogos das zonas pela plataforma da federação (data, hora e estádio); tabelas e final pela RSSSF; o Seaqaqa foi campeão nos pênaltis (1-1 e 2-2, 7-6 nos pênaltis); acesso: o Seaqaqa subiu

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Tailevu Naitasiri: 7
- Savusavu: 4
- Nasinu: 3
- Tavua: 3
- Navua: 2
- Nadroga: 2
- Rakiraki: 2
- Dreketi: 2
- Seaqaqa: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1985 | Tailevu Naitasiri | Savusavu |
| 1986 | Navua | Tavua |
| 1998 | Nasinu | Savusavu |
| 1999 | Nadroga | Rewa |
| 2003 | Rakiraki | Dreketi |
| 2004 | Tailevu Naitasiri | Savusavu |
| 2005 | Tailevu Naitasiri | Taveuni |
| 2006 | Savusavu | Rakiraki |
| 2007 | Savusavu | Rakiraki |
| 2008 | Tailevu Naitasiri | Dreketi |
| 2009 | Savusavu | Tailevu Naitasiri |
| 2010 | Savusavu | Tailevu Naitasiri |
| 2013 | Dreketi | Nasinu |
| 2014 | Tailevu Naitasiri | Savusavu |
| 2015 | Dreketi | Nasinu |
| 2016 | Rakiraki | Bua |
| 2017 | Tavua | Seaqaqa |
| 2018 | Nasinu | — |
| 2019 | Navua | Lami |
| 2020 | Nadroga | Bua |
| 2021 | Tailevu Naitasiri | — |
| 2022 | Tavua | Seaqaqa |
| 2023 | Nasinu | Savusavu |
| 2024 | Tavua | Bua |
| 2025 | Tailevu Naitasiri | Seaqaqa |
| 2026 | Seaqaqa | Tavua |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/fij-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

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

- **Edições sem jogos** (3): 1985, 1998, 2018.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 26 edições (1985, 1986, 1998, 1999, 2003-2010, 2013-2026): zonas como grupos e a final nacional; a repescagem com o último da 1ª só na observação; fora os 9 anos só com a repescagem.
- Cinco jogos viraram "awd" com o placar da tabela publicada (2019, 2020, 2025), sem o motivo na fonte: confirmar.
- 2026: 5 linhas da tabela não fecham com os jogos da plataforma da federação (ficam os placares dos jogos); 2018 só com o campeão (Nasinu, "Promoted"); 2021 com campeão sem final.
- Os artilheiros das zonas da plataforma (2019-2026) não entraram.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/fij-2.md`):

- FIJ2-003 (baixa) A 2018 (playoff) — 2018: Fiji Village de 13/08/2018: o playoff foi um triangular em ida e volta entre Nasinu, Lami e Savusavu; Nasinu 1-0 Savusavu (Ganilau Park) e Nasinu 1-0 Lami. Fiji Village de 21/08/2018: 'a draw or a win sends Nasinu into t
- FIJ2-004 (baixa) B acesso — 2021: RSSSF fiji2021: 'Nasinu were promoted as the top level was extended to 10 clubs for 2022'; o Nasinu está na fij-1 de 2022. | SUGESTÃO: deixar como está (D-31: edição sem final tem só o campeão) e só citar o Nasinu na obs
- FIJ2-006 (baixa) C texto do W.O. — 2019, 2025: Só a tabela conta 3-0; a plataforma (2025) e a matriz da Wikipédia (2019) dão o placar de campo sem nota. Em 2019 pode ser também erro de digitação da matriz. | SUGESTÃO: 'placar da tabela oficial (3-0), motivo não publi
- FIJ2-010 (baixa) C data com '?' — 2023: RSSSF fiji2023: 'Round 5 [Jun 24?]', com o '?'. A rodada 4 também é de 24/06, sem '?'. | SUGESTÃO: deixar a data vazia, com 'RSSSF: [Jun 24?]' na observação, como nos jogos de 1999 ('Sep ?'); fonte: fiji2023; mexer em: o
- FIJ2-011 (baixa) D artilheiros — 2020, 2024, 2026: A lista de artilheiros das zonas da plataforma e a Wikipédia en fecham em 2026: Henry Rabuka (Dreketi), Lisala Bonatoba (Seaqaqa), Ratu Dau (Tavua) e Sahil Naresh (Lami), 6 gols cada ('Play-off goals don't count'). A Wik

## 10. Arquivos e comandos

Código em `coleta/fij-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar.py` | Baixa as fontes da 2ª divisão de Fiji (fij-2) que não estão na pasta da fij-1: |
| `importar.py` | 2ª divisão de Fiji (fij-2): o 2º nível da liga dos distritos (Senior Division, Premier League (Second Level), Second |
| `plataforma.py` | Leitores das fontes da fij-2 que não são a RSSSF: |

- Fontes baixadas: `data/coleta/fij-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/fij-2/pacote/`; relatório: `docs/coleta/fij-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/fij-2/baixar.py
python coleta/fij-2/importar.py
python coleta/fij-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py fij-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

