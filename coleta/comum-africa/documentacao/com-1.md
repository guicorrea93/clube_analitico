# Campeonato Comorense (`com-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/com-1/pacote/`, do código `coleta/com-1/` e do relatório `docs/coleta/com-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 34, de 1979/80 a 2025/26; 13 sem jogos.
- **Jogos:** 89 (87 com placar); **gols:** 224; **gols com autor:** 55 (25%); **cartões:** 0.
- **Clubes:** 24; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 51 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional de Comores (a fase nacional, o torneio entre os campeões das ilhas de Ngazidja, Ndzuani e Mwali) de 1979/80 a 2025/26, como a lista de campeões da RSSSF: os 34 títulos conhecidos. Os anos com o campeão desconhecido ficam de fora, e também as ligas das ilhas. De 1979/80 a 2005, só o campeão; os jogos começam em 2006.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Comores (com-1): de 1979/80 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): os 34 títulos
conhecidos da lista da RSSSF (tablesc/comochamp.html, "Number of Known Titles (34)"), todas as edições com campeão.
- Só a fase nacional (o torneio entre os campeões das três ilhas: Ngazidja, Ndzuani e Mwali), como em Cabo Verde. As
  ligas das ilhas, a Coupe des Comores e os torneios ficam de fora.
- Os anos com o campeão "not known" na lista (1980/81 a 1984/85, 1986/87 a 1988/89, 1993/94, 1996/97, 1997/98, 1999/00
  e 2002/03) ficam de fora, como em Essuatíni, Togo e Botsuana. 1997/98 fica de fora mesmo com a US Zilimadjou na
  Wikipédia (en, fr, pt) e no ogol (pode ser o título de Ngazidja de 1998); a tabela "Championnat des Comores 1999/00"
  (3 clubes de Ngazidja, "not final") também. A 2026/27 (em andamento) fica de fora.
- 1992/93: a US Zilimadjou campeã, com a nota da RSSSF ("unclear whether 1993 title was official").
- 2003/04: Belle Lumière (Djaezi), como a lista da RSSSF e a Wikipédia fr, com nota (a página como04 da própria RSSSF, a
  Wikipédia en e o ogol dão o Elan Club).
- 2005: só o campeão (Coin Nord), sem os jogos da "Coupe de Champions 2005" da página (vencida pela Chirazienne).
- 2006: só a final (AJSM 2-1 Fomboni Club), marcada como incompleta (o Elan Club, campeão de Ngazidja, não aparece
  jogando).
- 2018: a dedução de 3 pontos do Fomboni e do Volcan (tabela publicada) e o desempate dado 0-3 ao Volcan.
- Rótulos como a lista da RSSSF: duas metades até 2003/04, ano civil de 2005 a 2019 e duas metades de 2019/20 em diante
  (as páginas de 2020 a 2026 dizem "Championnat des Comores 2020" ... "2026", que a lista rotula 2019/20 ... 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (como01 ... como09, como2010 ... como2026), recortada na
seção da fase nacional (ler_rsssf.secao e FIM_SEMPRE). De 1979/80 a 1998/99 não há página: só o campeão da lista; de
2000/01 a 2005 as páginas não trazem jogos da fase nacional. O ogol ("Campeonato das Ilhas Comores") tem os jogos de 2016
a 2022/23: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 34, de 1979/80 a 2025/26, os títulos conhecidos da lista de campeões da RSSSF (`comochamp.html`, "Number of Known Titles (34)"): todas com campeão. Rótulos como a lista: duas metades até 2003/04, ano civil de 2005 a 2019 e duas metades de 2019/20 em diante (as páginas de 2020 a 2026 dizem "Championnat des Comores 2020" ... "2026"). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, com o vice só em 1992/93; a fase nacional das páginas de temporada: de 1979/80 a 1998/99 não há página, de 2000/01 a 2005 só o campeão, 2006 só a final, de 2007 em diante todos os jogos); ogol (Campeonato das Ilhas Comores: os jogos de 2016 a 2022/23, para conferir data e placar); Wikipédia (a lista de campeões em inglês, 2ª fonte do campeão; o palmarès em francês, 3ª fonte; as tabelas dos artigos de temporada em inglês de 2016 a 2019, 3ª fonte da tabela).

