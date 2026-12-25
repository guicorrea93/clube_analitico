# Campeonato Virginense Americano (`vir-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/vir-1/pacote/`, do código `coleta/vir-1/` e do relatório `docs/coleta/vir-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 19, de 1997/98 a 2025; 1 sem jogos.
- **Jogos:** 150 (132 com placar); **gols:** 612; **gols com autor:** 74 (12%); **cartões:** 0.
- **Clubes:** 18; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 19 edições; **tabelas publicadas guardadas para conferência:** 21 linhas.
- **No banco:** ainda não; **último commit do pacote:** 970f7a5d7.
- **Observação da competição:** Título nacional das Ilhas Virgens Americanas, uma edição por título da seção "Overall championship" da lista de campeões da RSSSF (18 títulos de 1997/98 a 2025, com o vice), e 2019/20, abandonada pela covid-19. Só a fase nacional: até 2016/17, em 2022/23, 2024 e 2025 o quadrangular final entre os 2 primeiros da liga de Saint Croix e os 2 de Saint Thomas/Saint John (semifinais, 3º lugar e final); 2018/19 e 2019/20 a Premier League com clubes das duas ilhas. As ligas das ilhas ficam de fora; 1997/98 só com o campeão e o vice.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão das Ilhas Virgens Americanas (vir-1), uma por título, como na seção "Overall championship" da lista de
campeões da RSSSF (tablesu/usamaagdchamp.html). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): as 19 edições
numeradas da lista, de 1997/98 a 2025 (18 títulos e a 2019/20, abandonada pela covid-19):

- só a fase nacional: até 2016/17, em 2022/23, 2024 e 2025 o quadrangular final entre os 2 primeiros da liga de Saint Croix e
  os 2 de Saint Thomas/Saint John ("Association Club Championship", "Association's Cup", "USVISA club championship", a
  "Federation Cup" de 1999/00 e 2001/02, o "USVI championship" de 2005 a 2008; "Premier League Championship" em 2024 e 2025,
  com o mesmo formato): semifinais, 3º lugar e final (turno único em 2007/08; final em ida e volta em 2013/14; em 2004/05 uma
  rodada antes das semifinais); 2018/19 e 2019/20 a Premier League de verdade, com clubes das duas ilhas;
