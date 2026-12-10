# Revisão: Campeonato Húngaro (`hun-1`)

Data: 10/12/2026 (4ª rodada, primeira revisão). Revisor: grupo HUN1. Achados com prefixo `HUN1` (24: 4 altos, 13 médios,
5 baixos, 2 `nao-e-erro`). Pacote do commit 83e658c8 (09/12); a hun-1 ainda não está no banco nem no site.

**Resumo.** Os 124 campeões, vices e 3º batem com a Wikipédia húngara e com o magyarfutball.hu (fonte nova, tabelas finais
oficiais de todas as temporadas); 85 das 124 classificações são idênticas ao magyarfutball. Os erros estão nas temporadas
com fases (1945/46, 2000/01, 2001/02 a 2003/04: tabela somada ou grupo de rebaixamento fora), nos "rebaixados" que só
saíram da liga (12 casos, até um 2º colocado) e em jogos: mando trocado pelo ogol, clubes trocados na matriz, placares que
uma 3ª fonte resolve. Nada disso está no ar.

## Pacote (números da ficha)
- 124 edições, 23.938 jogos, 115 clubes, 124 temporadas com artilheiro: conferem com os CSVs do pacote.
- Varredura de tela adaptada ao pacote (`revisao/HUN1/varredura_pacote.py`, saída em `revisao/HUN1/varredura.txt`): sem clube
  contra ele mesmo, jogo repetido, 2 jogos no mesmo dia, data fora da temporada, campeão fora do 1º, posição repetida,
  V+E+D ≠ J ou pontos ≠ V·pv+E+ajuste. Avisos: "pontos fora de ordem" em 1924/25, 1925/26, 1945/46, 1970, 1994/95 e
  2000/01 (todos explicados nos achados abaixo) e o "mesmo mando duas vezes" que é normal nas temporadas de 33 rodadas e que,
  em 2009/10 e 2014/15, revelou o mando trocado do ogol (HUN1-007). A ficha diz "nenhuma" temporada com número de jogos
  diferente; há 5 (1905, 1918/19, 1971/72, 1983/84, 1999/00) (HUN1-020).
- Países: HUN, ROU, SRB, SVK (clubes das regiões anexadas), certos. Nomes: nenhum clube colide com outro pacote nem com o
  banco, fora o VSS Košice, que é de propósito o mesmo do `tch-1`.

## A. Edições e títulos
- 124 edições = lista da RSSSF (escopo aprovado em 09/12; fora 1914, 1915, 1944, 1956, 2026/27). Campeão, vice e 3º das 124
  iguais à Wikipédia húngara ("Eddigi bajnokságok") e campeão/vice iguais ao magyarfutball (HUN1-023, `nao-e-erro`).
  2025/26: Győri ETO 69, Ferencváros 68 (magyarfutball, que cita o adatbank da MLSZ).

## B. Classificação
- Amostra: as 124 tabelas contra o magyarfutball, posição a posição (`revisao/HUN1/comparar_mf.txt`): 85 idênticas.
- **HUN1-001** (alta) 1945/46: soma da 1ª fase com o grupo final (36 j) e pontos com ajuste de -13 a -36; o "Zuglói MADISZ"
  vira dois clubes (29 em vez de 28).
- **HUN1-002** (alta) 2000/01: soma das duas fases; campeão com 69 pts e vice com 75; 4º e 5º trocados.
- **HUN1-003** (alta) 2001/02-2003/04: o grupo de rebaixamento (só clubes da NB I; 75 jogos) ficou fora como se fosse "com a
  2ª divisão"; 7º-12º errados em 2001/02 e 2002/03 (Békéscsaba 12º em vez de 10º; Dunaújváros 10º em vez de 12º).
- **HUN1-004** (alta) rebaixados: 12 clubes marcados por só não estarem na seguinte (1904 BTC 3º, 1905 Postás 2º, 1939/40
  MTK 2º, 2003/04 Siófok 4º...; motivos nas notas do magyarfutball: fusão, extinção, vaga vendida); mais 5 a confirmar.
- **HUN1-010** (media) 1936/37 MTK com 42 pts (empatado com o Ferencváros e com média pior); oficial 43. 1970: Diósgyőr e
  Tatabánya com os números da matriz.
- **HUN1-011** (media) punições que a Wikipédia não tem e a RSSSF e o magyarfutball têm (1983/84 Honvéd -5, 1994/95 Sopron,
  1998/99 BVSC, 1999/00 Siófok) e uma ao contrário (1971/72 Ferencváros).
- **HUN1-012** (media) 1988/89: o ponto dos pênaltis some nos clubes com números publicados (5 clubes).
- **HUN1-013** (media) fase nacional da era amadora somada nos números da liga (5 temporadas); a ficha diz o contrário.
- **HUN1-014** (media) 1925/26: VAC punido "com o último lugar" está em 10º.
- **HUN1-021** (baixa) sem rebaixados em 1943/44 e 1955 (a seguinte está fora do escopo); **HUN1-019** (baixa) diferenças de
  um jogo ou um gol entre as fontes em 1905, 1912/13, 1917/18, 1918/19 e 1922/23.
- Avisos da ficha (seção 3, temporadas divergentes): explicados um a um pelos achados acima; o resto são erros de uma das
  tabelas publicadas que a outra e o magyarfutball corrigem (ex.: 1924/25 BTC, 1950, 1959/60, 1965 na RSSSF).

## C. Jogos
- Transfermarkt (fonte nova) 1980/81-2025/26 (sem 1988/89 e 2000/01): 10.268 jogos casados; 46 placares diferentes (a maioria
  erro dele: nas temporadas em que só o pacote fecha as tabelas); datas: 5.290 de 5.339 iguais, 28 com 1 dia (jogo noturno).
  Saídas: `revisao/HUN1/comparar_tm.txt`, `fecha_tm.txt`, `datas_3fontes.txt` (RSSSF como 3ª opinião).