**Clubes:** o nome mais usado pela RSSSF recente, com a cidade nos nomes genéricos ou repetidos ("Coin Nord de Mitsamiouli", "Etoile d'Or de Mirontsy"); a região é a ilha. Regras em `coleta/com-1/clubes_com.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos, com a dedução de 2018); nos anos de mata-mata (2006 a 2008 e 2013), calculada (fase alcançada), com o campeão da lista em 1º e o finalista em 2º.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (17): 1979/80, 1985/86, 1989/90, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96, 1998/99, 2000/01, 2001/02, 2003/04, 2005, 2006, 2007, 2008, 2013.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 6 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 8 | 14 | 100% | 0% | 0% | 0% | 0% | 0% | 32% | 0.0 |
| 2010s | 11 | 57 | 100% | 0% | 16% | 0% | 0% | 0% | 20% | 0.0 |
| 2020s | 6 | 18 | 100% | 0% | 33% | 0% | 0% | 0% | 31% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1979/80 a 1991/92: 1 clubes
- 1992/93: 2 clubes
- 1994/95 a 2005: 1 clubes
- 2006: 2 clubes
- 2007 a 2008: 4 clubes
- 2009 a 2012: 3 clubes
- 2013: 2 clubes
- 2014 a 2025/26: 3 clubes

**Pontos por vitória:**

- 1979/80 a 2025/26: 3

**Nome oficial:**

- 1979/80 a 2025/26: Championnat des Comores

**Formato** (fases na ordem, do edicoes.csv):

- 1979/80 a 1991/92: sem jogos (só o campeão)
- 1992/93: sem jogos (só o campeão e o vice)
- 1994/95 a 2005: sem jogos (só o campeão)
- 2006: só a final (a página não traz outros jogos da fase nacional)
- 2007 a 2008: mata-mata
- 2009 a 2012: pontos corridos
- 2013: mata-mata
- 2014 a 2017: pontos corridos
- 2018: pontos corridos + desempate
- 2019 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2007: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 17 edições
- lista de campeões da RSSSF: 13 edições
- calculada com os jogos que a página traz: 4 edições

**Observações das edições:**

- 1979/80: a RSSSF não tem a página da temporada: só o campeão da lista
- 1985/86: a RSSSF não tem a página da temporada: só o campeão da lista
- 1989/90: a RSSSF não tem a página da temporada: só o campeão da lista
- 1990/91: a RSSSF não tem a página da temporada: só o campeão da lista
- 1991/92: a RSSSF não tem a página da temporada: só o campeão da lista
- 1992/93: a RSSSF não tem a página da temporada: só o campeão (US Zilimadjou) e o vice (Faigaffe Club) da lista; a RSSSF diz "unclear whether 1993 title was official" e "US Zilimadjou reportedly won the national title for the first time in 2020"
- 1994/95: a RSSSF não tem a página da temporada: só o campeão da lista
- 1995/96: a RSSSF não tem a página da temporada: só o campeão da lista
- 1998/99: a RSSSF não tem a página da temporada: só o campeão da lista
- 2000/01: a página só dá o campeão ("Champions 2000/01: Coin Nord"), sem jogos da fase nacional (as copas e os torneios da página ficam de fora)
- 2001/02: a página só dá os participantes da fase nacional (Fomboni Club, Volcan Club e Citadelle FC) e o campeão ("Winners: Fomboni Club"), sem jogos
- 2003/04: os três campeões das ilhas (Elan Club, Belle Lumière e Etoile d'Or) jogaram em Moroni no fim de julho de 2004, sem jogos na página; campeão: Belle Lumière, como a lista da RSSSF
- 2005: a página só dá o campeão ("Winners: Coin Nord [other sources: Elan Club or Chirazienne]"); a "Coupe de Champions 2005" da página (Djoiezi, dezembro de 2005, vencida pela Chirazienne) fica de fora
- 2006: a página só traz a final (AJSM 2-1 Fomboni Club, 11/11/2006); o Elan Club, campeão de Ngazidja, é citado como participante mas não aparece jogando
- 2008: o Mwali, como sede, teve dois clubes: o Fomboni Club (campeão da ilha) e o Ouragan de Bangoma (vice)
- 2013: a liga do Mwali foi abandonada depois de duas rodadas e a ilha não teve representante: a fase nacional foi só a ida e a volta entre AS Komorozine e Enfants des Comores
- 2016: o jogo Fomboni Club x Steal Nouvel (13/11) não foi jogado ("n/p"); a tabela da página conta 5 jogos
- 2017: o Ngaya Club entrou como campeão de Ngazidja de 2016 (o título de 2017 da ilha não foi dado)
- 2018: o Fomboni FC e o Volcan Club perderam 3 pontos cada por feitiçaria ("witchcraft practices") e empataram no 1º lugar; o desempate (17/10) foi dado 0-3 ao Volcan (o Fomboni não apareceu)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Coin Nord de Mitsamiouli: 7
- US Zilimadjou: 5
- Volcan Club de Moroni: 4
- Fomboni FC: 4
- Elan Club de Mitsoudjé: 3
- Etoile du Sud de Foumbouni: 2
- Djabal FC: 2
- Ngaya Club: 2
- Belle Lumière de Djoiezi: 1
- AJSM Mutsamudu: 1
- Etoile d'Or de Mirontsy: 1
- Apaches Club de Mitsamiouli: 1
- Komorozine de Domoni: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1979/80 | Coin Nord de Mitsamiouli | — |
| 1985/86 | Coin Nord de Mitsamiouli | — |
| 1989/90 | Coin Nord de Mitsamiouli | — |
| 1990/91 | Etoile du Sud de Foumbouni | — |
| 1991/92 | Etoile du Sud de Foumbouni | — |
| 1992/93 | US Zilimadjou | Faigaffe Club |
| 1994/95 | Elan Club de Mitsoudjé | — |
| 1995/96 | Elan Club de Mitsoudjé | — |
| 1998/99 | Volcan Club de Moroni | — |
| 2000/01 | Coin Nord de Mitsamiouli | — |
| 2001/02 | Fomboni FC | — |
| 2003/04 | Belle Lumière de Djoiezi | — |
| 2005 | Coin Nord de Mitsamiouli | — |
| 2006 | AJSM Mutsamudu | Fomboni FC |
| 2007 | Coin Nord de Mitsamiouli | AJSM Mutsamudu |
| 2008 | Etoile d'Or de Mirontsy | Coin Nord de Mitsamiouli |
| 2009 | Apaches Club de Mitsamiouli | Steal Nouvel de Sima |
| 2010 | Elan Club de Mitsoudjé | Komorozine de Domoni |
| 2011 | Coin Nord de Mitsamiouli | Fomboni FC |
| 2012 | Djabal FC | Fomboni FC |
| 2013 | Komorozine de Domoni | Enfants des Comores |
| 2014 | Fomboni FC | Coin Nord de Mitsamiouli |
| 2015 | Volcan Club de Moroni | Steal Nouvel de Sima |
| 2016 | Ngaya Club | Fomboni FC |
| 2017 | Ngaya Club | Belle Lumière de Djoiezi |
| 2018 | Volcan Club de Moroni | Fomboni FC |
| 2019 | Fomboni FC | Steal Nouvel de Sima |
| 2019/20 | US Zilimadjou | Fomboni FC |
| 2020/21 | US Zilimadjou | Ngazi Sport de Mirontsy |
| 2021/22 | Volcan Club de Moroni | Steal Nouvel de Sima |
| 2022/23 | Djabal FC | Steal Nouvel de Sima |
| 2023/24 | US Zilimadjou | Etoile d'Or de Mirontsy |
| 2024/25 | US Zilimadjou | FC Djomakawé |
| 2025/26 | Fomboni FC | Volcan Club de Moroni |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2018: Volcan Club de Moroni -3
- 2018: Fomboni FC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/com-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2007 · como07:31:** [wo_v] o jogo foi dado ao Ngazi ("awarded to Ngazi; originally 1-0 but Fomboni used ineligible player"): pontos para o Ngazi Sport, sem placar dado; o 1-0 de campo fica na observação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 7)

- **1992/93:** Campeão: US Zilimadjou, como a lista da RSSSF (que conta o título entre os 34 conhecidos), a Wikipédia en e fr e o ogol; a própria RSSSF diz "unclear whether 1993 title was official" (decisão do Guilherme, 23/12: entra, com a nota). A Wikipédia pt não dá campeão.
- **1998/99:** Campeão: Volcan Club, como a lista da RSSSF, a Wikipédia en e o ogol; a Wikipédia fr ("1998-2000 Inconnu") e a pt não dão campeão.
- **2003/04:** Divergência de campeão que fica: a lista da RSSSF dá a Belle Lumière ("other source: Elan Club"), como a Wikipédia fr; a página como04 da própria RSSSF ("Champions: Elan Club (other source: Belle Lumière)"), a Wikipédia en e o ogol dão o Elan Club; a pt não dá campeão. Fica a lista da RSSSF (decisão do Guilherme, 23/12), que diz também que o Elan "won the above 3 championships and no others" (1994/95, 1995/96 e 2010).
- **2005:** Campeão: Coin Nord, como a lista da RSSSF, a Wikipédia en, fr e pt e o ogol; a página dá "other sources: Elan Club or Chirazienne". A "Coupe de Champions 2005" entre os campeões das ilhas (Djoiezi, 23 a 27/12/2005: Belle Lumière x Chirazienne, Volcan Club 1-0 Belle Lumière e a final Chirazienne 1-0 Volcan) fica de fora (decisão do Guilherme, 23/12): o Volcan aparece como campeão de Ngazidja "[??]" (pela lista das ilhas, foi o Coin Nord) e a nota diz que o torneio também foi dado como final da Coupe des Comores.
- **2007:** Disputa do 3º lugar: Fomboni Club 1-0 Ngazi Sport em campo, mas o jogo foi dado ao Ngazi (o Fomboni usou jogador irregular): entra como W.O. para o Ngazi, sem placar dado (a página não traz).
- **2008:** Sem disputa do 3º lugar: a ordem do 3º (Fomboni FC, empate na semifinal, eliminado nos pênaltis) e do 4º (Ouragan Club de Bangoma, derrota na semifinal) é a calculada.
- **2018:** A tabela publicada põe o Fomboni FC em 1º e o Volcan Club sem posição, os dois com 5 pontos (8 menos 3): o título foi decidido no desempate (Fomboni 0-3 Volcan, dado: o Fomboni não apareceu), e o Volcan fica em 1º e o Fomboni em 2º. A Wikipédia en tem a mesma tabela, com a dedução.

### Identidade dos clubes

Regras em `coleta/com-1/clubes_com.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Comores: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o mais usado pela RSSSF recente, com a cidade nos nomes genéricos ou repetidos, como os títulos
  dos artigos da Wikipédia ("Coin Nord de Mitsamiouli", "Volcan Club de Moroni", "Etoile d'Or de Mirontsy"). A região é a
  ilha (Ngazidja = Grande Comore, Ndzuani = Anjouan, Mwali = Mohéli), como a RSSSF agrupa os clubes.