- 1997/98 só com o campeão e o vice da lista (a página tem só jogos da liga de Saint Thomas);
- ficam de fora as ligas de Saint Croix e de Saint Thomas (a 1ª fase do título nacional até 2017), os anos sem disputa
  (2000/01, 2002/03, 2003/04, 2009/10, 2010/11, 2017/18, 2020/21, 2021/22), os torneios que a lista diz não serem oficiais
  (UWS Upsetters em 2000/01 e Waitikubuli em 2002/03) e as copas (President's Cup, Soccerama, copas de mata-mata das ilhas).
```

**Edições:** 19, uma por título nacional, como a seção "Overall championship" da lista de campeões da RSSSF (`usamaagdchamp.html`, 18 títulos de 1997/98 a 2025, com o vice), e 2019/20, abandonada pela covid-19, sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): só a fase nacional. Até 2016/17, em 2022/23, 2024 e 2025 é o quadrangular final entre os 2 primeiros da liga de Saint Croix e os 2 de Saint Thomas/Saint John ("Association Club Championship", "Association's Cup", "Federation Cup", "USVI Championship"; "Premier League Championship" em 2024 e 2025, com o mesmo formato); 2018/19 e 2019/20 a Premier League de verdade, com clubes das duas ilhas. Ficam de fora as ligas de Saint Croix e de Saint Thomas, os anos sem disputa (2000/01, 2002/03, 2003/04, 2009/10, 2010/11, 2017/18, 2020/21 e 2021/22), os dois torneios que a lista diz não serem oficiais (UWS Upsetters em 2000/01 e Waitikubuli em 2002/03) e as copas.

**Clubes:** nomes e identidades no começo de `coleta/vir-1/clubes_vir.py` (United We Stand = UWS Upsetters; Helenites = Hellenites; Unique = Unique and Tropical = Unique Tropical; Laraza = LRVI; Positive Vibes Victory separado do Positive Vibes e do Haitian Victory...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 3.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (16): 1997/98, 1999/00, 2001/02, 2004/05, 2005/06, 2006/07, 2008/09, 2011/12, 2012/13, 2013/14, 2014/15, 2015/16, 2016/17, 2022/23, 2024, 2025.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 0): nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2019/20 (41 de 26).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 55% | 0.0 |
| 2000s | 6 | 27 | 100% | 0% | 30% | 0% | 0% | 0% | 20% | 0.0 |
| 2010s | 8 | 108 | 100% | 0% | 70% | 0% | 0% | 0% | 11% | 0.0 |
| 2020s | 3 | 12 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1997/98: 0 clubes
- 1999/00 a 2012/13: 4 clubes
- 2013/14: 2 clubes
- 2014/15 a 2016/17: 4 clubes
- 2018/19: 8 clubes
- 2019/20: 9 clubes
- 2022/23 a 2025: 4 clubes

**Pontos por vitória:**

- 1997/98 a 2025: 3

**Nome oficial:**

- 1997/98: Association Club Championship <ano>
- 1999/00: Federation Cup <ano>
- 2001/02: USVI Federation Cup <ano>
- 2004/05 a 2006/07: USVI Championship <ano>
- 2007/08: USVI Championship <ano> (Association's Cup)
- 2008/09 a 2016/17: Association Club Championship <ano>
- 2018/19 a 2019/20: Premier League <ano>
- 2022/23: Association Club Championship <ano>
- 2024 a 2025: Premier League Championship <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1997/98: só o campeão e o vice
- 1999/00 a 2001/02: mata-mata
- 2004/05: pontos corridos + mata-mata
- 2005/06 a 2006/07: mata-mata
- 2007/08: pontos corridos
- 2008/09 a 2016/17: mata-mata
- 2018/19: pontos corridos + mata-mata
- 2019/20: pontos corridos
- 2022/23 a 2025: mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1999/00: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001/02: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011/12: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012/13: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022/23: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 15 edições
- RSSSF: 3 edições
- lista de campeões da RSSSF: 1 edições

**Observações das edições:**

- 1997/98: só o campeão e o vice (lista da RSSSF, usamaagdchamp.html): a página da temporada (usamaagd98) tem só jogos da liga de Saint Thomas, nenhum da fase nacional; temporada incerta: a lista marca a temporada com "?" ("1997/98?"); a Wikipédia en (USVISF Premier League) dá o título em 1998/99 e a 1997/98 como "not played" (revisão de 24/12, VIR1-002)
- 2019/20: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Helenites: 6
- New Vibes: 4
- Positive Vibes: 2
- Raymix: 2
- MI Roc Masters: 1
- United We Stand: 1
- Haitian Stars (Ilhas Virgens Americanas): 1
- Rovers (Ilhas Virgens Americanas): 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1997/98 | MI Roc Masters | Helenites |
| 1999/00 | United We Stand | Helenites |
| 2001/02 | Haitian Stars (Ilhas Virgens Americanas) | United We Stand |
| 2004/05 | Positive Vibes | Helenites |
| 2005/06 | New Vibes | Positive Vibes |
| 2006/07 | Helenites | Positive Vibes |
| 2007/08 | Positive Vibes | New Vibes |
| 2008/09 | New Vibes | Positive Vibes |
| 2011/12 | Helenites | New Vibes |
| 2012/13 | New Vibes | Positive Vibes |
| 2013/14 | Helenites | Positive Vibes |
| 2014/15 | Helenites | Raymix |
| 2015/16 | Raymix | Helenites |
| 2016/17 | Raymix | Helenites |
| 2018/19 | Helenites | United We Stand |
| 2019/20 | — | — |
| 2022/23 | New Vibes | United We Stand |
| 2024 | Rovers (Ilhas Virgens Americanas) | Helenites |
| 2025 | Helenites | Raymix |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vir-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **usamaagd2019 · 124:** «[both fielded an ineligible player; on» → «[both fielded an ineligible player; on Feb 14 it was decided the result stood]»: nota quebrada em duas linhas
- **usamaagd2019 · 125:** «Feb 14 it was decided the result stood]» → «»: 2ª linha da nota do jogo de cima, lida como a data
- **usamaagd05 · 22:** «Terrance Jones 85?]» → «Terrance Jones 85]»: minuto com dúvida ("85?")
- **usamaagd2016 · 39:** «[Kurtly Peter 1-0, Chad St. Croix 2-2; Derron Mcleod (pen) 1-1, Alanje Rogers 1-2,» → «[Kurtly Peter, Chad St. Croix; Derron Mcleod (pen), Alanje Rogers,»: placar parcial no lugar do minuto
- **usamaagd2016 · 40:** «Clyford Hypolite 2-3; HT 1-1]» → «Clyford Hypolite]»: placar parcial e do intervalo no lugar do minuto

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2008/09 · usamaagd09:33:** [wo_m, gm = None, gv = None] W.O. para o Skills na disputa do 3º lugar ("Helenites dns")
- **2018/19 · usamaagd2019:59:** [descartado] jogo adiado para 13/01/2019, onde a página dá o placar (Helenites 1-3 Unique): a linha da 5ª rodada não conta

### Divergências entre fontes já explicadas (`EXPLICACOES`, 17)

- **1997/98:** a lista da RSSSF marca a temporada com "?" ("presumably the first time an overall title was played for"); a página da temporada tem só alguns jogos do St. John United na liga de Saint Thomas ("MI Roc Masters probably won championship", de Saint Thomas)
- **1999/00:** a fase nacional ("National Championship (Federation Cup)") tem só as semifinais e a final, sem datas; o "Championship Playoff" Waitikubuli x UWS Upsetters (0-0 e 0-5), no alto da página, é o desempate da liga de Saint Thomas e fica de fora
- **2001/02:** a disputa do 3º lugar ("Third Place Match [Feb 24, 2002]") está na página sem os clubes e sem o placar: Helenites e Rovers, os perdedores das semifinais, ficam empatados em 3º pela fase alcançada
- **2004/05:** antes das semifinais houve uma rodada ("Round 1 [Mar 13]") com os mesmos 4 clubes; a página não explica o formato, e os jogos entram como 1ª fase
- **2004/05:** Rovers 4-1 Positive Vibes vem com a dúvida "[1-4?]" na página (o Collister Fahie, autor do 1º gol, jogava no Positive Vibes, que fez os 2 gols dele na final): fica o 4-1 da página, com a dúvida na observação do jogo
- **2006/07:** a disputa do 3º lugar é "New Vibes bt Chelsea": a página diz só quem venceu, sem o placar
- **2007/08:** o "Association's Cup" foi jogado em turno único ("played as single round robin"), sem final: campeão o 1º da tabela (Positive Vibes, com o mesmo número de pontos do New Vibes e saldo melhor)
- **2013/14:** a fase nacional foi só a final, em ida e volta, entre os campeões das ligas de Saint Croix e de Saint Thomas: 1-0 para o Positive Vibes e 3-0 para o Helenites
- **2015/16:** o Unique entrou no lugar do Rovers, 2º da liga de Saint Croix, em 11/02/2016 ("for unknown reasons")
- **2016/17:** "Positive Vibes Victory" ("Pos. Vibes Victory", "Positive Vibes V.") aparece só nesta temporada, quando nem o Positive Vibes nem o Haitian Victory jogam a liga de Saint Thomas: pode ser a fusão dos dois, mas a página não diz, e o clube fica separado (clubes_vir.py)
- **2018/19:** a Premier League de verdade, com 4 clubes de cada ilha ("teams play those of same island twice and of other island once"), e o mata-mata dos 4 primeiros; sem disputa do 3º lugar (a página põe Unique em 3º e Raymix em 4º pelo saldo das semifinais)
- **2018/19:** as duas semifinais de volta vêm com a nota "both fielded an ineligible player; on Feb 14 it was decided the result stood", em duas linhas, ao lado dos dois jogos: fica no UWS x Unique, e os placares valem
- **2018/19:** a tabela da fase regular aparece duas vezes na página (no começo e depois dos jogos), igual
- **2019/20:** campeonato abandonado ("league suspended as of Mar 14 due to Covid-19 pandemic and eventually abandoned"): 26 jogos disputados; os adiados e os que não chegaram a ser jogados ("n/p") ficam como não disputados; a classificação é a tabela da parada, que fecha com os jogos
- **2022/23:** o "Association Club Championship" voltou depois de 5 anos sem título nacional (furacão em 2017/18 e covid-19)
- **2024:** a federação chamou o quadrangular de "Premier League Championship", mas o formato é o do antigo Association's Cup (a página), não o da Premier League de 2018/19 e 2019/20
- **2025:** "Premier League Championship", com o formato do antigo Association's Cup; o CAPA (Champion Athletic Performance Academy) foi campeão da liga de Saint Croix

### Identidade dos clubes

Regras em `coleta/vir-1/clubes_vir.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão das Ilhas Virgens Americanas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesu/usamaagdchamp.html, em data/coleta/vir-1/rsssf/) e as páginas das temporadas (usamaagd*.html). A região é a ilha
(Saint Croix ou Saint Thomas); a cidade, quando a página dá ("Helenites SC (Groveplace)", "Rovers FC (Christiansted)"):
- como a lista conta: United We Stand = UWS = UWS Upsetters (SC) = United We Stand Upsetters SC = UWS SC (a lista: "UWS (United
  We Stand; includes UWS Upsetters)", 1 título e 3 vices: 2001/02, 2018/19 e 2022/23); o "UWS Gunners" de 2004 a 2007, que
  convive com o UWS Upsetters em 2006/07, não joga a fase nacional;
