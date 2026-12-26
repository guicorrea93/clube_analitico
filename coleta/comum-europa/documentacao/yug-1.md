# Campeonato Iugoslavo (`yug-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/yug-1/pacote/` e do importador `coleta/yug-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/yug-1.md`.

## 1. O que temos

- **Edições:** 65, de 1923 a 1991/92.
- **Jogos:** 12170; **gols:** 34563; **gols com autor:** 20858 (60%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 95; **artilheiros:** 64 temporadas com artilheiro (74 linhas, com empates).
- **Classificação final:** 65 temporadas; **rodada a rodada:** 39 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1734 linhas, de 116 tabelas.
- **Observação da competição:** Campeonato da Iugoslávia de 1923 a 1991/92: o Campeonato Estatal do entreguerras (mata-mata e fases de grupos entre os campeões regionais, liga nacional em 1933 e de 1936/37 a 1938/39), o torneio das seleções de 1945, o grupo final sérvio de 1945/46 (título reconhecido pela federação sérvia em 2019) e a Prva savezna liga (1946/47 a 1991/92). Depois de 1992: o Campeonato Sérvio (srb-1, a sucessora) e as ligas da Croácia, da Eslovênia, da Bósnia e da Macedônia.

## 2. Fontes e regras

**Fontes:**

- RSSSF: a página de cada temporada (tabless/shs23.html, tablesj/joeg24.html a joeg87.html), jogo a jogo, com a rodada, a data e (1927 a 1979/80) os autores dos gols, e as tabelas (leitor `coleta/yug-1/rsssf_yug.py`: o formato de Terzić até 1979/80 e o de Bešir de 1980/81 a 1986/87); joeg90 a joeg92 (só as tabelas; 1991/92 com resultados parciais); a lista de campeões (joegchamp.html) e a de artilheiros (joegtops.html);
- Wikipédia (en): a tabela e a matriz de resultados de cada temporada (a liga desde 1946/47 e a fase final do entreguerras; base dos jogos de 1987/88 a 1991/92, sem datas, com os pênaltis de 1988/89 a 1991/92) e os links dos clubes (identidade).
- O ogol ("liga-jugoslava") só mostra o vencedor de cada edição, sem jogos; a ESPN e o football-data não têm a liga.

**Regras da importação:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Rebaixado = clube da liga que não está na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória e 1 por empate; de 1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1. Desempate: média de gols até 1963/64 e saldo desde 1964/65 (RSSSF). Temporadas com fases: a ordem pela fase alcançada (D-02), com os números da última fase e os eliminados antes pelos da fase em que caíram (D-74 A).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 115 tabelas fecham com os jogos e 22 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1923, 1924, 1925, 1926, 1928, 1933, 1936, 1945, 1987/88, 1988/89, 1990/91, 1991/92.
- Temporadas com alguma tabela divergente: 1928, 1930, 1933, 1936/37, 1938/39, 1939/40, 1954/55, 1955/56, 1958/59, 1971/72, 1975/76, 1981/82, 1987/88, 1988/89, 1990/91, 1991/92.
- Temporadas com número de jogos diferente do turno e returno completo: 1991/92 (295 de 287).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 96 | 100% | 0% | 52% | 0% | 0% | 0% | 0% | 43% | 0.0 |
| 1930s | 1138 | 100% | 0% | 70% | 0% | 0% | 0% | 0% | 48% | 0.0 |
| 1940s | 385 | 100% | 0% | 51% | 0% | 0% | 0% | 0% | 82% | 0.0 |
| 1950s | 1624 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 91% | 0.0 |
| 1960s | 2170 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 94% | 0.0 |
| 1970s | 3060 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 94% | 0.0 |
| 1980s | 3060 | 70% | 0% | 70% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 637 | 5% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1923: 6 clubes
- 1924 a 1926: 7 clubes
- 1927 a 1928: 9 clubes
- 1929: 10 clubes
- 1930: 9 clubes
- 1931: 21 clubes
- 1932: 25 clubes
- 1933: 12 clubes
- 1934/35: 23 clubes
- 1936: 14 clubes
- 1936/37: 11 clubes
- 1937/38: 10 clubes
- 1938/39: 12 clubes
- 1939/40: 21 clubes
- 1945: 8 clubes
- 1945/46: 6 clubes
- 1946/47: 14 clubes
- 1947/48 a 1950: 10 clubes
- 1951 a 1952/53: 12 clubes
- 1953/54 a 1957/58: 14 clubes
- 1958/59 a 1961/62: 12 clubes
- 1962/63 a 1963/64: 14 clubes
- 1964/65: 15 clubes
- 1965/66 a 1967/68: 16 clubes
- 1968/69 a 1989/90: 18 clubes
- 1990/91: 19 clubes
- 1991/92: 18 clubes

**Pontos por vitória:**

- 1923 a 1991/92: 2

**Nome oficial:**

- 1923 a 1939/40: Campeonato Estatal (Državno prvenstvo)
- 1945: Torneio Federal de 1945
- 1945/46: Campeonato da Sérvia de 1945/46 (grupo final)
- 1946/47 a 1991/92: Prva savezna liga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1923: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Qualificação (mata_mata, jogo_unico); Fase final (liga, pontos_corridos)
- 1928: Qualificação (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1929: Qualificação (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1930: Qualificação (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1931: Qualificação (mata_mata, ida_volta); Fase de grupos (grupos, pontos_corridos); Fase final (liga, pontos_corridos)
- 1932: Qualificação (mata_mata, ida_volta); Fase de grupos (grupos, pontos_corridos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1933: Qualificação (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1934/35: Fase de grupos (grupos, pontos_corridos); Qualificação adicional (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1936: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1936/37: Qualificação (mata_mata, ida_volta); Fase final (liga, pontos_corridos)
- 1939/40: Qualificação (mata_mata, ida_volta); Fase de grupos (grupos, pontos_corridos); Fase final (liga, pontos_corridos)
- 1945: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1952: Fase de grupos (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, média de gols (goal average): 34 temporadas
- pontos, saldo de gols: 29 temporadas
- jogo único; empate, novo jogo: 17 temporadas
- soma dos placares; empate, jogo de desempate: 16 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1934/35: grupos em 1934 (com uma pausa pela morte do rei Alexandre) e a fase final de 10 clubes em 1935 (RSSSF)
- 1936: mata-mata depois do torneio de 1935/36, abandonado em 15/12/1935 depois dos grupos (fora do escopo); Hajduk e Concordia desistiram nas oitavas para jogar o Opozicioni Kup e perderam por W.O. (RSSSF)
- 1945: torneio das seleções das seis repúblicas, da Vojvodina e do Exército; campeã a Sérvia (RSSSF, joegchamp.html, nota [1]); a RSSSF não o conta nos 62 títulos "tradicionais"
- 1945/46: só o grupo final sérvio, sem os clubes da Vojvodina; a decisão nacional nunca foi jogada. A federação sérvia reconheceu o título da Crvena zvezda em maio de 2019, e o recurso do Partizan foi rejeitado em fevereiro de 2020 (RSSSF, joegchamp.html, nota [2]); a RSSSF não o conta nos 62 títulos e a Wikipédia não o lista
- 1965/66: punições: Željezničar Sarajevo -6 pontos; Hajduk Split -5 pontos; Trešnjevka -5 pontos
- 1966/67: punições: Čelik Zenica -4 pontos
- 1969/70: punições: Olimpija Ljubljana (1945) -3 pontos
- 1985/86: a federação mandou repetir a 34ª rodada por suspeita de resultados combinados; o Partizan não jogou e perdeu por W.O. (3-0 para o Željezničar), e a Crvena zvezda ficou com o título e jogou a Copa dos Campeões de 1986/87; em 1987 a Justiça restabeleceu a tabela original, com o Partizan campeão (RSSSF, joegchamp.html, nota [3]; a tabela da Wikipédia é a original)
- 1986/87: 10 clubes começaram com -6 pontos pelo caso de 1985/86; com eles o Vardar terminou em 1º e jogou a Copa dos Campeões de 1987/88, mas a punição foi anulada depois e o título foi para o Partizan, 1º sem os -6 (RSSSF, joegchamp.html, nota [4]); a classificação fica sem os -6
- 1988/89: punições: Čelik Zenica -6 pontos; empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos)
- 1989/90: empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos)
- 1990/91: empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos)
- 1991/92: sem os clubes croatas e o esloveno, que saíram antes da temporada; com a guerra na Bósnia, os jogos do Željezničar no 2º turno foram anulados (n/p, o placar de campo na observação), e os últimos jogos de Sarajevo, Sloboda e Velež deram 3-0 aos adversários (RSSSF, joeg92.html; Wikipédia); a RSSSF põe o título na lista da Iugoslávia "remanescente" (joegchamp.html, nota [5]) e a Wikipédia na Yugoslav First League; empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos)

## 6. Campeões, rebaixados e punições

**Títulos:**

- Red Star Belgrade: 20
- Partizan: 11
- Hajduk Split: 9
- Građanski Zagreb: 5
- OFK Beograd: 5
- Dinamo Zagreb: 4
- Jugoslavija: 2
- Concordia: 2
- Vojvodina: 2
- Sarajevo: 2
- HAŠK: 1
- Srbija: 1
- Željezničar Sarajevo: 1

**Rebaixamentos:** 93 no total; quem mais caiu: Vardar (7), NK Zagreb (6), Spartak Subotica (5), Čelik Zenica (5), Budućnost Podgorica (4).

**Punições em pontos:**

- 1965/66: Željezničar Sarajevo -6
- 1965/66: Hajduk Split -5
- 1965/66: Trešnjevka -5
- 1966/67: Čelik Zenica -4
- 1969/70: Olimpija Ljubljana (1945) -3
- 1988/89: Čelik Zenica -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/yug-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1950 · Naša Krila Zemun:** dissolvido depois da temporada (RSSSF, joeg50.html: "Disbanded after the season")
- **1990/91 · Dinamo Zagreb:** saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- **1990/91 · Hajduk Split:** saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- **1990/91 · Osijek:** saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- **1990/91 · Rijeka:** saiu antes de 1991/92 para o campeonato croata (RSSSF, joeg92.html: "Before the season, Dinamo Zagreb, Hajduk Split, NK Osijek, NK Rijeka and (newly promoted) NK Zagreb had withdrawn and entered the Croatian championship")
- **1990/91 · Olimpija Ljubljana (1945):** saiu antes de 1991/92 para o campeonato esloveno (RSSSF, joeg92.html: "Olimpija Ljubljana had withdrawn to enter the new Slovenian championship")
- **1991/92 · Sarajevo:** saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- **1991/92 · Željezničar Sarajevo:** saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- **1991/92 · Sloboda Tuzla:** saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- **1991/92 · Velež Mostar:** saiu depois de 1991/92, com a guerra na Bósnia (RSSSF, joeg92.html: "After the season, the Bosnian teams (Sarajevo, Zeljeznicar, Sloboda, Velez) left the championship")
- **1991/92 · Vardar:** saiu depois de 1991/92 para o campeonato macedônio (RSSSF, joeg92.html: "as did the Macedonian clubs (Vardar Skopje, Pelister Bitola)")
- **1991/92 · Pelister:** saiu depois de 1991/92 para o campeonato macedônio (RSSSF, joeg92.html: "as did the Macedonian clubs (Vardar Skopje, Pelister Bitola)")
- **1938/39 · Sparta Zemun:** fundiu-se em janeiro de 1939 com o ZAŠK no SK Zemun, que jogou 1939/40; a temporada não teve rebaixamento (RSSSF, joeg39.html: "in January 1939, Sparta (Zemun) merged with ZAŠK into SK Zemun")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1950:** a marca de rebaixado do Spartak Subotica nas tabelas é a vaga na barragem de rebaixamento (RSSSF: "Relegation Playoff"), que ele venceu: está em 1951
- **1963/64:** o Vardar, 14º e com a marca de rebaixado, ficou na 1ª divisão por causa do terremoto de Skopje (RSSSF, joeg64.html: "Vardar remained at top level due to the disastrous earthquake destroying the city of Skopje"; Wikipédia, nota da tabela)
- **1989/90:** o Velež Mostar, 17º e com a marca de rebaixado, ficou na 1ª divisão: depois do protesto dele (o Sarajevo x Dinamo de 25/04/1990, interrompido, foi jogado de novo e decidiu a queda), a federação ampliou a 1ª divisão para 19 clubes em 1990/91 (RSSSF, joeg90.html e joeghist.html)

## 8. O que não deu para coletar

- **Datas e rodadas de 1987/88 a 1991/92:** só a matriz da Wikipédia (a RSSSF não tem as páginas de 1987/88 e 1988/89, e as de 1989/90 a 1991/92 só têm a tabela); em 1991/92, as datas parciais da RSSSF.
- **Autores dos gols:** só os da RSSSF, de 1927 a 1979/80 (e o torneio de 1945), quando o número de autores fecha com o placar; de 1980/81 a 1991/92, nenhum. Sem minutos, cartões, público e árbitros.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas nem rodadas de 1987/88 a 1991/92: a base é a matriz da Wikipédia, e a RSSSF não tem os jogos (joeg88 e joeg89 dão 404; joeg90 e joeg91 só têm a tabela). Em 1991/92 entram só 30 datas, pelos resultados parciais da RSSSF. O 1946/47 e parte do entreguerras não têm rodada (a RSSSF dá só a data).
- Autores dos gols só pela RSSSF, de 1927 a 1979/80 e no 1945, sem minutos, e só quando o número de autores fecha com o placar. De 1980/81 em diante não há nenhum. Não há cartões, público nem árbitros.
- 16 das 59 temporadas com tabela não fecham inteiras, quase sempre por erro de digitação de uma das tabelas, com a outra fechando com os jogos.
- Em 1987/88, a matriz não fecha com as tabelas no Partizan, no Sloboda e no Vardar, e não há 3ª fonte jogo a jogo. De 1988/89 a 1991/92, alguns empates não têm o vencedor dos pênaltis (2 em 1990/91, 1 em 1991/92). Nesses casos ficam os números e os pontos publicados.
- As fases de grupos e de qualificação do entreguerras e o 1945/46 só têm a RSSSF: a Wikipédia tem só a fase final. O mata-mata (1923 a 1926, 1932, 1936 e 1945) foi conferido com as chaves da Wikipédia em 25/12/2026: dos 72 jogos das chaves, 67 são iguais à RSSSF. Ficam os placares da RSSSF, com a nota e sem 3ª fonte, em 1924 (Hajduk x Građanski 3-3; a Wikipédia dá 4-4), 1925 (Ilirija x Bačka 2-3; 0-3), 1932 (Concordia x Viktorija 7-3; 3-0) e 1945 (Srbija x Crna Gora 2-1; 2-0). Em 1925, a RSSSF dá Jugoslavija x Hajduk em dois jogos (2-2 e a continuação, 3-2), e a Wikipédia em um só (3-2 na prorrogação).
- Fora do escopo (decisão do Guilherme, 22/12/2026): o 1934 (cancelado), o torneio de 1935/36 (abandonado), 1940/41 a 1944/45, as ligas regionais, as copas (do rei, de inverno, o Opozicioni Kup) e as barragens com a 2ª divisão.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: a RSSSF jogo a jogo de 1923 a 1986/87, pelo leitor rsssf_yug.py: o formato de Terzić até 1979/80 (com os autores) e o de Bešir de 1980/81 a 1986/87. Ela é conferida com a matriz e com a tabela da Wikipédia da mesma fase (conferir_matriz, com a trava do isr-1): houve 105 placares diferentes, nenhuma troca, e a RSSSF fecha melhor em todos.
- De 1987/88 a 1991/92 a base é a matriz da Wikipédia, conferida com as tabelas do joeghist.html. A pontuação é 2-1-0; de 1988/89 a 1991/92, o empate vale 0 e o vencedor dos pênaltis ganha 1 ponto. Quando a matriz não traz o vencedor, ele sai da contagem PKwin e PKloss da tabela. Foram 4 vencedores invertidos na matriz, corrigidos pela tabela.
- Ordem com fases pela fase alcançada (D-02). Os números são os da última fase, e os eliminados antes ficam com os números da fase em que caíram (D-74 A). O 1952 tem duas fases (A/B e depois I/II/III).
- Datas: as do 1934/35 seguem o ano da fase ('Final Stage (1935)'). Os jogos de julho no fim da temporada ficam no ano do fim (1946/47, 1966/67, 1968/69, 1975/76).
- 1985/86 fica com a tabela original. Em 1986/87 o título é do Partizan sem os -6, e a 2ª tabela da Wikipédia (a de antes da anulação) fica de fora.
- Anulados: em 1977/78, dois jogos do Borac foram anulados e repetidos (vale o novo). Em 1991/92, 8 jogos do Željezničar ficam como n/p (em itálico na matriz). Em 1939/40, o Slavija Osijek x Split foi abandonado e as tabelas não o contam (n/p).
- Identidade 1 pelos redirecionamentos de 22/12/2026: BSK e Metalac são o OFK Beograd; Pobeda (1946/47) é o Vardar; Građanski Niš é o Radnički Niš. O HAŠK fica como um clube só ('HAŠK', 'NK HAŠK' e 'HAŠK Mladost' nos links). O 'Prishtina' (FC Prishtina) fica separado do 'Priština' do srb-1. As seleções de 1945 têm o país YUG.
- Não caíram: Naša Krila em 1950 (dissolvido); Dinamo, Hajduk, Osijek, Rijeka e Olimpija em 1990/91 (saíram para as ligas croata e eslovena); os bósnios e os macedônios em 1991/92. O Vardar em 1963/64 (terremoto de Skopje) e o Velež em 1989/90 (liga de 19) ficaram, apesar da marca de rebaixado.
- 1936, 1/8 de final: Građanski Niš (Radnički Niš) 2-1 Građanski Skopje, pela chave da Wikipédia (agregado 2-5) e pelos autores da própria RSSSF (Tričković 2; Atanacković); a linha da RSSSF dá 1-2 (PLACAR_RSSSF, 25/12/2026). A troca muda a ordem do 5º ao 12º lugar da classificação de 1936 (campeão e vice iguais). Ver também o 1925 Jugoslavija x Hajduk: um jogo ou dois.
- Parecer de 26/12/2026. Não caiu o Sparta Zemun em 1938/39: fundiu-se com o ZAŠK no SK Zemun (RSSSF, joeg39.html). D-247: em 1934/35, os eliminados nos grupos (de 4 e de 5 clubes) pelos pontos por jogo. Nomes de época pela função comum (epocas.py): 23 entradas em 15 clubes, sem as traduções em inglês das seleções de 1945.

## 10. Arquivos

- Código: `coleta/yug-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_yug.py`.
- Fontes baixadas: `data/coleta/yug-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-yug-1/`.
- Pacote: `data/coleta/yug-1/pacote/`; relatório: `docs/coleta/yug-1.md`.
- Refazer do zero: `python coleta/yug-1/baixar.py ...` (ver o docstring), `python coleta/yug-1/importar.py`, `python coleta/comum-europa/testar_carga.py yug-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

