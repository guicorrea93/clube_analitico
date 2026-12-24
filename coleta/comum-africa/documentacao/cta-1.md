# Campeonato Centro-Africano (`cta-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/cta-1/pacote/`, do código `coleta/cta-1/` e do relatório `docs/coleta/cta-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 52, de 1968 a 2024/25; 32 sem jogos.
- **Jogos:** 1041 (985 com placar); **gols:** 2862; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 37; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 50 edições; **tabelas publicadas guardadas para conferência:** 116 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato da República Centro-Africana (Championnat National; a Ligue de Bangui desde 2009) de 1968 a 2024/25, como a lista de campeões da RSSSF: 52 edições, 49 com campeão e 1998, 2002 e 2019/20 sem campeão. Ficam de fora a era colonial (1958), os anos de campeão desconhecido (1969, 1970, 1972, 1987 e 2007), 2013 e 2014/15 (não disputados), o Championnat National de 2021 a 2024 (o campeão de Bangui contra os campeões regionais) e a Super Ligue 2025/26. Ano civil até 2012 (mais a 1993/94) e duas metades de 2013/14 em diante (menos a 2016).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato da República Centro-Africana (cta-1): de 1968 a 2024/25, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões): a liga da lista principal
da RSSSF (tablesc/cafrchamp.html, "since independence"; o Championnat National de D1 e a Ligue de Bangui a partir de
2009), de 1968 a 2024/25: 52 edições, 49 com campeão e 3 sem (1998, invalidado com duas rodadas por jogar; 2002, anulado
em outubro; 2019/20, abandonado pela Covid-19). Decisões do Guilherme:
- de 2020/21 a 2023/24 a cta-1 é a Ligue de Bangui (a lista principal); o Championnat National (o campeão de Bangui contra
  os campeões regionais, uma lista à parte da RSSSF, 2021 a 2024) fica de fora, só na observação;
- 1998 entra sem campeão, só com a observação (o [Bak 01] dá o ASDR Fatima); 2002 entra sem campeão, com o jogo que se
  conhece;
- 1969, 1970 e 1972 (em branco na RSSSF; a Wikipédia fr dá o Anges de Fatima, sem fonte) ficam de fora, como 1987 e 2007
  ("not known");
- a Super Ligue 2025/26 (nacional, desde abril de 2026) fica de fora até a RSSSF publicar a página (cafr2026);
- rótulos como as páginas: "1993/94" (a lista diz 1994), "2018/19" (a lista diz 2019) e "2015/16" (a seção da página;
  o título diz 2015); a 1993 (dez/1992 a set/1993) e a 1993/94 são edições diferentes, como a 2016 e a 2016/17;
- 2020/21: os dois grupos e o playoff Red Star x DFC8 entram como fases; o DFC8 é o campeão;
- 2003 (a fase final abandonada; a federação declarou o Tempête campeão como líder) e 2001 (parado por uma greve de
  árbitros; campeão o Olympique Réal): o campeão da lista, os grupos parciais de 2003 como 1ª fase e os 3 jogos da fase
  final;
- identidade pela RSSSF (clubes_cta.py); a era colonial (1958, a Tempête Mocaf de Ubangi-Shari) fica de fora.
Ficam de fora também 2013 (cancelada antes de começar), 2014/15 ("not held"), a 2026/27, as copas e a 2ª divisão.

