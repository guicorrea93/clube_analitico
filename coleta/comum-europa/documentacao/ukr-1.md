# Campeonato Ucraniano (`ukr-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/ukr-1/pacote/` e do importador `coleta/ukr-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/ukr-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2025/26.
- **Jogos:** 7945; **gols:** 19502; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 53; **artilheiros:** 35 temporadas com artilheiro (38 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 33 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1182 linhas, de 70 tabelas.
- **Observação da competição:** A liga da Ucrânia independente: a Vyshcha Liha de 1992 a 2007/08 e a Premier League desde 2008/09. 2021/22 foi interrompida na 18ª rodada pela invasão russa, sem campeão. Não inclui os campeonatos da república soviética da Ucrânia (1921 a 1991), abaixo da liga soviética.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Ucrânia) e rodada; calendários em `data/cache/ogol-ukr-1/` (a primavera de 1992 é a edição "1991/92" do ogol);
- Wikipédia (en): matriz de resultados (conferência jogo a jogo e os jogos que o ogol não tem), tabelas (ordem oficial, punições, notas) e a lista de campeões ("List of Ukrainian football champions", com os artilheiros);
- RSSSF: a página de cada temporada (tableso/oekrYY.html; a tabela, conferida com a da Wikipédia; a zona de queda, pela linha "-----", e as notas de quem saiu ou ficou; a data própria de cada jogo nas rodadas), a final e a disputa do 3º lugar de 1992, o jogo extra pelo título de 2005/06 e a lista de campeões (oekrchamp.html);
- transfermarkt (desde 26/12/2026): o calendário de cada temporada (`data/coleta/ukr-1/transfermarkt/cal/`, as páginas que a revisão UKR1 baixou em 25/12/2026, reduzidas aos jogos; o tm não tem 1992/93), só para as datas: com a RSSSF, contra a data da rodada que o ogol dá ao jogo adiado (`datas_fontes.py`), e a data dos jogos que o ogol não tem (os anulados do Arsenal em 2013/14).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. Jogo decidido fora de campo ("ANU", "DA" ou "WO" no ogol, sem placar): o placar da matriz, com a marca "awd"; W.O. que as tabelas contam sem os gols (até 2004/05, em 2015/16 e em 2019/20): o 3-0, sem os gols. Resultado mudado pela federação ou por tribunal (`TRIBUNAL`): o oficial, com o de campo na observação (2007/08 Metalist x Karpaty, derrota para os dois; 2012/13 Zorya x Dnipro, W.O.). Rebaixado (D-18, revisão de 26/12/2026): só quem terminou na zona de queda (a linha da RSSSF e a marca da Wikipédia) e não está na temporada seguinte; quem saiu fora da zona (falência, expulsão, licença, desistência, fusão, a guerra) "não caiu", e quem caiu em campo e ficou é "rebaixado em campo, readmitido", com o motivo. Datas: as do ogol; quando o transfermarkt e a RSSSF dão os dois o mesmo outro dia (o ogol põe o jogo adiado na data da rodada), fica o deles, sem a hora do ogol (datas.data_por_fontes).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 6, número de vitórias em 8).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 82 tabelas fecham com os jogos e 6 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 2007/08.
- Temporadas com alguma tabela divergente: 1993/94, 2007/08, 2008/09, 2016/17.
- Temporadas com número de jogos diferente do turno e returno completo: 2013/14 (224 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2300 | 100% | 0% | 92% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2285 | 100% | 58% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2075 | 100% | 98% | 99% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1285 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 20 clubes
- 1992/93: 16 clubes
- 1993/94 a 1995/96: 18 clubes
- 1996/97 a 1999/00: 16 clubes
- 2000/01 a 2001/02: 14 clubes
- 2002/03 a 2013/14: 16 clubes
- 2014/15 a 2015/16: 14 clubes
- 2016/17 a 2019/20: 12 clubes
- 2020/21: 14 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1992 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1992 a 2007/08: Vyshcha Liha
- 2008/09 a 2025/26: Premier League

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 22 temporadas
- pontos, número de vitórias, saldo de gols: 8 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 7 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- jogo único; empate, jogo extra: 3 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2003/04: punições: Zirka Kropyvnytskyi -3 pontos
- 2008/09: punições: Chornomorets Odesa -6 pontos; FC Kharkiv -3 pontos
- 2012/13: punições: Tavriya Simferopol -3 pontos
- 2013/14: punições: Volyn Lutsk -3 pontos
- 2014/15: punições: Volyn Lutsk -9 pontos; Metalurh Donetsk -6 pontos; Karpaty Lviv -9 pontos
- 2015/16: punições: Volyn Lutsk -18 pontos; Hoverla Uzhhorod -9 pontos
- 2016/17: punições: Karpaty Lviv -6 pontos; Dnipro -24 pontos; Volyn Lutsk -6 pontos
- 2021/22: temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento (RSSSF: "Table at abandonment"; oekrchamp: "abandoned due to Russian invasion"); a classificação é a do momento da interrupção

## 6. Campeões, rebaixados e punições

**Títulos:**

- Dynamo Kyiv: 17
- Shakhtar Donetsk: 16
- Tavriya Simferopol: 1
- Sem campeão: 2021/22

**Rebaixamentos:** 62 no total; quem mais caiu: Chornomorets Odesa (5), Hoverla Uzhhorod (4), Mykolaiv (3), Volyn Lutsk (3), Zirka Kropyvnytskyi (3).

**Punições em pontos:**

- 2003/04: Zirka Kropyvnytskyi -3
- 2008/09: Chornomorets Odesa -6
- 2008/09: FC Kharkiv -3
- 2012/13: Tavriya Simferopol -3
- 2013/14: Volyn Lutsk -3
- 2014/15: Volyn Lutsk -9
- 2014/15: Metalurh Donetsk -6
- 2014/15: Karpaty Lviv -9
- 2015/16: Volyn Lutsk -18
- 2015/16: Hoverla Uzhhorod -9
- 2016/17: Karpaty Lviv -6
- 2016/17: Dnipro -24
- 2016/17: Volyn Lutsk -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ukr-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Resultados decididos fora de campo (`TRIBUNAL`)

- **2007/08 · Metalist Kharkiv · Karpaty Lviv · 2008-04-19:** [derrota_dois, (4, 0)] jogo anulado pela comissão disciplinar da federação ucraniana (09/08/2010) e pelo CAS (02/08/2013), por combinação de resultado; o Metalist perdeu a medalha de bronze (Wikipédia uk: "Згідно з рішенням КДК ФФУ від 9 серпня 2010 року, рішенням САС від 2 серпня 2013 року результат матчу (4:0) анульований, обом командам зараховані технічні поразки −:−"; a tabela dela: Metalist 18-6-6, 47-27, 60 pontos, e Karpaty 29-37 gols)
- **2012/13 · Zorya Luhansk · Dnipro · 2012-10-20:** [awd, (3, 0), (3, 2)] o Dnipro escalou 8 estrangeiros (RSSSF: "Zorja Luhans'k awd Dnipro Dnipropetrovs'k [awarded 3-0; Dnipro due to fielding 8 foreign players]"); a matriz da Wikipédia e as tabelas contam o 3-0

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2014/15 · Metalurh Donetsk:** fundiu-se com o Stal Dniprodzerzhynsk, que ficou com a vaga dele na Premier League de 2015/16 (Wikipédia, 14/06/2015)
- **2015/16 · Metalurh Zaporizhzhia:** desistiu no meio da temporada (falência); os jogos que faltavam viraram W.O. (Wikipédia)
- **2017/18 · Veres Rivne:** fundiu-se com o FC Lviv, que ficou com a vaga dele em 2018/19 (Wikipédia: "a team swap after merging with NK Veres Rivne")
- **2019/20 · Karpaty Lviv:** excluído da liga no grupo de rebaixamento por não comparecer a dois jogos; os que faltavam viraram W.O. (Wikipédia)
- **2021/22 · Desna Chernihiv:** não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento
- **2021/22 · Mariupol:** não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: "cannot compete next season due to destroyed infrastructure"); a temporada foi interrompida, sem rebaixamento
- **2023/24 · Dnipro-1:** faliu e desistiu de todas as competições de 2024/25, depois de terminar em 4º (Wikipédia: "withdrew from all tournaments of the 2024–25 season due to financial hardship")
- **2025/26 · Rukh Lviv:** desistiu da Premier League depois da temporada (Wikipédia: "Rukh Lviv (withdrew)"; a barragem de rebaixamento ficou com o Oleksandriya no lugar dele)

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1992/93 · Veres Rivne:** o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over")
- **1992/93 · Zorya Luhansk:** o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over")
- **2002/03 · Metalurh Zaporizhzhia:** ficou com a vaga do Oleksandriya, que faliu (RSSSF 2003/04: "Metalurh Zaporizhzhja finished 15th and were relegated in 2003, but because FC Oleksandrija became defunct the Ukrainian Football Federation reinstalled them in the Premier League (July 4, 2003)")
- **2012/13 · Hoverla Uzhhorod:** ficou com a vaga do Kryvbas, expulso (RSSSF: "Hoverla Uzhhorod were to be relegated but due to the expulsion of Kryvbas the team was allowed to remain in the PL")
- **2012/13 · Metalurh Zaporizhzhia:** ficou porque o Stal Alchevsk, 2º da First League, recusou o acesso (RSSSF: "Metalurh Zaporizhzhja were to be relegated, but as Stal' Alchevs'k, who finished in second place in the 2012-13 First League, refused promotion, Metalurh was allowed to remain")
- **2020/21 · Mynai:** ficou com a vaga do Olimpik Donetsk, que desistiu (RSSSF: "after the season, Olimpik Donets'k withdrew; because of that, FC Mynaj were reinstated in the Premier League")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1992/93:** o rebaixamento foi cancelado depois da temporada (Wikipédia: "Relegation was canceled after the season was over"); a marca "R" de Veres Rivne e Zorya Luhansk na tabela está riscada, e os dois jogaram 1993/94
- **1999/00:** empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalist Kharkiv à frente do Metalurh Zaporizhzhia)
- **2001/02:** empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o cálculo não tem esse critério (Metalurh Zaporizhzhia e Metalist Kharkiv)
- **2002/03:** a tabela da Wikipédia marca só o Metalist Kharkiv como rebaixado; o quadro do artigo dá os dois, Metalist Kharkiv e Oleksandriya; pela RSSSF, a zona de queda é a do Metalurh Zaporizhzhia (15º, readmitido no lugar do Oleksandriya) e a do Metalist (16º), e o Oleksandriya (13º) saiu por falência (D-18: não caiu)
- **2007/08:** as tabelas da Wikipédia (en) e da RSSSF contam o Metalist 4-0 Karpaty, de antes da decisão do CAS (02/08/2013) que anulou o jogo; a classificação fica com a derrota para os dois, como a tabela da Wikipédia uk (Metalist 60 pontos, ainda 3º; UKR1-004)
- **2021/22:** temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento (RSSSF: "abandoned due to Russian invasion"); a classificação é a do momento da interrupção

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga ucraniana.
- **Cidade de cada época** (D-29 a 1; UKR1-010): o Shakhtar, o Zorya, o Olimpik e o Stal jogaram longe de casa desde 2014 (guerra no Donbass); o texto está em `CIDADES_DA_EPOCA` (clubes_ukr.py), mas o clubes.csv da Europa ainda não tem a coluna `observacao` (pedido ao código comum).
- **Mando de 4 pares com as fontes divididas** (UKR1-007): 2009/10 Shakhtar x Zorya e 2014/15 Mariupol x Volyn, Chornomorets e Dynamo; o ogol e as matrizes en e uk dão um mando, o transfermarkt e a RSSSF o outro. Fica o do ogol, até uma 4ª fonte.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões: a ESPN e o football-data não têm a liga ucraniana (fonte possível: a ficha de cada jogo no ogol ou no site da UPL).
- Mando com as fontes divididas em 4 pares (UKR1-007): 2009/10 Shakhtar x Zorya e 2014/15 Mariupol x Volyn, Chornomorets e Dynamo (em 2014 houve troca de mando por causa da guerra). O ogol e as matrizes da Wikipédia en e uk dão um mando, o transfermarkt e a RSSSF o outro. Fica o do ogol, com a nota no jogo, até uma 4ª fonte (o site da UPL ou dos clubes).
- 1999/00 e 2001/02: empates no confronto direto desfeitos pelos gols fora de casa nele (nota da Wikipédia), critério que o cálculo não tem. Tabelas da RSSSF que não fecham (a da Wikipédia fecha): 1993/94 (Zorya), 2008/09 (FC Kharkiv, sem a punição) e 2016/17 (Dnipro x Volyn, interrompido e dado 0-3).
- Fora do escopo (decisão do Guilherme, 16/12/2026): os campeonatos da república soviética da Ucrânia (1921 a 1991), as barragens com a 2ª divisão, o play-off pela vaga europeia de 2019/20 e 2026/27.
- Cidade de cada época (D-29 a 1; UKR1-010): o Shakhtar, o Zorya, o Olimpik e o Stal jogaram longe de casa desde 2014 (guerra no Donbass). O texto, feito com as notas da RSSSF, está em CIDADES_DA_EPOCA do clubes_ukr.py e entra no pacote quando o clubes.csv da Europa tiver a coluna observacao.
- Datas: ficam as do ogol, menos as 211 em que o transfermarkt e a RSSSF dão o mesmo outro dia (UKR1-005). Em 4 jogos (1995/96 1, 1996/97 2, 1998/99 1) o ogol dá a data da rodada, mas o transfermarkt e a RSSSF diferem em 1 dia entre si: fica o ogol, com a nota das duas datas. O transfermarkt não tem 1992/93, e as páginas da RSSSF de 1993/94 e 1994/95 não trazem as rodadas.

