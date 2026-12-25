# Campeonato das Ilhas Virgens Britânicas (`vgb-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/vgb-1/pacote/`, do código `coleta/vgb-1/` e do relatório `docs/coleta/vgb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 16, de 2009/10 a 2025/26; 0 sem jogos.
- **Jogos:** 1035 (1013 com placar); **gols:** 4545; **gols com autor:** 618 (14%); **cartões:** 0.
- **Clubes:** 18; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 16 edições; **tabelas publicadas guardadas para conferência:** 172 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga nacional das Ilhas Virgens Britânicas (Tortola e Virgin Gorda juntas) de 2009/10 a 2025/26, uma edição por título da lista de campeões da RSSSF (16 títulos; 2018/19 não foi disputado), com os torneios de 9 por lado de 2014/15 e 2015/16, que a lista põe na liga nacional. As ligas de Tortola (1968-2005) e de Virgin Gorda (1996-2008) ficam de fora. 2009/10, 2011/12, 2013/14 e os de 9 por lado com parte dos jogos; as outras temporadas com todos os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão das Ilhas Virgens Britânicas (vgb-1), uma por título, como na lista de campeões da RSSSF
(tablesb/brmaagdchamp.html, seção "BVI Championship"). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional
de 2009/10 a 2025/26, 16 títulos:

- 2009/10 a 2013/14 a "BVIFA Football League" (2013/14: "Premier League 2014"); 2014/15 e 2015/16 os torneios de 9 por lado
  ("Honourable Marlon A. Penn Nine a Side Tournament" e "Nine a Side Tournament"), que a lista põe no BVI Championship com a
  nota "(9-a-side)" (a contagem de títulos da RSSSF, 14, os deixa de fora); 2016/17 em diante a "BVIFA National League";
- os rótulos da lista: "2018" (fevereiro a agosto de 2018; a Wikipédia: 2017-18) e "2021" (o "Super Six" de fevereiro a
  setembro de 2021; a Wikipédia: 2020-21); 2018/19 não foi disputado;
- ficam de fora a liga de Tortola (1968 a 2005) e a de Virgin Gorda (1996 a 2008), as copas (Terry Evans Knockout Cup, Wendol
  Williams Cup, Heineken Challenge Cup, Virgin Gorda Cup, Soccerama, President's/Presidents Cup, FA Cup, SuperCup, Emmet
  Caines), a First Division de 2014 e a 2026/27, em andamento.

As páginas têm o nome do ano em que a temporada acaba (brmaagd2011 = 2010/11), menos brmaagd09 (2009/10).
```

**Edições:** 16, uma por título da seção "BVI Championship" da lista de campeões da RSSSF (`brmaagdchamp.html`), de 2009/10 (a 1ª liga com clubes de Tortola e de Virgin Gorda em pé de igualdade) a 2025/26. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): entram os torneios de 9 por lado de 2014/15 e 2015/16 ("Marlon A. Penn Nine a Side Tournament"), que a lista põe na liga nacional com a nota "(9-a-side)" (a contagem de títulos da RSSSF, 14, os deixa de fora); "2018" e "2021" são os rótulos da lista (a Wikipédia: 2017-18 e 2020-21); 2018/19 não foi disputado. Ficam de fora a liga de Tortola (1968 a 2005), a de Virgin Gorda (1996 a 2008), as copas (Terry Evans Cup, Wendol Williams Cup, Heineken Challenge Cup, Virgin Gorda Cup, Soccerama, President's Cup, FA Cup, SuperCup, Emmet Caines), a First Division de 2014 e a 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/vgb-1/clubes_vgb.py` (Sugar Boys = Sugar Boyz; St Lucian Stars = Lucian Stars; VG Ballstars = Ball Stars = Ballstarz; Virgin Gorda United = VG United; Panthers FC = HBA Panthers = Police Panthers; One Love United = One Love; Wolues FC, assim mesmo; Lion Heart (Ilhas Virgens Britânicas), homônimo do Lion Heart de Samoa Americana).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (5): 2009/10, 2011/12, 2013/14, 2014/15, 2015/16.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 5): 2009/10, 2011/12, 2013/14, 2014/15, 2015/16.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2010/11 (72 de 71), 2016/17 (57 de 56), 2018 (72 de 71).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 1 | 25 | 100% | 0% | 0% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 9 | 447 | 95% | 0% | 26% | 0% | 0% | 0% | 19% | 0.0 |
| 2020s | 6 | 563 | 100% | 0% | 60% | 0% | 0% | 0% | 9% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2009/10: 8 clubes
- 2010/11: 9 clubes
- 2011/12: 10 clubes
- 2012/13: 12 clubes
- 2013/14: 6 clubes
- 2014/15 a 2016/17: 8 clubes
- 2018: 9 clubes
- 2019/20: 11 clubes
- 2021 a 2021/22: 10 clubes
- 2022/23: 11 clubes
- 2023/24: 10 clubes
- 2024/25 a 2025/26: 11 clubes