- Os nomes que variam são um só: Apache Club = Apaches Club (Mitsamiouli); Komorozine = AS Komorozine = Comorozine
  (Domoni); Steal Nouvel = Steal Nouvel FC de Sima; Djabal FC = Djabal Club = Tout Puissant Djabal ("[*] aka Tout Puissant
  Djabal", 2012) = Djabal Football Club d'Iconi; Fomboni Club = Fomboni FC = Fomboni Football Club; Ngazi Sport = Ngazi
  Sports = "Ngazi" (ogol); US Zilimadjou = Union Sportive de Zilimadjou = "Zilimadjou"; AJSM (Mutsamudu) = Association de
  la Jeunesse Sportive de Mutsamudu (Wikipédia fr); Belle Lumière (Djaezi, também escrito Djoiezi) = Belle-Lumière de
  Djoiezi.
- O Etoile du Sud é de Foumbouni (Ngazidja; a lista: "Etoile du Sud (Foumboni)") e não tem nada a ver com o Fomboni FC
  (Mwali); a Wikipédia en liga o artigo "Étoile du Sud de Fomboni", mas a cidade é Foumbouni (lista da RSSSF de clubes
  de Ngazidja, Wikipédia fr): "Etoile du Sud de Foumbouni".
- O Ngazi Sport da fase nacional é o de Mirontsy (Ndzuani); há um "Ngazi (Mvuni)" em Ngazidja, que não joga a fase
  nacional: daí "Ngazi Sport de Mirontsy".
- Nomes genéricos ganham a cidade, mesmo sem colisão hoje (outros agentes coletam ao mesmo tempo): "Etoile d'Or de
  Mirontsy", "Etoile du Centre de Salamani", "FCN Espoir de Nioumachoua", "Ouragan Club de Bangoma", "Belle Lumière de
  Djoiezi".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada. As grafias com apóstrofo chegam de dois jeitos: a chave tira o apóstrofo ("d'Or" -> "dor") e o
ler_rsssf o troca por espaço ("d Or"): as regras aceitam os dois.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1980/81 a 1984/85, 1986/87 a 1988/89, 1993/94, 1996/97, 1997/98, 1999/00 e 2002/03 (campeão "not known"), 2026/27 (em andamento), as ligas das ilhas, a Coupe des Comores, as copas das ilhas e os torneios.
- **Edições sem jogos** (13): 1979/80, 1985/86, 1989/90, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96, 1998/99, 2000/01, 2001/02, 2003/04, 2005.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1979/80 a 2005 só com o campeão da lista da RSSSF (13 edições). De 1979/80 a 1998/99 a RSSSF não tem página; de 1999/00 a 2005 as páginas não trazem jogos da fase nacional. 2006 só com a final (o Elan Club, campeão de Ngazidja, é citado mas não aparece jogando). As 13 temporadas com o campeão "not known" ficam de fora. Fonte que resolveria: o arquivo da Fédération de Football des Comores ou a imprensa (Al-Watwan).
- Decisões do Guilherme (23/12, opção A em todas): os anos "not known" ficam de fora, inclusive 1997/98 (a Wikipédia e o ogol dão a US Zilimadjou); 2003/04 com a Belle Lumière; 1992/93 com a nota "unclear whether 1993 title was official"; 2005 só com o campeão, sem a Coupe de Champions; só a fase nacional; 1999/00 fora; 2006 incompleta; 2018 com a dedução e o desempate; rótulos da RSSSF.
- Campeões a conferir: em 2003/04 a lista da RSSSF e a Wikipédia fr dão a Belle Lumière, e a página como04 da própria RSSSF, a Wikipédia en e o ogol dão o Elan Club. Em 1998/99 a Wikipédia fr e a pt não dão campeão. Em 2005 a página diz "other sources: Elan Club or Chirazienne".
- 2007: a disputa do 3º lugar (Fomboni Club 1-0 Ngazi Sport em campo) foi dada ao Ngazi, sem placar dado, e entra como W.O. pelo CORRIGE. 2008 não teve disputa do 3º lugar: o 3º e o 4º são calculados. 2018 entra com a dedução de 3 pontos dos dois primeiros e o desempate dado 0-3 ao Volcan.
- Artilheiros: nenhum. Não há lista da fase nacional (a da Wikipédia en, de 2022–23, é da liga de Ngazidja), e a contagem dos gols com autor só daria empates de 1 gol. Autores dos gols em 55 de 224 gols; cartões, nenhum. Os estádios vêm no cabeçalho da data e não foram lidos.
- Identidade a conferir: o Etoile du Sud de Foumbouni (a Wikipédia en liga o artigo "Étoile du Sud de Fomboni") e o Ngazi Sport de Mirontsy (há um Ngazi de Mvuni em Ngazidja). O ogol bate nos 33 jogos de 2016 a 2022/23, sem mando trocado e sem placar diferente.

## 10. Arquivos e comandos

Código em `coleta/com-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato nacional de Comores no ogol ("Campeonato das Ilhas Comores") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Comores para data/coleta/com-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Comores, em inglês ("Comoros Premier League"), em |
| `clubes_com.py` | Identidade dos clubes de Comores: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Comores (com-1): de 1979/80 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Comores, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Comores e grava o pacote em data/coleta/com-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato nacional de Comores: o trecho da fase nacional ("Championnat des Comores |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/cpv-1/outras_fontes.py; o ogol tem os jogos de Comores de 2016 a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/com-1/wikipedia/en_<temporada>.txt: "2016 Comoros |

- Fontes baixadas: `data/coleta/com-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-com-1/`.
- Pacote: `data/coleta/com-1/pacote/`; relatório: `docs/coleta/com-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/com-1/baixar_ogol.py
python coleta/com-1/baixar_rsssf.py
python coleta/com-1/baixar_wikipedia.py
python coleta/com-1/importar.py
python coleta/com-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py com-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