**Com o agente de revisão:** decisões da coleta que ele confere.

- 1992: dois grupos de 10 (matriz da Wikipédia, datas do ogol), final e disputa do 3º lugar em jogo único (RSSSF, datas do ogol); do 1º ao 4º pelos dois jogos, os outros pela posição no grupo. 2021/22: interrompida na 18ª rodada (invasão russa), sem campeão e sem rebaixamento.
- W.O. e jogos decididos fora de campo: "ANU", "DA" e "WO" no ogol levam o placar da matriz (marca awd); até 2004/05, em 2015/16 (Metalurh Zaporizhzhia desistiu) e em 2019/20 (Karpaty excluído), o 3-0 sem os gols nas tabelas. 2013/14: o Arsenal Kyiv desistiu e os 14 jogos dele ficam anulados (n/p), ele no fim sem números.
- Identidade 1 (16/12/2026), um clube por artigo da Wikipédia depois dos redirecionamentos, com a D-230 e a D-232 por cima (26/12/2026: refundado é outro clube): Karpaty Lviv (2020), Metalist Kharkiv (2019) e Obolon Kyiv (2013, o ex-Obolon-Brovar, desde 2023/24) têm chave própria. Os dois Kryvbas ficam juntos (as duas Wikipédias têm um artigo só). Metalist e Metalist 1925 ficam separados (este hoje se chama FC Kharkiv), e o FC Kharkiv de 2005 a 2009 fica à parte; Dnipro e Dnipro-1, separados.
- Rebaixado só na zona de queda (D-18; UKR1-001/002), pela linha da RSSSF e pela marca da Wikipédia. Não caiu: falência (Oleksandriya 2003), expulsão (Kryvbas 2013), a anexação da Crimeia (Sevastopol 2014), falta de licença (Metalist e Hoverla 2016), desistência (Olimpik 2021), fusões (Metalurh Donetsk 2015, Veres 2018), desistências e exclusões (Metalurh Zaporizhzhia 2016, Karpaty 2020, Dnipro-1 2024, Rukh 2026) e a guerra (Desna e Mariupol, 2022). Rebaixados em campo e readmitidos, com o motivo: Veres e Zorya (1992/93, rebaixamento cancelado), Metalurh Zaporizhzhia (2002/03 e 2012/13), Hoverla (2012/13) e Mynai (2020/21).
- Decisões fora de campo depois do jogo (TRIBUNAL): o Metalist 4-0 Karpaty de 2007/08 foi anulado (FFU 09/08/2010, CAS 02/08/2013) e vira derrota para os dois, como na tabela da Wikipédia uk (as tabelas en e RSSSF contam o 4-0); o Zorya x Dnipro de 2012/13, 3-2 em campo, fica W.O. 3-0 (o Dnipro escalou 8 estrangeiros). Em 2005/06, o jogo extra pelo título (14/05/2006, Kryvyi Rih, Shakhtar 2-1 Dynamo na prorrogação) entra numa fase Desempate, fora da classificação.
- Datas (UKR1-005 e UKR1-008; datas_fontes.py): quando o transfermarkt e a RSSSF (a data própria do jogo nas rodadas) concordam contra o ogol, fica a data delas, sem a hora do ogol: 211 jogos, 98 com 2 dias ou mais e 113 com 1 dia. Os 14 anulados do Arsenal (2013/14) ficam com a data do transfermarkt. O casamento é pelo par e pelo placar (sem o mando quando uma fonte o troca) e só vale para o jogo único; o calendário do tm é a cópia, reduzida, das páginas da revisão UKR1.

## 10. Arquivos

- Código: `coleta/ukr-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_ukr.py`.
- Fontes baixadas: `data/coleta/ukr-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-ukr-1/`.
- Pacote: `data/coleta/ukr-1/pacote/`; relatório: `docs/coleta/ukr-1.md`.
- Refazer do zero: `python coleta/ukr-1/baixar.py ...` (ver o docstring), `python coleta/ukr-1/importar.py`, `python coleta/comum-europa/testar_carga.py ukr-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

