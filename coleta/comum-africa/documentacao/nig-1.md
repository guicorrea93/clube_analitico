# Campeonato Nigerino (`nig-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/nig-1/pacote/`, do código `coleta/nig-1/` e do relatório `docs/coleta/nig-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 56, de 1966 a 2025/26; 28 sem jogos.
- **Jogos:** 3808 (3719 com placar); **gols:** 8152; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 56 edições; **tabelas publicadas guardadas para conferência:** 362 linhas.
- **No banco:** ainda não; **último commit do pacote:** 541ed9fe4.
- **Observação da competição:** Campeonato nacional do Níger (Championnat National, Ligue 1, Superligue) de 1966 a 2025/26, como a lista de campeões da RSSSF: 55 campeões e 2019/20 sem campeão (abandonada e anulada pela Covid-19). A era colonial (1952/53 a 1955/56) e os anos sem campeonato (1972, 1979, 1995 e 2002) ficam de fora. De 1966 a 1987 e em 1990, só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Níger (nig-1): de 1966 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (Championnat National, Ligue 1,
Superligue), como a lista da RSSSF (tablesn/nigerchamp.html, "Championships (55; since independence)"): 56 edições, 55
com campeão e 2019/20 sem campeão ("abandoned and annulled on May 5; no champions declared").
Decisões do Guilherme (23/12, opção A em todas):
- a era colonial (1952/53 a 1955/56, Renaissance Elmina; fonte: um fórum) fica de fora; de 1960 a 1965 nada se sabe;
- 1972, 1979, 1995 ("no competition") e 2002 (cancelado em março por falta de dinheiro) ficam de fora; 2026/27 (em
  andamento) também;
- 2019/20 (abandonada e anulada pela Covid-19) entra sem campeão, com os jogos e a tabela da interrupção;
- o Secteur 6 e o Secteur 7 (1966 a 1973) são o Olympic FC e o Sahel SC, com o nome da época; o AS-FNIS é o AS GNN
  (troca de nome em 2010);
- o rótulo de 1988 é "1988", como a lista (a página niger88 diz "Niger 1987/88");
- os anos com dados parciais entram com o que a página tem (jogos, tabelas e o campeão).
Ficam de fora as copas, a 2ª divisão (Deuxième Division, Ligue Nationale), as ligas regionais e a repescagem com a 2ª
divisão ("Promotion/Relegation Playoff").

Temporadas (como a lista da RSSSF): ano civil de 1966 a 1996; 1997/98; ano civil de 1999 a 2004 (a "2004" começou em
27/12/2003); 2004/05, 2005/06 e 2006/07 em duas metades; ano civil em 2008, 2009 e 2010; duas metades de 2010/11 em
diante. Há duas sobreposições de rótulo, ambas reais: "2004" e "2004/05"; "2010" e "2010/11".

