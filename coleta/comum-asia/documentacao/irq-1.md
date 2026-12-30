# Campeonato Iraquiano (`irq-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/irq-1/pacote/`, do código `coleta/irq-1/` e do relatório `docs/coleta/irq-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1974/75 a 2025/26; 0 sem jogos.
- **Jogos:** 14254 (14254 com placar); **gols:** 32376; **gols com autor:** 6757 (21%); **cartões:** 0.
- **Clubes:** 80; **artilheiros:** 29 edições com artilheiro (34 linhas, com empates).
- **Classificação final:** 53 edições; **tabelas publicadas guardadas para conferência:** 1088 linhas.
- **No banco:** ainda não; **último commit do pacote:** 8f7115ac.
- **Observação da competição:** liga nacional desde 1974/75 (Iraqi National League, Iraqi Premier League e, desde 2023/24, Iraq Stars League); a liga de Bagdá (1948 a 1973) não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 53. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: a liga nacional, de 1974/75 a 2025/26, criada em 18/08/1974), em duas partes: a 1 com as temporadas de tabela única (e a de 2000/01, cuja liga é a fase final de 16 clubes), a 2 com as 11 em fases (`parte2.py`): 1988/89, 2003/04 a 2010/11, 2014/15 e 2015/16. Campeão: a lista da RSSSF (`iraqchamp.html`); vice: o 2º da tabela ou o finalista. Sem campeão (abandonadas): 1984/85, 2002/03, 2003/04, 2013/14, 2019/20 e "2020" (a temporada curta de janeiro a junho de 2020), com a tabela no momento do abandono. Títulos: Al-Zawraa 14, Al-Quwa Al-Jawiya 8, Al-Shorta 8, Al-Talaba 5, Erbil 4, Al-Rasheed 3, Al-Minaa 1, Salahaddin 1, Al-Jaish 1, Duhok 1, Naft Al-Wasat 1.

