# Campeonato Maldívio (`mdv-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mdv-1/pacote/`, do código `coleta/mdv-1/` e do relatório `docs/coleta/mdv-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 24, de 2000 a 2025/26; 0 sem jogos.
- **Jogos:** 1411 (1411 com placar); **gols:** 4872; **gols com autor:** 2131 (44%); **cartões:** 147.
- **Clubes:** 38; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 24 edições; **tabelas publicadas guardadas para conferência:** 264 linhas.
- **No banco:** ainda não; **último commit do pacote:** cceae99c.
- **Observação da competição:** liga nacional desde 2000: Dhivehi League (2000-2014; até 2008 a fase classificatória do playoff nacional, o National Championship / President's Cup) e Dhivehi Premier League (desde 2015); 2024 e 2025 sem campeonato; o National Championship (1946-2005) e a President's Cup não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
As fases de cada edição da liga das Maldivas e o trecho da página da RSSSF de cada uma.

A página da RSSSF de cada ano traz muita coisa além da liga (a Malé League, os torneios dos atóis, o playoff nacional,
as copas, as divisões de baixo). A liga é lida só no trecho de cada fase: do título "ini" até o título "fim" (regex no
começo da linha, sem contar as linhas de índice com "|"); "n" é a ocorrência do "ini" na página (2 quando o título
aparece antes no índice do começo da página, de 2010 em diante).

Tipos de fase:
- "liga": pontos corridos; a tabela final é a última do trecho;
- "acumulada": a segunda fase entre os primeiros da primeira, com os pontos e os números da primeira levados ("Points
  carried forward", "teams keep records of first stage"); a tabela da RSSSF soma as duas fases; os outros clubes ficam
  com a tabela da primeira fase.

Edições:
- tabela única: 2000 (os 22 jogos conhecidos), 2001 (turno único dos 6 da Dhivehi League), 2009, 2010, 2015 a 2018,
  2020/21, 2022, 2023 e 2025/26;
- primeira fase e segunda fase com os pontos levados: 2002 a 2008 (a "Segunda fase", a "Second Stage" dos 6 primeiros
  de 8, em turno único), 2011 a 2014 e 2019/20 (a "Fase do título", o "Championship Playoff" dos 6 primeiros, em turno
  único; os 2 últimos de 2011 a 2014 iam para a repescagem, que fica de fora). 2005 e 2006 também têm a "Second Stage"
  (na pesquisa de escopo só 2002 a 2004, 2007 e 2008 estavam listadas; o formato é o mesmo e o campeão da lista é o 1º
  da segunda fase, o Hurriyya SC em 2005).
- 2018: um só trecho (o turno de 10 clubes e o segundo turno dos 8 primeiros na mesma tabela da RSSSF, sem a tabela do
  primeiro turno à parte).
Fora do trecho: a Malé League, os torneios dos atóis, o "National Championship" / President's Cup (o playoff nacional,
de 2001 a 2014, que entra depois, com as copas), a repescagem ("Promotion/Relegation Playoff") e as copas.
```

**Edições:** 24. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga, de 2000 a 2025/26, as 24 edições da lista de campeões da RSSSF e da Wikipédia): a Dhivehi League (2000 a 2014) e a Dhivehi Premier League (2015 a 2025/26). 2024 e 2025 sem campeonato (a briga entre a FAM e os clubes). Campeão: a lista da RSSSF (`maledchamp.html`). De 2000 a 2008 a liga era a fase classificatória do playoff nacional (o "National Championship", depois President's Cup): decisão do Guilherme, o campeão da edição é o da liga, com o vencedor do playoff nacional na observação. Vice: o 2º da classificação. Títulos: New Radiant 6, Maziya 6, Club Valencia 5, VB Addu FC 3, Victory Sports Club 2, Hurriyya SC 1, TC Sports Club 1.

**Fontes:** RSSSF (`data/coleta/mdv-1/rsssf/`, pasta `tablesm/`: uma página por ano, com a liga e o resto do futebol do país; os autores dos gols de 2001 a 2004 e de 2007 a 2009); ogol (competição "liga-das-maldivas", jogos de 2017 em diante, `data/coleta/mdv-1/ogol/` e `data/cache/ogol-mdv-1/`); Wikipédia em inglês (o artigo da liga; as temporadas de 2007 em diante, com a tabela, a matriz por turno e, de 2015 a 2019/20, em 2023 e em 2025/26, as caixas de jogo, com os autores e os cartões; os artigos dos clubes, em `data/coleta/mdv-1/wikipedia/`).

**Clubes:** 38. Nome sem o patrocinador, por extenso quando o curto já existe (Victory Sports Club, Club Valencia, Club Eagles, Club Green Streets); os times de ilha da Minivan Championship com o código do atol (AA. Maalhos). Identidade pela regra D-29 a, pelos artigos dos clubes, pelas notas da RSSSF e pela tabela histórica do artigo da liga (motivos no `coleta/mdv-1/clubes_mdv.py`): VB Addu FC = VB Sports = IFC (Island FC) = New Lagoons (o Club Lagoons, campeão de 1989, é outro clube); Thoddoo FC = Kalhaidhoo ZJ ("renamed", a confirmar: outra ilha); Foakaidhoo FC = Foakaidhoo EJ/ZJ = Sh. Foakaidhoo; Maziya = Maaziya SRC; TC Sports Club = Trust and Care; Mahibadhoo ZJ (2004, 2006) ≠ Mahibadhoo SC (2014, 2015, refundado em 2010); United Victory ≠ Victory Sports Club; o New Radiant de 2025/26 é o mesmo de 1979.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (os W.O. do Victory Sports Club em 2019/20, os dos que desistiram em 2023, o Green Streets em 2025/26). Todos os jogos no Estádio Nacional, em Malé: o mandante é só a designação, e há pares com o mesmo mandante nos dois jogos (as matrizes da Wikipédia são por turno e a tabela de confrontos da RSSSF de 2025/26 põe o 2º jogo na casa trocada: a conferência com elas é pelo par de clubes). Correções com prova em `coleta/mdv-1/explicacoes.py`. Classificação: a tabela final da RSSSF; nas de duas fases, a da segunda (que soma as duas) e, depois, os outros pela da primeira. 3 pontos por vitória. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (1): 2000.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 10 | 401 | 100% | 0% | 84% | 0% | 0% | 0% | 69% | 0.0 |
| 2010s | 10 | 724 | 100% | 0% | 100% | 0% | 0% | 0% | 25% | 0.2 |
| 2020s | 4 | 286 | 97% | 25% | 100% | 0% | 0% | 0% | 50% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2000 a 2001: 6 clubes
- 2002 a 2008: 8 clubes
- 2009: 7 clubes
- 2010 a 2017: 8 clubes
- 2018: 10 clubes
- 2019/20: 9 clubes
- 2020/21 a 2023: 8 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 2000 a 2025/26: 3

**Nome oficial:**

- 2000 a 2014: Dhivehi League <ano>
- 2015 a 2025/26: Dhivehi Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2000: pontos corridos, 6 clubes (só os 22 jogos conhecidos)
- 2001: pontos corridos, 6 clubes, turno único
- 2002 a 2008: primeira fase em turno único (8 clubes) e segunda fase em turno único entre os 6 primeiros, com os pontos e os números da primeira
- 2009: pontos corridos, 7 clubes, três turnos
- 2010: pontos corridos, 8 clubes, três turnos
- 2011 a 2014: primeira fase em turno e returno (8 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira
- 2015: pontos corridos, 8 clubes, turno e returno
- 2016: pontos corridos, 8 clubes, três turnos
- 2017: pontos corridos, 8 clubes, turno e returno
- 2018: pontos corridos, 10 clubes (turno único de 10 clubes e, depois, os 8 primeiros em mais um turno, com os números do primeiro)
- 2019/20: primeira fase em turno e returno (9 clubes) e fase do título em turno único entre os 6 primeiros, com os pontos e os números da primeira
- 2020/21: pontos corridos, 8 clubes, turno e returno
- 2022: pontos corridos, 8 clubes, três turnos
- 2023: pontos corridos, 8 clubes, turno e returno
- 2025/26: pontos corridos, 10 clubes, turno e returno

**Fases e grupos de cada edição com mais de uma fase:**

- 2002: Primeira fase (liga); Segunda fase (liga)
- 2003: Primeira fase (liga); Segunda fase (liga)
- 2004: Primeira fase (liga); Segunda fase (liga)
- 2005: Primeira fase (liga); Segunda fase (liga)
- 2006: Primeira fase (liga); Segunda fase (liga)
- 2007: Primeira fase (liga); Segunda fase (liga)
- 2008: Primeira fase (liga); Segunda fase (liga)
- 2011: Primeira fase (liga); Fase do título (liga)
- 2012: Primeira fase (liga); Fase do título (liga)
- 2013: Primeira fase (liga); Fase do título (liga)
- 2014: Primeira fase (liga); Fase do título (liga)
- 2019/20: Primeira fase (liga); Fase do título (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 24 edições

**Observações das edições:**

- 2000: dados incompletos: a RSSSF só tem os 22 jogos conhecidos da "First Division" (de 06/08 a 12/11/2000; um 23º, Victory x Hurriyya de 18/08, sem o placar) e a tabela montada com eles ("Table (based on known results)"), com o Victory como campeão do "50th National Football Tournament" (a tabela fecha com os 22 jogos); a primeira edição da Dhivehi League na lista de campeões da RSSSF e da Wikipédia; campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club (o mesmo campeão da liga)
- 2001: a Dhivehi League em turno único entre os 4 primeiros da Malé League e os 2 finalistas do torneio dos atóis (Haspress Club e Veymandoo ZJ), como "playoff for national championship": os 2 primeiros foram à final nacional; o artilheiro da soma dos gols com autor (Fidadi Mohamed, Victory, 9; a lista "Leading Scorers (Dhivehi League)" da mesma página da RSSSF também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem fonte (D-75); 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo); campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 2-1 na final contra o Club Valencia
- 2002: o artilheiro da soma dos gols com autor (Segno Rafael, Victory, 23; a lista da mesma página da RSSSF também) fica de fora: a Wikipédia dá o Ali Shiham, sem o número e sem fonte (D-75); 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo); campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 4-2 na final contra o Club Valencia
- 2003: campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 2-1 na final contra o Club Valencia
- 2004: 5 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo); campeão nacional do ano (o playoff nacional, fora do pacote): New Radiant, 1-1 [aet, 6-5 pen] na final contra o Club Valencia
- 2005: a primeira fase com os 6 primeiros da Malé League e os 2 finalistas do torneio dos atóis; a segunda fase com os 6 primeiros, com os números da primeira ("teams keep records of first stage; winners are Dhivehi League Champion"); campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 1-0 na final contra o New Radiant
- 2006: campeão nacional do ano (o playoff nacional, fora do pacote): Victory Sports Club, 0-0 [aet, 3-1 pen] na final contra o Club Valencia
- 2007: o artilheiro da soma dos gols com autor (Fazeel, VB Addu FC, 11; 130 dos 133 gols com autor) fica de fora: nenhuma outra fonte dá o artilheiro (D-75); 4 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo); Club Valencia: +2 ponto(s) na tabela da RSSSF (punição ou bônus); campeão nacional do ano (o playoff nacional, fora do pacote): New Radiant, 3-1 na final contra o Victory Sports Club
- 2008: 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo); campeão nacional do ano (o playoff nacional, fora do pacote): Club Valencia, 3-2 [aet] na final contra o Victory Sports Club (o mesmo campeão da liga)
- 2009: a liga passou a valer como o campeonato nacional (RSSSF: "since 2009 apparently considered the national championship"); a Malé League deixou de ser a classificatória; 6 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2012: autores dos gols de 31 jogo(s) pelas caixas de jogo da Wikipédia (111 gols); 117 cartões pelas caixas de jogo da Wikipédia; 3 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2014: a tabela da Wikipédia dá ao Victory Sports Club 8-2-9 (26 pontos) na classificação final, com os mesmos 30-33 gols; a da RSSSF, 7-2-10 (23 pontos), que fecha com os jogos dela; ficam os da RSSSF (a ordem dos 6 do playoff do título é a mesma nas duas). As caixas de jogo da Wikipédia ("footballbox", lidas desde 30/12/2026) casam com 70 dos 71 jogos da RSSSF com o mesmo placar e dão ao Victory os mesmos resultados da RSSSF; a única diferença é o Mahibadhoo SC x Victory de 31/07 (1-3 na RSSSF, 2-3 na caixa), que não muda a campanha do Victory; sem artilheiro: a soma dos gols com autor das caixas da Wikipédia (248 dos 252) e a lista da Wikipédia ("Leading scorers by season, before 2015") dão o Assadhulla Abdulla (Maziya) com 22, mas as duas são da Wikipédia (D-75: falta uma segunda fonte); autores dos gols de 67 jogo(s) pelas caixas de jogo da Wikipédia (248 gols); 5 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2015: a primeira Dhivehi Premier League (a Dhivehi League com outro nome, no mesmo formato); sem o playoff do título ("this year no championship playoff between the top-6 is held"); rodadas 3 a 6: a data das caixas de jogo da Wikipédia (as datas da RSSSF das rodadas 3 a 6 estão uma ou duas rodadas atrasadas: a rodada 3 da RSSSF tem as datas da rodada 5 das caixas (21 a 24/06), e a rodada 6 fica de 12 a 16/07; as caixas de jogo da Wikipédia dão a data de cada jogo com o relatório do jogo (Sun Online e Maldives Soccer), de 18/05 a 01/07, na ordem das rodadas, e a rodada 7 das duas fontes começa em 17/10); autores dos gols de 35 jogo(s) pelas caixas de jogo da Wikipédia (111 gols); 10 cartões pelas caixas de jogo da Wikipédia; 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2016: a matriz da Wikipédia dá um New Radiant 1-2 TC Sports Club que a RSSSF não tem (os três jogos do par na RSSSF: TC 2-0 New Radiant e mais dois, que casam com a matriz); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia: fica a RSSSF
- 2017: entre os 4 primeiros da Malé League e os 4 semifinalistas da Minivan Championship (os times das ilhas de fora de Malé, com o código do atol: "GDH. Thinadhoo"); autores dos gols de 43 jogo(s) pelas caixas de jogo da Wikipédia (146 gols); 19 cartões pelas caixas de jogo da Wikipédia; 1 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2018: entre os 6 primeiros da Malé League e os 4 da Minivan Championship; depois do turno (9 rodadas), só os 8 primeiros seguiram ("only top-8 entered second stage"), e o B. Fehendhoo e o TH. Thimarafushi, sem posição na tabela da RSSSF, ficam nos dois últimos lugares, com os 9 jogos; a tabela da RSSSF soma as duas partes; o ogol só tem 34 dos 73 jogos (e dá o Maziya x B. Fehendhoo e o Club Eagles x Nilandhoo SC com o mando trocado); as caixas da Wikipédia dão outro placar em 4 jogos (Club Eagles 2-2 Maziya em 29/06, 3-2 na caixa; B. Fehendhoo 0-3 TC Sports Club em 04/07, 3-0 na caixa; Maziya 0-1 New Radiant em 09/07, 1-0 na caixa; TC Sports Club 3-4 Club Eagles em 30/11, 4-4 na caixa). O Soccerway (int.soccerway.com, os 73 jogos, lidos em 02/01/2027) dá os placares da RSSSF nos três primeiros (o 0-3 e o 0-1 com o mando trocado, o mesmo resultado): ficam os da RSSSF. O TC Sports Club x Club Eagles de 30/11 foi 4-4 (D-315: o relatório do raajje.mv de 01/12, raajje.mv/45571, ligado na caixa, "TC took the shield after tying 4-4 in the last match with Club Eagles", com "Maziya received second place with 38 points and Eagles received third with 36"; o Soccerway 4-4; a lista de vices da Wikipédia dá o Maziya): a RSSSF dá 3-4, e a tabela dela (TC Sports Club 13-0-3, 52-12, 39; Club Eagles 12-2-2, 62-12, 38, 2º) conta esse 3-4; a classificação fica com o 4-4 (TC Sports Club 13-1-2, 53-12, 40; Club Eagles 11-3-2, 62-13, 36, 3º; vice Maziya) e a tabela publicada, como a RSSSF dá; TC Sports Club x Club Eagles (2018-11-30): 4-4; D-315: 4-4 pelo relatório do raajje.mv de 01/12/2018 (raajje.mv/45571, "tying 4-4 in the last match with Club Eagles", gol a gol), pelo Soccerway e pela caixa de jogo da Wikipédia; RSSSF: 3-4
- 2019/20: o New Radiant, suspenso pela FAM (salários e multas atrasados), não jogou; o Victory Sports Club foi excluído depois de vários W.O. e os jogos que faltavam foram dados 2-0 aos adversários ("all remaining matches were awarded 0-2 losses against them"), e ele fica em último, sem posição na tabela da RSSSF; a primeira fase de junho a dezembro de 2019 (dois jogos adiados para janeiro de 2020) e o playoff do título de janeiro a março de 2020; o Soccerway (int.soccerway.com, lido em 02/01/2027; cópia em data/coleta/mdv-1/soccerway/) dá os 87 jogos: 81 iguais; o Green Streets x Victory dado (awarded) com 3-0 (a RSSSF 2-0), 3 dos jogos dados ao adversário do Victory com outra data e 2 com o mando trocado: fica a RSSSF
- 2020/21: o terceiro turno foi cancelado pela FAM em 30/05/2021 (a covid-19) e a tabela depois da 14ª rodada ficou como a final ("declaring the standings after round 14 final")
- 2023: o Club Valencia desistiu depois da 9ª rodada e o Club Green Streets depois da 10ª: os jogos que faltavam foram dados 2-0 aos adversários (os 8 sem data, "not played"); depois de 2023 a liga parou dois anos (2024 e 2025, a briga entre a FAM e os clubes); o ogol dá Club Eagles 0-0 Maziya (19/12) e a RSSSF 0-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF (o Sidibari, sidibari.com/?p=6948, confirma a vitória: "Maziya defeated Eagles on December 19, 2023, to secure the title on the final day of the season"; o Soccerway também dá Maziya 1-0 Club Eagles, lido em 02/01/2027); os 8 jogos dados dos que desistiram (Club Valencia e Club Green Streets) ficam sem data ("not played"); o artilheiro da soma dos gols com autor (Ahmed Rizuvan, Club Eagles, 22; as caixas da Wikipédia) fica de fora: a outra fonte que o dá é a própria Wikipédia (23 gols no artigo da temporada e no da liga; D-75); 9 jogos com o mando do ogol e do Soccerway (a RSSSF dá o outro clube como mandante; todos os jogos no Estádio Nacional de Malé); autores dos gols de 42 jogo(s) pelas caixas de jogo da Wikipédia (183 gols); 1 cartões pelas caixas de jogo da Wikipédia; 2 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)
- 2025/26: a primeira desde 2023, de 18/09/2025 a 06/02/2026; o New Radiant voltou no lugar do Super United Sports, que faliu (RSSSF: "New Radiant SC replaced Super United Sports, who went bankrupt"); a matriz da Wikipédia repete a tabela de confrontos da RSSSF, menos 4 casas com outro placar (Buru Sports Club x TC Sports Club 3-0, Club Green Streets x Club Eagles 2-3, Club Valencia x Club Eagles 0-3 e TC Sports Club x New Radiant 5-0), que nenhum jogo do par tem no ogol, nas caixas de jogo e na tabela de confrontos da RSSSF (que fecha a tabela dela): erros da matriz; artilheiro: o transfermarkt (lista de artilheiros da MLD1 2025/26, baixada em 02/01/2027: "Sergio Mendi", 1º com 12 gols) e a Wikipédia (a tabela "Top scorers" do artigo da temporada, 12) conferem o Sergio Mendigutxia (Maziya); a Wikipédia também dá 12 ao Mohamed Naim (Buru Sports Club, 12 na soma) e ao Ali Fasir (New Radiant, 10 na soma): fonte única, ficam de fora (D-75); Odi Sports Club x Victory Sports Club (2025-10-02) no ogol: corrigido (o ogol dá 3-1; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia (com os 5 autores) dão 3-2, e a tabela da RSSSF fecha com ele); Maziya x Club Green Streets (2025-12-11) no ogol: corrigido (o ogol dá o Maziya como mandante nos dois jogos do par (9-0 em 25/10 e 2-1 em 11/12); a tabela de confrontos da RSSSF (Green Streets 1-2 Maziya) e a caixa de jogo da Wikipédia de 11/12 dão o Green Streets como mandante deste jogo); New Radiant x Club Green Streets (2026-02-05) no ogol: corrigido (o ogol dá 3-0; o Green Streets não se apresentou na última rodada e perdeu por W.O., 2-0 (o artigo do clube na Wikipédia: "failed to fulfill their fixture against New Radiant, resulting in a 2-0 forfeit loss"; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 2-0, e a tabela da RSSSF fecha com ele)); Maziya x Odi Sports Club (2026-02-06) no ogol: corrigido (o ogol dá 2-0; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 1-0, e a tabela da RSSSF fecha com ele); jogos pelo ogol, com a data e a hora (a RSSSF só tem a tabela de confrontos, sem as datas), conferidos com a tabela de confrontos da RSSSF pelo par de clubes (todos os jogos no Estádio Nacional: o mandante é só a designação, e há pares com o mesmo mandante nos dois jogos); autores dos gols de 83 jogo(s) pelas caixas de jogo da Wikipédia (271 gols); 7 gol(s) com a grafia do autor juntada à outra do mesmo jogador no mesmo clube (letra trocada, espaço ou apóstrofo)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- New Radiant: 6
- Maziya: 6
- Club Valencia: 5
- VB Addu FC: 3
- Victory Sports Club: 2
- Hurriyya SC: 1
- TC Sports Club: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2000 | Victory Sports Club | Club Valencia |
| 2001 | Club Valencia | Victory Sports Club |
| 2002 | Club Valencia | Victory Sports Club |
| 2003 | Club Valencia | Victory Sports Club |
| 2004 | Club Valencia | New Radiant |
| 2005 | Hurriyya SC | New Radiant |
| 2006 | New Radiant | Victory Sports Club |
| 2007 | Victory Sports Club | New Radiant |
| 2008 | Club Valencia | VB Addu FC |
| 2009 | VB Addu FC | Victory Sports Club |
| 2010 | VB Addu FC | Victory Sports Club |
| 2011 | VB Addu FC | Victory Sports Club |
| 2012 | New Radiant | Victory Sports Club |
| 2013 | New Radiant | Maziya |
| 2014 | New Radiant | Maziya |
| 2015 | New Radiant | TC Sports Club |
| 2016 | Maziya | TC Sports Club |
| 2017 | New Radiant | TC Sports Club |
| 2018 | TC Sports Club | Maziya |
| 2019/20 | Maziya | Club Eagles |
| 2020/21 | Maziya | Club Valencia |
| 2022 | Maziya | Club Eagles |
| 2023 | Maziya | Club Eagles |
| 2025/26 | Maziya | Odi Sports Club |

**Rebaixados marcados na classificação:** 14 em 11 edições (só onde a tabela publicada marca a queda); quem mais caiu: Vyansa (2), Thoddoo FC (1), VB Addu FC (1), Club All Youth Linkage (1), Mahibadhoo SC (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2007: Club Valencia +2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mdv-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 6)

- **2014:** a tabela da Wikipédia dá ao Victory Sports Club 8-2-9 (26 pontos) na classificação final, com os mesmos 30-33 gols; a da RSSSF, 7-2-10 (23 pontos), que fecha com os jogos dela; ficam os da RSSSF (a ordem dos 6 do playoff do título é a mesma nas duas). As caixas de jogo da Wikipédia ("footballbox", lidas desde 30/12/2026) casam com 70 dos 71 jogos da RSSSF com o mesmo placar e dão ao Victory os mesmos resultados da RSSSF; a única diferença é o Mahibadhoo SC x Victory de 31/07 (1-3 na RSSSF, 2-3 na caixa), que não muda a campanha do Victory
- **2016:** a matriz da Wikipédia dá um New Radiant 1-2 TC Sports Club que a RSSSF não tem (os três jogos do par na RSSSF: TC 2-0 New Radiant e mais dois, que casam com a matriz); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia: fica a RSSSF
- **2018:** o ogol só tem 34 dos 73 jogos (e dá o Maziya x B. Fehendhoo e o Club Eagles x Nilandhoo SC com o mando trocado); as caixas da Wikipédia dão outro placar em 4 jogos (Club Eagles 2-2 Maziya em 29/06, 3-2 na caixa; B. Fehendhoo 0-3 TC Sports Club em 04/07, 3-0 na caixa; Maziya 0-1 New Radiant em 09/07, 1-0 na caixa; TC Sports Club 3-4 Club Eagles em 30/11, 4-4 na caixa). O Soccerway (int.soccerway.com, os 73 jogos, lidos em 02/01/2027) dá os placares da RSSSF nos três primeiros (o 0-3 e o 0-1 com o mando trocado, o mesmo resultado): ficam os da RSSSF. O TC Sports Club x Club Eagles de 30/11 foi 4-4 (D-315: o relatório do raajje.mv de 01/12, raajje.mv/45571, ligado na caixa, "TC took the shield after tying 4-4 in the last match with Club Eagles", com "Maziya received second place with 38 points and Eagles received third with 36"; o Soccerway 4-4; a lista de vices da Wikipédia dá o Maziya): a RSSSF dá 3-4, e a tabela dela (TC Sports Club 13-0-3, 52-12, 39; Club Eagles 12-2-2, 62-12, 38, 2º) conta esse 3-4; a classificação fica com o 4-4 (TC Sports Club 13-1-2, 53-12, 40; Club Eagles 11-3-2, 62-13, 36, 3º; vice Maziya) e a tabela publicada, como a RSSSF dá
- **2019/20/soccerway:** o Soccerway (int.soccerway.com, lido em 02/01/2027; cópia em data/coleta/mdv-1/soccerway/) dá os 87 jogos: 81 iguais; o Green Streets x Victory dado (awarded) com 3-0 (a RSSSF 2-0), 3 dos jogos dados ao adversário do Victory com outra data e 2 com o mando trocado: fica a RSSSF
- **2023:** o ogol dá Club Eagles 0-0 Maziya (19/12) e a RSSSF 0-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF (o Sidibari, sidibari.com/?p=6948, confirma a vitória: "Maziya defeated Eagles on December 19, 2023, to secure the title on the final day of the season"; o Soccerway também dá Maziya 1-0 Club Eagles, lido em 02/01/2027); os 8 jogos dados dos que desistiram (Club Valencia e Club Green Streets) ficam sem data ("not played")
- **2025/26:** a matriz da Wikipédia repete a tabela de confrontos da RSSSF, menos 4 casas com outro placar (Buru Sports Club x TC Sports Club 3-0, Club Green Streets x Club Eagles 2-3, Club Valencia x Club Eagles 0-3 e TC Sports Club x New Radiant 5-0), que nenhum jogo do par tem no ogol, nas caixas de jogo e na tabela de confrontos da RSSSF (que fecha a tabela dela): erros da matriz

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 4)

- **2025/26 · 2025-12-11 · Maziya · Club Green Streets:** [mandante = Club Green Streets, visitante = Maziya, gm = 1, gv = 2] o ogol dá o Maziya como mandante nos dois jogos do par (9-0 em 25/10 e 2-1 em 11/12); a tabela de confrontos da RSSSF (Green Streets 1-2 Maziya) e a caixa de jogo da Wikipédia de 11/12 dão o Green Streets como mandante deste jogo
- **2025/26 · 2026-02-05 · New Radiant · Club Green Streets:** [gm = 2, gv = 0, awd = True] o ogol dá 3-0; o Green Streets não se apresentou na última rodada e perdeu por W.O., 2-0 (o artigo do clube na Wikipédia: "failed to fulfill their fixture against New Radiant, resulting in a 2-0 forfeit loss"; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 2-0, e a tabela da RSSSF fecha com ele)
- **2025/26 · 2026-02-06 · Maziya · Odi Sports Club:** [gm = 1, gv = 0] o ogol dá 2-0; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia dão 1-0, e a tabela da RSSSF fecha com ele
- **2025/26 · 2025-10-02 · Odi Sports Club · Victory Sports Club:** [gm = 3, gv = 2] o ogol dá 3-1; a tabela de confrontos da RSSSF e a caixa de jogo da Wikipédia (com os 5 autores) dão 3-2, e a tabela da RSSSF fecha com ele

### Identidade dos clubes

Regras em `coleta/mdv-1/clubes_mdv.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga das Maldivas: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador, o último que ele usou na 1ª divisão, por extenso quando o nome
curto já existe em outro país ou no banco ("Victory" é do Haiti, "Valencia" da Espanha, "Eagles" de São Vicente):
Victory Sports Club, Club Valencia, Club Eagles, Club Green Streets ("Green Street" é de Granada). Os times de ilha da
Minivan Championship (2017 e 2018) ficam com o código do atol na frente, como a RSSSF dá ("AA. Maalhos").

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/mdv-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas
das páginas da RSSSF e pela tabela histórica do artigo da liga ("Historical cumulative standings", que soma as campanhas
de cada clube de 2001 a 2016; os números conferidos com os das tabelas da RSSSF):
- troca de nome, o mesmo clube:
  - VB Addu FC = VB Sports (Club) (2006-2011) = IFC / Island FC (2001-2006) = New Lagoons (2000): o artigo ("VB Addu FC
    ... is the former VB Sports Club. The club was earlier known as Orchid Sports Club, New Lagoons, and Island Football
    Club"; "Orchid was later bought by the owners of Club Lagoons, which later was undertaken by a group of businessmen
    from Addu Atoll and renamed to Island Football Club. The team was changed to VB Sports Club in 2006"; sede em Malé);
    a RSSSF ("IFC changed name to VB Sports in October 2006"); a tabela histórica ("VB Addu FC statistics included VB
    Sports and Island FC results"). A troca de dono (o clube comprado, e não a vaga) não muda o clube (parte 3 da regra).
    O Club Lagoons (1982-1996, campeão de 1989), que a RSSSF de 2001 diz ter sido sucedido pelo IFC, é outro clube (o
    artigo: "relegated in 1996 ... the team never competed again") e não joga no escopo;
  - Thoddoo FC = Kalhaidhoo ZJ (2008, 2009): a RSSSF de 2010 ("Kalhaidhoo ZJ were renamed Thoddoo FC"; a vaga do
    Kalhaidhoo, 4º da repescagem de 2009, "top-4 qualified for Dhivehi League 2010"), o artigo (o apelido "Kalhaidhoo
    ZJ") e a tabela histórica ("Thoddoo FC statistics included the results of Kalhaidhoo ZJ"). A confirmar: Kalhaidhoo
    fica no atol Laamu e Thoddoo no Alif Alif; se foi a vaga que passou para um clube de Thoddoo, são dois clubes;
  - Maziya = Maaziya SRC = Maziya SR (o Maziya Sports and Recreation Club, Malé, 1996);
  - Victory Sports Club = Victory SC (Malé, 1971); o United Victory (1973), nascido como time de base do Victory e
    independente, é outro clube (o artigo);
  - Club Eagles = Eagles (o artigo: "formerly known as Eagles Malé");
  - TC Sports Club = Trust and Care (o artigo); BG Sports Club = BG Sports; Da Grande SC = Da Grande Amigos New
    Generation; Odi Sports Club = Masodi (o artigo: o nome mudou em 2024, fora do escopo); Club All Youth Linkage = AYL;
  - Foakaidhoo FC = Foakaidhoo EJ (2005) = Foakaidhoo ZJ (2006, 2007) = Sh. Foakaidhoo (2018, 2019/20): o artigo
    ("Foakaidhoo played first division football during the mid-2000s, before getting relegated"; o link dos times de
    2018 e 2019/20) e a tabela histórica (Foakaidhoo ZJ com 21 jogos = 7 + 7 + 7);
  - Nilandhoo SC = F. Nilandhoo (o artigo);
  - Veymandoo ZJ = Zuvanunge Jamiyya (Veymandoo) (2001) = Veymandoo (2002): a tabela histórica (17 jogos = 5 + 12);
  - Thinadhoo ZC = Thinadhoo (2002) = Thinadhoo ZC (2008): a tabela histórica ("Thinadhoo FC statistics included the
    results of Thinadhoo ZC"; 14 jogos = 7 + 7);
  - Mahibadhoo ZJ = Mahibadhoo ZG (2004) = Mahibadhoo ZJ (2006): a tabela histórica (14 jogos = 7 + 7; a confirmar, o
    "ZG" pode ser outro clube da ilha);
  - Hurriyya SC = Hurriya (Huraa); Guraidhoo ZJ = Guaidhoo ZJ (2003, erro de digitação).
- outros clubes:
  - Mahibadhoo SC (2014, 2015) ≠ Mahibadhoo ZJ: o artigo ("officially established in 2010 but, in previous
    incarnations, the club's history dates back to early 2000s": refundação, parte 2 da regra) e a tabela histórica
    (Mahibadhoo SC com 33 jogos, à parte);
  - Hiriyaa (Hinnavaru, 2005) ≠ Haspress Club (Hinnavaru, 2001): a tabela histórica (à parte);
  - os times de ilha da Minivan Championship (AA. Maalhos, DH. Kudahuvadhoo, SH. Milandhoo e GDH. Thinadhoo em 2017;
    B. Fehendhoo e TH. Thimarafushi em 2018) são as seleções das ilhas (a Wikipédia liga o artigo da ilha), à parte dos
    clubes da ilha que jogaram antes, menos os que têm o artigo de clube (Foakaidhoo FC, Nilandhoo SC). GDH. Thinadhoo ≠
    Thinadhoo ZC, confirmado em 24/12/2026 pela RSSSF: em 2017, "Zone 7: GDH. Thinadhoo [aka Thinadhoo Sports]"
    (maled2017.html); em 2008, o Thinadhoo Sports e o Thinadhoo Zuvaanunge Club disputam a mesma zona 7 (maled08.html:
    "Thinadhoo TIMFES 5-2 Thinadhoo Sports"; "Thinadhoo Zuvaanunge Club qualified automatically"): dois clubes;
  - New Radiant de 2025/26: o mesmo New Radiant (1979), que voltou da suspensão de 2019 na vaga do Super United Sports,
    falido (a RSSSF: "New Radiant SC replaced Super United Sports, who went bankrupt"); a vaga não muda o clube.

País: todos MDV.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o National Championship (1946 a 2005) e a President's Cup (2006 em diante), que entram depois com as copas; a Malé League e os torneios dos atóis (as classificatórias da Dhivehi League de 2001 a 2008 e de 2017 e 2018); a repescagem ("Promotion/Relegation Playoff"); a 2ª divisão; a 2026/27 (em andamento).
- **Edições sem jogos:** 0.
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Autores dos gols só onde há fonte: RSSSF de 2001 a 2004 e de 2007 a 2009, e caixas da Wikipédia em 2012, 2014 (completados em 30/12), 2015 e 2017 em diante; as outras temporadas só pelos relatórios do maldivesoccer no Web Archive, uma página por jogo.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mdv-1.md`):

- MDV1-001 (alta) A vice e C placar — 2018: o relato do jogo no raajje.mv (01/12/2018, "TC Sports Club wins Dhivehi Premier League 2018"): "TC took the shield after tying 4-4 in the last match with Club Eagles", gol a gol, e "TC won ... an overall score of 40 ... 
- MDV1-002 (media) D artilheiros (D-75) — 2025/26: fonte nova: o transfermarkt (MLD1, torschuetzenliste 25/26) dá o "Sergio Mendi" (Mendigutxia, Maziya) 1º com 12 gols; com a lista da Wikipédia (12) são duas fontes que se conferem (a soma dos gols com autor, das caixas d
- MDV1-003 (baixa) C mando — 2023: os jogos são todos no Estádio Nacional de Malé (o mando é só de nome); são duas fontes contra a RSSSF nos 9; em 2018 o ogol troca placar e mando juntos e não serve para isso | SUGESTÃO: inverter o mando dos 9 de 2023 com

## 10. Arquivos e comandos

Código em `coleta/mdv-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol o calendário de cada edição da liga das Maldivas ("liga-das-maldivas", id 3340) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga das Maldivas para data/coleta/mdv-1/rsssf/: a lista de campeões (maledchamp.html) |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/mdv-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga das Maldivas pela lista da RSSSF (data/coleta/mdv-1/rsssf/maledchamp.html, seção |
| `clubes_mdv.py` | Identidade dos clubes da liga das Maldivas: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) |
| `edicoes.py` | As fases de cada edição da liga das Maldivas e o trecho da página da RSSSF de cada uma. |
| `explicacoes.py` | Correções e casos especiais da liga das Maldivas, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga das Maldivas, já com o nome de exibição dos clubes (clubes_mdv.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Maldívio (mdv-1) em data/coleta/mdv-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga das Maldivas (data/coleta/mdv-1/rsssf/, pasta tablesm/ da RSSSF; a temporada de cada |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mdv-1.md) a partir do pacote e de data/coleta/mdv-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/mdv-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-mdv-1/`.
- Pacote: `data/coleta/mdv-1/pacote/`; relatório: `docs/coleta/mdv-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mdv-1/baixar_ogol.py
python coleta/mdv-1/baixar_rsssf.py
python coleta/mdv-1/baixar_wikipedia.py
python coleta/mdv-1/importar.py
python coleta/mdv-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py mdv-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