- Wikipédia húngara (fonte nova), uma temporada por década antes de 1990 (1909/10, 1912/13, 1927/28, 1936/37, 1947/48, 1952,
  1967, 1975/76, 1985/86): 1.596 de 1.614 jogos iguais (`revisao/HUN1/comparar_huwiki.txt`); em 1927/28 é ela que erra.
- **HUN1-006** (media) 1910/11 (33 FC x Újpest) e 1916/17 (BAK x MAC): jogos de dois clubes trocados na matriz.
- **HUN1-007** (media) 9 jogos com mando trocado pelo ogol (2006/07, 2009/10, 2010/11, 2014/15, 2023/24); o de 2023/24 inverte
  o vencedor e explica a diferença das tabelas que a coleta deixou aberta.
- **HUN1-008** (media) 10 datas do ogol erradas (4 jogos de 2013/14 com data de julho de 2014).
- **HUN1-009** (media) 8 placares da matriz que não fecham e que a Wikipédia húngara ou o transfermarkt resolvem (ex.: 1936/37
  Hungária 10-0 Soroksár, não 0-0).
- **HUN1-015** (media) 1999/00: os 19 jogos anulados do Szeged LC como jogos normais; os 17 jogos do Gázszer com o nome do Pécsi MFC.
- **HUN1-016** (media) 1970: 2º jogo dos 7 confrontos de colocação com o placar invertido; final sem data.
- **HUN1-022** (baixa) 2020/21: rodadas trocadas em 2 jogos (15 de 4.766 rodadas diferem do transfermarkt).
- W.O. ("+:-", `awd` 3-0 sem gols): 143 jogos, coerentes com as tabelas (1936/37 Soroksár, 1939/40 Nemzeti). Não conferido um a um.

## D. Artilheiros
- 124 temporadas contra a Wikipédia húngara: 118 iguais. **HUN1-017** (media) 2007/08: "Gábor Urbán," 11 (erro da RSSSF);
  certo Róbert Waltner (ZTE) 18. **HUN1-018** (baixa) nomes quebrados (1963 "fall Lajos Tichy", 1925/26 "Ii", 1923/24) e gols
  diferentes em 1905, 1917/18 e 1933/34 (RSSSF x hu, sem 3ª fonte). Sem autores de gols no pacote (limite de fonte).

## E. Clubes
- Linhagens de época conferidas pelos nomes de cada fonte (`nomes_fonte`) e pelas notas do magyarfutball: Ferencváros (FTC,
  ÉDOSZ, Kinizsi), Újpest (UTE, Dózsa), MTK (Hungária, Textiles, Bástya, Vörös Lobogó, MTK-VM), Honvéd (KAC, Kispest),
  Videoton (Parmalat, Fehérvár), Debrecen, Győri ETO (Rába): certas.
- **HUN1-005** (media) o mesmo time em dois cadastros: VII. Kerületi SC (1920/21 em "Zuglói AC"), SZEOL (Szegedi EOL em
  1975/76-1976/77 e Szegedi EAC no resto), Zuglói MADISZ (dois cadastros em 1945/46). Causa dois rebaixados falsos.
- Dunaújváros FC (1952) x Dunaújváros PASE e Nagykanizsa: certos (HUN1-024, `nao-e-erro`).
- Escudos: não conferidos (o pacote não tem; virão do ogol, só desde 2000/01).

## F. Painel
- Não se aplica (a hun-1 não está no banco nem no site). Textos do pacote: **HUN1-020** (baixa) bônus e ajustes de fase
  chamados de "punições"; 2001/02 Dunaújváros "-6" com os pontos devolvidos.

## Perguntas ao Guilherme
1. **HUN1-D1** 1999/00: os 17 jogos que o Gázszer jogou antes de vender a vaga ao Pécsi MFC ficam com o Gázszer (D-29 a,
   compra de vaga = outro clube; rec.) ou com o Pécsi MFC (como a tabela oficial)?
2. **HUN1-D2** Zugló: VII. Kerületi SC (1920/21-1921/22) separado do Zuglói AC até a fusão de 1923 (rec.)? Zuglói MADISZ de
   1945 e 1945/46 = Zuglói SE (rec.)?
3. **HUN1-D3** fase nacional da era amadora fora dos números da liga, como fases à parte (rec.), ou somada como hoje?
4. **HUN1-D4** 2003/04: Balaton FC (Siófok) fundido no Diósgyőri VTK: Siófok "não caiu: fusão" e o Diósgyőr segue DVTK (rec.)?
5. **HUN1-D5** temporadas com fases (1945/46, 2000/01): classificação = tabela publicada da última fase (rec.) ou soma das fases?

Detalhes, opções e provas: entregas do grupo HUN1 (achados, fontes, decisões e plano) e `revisao/HUN1/`.

## Fontes
- magyarfutball.hu: https://www.magyarfutball.hu/hu/tabellak/szezon/1936-1937 ; https://www.magyarfutball.hu/hu/bajnoki-vegeredmeny/<id>
- transfermarkt: https://www.transfermarkt.com/nemzeti-bajnoksag/gesamtspielplan/wettbewerb/UNG1/saison_id/<ano>
- Wikipédia húngara: https://hu.wikipedia.org/wiki/Magyar_labdarúgó-bajnokság_(első_osztály) e as páginas
  "<ano>-es magyar labdarúgó-bajnokság (első osztály)"
- RSSSF (páginas já baixadas pela coleta): https://www.rsssf.org/tablesh/hong02.html , hong03, hong04, hongtops
