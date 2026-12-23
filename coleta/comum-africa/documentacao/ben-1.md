# Campeonato Beninense (`ben-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/ben-1/pacote/`, do código `coleta/ben-1/` e do relatório `docs/coleta/ben-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 49, de 1969 a 2025/26; 28 sem jogos.
- **Jogos:** 5708 (5611 com placar); **gols:** 10726; **gols com autor:** 5 (0%); **cartões:** 0.
- **Clubes:** 61; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 49 edições; **tabelas publicadas guardadas para conferência:** 663 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Benin (o Daomé até 1975; Championnat National, Première Division, Ligue 1, Ligue de Football Pro) de 1969 a 2025/26, como a lista de campeões da RSSSF: 49 edições, 43 com campeão e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20, abandonadas ou invalidadas). A era colonial, 1975 a 1977, 1988, 2000 e 2000/01 (sem campeonato oficial) ficam de fora. De 1969 a 1997 só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Benin (ben-1): de 1969 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde 1969 (o Daomé até 1975; Championnat National, Première Division, Ligue 1, Ligue de Football Pro), como a lista da
RSSSF (tablesb/beninchamp.html, "Number of Championships (43)"): 49 edições, 43 com campeão e 6 sem campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1969, o 1º campeão da lista; a era colonial (as ligas do Daomé de 1949/50 e 1958, os clubes que iam à Coupe
  d'AOF) fica de fora;
- 2000 (o nacional marcado e adiado duas vezes, sem nenhum jogo) e 2000/01 (só o "Championnat Test" regional de
  Porto-Novo) ficam de fora: "no official championship"; 1975, 1976, 1977 e 1988: "no competition"; a 2026/27 (em
  andamento) também;
- as temporadas abandonadas ou invalidadas (2004, 2008/09, 2010/11, 2014/15, 2016, 2019/20) entram sem campeão, com a
  classificação da interrupção (ou da 1ª fase);
- 1999 (o "mini tournoi" de transição) é edição normal, com o Dragons de l'Ouémé campeão;
- a temporada de janeiro a agosto de 2021 é "2021" (a RSSSF; a Wikipédia e o ogol dizem "2020/21");
- 2001/02, 2003 e 2005/06: a 1ª fase (2 grupos) e a "Super-Ligue" como fase final, com a tabela oficial (a tabela somada
  da RSSSF, com os confrontos da 1ª fase, não é oficial);
- os 2 jogos de maio de 2005 (anulados; a temporada recomeçou em novembro como 2005/06) e os resultados anulados da
  Police em 2018/19 ficam de fora (vale a tabela oficial);
- 2007: a tabela oficial (Tonnerre 71 pontos), não a calculada pelos jogos reportados;
- 2025/26: "AS Sobemap" (a RSSSF; a Wikipédia fr: "SBMP Sports").
Ficam de fora as copas, a 2ª e a 3ª divisões, os torneios regionais e os play-offs de acesso (o "Barrage" de 2005/06, só
com clubes da 1ª divisão, entra como o grupo do rebaixamento). Os clubes excluídos com todos os resultados anulados e fora
da tabela oficial ficam de fora (a Police em 2018/19, decisão do Guilherme; pela mesma regra o Vautours em 2005/06 e o
JS Ouidah em 2024/25: explicacoes.DESCARTA_CLUBE).

Temporadas: ano civil de 1969 a 1999, em 2003, 2004, 2007, 2016, 2017 e 2021; duas metades em 2001/02, 2005/06, 2008/09,
de 2009/10 a 2014/15, em 2018/19, 2019/20 e de 2021/22 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (benin82, benin96 ... benin99, benin02 ... benin08,
benin2010 ... benin2026). De 1969 a 1997 só o campeão (1982, 1996 e 1997 com a ordem dos primeiros); 1998 só a tabela;
2010/11 e 2011/12 só a tabela. trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da
1ª divisão (ler_rsssf.secao); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Benin") tem os
jogos de 2009/10, 2014/15 e de 2018/19 em diante: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 49, de 1969 a 2025/26, como a lista de campeões da RSSSF (`beninchamp.html`, "Number of Championships (43)"): 43 com campeão e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20, abandonadas ou invalidadas). Temporadas como a RSSSF: ano civil de 1969 a 1999, em 2003, 2004, 2007, 2016, 2017 e 2021; duas metades nas outras. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1969 a 1997 só o campeão, com a ordem dos primeiros em 1982, 1996 e 1997; 1998, 2010/11 e 2011/12 só a tabela; jogos em 1999 e de 2001/02 em diante); ogol (Liga Benin: os jogos de 2009/10, 2014/15 e de 2018/19 em diante, para conferir data e placar); Wikipédia (as listas de campeões dos artigos en e fr, 2ª fonte do campeão, e as tabelas dos artigos de temporada em francês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas ("were renamed", "changed name to", "new name for"). Regras em `coleta/ben-1/clubes_ben.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória em todos os anos com números). Jogo com só o vencedor conhecido ("bt", "lt") ou com vitória dada sem gols ("awarded 0-0 win to") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2001/02, 2021, 2024/25.
- **Edições sem tabela para conferir** (28): 1969, 1970, 1971, 1972, 1973, 1974, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2010/11, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 15 | 20% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 7 | 1383 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 9 | 1115 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 3195 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1969 a 1981: 1 clubes
- 1982: 5 clubes
- 1983 a 1995: 1 clubes
- 1996: 6 clubes
- 1997: 3 clubes
- 1998 a 1999: 12 clubes
- 2001/02 a 2004: 18 clubes
- 2005/06: 17 clubes
- 2007: 18 clubes
- 2008/09: 20 clubes
- 2009/10 a 2010/11: 14 clubes
- 2011/12: 12 clubes
- 2012/13 a 2016: 14 clubes
- 2017: 19 clubes
- 2018/19: 18 clubes
- 2019/20: 16 clubes
- 2021: 34 clubes
- 2021/22 a 2023/24: 36 clubes
- 2024/25: 35 clubes
- 2025/26: 18 clubes

**Pontos por vitória:**

- 1969 a 2025/26: 3

**Nome oficial:**

- 1969 a 1974: Championnat National du Dahomey
- 1978 a 2008/09: Championnat National du Bénin
- 2009/10 a 2011/12: Première Division
- 2012/13 a 2017: Ligue 1
- 2018/19 a 2019/20: Ligue 1 (Vitalor Ligue 1)
- 2021 a 2025/26: Ligue de Football Pro du Bénin

**Formato** (fases na ordem, do edicoes.csv):

- 1969 a 1981: sem jogos (só o campeão)
- 1982: sem jogos (só a classificação incompleta)
- 1983 a 1995: sem jogos (só o campeão)
- 1996 a 1997: sem jogos (só a classificação incompleta)
- 1998: sem jogos (só a tabela final)
- 1999: 4 grupos + mata-mata
- 2001/02 a 2003: 2 grupos + fase final
- 2004: temporada não terminada
- 2005/06: 2 grupos + grupos do título e do rebaixamento
- 2007: pontos corridos
- 2008/09: temporada não terminada
- 2009/10: pontos corridos
- 2010/11: temporada não terminada
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2013/14: pontos corridos
- 2014/15 a 2016: temporada não terminada
- 2017: 2 grupos + fase final
- 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2021 a 2021/22: 4 grupos + grupos do título e do rebaixamento + mata-mata
- 2022/23 a 2023/24: 4 grupos + grupos do título e do rebaixamento
- 2024/25: 2 grupos + mata-mata
- 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Primeira fase (grupos, 4 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001/02: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2005/06: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2017: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2021: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Final da Super Ligue Suite (mata_mata, jogo_unico); Fase final (liga)
- 2021/22: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Final da Ligue Pro Suite (mata_mata, jogo_unico); Fase final (liga)
- 2022/23: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 2023/24: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 2024/25: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 27 edições
- lista de campeões da RSSSF: 22 edições

**Observações das edições:**

- 1982: a página só traz os cinco primeiros da tabela final, sem os números
- 1996: a página só traz os dois grupos da 1ª fase (sem números; os três primeiros de cada um se classificaram) e a ordem do "Championship Playoff" (o Toffa desclassificado), sem jogos
- 1997: a página só traz os três primeiros da tabela final (Mogas 90, Dragons de l'Ouémé e ASACO), sem os números, os outros participantes e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées)
- 1998: a RSSSF só traz a tabela ("Source: Africa Soccer"), sem jogos; os clubes não jogaram o mesmo número de jogos
- 1999: "Mini Tournoi de Football", "to bridge a transition period until the resurrection of the league": 4 grupos de 3, semifinais e final; a disputa do 5º lugar (Variétés x UNB e Buffles x Postel) não tem placar na página e fica de fora
- 2004: a "Super-Ligue" (a fase final) foi cancelada pela federação e o título não foi dado: fica a 1ª fase completa
- 2005/06: os 2 jogos de maio de 2005 (Dynamo 0-0 Energie e JAM 0-1 Postel, a 1ª rodada "as originally announced") foram anulados e ficam de fora: a temporada recomeçou em novembro; os jogos do Vautours d'Hillacondji, que desistiu na 1ª fase com os resultados anulados, também ficam de fora
- 2007: a classificação é a tabela oficial da página ("Official Final Table", sem os gols: só o saldo), com resultados dados fora de campo que faltam na lista de jogos ("presumably 3 matches were awarded 0-0 losses against both teams"); os jogos são conferidos com a tabela calculada pela RSSSF ("based on reported results"). Espoir e JAM caíram, mas "eventually no clubs were relegated"
- 2008/09: o campeonato de transição foi declarado inválido em 2/7/2009 ("transitional championship, declared invalid")
- 2010/11: abandonado em abril de 2011 pelos conflitos entre clubes e a federação; a RSSSF só traz a tabela da interrupção, sem jogos
- 2014/15: abandonado depois da 10ª rodada ("season abandoned"); fica a tabela da interrupção
- 2016: abandonado antes da fase final ("abandoned"); fica a 1ª fase completa
- 2018/19: os jogos da AS Police, desclassificada depois de dois W.O. com todos os resultados anulados, ficam de fora (decisão do Guilherme, 23/12); vale a tabela oficial, de 18 clubes
- 2019/20: suspenso pela Covid-19 e anulado em 29/6/2020: sem campeão, sem acesso e sem rebaixamento; fica a tabela da interrupção
- 2021: 34 clubes (os da 1ª e da 2ª divisões de 2019/20) em 4 zonas; os 3 primeiros de cada zona jogam a "Super Ligue Pro" (o título) e os outros a "Super Ligue Suite" (2 grupos e a final entre os primeiros); "all clubs remain at the top level for 2021/22"
- 2024/25: 2 zonas de 18 (a Zona B com 17 depois da exclusão do JS Ouidah, rebaixado à 3ª divisão no meio da temporada com todos os resultados anulados: os jogos dele ficam de fora, como os da Police em 2018/19) e a final entre os primeiros, decidida nos pênaltis

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Dragons de l'Ouémé: 12
- Buffles du Borgou: 5
- AS Porto-Novo: 3
- Requins de l'Atlantique: 3
- Mogas 90: 3
- Coton Sport de Ouidah: 3
- Adjidja FC: 2
- ASPAC: 2
- AS Cotonou: 1
- Étoile Sportive de Porto-Novo: 1
- Lions de l'Atakora: 1
- Postel Sport: 1
- Toffa: 1
- Tonnerre d'Abomey: 1
- JA Kétou: 1
- Loto-Popo FC: 1
- Dadjè FC: 1
- AS Sobemap: 1
- Sem campeão: 2004, 2008/09, 2010/11, 2014/15, 2016, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1969 | Adjidja FC | — |
| 1970 | AS Porto-Novo | — |
| 1971 | AS Cotonou | — |
| 1972 | AS Porto-Novo | — |
| 1973 | AS Porto-Novo | — |
| 1974 | Étoile Sportive de Porto-Novo | — |
| 1978 | Dragons de l'Ouémé | — |
| 1979 | Dragons de l'Ouémé | — |
| 1980 | Buffles du Borgou | — |
| 1981 | Adjidja FC | — |
| 1982 | Dragons de l'Ouémé | Requins de l'Atlantique |
| 1983 | Dragons de l'Ouémé | — |
| 1984 | Lions de l'Atakora | — |
| 1985 | Requins de l'Atlantique | — |
| 1986 | Dragons de l'Ouémé | — |
| 1987 | Requins de l'Atlantique | — |
| 1989 | Dragons de l'Ouémé | — |
| 1990 | Requins de l'Atlantique | — |
| 1991 | Postel Sport | — |
| 1992 | Buffles du Borgou | — |
| 1993 | Dragons de l'Ouémé | — |
| 1994 | Dragons de l'Ouémé | — |
| 1995 | Toffa | — |
| 1996 | Mogas 90 | Dragons de l'Ouémé |
| 1997 | Mogas 90 | Dragons de l'Ouémé |
| 1998 | Dragons de l'Ouémé | Mogas 90 |
| 1999 | Dragons de l'Ouémé | Mogas 90 |
| 2001/02 | Dragons de l'Ouémé | Requins de l'Atlantique |
| 2003 | Dragons de l'Ouémé | Buffles du Borgou |
| 2004 | — | — |
| 2005/06 | Mogas 90 | Dragons de l'Ouémé |
| 2007 | Tonnerre d'Abomey | Soleil FC |
| 2008/09 | — | — |
| 2009/10 | ASPAC | Buffles du Borgou |
| 2010/11 | — | — |
| 2011/12 | ASPAC | Tonnerre d'Abomey |
| 2012/13 | JA Kétou | Panthères de Djougou |
| 2013/14 | Buffles du Borgou | Panthères de Djougou |
| 2014/15 | — | — |
| 2016 | — | — |
| 2017 | Buffles du Borgou | Energie FC |
| 2018/19 | Buffles du Borgou | Béké FC |
| 2019/20 | — | — |
| 2021 | Loto-Popo FC | Buffles du Borgou |
| 2021/22 | Coton Sport de Ouidah | Buffles du Borgou |
| 2022/23 | Coton Sport de Ouidah | Loto-Popo FC |
| 2023/24 | Coton Sport de Ouidah | Dadjè FC |
| 2024/25 | Dadjè FC | Coton Sport de Ouidah |
| 2025/26 | AS Sobemap | Coton Sport de Ouidah |

**Rebaixados marcados na classificação:** 39 em 11 edições (só onde a tabela publicada marca a queda); quem mais caiu: Dynamo de Parakou (2), Requins de l'Atlantique (2), Avrankou Omnisport (2), AS Oussou Saka (2), Soleil FC (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1998: Panthères de Djougou +2
- 1998: Buffles du Borgou +2
- 2014/15: Ayéma d'Adjarra -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ben-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **benin03 · 29:** «9.Tonnerre» → «6.Tonnerre»: posição trocada na página (a ordem e os pontos dizem 6º)
- **benin03 · 374:** «9.Tonnerre» → «6.Tonnerre»: posição trocada na página (a ordem e os pontos dizem 6º)
- **benin03 · 31:** «6.Panthères» → «8.Panthères»: posição trocada na página (a ordem e os pontos dizem 8º)
- **benin03 · 376:** «6.Panthères» → «8.Panthères»: posição trocada na página (a ordem e os pontos dizem 8º)
- **benin03 · 33:** «8.Cavaliers» → «9.Cavaliers»: posição trocada na página (a ordem e os pontos dizem 9º)
- **benin03 · 378:** «8.Cavaliers» → «9.Cavaliers»: posição trocada na página (a ordem e os pontos dizem 9º)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 7)

- **2014/15 · benin2015:61:** [lados = {'m': (1, 1), 'v': (0, 1)}, obs = o 1-1 valeu para o JS Agonlin (empate); o ASPAC perdeu por 0-1 (escalou jogador irregular)] "result for JSA stood but awarded 0-1 loss against ASPAC": empate para o JSA e derrota por 0-1 para o ASPAC, como a tabela conta
- **2014/15 · benin2015:65:** [lados = {'m': (2, 2), 'v': (0, 2)}, obs = o 2-2 valeu para o Mogas 90 (empate); o Ayéma perdeu por 0-2 (escalou jogador irregular)] "result for Mogas stood but awarded 0-2 loss against Ayéma": empate para o Mogas 90 e derrota por 0-2 para o Ayéma, como a tabela conta
- **2013/14 · benin2014:279:** [vale o placar de campo] a nota "later annulled" é do Avrankou x ASPAC, da linha de cima (a página põe o fim dela na coluna da direita): o 1-1 valeu, como a tabela conta
- **2007 · benin07:306:** [wo_v, gm = None, gv = None] abandonado com 1-1 e dado ao Tonnerre ("match awarded 0-0 to Tonnerre"): vitória sem gols, como a tabela conta
- **2007 · benin07:471:** [wo_m, gm = None, gv = None] abandonado com 1-0 aos 16', o Buffles saiu de campo ("to be awarded 0-0 to Espoir"): vitória sem gols do Espoir, como a tabela conta
- **2003 · benin03:79:** [oficial = None] a vitória dada ao Panthères (3-0, "ASACO forfeited") não valeu: o jogo foi remarcado ("but later rescheduled") e a tabela conta o 0-1
- **2003 · benin03:356:** [gc_ambos = 3] derrota por 0-3 dada aos dois ("awarded 0-3 loss to both teams; referees dns"): a tabela conta 3 gols contra de cada um

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **2001/02 · benin02:455:** tabela não oficial da RSSSF ("(Unofficial) Table including head-to-head preliminary round"), que soma os jogos da 1ª fase entre os 8 da fase final: não vale (decisão do Guilherme, 23/12)
- **2016 · benin2016:303:** tabela da fase final, que não começou ("season abandoned before start final stage"): os 8 classificados com 0 jogos
- **2021 · benin2021:1180:** tabela do grupo A/B da "Super Ligue Suite" depois da 9ª rodada (de 12): não é a final
- **2021 · benin2021:1194:** tabela do grupo C/D da "Super Ligue Suite" depois da 9ª rodada (de 12): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1996:** A classificação é só a ordem do "Championship Playoff" (Mogas 90, Dragons de l'Ouémé, Buffles du Borgou, Energie Sport, Postel Sport e o Toffa, desclassificado); os outros 10 clubes da 1ª fase (Olympic de Porto-Novo, Requins, ASACO, Vautour, Lions d'Atakora, Entente Forces Armées, Etoile de Porto-Novo, UNB, Panthères e Cheminots) ficam de fora: a página não dá a ordem deles.
- **1997:** Os outros participantes (Requins, Energie Sport, Postel Sport, Lions d'Atakora, Etoile Porto-Novo e Buffles) e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées) ficam de fora: a página não dá a ordem deles.
- **2001/02:** Divergências que ficam (sem terceira fonte; a tabela da Wikipédia fr do grupo B é de outra fonte, com outros números para quase todos os clubes): o Soleil FC tem 1 gol pró e 2 contra a mais nos jogos que na tabela, e o Vautours d'Ilacondji 1 gol pró e 2 contra a menos; não há jogo entre os dois cuja troca de placar feche as duas linhas.
- **2001/02:** A fase final ("Super-Ligue") é a tabela oficial: os 8 só jogam contra os do outro grupo, e a tabela somada da RSSSF (com os confrontos da 1ª fase) não é oficial (decisão do Guilherme, 23/12).
- **2003:** A fase final ("Super-Division") é a tabela oficial: os 8 só jogam contra os do outro grupo (decisão do Guilherme, 23/12).
- **2005/06:** A fase final ("Super-League") é a tabela oficial (10 clubes, os 4 ou 5 primeiros de cada grupo); o "Barrage" (os de baixo dos dois grupos, menos o Vautours, que desistiu) é o grupo do rebaixamento. As tabelas da página vêm "w/o some goals" e com jogos não disputados ("---") nas duas fases.
- **2012/13:** A lista da Wikipédia pt dá o "JS Cotonou" campeão; a RSSSF e as Wikipédias en e fr dão o JA Plateau (Pobè), hoje JA Kétou: é erro da pt (a lista dela não entra na conferência).
- **2014/15:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Dragons de l'Ouémé x AS Sobemap, 15/3/2015); fica o mando da RSSSF.
- **2014/15:** O ogol traz o calendário inteiro (182 jogos), com "ADI" (adiado) nos que não foram jogados depois da interrupção: só os 68 jogados casam com a RSSSF.
- **2021:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AS Police Républicaine x ASPAC, 31/1/2021); fica o mando da RSSSF.
- **2021:** Divergência que fica (sem terceira fonte): o Réal Sport tem 1 gol pró e 1 contra a mais na tabela do grupo A/B da "Super Ligue Suite" que nos jogos; o jogo dele da 10ª rodada ("Réal Sport drw Dadjè") não tem placar na página ("[*] missing goals round 10").
- **2023/24:** O ogol troca o adversário do Requins de l'Atlantique em 25/11/2023 ("Requins 2-1 AS Cotonou"; a RSSSF: Requins 2-1 Aïnonvi FC): fica a RSSSF.
- **2023/24:** O ogol dá 0-0 em 37 jogos (de fevereiro a junho de 2024) que a RSSSF tem com outro placar, e outro placar em mais 9: o 0-0 é o que o ogol põe nos jogos sem resultado. Fica a RSSSF, cuja soma dos jogos fecha com todas as tabelas da temporada.
- **2024/25:** Divergência que fica (sem terceira fonte): o Coton Sport de Ouidah tem 2 gols pró e 2 contra a mais na tabela da Zona B que nos jogos (talvez o 1-1 anulado contra o JS Ouidah, "[1-1]", contado pela página, e mais um gol de cada lado em outro jogo).
- **2024/25:** O ogol usa o código do antigo US Kraké (o AS Sobemap) para o USS Kraké novo, e chama o AS Sobemap de "USSK" (2024/25 e 2025/26).
- **2024/25:** O ogol dá 0-0 em 35 jogos que a RSSSF tem com outro placar, e outro placar em mais 19 (quase sempre com menos gols): fica a RSSSF, cuja soma dos jogos fecha com as duas tabelas (menos a linha do Coton Sport). Os jogos do JS Ouidah, anulados, o ogol marca "ANU".

### Identidade dos clubes

Regras em `coleta/ben-1/clubes_ben.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Benin: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Dragons de l'Ouémé", "Buffles du Borgou",
  "ASPAC", "Requins de l'Atlantique").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (beninchamp.html: "Adjidja FC [includes Forces
  Armées du Dahomey]") e pelas notas das páginas ("were renamed", "changed name to", "new name for", "formerly"):
  Adjidja FC = Forces Armées du Dahomey (FAD) = Entente des Forces Armées ("Entente des Forces Armées FC were renamed
  Adjidja FC", 2019/20; "Ajijas" em 1982 e na Wikipédia); Mambas Noirs = Donjo FC ("on May 27 Donjo FC changed name to
  Mambas Noirs FC de Cotonou", 2005/06); Avrankou Omnisport = ASJA (Association Sportive de la Jeunesse d'Avrankou;
  "changed name", 2005/06); USC = Cheminots de l'Ocbn ("Cheminots de l'Ocbn FC were renamed USC", 2008/09); JA Kétou =
  JS Pobè até 2008/09 = JA Plateau ("JA Plateau are a new name for JS Pobè who were readmitted after being excluded
  2009/10", 2010/11) = JA Cotonou ("JA Plateau (Pobè) were relocated to Cotonou and renamed JA Cotonou", 2016; "JA
  Cotonou were renamed JA Kétou", 2021/22); Loto-Popo FC = Adjobi de Sakété = ESAE ("Adjobi de Sakété were renamed
  ESAE", 2016; "ESAE FC were renamed Loto-Popo FC", 2021); UAC = UNB ("UNB (Université National du Bénin FC) were
  renamed UAC", 2016; "aka Université d'Abomey Calavi", 2008/09); Aziza FC = Royal FC = UPI-ONM ("Royal FC changed name
  to UPIN ONM", 2014/15; "UPI-ONM FC were renamed Aziza FC", 2022/23); AS Takunnin = Entente FC ("Entente FC were renamed
  AS Takunnin", 2021); Damissa FC = AS Tado ("AS Tado were renamed Damissa FC", 2021); AS Sobemap = USS Kraké até 2020
  ("USS Kraké were renamed AS Sobemap", 2021; "US Kraké also known as USS Kraké", 2007; a Wikipédia fr: "SBMP Sports" /
  "SBMS Sports"); Djèffa FC = Zazira FC ("Zazira FC were renamed Djèffa FC", 2021); Coton Sport de Ouidah = Tanéka FC ("Tanéka
  FC were renamed Coton Sport FC", 2021/22); Aïnonvi FC = Eternel FC = OFMAS-SAD ("Eternel FC are to be renamed OFMAS-SAD
  FC", 2021/22; "OFMAS-SAD FC were renamed Aïnonvi FC", 2023/24); AS Elite Sport de Godomey = Etoiles Filantes
  Omnisports ("were renamed AS Elite Sport de Godomey in Oct 2025"); Energie FC = Energie Sport = SBEE ("Energie aka
  SBEE"); AS Oussou Saka = ASOS; Tonnerre d'Abomey = Tonnerre de Bohicon = Tonnerre FC; Dynamo de Parakou = Dynamo
  Unacob (o "Dynamo Unacob FC de Parakou (Malanville)" de 2004 a 2008/09); JA Missérété = JAM; Lions de l'Atakora =
  Lions de l'Atakory (o campeão de 1984) = Lions de Natitingou.
- Separados (sem nota que os ligue): o JS Pobè de 2018/19 em diante e o JS Pobè de 2003 a 2008/09 (que virou o JA
  Plateau); o USS Kraké de 2024/25 em diante (que veio da 2ª divisão e trocou de lugar com o Aïnonvi FC: "USS Kraké
  exchanged places with Aïnonvi FC") e o de antes (o AS Sobemap); o Cavaliers de Parakou (1998 a 2003) e o AS Cavaliers
  de Nikki (2021 em diante); o AS Porto-Novo (campeão em 1970, 1972 e 1973) e o AS Oussou Saka de Porto-Novo (a
  Wikipédia en liga os dois, a RSSSF e a fr não); o Entente FC (o AS Takunnin) e o Entente des Forces Armées (o Adjidja
  FC); o Dynamo de Parakou e o Dynamo d'Abomey.
- Nomes curtos que dependem do ano: "Dynamo" sozinho é o de Parakou até 2008/09 (o Dynamo Unacob) e o d'Abomey de 2016
  em diante; "Cavaliers" é o de Parakou até 2010 e o de Nikki depois; "JS Pobè" é o JA Kétou até 2009 e o outro clube
  depois; "USS Kraké" / "Kraké" é o AS Sobemap até 2023 e o USS Kraké novo de 2024 em diante.
- Nomes do ogol: "Tonnerre Abomey", "Énergie SBEE", "Réal Sports", "Tukunnin" (o AS Takunnin), "Centre Tanéka" (o
  Coton Sport de Ouidah em 2021), "JSO" (JS Ouidah), "JAK" (JA Kétou), "UPI-ONM FC" (o Aziza FC, ainda em 2023/24),
  "USSK" (o AS Sobemap em 2023/24 a 2025/26; o ogol dá o código do antigo "US Kraké" ao USS Kraké novo).
- Nomes que já existem em outros pacotes ganham a cidade ou o nome completo (comparados com data/coleta/*/pacote/
  clubes.csv em 23/12/2026): "AS Police Républicaine" (o nome de 2024/25; há o "AS Police" da mli-1), "Coton Sport de
  Ouidah" (o "Coton Sport" de Garoua é da cmr-1), "Abeilles de Parakou" (o "Abeilles" da cgo-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1975, 1976, 1977 e 1988 ("no competition"), 2000 e 2000/01, a 2026/27 (em andamento), as copas, a 2ª e a 3ª divisões e os torneios regionais.
- **Edições sem jogos** (28): 1969, 1970, 1971, 1972, 1973, 1974, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2010/11, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1969 a 1997 só o campeão, pela lista da RSSSF (beninchamp.html). 1982, 1996 e 1997 têm só a ordem dos primeiros, sem números; 1998, 2010/11 e 2011/12 só a tabela; há jogos em 1999 e de 2001/02 em diante. A tabela oficial de 2007 não tem os gols (só o saldo). Fonte que resolveria: o arquivo da Fédération Béninoise de Football ou a imprensa de Cotonou.
- Decisões do Guilherme (23/12, opção A em todas): a era colonial fica fora, e 2000 e 2000/01 também. As abandonadas entram sem campeão; 1999 (o mini tournoi) é edição normal; a temporada de jan-ago de 2021 é "2021". A Super-Ligue de 2001/02 a 2005/06 entra com a tabela oficial. Os jogos de maio de 2005 e os da Police em 2018/19 ficam fora; 2007 com a tabela oficial; 2025/26 com o AS Sobemap. Pela mesma regra, os jogos do Vautours (2005/06) e do JS Ouidah (2024/25) também ficam fora (a confirmar).
- Divergências pequenas que ficam (sem terceira fonte): 2001/02 (Soleil e Vautours), 2021 (Réal Sport) e 2024/25 (Coton Sport). As listas de campeões da Wikipédia en e fr batem nos 43 anos; a pt dá o JS Cotonou em 2012/13 (erro).
- Artilheiros: nenhum (a RSSSF não dá; a lista da Wikipédia en, de 2019/20 a 2023/24, fica sem a 2ª fonte, COD1-009). Autores dos gols em 5 gols; cartões, nenhum.
- Identidade a conferir: Adjidja FC = FAD = Entente des Forces Armées; JA Kétou = JS Pobè (2003 a 2008/09) = JA Plateau = JA Cotonou, com o JS Pobè de 2018/19 em diante separado; AS Sobemap = USS Kraké até 2020, com o USS Kraké de 2024/25 separado; Loto-Popo = Adjobi = ESAE; Aïnonvi = Eternel = OFMAS-SAD; Aziza = Royal FC = UPI-ONM; Damissa = AS Tado; AS Takunnin = Entente FC; Coton Sport = Tanéka; Mambas Noirs = Donjo; Avrankou = ASJA; USC = Cheminots; UAC = UNB. Separados: Cavaliers de Parakou x AS Cavaliers de Nikki; AS Porto-Novo x AS Oussou Saka (a Wikipédia en liga os dois). O ogol troca o mando em 2 jogos, põe 0-0 nos jogos sem resultado (uns 70 em 2023/24 e 2024/25) e chama o AS Sobemap de "USSK".

## 10. Arquivos e comandos

Código em `coleta/ben-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Benin no ogol ("Liga Benin") para data/coleta/ben-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Benin para data/coleta/ben-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Benin, em inglês ("Benin Premier League"), em francês |
| `clubes_ben.py` | Identidade dos clubes do Benin: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Benin: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Benin (ben-1): de 1969 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Benin, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Benin e grava o pacote em data/coleta/ben-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Benin: trechos das páginas da RSSSF (data/coleta/ben-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato do Benin com o ogol (copiado de coleta/moz-1/outras_fontes.py). |
| `ver.py` | Ajuda da conferência do campeonato do Benin: mostra os jogos entre dois clubes numa edição, com a linha da página e o |
| `wiki_tabelas.py` | Wikipédia do campeonato do Benin: as tabelas dos artigos de temporada (data/coleta/ben-1/wikipedia/en_<temporada>.txt; |

- Fontes baixadas: `data/coleta/ben-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-ben-1/`.
- Pacote: `data/coleta/ben-1/pacote/`; relatório: `docs/coleta/ben-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ben-1/baixar_ogol.py
python coleta/ben-1/baixar_rsssf.py
python coleta/ben-1/baixar_wikipedia.py
python coleta/ben-1/importar.py
python coleta/ben-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py ben-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

