# Campeonato Bahamense (`bah-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/bah-1/pacote/`, do código `coleta/bah-1/` e do relatório `docs/coleta/bah-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 27, de 1991/92 a 2025/26; 6 sem jogos.
- **Jogos:** 919 (884 com placar); **gols:** 4124; **gols com autor:** 122 (3%); **cartões:** 0.
- **Clubes:** 29; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 27 edições; **tabelas publicadas guardadas para conferência:** 200 linhas.
- **No banco:** ainda não; **último commit do pacote:** 970f7a5d7.
- **Observação da competição:** Títulos nacionais das Bahamas da lista de campeões da RSSSF (26, de 1991/92 a 2025/26) e 2020, abandonado sem campeão. De 1991/92 a 2002/03 o título saía de uma final entre os campeões da liga de New Providence (Nassau) e da de Grand Bahama: a edição é só essa final (o jogo em 5 anos; nos outros, só o campeão). De 2008/09 em diante a BFA Senior League, a liga nacional que nasceu da fusão das duas, com os jogos das páginas da RSSSF (2009/10, 2015/16 e 2016/17 com parte dos jogos).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão das Bahamas (bah-1), uma por título, como na lista de campeões da RSSSF (tablesb/bahamachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 26 títulos nacionais da lista, de 1991/92 a 2025/26, e 2020,
abandonado sem campeão (27 edições):

- 1991/92 a 2002/03 (11 títulos): o campeonato nacional era uma final entre o campeão da New Providence Football League (NPFL,
  de Nassau) e o da Grand Bahama Football League. A edição é só essa final: com o jogo em 1991/92, 1995/96, 1999/00, 2000/01 e
  2002/03; nos outros anos só o campeão (sem página, ou a página não tem a final). As ligas regionais (NPFL e Grand Bahama),
  que as páginas também trazem, ficam de fora, como a Coupe Vincent do Haiti;
- 2008/09 a 2025/26 (15 títulos e 2020 abandonado): a BFA Senior League, a liga nacional que nasceu em 2008 da fusão das duas
  ligas ("formerly New Providence Football League"). As temporadas têm o rótulo da lista ("2011" é a página bahama2011,
  "Bahamas 2010/11"; "2013" é o ano civil de 2013, página bahama2013; "2013/14" é a página bahama2014);
- ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007: a lista dá só o campeão da NPFL,
  entre colchetes), 2008 e 2021 (não houve), a Grand Bahama FL, a NPFL antiga (1969/70 a 1991), a liga de Abaco, as copas, as
  2ªs divisões e 2026/27, em andamento.