- Helenites = Hellenites = Helenites SC (Groveplace); Rovers = Rovers FC = Rovers SC (Christiansted); Unique = Unique FC = Unique
  and Tropical FC = Unique Tropical SC (Christiansted; o "Unique" de Saint Thomas dos anos 70 é outro e não joga a fase
  nacional); Skills = Skills FC = Consumer(s) Skills; Chelsea = Chelsea United SC; MI Roc Masters = M.I. Roc Masters = MIC Roc
  Masters = Roc Masters; Waitikubuli United = Waitukubuli Utd = TSG Kairi United (a página de 2001/02: "Waitikubuli were
  renamed TSG Kairi United around this time"; o nome Waitikubuli volta depois); Laraza = La Raza = LRVI FC (Laraza Virgin
  Islands, Charlotte Amalie); Positive Vibes = Pos. Vibes = "Positive Vives" (erro da página); CAPA = Champion Athletic
  Performance Academy (Christiansted, 2025);
- separados por falta de fonte que os ligue: Positive Vibes, Haitian Victory (2013/14 a 2015/16) e Positive Vibes Victory
  ("Pos. Vibes Victory", "Positive Vibes V.", 2016/17: pode ser a fusão dos dois, mas nenhuma página diz); Haitian Stars
  (campeão de 2001/02), Haitian Superstars (2007/08, só na liga de Saint Thomas) e Haitian Victory; New Vibes e Positive
  Vibes são clubes diferentes (os dois jogam a mesma liga e se enfrentam);