**Fontes:** RSSSF (`data/coleta/irq-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela, as rodadas e, em muitos anos, a tabela de confrontos, a matriz de resultados lida em `ler_rsssf._cruzada`, por coluna; autores dos gols em parte); ogol (competição "liga-iraquiana", jogos de 2018/19 em diante, `data/coleta/irq-1/ogol/` e `data/cache/ogol-irq-1/`); Wikipédia em inglês (artigos das temporadas, quase todos com a tabela e a matriz de resultados, e os artigos dos clubes, em `data/coleta/irq-1/wikipedia/`); transfermarkt (rodadas da "Iraq Stars League", IRQ1, de 2018/19 em diante, com os autores dos gols de 2023/24 em diante: `coleta/irq-1/baixar_tm_gols.py`, `data/coleta/irq-1/transfermarkt/` e `data/cache/tm-irq-1/`; pendência de fonte de 25/12/2026). A Wikipédia em árabe (`data/cache/wikiar-irq-1/`, as matrizes do arquivo de Ali Al-Sabti e do kooora) só confere. O kooora.com antigo não existe mais (o endereço leva ao site novo, sem o arquivo) e o site da federação não responde.

**Clubes:** 80, todos do Iraque. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "SC"/"FC". Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF (motivos no `coleta/irq-1/clubes_irq.py`): Al-Quwa Al-Jawiya = Al-Tayaran; Al-Talaba = Al-Jami'a; Amanat Baghdad = Al-Amana = Al-Baladiyat = o "Nadi Baghdad" da RSSSF; Al-Tijara = Al-Iktisad; Kirkuk = Wahid Huzairan; Al-Difaa Al-Jawi = Al-Estiqlal; Al-Etisalat = Al-Bareed; Pires = Dasinia; Masafi Al-Wasat = Al-Masafi; 1988/89: Al-Nasr = Al-Ramadi e Al-Hurriya = Al-Amarah (links da Wikipédia); separados: Al-Rasheed (1983-1990) ≠ Al-Karkh (ficou com a vaga), Al-Kahrabaa ≠ Al-Sina'at Al-Kahrabaiya, Naft Maysan ≠ Maysan, Babil ≠ Al-Hilla, Sirwan ≠ Sirwan Al-Jadid, Masafi Al-Janoob ≠ Masafi Al-Wasat. Homônimos com a cidade: Al-Shabab de Baghdad e Al-Ittihad de Basra (há os da Arábia Saudita), Ararat de Erbil (há o de Teerã).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora (menos o de resultado mantido, "result stood"). Jogos: a RSSSF quando tem todos (as rodadas, com a data, e a tabela de confrontos, sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo jogo; o mando e o placar invertidos corrigem o mando da lista; o resto da tabela de confrontos entra sem a data); em 1979/80 e 1989/90, a lista da RSSSF com os dois jogos do par numa linha (as duas datas; lida desde 25/12/2026); o ogol em 2025/26; a matriz da Wikipédia em 2011/12 (sem jogos na RSSSF nem no ogol), sem a data. Onde a lista da RSSSF não diz o mando (1974/75, 1975/76, 1981/82...) ou põe o mesmo clube em casa nos dois jogos do par (nas temporadas em fases), o mando pela matriz da Wikipédia. A data do ogol quando a da RSSSF põe um clube em dois jogos no dia. **D-228** (25/12/2026): o jogo sob um cabeçalho de vários dias da RSSSF ("Round 1 [Oct 3, 4]") fica sem data, com "data entre 3 e 4/10 (a página dá só o intervalo)" na observação: 396 jogos (1975/76 12, 1991/92 370, 2004/05 14). Correções com prova em `coleta/irq-1/explicacoes.py`. Classificação: nas de tabela única, a tabela final da RSSSF, com o campeão em cima e os excluídos no meio da temporada (1990/91) no fim; nas em fases, campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou os semifinalistas), depois cada fase, da última para a primeira, pela posição no grupo e pelos pontos, com os números das fases de grupos somados (sem o mata-mata). Pontos por vitória tirados da tabela (2 até 1993/94, menos 1984/85; 3 depois; 1994/95 com bônus; 1988/89, no grupo de Bagdá, 3, 2 e 1). Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2024/25 e 2025/26 pelo transfermarkt, iguais aos da Wikipédia); abaixo disso, quando o líder da soma é o 1º da lista de artilheiros da RSSSF, com os mesmos gols (2009/10 e 2010/11; desde 25/12/2026).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 44.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 1979/80, 1991/92, 1992/93, 1993/94, 2004/05.
- **Edições sem tabela para conferir** (4): 1977/78, 2001/02, 2002/03, 2011/12.
- **Edições com menos jogos que o esperado:** 1977/78 (90 de 91), 2001/02 (378 de 380), 2002/03 (269 de 270), 2011/12 (366 de 380).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 6 | 612 | 40% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1546 | 17% | 0% | 25% | 0% | 0% | 0% | 1% | 0.0 |
| 1990s | 10 | 4123 | 2% | 0% | 15% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2926 | 97% | 0% | 98% | 0% | 0% | 0% | 63% | 0.0 |
| 2010s | 10 | 2734 | 87% | 0% | 86% | 0% | 0% | 0% | 12% | 0.0 |
| 2020s | 7 | 2313 | 100% | 16% | 100% | 0% | 0% | 0% | 34% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1974/75: 10 clubes
- 1975/76: 13 clubes
- 1976/77: 12 clubes
- 1977/78: 14 clubes
- 1978/79: 13 clubes
- 1979/80 a 1982/83: 12 clubes
- 1983/84: 13 clubes
- 1984/85: 14 clubes
- 1985/86: 16 clubes
- 1986/87: 12 clubes
- 1987/88: 16 clubes
- 1988/89: 29 clubes
- 1989/90: 14 clubes
- 1990/91: 17 clubes
- 1991/92: 20 clubes
- 1992/93: 24 clubes
- 1993/94: 26 clubes
- 1994/95: 24 clubes
- 1995/96: 12 clubes
- 1996/97 a 1998/99: 16 clubes
- 1999/00: 26 clubes
- 2000/01: 16 clubes
- 2001/02 a 2002/03: 20 clubes
- 2003/04: 25 clubes
- 2004/05: 35 clubes
- 2005/06: 28 clubes
- 2006/07: 23 clubes
- 2007/08: 29 clubes
- 2008/09: 27 clubes
- 2009/10: 36 clubes
- 2010/11: 28 clubes
- 2011/12: 20 clubes
- 2012/13: 18 clubes
- 2013/14: 16 clubes
- 2014/15: 19 clubes
- 2015/16: 20 clubes
- 2016/17: 19 clubes
- 2017/18 a 2019/20: 20 clubes
- 2020: 15 clubes
- 2020/21 a 2025/26: 20 clubes

**Pontos por vitória:**

- 1974/75 a 1983/84: 2
- 1984/85: 3
- 1985/86 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1974/75 a 2022/23: Iraqi Premier League <ano>
- 2023/24 a 2025/26: Iraq Stars League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1974/75: pontos corridos, 10 clubes
- 1975/76: pontos corridos, 13 clubes
- 1976/77: pontos corridos, 12 clubes
- 1977/78: pontos corridos, 14 clubes (jogos incompletos)
- 1978/79: pontos corridos, 13 clubes
- 1979/80 a 1982/83: pontos corridos, 12 clubes
- 1983/84: pontos corridos, 13 clubes
- 1984/85: pontos corridos, 14 clubes (abandonada)
- 1985/86: pontos corridos, 16 clubes
- 1986/87: pontos corridos, 12 clubes
- 1987/88: pontos corridos, 16 clubes
- 1988/89: fase regional (4 grupos), fase final (2 grupos), semifinais, disputa do 3º lugar, final
- 1989/90: pontos corridos, 14 clubes
- 1990/91: pontos corridos, 17 clubes
- 1991/92: pontos corridos, 20 clubes
- 1992/93: pontos corridos, 24 clubes
- 1993/94: pontos corridos, 26 clubes
- 1994/95: pontos corridos, 24 clubes
- 1995/96: pontos corridos, 12 clubes
- 1996/97 a 1998/99: pontos corridos, 16 clubes
- 1999/00: pontos corridos, 26 clubes
- 2000/01: pontos corridos, 16 clubes
- 2001/02: pontos corridos, 20 clubes (jogos incompletos)
- 2002/03: pontos corridos, 20 clubes (abandonada) (jogos incompletos)
- 2003/04: primeira fase (4 grupos) (abandonada)
- 2004/05: primeira fase (4 grupos), segunda fase (4 grupos), semifinais, disputa do 3º lugar, final
- 2005/06: primeira fase (4 grupos), segunda fase (4 grupos), semifinais, final
- 2006/07: primeira fase (4 grupos), fase de elite (2 grupos), semifinais, disputa do 3º lugar, final
- 2007/08: primeira fase (3 grupos), fase de elite (3 grupos), repescagem das semifinais, desempate da repescagem, semifinais, disputa do 3º lugar, final
- 2008/09: primeira fase (2 grupos), disputa do 3º lugar, final
- 2009/10: primeira fase (2 grupos), fase de elite (3 grupos), semifinais, disputa do 3º lugar, final
- 2010/11: fase de grupos (2 grupos), disputa do 3º lugar, final
- 2011/12: pontos corridos, 20 clubes (jogos incompletos)
- 2012/13: pontos corridos, 18 clubes
- 2013/14: pontos corridos, 16 clubes (abandonada)
- 2014/15: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final
- 2015/16: primeira fase (2 grupos), fase final
- 2016/17: pontos corridos, 19 clubes
- 2017/18 a 2018/19: pontos corridos, 20 clubes
- 2019/20: pontos corridos, 20 clubes (abandonada)
- 2020: pontos corridos, 15 clubes (abandonada)
- 2020/21 a 2025/26: pontos corridos, 20 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1988/89: Fase regional (grupos, 4 grupos); Fase final (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 4 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 4 grupos); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2006/07: Primeira fase (grupos, 4 grupos); Fase de elite (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Primeira fase (grupos, 3 grupos); Fase de elite (grupos, 3 grupos); Repescagem das semifinais (liga); Desempate da repescagem (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009/10: Primeira fase (grupos, 2 grupos); Fase de elite (grupos, 3 grupos); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010/11: Fase de grupos (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014/15: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 53 edições

**Observações das edições:**

- 1974/75: primeira temporada da liga nacional de clubes (criada em 18/08/1974); a RSSSF não dá as datas dos jogos; 37 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1975/76: 42 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); 12 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação)
- 1977/78: a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim
- 1979/80: jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o primeiro clube em casa no 1º jogo); em 22 dos 66 pares, a matriz de resultados da Wikipédia (en e ar, do arquivo de Ali Al-Sabti) dá os dois resultados com o mando trocado; fica o mando da RSSSF, que o diz ("first team mentioned home in first match") e dá as datas; Al-Bahri 0-0 Al-Talaba pela RSSSF (a matriz dá 1-1; a tabela da RSSSF fecha com 0-0)
- 1980/81: 66 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1981/82: 52 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1982/83: 119 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1983/84: 156 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1984/85: 120 jogo(s) só na tabela de confrontos da RSSSF (sem a data); sem campeão: campeonato abandonado (RSSSF: "abandoned"; "no official champions were declared"); a classificação é a tabela no momento do abandono
- 1985/86: 46 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1986/87: 263 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1987/88: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1988/89: quatro grupos regionais (a RSSSF só tem os resultados do grupo de Bagdá; dos outros, os classificados e os participantes) e uma fase nacional em Bagdá (dois grupos de turno único, semifinais, 3º lugar e final); no grupo de Bagdá, empate ia para a prorrogação e os pênaltis, e a vitória por 2 gols ou mais valia 3 pontos, a por 1 gol ou na prorrogação 2 e a nos pênaltis 1 (a tabela da RSSSF separa as vitórias e os empates: aqui eles vêm somados e os pênaltis ficam no jogo); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 1989/90: jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o local na observação quando a RSSSF o dá); dois jogos sem a data ("date ?"); Samarra 0-1 Al-Shorta (25/01/1990) pela RSSSF, que fecha a tabela dela (a matriz da Wikipédia dá 1-2)
- 1990/91: no meio da temporada, os três clubes do Ministério da Defesa (Al-Tayaran, Al-Jaish e Al-Bahri) foram dissolvidos depois da Guerra do Golfo (o Al-Tayaran voltou como Al-Quwa Al-Jawiya) e o Erbil desistiu pelas revoltas de 1991 (os 4 jogos que faltavam do primeiro turno dados 0-3); a seleção sub-19 entrou no segundo turno; os excluídos ficam no fim da classificação (RSSSF: sem posição); 210 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1991/92: a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); 1 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha); 370 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação)
- 1992/93: três turnos (69 rodadas); depois da rodada 46, Al-Tijara, Al-Amana, Al-Shabab, Al-Salam e Al-Dawr Al-Ahli deram a vaga a Al-Umal, Nasiriya, Diyala, Karbala e Sulaymaniya, que ficaram com a campanha deles (RSSSF: "includes record"); os cinco que saíram não têm linha na classificação; 828 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1993/94: a seleção sub-19 do Iraque jogou no lugar do Babil numa parte da temporada (RSSSF: os jogos com "*"); a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só ("Babil/Iraq U-19"); os jogos separam os dois; 650 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1994/95: bônus de pontos por vitória por 3 gols ou mais de diferença (RSSSF: entre colchetes; fica como ajuste de pontos); a liga reduzida a 12 clubes: os 12 de baixo rebaixados, sem promovidos; 552 jogo(s) só na tabela de confrontos da RSSSF (sem a data); Al-Zawraa: +16 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Quwa Al-Jawiya: +12 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Najaf: +14 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Talaba: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Naft: +11 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Shorta: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Karkh: +6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Jaish: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Sinaa: +9 ponto(s) na tabela (RSSSF; punição ou bônus); Samarra: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Minaa: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Ramadi: +6 ponto(s) na tabela (RSSSF; punição ou bônus); Diyala: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Kut: +4 ponto(s) na tabela (RSSSF; punição ou bônus); Karbalaa: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Mosul: +2 ponto(s) na tabela (RSSSF; punição ou bônus); Babil: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Nasiriya: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Salahaddin: +1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Umal: +4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1995/96: 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1996/97: 191 jogo(s) só na tabela de confrontos da RSSSF (sem a data); 2 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha)
- 1997/98: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1998/99: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1999/00: 447 jogo(s) só na tabela de confrontos da RSSSF (sem a data); 13 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha)
- 2000/01: a liga é a fase final ("Final Stage", 16 clubes); a fase de classificação antes dela ("Qualifying Stage", aberta a todos os clubes do país, de setembro a dezembro de 2000) fica fora, como a repescagem; 15 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 2001/02: 42 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2002/03: a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim; 17 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); sem campeão: campeonato abandonado pela guerra de 2003 (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2003/04: só a primeira fase (4 grupos) foi jogada: o campeonato foi abandonado em maio de 2004 (RSSSF: "presumably none of the missing matches was played"); 1 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); classificação: cada fase, da última para a primeira, pela posição no grupo e pelos pontos
- 2004/05: primeira fase, grupo 2: os jogos dão ao Karbala 24-18 e ao Al-Sinaa 23-20 de gols, e a tabela da RSSSF, 24-19 e 23-19 (um gol sofrido que muda de clube; os dois jogos entre eles não explicam): ficam os jogos; primeira fase, grupo 2: a RSSSF dá a mesma data (03/03/2005) às rodadas 12 e 16, e o Al-Jaish e o Babil ficam com dois jogos no dia; sem outra fonte, fica assim; primeira fase, grupo 3: o Al-Ramadi aparece como mandante nos dois jogos contra Al-Karkh, Al-Naft e Al-Kahrabaa (jogos em campo neutro, em Bagdá: "[at Zawraa]", "[at Sinaa]"); o mando do 2º jogo, como nos outros pares com o mesmo clube em casa duas vezes, pela matriz de resultados da Wikipédia; Al-Kut x Al-Minaa (grupo 4, o Al-Kut em casa nos dois) fica como na RSSSF (a matriz não tem o par); 8 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata); 14 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação)
- 2005/06: a disputa do 3º lugar (Erbil x Al-Quwa Al-Jawiya) foi cancelada (o Al-Quwa Al-Jawiya foi desclassificado); classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2006/07: 2 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2007/08: o melhor 2º da fase de elite saiu de uma repescagem de três (Al-Quwa Al-Jawiya, Al-Najaf e Karbala), com um jogo de desempate (Al-Quwa Al-Jawiya 1-1 Al-Najaf, 8-7 nos pênaltis), jogado no mesmo dia, logo depois do jogo da 3ª rodada entre os dois (RSSSF: "extra time match round 3"); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2008/09: classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2009/10: a rodada de acesso de dezembro de 2009 (seis clubes por duas vagas) fica fora, como a repescagem; na primeira fase, clubes que saíram nas rodadas 12 e 13 voltaram depois (RSSSF); 8 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2010/11: grupo norte: a RSSSF põe o Erbil em casa nos dois jogos contra o Al-Jaish e não tem o returno Samarra x Zakho; grupo sul: o Al-Quwa Al-Jawiya em casa nos dois contra o Al-Zawraa e o Masafi nos dois contra o Naft Al-Basra; o mando e o Samarra 1-2 Zakho (sem a data) pela matriz de resultados da Wikipédia; grupo sul: Al-Diwaniya 3-0 Al-Hasanain (29/04/2011), como a tabela da RSSSF e a matriz da Wikipédia; a lista da RSSSF dá 3-2, com cinco autores (na observação do jogo); 3 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); Samarra 1-2 Zakho: o returno que falta na RSSSF, da matriz de resultados da Wikipédia (sem a data); com ele os 182 jogos do grupo fecham a tabela da RSSSF; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2011/12: jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2012/13: 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2013/14: sem campeão: campeonato abandonado (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2014/15: 1 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2015/16: o Duhok desistiu no meio da primeira fase (os dois últimos jogos dele anulados; RSSSF: sem posição); classificação: cada fase, da última para a primeira, entre os eliminados na mesma fase, pelos pontos dela (por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (no mesmo grupo, a ordem da tabela; quem saiu no meio da fase fica abaixo dos que a jogaram toda); os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2016/17: 6 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2017/18: Zakho: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: sem campeão: campeonato abandonado depois de cinco semanas (RSSSF: "league abandoned after five weeks"); a classificação é a tabela no momento do abandono
- 2020: sem campeão: campeonato curto de 2020, suspenso pela covid e abandonado em 3 de junho (RSSSF: "season suspended due to Covid-19 pandemic and abandoned on Jun 3"); a classificação é a tabela no momento do abandono
- 2020/21: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols do transfermarkt em 9 jogo(s) (só onde os gols somam o placar, lado a lado); Al-Qasim: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Qasim x Al-Minaa (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Minaa em casa nos dois jogos); Al-Najaf x Naft Al-Basra (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Naft Al-Basra em casa nos dois jogos); Karbalaa x Al-Zawraa (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Zawraa em casa nos dois jogos); Naft Maysan x Newroz (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Newroz em casa nos dois jogos); Al-Karkh x Al-Shorta (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Shorta em casa nos dois jogos); Erbil x Al-Kahrabaa (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Kahrabaa em casa nos dois jogos); Naft Maysan x Al-Talaba (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Talaba em casa nos dois jogos); Al-Karkh x Diyala (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Diyala em casa nos dois jogos); Al-Minaa x Al-Karma (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Karma em casa nos dois jogos); Naft Al-Basra x Al-Hudood (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Hudood em casa nos dois jogos); Duhok x Al-Naft (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Naft em casa nos dois jogos); Al-Kahrabaa x Al-Najaf (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Najaf em casa nos dois jogos); Zakho x Al-Qasim (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Qasim em casa nos dois jogos); 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); Al-Zawraa x Al-Minaa: data do ogol (2025-06-25; a RSSSF dá 2025-06-21); autores dos gols do transfermarkt em 331 jogo(s) (só onde os gols somam o placar, lado a lado)
- 2025/26: Newroz x Naft Maysan (2025-09-20): corrigido: mando do transfermarkt (Naft Missan 2-1 Newroz, rodada 2) e da matriz de resultados da Wikipédia (o Naft Maysan em casa, 2-1; o Newroz recebe o Naft Maysan em 31/03/2026, 2-0); o ogol dá Newroz 1-2 Naft Maysan; Al-Shorta x Al-Naft (2026-03-21): divergência: fica 1-1, o placar do ogol e do transfermarkt (com os dois gols); a matriz de resultados da Wikipédia dá 1-0, o placar do outro jogo do Al-Shorta em casa contra o Al-Naft (01/05/2026; o transfermarkt também põe o Al-Shorta em casa nos dois); com 1-1 a tabela da RSSSF fecha; Al-Naft 3-0 Al-Talaba (2025-09-25): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (só um pênalti perdido nos lances) e pela matriz da Wikipédia; Al-Mosul 0-3 Diyala (2025-10-05): o ogol marca "DA" (decisão administrativa) e não dá o placar; 0-3 dado pelo transfermarkt (os gols dele chegam a 2-2) e pela matriz da Wikipédia; Amanat Baghdad 3-0 Erbil (2026-01-31): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia; Al-Najaf 3-0 Al-Qasim (2026-02-05): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia; Amanat Baghdad 3-0 Zakho (2026-04-03): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-2) e pela matriz da Wikipédia; Al-Kahrabaa 1-3 Naft Maysan (2026-04-17): o ogol marca "DA" (decisão administrativa) e não dá o placar; 1-3 do transfermarkt (com os quatro gols, até o placar final) e da matriz da Wikipédia; Al-Kahrabaa 3-0 Al-Najaf (2026-05-02): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia; Al-Mosul 3-0 Al-Qasim (2026-06-01): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia; Al-Kahrabaa 0-3 Al-Karma (2026-06-02): o ogol marca "DA" (decisão administrativa) e não dá o placar; 0-3 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia; Diyala x Al-Minaa: placar da Wikipédia (o ogol dá 0-0); Al-Kahrabaa x Al-Qasim: placar da Wikipédia (o ogol dá 2-0); Al-Shorta x Diyala: placar da Wikipédia (o ogol dá 2-1); Al-Naft x Al-Qasim: placar da Wikipédia (o ogol dá 0-2); autores dos gols do transfermarkt em 333 jogo(s) (só onde os gols somam o placar, lado a lado)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Zawraa: 14
- Al-Quwa Al-Jawiya: 8
- Al-Shorta: 8
- Al-Talaba: 5
- Erbil: 4
- Al-Rasheed: 3
- Al-Minaa: 1
- Salahaddin: 1
- Al-Jaish: 1
- Duhok: 1
- Naft Al-Wasat: 1
- Sem campeão: 1984/85, 2002/03, 2003/04, 2013/14, 2019/20, 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1974/75 | Al-Quwa Al-Jawiya | Al-Naqil |
| 1975/76 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1976/77 | Al-Zawraa | Al-Talaba |
| 1977/78 | Al-Minaa | Al-Zawraa |
| 1978/79 | Al-Zawraa | Al-Shorta |
| 1979/80 | Al-Shorta | Al-Zawraa |
| 1980/81 | Al-Talaba | Al-Shorta |
| 1981/82 | Al-Talaba | Al-Quwa Al-Jawiya |
| 1982/83 | Salahaddin | Al-Talaba |
| 1983/84 | Al-Jaish | Al-Talaba |
| 1984/85 | — | — |
| 1985/86 | Al-Talaba | Al-Rasheed |
| 1986/87 | Al-Rasheed | Al-Jaish |
| 1987/88 | Al-Rasheed | Al-Jaish |
| 1988/89 | Al-Rasheed | Al-Talaba |
| 1989/90 | Al-Quwa Al-Jawiya | Al-Rasheed |
| 1990/91 | Al-Zawraa | Al-Talaba |
| 1991/92 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1992/93 | Al-Talaba | Al-Zawraa |
| 1993/94 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1994/95 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1995/96 | Al-Zawraa | Al-Najaf |
| 1996/97 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1997/98 | Al-Shorta | Al-Quwa Al-Jawiya |
| 1998/99 | Al-Zawraa | Al-Talaba |
| 1999/00 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2000/01 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2001/02 | Al-Talaba | Al-Quwa Al-Jawiya |
| 2002/03 | — | — |
| 2003/04 | — | — |
| 2004/05 | Al-Quwa Al-Jawiya | Al-Minaa |
| 2005/06 | Al-Zawraa | Al-Najaf |
| 2006/07 | Erbil | Al-Quwa Al-Jawiya |
| 2007/08 | Erbil | Al-Zawraa |
| 2008/09 | Erbil | Al-Najaf |
| 2009/10 | Duhok | Al-Talaba |
| 2010/11 | Al-Zawraa | Erbil |
| 2011/12 | Erbil | Duhok |
| 2012/13 | Al-Shorta | Erbil |
| 2013/14 | — | — |
| 2014/15 | Naft Al-Wasat | Al-Quwa Al-Jawiya |
| 2015/16 | Al-Zawraa | Naft Al-Wasat |
| 2016/17 | Al-Quwa Al-Jawiya | Al-Naft |
| 2017/18 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2018/19 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2019/20 | — | — |
| 2020 | — | — |
| 2020/21 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 2021/22 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2022/23 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2023/24 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2024/25 | Al-Shorta | Al-Zawraa |
| 2025/26 | Al-Quwa Al-Jawiya | Al-Shorta |

**Rebaixados marcados na classificação:** 124 em 36 edições (só onde a tabela publicada marca a queda); quem mais caiu: Amanat Baghdad (5), Al-Samawa (4), Al-Sulaikh (4), Kirkuk (4), Al-Kut (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1994/95: Al-Zawraa +16
- 1994/95: Al-Quwa Al-Jawiya +12
- 1994/95: Al-Najaf +14
- 1994/95: Al-Talaba +8
- 1994/95: Al-Naft +11
- 1994/95: Al-Shorta +8
- 1994/95: Al-Karkh +6
- 1994/95: Al-Jaish +8
- 1994/95: Al-Sinaa +9
- 1994/95: Samarra +5
- 1994/95: Al-Minaa +3
- 1994/95: Al-Ramadi +6
- 1994/95: Diyala +3
- 1994/95: Al-Kut +4
- 1994/95: Karbalaa +5
- 1994/95: Al-Mosul +2
- 1994/95: Babil +5
- 1994/95: Al-Nasiriya +3
- 1994/95: Salahaddin +1
- 1994/95: Al-Umal +4
- 2017/18: Zakho -3
- 2023/24: Al-Qasim -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/irq-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

- **2000/01 · 1:** «Quwa Jawiya     1-1 Shurta          [played later]» → «Quwa Jawiya     1-1 Difaa Jawi      [played later]»: rodada 6: o Al-Shorta aparece duas vezes (Ramadi 0-2 Shurta) e o Al-Difaa Al-Jawi, nenhuma; a tabela de confrontos da RSSSF dá Quwa Jawiya 1-1 Difaa Jawi e Quwa Jawiya 1-0 Shurta (rodada 3)
- **2004/05 · 1:** «Balad             awd Kahrabaa        [abandoned at 0-2 in 88' by security
[Mar 21]                               guards; awarded 0-3]» → «Balad             awd Kahrabaa        [abandoned at 0-2 in 88' by security guards; awarded 0-3]
[Mar 21]»: o fim da nota do jogo dado ("guards; awarded 0-3]") está na linha da data de baixo
- **2005/06 · 1:** «Samawa            0-0 Nafit» → «Samawa            0-0 Nafit al-Janob»: grupo 1 (sul): o "Nafit" é o Nafit al-Janob (o Al-Naft de Bagdá não está no grupo; é o único jogo do Samawa em casa contra ele que falta)
- **2010/11 · 1:** «Peshmerga         3-0 Bersiyr» → «Peshmerga         3-0 Al-Jaish»: "Bersiyr" não é clube da liga: é o único jogo do Peshmerga em casa que falta (contra o Al-Jaish, o único clube do grupo norte fora da rodada)
- **2010/11 · 2:** «Diwaniya 0-1 Karbaba» → «Diwaniya 0-1 Karbala»: erro de digitação ("Karbaba")
- **2010/11 · 3:** «Al-Najaf          2-1 Nafat Al-Janoub» → «Al-Najaf          2-1 Naft Maysan»: rodada 2: o Naft Al-Basra joga também em Hasanain; é o jogo do Naft Maysan em Najaf
- **2010/11 · 4:** «Al-Talaba         2-2 Naft Al-Janoub» → «Al-Talaba         2-2 Naft Maysan»: rodada 4: o Naft Al-Basra joga também em Najaf; é o jogo do Naft Maysan no Talaba
- **2010/11 · 5:** «Naft Al-Janoub    1-1 Al-Zawraa» → «Naft Maysan       1-1 Al-Zawraa»: rodada 5: o Naft Al-Basra joga também em Karbala; é o jogo do Naft Maysan contra o Zawraa
- **2010/11 · 9:** «Diwaniya          3-2 Al-Hassanin» → «Diwaniya          3-0 Al-Hassanin»: grupo sul, 29/04/2011: a RSSSF dá 3-2 com cinco autores, mas a tabela dela dá ao Al-Hasanain 7 gols pró e ao Al-Diwaniya 45 contra, o que só fecha com 3-0, e a matriz de resultados da Wikipédia também dá 3-0 (pendência de fonte de 25/12/2026)
- **2003/04 · 1:** «[Hussain Farhud, Saad Imshawi[» → «[Hussain Farhud, Saad Imshawi]»: grupo 4 (sul), rodada 1: o colchete dos autores de Karbala 2-0 Al-Nassriya fecha com "[" e engolia o jogo de baixo, Al-Minaa 1-0 Samawa (o 24º jogo do grupo; com ele os jogos fecham a tabela da RSSSF; a matriz das Wikipédias en e ar também tem o 1-0)
- **2010/11 · 8:** «Mosul             1-2 Duhok
Ahmed Manajid» → «Duhok             2-1 Mosul
Ahmed Manajid»: 13/02/2011: o Mosul recebe o Duhok duas vezes (1-2 em fevereiro e em junho) e o Duhok não o recebe; os autores de fevereiro vêm com os do Duhok primeiro ("Ahmed Manajid 45 pen, Nadim Karim 88; Rakan Abdul-Qadir 42"): o jogo é Duhok 2-1 Mosul
- **2010/11 · 7:** «Al-Hindiya        4-2 Al-Quwa Al-Jawiya» → «Al-Hindiya        2-4 Al-Quwa Al-Jawiya»: placar invertido: os autores são 2 do Hindiya e 4 do Quwa Jawiya ("Raad Mohammed 32, Haidar Malik 93; Razzaq Farhan 34, Ali Abdul-Jabar 68, Amjad Radhi 88, 91"), e 2-4 fecha a tabela da RSSSF dos dois

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 11)

- **1977/78:** a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim
- **1991/92:** a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista
- **1993/94:** a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só ("Babil/Iraq U-19"); os jogos separam os dois
- **2004/05:** primeira fase, grupo 2: os jogos dão ao Karbala 24-18 e ao Al-Sinaa 23-20 de gols, e a tabela da RSSSF, 24-19 e 23-19 (um gol sofrido que muda de clube; os dois jogos entre eles não explicam): ficam os jogos
- **2004/05/datas:** primeira fase, grupo 2: a RSSSF dá a mesma data (03/03/2005) às rodadas 12 e 16, e o Al-Jaish e o Babil ficam com dois jogos no dia; sem outra fonte, fica assim
- **2004/05/mando:** primeira fase, grupo 3: o Al-Ramadi aparece como mandante nos dois jogos contra Al-Karkh, Al-Naft e Al-Kahrabaa (jogos em campo neutro, em Bagdá: "[at Zawraa]", "[at Sinaa]"); o mando do 2º jogo, como nos outros pares com o mesmo clube em casa duas vezes, pela matriz de resultados da Wikipédia; Al-Kut x Al-Minaa (grupo 4, o Al-Kut em casa nos dois) fica como na RSSSF (a matriz não tem o par)
- **2010/11/mando:** grupo norte: a RSSSF põe o Erbil em casa nos dois jogos contra o Al-Jaish e não tem o returno Samarra x Zakho; grupo sul: o Al-Quwa Al-Jawiya em casa nos dois contra o Al-Zawraa e o Masafi nos dois contra o Naft Al-Basra; o mando e o Samarra 1-2 Zakho (sem a data) pela matriz de resultados da Wikipédia
- **2010/11:** grupo sul: Al-Diwaniya 3-0 Al-Hasanain (29/04/2011), como a tabela da RSSSF e a matriz da Wikipédia; a lista da RSSSF dá 3-2, com cinco autores (na observação do jogo)
- **1979/80:** em 22 dos 66 pares, a matriz de resultados da Wikipédia (en e ar, do arquivo de Ali Al-Sabti) dá os dois resultados com o mando trocado; fica o mando da RSSSF, que o diz ("first team mentioned home in first match") e dá as datas; Al-Bahri 0-0 Al-Talaba pela RSSSF (a matriz dá 1-1; a tabela da RSSSF fecha com 0-0)
- **1989/90:** Samarra 0-1 Al-Shorta (25/01/1990) pela RSSSF, que fecha a tabela dela (a matriz da Wikipédia dá 1-2)
- **2002/03:** a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 1)

- **2025/26 · Naft Maysan · Al-Shorta:** [gm = 0, gv = 3, campo = (2, 2)] placar dado 0-3 pelo transfermarkt e pela matriz de resultados da Wikipédia (o ogol dá 2-2, o placar de campo, e os gols do transfermarkt chegam a 2-2); com 0-3 a tabela da RSSSF fecha

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 2)

- **2025/26 · 2025-09-20 · Newroz · Naft Maysan:** [mandante = Naft Maysan, visitante = Newroz, gm = 2, gv = 1] mando do transfermarkt (Naft Missan 2-1 Newroz, rodada 2) e da matriz de resultados da Wikipédia (o Naft Maysan em casa, 2-1; o Newroz recebe o Naft Maysan em 31/03/2026, 2-0); o ogol dá Newroz 1-2 Naft Maysan
- **2025/26 · 2026-03-21 · Al-Shorta · Al-Naft:** [gm = 1, gv = 1] fica 1-1, o placar do ogol e do transfermarkt (com os dois gols); a matriz de resultados da Wikipédia dá 1-0, o placar do outro jogo do Al-Shorta em casa contra o Al-Naft (01/05/2026; o transfermarkt também põe o Al-Shorta em casa nos dois); com 1-1 a tabela da RSSSF fecha

### Identidade dos clubes

Regras em `coleta/irq-1/clubes_irq.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga iraquiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "SC"/"FC".
As grafias variam muito (Al-Zawraa, Zawraa, Al-Zawra'a, Al-Zawra´a; Al-Mina'a, Al-Minaa; Arbil, Erbil, Arbeel; Nafit,
Naft, Nafat), e a RSSSF põe a cidade entre parênteses de 2011/12 em diante: a chave tira o "Al-", os apóstrofos e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/irq-1/wikipedia/clubes/, consulta de 22/12/2026) e pelas notas da
lista de campeões da RSSSF (rsssf/iraqchamp.html, "Some notes on team names"):
- troca de nome, o mesmo clube: Al-Quwa Al-Jawiya = Al-Tayaran (1968-1991); Al-Talaba = Al-Jami'a (até 1978; "founded
  1969 as Jami'at Baghdad"); Al-Shorta = Quwat Al-Emen Al-Dakhili (1983/84); Amanat Baghdad = Al-Amana = Al-Baladiyat
  ("merged with Al-Baladiyat SC in 1977"; RSSSF: "Baladiyat renamed Amana in 1977"); Al-Tijara = Al-Iktisad ("founded in
  1974 as Al-Iktisad"); Amanat Baghdad = Nadi Baghdad Al-Riyadhi da RSSSF ("on 5 August 2009, Al-Amana SC was renamed
  to Baghdad SC; in 2014, Baghdad SC renamed to Amanat Baghdad SC"); Kirkuk = Wahid Huzairan ("founded as Wahid Huzairan in 1977; in 1991 the club changed its name to
  Kirkuk"); Naft Al-Basra = Naft Al-Junoob ("Nafit Al-Janob" da RSSSF); Al-Naft = Nafit Baghdad;
- separados: Al-Rasheed (1983-1990) ≠ Al-Karkh ("in 1990 the club was dissolved and all its properties as well as its
  place in the top division were transferred to Al-Karkh SC": vaga transferida, outro clube; a RSSSF também conta os 3
  títulos do Al-Rasheed à parte); Al-Kahrabaa (2001, Ministério da Eletricidade) ≠ Al-Sina'at Al-Kahrabaiya ≠ Al-Sinaa;
  Naft Maysan (2003) ≠ Maysan; Babil (1960) ≠ Al-Hilla (1953); Al-Muwasalat (a fusão de 1974/75 do Al-Minaa com o
  Al-Bareed, desfeita em 1975, com artigo próprio) ≠ Al-Minaa; Salahaddin (Tikrit, 1975) ≠ o Salah-Al-Deen do exército
  de 1973; Al-Difaa Al-Jawi ≠ Al-Quwa Al-Jawiya;
- parte 2 (temporadas em fases): Al-Difaa Al-Jawi = Al-Estiqlal ("in the last two seasons in the league the name of the
  club was changed, and it played in the league under the name Al-Estiqlal"); Al-Etisalat = Al-Bareed ("was called
  Al-Bareed before season 2009/10"; o Al-Bareed de 1974/75 entrou na fusão do Al-Muwasalat, que fica à parte); Pires =
  Dasinia (RSSSF 2004/05: "Pires changed name to Dasinia"); Masafi Al-Wasat = Al-Masafi = "Masafi Baghdad" da RSSSF
  ("also known as Al-Masafi Sports Club"); 1988/89, pelos links do artigo da temporada na Wikipédia: Al-Nasr = Al-Ramadi
  ("[[Ramadi FC|Al-Nasr]]") e Al-Hurriya = Al-Amarah ("[[Al-Amara SC|Al-Hurriya]]"); separados: Sirwan ≠ Sirwan Al-Jadid
  (RSSSF 2009/10: "new foundation of Sirwan"), Masafi Al-Janoob (Basra, 2005) ≠ Masafi Al-Wasat;
- 1993/94: a linha "Babil/Iraq U-19" da tabela de confrontos: os jogos marcados com "*" são da seleção sub-19 do Iraque
  (que ocupava a vaga) e os outros, do Babil (fontes.py).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga de Bagdá (1948 a 1973) e a liga dos institutos de 1973/74, a copa, a supercopa, o Umm Al-Maarik e os torneios, a 2ª divisão, as ligas do Curdistão, a repescagem, a fase de classificação de 2000/01 e a rodada de acesso de dezembro de 2009.
- **Edições sem jogos:** 0 ().
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Temporadas em fases (parte 2): 1988/89 sem os resultados de três dos quatro grupos regionais (só o de Bagdá; a Wikipédia en e a ar só listam os classificados e os rebaixados); 2003/04 abandonada na primeira fase; 2004/05, Al-Kut x Al-Minaa (grupo 4) com o Al-Kut em casa nos dois jogos, como na RSSSF (a matriz da Wikipédia não tem o par).
- Diferença de 1 gol entre os jogos e a tabela da RSSSF em 2004/05 (Karbala e Al-Sinaa, grupo 2) que nenhuma fonte resolve (a matriz da Wikipédia en de 2004/05 diverge da RSSSF em muitos jogos; a ar não tem matriz).
- Muitos jogos sem data: os que só a tabela de confrontos da RSSSF tem (1980/81 a 1999/00), os da matriz da Wikipédia em 2011/12, 1974/75 inteira (a RSSSF não dá as datas), 2 de 1989/90 ("date ?") e os 396 sob cabeçalho de vários dias (D-228: 1975/76 12, 1991/92 370, 2004/05 14). O kooora.com antigo saiu do ar (o endereço leva ao site novo) e o site da federação não responde.
- 1991/92: os jogos da lista da RSSSF não fecham a tabela dela (22 pontos de erro em 8 clubes; a própria RSSSF avisa que o mando nem sempre segue a ordem; a matriz da Wikipédia en e a ar, do mesmo arquivo, ficam mais longe); 1992/93: cinco clubes saíram depois da rodada 46 e os que entraram ficaram com a campanha deles (sem linha na classificação para os que saíram).
- Autores dos gols só nos jogos da RSSSF que os têm (até 2010/11, em parte) e nos do transfermarkt de 2023/24 em diante (2023/24 só 20 gols; 2024/25 847 de 866; 2025/26 868 de 904); de 2011/12 a 2022/23 quase nada (o transfermarkt tem as rodadas desde 2018/19, mas sem os gols até 2022/23); sem cartões e estádio.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/irq-1.md`):

- IRQ1-001 (alta) B rebaixados a mais — 2006/07; 2008/09: RSSSF 2006/07: "NB: eventually no teams were relegated"; RSSSF 2008/09: "NB: eventually no relegation took place" (a liga de 2009/10 subiu para 36 clubes) | SUGESTÃO: tirar a marca dos 8 e pôr nota "a tabela marcava reba
- IRQ1-002 (media) B rebaixados sem marca — 2020/21; 2024/25; 2025/26: RSSSF: 18º "Relegation Playoff" e "NB: Samara'a promoted, Al-Sina'at Al-Kahraba'iya relegated" (2021); "NB: Nadi Baghdad Al-Riyadhi promoted, Nafit Al-Janob relegated" (2025); "NB: Karbala promoted, Nadi Baghdad Al-Riyad
- IRQ1-003 (media) C placar (jogo dado no jogo errado) — 2024/25: RSSSF rodada 11 [Dec 10]: "Nafit Janob 0-0 Najaf"; só a rodada 33 [May 12] é "awd [awarded 0-3; originally 0-0, Nafit Janob fielded ineligible player]"; o ogol dá 0-0 nos dois. Com 0-0 na rodada 11 a tabela da RSSSF fech
- IRQ1-004 (media) C jogos que faltam e placares — 2025/26: transfermarkt (o calendário que a coleta já tem em data/coleta/irq-1/transfermarkt/gols_2025.json) tem os 9: Al-Naft 3-0 Al-Talaba (25/09/2025), Al-Mosul 0-3 Diyala (05/10), Amanat Baghdad 3-0 Erbil (31/01/2026), Al-Naja
- IRQ1-005 (media) C placares que a matriz fecha — 1991/92; 1996/97; 1999/00: Trocando só esses placares pelos da matriz da Wikipédia, a tabela da RSSSF fecha: 1999/00 26 de 26; 1996/97 16 de 16 (Al-Shorta 5-0 Samarra: 48 gols pró; Al-Mosul 1-0 Al-Sinaa); 1991/92 o par Al-Minaa/Al-Salam fecha com 
- IRQ1-006 (media) C placar lido errado (tabela de confrontos) — 1994/95: RSSSF, tabela de confrontos, linha do Al-Ramadi, última coluna: "11-0"; a Wikipédia dá 11-0; a tabela da RSSSF tem Al-Ramadi 75-44 e Kirkuk 30-142, que só fecham com 11-0 | SUGESTÃO: 11-0 (o leitor por coluna corta a cél
- IRQ1-007 (media) D datas (ano errado) — 2012/13; 2016/17: RSSSF 2012/13: rodada 23 "[May 14] ... [May 15] ... [Aug 11] Duhok 1-1 Sina'a" (agosto de 2013, depois de maio); as rodadas 31 a 34 são de agosto e setembro de 2013; 2016/17: as rodadas 36 a 38 são de agosto de 2017 | SU
- IRQ1-008 (media) C mando (pares com o mesmo placar) — 1974/75; 1975/76 (e 2001/02, 2002/03, 2012/13, 2016/17, 2024/25): A matriz de resultados da Wikipédia (a que a coleta usa para o mando nessas temporadas) dá um jogo em cada mando: ex. 1974/75 match_TAY_BBL=3–0 e match_BBL_TAY=0–3. O código pula o par porque "os dois jogos batem" com a 
- IRQ1-009 (baixa) B classificação (campanhas juntas) — 1992/93; 1993/94: RSSSF 1993/94: "25.Babil 50 9 10 31 44-85 28 [includes record Iraq U-19 (25 8 8 9 33-29 24)]" e "Iraq U-19 were replaced by Babil after the first half of the season"; 1992/93 "includes record" | SUGESTÃO: manter a linha 
- IRQ1-010 (baixa) B classificação (tabela que não fecha) — 1979/80: A tabela da Wikipédia dá 7-8-7 16-27 (os mesmos 22 pontos), como os jogos da lista da RSSSF; só a tabela da RSSSF dá 6-10-6 | SUGESTÃO: 7-8-7 com nota "a tabela da RSSSF dá 6-10-6; os jogos e a Wikipédia dão 7-8-7"; font
- IRQ1-011 (baixa) E artilheiros com duas fontes — 1975/76 a 2004/05 (24 temporadas): O 1º da lista "Topscorers" da RSSSF e o top_goalscorer do artigo da temporada na Wikipédia en (textos que a coleta já guardou) dão o mesmo jogador e os mesmos gols em 24 temporadas: 1975/76, 1976/77, 1977/78, 1978/79, 19
- IRQ1-012 (baixa) B ordem (D-263/D-268) — 2003/04 a 2010/11; 2014/15; 2015/16: ordem: D-263/D-268 (fase alcançada; pontos por jogo só entre grupos de tamanhos diferentes; desempate oficial; classificação da página quando houver) | SUGESTÃO: refazer com o bloco de regras comuns; campeão, vice e reba

## 10. Arquivos e comandos

Código em `coleta/irq-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga iraquiana no ogol ("liga-iraquiana", id 2569) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga iraquiana para data/coleta/irq-1/rsssf/: a lista de campeões (iraqchamp.html) e uma |
| `baixar_tm_gols.py` | Baixa as rodadas ("spieltag") da liga iraquiana no transfermarkt (IRQ1) e tira de cada jogo os autores dos gols, para |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/irq-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga iraquiana pela lista da RSSSF (data/coleta/irq-1/rsssf/iraqchamp.html, partes |
| `clubes_irq.py` | Identidade dos clubes da liga iraquiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga iraquiana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga iraquiana, já com o nome de exibição dos clubes (clubes_irq.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Iraquiano (irq-1) em data/coleta/irq-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga iraquiana (data/coleta/irq-1/rsssf/iraqNN.html até 2009 e iraqNNNN.html de 2010 em |
| `parte2.py` | Parte 2 do irq-1: as temporadas em fases (grupos regionais, fases seguintes e mata-mata), pela página da RSSSF. |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/irq-1.md) a partir do pacote e de data/coleta/irq-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/irq-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-irq-1/`.
- Pacote: `data/coleta/irq-1/pacote/`; relatório: `docs/coleta/irq-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/irq-1/baixar_ogol.py
python coleta/irq-1/baixar_rsssf.py
python coleta/irq-1/baixar_tm_gols.py
python coleta/irq-1/baixar_wikipedia.py
python coleta/irq-1/importar.py
python coleta/irq-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py irq-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