**Pontos por vitória:**

- 2009/10 a 2025/26: 3

**Nome oficial:**

- 2009/10 a 2013/14: Campeonato das Ilhas Virgens Britânicas <ano>
- 2014/15 a 2015/16: Campeonato das Ilhas Virgens Britânicas <ano> (9 por lado)
- 2016/17 a 2025/26: Campeonato das Ilhas Virgens Britânicas <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2009/10: jogos incompletos; pontos corridos + mata-mata
- 2010/11: pontos corridos
- 2011/12: jogos incompletos; pontos corridos
- 2012/13: 2 grupos + mata-mata
- 2013/14: jogos incompletos; pontos corridos
- 2014/15 a 2015/16: jogos incompletos; 2 grupos + mata-mata
- 2016/17 a 2019/20: pontos corridos
- 2021: pontos corridos + mata-mata
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2009/10: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012/13: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2015/16: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 16 edições

**Observações das edições:**

- 2009/10: jogos incompletos: a página da RSSSF tem só parte dos jogos da fase regular (a tabela é "based on known results")
- 2011/12: jogos incompletos: a página da RSSSF tem só os jogos da 8ª rodada em diante (e parte deles), e a tabela final sem os gols
- 2013/14: jogos incompletos: a página da RSSSF tem só parte dos jogos (a tabela é "based on known results")
- 2014/15: torneio de 9 jogadores por lado ("Nine a Side Tournament"), que a lista da RSSSF põe no BVI Championship com a nota "(9-a-side)"; a contagem de títulos da RSSSF (14) o deixa de fora; jogos incompletos: a página da RSSSF tem só parte dos jogos dos grupos (as tabelas são da metade da fase) e a final
- 2015/16: torneio de 9 jogadores por lado ("Nine a Side Tournament"), que a lista da RSSSF põe no BVI Championship com a nota "(9-a-side)"; a contagem de títulos da RSSSF (14) o deixa de fora; jogos incompletos: a página da RSSSF tem só parte dos jogos dos grupos (as tabelas são da metade da fase) e o mata-mata

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Islanders FC: 8
- Sugar Boys FC: 3
- One Love United: 2
- Wolues FC: 1
- Virgin Gorda United: 1
- Lion Heart (Ilhas Virgens Britânicas): 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2009/10 | Islanders FC | St Lucian Stars |
| 2010/11 | Islanders FC | Sugar Boys FC |
| 2011/12 | Islanders FC | One Love United |
| 2012/13 | Islanders FC | One Love United |
| 2013/14 | Islanders FC | One Love United |
| 2014/15 | Islanders FC | VG Ballstars |
| 2015/16 | Sugar Boys FC | Islanders FC |
| 2016/17 | Islanders FC | Sugar Boys FC |
| 2018 | One Love United | Sugar Boys FC |
| 2019/20 | Islanders FC | Wolues FC |
| 2021 | Sugar Boys FC | Lion Heart (Ilhas Virgens Britânicas) |
| 2021/22 | Sugar Boys FC | Panthers FC |
| 2022/23 | One Love United | Sugar Boys FC |
| 2023/24 | Wolues FC | Islanders FC |
| 2024/25 | Virgin Gorda United | Wolues FC |
| 2025/26 | Lion Heart (Ilhas Virgens Britânicas) | Islanders FC |