Rótulos: ano civil de 1968 a 2012 (mais a 1993/94) e duas metades de 2013/14 em diante, menos a 2016 (ano civil, de abril
a novembro de 2016, entre a 2015/16 e a 2016/17).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (cafr81 ... cafr09, cafr2010 ... cafr2025; de 1968 a
1980, em 1983, de 1985 a 1992 e de 1995 a 1998 não há página com a liga: só o campeão da lista). trechos: [(página, linha
inicial, linha final)], por linha, porque as páginas de 2020/21 em diante põem o Championnat National antes da Ligue de
Bangui e todas repetem os títulos num índice no topo. O ogol ("Campeonato da Rep. Centro Africana") só tem jogos da liga
na edição "2004" (a fase final de 2003): 2ª fonte, casado em outras_fontes.
```

**Edições:** 52, de 1968 a 2024/25, como a lista de campeões da RSSSF (`cafrchamp.html`, "since independence"; a Ligue de Bangui desde 2009): 49 com campeão e 1998, 2002 e 2019/20 sem campeão. Rótulos como as páginas da RSSSF: ano civil de 1968 a 2012 (mais a 1993/94, que a lista chama de 1994) e duas metades de 2013/14 em diante (a 2018/19, que a lista chama de 2019), menos a 2016, de ano civil, entre a 2015/16 e a 2016/17. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1968 a 1980, em 1983, de 1985 a 1992 e de 1995 a 1998 só o campeão; 1981, 1982, 1984, 2000, 2004 e 2011 só o topo da tabela ou a ordem; 1993, 1993/94, 2021/22 e 2024/25 a temporada inteira (2 jogos sem resultado em 1993, a 1993/94 até a 21ª rodada); os outros anos parte dos jogos, e 2017/18 e 2023/24 só a tabela final); ogol (Campeonato da Rep. Centro Africana: só os 3 jogos da fase final de 2003); Wikipédia (a lista de campeões do artigo en, e a do fr para a 2024/25, 2ª fonte do campeão; as tabelas dos artigos fr de 2010 e 2015/16, que copiam a RSSSF).

**Clubes:** todos de Bangui; o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas da RSSSF e pela decisão do Guilherme; nomes genéricos levam a cidade. Regras em `coleta/cta-1/clubes_cta.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993/94); onde a página só traz o topo, a classificação fica só com ele; onde só traz tabelas do meio da temporada, só o campeão da lista. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 4.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (48): 1968, 1971, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988, 1989, 1990, 1991, 1992, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2011, 2012, 2013/14, 2015/16, 2016, 2016/17, 2017/18, 2018/19, 2019/20, 2020/21, 2022/23, 2023/24.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 242 | 31% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 92 | 91% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 310 | 87% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 397 | 98% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1968 a 1980: 1 clubes
- 1981 a 1982: 3 clubes
- 1983: 1 clubes
- 1984: 5 clubes
- 1985 a 1992: 1 clubes
- 1993: 12 clubes
- 1993/94: 13 clubes
- 1995 a 1997: 1 clubes
- 1998: 0 clubes
- 1999: 4 clubes
- 2000: 10 clubes
- 2001: 1 clubes
- 2002: 8 clubes
- 2003: 16 clubes
- 2004: 10 clubes
- 2005 a 2006: 12 clubes
- 2008 a 2009: 1 clubes
- 2010 a 2017/18: 12 clubes
- 2018/19: 1 clubes
- 2019/20: 12 clubes
- 2020/21: 20 clubes
- 2021/22 a 2023/24: 12 clubes
- 2024/25: 11 clubes

**Pontos por vitória:**

- 1968 a 1993/94: 2
- 1995 a 2024/25: 3

**Nome oficial:**

- 1968 a 2006: Championnat National
- 2008 a 2024/25: Ligue de Bangui

**Formato** (fases na ordem, do edicoes.csv):

- 1968 a 1980: sem jogos (só o campeão)
- 1981 a 1982: sem jogos (só a classificação incompleta)
- 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a classificação incompleta)
- 1985 a 1992: sem jogos (só o campeão)
- 1993 a 1993/94: pontos corridos
- 1995 a 1997: sem jogos (só o campeão)
- 1998: temporada não terminada
- 1999: jogos incompletos (só o playoff final)
- 2000: jogos incompletos (só um jogo)
- 2001: jogos incompletos (só seis jogos)
- 2002: temporada não terminada
- 2003: jogos incompletos (só parte dos jogos dos grupos e a fase final)
- 2004: sem jogos (só a classificação incompleta)
- 2005: sem jogos (só o campeão)
- 2006: jogos incompletos (só os resultados que a página traz)
- 2008: sem jogos (só o campeão)
- 2009: jogos incompletos (só um jogo, abandonado)
- 2010: jogos incompletos (só os resultados que a página traz)
- 2011: sem jogos (só a classificação incompleta)
- 2012 a 2016/17: jogos incompletos (só os resultados que a página traz)
- 2017/18: sem jogos (só a tabela final)
- 2018/19: jogos incompletos (só quatro jogos)
- 2019/20: temporada não terminada (jogos incompletos (só os resultados que a página traz))
- 2020/21: jogos incompletos (só os resultados que a página traz)
- 2021/22: pontos corridos
- 2022/23: sem jogos (só o campeão)
- 2023/24: sem jogos (só a tabela final)
- 2024/25: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2020/21: Primeira fase (liga); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 30 edições
- RSSSF: 19 edições
- calculada com os jogos que a página traz: 1 edições

