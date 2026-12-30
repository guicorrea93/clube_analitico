# 3ª divisão venezuelana (Aspirantes, Segunda B, Tercera) — coleta de dados

Gerado por `python coleta/ven-3/importar.py`. Pacote em `data/coleta/ven-3/pacote/`.

**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível de cada época, de 1999/00 a 2026. **Edições:** 24: o Torneo Aspirantes (1999/00 a 2005/06), a Segunda División B (2006/07 a 2011/12) e a Tercera División (2012/13 em diante), uma por título da lista de campeões da RSSSF (`venez3champ.html`; ela chama a Tercera de 4º nível o tempo todo, mas ela é o 3º desde que a Segunda B se juntou à Segunda em 2012). O "Torneo de Nivelación" da Tercera do 1º semestre de 2012 correu junto com a última Segunda B (o 4º nível) e fica de fora. 2004/05 e 2012/13 a 2015 sem campeão único (sobe o 1º de cada grupo); 2020 a 2022 sem torneio (pandemia); 2025 fora (a lista da Wikipédia repete o campeão e o vice de 2024 e não há página da temporada); 2026 só com o campeão e o vice (lista da Wikipédia).

**Edições sem jogos (6):** 1999/00 a 2003/04 (só o campeão e o vice da lista) e 2026.

**Fora do escopo:** a 1ª fase da Tercera de 2019, 2023 e 2024 (ligas estaduais, com dezenas de clubes amadores): entra a fase nacional (a RSSSF dá o mata-mata final).

**Sem classificação final:** 2004/05 e 2012/13 a 2015 (sem campeão único). 2016 a 2018 (as páginas da Wikipédia trazem só parte dos jogos dos grupos): classificação pela D-02 com os números das tabelas dos grupos (D-197 A, 24/12/2026).