**Rebaixados marcados na classificação:** 7 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Panthers FC (1), Old Madrid (1), Haitian Stars (Ilhas Virgens Britânicas) (1), East End Eagles (1), St Lucian Stars (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2012/13: Sugar Boys FC -6
- 2023/24: Virgin Gorda United -3
- 2023/24: Sugar Boys FC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vgb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 40)

- **brmaagd09 · 89:** «[Wolues could not field» → «[Wolues could not field a team]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd09 · 90:** «a team]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd09 · 130:** «o/w» → «l-w»: W.O. para o visitante ("o/w")
- **brmaagd2011 · 93:** «[abandoned at 2-5; match» → «[abandoned at 2-5; match apparently annulled]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2011 · 94:** «apparently annulled]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2011 · 107:** «[awarded 0-3; abandoned at 0-3» → «[awarded 0-3; abandoned at 0-3 in 85' due to mass brawl]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2011 · 108:** «in 85' due to mass brawl]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2013 · 189:** «[awarded 3-0; originally 2-3,» → «[awarded 3-0; originally 2-3, Ball Stars fielded ineligible players]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2013 · 190:** «Ball Stars fielded ineligible players]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2023 · 263:** «[abandoned at 1-0, Panthers had insufficiently» → «[abandoned at 1-0, Panthers had insufficiently many players left; result stood]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2023 · 264:** «many players left; result stood]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 84:** «[abandoned at 1-1 in 83' due to mass» → «[abandoned at 1-1 in 83' due to mass brawl; result stood but both clubs had three points deducted]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 85:** «brawl; result stood but both clubs» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 86:** «had three points deducted]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 161:** «[abandoned at 0-7 at half-time;» → «[abandoned at 0-7 at half-time; result stood]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 162:** «result stood]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 169:** «[abandoned at 7-0 at half-time;» → «[abandoned at 7-0 at half-time; result stood]»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2024 · 170:** «result stood]» → «»: nota em duas linhas: o resto grudava no jogo de baixo
- **brmaagd2020 · 242:** «Noel Maxwell 3-1(?)» → «Noel Maxwell 3-1»: dúvida da página no placar parcial do gol
- **brmaagd2026 · 262:** «[awarded 0-3}» → «[awarded 0-3]»: erro de digitação
- **brmaagd2020 · 161:** «[Jul 26]» → «[Jul 26, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 170:** «[Aug 9]» → «[Aug 9, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 178:** «[Aug 16]» → «[Aug 16, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 187:** «[Oct 17]» → «[Oct 17, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 193:** «[Oct 18]» → «[Oct 18, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 202:** «[Oct 24]» → «[Oct 24, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 206:** «[Oct 25]» → «[Oct 25, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 213:** «[Oct 31]» → «[Oct 31, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 218:** «[Nov 1]» → «[Nov 1, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 224:** «[Nov 7]» → «[Nov 7, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 227:** «[Nov 8]» → «[Nov 8, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 236:** «[Nov 14]» → «[Nov 14, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 240:** «[Nov 15]» → «[Nov 15, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 251:** «[Nov 21]» → «[Nov 21, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 253:** «[Nov 22]» → «[Nov 22, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 259:** «[Nov 28]» → «[Nov 28, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 262:** «[Nov 29]» → «[Nov 29, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 271:** «[Dec 5]» → «[Dec 5, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 273:** «[Dec 6]» → «[Dec 6, 2020]»: a volta depois da parada da covid-19 é de 2020
- **brmaagd2020 · 278:** «[Dec 13]» → «[Dec 13, 2020]»: a volta depois da parada da covid-19 é de 2020

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2009/10 · brmaagd09:129:** [wo_m, gm = None, gv = None] W.O. para o Islanders ("Hairoun Stars dns")
- **2011/12 · brmaagd2012:94:** [wo_m, gm = None, gv = None] W.O. para o Islanders ("Stars did not field a squad in time")

### Divergências entre fontes já explicadas (`EXPLICACOES`, 31)

- **2009/10:** a 1ª liga com 3 clubes de Tortola e 5 de Virgin Gorda (a fase regular toda em Virgin Gorda, as semifinais e a final no A.O. Shirley Ground, em Road Town, Tortola); a página tem parte dos jogos da fase regular (6 sem placar, "-") e a tabela "based on known results", que fecha com eles
- **2009/10:** três jogos "n/p" (em dois deles um clube não tinha time, "could not field a team") ficam como não jogados, como na tabela da página
- **2009/10:** as duas semifinais foram W.O. (Hairoun Stars e Sugar Boys não compareceram); a classificação é pela fase alcançada (campeão, finalista, semifinalistas) e, dentro dela, a ordem da tabela; a "Top Final Table" da página (Islanders, Sugar Boys, St Lucian Stars, Hairoun Stars) dá só os nomes dos quatro primeiros
- **2010/11:** VG United x VG Ballstars, abandonado com 2-5, foi anulado ("apparently declared void"): os dois ficam com 15 jogos, como na tabela
- **2010/11:** One Love United x Islanders (08/01/2011), abandonado aos 85' com 0-3 por briga generalizada, foi dado ao Islanders por 3-0; os outros W.O. da página vêm com o placar dado ("awarded 3-0")
- **2011/12:** a página começa na 8ª rodada; dos jogos de depois, 5 vêm sem placar ("-") e vários sem data certa ("[Mar ?]", "[Apr ?]", "[May ?]"): ficam sem data; a tabela final (19/05/2012) não tem os gols e é a classificação (4 jogos dados por W.O., contados nas derrotas, diz a página)
- **2011/12:** a Heineken Challenge Cup, logo depois na página (os 4 primeiros da liga), é uma copa e fica de fora: o título é o da tabela ("Champions: Islanders")
- **2012/13:** dois grupos de 6 e mata-mata (semifinais, disputa do 3º lugar e final); a classificação é pela fase alcançada e, depois, pelos pontos; os três últimos de cada grupo foram rebaixados (a página)
- **2012/13:** o St Lucian Stars desistiu depois de 5 jogos ("pulled out of the league due to lack of players") e os jogos que faltavam foram anulados ("n/p"); Haitian Stars x VG United ("unk", "possibly not played due to irrelevance") fica de fora: a tabela dá 9 jogos aos dois
- **2012/13:** o Sugar Boys perdeu 6 pontos por abandonar a final da Terry Evans Cup (a tabela: "[-6]")
- **2012/13:** a semifinal Ball Stars 3-2 One Love foi dada ao One Love por 3-0: o Ball Stars usou quatro jogadores das Ilhas Virgens Americanas
- **2013/14:** a "Premier League 2014" (6 clubes); a tabela da página é "based on known results", com o placar de 1 jogo da 5ª rodada faltando; 4 jogos vêm sem placar ("-") e 2 só com o vencedor (One Love "lt" Islanders, Sugar Boyz "bt" Wolues: vitória sem placar); a classificação é a tabela da página (o Rebels rebaixado)
- **2013/14:** ficam de fora a First Division 2014 e o "Marlon A. Penn Tournament 2014" (9 por lado, fevereiro de 2014), que estão na mesma página e não são o título da lista
- **2014/15:** torneio de 9 por lado ("Honourable Marlon A. Penn Nine a Side Tournament"), que a lista põe no BVI Championship: a página tem 8 jogos dos grupos, as tabelas depois de 2 rodadas, 2 jogos sem placar, 2 W.O. e a final (Ballstars 0-1 Islanders); a classificação é pela fase alcançada e a ordem das tabelas dos grupos
- **2015/16:** torneio de 9 por lado ("Nine a Side Tournament"), que a lista põe no BVI Championship: as tabelas dos grupos da página são da metade da fase; dos jogos de depois, 2 vêm sem placar e Ballstarz "drw" Sugar Boys (empate sem placar) entra como empate sem gols conhecidos; as semifinais, a disputa do 3º lugar e a final estão completas; a classificação é pela fase alcançada
- **2015/16:** a Virgin Gorda Football League 2015, no fim da página, é a liga local e fica de fora
- **2016/17:** Panthers x Sugar Boys de 19/11/2016 não foi jogado ("n/p") e foi remarcado para 22/01/2017: fica o jogo remarcado
- **2016/17:** a President's Cup (os 4 primeiros depois da liga, "not for league title") fica de fora
- **2018:** a lista e a página chamam de "2018" (fevereiro a agosto de 2018; a Wikipédia: 2017-18)
- **2018:** One Love United x Islanders ("reported 1-2 but apparently declared void") foi anulado e não foi jogado de novo: os dois ficam com 15 jogos, como na tabela
- **2018:** a President's Cup (os 4 primeiros depois da liga, "not for league title") fica de fora
- **2019/20:** a liga parou de 19/03 a 25/07/2020 (covid-19) e acabou em 13/12/2020; o FC Sea Argo desistiu na parada, depois de 10 jogos (4 W.O. e 6 derrotas), e os resultados dele valem para os adversários (a página): ele fica em último na classificação, fora da tabela da página
- **2019/20:** a Presidents Cup de janeiro de 2021 (os 4 primeiros de 2019/20, na página de 2021) fica de fora
- **2021:** a lista e a página chamam de "2021" (o "Super Six" de fevereiro a setembro de 2021; a Wikipédia: 2020-21): fase regular de 10 clubes, Super Six dos 6 primeiros (turno único) e final em melhor de três entre os 2 primeiros da Super Six (o 3º jogo não foi preciso)
- **2021:** na Super Six o empate vai aos pênaltis: a tabela dá "vencidos/perdidos" nos pênaltis ("1 1/0 2"), que aqui entram como empates; o vencedor dos pênaltis leva 3 pontos e o perdedor nenhum (os pontos da tabela)
- **2021:** VG United x Panthers da Super Six não foi jogado ("not refixtured due to irrelevance")
- **2022/23:** o One Caribbean foi excluído na metade ("excluded at halfway stage", 10 jogos); os resultados dele valem para os adversários (a tabela da página fecha com eles): fica em último na classificação
- **2022/23:** Rebels x VG United, abandonado com 4-2, foi jogado de novo (2-4): fica o jogo novo
- **2023/24:** Sugar Boys e VG United perderam 3 pontos cada pela briga de 03/12/2023 (o jogo entre eles, abandonado aos 83' com 1-1, valeu); quatro jogos abandonados também valeram com o placar da hora ("result stood")
- **2025/26:** o Positive desistiu ou foi excluído depois da 15ª rodada, e todos os jogos que faltavam foram dados aos adversários por 3-0 (a página)
- **2025/26:** a BVIFA SuperCup (os 4 primeiros depois da liga) e a Presidents Cup de 2026 ficam de fora

### Identidade dos clubes

Regras em `coleta/vgb-1/clubes_vgb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão das Ilhas Virgens Britânicas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/brmaagdchamp.html, em data/coleta/vgb-1/rsssf/) e as páginas das temporadas (as tabelas dão o nome completo, os
jogos o curto). A ilha vai na cidade e na região (Tortola ou Virgin Gorda, como a lista e as notas "[from Tortola]" de 2009/10
e 2010/11):
- Islanders FC (Tortola) = Islanders;
- Sugar Boys FC (Virgin Gorda) = Sugar Boys = Sugar Boyz;
- St Lucian Stars (Virgin Gorda) = Lucian Stars (2010/11 em diante);
- Wolues FC (Road Town, Tortola) = Wolues (assim mesmo, com "u", em todas as páginas). A página de 2009/10 e a tabela de
  2010/11 dizem "[from Tortola]", a lista diz "Wolues (Virgin Gorda)"; a Wikipédia en (Wolues FC: "club based in Road Town")
  desempata: Tortola, duas fontes contra uma (revisão de 24/12, VGB1-001). Pode ser o antigo VP Wolves / Virgin Programmers
  Wolves da liga de Tortola, mas nenhuma fonte liga os dois;
- VG Ballstars (Virgin Gorda) = Virgin Gorda Ballstars = Ballstars = Ballstarz = Ball Stars = Ball Starz = VG Ball Stars;
- Virgin Gorda United = VG United (campeão de 2024/25: "VG United (Virgin Gorda)" na lista);
- Panthers FC (Tortola) = Panthers = HBA Panthers = Police Panthers (a lista: "HBA Panthers", campeão de Tortola);
- One Love United (Virgin Gorda) = One Love United FC = One Love;
- Haitian Stars = Haitians Stars; Rebels FC = Rebels; FC Sea Argo = Sea Argo; Positive FC = Positive (no ogol de 2022/23,
  edição 184127, "Rhe Vibe CT105": os 19 jogos com os mesmos adversários e placares, 17 nas mesmas datas e 2 com o ano trocado
  no ogol; revisão de 24/12, VGB1-002); Avengers FC = Avengers;
  East End Eagles = East End; Old Madrid (Tortola); One Caribbean; Hairoun Stars (Virgin Gorda; só 2009/10);
- homônimo de clube do banco leva o país: Haitian Stars (Ilhas Virgens Britânicas; há outro nas Ilhas Virgens Americanas,
  vir-1, 22/12/2026); Lion Heart (Ilhas Virgens Britânicas) (o Lion Heart do banco é de Samoa
  Americana).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (0) e com parte dos jogos (5):** 2009/10, 2011/12, 2013/14 e os dois torneios de 9 por lado (2014/15 e 2015/16).
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2009/10, 2011/12 (só da 8ª rodada em diante, tabela final sem gols) e 2013/14 (tabelas 'based on known results') têm parte dos jogos. Os dois torneios de 9 por lado (2014/15 e 2015/16) têm só parte dos grupos e o mata-mata. A fonte que resolveria é a BVIFA (bvifa.com) ou os jornais BVI Beacon / Island Sun da época.
- Autores dos gols só onde a página dá (618 gols com autor de 4.555): faltam quase todos de 2024/25 e 2025/26. Também faltam hora, estádio e cartões.
- Identidades: Wolues FC em Road Town, Tortola (o "[from Tortola]" das páginas e a Wikipédia en contra a lista, VGB1-001); a ligação com o antigo VP Wolves de Tortola continua sem fonte. A confirmar: Panthers FC = HBA Panthers = Police Panthers (a lista junta, as páginas não dizem). 2015/16: o "drw" Ballstarz x Sugar Boys entra como empate sem placar conhecido.
- Ficam fora do escopo A: a liga de Tortola (1968-2005, 27 títulos conhecidos e 2 abandonados) e a de Virgin Gorda (1996-2008). O ogol tem 2009/10 a 2025/26 (pelo menu da /edicao/bvifa-national-league-2026-27/228095), baixado só para os escudos (data/cache/ogol-vgb-1/), não para os jogos; o Rhe Vibe CT105 do ogol (2022/23) é o Positive FC (VGB1-002: os 19 jogos têm os mesmos adversários e placares).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/vgb-1.md`):

- VGB1-001 (baixa) E clubes (ilha) — 2009/10 a 2025/26: Wikipédia en (Wolues FC): "club based in Road Town" (Tortola) | SUGESTÃO: ilha Tortola, cidade Road Town (duas fontes contra uma); se é o antigo VP Wolves continua sem fonte; fonte: https://en.wikipedia.org/wiki/Wolues_F
- VGB1-002 (baixa) E escudos (nome do ogol) — 2022/23: ogol 2022/23 (edição 184127): o "Rhe Vibe CT105" tem 17 jogos com as mesmas datas, adversários e placares do Positive FC | SUGESTÃO: "ogol:Rhe Vibe CT105:2022" nos nomes_fonte do Positive FC; fonte: data/cache/ogol-vgb-1

## 10. Arquivos e comandos

Código em `coleta/vgb-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Ilhas Virgens Britânicas para data/coleta/vgb-1/rsssf/: a lista de campeões |
| `clubes_vgb.py` | Identidade dos clubes da 1ª divisão das Ilhas Virgens Britânicas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão das Ilhas Virgens Britânicas (vgb-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão das Ilhas Virgens Britânicas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão das Ilhas Virgens Britânicas e grava o pacote em data/coleta/vgb-1/pacote/ e o relatório em docs/coleta/vgb-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão das Ilhas Virgens Britânicas nas páginas da RSSSF (data/coleta/vgb-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Nas Ilhas Virgens Britânicas não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/vgb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-vgb-1/`.
- Pacote: `data/coleta/vgb-1/pacote/`; relatório: `docs/coleta/vgb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vgb-1/baixar_rsssf.py
python coleta/vgb-1/importar.py
python coleta/vgb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py vgb-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