Fontes dos jogos por edição: a página de cada temporada da RSSSF (niger88 ... niger99, niger00 ... niger09, niger2010 ...
niger2026; de 1966 a 1987 e em 1990 não há página: só o campeão da lista). trechos: [(página, linha inicial, linha
final)]; linha inicial 0: logo depois do título da 1ª divisão ("Championnat national de première division", "Ligue 1",
"Superligue"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Campeonato do Níger") só tem os jogos
de 2016/17 a 2022/23 (menos 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 56, de 1966 a 2025/26, como a lista de campeões da RSSSF (`nigerchamp.html`, "Championships (55; since independence)"): 55 com campeão e 2019/20 sem campeão ("abandoned and annulled on May 5; no champions declared"). Temporadas como a lista: ano civil de 1966 a 1996, 1997/98, ano civil de 1999 a 2004, 2004/05 a 2006/07 em duas metades, ano civil em 2008, 2009 e 2010, duas metades de 2010/11 em diante (as sobreposições "2004" e "2004/05", "2010" e "2010/11" são reais). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1988 a 1999 só a tabela, a ordem dos primeiros ou a final; jogos de 2001 em diante, incompletos até 2012/13); ogol (Campeonato do Níger: os jogos de 2016/17 a 2022/23, menos 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, e o palmarès do fr; as tabelas dos artigos de temporada de 2015/16 a 2018/19, 3ª fonte); a FENIFOOT (2ª fonte de 2025/26, a tabela e os jogos) e a RFI (2ª fonte do topo de 2010/11 e o intervalo da 30ª rodada), da pesquisa de pendências de fonte de 25/12/2026.

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas da lista de títulos (o nome da época vai no `nomes_fonte` como `epoca:`); Olympic FC = Secteur 6, Sahel SC = Secteur 7 e AS GNN = AS FNIS confirmados na pesquisa de 25/12/2026 (a RFI também dá AS GNN = AS FNIS). Regras em `coleta/nig-1/clubes_nig.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3-2-1 (vitória, empate, derrota) em 1991, 1992, 2001 e na 1ª fase de 2003, como as páginas dizem). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (35): 1966, 1967, 1968, 1969, 1970, 1971, 1973, 1974, 1975, 1976, 1977, 1978, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1996, 1997/98, 1999, 2000, 2001, 2006/07, 2010/11, 2012/13.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 4 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 8 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 744 | 85% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 11 | 1758 | 93% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1299 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1966 a 1987: 1 clubes
- 1988: 14 clubes
- 1989: 4 clubes
- 1990: 1 clubes
- 1991 a 1992: 10 clubes
- 1993: 12 clubes
- 1994: 3 clubes
- 1996: 2 clubes
- 1997/98: 4 clubes
- 1999: 6 clubes
- 2000: 1 clubes
- 2001: 12 clubes
- 2003: 20 clubes
- 2004: 16 clubes
- 2004/05 a 2005/06: 14 clubes
- 2006/07: 16 clubes
- 2008 a 2010: 20 clubes
- 2010/11: 16 clubes
- 2011/12 a 2016/17: 14 clubes
- 2017/18: 16 clubes
- 2018/19 a 2022/23: 14 clubes
- 2023/24: 17 clubes
- 2024/25 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1966 a 1990: 2
- 1991 a 1992: 3
- 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1966 a 2010: Championnat National
- 2010/11 a 2017/18: Ligue 1
- 2018/19 a 2025/26: Superligue

**Formato** (fases na ordem, do edicoes.csv):

- 1966 a 1987: sem jogos (só o campeão)
- 1988: jogos incompletos (só a 11ª rodada)
- 1989: sem jogos (só a classificação incompleta)
- 1990: sem jogos (só o campeão)
- 1991 a 1992: sem jogos (só a classificação incompleta)
- 1993: sem jogos (só a tabela final)
- 1994: sem jogos (só a classificação incompleta)
- 1996: jogos incompletos (só a final)
- 1997/98: jogos incompletos (só a rodada final do playoff)
- 1999: sem jogos (só a classificação incompleta)
- 2000: sem jogos (só o campeão)
- 2001: jogos incompletos (só os resultados que a página traz)
- 2003: 2 grupos + fase final
- 2004: 2 grupos + jogos de classificação + fase final + mata-mata
- 2004/05: 2 grupos
- 2005/06: jogos incompletos (só a fase final)
- 2006/07: jogos incompletos (só os resultados que a página traz)
- 2008: 4 grupos + grupos do título e do rebaixamento
- 2009: jogos incompletos (faltam cinco rodadas da fase final)
- 2010: jogos incompletos (só os resultados que a página traz)
- 2010/11: jogos incompletos (faltam as rodadas 21 a 26)
- 2011/12: pontos corridos
- 2012/13: jogos incompletos (só os resultados que a página traz)
- 2013/14 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2020/21 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2004: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Fase final (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2009: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2010: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 32 edições
- lista de campeões da RSSSF: 23 edições
- calculada com os jogos que a página traz: 1 edições

**Observações das edições:**

- 1966: a RSSSF só traz o campeão (não há página da temporada)
- 1967: a RSSSF só traz o campeão (não há página da temporada)
- 1968: a RSSSF só traz o campeão (não há página da temporada)
- 1969: a RSSSF só traz o campeão (não há página da temporada)
- 1970: a RSSSF só traz o campeão (não há página da temporada)
- 1971: a RSSSF só traz o campeão (não há página da temporada)
- 1973: a RSSSF só traz o campeão (não há página da temporada)
- 1974: a RSSSF só traz o campeão (não há página da temporada)
- 1975: a RSSSF só traz o campeão (não há página da temporada)
- 1976: a RSSSF só traz o campeão (não há página da temporada)
- 1977: a RSSSF só traz o campeão (não há página da temporada)
- 1978: a RSSSF só traz o campeão (não há página da temporada)
- 1980: a RSSSF só traz o campeão (não há página da temporada)
- 1981: a RSSSF só traz o campeão (não há página da temporada)
- 1982: a RSSSF só traz o campeão (não há página da temporada)
- 1983: a RSSSF só traz o campeão (não há página da temporada)
- 1984: a RSSSF só traz o campeão (não há página da temporada)
- 1985: a RSSSF só traz o campeão (não há página da temporada)
- 1986: a RSSSF só traz o campeão (não há página da temporada)
- 1987: a RSSSF só traz o campeão (não há página da temporada)
- 1988: a página só traz a tabela depois da 10ª rodada (só jogos e pontos: Abzin 16, Zumunta e Espoir 15, Nassara e Olympic 14, Sahel 12, Rahama 11, Fadelco 9, Akokana 8, Liberté 7, Niya e Lada 6, Ader 5, Yadio 2) e os jogos da 11ª rodada; o jogo Rahama x Niya fica de fora (o placar da página, "2-ß", não se lê); campeão: Zumunta (a lista e a página)
- 1989: a página só traz a tabela do playoff final (4 clubes, só jogos e pontos) e a nota "one point too many; possibly one club received a bonus point for its performance in the regular season"
- 1990: a RSSSF só traz o campeão (não há página da temporada)
- 1991: a página só traz a tabela final; ela mesma põe em dúvida três pontuações (Sahel "47 (46?)", Zumunta "44 (45?)", Espoir "30 (31?)"; as contas 3-2-1 dão os números entre parênteses); o Alkali Nassara foi desclassificado ("disqualified", sem números); pontos 3-2-1 (vitória, empate, derrota)
- 1992: a página só traz a tabela final com os jogos e os pontos; pontos 3-2-1 (vitória, empate, derrota)
- 1993: a página só traz a tabela do playoff final (6 clubes) e os participantes da 1ª fase, sem jogos nem números (Jangorzo, Liberté, Dan Baskoré, Espoir, Akokana e Baguezam ficaram nos grupos); no playoff, o Ader perdeu um jogo e o Aigle dois por W.O. ("counted as (goalless) wins for their opponents")
- 1994: a página só traz os três primeiros da fase final (Sahel, Olympic e Zumunta), sem números
- 1996: a página só traz a final (Sahel SC 3-2 JS Ténéré)
- 1997/98: a página só traz os dois jogos da rodada final do playoff (29/09, em Niamey) e a ordem dos quatro primeiros (Olympique, JS Ténéré, Sahel e ASFAN), sem números
- 1999: a página só traz a tabela da Super Division (6 clubes) com os pontos
- 2000: a página só traz o campeão e a descrição das fases (1ª fase em dois grupos até 24/07; a Super Division de seis clubes em turno único a partir de 15/09: Olympic, Sahel, Urana, JS Ténéré, AS FAN e US Gendarmerie), sem jogos nem tabelas; rebaixados: Zumunta e Aigle d'Agadez
- 2001: os cinco clubes da liga de Niamey (Olympique, Sahel, AS FAN, AS FNIS e Liberté) boicotaram o campeonato em protesto contra o rebaixamento do Zumunta; só o Liberté voltou, e a 1ª fase ficou com 12 clubes; a US Gendarmerie abandonou em 07/05 (W.O. nos jogos seguintes); as tabelas dos grupos só têm jogos e pontos ("group B is 5 points short, due to forfaits Gendarmerie"); a Super League (Zinder, 18 a 28/08) é a fase final; pontos 3-2-1 (vitória, empate, derrota)
- 2003: 1ª fase em dois grupos de dez (os três primeiros de cada para a fase final, a "Super Division", em Niamey; os dois últimos rebaixados; os 8ºs para uma repescagem que a página não traz); as tabelas não contam os gols de alguns jogos ("w/o goals of various matches"); 3-2-1 na 1ª fase e 3-1-0 na fase final; vários clubes perderam 1 ponto por W.O. ou jogador irregular (o [-1] das tabelas); pontos 3-2-1 (vitória, empate, derrota)
- 2004: 1ª fase em dois grupos de oito; no grupo A, o Olympic, a JS Ténéré e o Entente foram desclassificados ("forfeiting more than three times"; os jogos deles foram anulados) e o Alkali Nassara ficou em último no grupo B pelo regulamento (art. 66); a Super Division em dois grupos de cinco, semifinais, 3º lugar (Urana 1-0 Akokana) e final (Sahel SC 4-0 AS-FNIS)
- 2004/05: a fase final ("Superdivision", os três primeiros de cada grupo) não tem jogos nem tabela na página: só o campeão (AS-FNIS); a classificação dos outros clubes é a da 1ª fase
- 2005/06: a 1ª fase (dois grupos de sete) não tem jogos nem tabelas na página; ela diz que a JS Ténéré, que ganhou em campo, perdeu fora de campo os jogos com AS Police, Espoir, Jangorzo e Zumunta e caiu com o Alkali Nassara (os dois protestaram); a repescagem com a 2ª divisão (Entente x AS Madaoua, 06/09) fica de fora; a classificação é a da fase final (6 clubes)
- 2006/07: a página só traz parte das rodadas (2, 3, 4, 7, 8 e de 10 a 14 sem informação; de 16 a 30, um ou dois jogos) e tabelas do meio da temporada; a classificação é a da tabela depois da 28ª rodada (de 30; só 11 dos 16 clubes), com o Espoir em 2º pela nota da página ("Espoir FC (Zinder) finished second behind Sahel SC"; ele não aparece no topo dessa tabela)
- 2008: 1ª fase em quatro grupos de cinco (os dois primeiros para a Super Ligue de oito; os quintos para uma repescagem entre eles); as tabelas dos grupos não contam os gols de um ou outro jogo
- 2009: 1ª fase em quatro grupos de cinco (completa); da fase final ("Super Huit", turno e returno de oito) a página não traz as rodadas 8, 9, 11, 12 e 13, e a tabela final vem sem os gols; os quintos jogaram uma repescagem (Espoir e Kandadji caíram)
- 2010: 1ª fase em dois grupos de dez (Grupo A: Niamey-Agadez-Tahoua; Grupo B: Niamey-Diffa), com só as rodadas 1, 2 e 15 e alguns jogos adiados na página; o topo das tabelas finais dos grupos (os três primeiros) e o Carré d'As completo; a classificação dos outros clubes é a das tabelas depois da 15ª rodada; o Askia foi excluído ("apparently excluded")
- 2010/11: a página não traz as rodadas 21 a 26 (só a tabela depois da 20ª rodada, que fica de fora); o Malbaza saiu depois de 14 jogos ("all remaining matches awarded 0-3 losses"); a tabela final põe em dúvida os gols de cinco clubes ("[35-22?]")
- 2012/13: a página só traz parte das rodadas (muitas com "-" ou "no infos.") e a tabela final só com o campeão (AS Douanes, 26 jogos, 54 pontos); a classificação dos outros clubes é a da "Reported Table" depois da 24ª rodada (de 26)
- 2019/20: temporada abandonada e anulada pela Covid-19 (parada em 17/03/2020; "abandoned and annulled on May 5; no champions declared, no promotion or relegation")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sahel SC: 13
- Olympic FC: 12
- AS FAN: 6
- AS GNN: 6
- AS Niamey: 3
- Zumunta AC: 3
- JS Ténéré: 2
- AS Douanes de Niamey: 2
- AS SONIDEP: 2
- ASN Nigelec: 2
- Jangorzo FC: 1
- Espoir FC: 1
- AS Police de Niamey: 1
- US Gendarmerie Nationale: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1966 | Olympic FC | — |
| 1967 | Olympic FC | — |
| 1968 | Olympic FC | — |
| 1969 | Olympic FC | — |
| 1970 | Olympic FC | — |
| 1971 | AS FAN | — |
| 1973 | Sahel SC | — |
| 1974 | Sahel SC | — |
| 1975 | AS FAN | — |
| 1976 | Olympic FC | — |
| 1977 | Olympic FC | — |
| 1978 | Olympic FC | — |
| 1980 | AS Niamey | — |
| 1981 | AS Niamey | — |
| 1982 | AS Niamey | — |
| 1983 | Jangorzo FC | — |
| 1984 | Espoir FC | — |
| 1985 | Zumunta AC | — |
| 1986 | Sahel SC | — |
| 1987 | Sahel SC | — |
| 1988 | Zumunta AC | — |
| 1989 | Olympic FC | Sahel SC |
| 1990 | Sahel SC | — |
| 1991 | Sahel SC | Zumunta AC |
| 1992 | Sahel SC | Zumunta AC |
| 1993 | Zumunta AC | Olympic FC |
| 1994 | Sahel SC | Olympic FC |
| 1996 | Sahel SC | JS Ténéré |
| 1997/98 | Olympic FC | JS Ténéré |
| 1999 | Olympic FC | JS Ténéré |
| 2000 | JS Ténéré | — |
| 2001 | JS Ténéré | Alkali Nassara |
| 2003 | Sahel SC | Olympic FC |
| 2004 | Sahel SC | AS GNN |
| 2004/05 | AS GNN | — |
| 2005/06 | AS GNN | Sahel SC |
| 2006/07 | Sahel SC | Espoir FC |
| 2008 | AS Police de Niamey | AS FAN |
| 2009 | Sahel SC | AS FAN |
| 2010 | AS FAN | Sahel SC |
| 2010/11 | AS GNN | Dan Kassawa FC |
| 2011/12 | Olympic FC | Akokana FC |
| 2012/13 | AS Douanes de Niamey | — |
| 2013/14 | AS GNN | ASN Nigelec |
| 2014/15 | AS Douanes de Niamey | Sahel SC |
| 2015/16 | AS FAN | Sahel SC |
| 2016/17 | AS FAN | US Gendarmerie Nationale |
| 2017/18 | AS SONIDEP | AS GNN |
| 2018/19 | AS SONIDEP | AS Police de Niamey |
| 2019/20 | — | — |
| 2020/21 | US Gendarmerie Nationale | ASN Nigelec |
| 2021/22 | ASN Nigelec | AS Douanes de Niamey |
| 2022/23 | AS GNN | US Gendarmerie Nationale |
| 2023/24 | AS GNN | AS FAN |
| 2024/25 | AS FAN | AS Douanes de Niamey |
| 2025/26 | ASN Nigelec | US Gendarmerie Nationale |

**Rebaixados marcados na classificação:** 41 em 20 edições (só onde a tabela publicada marca a queda); quem mais caiu: Alkali Nassara (3), Zumunta AC (3), Jangorzo FC (3), ASAF (2), Soniantcha FC (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1991: Sahel SC +1
- 1991: Zumunta AC -1
- 1991: Espoir FC -1
- 2003: Alkali Nassara -1
- 2003: Urana FC -1
- 2003: Jangorzo FC -1
- 2003: Liberté FC -2
- 2003: National Dendi -1
- 2003: AS CBK -3
- 2003: Gourama FC -4

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nig-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **niger91 · 23:** «18   disqualified» → «disqualified»: a linha do Alkali Nassara não tem números ("disqualified"): o 18 dos jogos era lido como pontos
- **niger05 · 34:** «12  5  2  4 13-14 20» → «12  6  2  4 13-14 20»: a linha do Dan Gourmou diz 5 vitórias, mas 5+2+4 = 11 jogos e os 20 pontos são de 6 vitórias; os jogos dão 6-2-4
- **niger05 · 270:** «12  5  2  4 13-14 20» → «12  6  2  4 13-14 20»: a linha do Dan Gourmou diz 5 vitórias, mas 5+2+4 = 11 jogos e os 20 pontos são de 6 vitórias; os jogos dão 6-2-4
- **niger2010 · 89:** «-.Askia» → «10.Askia»: a linha do Askia (excluído) vem sem a posição; ele é o 10º do grupo A

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **2003 · niger03:250:** [wo_v, gm = None, gv = None] vitória dada ao Entente ("awarded to Entente for fraud with player license by Sahel"; abandonado com 8-0 para o Sahel quando o Entente saiu de campo); a tabela conta a vitória do Entente, sem gols
- **2003 · niger03:313:** [vale o placar de campo, gm = 2, gv = 0] abandonado com 2-0 quando o AS CBK saiu de campo; o placar valeu (a tabela conta a vitória do Olympic e os 2 gols contra o AS CBK)
- **2015/16 · niger2016:405:** [descartado] o mesmo jogo (Olympic FC 1-1 AS Police) aparece de novo em 01/08, depois do de 29/07, na mesma rodada; a tabela conta um só (fica o de 29/07)
- **2024/25 · niger2025:50:** [wo_v, gm = 1, gv = 0] vitória dada ao Olympic; o 1-0 do Jangorzo em campo fica nos gols ("original scoreline of 1-0 to Jangorzo not changed in goal records")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 10)

- **2006/07 · niger07:89:** tabela com só os jogos que a página conhece, depois da 9ª rodada: não é a final
- **2009 · niger09:363:** tabela da fase final depois da 7ª rodada (de 14): não é a final
- **2010 · niger2010:50:** tabela do grupo A depois da 2ª rodada: não é a final
- **2010 · niger2010:78:** tabela do grupo A depois da 15ª rodada (de 18): não é a final (fica na classificação)
- **2010 · niger2010:120:** tabela do grupo B depois da 2ª rodada: não é a final
- **2010 · niger2010:145:** tabela do grupo B depois da 15ª rodada (de 18): não é a final (fica na classificação)
- **2010/11 · niger2011:307:** tabela depois da 20ª rodada (de 30): não é a final
- **2012/13 · niger2013:202:** tabela do meio da temporada (17 a 19 jogos): não é a final
- **2012/13 · niger2013:231:** "Reported Table" depois da 24ª rodada (de 26): não é a final (fica na classificação)
- **2012/13 · niger2013:270:** a tabela final só traz o campeão (fica na classificação)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 19)

- **1993:** 2 pontos por vitória no playoff: confirmado (pesquisa de 25/12/2026; a tabela do playoff só fecha assim: Zumunta 9 vitórias e 18 pontos, Olympic 8 e 16, Sahel 7 e 14).
- **2006/07:** Classificação com as posições da página (a tabela depois da 28ª rodada pula posições: "..." no lugar do Espoir, do AS Police, do Zumunta, do Jangorzo e do Akokana): AS GNN 8º, AS Douanes 10º, Olympic 11º, Entente 13º, US Gendarmerie 14º, Dan Baskoré 15º e ASAF 16º; Sahel 1º, Espoir 2º (a nota da página) e Urana, AS FAN e Malbaza do 3º ao 5º.
- **2006/07:** ASAF: "16. ASAF Zinder 27 ?? Relegated": os 27 são os jogos; os pontos a página não sabe ("??").
- **1996:** A página traz um autor só do jogo ("3-2 89' Douramane Yacouba"): o gol da vitória; os outros não.
- **2003:** Os gols de três jogos dados fora de campo (USGN x JST, "originally 1-1"; Jangorzo x Olympic, "originally 2-2"; Jangorzo x Nassara, "originally 3-1") ficam de fora, como nas tabelas ("w/o goals of various matches"): a vitória entra sem placar.
- **2010/11:** 2ª fonte do topo da tabela: a RFI de 25/07/2011 ("ASGNN est sacré champion du Niger", arquivada no web.archive.org): AS GNN 62 pontos, Dan Kassawa 53, AS FAN 48, como a RSSSF.
- **2010/11:** A rodada 30 (sem data na página) fica sem data, com a nota "data entre 23/07/2011 e 24/07/2011" (a RFI: "disputée les 23 et 24 juillet"; D-228). Jangorzo x Alkali Nassara: o Soccerway arquivado dá 5-1; fica o 1-1 da RSSSF.
- **2013/14:** Artilheiro: nenhum. O Moctar Yacouba da RSSSF não tem 2ª fonte independente (a Wikipédia fr parece copiar a RSSSF; COD1-009).
- **2023/24:** Artilheiro: nenhum. Adebayor (AS GNN) é o artilheiro nas fontes, mas elas divergem nos gols (22 e 29).
- **2024/25:** Artilheiro: nenhum. Addae (AS FAN) é o artilheiro nas fontes, mas elas divergem nos gols (15 e 18).
- **2025/26:** 2ª fonte: a FENIFOOT (fenifoot.football, Super Ligue): a tabela final igual nas 16 linhas e 196 dos 199 jogos com placar iguais. Sahel SC x US Gendarmerie (4ª rodada): FENIFOOT 0-1; fica o 0-2 da RSSSF, que fecha a tabela.
- **2025/26:** Artilheiro: nenhum. Osman Ibrahim (17 gols) só na Wikipédia.
- **2016/17:** O ogol dá outra data em 17 jogos (9 com até 9 dias de diferença; 1 com 26 dias; 7 com o ano errado, dezembro de 2017 no lugar de 2016); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- **2017/18:** O ogol dá outra data em 35 jogos (22 com até 9 dias de diferença; 13 com 17 a 37 dias, a do ogol mais cedo); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- **2018/19:** O ogol dá outra data em 22 jogos (21 com até 9 dias de diferença); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- **2020/21:** O ogol dá outra data em 4 jogos (a 1ª rodada em 07/09/2020, que a RSSSF dá em 07/12/2020); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- **2020/21:** Nos jogos com a vitória dada fora de campo e os gols do campo mantidos ("awarded as win to ...; goal records unchanged"), o ogol registra um placar com a vitória do clube que ganhou os pontos (seis jogos: Jangorzo x Espoir, JS Ader x Espoir, Nigelec x Sahel, SONIDEP x Gendarmerie, Nigelec x Jangorzo e Urana x AS GNN); fica o placar do campo, que as tabelas da RSSSF contam nos gols.
- **2021/22:** Nos jogos com a vitória dada fora de campo e os gols do campo mantidos ("awarded as win to ...; goal records unchanged"), o ogol registra um placar com a vitória do clube que ganhou os pontos (Racing x Gendarmerie, 1-0 no ogol); fica o placar do campo, que as tabelas da RSSSF contam nos gols.
- **2022/23:** O ogol dá outra data em 7 jogos (com o ano errado: janeiro e fevereiro de 2022 no lugar de 2023); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).

### Identidade dos clubes

Regras em `coleta/nig-1/clubes_nig.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Níger: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Sahel SC", "AS FAN", "AS GNN", "ASN Nigelec").
- Os que mudaram de nome são um só, pelas notas da lista de títulos da RSSSF (nigerchamp.html) e pelas decisões do
  Guilherme (23/12/2026, opção A):
  Olympic FC = Secteur 6 ("Olympic FC was formed in 1974 from Secteur 6"; os 5 títulos de 1966 a 1970 contam para ele);
  Sahel SC = Secteur 7 ("Sahel SC was formed in 1974 from Secteur 7"; o título de 1973); AS GNN = AS-FNIS ("AS-FNIS
  (Forces Nationales d'Intervention et Sécurité) renamed ASGNN (Garde Nationale Nigérienne) in 2010"; a lista: "AS Garde
  Nationale (Niamey) [includes 2 titles as AS FNIS]"). O nome da época (Secteur 6, Secteur 7, AS-FNIS) vai no
  nomes_fonte como "epoca:" (importar.EPOCAS). As três identidades estão confirmadas (pesquisa de pendências de fonte,
  25/12/2026; a RFI também dá AS GNN = AS FNIS): não estão mais "a conferir".
- Mesmas siglas com grafias diferentes: AS FAN = ASFAN = AS-FAN (Forces Armées Nigériennes); US Gendarmerie Nationale =
  USGN = USG = US GN = "Gendarmerie"; ASN Nigelec = AS NIGELEC = NIGELEC; JS Ténéré = JST = Jeunesse Sportive du
  Ténéré = "Ténéré"; Alkali Nassara = Nassara AC = Nassara Alkali Club = "Nassara" (Zinder); Tagour Provincial Club =
  Tagour PC = Tagour Club (Dosso); Soniantcha FC = AS Sonintcha (Tillabéri); Niima FC = Niima du Manga (Diffa); Aigle
  d'Agadez = Aigles = Aigle; AS Douanes de Niamey = AS Douanes = Douane(s) ("AS Douanes (Tillabéry)" em 2004 e 2004/05,
  a região em volta de Niamey); AS Police de Niamey = AS Police = Police.
- Nomes com a cidade (o mesmo nome já existe em outro país): AS Douanes de Niamey (AS Douanes da mtn-1 e da gab-1) e AS
  Police de Niamey (AS Police da mli-1 e da ben-1).
- Separados: o Ader FC de Tahoua (1988 a 2010/11) e a JS Ader (2019/20 e 2020/21, "JS Ader (Ader)"); o AS CBK e o
  Gourama FC, os dois de Birni N'Konni.
- Nomes curtos: "Olympic", "Olympique" é o Olympic FC; "Sahel" o Sahel SC; "Espoir" o Espoir FC de Zinder; "Police" o
  AS Police de Niamey; "Douane" o AS Douanes de Niamey; "Racing" o Racing FC de Boukoki.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1960 a 1965 (nada conhecido), 1972, 1979 e 1995 ("no competition"), 2002 (cancelado por falta de dinheiro), 2026/27 (em andamento), a Coupe Nationale, a Super Coupe, as copas da liga de Niamey de 2001, a 2ª divisão, as ligas regionais e a repescagem com a 2ª divisão.
- **Edições sem jogos** (28): 1966, 1967, 1968, 1969, 1970, 1971, 1973, 1974, 1975, 1976, 1977, 1978, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992, 1993, 1994, 1999, 2000.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1966 a 1987 e 1990 só com o campeão (não há página da RSSSF); de 1988 a 2000 só a tabela (1991; 1993, só o playoff), os pontos (1989, 1992, 1999), a ordem dos primeiros (1994, 1997/98) ou a final (1996); jogos incompletos em 2001, 2005/06 (só a fase final), 2006/07, 2009, 2010, 2010/11 e 2012/13; 2004/05 sem a fase final. Fonte que resolveria: o arquivo da FENIFOOT ou o jornal Le Sahel (Niamey).
- Decisões do Guilherme (23/12, opção A em todas): a era colonial (1952/53 a 1955/56) fora; 1972, 1979, 1995, 2002 e 2026/27 fora; 2019/20 (abandonada e anulada) sem campeão, com os jogos e a tabela da interrupção; Secteur 6 e Secteur 7 = Olympic FC e Sahel SC, e AS-FNIS = AS GNN (nome da época no nomes_fonte); o rótulo de 1988 é "1988". Fora também as repescagens com a 2ª divisão.
- 2006/07 com o Espoir vice pela nota da página (fora do topo da tabela da 28ª rodada); 2010 e 2012/13 com classificações de antes do fim; 1991 com três pontuações em dúvida na própria página; o sistema de pontos de 1966 a 1990 (2 por vitória, só 1988 e 1989 confirmam) e de 1994 a 2000 (3-1-0, a página não diz) sem confirmação.
- Artilheiros: nenhum (COD1-009: a RSSSF só dá o artilheiro em 2013/14 e 2016/17, e a Wikipédia en só de 2023/24 a 2025/26; nenhum ano tem as duas); autores dos gols, nenhum; cartões, nenhum.
- Pesquisa de pendências de fonte (25/12): FENIFOOT como 2ª fonte de 2025/26 (tabela igual; Sahel x USGN da 4ª rodada 0-1 na FENIFOOT, fica o 0-2 da RSSSF) e RFI como 2ª fonte do topo de 2010/11 (a 30ª rodada fica sem data, com o intervalo 23-24/07/2011; Jangorzo x Alkali 5-1 no Soccerway, fica o 1-1). 1993: 2 pontos por vitória confirmado. 2006/07: as posições da página (a tabela pula posições) e o ASAF com 27 jogos, sem pontos. Identidades confirmadas: Olympic FC = Secteur 6, Sahel SC = Secteur 7, AS GNN = AS-FNIS; seguem: AS FAN = ASFAN; US Gendarmerie Nationale = USGN; ASN Nigelec = AS NIGELEC; Alkali Nassara = Nassara AC (Zinder); Tagour Provincial Club = Tagour PC; Soniantcha FC = AS Sonintcha; Niima FC = Niima du Manga; o "AS Douanes (Tillabéry)" de 2004 e 2004/05 = AS Douanes de Niamey; separados o Ader FC (Tahoua) e a JS Ader. Nomes com a cidade: AS Douanes de Niamey (mtn-1, gab-1) e AS Police de Niamey (mli-1, ben-1). O ogol erra o ano em 2016/17 e 2022/23. Artilheiros: nenhum (2023/24 a 2025/26: as fontes divergem nos gols ou só a Wikipédia; 2013/14 sem 2ª fonte independente). Sem fonte ainda: jogos de 2001, 2005/06, 2006/07, 2009, 2010, 2010/11 (rodadas 21 a 26), 2012/13 e a fase final de 2004/05; vice de 2012/13.

## 10. Arquivos e comandos

Código em `coleta/nig-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Níger no ogol ("Campeonato do Níger", |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Níger para data/coleta/nig-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Níger, em inglês ("Super Ligue (Niger)", para onde |
| `clubes_nig.py` | Identidade dos clubes do Níger: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Níger: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Níger (nig-1): de 1966 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Níger, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Níger e grava o pacote em data/coleta/nig-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Níger: trechos das páginas da RSSSF (data/coleta/nig-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, que veio do chi-1; sem a ESPN, que não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/nig-1/wikipedia/en_<temporada>.txt: só de |

- Fontes baixadas: `data/coleta/nig-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/nig-1/pacote/`; relatório: `docs/coleta/nig-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nig-1/baixar_ogol.py
python coleta/nig-1/baixar_rsssf.py
python coleta/nig-1/baixar_wikipedia.py
python coleta/nig-1/importar.py
python coleta/nig-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py nig-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