**Times reservas:** os times B dos clubes da 1ª (Caracas FC B, Deportivo Táchira B...) entram como clube à parte, "<clube> (reservas)", como na ven-2; o nome sem o "B" numa temporada em que o time principal jogava a 1ª ou a 2ª divisão (conferido nos pacotes da ven-1 e da ven-2) também é o time B (2005/06, 2013/14, 2016-2018).

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/ven-1/rsssf/`): jogos e tabelas de 2004/05 a 2010/11 (e o Torneo de Ascenso y Permanencia de 2006, fase final de 2005/06) e as fases finais da Tercera de 2016, 2017, 2019, 2023 e 2024 (a página de 2018 repete a final de 2017). Wikipédia em espanhol (`data/coleta/ven-3/wikipedia/`): jogos e tabelas da Segunda B de 2009/10 a 2011/12 e da Tercera de 2012/13 a 2018 (2018 inteira, com a final). A ESPN e o ogol não têm o 3º nível venezuelano.

**Clubes:** a identidade segue a ven-1, a ven-copa e a ven-2 (`coleta/ven-2/clubes_ven2.py`), com as regras da ven-3 antes (`coleta/ven-3/clubes_ven3.py`); cidade e estado pelas listas de clubes da RSSSF e pelas tabelas de participantes da Wikipédia.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). O "Torneo Permanencia 2012" (2011/12), que decidiu quem ficou na Segunda unificada, é uma fase da edição. Os desempates não contam na tabela. Pontos por vitória: 3.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1999/00 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Galicia | - |
| 2000/01 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Caracas FC (reservas) | - |
| 2001/02 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético El Piñal | - |
| 2002/03 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Anzoátegui | - |
| 2003/04 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hermandad Gallega | - |
| 2004/05 | 27 | 149 (149) | 478 | 0 | 9 / 1 | None | - |
| 2005/06 | 41 | 239 (239) | 760 | 166 | 7 / 1 | Zulia FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006/07 | 17 | 158 (158) | 493 | 0 | 4 / 0 | Zulia FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007/08 | 12 | 172 (172) | 456 | 0 | 4 / 0 | Yaracuyanos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008/09 | 16 | 214 (214) | 662 | 0 | 4 / 0 | Unión Atlético San Antonio | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009/10 | 17 | 167 (167) | 478 | 0 | 8 / 0 | Lotería del Táchira | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010/11 | 18 | 146 (146) | 439 | 0 | 4 / 0 | SC Guaraní (Venezuela) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 38 | 351 (351) | 1074 | 0 | 4 / 2 | Universidad de Los Andes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 36 | 195 (195) | 596 | 0 | 3 / 9 | None | - |
| 2013/14 | 56 | 146 (146) | 417 | 0 | 7 / 6 | None | - |
| 2014/15 | 59 | 353 (353) | 1109 | 0 | 0 / 10 | None | - |
| 2015 | 42 | 0 (0) | 0 | 0 | 11 / 0 | None | - |
| 2016 | 42 | 41 (41) | 117 | 0 | 12 / 3 | Yaracuy FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 45 | 409 (409) | 1219 | 0 | 3 / 14 | Madeira Club Lara | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 49 | 158 (158) | 460 | 0 | 8 / 10 | Alianza Monay | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 2 | 2 (2) | 7 | 0 | 0 / 0 | Barquisimeto SC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 8 | 13 (13) | 39 | 0 | 0 / 0 | Minet FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 8 | 14 (14) | 37 | 0 | 0 / 0 | Parcell FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Academia Deportiva César Maita | - |

## Conferência e correções, edição a edição

### 1999/00

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2000/01

- O campeão "Caracas FC B" é o time B do Caracas FC ("Caracas FC (reservas)").
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2001/02

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2002/03

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2003/04

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2004/05

- Sem campeão único: a fase final teve cinco grupos (por zona) e os cinco vencedores subiram (RSSSF e Wikipédia). A RSSSF dá a primeira fase (grupos por zona) e a "Final Phase" (a segunda fase); os grupos são numerados dentro de cada zona ("Central Zone", "Group 1"): no pacote, "Central 1", "Central 2", "Occidental 1", "Occidental 2" e "Oriental" (a Eastern Zone é um grupo só), nas duas fases (VEN3-011; antes os "Group 1" das zonas viravam um grupo só).
- FA San Cristóbal e Zulia FC: a tabela do Grupo 2 da Zona Ocidental dá 1 gol a mais a um e a menos ao outro do que os jogos da página (sem nota).
- sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- tabela publicada x jogos — venez05:1645: FA San Cristóbal tabela [7, 6, 0, 1, 10, 8] jogos [7, 6, 0, 1, 11, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez05:1645: Zulia FC tabela [8, 3, 0, 5, 7, 7] jogos [8, 3, 0, 5, 7, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- não jogado — Estrella Roja Deportivo Tuy (2005-05-29)
- abandonado/suspenso, sem valer — OD Cachimbos Los Castores FC (2005-05-22): abandoned at 2-0 in 58'

### 2005/06

- O "Trujillanos FC" dos Aspirantes é o time B (o Trujillanos jogou a 1ª divisão em 2005/06).
- D-196 A (VEN3-001, 24/12/2026): o "Torneo de Ascenso y Permanencia" de 2006 (RSSSF venez06, linhas 1295-1511) é a fase final da edição: dois grupos de 6 (Centro Occidental e Centro Oriental), com os vencedores dos grupos do Aspirantes e os 6 piores do Apertura da 2ª divisão, e a final Zulia FC 1-1 e 2-1 Iberoamericano (22 e 30/04/2006), que dá o título da lista. Os clubes da 2ª entram só nessa fase (a ven-2 não tem esses jogos). Classificação pela D-02: campeão e vice, os outros da fase final pela tabela do grupo e depois os da 1ª fase.
- VEN3-009 e VEN3-010: o "Atl. Zulia" (Lagunillas) e o "Dep. Valera" (Valera; a tabela de 2006/07 o chama "Unión Deportivo Valera") ficam como clubes à parte, "Atlético Zulia (2005)" e "Deportivo Valera": nada liga o primeiro ao Atlético Zulia de Maracaibo (1996-1998) nem o segundo à UD Valera vice da 2ª divisão de 1980.
- tabela publicada x jogos — venez06:1489: Deportivo Gulima tabela [10, 3, 4, 3, 12, 11] jogos [10, 3, 4, 3, 11, 9] — a outra tabela publicada (venez06) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — venez06:1489: Universidad Central tabela [10, 1, 3, 6, 8, 20] jogos [10, 1, 3, 6, 9, 22] — a outra tabela publicada (venez06) fecha com os jogos: o erro é desta tabela
- rebaixado nas fontes (nota da tabela publicada ("Relegated")), mas joga a edição seguinte desta liga: Hermandad Gallega, não marcado
- rebaixado nas fontes (nota da tabela publicada ("Relegated")), mas joga a edição seguinte desta liga: Universidad Central, não marcado
- rebaixados: Unión Atlético El Vigía (fontes: RSSSF)

### 2006/07

- VEN3-012 (24/12/2026): o Clausura 2007 é a fase do título (os 3 primeiros de cada grupo do Apertura 2006 com os 6 piores do Apertura da 2ª divisão); na classificação ele vale como fase final de liga: depois de campeão e vice vêm os outros do Clausura, pela tabela dos grupos, e só então os que ficaram no Apertura.
- VEN3-003: rebaixados pela regra da página ("bottom-3 of each group relegated to Aspirantes", venez07:1396), conferida com a edição seguinte: Club Atlético Táchira e Deportivo Valera. Ficam sem a marca o Deportivo Táchira (reservas), o Orinoco FC e a Hermandad Gallega (jogam a Segunda B de 2007/08) e o Deportivo Gulima (jogou o Clausura no lugar do Galicia).
- VEN3-015 (D-75): sem artilheiro: a ficha da Wikipédia dá Ricardo Ettari com 16 gols e a RSSSF 10 no Apertura e 15 no Clausura; as duas fontes não se conferem.
- não jogado — Club Atlético Táchira Hermandad Gallega (2006-10-15)
- não jogado — Atlético PDVSA Gas Universidad Central (2006-11-05)
- decidido fora de campo — Policía de Lara Club Atlético Táchira (2006-11-11): awarded 3-0, C.A. Táchira dns

### 2007/08

- VEN3-003 (24/12/2026): rebaixados pela regra da página ("5th and 6th of each group relegate to Fourth Level", venez08:2201, pela tabela do Clausura), conferida com a edição seguinte: Unión Liga Municipal e Universitario de Monagas (desistiu no Clausura). A UA Falcón e a UCV Aragua (5ºs) jogaram a Segunda B de 2008/09 e ficam sem a marca.
- decidido fora de campo — Universitario de Monagas Orinoco FC (s/d): awarded 0-3, Universitario dns
- decidido fora de campo — Carabobo FC (reservas) Universitario de Monagas (s/d): awarded 3-0, Universitario dns
- abandonado/suspenso, sem valer — Orinoco FC UCV Aragua (2007-11-04): abandoned at 1-0 in 40'
- decidido fora de campo — UCV Aragua Universitario de Monagas (2007-11-11): awarded 3-0, Universitario dns
- decidido fora de campo — Hermandad Gallega Unión Liga Municipal (2007-11-17): awarded 3-0, UL Municipal dns
- decidido fora de campo — Orinoco FC Cenfemaca FC (2007-11-18): awarded 3-0, Cenfemaca FC dns
- decidido fora de campo — Deportivo Táchira (reservas) Universitario de Monagas (2007-11-18): awarded 3-0, Universitario dns
- decidido fora de campo — Hermandad Gallega Universitario de Monagas (2007-11-24): awarded 3-0, Universitario dns
- decidido fora de campo — Universitario de Monagas Unión Atlético Falcón (2007-11-29): awarded 0-3, Universitario dns
- não jogado — Universitario de Monagas Orinoco FC (2008-02-09)
- decidido fora de campo — Cenfemaca FC Unión Atlético Falcón (2008-03-15): awarded 3-0, UA Falcón dns
- decidido fora de campo — Unión Atlético Falcón Yaracuyanos (2008-04-09): awarded 0-3, Falcón dns
- decidido fora de campo — Cenfemaca FC Orinoco FC (2008-05-03): awarded 3-0, Orinoco dns

### 2008/09

- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2009-10, descendidos); RSSSF (venez09, linha 2209)), mas joga a edição seguinte desta liga: UCV Aragua, não marcado
- rebaixados: Academia San José, Santa Bárbara FC, Unión Atlético Falcón (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Unión Atlético Falcón Unión Atlético San Antonio (2008-11-08): awarded 0-3, Falcón dns
- decidido fora de campo — Unión Atlético San Antonio Unión Atlético Lagunillas (2008-11-15): awarded 3-0, Lagunillas dns
- decidido fora de campo — Academia Emeritense Unión Atlético Falcón (2008-11-16): awarded 3-0, Falcón dns
- decidido fora de campo — Unión Atlético Falcón Deportivo Táchira (reservas) (2008-11-29): awarded 0-3, Falcón dns
- decidido fora de campo — Atlético Cojedes Santa Bárbara FC (2009-02-01): awarded 3-0
- decidido fora de campo — Atlético Cojedes Unión Atlético San Antonio (2009-04-18): awarded 0-3
- decidido fora de campo — Unión Atlético San Antonio Santa Bárbara FC (2009-05-10): awarded 3-0

### 2009/10

- O "Lara FC B" é o time B do CD Lara (a UCLA FC, que entrou na fusão de 2009, "pasó a llamarse Lara FC B": Wikipédia es da temporada): "Deportivo Lara (reservas)", como o "CD Lara B" de 2010/11 (VEN3-016).
- O Pellícanos FC (Pellicano de Vargas, Maiquetía) aparece entre os que caíram na Wikipédia de 2010-11, mas ficou na Segunda B de 2010/11 no lugar do Marineros de Margarita: sem a marca.
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2010-11, descendidos)), mas joga a edição seguinte desta liga: Pellícanos FC, não marcado
- rebaixados: Atlético Córdoba (Venezuela), Minervén, Orinoco FC, UCV Aragua, Unión Atlético Lagunillas (fontes: Wikipédia)

### 2010/11

- RC5-401 (parecer de 29/12/2026): o 3º volta a ser o Deportivo Lara B (40 pontos), depois o Deportivo Táchira B (38) e o Arroceros de Calabozo (22), pelos pontos da campanha toda. Com as fases na ordem das datas (VEN3-014), o Arroceros, 2º da fase final do Apertura, tinha passado a 3º; a fase final do Apertura (RSSSF venez2011) e a do Clausura (Wikipédia es 2010-11) são do mesmo nível, e nenhuma fonte diz qual vale mais para o 3º (a ficha da Wikipédia deixa o 3º vazio).
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2011-12, descendidos)), mas joga a edição seguinte desta liga: Deportivo Peñarol, não marcado
- rebaixados: Deportivo Apure, Deportivo Madeirense, Hermandad Gallega, Omega FC, Unión Atlético Maracaibo (reservas) (fontes: Wikipédia)

### 2011/12

- O "Torneo Permanencia 2012" (2º semestre) decidiu quem ficou na Segunda unificada de 2012/13: entra como a fase "Permanencia" da edição.
- A tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol em cinco clubes (Pellícanos, CALH, Caracas FC B, Estrella Roja, Valencia SC; sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_2011-12:380: Pellícanos FC tabela [14, 9, 4, 1, 34, 13] jogos [14, 9, 4, 1, 33, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:380: CALH FC tabela [14, 2, 3, 10, 12, 28] jogos [14, 2, 3, 9, 12, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:883: Caracas FC (reservas) tabela [16, 11, 3, 2, 36, 11] jogos [16, 11, 3, 2, 36, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:883: Estrella Roja tabela [16, 8, 3, 5, 24, 20] jogos [16, 8, 3, 5, 23, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:883: Valencia SC (Venezuela) tabela [16, 5, 3, 8, 16, 31] jogos [16, 5, 3, 8, 16, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2012/13

- Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2012" e o Clausura; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos).
- VEN3-008 (24/12/2026): o "UD Lara" da Tercera (2012-2018) é a refundação com o nome do clube de 1985, que em 1996 mudou para San Cristóbal como Nacional Táchira (Wikipédia es "Unión Deportiva Lara"): cadastro à parte, "Unión Deportiva Lara (2012)" (D-29 a 2).
- sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- tabela publicada x jogos — wiki-es_2012-13:100: Estudiantes de Caroní tabela [10, 7, 0, 3, 23, 9] jogos [7, 5, 0, 2, 16, 6] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:100: PDVSA Morichal tabela [10, 5, 2, 3, 14, 6] jogos [9, 5, 1, 3, 15, 8] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:100: Minasoro tabela [10, 3, 0, 7, 13, 22] jogos [9, 4, 0, 5, 15, 18] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:100: Libertad Socialista tabela [10, 2, 1, 7, 6, 30] jogos [7, 1, 1, 5, 4, 18] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:159: Fundación Cesarger tabela [10, 8, 2, 0, 19, 3] jogos [7, 5, 2, 0, 11, 3] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:159: Deportivo Anzoátegui (reservas) tabela [10, 6, 3, 1, 26, 10] jogos [7, 4, 2, 1, 19, 6] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:159: Margarita FC tabela [10, 4, 1, 5, 14, 13] jogos [9, 3, 1, 5, 12, 21] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:159: Maniceros FC tabela [10, 0, 1, 9, 6, 28] jogos [9, 1, 1, 7, 9, 21] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:295: Atlético Socopó tabela [10, 4, 3, 3, 16, 6] jogos [10, 4, 3, 3, 16, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:295: FA San Camilo tabela [10, 2, 2, 6, 11, 24] jogos [10, 2, 2, 6, 12, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:567: CS Italo Valencia tabela [8, 5, 3, 0, 12, 6] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:567: Atlético Chivacoa tabela [8, 5, 2, 1, 17, 7] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:567: Unión Lara tabela [8, 3, 2, 3, 11, 7] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:567: 40 FC tabela [8, 2, 2, 4, 7, 14] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:567: Casa Portuguesa de Aragua tabela [8, 0, 1, 7, 7, 20] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:829: Diamantes de Guayana tabela [12, 8, 2, 2, 24, 11] jogos [12, 8, 2, 2, 23, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:829: Margarita FC tabela [12, 2, 3, 7, 12, 20] jogos [12, 2, 2, 8, 12, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:923: La Trinidad (Venezuela) tabela [10, 6, 3, 1, 18, 10] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:923: CALH FC tabela [10, 4, 3, 3, 16, 18] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:923: Deportivo Colonia de Ocumare tabela [10, 4, 2, 4, 16, 13] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:923: OD Cachimbos tabela [10, 0, 3, 7, 12, 24] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:946: Victorianos FC tabela [10, 5, 2, 3, 19, 13] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:946: Deportivo Peñarol tabela [10, 4, 4, 2, 18, 14] jogos [0, 0, 0, 0, 0, 0] — a outra tabela publicada (wiki-es_2012-13) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2012-13:946: Centro Hispano de Aragua tabela [10, 3, 2, 5, 13, 17] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:946: Atlético Sucre CF tabela [10, 3, 1, 6, 16, 19] jogos [0, 0, 0, 0, 0, 0] — a outra tabela publicada (wiki-es_2012-13) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2012-13:972: Atlético Turén tabela [9, 5, 3, 1, 17, 10] jogos [9, 5, 3, 1, 16, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:1059: Atlético La Fría tabela [10, 7, 3, 0, 19, 8] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:1059: Deportivo JBL Zulia tabela [10, 5, 4, 1, 24, 11] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:1059: Deportivo El Vigía tabela [10, 4, 1, 5, 13, 17] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:1059: Somos Escuque tabela [10, 3, 3, 4, 12, 11] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:1059: FA San Camilo tabela [9, 1, 3, 5, 11, 21] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2012-13:1059: Casa D'Italia (Maracaibo) tabela [9, 1, 2, 6, 5, 16] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página

### 2013/14

- Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2013" (só as tabelas, sem os jogos) e a "Nivelación 2014"; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos). O "UCV FC" é o time B da Universidad Central (o time principal jogou a 2ª divisão em 2013/14).
- VEN3-017 (24/12/2026): o clube novo "Fundación Valencia FC" (nome da Wikipédia es) leva o nome da fonte; antes era "Valencia FC (Venezuela)", com o sufixo de país, que é para homônimos de outro país.
- sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- tabela publicada x jogos — wiki-es_2013-14:1148: Sucre FC (Venezuela) tabela [10, 9, 0, 1, 23, 3] jogos [7, 7, 0, 0, 18, 1] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1148: Fundación UDC tabela [10, 6, 1, 3, 9, 10] jogos [9, 6, 0, 3, 10, 4] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1148: Petroleros de Anzoátegui tabela [10, 3, 1, 6, 9, 14] jogos [9, 2, 0, 7, 3, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1148: Ciudad Vinotinto tabela [10, 2, 1, 7, 8, 17] jogos [7, 1, 0, 6, 3, 13] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1244: Atlético Bolívar (Venezuela) tabela [10, 3, 5, 2, 11, 7] jogos [5, 1, 3, 1, 5, 5] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1244: Orinoco SC tabela [10, 3, 4, 3, 12, 14] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1244: Yaddiel Sport tabela [10, 2, 5, 3, 12, 15] jogos [7, 3, 3, 1, 10, 8] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1244: Minasoro tabela [10, 1, 5, 4, 16, 19] jogos [6, 0, 4, 2, 7, 9] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1342: Hermandad Gallega tabela [9, 6, 1, 2, 16, 8] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2013-14:1342: Universidad Central (reservas) tabela [9, 1, 3, 6, 10, 13] jogos [9, 1, 3, 5, 10, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1432: Semilleros FC tabela [10, 4, 2, 4, 16, 17] jogos [10, 4, 2, 4, 16, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1432: Atlético Libertador tabela [10, 3, 3, 4, 12, 13] jogos [10, 3, 3, 4, 11, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1522: REDI Colón tabela [10, 7, 1, 2, 22, 8] jogos [10, 7, 1, 2, 21, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1522: Soto Rosa FC tabela [9, 3, 1, 6, 14, 17] jogos [9, 3, 1, 5, 14, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1612: Politáchira tabela [10, 6, 3, 1, 20, 7] jogos [10, 5, 3, 2, 19, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1612: Atlético La Fría tabela [10, 5, 3, 2, 20, 10] jogos [10, 6, 3, 1, 21, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- fases só com a tabela publicada (sem os jogos): Clasificatorio Central I (wiki-es_2013-14:514); Clasificatorio Central II (wiki-es_2013-14:605); Clasificatorio Central III (wiki-es_2013-14:680); Clasificatorio Occidental I (wiki-es_2013-14:772); Clasificatorio Occidental II (wiki-es_2013-14:863); Clasificatorio Occidental III (wiki-es_2013-14:923); Clasificatorio Oriental (wiki-es_2013-14:424): os números delas entram na campanha da classificação

### 2014/15

- Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2014" e a "Nivelación 2015"; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos).
- sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- tabela publicada x jogos — wiki-es_2014-15:297: Estudiantes de Caroní tabela [13, 9, 0, 3, 31, 13] jogos [13, 10, 0, 3, 31, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:297: Fundación UDC tabela [14, 8, 2, 4, 27, 17] jogos [14, 8, 2, 4, 29, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:297: Yaddiel Sport tabela [13, 2, 1, 10, 16, 31] jogos [13, 2, 1, 10, 18, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:426: Pellícanos FC tabela [14, 8, 4, 3, 24, 14] jogos [14, 8, 3, 3, 24, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:426: Atlético Sucre CF tabela [14, 3, 2, 9, 16, 27] jogos [14, 3, 2, 9, 18, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:426: Hermandad Gallega tabela [14, 2, 2, 10, 8, 26] jogos [14, 2, 2, 10, 8, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:554: Centro Hispano de Aragua tabela [13, 7, 3, 4, 25, 18] jogos [14, 7, 3, 4, 24, 17] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:554: Atlético Chivacoa tabela [14, 3, 1, 10, 17, 33] jogos [14, 3, 1, 10, 18, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:683: Universidad de Los Andes tabela [14, 3, 2, 8, 12, 28] jogos [14, 3, 2, 9, 12, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:683: Politáchira tabela [14, 3, 1, 10, 17, 34] jogos [14, 3, 1, 10, 16, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:811: Tovar FC tabela [14, 5, 4, 6, 19, 26] jogos [14, 5, 4, 5, 19, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:811: Academia Emeritense tabela [14, 1, 3, 10, 12, 36] jogos [14, 1, 3, 10, 13, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:1093: Minasoro tabela [10, 6, 3, 0, 23, 5] jogos [5, 5, 0, 0, 19, 3] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1093: Monagas SC (reservas) tabela [10, 4, 4, 2, 26, 12] jogos [6, 3, 2, 1, 19, 9] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1093: Deportivo Upata tabela [9, 3, 4, 2, 10, 9] jogos [4, 1, 1, 2, 5, 7] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1093: Ciudad Vinotinto tabela [9, 3, 3, 3, 11, 18] jogos [8, 3, 3, 2, 11, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1093: Fiorentina Margarita tabela [10, 2, 4, 4, 12, 20] jogos [6, 0, 3, 3, 6, 16] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1093: Sucre FC (Venezuela) tabela [9, 0, 2, 7, 5, 23] jogos [5, 0, 1, 4, 2, 11] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Atlético Sucre CF tabela [12, 10, 0, 2, 34, 12] jogos [4, 3, 0, 1, 11, 5] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Caracas FC (reservas) tabela [12, 9, 2, 1, 37, 9] jogos [5, 4, 0, 1, 10, 2] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: CALH FC tabela [12, 5, 4, 3, 19, 18] jogos [4, 3, 1, 0, 8, 3] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Hermandad Gallega de Caracas tabela [12, 5, 1, 6, 10, 20] jogos [4, 2, 0, 2, 6, 6] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Deportivo Peñarol tabela [12, 4, 2, 6, 20, 20] jogos [3, 1, 0, 2, 5, 6] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Shantonella FC tabela [11, 3, 1, 7, 18, 31] jogos [4, 0, 1, 3, 4, 11] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1183: Baruta FC tabela [11, 0, 0, 11, 4, 22] jogos [4, 0, 0, 4, 1, 12] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Madeira Club Lara tabela [14, 10, 2, 2, 40, 7] jogos [5, 4, 1, 0, 17, 2] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Yaritagua FC tabela [14, 7, 3, 4, 23, 13] jogos [5, 2, 0, 3, 8, 7] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Unión Deportiva Lara (2012) tabela [14, 7, 3, 4, 21, 13] jogos [5, 3, 1, 1, 7, 2] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Casa D'Italia (Maracaibo) tabela [14, 7, 2, 5, 18, 23] jogos [4, 1, 1, 2, 2, 5] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Deportivo Paraguaná tabela [14, 5, 2, 7, 17, 18] jogos [5, 1, 2, 2, 4, 5] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Somos Escuque tabela [14, 5, 1, 8, 14, 23] jogos [5, 3, 0, 2, 5, 5] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Atlético Palavecino tabela [14, 4, 1, 9, 13, 30] jogos [5, 2, 0, 3, 3, 11] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1291: Talentos Carabobo tabela [14, 3, 2, 9, 15, 33] jogos [4, 0, 1, 3, 1, 10] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1419: Portuguesa FC (reservas) tabela [12, 8, 3, 1, 30, 14] jogos [2, 1, 0, 1, 5, 2] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1419: Atlético Turén tabela [11, 6, 1, 4, 25, 18] jogos [3, 1, 1, 1, 4, 4] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1419: FC San Fernando (Venezuela) tabela [12, 3, 6, 3, 17, 20] jogos [3, 0, 3, 0, 3, 3] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1419: Hermandad Gallega tabela [12, 4, 3, 5, 12, 16] jogos [3, 2, 1, 0, 4, 2] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1419: Estudiantes de Aragua tabela [11, 0, 3, 8, 10, 26] jogos [3, 0, 1, 2, 1, 6] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Deportivo Táchira (reservas) tabela [14, 9, 1, 4, 39, 18] jogos [5, 4, 0, 1, 10, 5] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Politáchira tabela [14, 7, 4, 3, 27, 15] jogos [4, 1, 1, 2, 5, 6] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Junidense FC tabela [14, 7, 2, 5, 31, 23] jogos [5, 2, 0, 3, 13, 11] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Atlético Mérida tabela [14, 6, 3, 5, 20, 17] jogos [5, 1, 1, 3, 4, 7] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Academia Emeritense tabela [14, 5, 4, 5, 21, 22] jogos [5, 3, 0, 2, 9, 9] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: Tovar FC tabela [14, 5, 3, 4, 24, 29] jogos [5, 2, 1, 2, 11, 9] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: FC Academia Élite tabela [14, 5, 3, 6, 20, 26] jogos [5, 4, 1, 0, 13, 7] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:1493: FANB FC tabela [14, 1, 2, 11, 14, 46] jogos [4, 0, 0, 4, 4, 15] — faltam 10 jogo(s) do clube na página

### 2015

- Torneo de Adecuación (semestre de transição): sem campeão único; a página só tem as tabelas dos grupos, sem os jogos.
- Torneo de Adecuación: semestre de transição para o calendário anual; sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- fases só com a tabela publicada (sem os jogos): Clasificatorio Central I (wiki-es_2015:318); Clasificatorio Central II (wiki-es_2015:349); Clasificatorio Occidental (wiki-es_2015:380); Clasificatorio Occidental I (wiki-es_2015:411); Clasificatorio Occidental II (wiki-es_2015:442); Clasificatorio Oriental (wiki-es_2015:287); Nivelación Central I (wiki-es_2015:560); Nivelación Central II (wiki-es_2015:590); Nivelación Centro-Occidental (wiki-es_2015:648); Nivelación Occidental (wiki-es_2015:620); Nivelación Oriental (wiki-es_2015:530): os números delas entram na campanha da classificação

### 2016

- Fase de grupos (Apertura e Clausura) pela Wikipédia (o Apertura só com as tabelas), quadrangulares só com as tabelas (RSSSF e Wikipédia), final pela RSSSF. D-197 A (VEN3-013, 24/12/2026): classificação pela D-02 a partir das tabelas dos grupos: campeão e vice, os outros dos quadrangulares pela tabela deles e depois os eliminados na fase de grupos pela soma das tabelas publicadas de cada grupo (Apertura e Clausura); os números da fase de grupos são os das tabelas, que têm os jogos que a página não lista.
- RC5-402 (parecer de 29/12/2026): o Ureña SC B, vice, está na lista dos que foram para os Torneos Estadales da Wikipédia es de 2017 (es_2017:190) e não joga a 2017: fica vice, com a nota na classificação.
- tabela publicada x jogos — wiki-es_2016:1022: Minasoro tabela [8, 7, 0, 1, 13, 1] jogos [5, 5, 0, 0, 10, 0] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1022: Monagas SC (reservas) tabela [8, 4, 1, 3, 16, 14] jogos [6, 4, 0, 2, 14, 11] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1022: Minervén tabela [8, 4, 0, 4, 13, 15] jogos [7, 4, 0, 3, 13, 13] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1022: Deportivo Nueva Esparta tabela [8, 2, 1, 5, 7, 12] jogos [5, 0, 1, 4, 4, 10] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1022: Fundación UDC tabela [8, 1, 2, 5, 5, 12] jogos [5, 0, 1, 4, 3, 10] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1327: Atlético Guanare tabela [9, 6, 2, 1, 24, 12] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1327: Internacional Turén tabela [9, 5, 1, 3, 20, 13] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1327: Próceres FC tabela [9, 4, 1, 4, 15, 18] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1327: Unión Deportiva Lara (2012) tabela [9, 1, 1, 7, 9, 24] jogos [0, 0, 0, 0, 0, 0] — faltam 9 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1479: Yaracuy FC tabela [8, 5, 1, 2, 22, 11] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1479: Madeira Club Lara tabela [8, 5, 1, 2, 17, 9] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1479: Hermandad Gallega tabela [8, 4, 2, 2, 13, 11] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1479: Carabobo FC (reservas) tabela [8, 2, 3, 3, 8, 9] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2016:1479: Yaritagua FC tabela [8, 0, 1, 7, 6, 25] jogos [0, 0, 0, 0, 0, 0] — faltam 8 jogo(s) do clube na página
- Apertura: campanha pelas tabelas publicadas dos grupos (40 clubes; a página tem 0 jogos da fase), D-197 A
- Clausura: campanha pelas tabelas publicadas dos grupos (34 clubes; a página tem 39 jogos da fase), D-197 A
- Quadrangulares finais: campanha pelas tabelas publicadas dos grupos (8 clubes; a página tem 0 jogos da fase), D-197 A
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2017, descendidos)), mas joga a edição seguinte desta liga: Hermandad Gallega, não marcado
- rebaixados: Atlético Los Andes, Atlético Sucre CF, Centro Hispano de Aragua, Deportivo Italia (reservas), Deportivo Upata, FA San Camilo, Iutenses FC, Junidense FC, Libertad SFC, Lotería del Táchira, Perijaneros FC, Trujillanos (reservas), Unión Lara, Ureña SC (reservas), Yaddiel Sport, Yaracuyanos (reservas), Yaritagua FC (fontes: Wikipédia)

### 2017

- Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF. D-197 A (VEN3-013, 24/12/2026): classificação pela D-02 a partir das tabelas dos grupos: campeão e vice, os outros dos quadrangulares pela tabela deles e depois os eliminados na fase de grupos pela soma das tabelas publicadas de cada grupo (Apertura e Clausura); os números da fase de grupos são os das tabelas, que têm os jogos que a página não lista. Zulia FC, Yaracuy FC, Monagas SC, Deportivo La Guaira, Metropolitanos, Carabobo FC e Deportivo Anzoátegui sem o "B" são os times B (o principal jogou a 1ª ou a 2ª divisão em 2017).
- RC5-402 (parecer de 29/12/2026): o EF Profesor Mejía (19º) é rebaixado: a Wikipédia es de 2018 o escreve "Escuela Profesor Mejías" na lista dos que foram para os Torneos Estadales (es_2018:159), grafia que o cadastro não lia; não joga a 2018.
- tabela publicada x jogos — wiki-es_2017:645: Atlético Furrial tabela [8, 3, 4, 1, 12, 10] jogos [8, 2, 4, 2, 11, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:645: Monagas SC (reservas) tabela [9, 3, 3, 3, 14, 17] jogos [8, 3, 3, 2, 14, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:645: Minervén tabela [9, 2, 2, 5, 10, 15] jogos [8, 2, 2, 4, 10, 14] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:735: Deportivo Nueva Esparta tabela [8, 4, 2, 3, 14, 13] jogos [9, 4, 2, 3, 14, 13] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:825: Libertador FC tabela [8, 5, 1, 2, 17, 11] jogos [9, 5, 1, 3, 18, 14] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:825: Deportivo La Guaira (reservas) tabela [8, 4, 3, 1, 15, 8] jogos [9, 5, 3, 1, 20, 11] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:825: Pacairigua SC tabela [8, 3, 3, 2, 13, 14] jogos [7, 3, 2, 2, 10, 11] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:825: Pellícanos FC tabela [8, 1, 2, 5, 11, 20] jogos [7, 1, 1, 5, 10, 19] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:916: Unión Deportiva Lara (2012) tabela [9, 7, 2, 0, 27, 8] jogos [9, 7, 2, 0, 27, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1007: Internacional Turén tabela [10, 5, 1, 4, 21, 17] jogos [10, 6, 0, 4, 19, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1007: Policía de Lara tabela [10, 3, 1, 4, 11, 14] jogos [9, 3, 1, 5, 12, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1007: Academia José Antonio Páez tabela [8, 2, 1, 5, 8, 14] jogos [9, 3, 1, 5, 9, 16] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1173: AD El Nula tabela [9, 7, 2, 0, 18, 4] jogos [10, 8, 2, 0, 22, 5] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1173: Próceres FC tabela [9, 6, 2, 1, 20, 8] jogos [9, 6, 2, 1, 21, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1173: Universitarios de Barinas tabela [9, 1, 2, 6, 7, 15] jogos [9, 1, 2, 6, 6, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1198: Deportivo Táchira (reservas) tabela [9, 3, 4, 2, 19, 13] jogos [9, 2, 4, 3, 17, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1198: FC Academia Élite tabela [9, 4, 1, 4, 12, 14] jogos [10, 5, 1, 4, 14, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1198: Politáchira tabela [9, 1, 2, 6, 10, 23] jogos [9, 1, 2, 6, 10, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1335: EF Profesor Mejía tabela [10, 5, 2, 3, 11, 8] jogos [10, 5, 2, 3, 10, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1335: Minervén tabela [10, 4, 2, 4, 13, 16] jogos [0, 0, 0, 0, 0, 0] — faltam 10 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1425: Deportivo Anzoátegui (reservas) tabela [10, 6, 2, 2, 11, 9] jogos [9, 6, 1, 2, 10, 8] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1425: Chorrerón FC tabela [10, 4, 2, 4, 13, 11] jogos [9, 4, 1, 4, 12, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1515: Hermandad Gallega tabela [10, 2, 4, 4, 16, 16] jogos [10, 2, 4, 4, 16, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1606: Arroceros de Calabozo tabela [10, 9, 0, 1, 39, 7] jogos [9, 8, 0, 1, 32, 7] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1606: Cafetaleros de Biscucuy tabela [10, 1, 3, 6, 11, 29] jogos [9, 1, 3, 5, 11, 21] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1606: Yaracuy FC (reservas) tabela [10, 1, 1, 8, 10, 37] jogos [10, 1, 1, 8, 10, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1697: Madeira Club Lara tabela [10, 6, 3, 1, 17, 5] jogos [9, 6, 2, 1, 16, 4] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1697: Hermanos Colmenárez tabela [10, 4, 3, 3, 14, 11] jogos [8, 3, 2, 3, 10, 10] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1697: Ilusión Naranja tabela [10, 2, 3, 5, 12, 12] jogos [9, 1, 3, 5, 9, 12] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1697: Academia José Antonio Páez tabela [10, 0, 3, 7, 2, 24] jogos [8, 0, 3, 5, 2, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1788: Petroleros del Zulia tabela [12, 6, 4, 2, 28, 18] jogos [6, 4, 1, 1, 12, 6] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1788: Zulia FC (reservas) tabela [12, 6, 2, 4, 33, 21] jogos [6, 3, 1, 2, 11, 9] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1788: Atlético Rey tabela [12, 6, 2, 4, 23, 14] jogos [6, 3, 0, 3, 11, 8] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1788: Atlético Mérida tabela [12, 2, 0, 10, 7, 38] jogos [6, 1, 0, 5, 2, 13] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1848: FC Academia Élite tabela [12, 5, 1, 6, 27, 24] jogos [11, 5, 1, 5, 26, 21] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1848: Independiente La Fría tabela [12, 4, 2, 6, 15, 20] jogos [11, 3, 2, 6, 12, 19] — faltam 1 jogo(s) do clube na página
- Apertura: campanha pelas tabelas publicadas dos grupos (43 clubes; a página tem 185 jogos da fase), D-197 A
- Clausura: sem tabela publicada, entram os jogos de Minervén (reservas)
- Clausura: campanha pelas tabelas publicadas dos grupos (41 clubes; a página tem 198 jogos da fase), D-197 A
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2018, descendidos)), mas é o campeão desta edição (subiu de divisão): Madeira Club Lara, não marcado
- rebaixados das fontes não reconhecidos como clube desta edição: Tucanes de Amazonas FC (Tucanes de Amazonas, fora da edição)
- rebaixados: Chorrerón FC, Deportivo Anzoátegui (reservas), EF Profesor Mejía, Hermandad Gallega, Internacional Turén, Pacairigua SC, Policía de Lara, Sucre FC (Venezuela), Yaracuy FC (reservas) (fontes: Wikipédia)

### 2018

- Tudo pela Wikipédia em espanhol: fase de grupos (o Apertura; as tabelas do Clausura estão vazias na página), quadrangulares e final. D-197 A (VEN3-013, 24/12/2026): classificação pela D-02 a partir das tabelas dos grupos: campeão e vice, os outros dos quadrangulares pela tabela deles e depois os eliminados na fase de grupos pela soma das tabelas publicadas de cada grupo (Apertura e Clausura); os números da fase de grupos são os das tabelas, que têm os jogos que a página não lista; o Clausura fica de fora (sem jogos nem tabelas). Zulia FC, Deportivo La Guaira e Caracas FC sem o "B" são os times B.
- VEN3-002 (24/12/2026): a final é Alianza Monay 2-1 Ciudad Vinotinto (25/11/2018) e Ciudad Vinotinto 1-2 Alianza Monay (02/12/2018), pela Wikipédia es (seção Final), com os placares da lista da RSSSF (venez3champ: "2018 Alianza Monay 2-1 2-1 Ciudad Vinotinto"). A página da RSSSF da temporada (venez2018, linhas 876-882) repete a final de 2017 (Madeira Club Lara x Atlético Furrial) e fica de fora.
- tabela publicada x jogos — wiki-es_2018:688: Ciudad Vinotinto tabela [5, 3, 2, 0, 7, 0] jogos [4, 2, 2, 0, 3, 0] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:688: Fundación UDC tabela [5, 0, 2, 3, 4, 10] jogos [4, 0, 2, 2, 4, 6] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:996: Minasoro tabela [5, 4, 1, 0, 7, 1] jogos [5, 4, 1, 0, 9, 1] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:996: Minervén tabela [5, 2, 1, 2, 7, 6] jogos [4, 1, 1, 2, 5, 5] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:996: Atlético de Roscio tabela [5, 1, 0, 4, 4, 9] jogos [4, 1, 0, 3, 3, 7] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1309: Unión Deportiva Lara (2012) tabela [7, 7, 0, 0, 13, 1] jogos [8, 7, 1, 0, 14, 2] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1309: Casa Portuguesa de Aragua tabela [9, 3, 1, 5, 13, 8] jogos [9, 3, 1, 5, 14, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:1309: Academia Nuevo Horizonte tabela [4, 1, 0, 3, 2, 8] jogos [5, 2, 0, 3, 4, 8] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1309: Catia FC tabela [5, 0, 2, 3, 2, 11] jogos [6, 1, 2, 3, 4, 11] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1309: Pellícanos FC tabela [7, 0, 1, 6, 4, 25] jogos [8, 0, 1, 7, 5, 30] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1799: Arroceros de Calabozo tabela [5, 4, 1, 0, 10, 5] jogos [4, 3, 1, 0, 9, 5] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1799: Amazonas FC (Venezuela) tabela [4, 3, 0, 1, 6, 2] jogos [4, 4, 0, 0, 9, 1] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:1799: Deportivo La Guaira (reservas) tabela [5, 3, 0, 2, 11, 8] jogos [6, 4, 0, 2, 15, 10] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:1799: Ortiz FC tabela [4, 0, 0, 4, 4, 11] jogos [6, 0, 0, 6, 6, 18] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Próceres FC tabela [9, 6, 2, 1, 21, 10] jogos [5, 4, 1, 0, 15, 6] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Lanceros de Ospino tabela [7, 3, 3, 1, 11, 6] jogos [5, 2, 3, 0, 9, 5] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Zamora FC (reservas) tabela [9, 5, 1, 3, 10, 5] jogos [5, 2, 0, 3, 9, 7] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Cafetaleros de Biscucuy tabela [7, 3, 2, 2, 6, 7] jogos [4, 1, 2, 1, 4, 6] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Real Vigía tabela [7, 2, 0, 5, 3, 12] jogos [5, 1, 0, 4, 3, 12] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2129: Atlético Mérida tabela [7, 0, 2, 5, 2, 13] jogos [4, 0, 2, 2, 2, 6] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2457: Atlético Guanare tabela [4, 2, 1, 1, 9, 4] jogos [5, 3, 1, 1, 13, 4] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2457: Academia Emeritense tabela [4, 2, 1, 1, 8, 4] jogos [5, 2, 1, 2, 8, 8] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2457: Deportivo Coromotano tabela [4, 0, 3, 1, 5, 6] jogos [4, 0, 4, 0, 5, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:2457: Agua Dulce FC tabela [5, 2, 1, 3, 9, 17] jogos [5, 0, 2, 3, 8, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:2745: Alianza Monay tabela [5, 4, 1, 0, 16, 5] jogos [6, 4, 2, 0, 17, 6] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2745: FC Academia Élite tabela [5, 3, 1, 1, 7, 5] jogos [5, 4, 1, 0, 10, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:2745: Ilusión Naranja tabela [5, 3, 0, 2, 14, 5] jogos [6, 3, 1, 2, 15, 6] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2745: Atlético Rey tabela [5, 2, 0, 3, 9, 12] jogos [6, 2, 0, 4, 10, 16] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:2745: Independiente La Fría tabela [5, 1, 0, 4, 7, 15] jogos [6, 1, 0, 5, 11, 19] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: AD El Nula tabela [5, 4, 1, 0, 13, 2] jogos [6, 4, 2, 0, 14, 3] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: Zulia FC (reservas) tabela [5, 3, 0, 2, 11, 7] jogos [7, 3, 1, 3, 12, 10] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: Petroleros del Zulia tabela [5, 3, 0, 2, 6, 9] jogos [8, 4, 0, 4, 10, 14] — sobram 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: FC El Piñal tabela [5, 1, 2, 2, 4, 4] jogos [6, 2, 2, 2, 6, 5] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: Deportivo Táchira (reservas) tabela [5, 1, 2, 2, 4, 6] jogos [9, 4, 2, 3, 16, 10] — sobram 4 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:3070: San Lorenzo FC (Venezuela) tabela [5, 0, 1, 4, 3, 13] jogos [6, 0, 1, 5, 4, 20] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2018:6002: Atlético Portuguesa tabela [6, 2, 3, 1, 6, 2] jogos [6, 2, 3, 1, 7, 3] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:6169: Deportivo La Guaira (reservas) tabela [6, 2, 2, 0, 7, 4] jogos [6, 3, 2, 1, 11, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:6169: Caracas FC (reservas) tabela [6, 1, 2, 1, 7, 6] jogos [6, 1, 3, 2, 9, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2018:6169: Minasoro tabela [6, 1, 2, 1, 5, 6] jogos [6, 1, 3, 2, 6, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- Apertura: campanha pelas tabelas publicadas dos grupos (48 clubes; a página tem 132 jogos da fase), D-197 A
- Clausura: campanha pelas tabelas publicadas dos grupos (0 clubes; a página tem 0 jogos da fase), D-197 A

### 2019

- A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; a RSSSF só dá a final (Fundación Lara Deportiva x Minervén).
- VEN3-007 (24/12/2026): a "Fundación Lara Deportiva" campeã é o Barquisimeto SC, o ex-Academia Rey (Wikipédia es "Barquisimeto Sport Club": o time sênior começou em 2019 na Tercera com o nome de Fundación Lara Deportiva e foi campeão no primeiro ano). A lista da Wikipédia ("Academia Rey") e a RSSSF dão o mesmo clube.

### 2023

- A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da RSSSF.

### 2024

- A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da RSSSF.
- VEN3-005 (24/12/2026): nas quartas, o adversário do Catia FC é o Parcell FC, não o Minet FC (erro da RSSSF; Wikipédia es da temporada, chave da Ronda Final).

### 2026

- Só o campeão e o vice, pela lista do artigo "Tercera División de Venezuela" da Wikipédia em espanhol (sem página da temporada; a lista da RSSSF vai até 2024). A mesma lista repete em 2025 o campeão e o vice de 2024 (Parcell e Guárico): 2025 fica de fora.
- só o campeão e o vice (lista do artigo "Tercera División de Venezuela" da Wikipédia em espanhol; a lista da RSSSF vai até 2024 e não há página da temporada)