```

**Edições:** 27, uma por título nacional da lista de campeões da RSSSF (`bahamachamp.html`, 26 títulos de 1991/92 a 2025/26), e 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A). De 1991/92 a 2002/03 (11 títulos) o campeonato nacional era uma final entre o campeão da New Providence Football League (Nassau) e o da Grand Bahama Football League: a edição é só essa final, como a Coupe Vincent do Haiti. De 2008/09 em diante (15 títulos e 2020) a BFA Senior League, que nasceu em 2008 da fusão das duas ligas. As temporadas têm o rótulo da lista: "2011" é a temporada 2010/11 (página bahama2011) e "2013" o ano civil de 2013. Ficam de fora as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007: a lista dá só o campeão da NPFL, entre colchetes), 2008 e 2021 (não houve), a Grand Bahama FL, a NPFL antiga, a liga de Abaco, as copas, as 2ªs divisões e 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/bah-1/clubes_bah.py` (Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United; University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2013/14.
- **Edições sem tabela para conferir** (15): 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2002/03, 2009/10, 2015/16, 2016/17, 2020.
- **Edições com menos jogos que o esperado:** 2013/14 (96 de 101).
- **Edições só com parte dos jogos** (a página não traz todos; 3): 2009/10, 2015/16, 2016/17.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2025/26 (72 de 64).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 9 | 3 | 67% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 4 | 92 | 92% | 0% | 52% | 0% | 0% | 1% | 32% | 0.0 |
| 2010s | 9 | 429 | 99% | 0% | 8% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 5 | 395 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991/92: 2 clubes
- 1992/93 a 1994/95: 0 clubes
- 1995/96: 2 clubes
- 1996/97 a 1998/99: 0 clubes
- 1999/00 a 2002/03: 2 clubes
- 2008/09: 7 clubes
- 2009/10: 9 clubes
- 2011: 7 clubes
- 2011/12: 8 clubes
- 2013: 10 clubes
- 2013/14: 11 clubes
- 2014/15: 13 clubes
- 2015/16: 8 clubes
- 2016/17: 10 clubes
- 2017/18 a 2018/19: 11 clubes
- 2020 a 2022/23: 10 clubes
- 2023/24: 11 clubes
- 2024/25: 12 clubes
- 2025/26: 9 clubes

**Pontos por vitória:**

- 1991/92 a 2025/26: 3

**Nome oficial:**

- 1991/92 a 2002/03: BFA National Championship <ano>
- 2008/09 a 2025/26: BFA Senior League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1991/92: mata-mata
- 1992/93 a 1994/95: só o campeão
- 1995/96: mata-mata
- 1996/97 a 1998/99: só o campeão
- 1999/00 a 2002/03: mata-mata
- 2008/09: pontos corridos
- 2009/10: jogos incompletos; pontos corridos
- 2011 a 2013/14: pontos corridos
- 2014/15: 2 grupos
- 2015/16: jogos incompletos; pontos corridos
- 2016/17: jogos incompletos; 2 grupos + pontos corridos
- 2017/18: pontos corridos
- 2018/19: pontos corridos + mata-mata
- 2020 a 2023/24: pontos corridos
- 2024/25: pontos corridos + 2 grupos
- 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2016/17: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2018/19: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024/25: Primeira fase (liga); Fase final (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 16 edições
- lista de campeões da RSSSF: 6 edições
- calculada: 5 edições

**Observações das edições:**

- 1992/93: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada (a página bahama93 tem só 4 jogos da liga de New Providence)
- 1993/94: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada
- 1994/95: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada
- 1996/97: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada
- 1997/98: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada
- 1998/99: só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada (a página bahama99 tem só 2 jogos da liga de New Providence e o topo da tabela dela)
- 2009/10: jogos incompletos: a página da RSSSF tem parte dos jogos (dos outros, só quem venceu, ou nem isso: "-")
- 2015/16: jogos incompletos: a página da RSSSF tem só alguns jogos ("Known Results") e a tabela final noticiada ("Reported Final Table")
- 2016/17: jogos incompletos: a página da RSSSF tem só parte dos jogos e as tabelas noticiadas ("Reported"), que ela mesma diz inconsistentes
- 2020: campeonato abandonado (lista da RSSSF: "abandoned"; pandemia de covid-19), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Bears FC: 7
- Western Warriors SC: 5
- United FC: 4
- Cavalier FC: 4
- University of the Bahamas FC: 2
- Freeport RFC: 1
- Abacom United: 1
- Lyford Cay FC: 1
- Dynamos FC: 1
- Sem campeão: 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1991/92 | United FC | Foto Factory Snappers |
| 1992/93 | United FC | — |
| 1993/94 | United FC | — |
| 1994/95 | United FC | — |
| 1995/96 | Freeport RFC | United FC |
| 1996/97 | Cavalier FC | — |
| 1997/98 | Cavalier FC | — |
| 1998/99 | Cavalier FC | — |
| 1999/00 | Abacom United | Cavalier FC |
| 2000/01 | Cavalier FC | Abacom United |
| 2002/03 | Bears FC | Abacom United |
| 2008/09 | Bears FC | Caledonia FC |
| 2009/10 | Bears FC | Lyford Cay FC |
| 2011 | Bears FC | Lyford Cay FC |
| 2011/12 | Bears FC | Cavalier FC |
| 2013 | Bears FC | Lyford Cay FC |
| 2013/14 | Lyford Cay FC | United FC |
| 2014/15 | Western Warriors SC | — |
| 2015/16 | Bears FC | Western Warriors SC |
| 2016/17 | Western Warriors SC | — |
| 2017/18 | University of the Bahamas FC | Western Warriors SC |
| 2018/19 | Dynamos FC | Cavalier FC |
| 2020 | — | — |
| 2022/23 | Western Warriors SC | United FC |
| 2023/24 | Western Warriors SC | University of the Bahamas FC |
| 2024/25 | Western Warriors SC | Dynamos FC |
| 2025/26 | University of the Bahamas FC | Lyford Cay FC |

**Rebaixados marcados na classificação:** 1 em 1 edições (só onde a tabela publicada marca a queda); quem mais caiu: VBS FC (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bah-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **bahama00 · 18:** «[Oct 22]» → «[Oct 22, 2000]»: data sem o ano (a final é depois da liga de 1999/2000)
- **bahama03 · 13:** «[asdet]» → «[aet; golden goal]»: sigla da prorrogação com gol de ouro
- **bahama09 · 40:** «Danny Lockhart 54, Duckerno» → «Danny Lockhart 54; Duckerno»: falta o ";" entre os autores dos dois lados
- **bahama2017 · 160:** «[until Feb 9]» → «[dates unknown; until Feb 9]»: nota de data lida como autores dos gols
- **bahama2020 · 88:** «[tba]» → «[date unknown]»: nota de data lida como autores dos gols
- **bahama2024 · 130:** «[awarded 3-0; abandoned at 0-0,» → «[awarded 3-0; abandoned at 0-0, Inter U-17 walked off]»: nota que continua na linha de baixo
- **bahama2024 · 131:** «Inter U-17 walked off]» → «»: nota que continua na linha de baixo
- **bahama2026 · 30:** «withdrew or excluded after round 16;» → «8   2  2  4  10-14   8  [withdrew or excluded after round 16; results rounds 10-16 annulled]»: campanha de quem saiu numa 2ª linha
- **bahama2026 · 31:** «results rounds 10-16 annulled   8   2  2  4  10-14   8» → «»: campanha de quem saiu numa 2ª linha
- **bahama2026 · 195:** «withdrew or excluded after round 16;» → «8   2  2  4  10-14   8  [withdrew or excluded after round 16; results rounds 10-16 annulled]»: campanha de quem saiu numa 2ª linha
- **bahama2026 · 196:** «results rounds 10-16 annulled   8   2  2  4  10-14   8» → «»: campanha de quem saiu numa 2ª linha

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2025/26 · bahama2026:128:** [anulado, gm = None, gv = None] W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 ("annulled; had been awarded 3-0")
- **2025/26 · bahama2026:132:** [anulado, gm = None, gv = None] W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 ("annulled; had been awarded 0-3")

### Divergências entre fontes já explicadas (`EXPLICACOES`, 36)

- **1991/92:** o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (a página chama a final de "Second annual BFA Bahama Cup National Championship": a 1ª edição, 1990/91, não está na lista da RSSSF)
- **1991/92:** JS Johnson United é o United FC (a fonte da página é a história do United FC; clubes_bah.py)
- **1992/93:** JS Johnson United é o United FC (clubes_bah.py)
- **1993/94:** Britam United é o United FC (a lista: "Britam United now apparently known as United FC")
- **1994/95:** Britam United é o United FC (a lista: "Britam United now apparently known as United FC")
- **1995/96:** o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (sem data)
- **1995/96:** o campeão jogou como Pub on the Mall Red Dogs, de Freeport (o Freeport RFC, o único clube de Grand Bahama campeão nacional: a lista)
- **1999/00:** o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora
- **1999/00:** a página dá a final como "[Oct 22]", sem o ano: aqui 22/10/2000, porque é a final dos campeões de 1999/2000 (em outubro de 1999 a liga de New Providence nem tinha começado)
- **1999/00:** o Abacom United é de Marsh Harbour (ilha de Abaco), mas jogava a liga de Grand Bahama
- **2000/01:** o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (a final foi para a prorrogação)
- **2002/03:** o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (2-1 com gol de ouro na prorrogação: "asdet")
- **2008/09:** a 1ª temporada da BFA Senior League, a liga nacional que nasceu da fusão das ligas de New Providence e de Grand Bahama ("formerly New Providence Football League"); a liga juvenil de Grand Bahama, no fim da página, fica de fora
- **2009/10:** a página tem 48 dos 72 jogos: em 13 diz só quem venceu ("bt"/"lt", às vezes com os placares possíveis), 23 vêm sem resultado ("-") e United x Cavalier é empate sem placar ("drw", "3-3 or 4-4"), que entra como empate sem gols conhecidos; a classificação é a tabela final da página
- **2009/10:** o Sharks FC desistiu depois do jogo com o IM Bears e os jogos que faltavam foram dados aos adversários ("all their remaining matches were awarded 0-3 against them")
- **2011:** a lista e a página chamam de "2011" a temporada 2010/11 (página bahama2011)
- **2011:** o Sharks FC desistiu antes de jogar ("Sharks FC withdrew")
- **2013:** a temporada foi só no 1º semestre de 2013, com 7 rodadas em vez de 9 ("due to time constraints")
- **2013:** VBS x Boca não foi jogado e foi dado como empate 0-0 ("not played; awarded 0-0"), como a tabela conta
- **2013/14:** dois clubes chamados Lyford Cay: o Lyford Cay FC (Dragons) e a reserva, "Lyford Cay" (Warriors), aqui Lyford Cay Warriors
- **2013/14:** a tabela de 23/03/2014 fecha com os jogos até lá; a tabela final (101 jogos) não fecha: depois de 23/03 a página não tem todos os jogos (dois "unk", BahaMar x Dynamos e Lyford Cay x Dynamos, e uns 4 que faltam) e o jogo abandonado COB x Lyford Cay FC (falta de luz, aos 76') não tem o destino na página; a classificação é a tabela final, na ordem dela ("teams ranked on points per match ratio": os jogos que faltavam não foram jogados)
- **2013/14:** o Super Stars FC foi excluído por indisciplina, sem campanha na tabela
- **2014/15:** a fase de grupos está completa; os playoffs não têm jogos na página ("results not available") e o Western Warriors foi noticiado campeão em 27/04/2015: a classificação junta os dois grupos por pontos, com o campeão no topo e sem vice
- **2014/15:** a última rodada do grupo A tem os resultados deduzidos pela página ("results inferred")
- **2015/16:** a página tem só 6 jogos ("Known Results") e a tabela final noticiada ("Reported Final Table", que soma saldo -5): a classificação é essa tabela
- **2016/17:** a página avisa que a federação não publicou nada consistente ("unable to report with any sort of consistency"): a 1ª fase tem os jogos (em 2 só quem venceu; o empate sem placar COB x Baha Juniors, "drw", entra como empate sem gols conhecidos) e tabelas noticiadas com gols errados; a 2ª fase (Championship Division e Shield Division) tem só 5 jogos (um deles o empate sem placar Dynamos x Bears, "drw", que também entra) e as tabelas de 9/02/2017, que a página diz matematicamente impossíveis; o Western Warriors foi noticiado campeão em 26/03/2017
- **2016/17:** a classificação é a ordem das tabelas de 9/02 da 2ª fase (Championship, depois Shield, que a página numera do 6º ao 10º), com o campeão no topo e sem vice; os números são os dos jogos que a página tem
- **2017/18:** o Kickers FC desistiu e os jogos dele foram anulados ("withdrew; results annulled"): fica fora da classificação
- **2017/18:** o College of the Bahamas FC passou a se chamar University of the Bahamas FC, e o Lyford Cay FC, Westside SC-Renegades FC (a página)
- **2018/19:** duas divisões na fase regular (Oceanic e Atlantic), em que cada clube joga duas vezes com os da sua e uma com os da outra; depois semifinais, disputa do 3º lugar e final
- **2018/19:** o Western Warriors ("Titans") e o Baha Juniors ("Blue") jogaram junto com as reservas, Western Warriors Gladiators e Baha Juniors Yellow, que aqui são outros clubes
- **2020:** o Bahamas First Stars desistiu antes de jogar; 3 jogos da 6ª rodada ficaram sem data ("tba") e não foram jogados antes da parada
- **2022/23:** o Seventeen FC é o Inter Nassau FC U-17 (2023/24: "Seventeen FC were renamed Inter Nassau FC U-17")
- **2024/25:** a fase final em duas divisões, sem pontos levados da fase regular: a Division 1 (os 6 primeiros) decide o título e a Division 2 (os 6 últimos) a ordem do 7º ao 12º; a classificação é a ordem das duas tabelas, com os números da fase regular e da fase final somados
- **2024/25:** o Western Warriors SC passou a se chamar Western Warriors Titans com a entrada da reserva, o Western Warriors Gladiators (outro clube)
- **2025/26:** o Baha Juniors saiu depois da 16ª rodada: os jogos dele das rodadas 1 a 9 valeram e os das rodadas 10 a 16, anulados; os que faltavam não foram jogados ("n/p"); fica em 9º, sem posição na página, com a campanha das rodadas 1 a 9

### Identidade dos clubes

Regras em `coleta/bah-1/clubes_bah.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão das Bahamas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/bahamachamp.html, em data/coleta/bah-1/rsssf/) e as notas das páginas das temporadas. Os nomes de patrocinador saem
("IM" = Insurance Management, "Cole Albury", "Mosley Burnside", "Beck's", "JS Johnson", "Britam", "Gunite Pool"...):
- Bears FC = IM Bears FC = Beck's Bears = Cole Albury (Insurance) Bears = Mosley Burnside Bears = Tropigas (a lista: "their
  original name of Tropigas, under which they were founded in the mid-1960s, was changed to Beck's Bears");
- United FC = JS Johnson United = Britam United = Nick's Body Shop (a lista: "Britam United now apparently known as United
  FC; they were earlier known as Nick's Body Shop"; a fonte das páginas de 1991/92 e 1992/93, com os títulos do JS Johnson
  United, é a história do United FC: unitedfootballclub.teamsnapsites.com/history); "United FC Orange" (2020) é ele;
- Freeport RFC = Pub on the Mall Red Dogs = Freeport FC (a lista: "played as Pub on the Mall Red Dogs"; antes Cambridge,
  Campari, Paint Fair Corona e Stella Athletic, nomes que não aparecem nas edições daqui);
- University of the Bahamas FC = College of the Bahamas FC = COB = Univ. of the Bahamas Mingoes = UB Mingoes (2017/18:
  "College of the Bahamas FC were renamed University of the Bahamas FC");
- Lyford Cay FC = Lyford Cay Dragons = Westside SC-Renegades FC = Renegades (2017/18: "Lyford Cay FC were renamed Westside
  SC-Renegades FC"; a lista: "Lyford Cay FC (now Westside SC-Renegades FC)"); em 2013/14 "Lyford Cay" sozinho é o Lyford Cay
  Warriors (edicoes.py, nomes da edição), a reserva ("Lyford Cay (aka Lyford Cay Warriors) the reserve team"), que jogou junto;
- Western Warriors SC = Western Warriors SC Titans = Western Warriors Titans = WW Titans (2018/19: "Titans are the first side
  of Western Warriors"; 2024/25: "renamed Western Warriors Titans"); a reserva Western Warriors Gladiators é outro clube;
- Baha Juniors FC = Baha Juniors FC Blue (2018/19: "Blue are the first side of Baha Juniors"); o Baha Juniors Yellow é outro;
- Inter Nassau FC U-17 = Seventeen FC (2023/24: "Seventeen FC were renamed Inter Nassau FC U-17"); o Inter Nassau BLS é outro;
- Breezes Eagles = Breezes FC; Future Stars = Future Stars FC; Abacom United (Marsh Harbour, em Abaco; jogava a liga de Grand
  Bahama);
- separados por falta de fonte que os ligue: Caledonia FC (2008/09) e os Caledonia Celtic/Thistle/United da NPFL (fora daqui;
  o "Caledonia Celtic" do ogol de 2008/09 é só o nome do ogol do Caledonia FC, com os mesmos 12 jogos: BAH1-002);
  Super Stars FC (Nassau) e os Superstars de Grand Bahama; Future Titans FC (2020) e Future Stars; IM Cubs (2014/15) e Bears;
- homônimo de clube do banco leva o país: Boca FC (Bahamas), Future Stars (Bahamas; o de Antígua e Barbuda já está no banco) e
  University of the West Indies (Bahamas; o de Barbados está na brb-1, 22/12/2026).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (6) e com parte dos jogos (3):** 1992/93, 1993/94, 1994/95, 1996/97, 1997/98 e 1998/99 só o campeão (sem página, ou a página não tem a final); 2009/10, 2015/16 e 2016/17 com parte dos jogos (a classificação é a tabela da página).
- **Edições sem jogos** (6): 1992/93, 1993/94, 1994/95, 1996/97, 1997/98, 1998/99.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Quatro edições da era da final nacional têm só o campeão, sem página da RSSSF: 1993/94, 1994/95, 1996/97 e 1997/98; nas de 1992/93 e 1998/99 a página não traz a final, e a de 1995/96 vem sem data. Também falta parte dos jogos de 2009/10 (48 de 72, com o "drw" United x Cavalier como empate sem placar conhecido), 2015/16 (6 jogos) e 2016/17 (a 2ª fase quase toda), além dos playoffs de 2014/15. Fonte que resolveria: a BFA (Bahamas Football Association), os jornais The Tribune e The Nassau Guardian, e o ogol para 1991/92 a 2002/03.
- A tabela final de 2013/14 não fecha com os jogos: depois de 23/03/2014 faltam uns 4 jogos, há 2 sem resultado ('unk') e o abandonado COB x Lyford Cay FC não tem destino. A classificação é a tabela final da página, ordenada por pontos por jogo.
- Identidades das notas da RSSSF: Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United ('apparently'); University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans. Ficam separados por falta de fonte: Future Titans FC (2020) e Future Stars, IM Cubs e Bears, Caledonia FC e os Caledonia da NPFL.
- Ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007), que têm a tabela e os jogos da NPFL (escopo B); a Grand Bahama FL; a NPFL antiga; a liga de Abaco; e 2026/27, em andamento. A ESPN não cobre a liga. O ogol tem 1991/92 a 2023 (/competicao/liga-bahamas/589), baixado só para os escudos (data/cache/ogol-bah-1/); o Caledonia Celtic do ogol (2008/09) é o Caledonia FC (BAH1-002: os 12 jogos têm as mesmas datas, adversários e placares; a regra vale só em 2008 e 2009, e os Caledonia da NPFL continuam separados).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bah-1.md`):

- BAH1-001 (media) D artilheiros — 2000/01: A edição 2000/01 é só a final (1 jogo): a contagem dá os autores do jogo, não um artilheiro, e é uma fonte só (D-75; regra do PAN1-007: contagem só com 10 jogos ou mais; LCA1-003) | SUGESTÃO: tirar as 3 linhas; a Wikipéd
- BAH1-002 (baixa) E escudos (nome do ogol) — 2008/09: ogol 2008/09 (edição 6301): o "Caledonia Celtic" tem 12 jogos, com as mesmas datas, adversários e placares dos 12 do Caledonia FC no pacote | SUGESTÃO: "ogol:Caledonia Celtic:2008" nos nomes_fonte do Caledonia FC; fonte:

## 10. Arquivos e comandos

Código em `coleta/bah-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão das Bahamas para data/coleta/bah-1/rsssf/: a lista de campeões |
| `clubes_bah.py` | Identidade dos clubes da 1ª divisão das Bahamas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão das Bahamas (bah-1), uma por título, como na lista de campeões da RSSSF (tablesb/bahamachamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão das Bahamas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão das Bahamas e grava o pacote em data/coleta/bah-1/pacote/ e o relatório em docs/coleta/bah-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão das Bahamas nas páginas da RSSSF (data/coleta/bah-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/bah-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-bah-1/`.
- Pacote: `data/coleta/bah-1/pacote/`; relatório: `docs/coleta/bah-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bah-1/baixar_rsssf.py
python coleta/bah-1/importar.py
python coleta/bah-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py bah-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