**Observações das edições:**

- 1968: a RSSSF não tem página da temporada: só o campeão da lista
- 1971: a RSSSF não tem página da temporada: só o campeão da lista
- 1973: a RSSSF não tem página da temporada: só o campeão da lista
- 1974: a RSSSF não tem página da temporada: só o campeão da lista
- 1975: a RSSSF não tem página da temporada: só o campeão da lista
- 1976: a RSSSF não tem página da temporada: só o campeão da lista
- 1977: a RSSSF não tem página da temporada: só o campeão da lista
- 1978: a RSSSF não tem página da temporada: só o campeão da lista
- 1979: a RSSSF não tem página da temporada: só o campeão da lista
- 1980: a RSSSF não tem página da temporada: só o campeão da lista
- 1981: a página da RSSSF (cafr81) só traz os três primeiros ("Top Final Table"), sem números: o USCA "1 point behind"
- 1982: a página da RSSSF (cafr82) só traz os três primeiros ("Top Final Table"), sem números: o USCA e o Publique Sportive Mouara "1 point behind"
- 1983: a página da RSSSF (cafr83) só traz a final da copa: da liga, só o campeão da lista
- 1984: a página da RSSSF (cafr84) só traz os cinco primeiros com os pontos; o Tempête Mocaf e o Publique Sportive Mouara empatados com 31
- 1985: a RSSSF não tem página da temporada: só o campeão da lista
- 1986: a RSSSF não tem página da temporada: só o campeão da lista
- 1988: a RSSSF não tem página da temporada: só o campeão da lista
- 1989: a RSSSF não tem página da temporada: só o campeão da lista
- 1990: a RSSSF não tem página da temporada: só o campeão da lista
- 1991: a RSSSF não tem página da temporada: só o campeão da lista
- 1992: a RSSSF não tem página da temporada: só o campeão da lista
- 1993: temporada de dezembro de 1992 a setembro de 1993; dois jogos da última rodada (SCB x Pétroca e ASCOM x Anges de Fatima) não têm resultado na página e a tabela não os conta (21 jogos)
- 1993/94: a página da RSSSF (cafr94, "Ligue de Bangui", 13 clubes) termina na 21ª rodada ("no more data"), com vários jogos sem resultado a partir da 16ª; a última tabela da página (o Olympique Réal em 1º) não é a final; campeão o Tempête Mocaf pela lista da RSSSF (que diz 1994)
- 1995: a RSSSF não tem página da temporada: só o campeão da lista
- 1996: a RSSSF não tem página da temporada: só o campeão da lista
- 1997: a RSSSF não tem página da temporada: só o campeão da lista
- 1998: campeonato interrompido e invalidado com duas rodadas por jogar ("discontinued; invalidated with two rounds left to play"): sem campeão; segundo o [Bak 01], citado pela RSSSF, o ASDR Fatima foi campeão; a RSSSF não tem página da temporada: nenhum jogo nem classificação
- 1999: a página da RSSSF (cafr99) só traz o playoff de 4 clubes em Bangui (outubro), com 4 jogos e um sem resultado (Tempête x Anges de Fatima, 14/10): "Tempête won championship"
- 2000: a página da RSSSF (cafr00) só traz um jogo (22/10/2000, Olympique Réal 1-1 Anges de Fatima), os dois primeiros (Olympique Réal e Anges de Fatima) e os outros oito participantes, sem classificação
- 2001: a página da RSSSF (cafr01) só traz seis jogos; o campeonato foi interrompido em setembro por uma greve dos árbitros (depois da agressão de jogadores do FCDN ao árbitro), e a federação fez um "Tournoi Quadrangulaire" para indicar os clubes das copas africanas (fica de fora); "Olympic Real won championship"
- 2002: campeonato anulado pela federação em outubro, depois de um boicote do Tempête Mocaf contra uma sanção: sem campeão; a página da RSSSF (cafr02) só traz o jogo da 1ª rodada (24/05, o Anges de Fatima perdeu por W.O. para o ASOPT); 8 clubes
- 2003: dois grupos de 8 (fevereiro a outubro, todos os jogos em Bangui-M'poko) e uma fase final de 4: a página só traz a 8ª, a 11ª e a 14ª rodadas e um jogo adiado, as tabelas depois da 8ª rodada (só jogos e pontos) e o topo das tabelas finais; na fase final o SCAF desistiu e a federação a abandonou em 18/11, depois de três jogos, e declarou o Tempête Mocaf campeão como líder da 1ª fase (decisão do Guilherme: vale o campeão declarado)
- 2004: a página da RSSSF (cafr04) só traz a tabela final com os pontos, sem jogos (terminou em 26/09)
- 2005: a página da RSSSF (cafr05) só traz a 1ª rodada sem resultados; o Anges de Fatima é o campeão "assumed" pela vaga na Liga dos Campeões da CAF de 2006
- 2006: a página da RSSSF (cafr06) traz uns 40 jogos com placar e muitos só com o vencedor ("bt", "lt") ou o empate ("drw"); a classificação é a última tabela da página (depois da 21ª rodada, só os pontos)
- 2008: a página da RSSSF (cafr08) só traz jogos sem resultado e o campeão; em 3 de junho o Olympique Réal e o ASCOM foram excluídos por se recusarem a jogar
- 2009: a página da RSSSF (cafr09) só traz um jogo abandonado (Tempête Mocaf x Anges de Fatima, 23/08) e o campeão: "Champions: DFC8 (other sources: Tempête Mocaf)"; a Wikipédia (en e fr) e o ogol também dão o DFC8
- 2010: a página da RSSSF traz a tabela final e só uns 15 jogos; o Espérance (10º) foi rebaixado no lugar do Castel Foot (11º): "it is unclear why Espérance were relegated instead of Castel Foot; presumably one or more matches were later awarded"
- 2011: a página da RSSSF (cafr2011) só traz a tabela depois da 2ª rodada e o "Top Final Table": o DFC8 campeão (22 jogos, 57 pontos) e o Anges de Fatima em 8º
- 2012: a página da RSSSF (cafr2012) só traz uns poucos jogos, a classificação depois da 7ª rodada (incompleta) e o topo depois da 19ª, da 20ª e da 21ª (o DFC8 em 1º); "Champions: Olympique Réal"
- 2013/14: a temporada de 2013 foi cancelada antes de começar pela crise militar; a 2013/14 começou em 01/11/2013, parou depois da 4ª rodada e voltou em 18/04/2014; a página traz uns 94 jogos e a tabela final só com os jogos e os pontos (o Tempête Mocaf e o DFC8 com 48; o Olympique Réal perdeu 3 pontos pela violência da torcida)
- 2015/16: de abril de 2015 a janeiro de 2016, 33 rodadas (a página se chama "2015" e a seção "Première Division 2015/16"); a página traz uns 31 jogos e a "Reported Final Table", que não fecha ("5 more losses than wins; goals do not add up"): é a classificação, como publicada
- 2016: de abril a novembro de 2016 (ano civil, entre a 2015/16 e a 2016/17); a página traz uns 78 jogos e só o topo da tabela final: o Olympique Réal campeão (22 jogos, 42 pontos) e o Tempête Mocaf (21, 37)
- 2016/17: de dezembro de 2016 a outubro de 2017, 33 rodadas; a página traz uns 28 jogos e só os três primeiros da tabela final (Olympique Réal, Anges de Fatima e Tempête Mocaf), sem números
- 2017/18: a página da RSSSF (cafr2018) só traz a "Reported Final Table", sem jogos; os números não fecham ("3 more wins than losses; odd number of draws; total goal difference +1"): é a classificação, como publicada
- 2018/19: a página da RSSSF (cafr2019, "Ligue de Football de Bangui 2018/19") só traz quatro jogos de maio de 2019 e o campeão; o começo foi adiado para fevereiro de 2019 (a lista da RSSSF diz 2019)
- 2019/20: temporada suspensa pela Covid-19 em março de 2020 e abandonada em 30/05, sem campeão ("no champions declared (season 2019/20 annulled)"); a classificação é a "Reported Table (Mar 7)" da página (16 jogos, a última completa); depois dela, a página só traz uns poucos jogos até 16/03 e o topo da tabela de 16/03; dois jogos da 17ª rodada sem o nome do adversário ("DFC6 bt N.N.", "Anges de Fatima bt N.N.") ficam de fora
- 2020/21: a Ligue de Bangui em dois grupos de 10 (outubro de 2020 a abril de 2021; as tabelas oficiais da página) e o playoff do título entre os vencedores (Red Star 1-1 e 0-0 DFC8, e o desempate DFC8 1-0, 23/05); o DFC8 é o campeão (decisão do Guilherme); faltam vários jogos das últimas rodadas. O Championnat National de 2021 (o DFC8 contra os campeões regionais, em Berbérati) fica de fora (decisão do Guilherme)
- 2021/22: quatro jogos da última rodada e um da 19ª não têm resultado na página e a tabela não os conta. O Championnat National de 2022 (o Olympique Réal contra os campeões regionais) fica de fora (decisão do Guilherme)
- 2022/23: a página da RSSSF (cafr2023) só traz a tabela do meio da temporada ("Reported Halfway Table", 11 jogos) e o campeão: "Champions: Red Star / Relegated: Castel Foot, Sica Sport". O Championnat National de 2023 (o Red Star campeão) fica de fora (decisão do Guilherme)
- 2023/24: a página da RSSSF (cafr2024) só traz a tabela final da federação ("Reported Final Table (by the FCF)"), sem jogos; os gols não fecham ("total goal difference +19"; os gols sofridos do ASOPT "certainly incorrect"): é a classificação, como publicada. O Championnat National de 2024 (o Tempête Mocaf campeão, em Bambari) fica de fora (decisão do Guilherme)
- 2024/25: 11 clubes (o AS CNSS saiu ou foi excluído antes de jogar: "withdrew or excluded"). Em 2025 não houve Championnat National (no lugar dele, a Coupe de l'Unité Nationale, uma copa, fica de fora); a Super Ligue nacional de 2025/26 (desde abril de 2026) fica para quando a RSSSF publicar a página (decisão do Guilherme)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Olympique Réal de Bangui: 13
- AS Tempête Mocaf: 13
- Anges de Fatima: 5
- Stade Centrafricain: 5
- DFC8: 5
- TP USCA: 2
- Sporting Club de Bangui: 2
- FC FDS (Bangui): 2
- US Cattin: 1
- Red Star de Bangui: 1
- Sem campeão: 1998, 2002, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1968 | US Cattin | — |
| 1971 | Olympique Réal de Bangui | — |
| 1973 | Olympique Réal de Bangui | — |
| 1974 | Anges de Fatima | — |
| 1975 | Olympique Réal de Bangui | — |
| 1976 | AS Tempête Mocaf | — |
| 1977 | Stade Centrafricain | — |
| 1978 | Anges de Fatima | — |
| 1979 | Olympique Réal de Bangui | — |
| 1980 | TP USCA | — |
| 1981 | Sporting Club de Bangui | TP USCA |
| 1982 | Olympique Réal de Bangui | TP USCA |
| 1983 | Anges de Fatima | — |
| 1984 | AS Tempête Mocaf | Sporting Club de Bangui |
| 1985 | Stade Centrafricain | — |
| 1986 | Sporting Club de Bangui | — |
| 1988 | Anges de Fatima | — |
| 1989 | Stade Centrafricain | — |
| 1990 | AS Tempête Mocaf | — |
| 1991 | FC FDS (Bangui) | — |
| 1992 | TP USCA | — |
| 1993 | AS Tempête Mocaf | Anges de Fatima |
| 1993/94 | AS Tempête Mocaf | — |
| 1995 | FC FDS (Bangui) | — |
| 1996 | AS Tempête Mocaf | — |
| 1997 | AS Tempête Mocaf | — |
| 1998 | — | — |
| 1999 | AS Tempête Mocaf | Anges de Fatima |
| 2000 | Olympique Réal de Bangui | Anges de Fatima |
| 2001 | Olympique Réal de Bangui | — |
| 2002 | — | — |
| 2003 | AS Tempête Mocaf | — |
| 2004 | Olympique Réal de Bangui | TP USCA |
| 2005 | Anges de Fatima | — |
| 2006 | DFC8 | AS Tempête Mocaf |
| 2008 | Stade Centrafricain | — |
| 2009 | DFC8 | — |
| 2010 | Olympique Réal de Bangui | Stade Centrafricain |
| 2011 | DFC8 | — |
| 2012 | Olympique Réal de Bangui | — |
| 2013/14 | AS Tempête Mocaf | DFC8 |
| 2015/16 | DFC8 | AS Tempête Mocaf |
| 2016 | Olympique Réal de Bangui | AS Tempête Mocaf |
| 2016/17 | Olympique Réal de Bangui | Anges de Fatima |
| 2017/18 | Stade Centrafricain | Anges de Fatima |
| 2018/19 | AS Tempête Mocaf | — |
| 2019/20 | — | — |
| 2020/21 | DFC8 | Red Star de Bangui |
| 2021/22 | Olympique Réal de Bangui | Red Star de Bangui |
| 2022/23 | Red Star de Bangui | — |
| 2023/24 | AS Tempête Mocaf | Red Star de Bangui |
| 2024/25 | AS Tempête Mocaf | FC FDS (Bangui) |

**Rebaixados marcados na classificação:** 20 em 7 edições (só onde a tabela publicada marca a queda); quem mais caiu: Espérance du 5e Arrondissement (2), Sica Sport (2), Réal Comboni (2), RC3 (2), Asset de Gobongo (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2015/16: Sporting Club de Bangui +1
- 2017/18: Anges de Fatima -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cta-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **2002 · cafr02:24:** [wo_v] o Anges de Fatima perdeu por W.O. ("Anges forfeited the match"): vitória do ASOPT
- **2003 · cafr03:69:** [anulado] o W.O. contra o ASCOM (o time sofreu um acidente de carro a 500 metros do estádio) foi substituído pelo jogo remarcado de 12/10 ("Moved match", 3-0)
- **2003 · cafr03:31:** [grupo = B] a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- **2003 · cafr03:32:** [grupo = A] a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- **2003 · cafr03:33:** [grupo = B] a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- **2003 · cafr03:34:** [grupo = A] a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- **2003 · cafr03:35:** [grupo = A] a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- **2013/14 · cafr2013:201:** [anulado] jogo mandado repetir ("to replay"); a repetição não tem resultado na página

### Tabelas da página que não são da edição (`TABELAS_FORA`, 15)

- **2006 · cafr06:181:** tabela do meio da temporada ("based on known and inferred results", de 7 a 10 jogos)
- **2013/14 · cafr2013:96:** tabela do meio da temporada (depois da 4ª rodada)
- **2013/14 · cafr2013:138:** tabela do meio da temporada (depois da 6ª rodada, "w/o some goals")
- **2015/16 · cafr2015:38:** a "Reported Final Table" do topo da página, partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- **2015/16 · cafr2015:41:** a "Reported Final Table" do topo da página, partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- **2015/16 · cafr2015:86:** tabela do meio da temporada (2 de maio, "based on known results")
- **2015/16 · cafr2015:196:** a "Reported Final Table", partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- **2015/16 · cafr2015:199:** a "Reported Final Table", partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- **2016 · cafr2016:145:** tabela do meio da temporada (depois da 11ª rodada)
- **2016/17 · cafr2017:68:** tabela do meio da temporada (depois da 3ª rodada, "based on known results")
- **2019/20 · cafr2020:85:** tabela do meio da temporada (7 de outubro, depois da 3ª rodada)
- **2019/20 · cafr2020:218:** o topo da tabela de 16/03 (só os quatro primeiros)
- **2019/20 · cafr2020:221:** o topo da tabela de 16/03 (só os quatro primeiros)
- **2020/21 · cafr2021:454:** tabela da RSSSF com os resultados que ela conhece ("based on available reported results"), não a da federação
- **2020/21 · cafr2021:467:** tabela da RSSSF com os resultados que ela conhece ("based on available reported results"), não a da federação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **1993/94:** A tabela da página depois da 13ª rodada ("Halfway Table") e a última (até a 21ª, com os jogos sem resultado fora) fecham com os jogos lidos. O título é do Tempête Mocaf pela lista da RSSSF (a página não diz como terminou).
- **2003:** ogol (edição "2004", 3 jogos da fase final): casa o Tempête Mocaf 5-0 DFC8, com outra data (11/09 no ogol, 11/11 na RSSSF; fica a da RSSSF); nos outros dois, o ogol põe o Réal Comboni no lugar do Olympique Réal (o Tempête 1-0 de 09/11, que a RSSSF só dá como vitória do Tempête, e o 0-0 com o DFC8 de 18/11): ficam a RSSSF e o Olympique Réal, que a página dá como classificado do grupo A.
- **2006:** A tabela do meio da temporada da página ("Table (based on known and inferred results)") fecha com os jogos lidos até ela em 8 das 12 linhas; as outras 4 (Sporting Club de Bangui, ASCOM, Asset de Gobongo e Stade Centrafricain) só diferem pelos dois jogos da 10ª rodada que a página põe antes dela, mas com data posterior ("[Oct 11?]"): a leitura dos jogos está certa (conferência à parte, fora do pacote).
- **2013/14:** A tabela do meio da temporada da página (depois da 4ª e da 6ª rodadas) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- **2016:** A tabela do meio da temporada da página (depois da 11ª rodada) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- **2016/17:** A tabela do meio da temporada da página (depois da 3ª rodada) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- **2019/20:** A tabela do meio da temporada da página (7 de outubro) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- **2020/21:** As tabelas da RSSSF com os resultados que ela conhece ("based on available reported results") fecham com os jogos lidos no grupo A; no grupo B, só diferem o FC FDS e o JS Boeing, pelo jogo FC FDS 1-3 JS Boeing (03/02): a tabela conta 3-1 para o FC FDS. Sem terceira fonte; fica o placar da linha do jogo.
- **2021/22:** A "Halfway Table" da página também fecha com os jogos das 11 primeiras rodadas.
- **2024/25:** A "Halfway Table" da página também fecha com os jogos das 11 primeiras rodadas.

### Identidade dos clubes

Regras em `coleta/cta-1/clubes_cta.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da República Centro-Africana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de
exibição.

- Todos os clubes da liga são de Bangui ("NB 1: all clubs are located in Bangui", na lista de campeões da RSSSF). Os
  homônimos do interior que jogam o Championnat National e as zonas (o Tempête Mocaf de Sibut e o de Bangassou, o SCAF de
  Bouar, o Olympique Réal de Bambari) ficam de fora com essas competições.
- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Olympique Réal de Bangui", "AS Tempête Mocaf",
  "DFC8"); os nomes genéricos levam a cidade ("Red Star de Bangui", "FC FDS (Bangui)", "CA Bangui" e "ASCOM Bangui":
  há um ASCOM no pacote do mar-1).
- Os que mudaram de nome são um só, pela RSSSF e pela decisão do Guilherme (24/12/2026, opção A):
  Olympique Réal de Bangui = Réal Olympique Castel ("Réal Olympique Castel apparently is now called Olympique Réal, aka
  Olympic", lista de campeões; a contagem dos 13 títulos já depende disso); Stade Centrafricain = SCAF Tocages ("Stade
  Centrafricain (aka SCAF Tocages)"); Sporting Club de Bangui = Publique Sportive Mouara = Sporting Moura ("Publique
  Sportive Mouara renamed later to Sporting Moura de Bangui, now called Sporting Club de Bangui", cafr94); FC FDS =
  FACA = Armée Centrafricaine FC = FCDS ("FACA = Forces Armées CA; aka FC de la Défense et Sécurité (FCDS)", cafr2020 e
  cafr2021; "Armée Centrafricaine FC [aka FC Force de Défense et de Sécurité]", cafr2013); Anges de Fatima = ASDR Fatima
  ("ASDR Fatima = AS Diables Rouges Fatima (A=Anges)"; os "Diables Rouges" de 1984); Espoir Club de Bégoua = ECB
  ("ECB = Espérance Club Bégoua", cafr2020; "Espoir Club de Bégoua" nas tabelas da mesma página).
- Separados: o Castel Foot e o Olympique Réal (os dois na tabela de 2004); o Espérance do 5e Arrondissement (EFC5) e o
  Espoir Club de Bégoua (ECB, as duas siglas na mesma tabela de 2019/20); o FC SOS de Gbangouma e o SOS Pius Njawe
  (sem nota que os ligue); o FCDN de 2001 ("Forces Centrafricaines de Défense Nationale") e o FC FDS (sem nota).
- A conferir: o "Abeilles du Stade Centrafricain" do playoff de 1999 entrou como o Stade Centrafricain (o nome diz "du
  Stade Centrafricain"; nenhuma nota).
- Nomes do ogol: "AS Tempête Mocaf", "DFC8", "Réal Comboni" (o ogol põe o Réal Comboni na fase final de 2003, onde a
  RSSSF tem o Olympique Réal: fica a RSSSF).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1958 (era colonial), 1969, 1970, 1972, 1987 e 2007 (campeão desconhecido), 2013 (cancelada antes de começar), 2014/15 ("not held"), o Championnat National de 2021 a 2024 e as zonas dele, a Coupe de l'Unité Nationale de 2025, a Super Ligue 2025/26, as copas e a 2ª divisão.
- **Edições sem jogos** (32): 1968, 1971, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988, 1989, 1990, 1991, 1992, 1995, 1996, 1997, 1998, 2004, 2005, 2008, 2011, 2017/18, 2022/23, 2023/24.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1968 a 1992 e 1995 a 1998 pela lista da RSSSF: só o campeão, ou o topo da tabela em 1981, 1982 e 1984. De 1999 a 2019/20, parte dos jogos (de 1 a 95 por temporada), com a classificação só do campeão (1993/94, 2001, 2003, 2009, 2012, 2018/19) ou do topo (2000, 2004, 2006, 2011, 2013/14, 2016, 2016/17). A temporada inteira só em 1993, 1993/94 (até a 21ª rodada), 2021/22 e 2024/25. Fonte que resolveria: o arquivo da Fédération Centrafricaine de Football (FCF) ou a imprensa de Bangui (Radio Ndeke Luka, Centrafrique Presse).
- Decisões do Guilherme (24/12, opção A em todas): de 2020/21 a 2023/24 a Ligue de Bangui, com o Championnat National fora; 1998 e 2002 sem campeão; 1969, 1970 e 1972 fora (a Wikipédia fr dá o Anges de Fatima, sem fonte); a Super Ligue 2025/26 espera a página da RSSSF (cafr2026); rótulos 1993/94, 2018/19 e 2015/16; 2020/21 com o playoff Red Star x DFC8; 2003 e 2001 com o campeão declarado; a era colonial (1958) fora.
- Tabelas que não fecham, publicadas como estão: 2015/16 (Olympique Réal "[10 losses?]", Sporting Club de Bangui "[15 points?]"), 2017/18 (Anges de Fatima "[-3?]") e 2023/24 (os gols). 2020/21: o FC FDS 1-3 JS Boeing, que a tabela de resultados conhecidos da RSSSF conta como 3-1, sem terceira fonte. 2019/20 abandonada pela Covid-19, sem campeão, com a tabela de 7 de março.
- Artilheiros: nenhum (a RSSSF dá os de 2015/16, 2016/17 e 2017/18, sem segunda fonte: COD1-009); autores dos gols e cartões, nenhum.
- Identidade a conferir: o "Abeilles du Stade Centrafricain" de 1999 entrou como o Stade Centrafricain; o FCDN de 2001 ficou separado do FC FDS (FACA); o SCB, que a copa de 2004 chama de "Sté C. Brasserie", entrou como o Sporting Club de Bangui; ECB = Espoir Club de Bégoua; o FC SOS de Gbangouma e o SOS Pius Njawe ficaram separados. O ogol só tem os 3 jogos da fase final de 2003, com o Réal Comboni no lugar do Olympique Réal e outra data no 5-0 do Tempête Mocaf.

## 10. Arquivos e comandos

Código em `coleta/cta-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário das edições do campeonato da República Centro-Africana no ogol ("Campeonato da Rep. Centro |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato da República Centro-Africana para data/coleta/cta-1/rsssf/: a lista de |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da República Centro-Africana, em inglês ("Central African |
| `clubes_cta.py` | Identidade dos clubes da República Centro-Africana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de |
| `conferir.py` | Conferência de cada edição do campeonato da República Centro-Africana: nomes reconhecidos e soma dos jogos x tabelas |
| `edicoes.py` | Edições do campeonato da República Centro-Africana (cta-1): de 1968 a 2024/25, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato da República Centro-Africana, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato da República Centro-Africana e grava o pacote em data/coleta/cta-1/pacote/ e o relatório |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da República Centro-Africana: trechos das páginas da RSSSF |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/les-1/outras_fontes.py, sem a ESPN, que não tem a liga centro-africana). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia da liga da República Centro-Africana: a lista de campeões (2ª fonte do campeão) e as tabelas dos artigos de |

- Fontes baixadas: `data/coleta/cta-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-cta-1/`.
- Pacote: `data/coleta/cta-1/pacote/`; relatório: `docs/coleta/cta-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cta-1/baixar_ogol.py
python coleta/cta-1/baixar_rsssf.py
python coleta/cta-1/baixar_wikipedia.py
python coleta/cta-1/importar.py
python coleta/cta-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py cta-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