- homônimo de clube do banco leva o país: Haitian Stars (Ilhas Virgens Americanas; há outro nas Ilhas Virgens Britânicas,
  vgb-1, 22/12/2026); Rovers (Ilhas Virgens Americanas) (há o Rovers FC do México e o de São Cristóvão e
  Névis).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (1) e com parte dos jogos (0):** 1997/98 só com o campeão e o vice da lista.
- **Edições sem jogos** (1): 1997/98.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Só a fase nacional: 4 jogos por edição na maioria (semifinais, 3º lugar e final). A 1997/98 tem só o campeão e o vice da lista (temporada incerta: a lista põe "1997/98?", e a Wikipédia en dá o título em 1998/99), e na 2001/02 a disputa do 3º lugar está sem clubes e sem placar. Fonte que resolveria: a USVISA (U.S. Virgin Islands Soccer Association) ou o Virgin Islands Daily News / St. Croix Avis da época.
- Dúvidas da própria página, explicadas no relatório: em 2004/05 o Rovers 4-1 Positive Vibes vem com "[1-4?]" (fica o 4-1, e os autores seguem a ordem da página); em 2006/07 o 3º lugar é "bt", sem placar; na 2019/20, abandonada, entram 26 jogos disputados e 15 "n/p".
- Identidades: United We Stand = UWS Upsetters (como a lista conta); Helenites = Hellenites; Unique = Unique and Tropical; Laraza = LRVI. Ficam separados por falta de fonte: Positive Vibes, Haitian Victory e Positive Vibes Victory (2016/17), e também Haitian Stars.
- Fora: as ligas de Saint Croix (1968/69 a 2025) e de Saint Thomas/Saint John (1971 a 2025), que podem virar competições regionais próprias (as páginas já estão em data/coleta/vir-1/rsssf/), e as copas. A ESPN não cobre a liga e o ogol não tem a liga (sem escudos pelo ogol).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/vir-1.md`):

- VIR1-001 (media) D artilheiros — 2008/09; 2013/14; 2015/16; 2018/19: As três primeiras edições têm 4 jogos (ou 2) da fase nacional: a contagem não é o artilheiro do campeonato e é uma fonte só (D-75; regra do PAN1-007: contagem só com 10 jogos ou mais; LCA1-003, VIN1-007). 2018/19: a Wiki
- VIR1-002 (baixa) A edições (temporada incerta) — 1997/98: usamaagdchamp: "1  1997/98?   MI Roc Masters   Helenites" (com interrogação); a Wikipédia en põe o título em 1998–99 e dá 1997–98 como "not played" | SUGESTÃO: manter 1997/98 (a lista), com a observação "a lista marca a 

## 10. Arquivos e comandos

Código em `coleta/vir-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão das Ilhas Virgens Americanas para data/coleta/vir-1/rsssf/: a lista de |
| `clubes_vir.py` | Identidade dos clubes da 1ª divisão das Ilhas Virgens Americanas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão das Ilhas Virgens Americanas (vir-1), uma por título, como na seção "Overall championship" da lista de |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão das Ilhas Virgens Americanas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão das Ilhas Virgens Americanas e grava o pacote em data/coleta/vir-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão das Ilhas Virgens Americanas nas páginas da RSSSF (data/coleta/vir-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Nas Ilhas Virgens Americanas não há 2ª fonte dos jogos: a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/vir-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`.
- Pacote: `data/coleta/vir-1/pacote/`; relatório: `docs/coleta/vir-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vir-1/baixar_rsssf.py
python coleta/vir-1/importar.py
python coleta/vir-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py vir-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

