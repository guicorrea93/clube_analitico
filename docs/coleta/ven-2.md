# 2ª divisão venezuelana (Segunda División, Liga FUTVE 2) — coleta de dados

Gerado por `python coleta/ven-2/importar.py`. Pacote em `data/coleta/ven-2/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 2º nível de cada época, de 1944 a 2026. **Edições:** 48: a Segunda División amadora de 1944 (RSSSF, venez43.html: só o campeão, La Salle); 1962 (o Unión Deportiva Canarias, campeão pela Wikipédia em espanhol, sem outra fonte); de 1979 (a primeira edição profissional) a 2024, uma por título da lista de campeões da RSSSF (`venez2champ.html`; 1983, 1995/96 e 1999/00 sem torneio); 2025 e 2026 pela Wikipédia em espanhol (D-30). A Wikipédia dá o Llaneros de Guanare campeão de 1995/96, mas o Llaneros jogou a 1ª divisão naquela temporada (venez96.html da RSSSF): fica a lista da RSSSF. Os torneios do ano (Apertura e Clausura) são fases da edição anual, com o nome no prefixo da fase ("Apertura: Final").

**Edições sem jogos (21):** 1944 a 1998/99: o campeão e o vice da lista; 1991/92 a 1993/94 com as tabelas da RSSSF.

**Fora do escopo:** a Segunda División B e os Aspirantes (o 3º nível) e as séries que misturam os últimos da 2ª com os primeiros da 3ª ("Torneo de Ascenso y Permanencia" de 2005/06; "Serie/Torneo de Promoción y Permanencia" e "Permanencia" de 2012/13 a 2015), como os playoffs contra a 3ª divisão da 2ª argentina.

**Times reservas:** os times B dos clubes da 1ª (Caracas FC B, Deportivo Táchira B, Mineros de Guayana B...) entram como clube à parte, "<clube> (reservas)", como na 2ª divisão argentina e na colombiana; o nome sem o "B" numa temporada em que o time principal jogava a 1ª (conferido no pacote da ven-1) também é o time B.

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/ven-1/rsssf/`): base de jogos de 2000/01 a 2010/11, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). Wikipédia em espanhol (páginas "Segunda División de Venezuela <ano>", `data/coleta/ven-2/wikipedia/`): jogos e tabelas de 2011/12 a 2026; a ficha de cada página é a segunda fonte do campeão e do vice. A ESPN e o ogol não têm a 2ª divisão venezuelana.

**Clubes:** a identidade segue a da ven-1 (`coleta/ven-1/clubes_ven.py`): nome novo na mesma cidade é o mesmo clube; licença comprada ou mudança de cidade é outro clube (detalhe em `coleta/ven-2/clubes_ven2.py`).

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Salle | - |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Deportiva Canarias | - |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Falcón FC (Venezuela) | - |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Falcón FC (Venezuela) | - |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlético San Cristóbal | - |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Mineros de Guayana | - |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Caracas FC | - |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | CS Marítimo | - |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad de Los Andes | - |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Pepeganga Margarita | - |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Galicia | - |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Trujillanos | - |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Valencia FC | - |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Salineros de Araya | - |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Galicia | RSSSF (venez92) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Vigía FC | RSSSF (venez93) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Deportiva Lara | RSSSF (venez94) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad de Los Andes | - |
| 1996/97 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nacional Táchira | - |
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nueva Cádiz | - |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Llaneros de Guanare | - |
| 2000/01 | 9 | 72 (72) | 251 | 0 | 1 / 0 | Deportivo Galicia | RSSSF (venez01) |
| 2001/02 | 10 | 125 (125) | 362 | 0 | 4 / 0 | Zulianos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002/03 | 12 | 125 (125) | 297 | 73 | 4 / 0 | Unión Atlético El Vigía | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003/04 | 13 | 155 (155) | 467 | 321 | 4 / 0 | UD Marítimo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004/05 | 11 | 224 (224) | 638 | 569 | 2 / 0 | Aragua FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005/06 | 16 | 205 (205) | 559 | 555 | 3 / 0 | Portuguesa FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006/07 | 16 | 219 (219) | 620 | 620 | 3 / 0 | Atlético El Vigía | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007/08 | 12 | 181 (181) | 569 | 531 | 1 / 5 | Zulia FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008/09 | 16 | 226 (226) | 635 | 0 | 2 / 0 | Unión Atlético Trujillo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009/10 | 17 | 257 (256) | 773 | 0 | 2 / 0 | Atlético Venezuela | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010/11 | 20 | 317 (317) | 933 | 0 | 2 / 0 | Llaneros de Guanare | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 24 | 256 (256) | 673 | 0 | 0 / 3 | Atlético Venezuela | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 20 | 269 (269) | 768 | 0 | 0 / 3 | Tucanes de Amazonas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 20 | 270 (270) | 687 | 0 | 1 / 2 | Portuguesa FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014/15 | 19 | 251 (251) | 728 | 0 | 0 / 3 | Ureña SC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 18 | 30 (30) | 87 | 0 | 3 / 1 | Monagas SC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 24 | 26 (26) | 76 | 0 | 4 / 1 | Metropolitanos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 24 | 98 (98) | 242 | 0 | 5 / 3 | Estudiantes de Caracas SC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 21 | 2 (2) | 4 | 0 | 2 / 0 | Llaneros de Guanare | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 20 | 2 (2) | 8 | 0 | 6 / 0 | Yaracuyanos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 12 | 65 (65) | 149 | 0 | 0 / 0 | Hermanos Colmenárez | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 18 | 161 (161) | 390 | 0 | 3 / 0 | Titanes FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 20 | 210 (210) | 465 | 0 | 4 / 0 | Angostura FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 16 | 254 (254) | 579 | 0 | 2 / 2 | Ureña SC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 16 | 14 (14) | 22 | 0 | 2 / 0 | Yaracuyanos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 16 | 14 (14) | 28 | 0 | 2 / 0 | Trujillanos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 17 | 267 (267) | 714 | 0 | 1 / 1 | Barquisimeto SC | calculada (fase regular pela tabela oficial da Liga FUTVE, as outras fases pelos jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1944

- Era amadora: a página da RSSSF de 1943/44 (venez43.html) diz só "Segunda División 1944 — Champions: La Salle". Entra pelo escopo A (o 2º nível de cada época).
- era amadora: a RSSSF (venez43.html) só dá o campeão, La Salle

### 1962

- O Unión Deportiva Canarias campeão vem só do historial do artigo "Segunda División de Venezuela" da Wikipédia em espanhol (sem vice, sem página da temporada); a lista da RSSSF começa em 1979 ("the 1979 edition was the first"). Entra pelo escopo A, com a fonte única anotada.
- campeão pela Wikipédia em espanhol (historial do artigo "Segunda División de Venezuela"), sem outra fonte; a lista da RSSSF começa em 1979

### 1979

- A RSSSF (venez79.html) dá os 8 participantes e só o primeiro jogo (Aragua FC 1-1 "Lara", sem dizer se é o Endeca-Lara ou o Polisport-Lara): o jogo fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- primeira edição profissional (RSSSF); só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1980

- O vice é o Unión Deportiva Valera na lista da RSSSF; a Wikipédia em espanhol dá a Unión Deportiva Lara: fica a RSSSF. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1981

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1982

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1984

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1985

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1986

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1986/87

- VEN2-023 (D-129 A, 16/12/2026): o Peninsulares de Araya (vice) e o Salineros de Araya (campeão de 1990/91) seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta).
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1987/88

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1988/89

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1989/90

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1990/91

- VEN2-023 (D-129 A, 16/12/2026): o Salineros de Araya (campeão) e o Peninsulares de Araya (vice de 1986/87) seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta).
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1991/92

- Só a tabela da liguilla final e o desempate do 2º lugar (Llaneros x UD Falcón) na RSSSF (venez92.html).
- só a tabela da liguilla final e o desempate do 2º lugar (RSSSF)

### 1992/93

- Só as tabelas da primeira fase e da fase final (venez93.html).
- VEN2-009 (D-127 A, 16/12/2026): o El Vigía FC (campeão) e o Unión Atlético El Vigía (campeão de 2002/03) seguem separados até uma 2ª fonte; o Atlético El Vigía (2006/07 em diante) comprou outra licença (RSSSF venez07). Na ven-copa, o "El Vigía" de 2014 em diante passou a ser o Atlético El Vigía, como na ven-1 e na ven-2.
- só as tabelas da primeira fase e da fase final (RSSSF)

### 1993/94

- Só as tabelas do Torneo Apertura (com jogos não disputados) e do Torneo Oficial (venez94.html).
- só as tabelas do Torneo Apertura e do Torneo Oficial (RSSSF)

### 1994/95

- A página da RSSSF de 1994/95 traz o "Torneo Ascenso y Permanencia", que mistura clubes da 1ª e da 2ª divisão (a final ULA x Atlético Zamora é a do título da lista): fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1996/97

- O "Torneo de Promoción 1997" da página da RSSSF mistura clubes da 1ª e da 2ª divisão (o Nacional Táchira, campeão da lista, ganhou o triangular): fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1997/98

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 1998/99

- só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes

### 2000/01

- sem ocorrências

### 2001/02

- sem ocorrências

### 2002/03

- artilheiro José Morr (12) jogou por Unión Lara e Portuguesa FC na temporada (ficha da Wikipédia); o artilheiros.csv leva o primeiro
- decidido fora de campo — Portuguesa FC Llaneros de Guanare (2002-10-06): awarded 0-2, forfait
- não jogado — UD Marítimo Universidad Central (2002-11-07)
- não jogado — Aragua FC UD Aragua de Maturín (2002-11-17)
- não jogado — Unión Lara Aragua FC (2002-12-08)
- não jogado — Universidad Central UD Aragua de Maturín (2002-12-08)
- não jogado — Caracas FC (reservas) UD Marítimo (2002-12-08)
- não jogado — Portuguesa FC Atlético El Piñal (2002-12-08)
- não jogado — Unión Lara Llaneros de Guanare (s/d)

### 2003/04

- VEN2-015 (parte 3b): a "Final" de dezembro de 2003 (venez04:826, UD Marítimo x Unión Lara FC, "Apertura winners: UD Marítimo") é a final do Torneo Apertura: fase "Apertura: Final"; a "Final" do ano é a de maio de 2004 ("Final 2003-04", UD Marítimo x Deportivo Anzoátegui).
- artilheiro José Felix Gutierrez (26) jogou por Deportivo Anzoátegui e Unión Lara na temporada (ficha da Wikipédia); o artilheiros.csv leva o primeiro
- não jogado — Llaneros de Guanare Nacional Táchira (2003-09-14)
- abandonado/suspenso, sem valer — Universidad Central Unión Lara (2003-10-11): abandoned at 1-1 in 45'
- decidido fora de campo — Portuguesa FC UD Aragua de Maturín (2003-11-23): awarded 2-0, Aragua Maturín dns
- decidido fora de campo — Atlético Zamora Deportivo Anzoátegui (2003-12-03): awarded 0-2, Zamora bankrupt
- decidido fora de campo — UD Marítimo UD Aragua de Maturín (2003-11-26): awarded 2-0, forfeit
- decidido fora de campo — Universidad Central UD Aragua de Maturín (2003-11-29): awarded 2-0, forfeit

### 2004/05

- Os "Aspirantes 2004-05 (Third Level)" da página (linha 1401 em diante) são o 3º nível: ficam de fora. A tabela do Clausura (venez05:1033) dá 20 jogos ao Aragua FC e ao Deportivo Maracaibo, que têm 22 na página (a final do Clausura): a tabela é só da fase de pontos.
- VEN2-015 (parte 3b): a 1ª fase se chama "Ascenso" na página, mas é o Torneo Apertura ("Apertura Champions: Deportivo Maracaibo", venez05:1026): fase "Apertura"; a final do ano ("Ascenso Final 2004-05", Aragua FC 2-0 e 3-2 Deportivo Maracaibo, 08 e 14/05/2005) é a fase "Final" (antes ficava na 22ª rodada do Clausura).
- artilheiro Jhonny Carneiro (27) jogou por Deportivo Anzoátegui e Deportivo Maracaibo na temporada (ficha da Wikipédia); o artilheiros.csv leva o primeiro

### 2005/06

- O "Torneo de Ascenso y Permanencia" (venez06, linha 1295 em diante) junta os últimos da 2ª divisão com os primeiros dos Aspirantes (3º nível): fica de fora (como os playoffs contra a 3ª divisão da 2ª argentina). O "Trujillanos FC" desta temporada é o time B (o Trujillanos jogou a 1ª divisão).
- VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura ("Championship Zone", 10 clubes, venez06:1009): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do Apertura (UPEL Nacional x Deportivo Galicia) não passa mais à frente.
- VEN2-004 (parecer de 29/12/2026): o Unión Atlético El Vigía e o Hermandad Gallega são rebaixados: "Relegated" no Torneo de Ascenso y Permanencia (RSSSF venez06:1400, grupo 1, e venez06:1496, grupo 2), que fica de fora da edição; nenhum dos dois joga a 2006/07. O UCV FC, também "Relegated" no grupo 2, veio do 3º nível e não está na edição.
- decidido fora de campo — Deportivo Galicia Deportivo Anzoátegui (2005-10-16): awarded 2-0, Anzoátegui dns
- decidido fora de campo — Nueva Cádiz Deportivo Anzoátegui (2005-11-27): awarded 0-2
- não jogado — Portuguesa FC Atlético Zamora (2006-03-19): annulled; originally 2-1,

### 2006/07

- VEN2-015 (parte 3b): a "Final" de 29/11/2006 ("Apertura Final", venez07:1040, Deportivo Anzoátegui 2-1 Llaneros) é a final do Apertura: fase "Apertura: Final". VEN2-022: os grupos da 1ª fase com o nome da página ("Centro-Occidental" e "Centro-Oriental"; antes "A" e "B").
- VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura (a última fase de liga, 10 clubes, venez07:1061): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do Apertura não passa mais à frente.
- VEN2-016 (D-75, parte 3b): o artilheiro (22 gols) fica com a grafia da ficha da Wikipédia, "Zamir Valoyes" (o nome do jogador colombiano); a RSSSF escreve "Samir Baloyes" na lista (venez07:1358) e nos gols.

### 2007/08

- Os jogos do América FC (a EF San Tomé levada a Barcelona) e do Caracas FC B com W.O. contam na tabela da RSSSF de outro jeito (sem o jogo ou com os gols do campo); as outras linhas que não fecham são de 1 gol ou de um resultado entre a tabela e os jogos da página: a tabela da RSSSF não bate com os resultados da própria página (sem outra fonte com os jogos).
- tabela publicada x jogos — venez08:1106: Policía de Lara tabela [16, 9, 3, 4, 22, 21] jogos [16, 8, 4, 4, 20, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1106: UCLA FC tabela [16, 5, 4, 7, 20, 25] jogos [16, 6, 3, 7, 22, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1106: Unión Atlético Trujillo tabela [16, 4, 5, 7, 23, 25] jogos [16, 3, 5, 8, 21, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1116: Minervén tabela [16, 3, 7, 6, 25, 24] jogos [16, 4, 7, 5, 28, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1448: Minervén tabela [14, 8, 4, 2, 37, 15] jogos [15, 9, 4, 2, 40, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — venez08:1448: Caracas FC (reservas) tabela [14, 7, 3, 4, 26, 24] jogos [13, 7, 3, 3, 26, 21] — a diferença vem de Caracas FC (reservas) x SD Centro Ítalo (2008-01-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — venez08:1448: SD Centro Ítalo tabela [14, 6, 4, 4, 25, 19] jogos [13, 5, 4, 4, 22, 19] — a diferença vem de Caracas FC (reservas) x SD Centro Ítalo (2008-01-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — venez08:1743: Policía de Lara tabela [31, 20, 5, 6, 53, 40] jogos [31, 19, 6, 6, 51, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1743: Unión Atlético Trujillo tabela [31, 9, 7, 15, 44, 49] jogos [31, 8, 7, 16, 42, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1743: UCLA FC tabela [31, 6, 9, 16, 32, 57] jogos [31, 7, 8, 16, 34, 58] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — venez08:1752: Caracas FC (reservas) tabela [30, 13, 8, 9, 51, 44] jogos [29, 13, 8, 8, 51, 41] — a diferença vem de Caracas FC (reservas) x América FC (Venezuela) (2007-11-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — venez08:1752: SD Centro Ítalo tabela [30, 12, 9, 9, 64, 48] jogos [29, 11, 9, 9, 61, 48] — a diferença vem de Caracas FC (reservas) x SD Centro Ítalo (2008-01-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — venez08:1752: Minervén tabela [30, 11, 11, 8, 62, 39] jogos [31, 13, 11, 7, 68, 37] — a diferença vem de Minervén x América FC (Venezuela) (2008-01-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — venez08:1752: América FC (Venezuela) tabela [16, 0, 1, 15, 8, 55] jogos [17, 0, 1, 16, 8, 58] — a diferença vem de Caracas FC (reservas) x América FC (Venezuela) (2007-11-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: RSSSF x Wikipédia: América FC (Venezuela) só na RSSSF (nota da tabela publicada ("Relegated")); marcado (não joga a edição seguinte)
- rebaixados das fontes não reconhecidos como clube desta edição: América
- rebaixados: América FC (Venezuela), Atlético Turén (fontes: RSSSF; Wikipédia e RSSSF)
- artilheiro da ficha da Wikipédia (Phillipe Estévez, 18 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)
- decidido fora de campo — América FC (Venezuela) Atlético PDVSA Gas (2007-10-21): in San Tomé; awarded 0-3,
- abandonado/suspenso, sem valer — Atlético PDVSA Gas Zulia FC (2007-10-27): abandoned at 0-0 in 26'
- decidido fora de campo — Caracas FC (reservas) América FC (Venezuela) (2007-11-03): awarded 3-0, America dns
- decidido fora de campo — Minervén América FC (Venezuela) (2008-01-20): awarded 3-0, America dns;
- anulado — Caracas FC (reservas) 0-3 SD Centro Ítalo (2008-01-20): annulled, América withdrew]
- não jogado — América FC (Venezuela) Atlético PDVSA Gas (2008-01-27)
- não jogado — América FC (Venezuela) UCLA FC (2008-02-09)
- decidido fora de campo — SD Centro Ítalo Atlético Turén (2008-04-05): awarded 3-0, Turén dns

### 2008/09

- rebaixados: Baralt FC, UCLA FC (fontes: Wikipédia e RSSSF)

### 2009/10

- rebaixado nas fontes (Wikipédia (es_2009-10, "descienden")), mas joga a edição seguinte desta liga: Fundación Cesarger, não marcado
- rebaixado nas fontes (ficha da Wikipédia (es_2009-10)), mas joga a edição seguinte desta liga: Unión Atlético San Antonio, não marcado
- rebaixados: Atlético Nacional (Venezuela), Hermandad Gallega (fontes: Wikipédia)
- decidido fora de campo — Unión Atlético San Antonio Caroní FC (2009-09-26): awarded 0-3, originally 1-0
- decidido fora de campo — Deportivo San Antonio Unión Atlético Piar (2009-11-07): awarded 3-0, Piar showed
- decidido fora de campo — Deportivo San Antonio Unión Atlético Maracaibo (2009-11-21): awarded 3-0
- não jogado — Unión Atlético San Antonio Universidad Central (2009-12-12)
- decidido fora de campo — Estrella Roja Atlético Venezuela (2010-01-23): awarded 0-3, originally 2-1
- decidido fora de campo — Tucanes de Amazonas Atlético Nacional (Venezuela) (2010-04-11): awarded 3-0, Atl. Nacional dns

### 2010/11

- A página da RSSSF de 2010/11 só tem o Torneo Apertura (o Clausura e a final ficam só no título): o Clausura e o quadrangular final ("Serie Final", campeão Llaneros de Guanare) vêm da Wikipédia em espanhol. Na matriz do Clausura há jogos sem placar ("PC"), que ficam de fora.
- Apertura pela RSSSF; Clausura e quadrangular final ("Serie Final") pela Wikipédia em espanhol
- corrigido — Tucanes de Amazonas x Angostura FC (2011-05-29): VEN2-014: data da 3.ª jornada (29/05/2011); a página repete a da 2.ª (22/05), dia em que os dois clubes já têm outro jogo
- corrigido — Angostura FC x Tucanes de Amazonas (2011-06-05): VEN2-014: data da 4.ª jornada (05/06/2011); a página repete a da 1.ª (15/05), dia em que os dois clubes já têm outro jogo
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2011-12, descendidos)), mas joga a edição seguinte desta liga: Deportivo San Antonio, não marcado
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2011-12, descendidos)), mas joga a edição seguinte desta liga: Estrella Roja, não marcado
- rebaixado nas fontes (Wikipédia (es_2010-11, "descienden")), mas joga a edição seguinte desta liga: UA Aragua, não marcado
- rebaixados: Unión Atlético Maracaibo, Unión Atlético Piar (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (Ever Espinoza, 30 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)
- decidido fora de campo — Unión Atlético Piar Estrella Roja (2010-09-19): awarded 3-0, Estrella Roja dns
- decidido fora de campo — Tucanes de Amazonas Fundación Cesarger (2010-10-02): awarded 3-0
- decidido fora de campo — SD Centro Ítalo Unión Atlético Piar (2010-10-15): awarded 3-0, UA Piar dns

### 2011/12

- Diferenças de gols em 5 linhas do Apertura: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_2011-12:349: Deportivo San Antonio tabela [14, 8, 3, 3, 14, 11] jogos [14, 8, 3, 3, 15, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:349: Ureña SC tabela [14, 7, 5, 2, 20, 10] jogos [13, 6, 5, 2, 19, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2011-12:349: Deportivo Táchira (reservas) tabela [14, 5, 5, 4, 15, 13] jogos [14, 5, 5, 4, 16, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:349: Atlético Socopó tabela [14, 0, 1, 13, 8, 36] jogos [13, 0, 1, 12, 7, 33] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2011-12:487: Arroceros de Calabozo tabela [14, 5, 3, 6, 20, 25] jogos [14, 5, 3, 6, 21, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:877: Angostura FC tabela [18, 9, 2, 7, 28, 21] jogos [18, 9, 1, 8, 27, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:877: SC Guaraní (Venezuela) tabela [18, 6, 8, 4, 27, 25] jogos [18, 6, 8, 4, 26, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2011-12:877: Lotería del Táchira tabela [18, 5, 6, 7, 28, 30] jogos [18, 6, 5, 7, 28, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela wiki-es_2011-12:877, Atlético Venezuela: RC5-403: a página dá 18 jogos com 13 vitórias, 6 empates e 0 derrotas (19 jogos); os 42 pontos (12 x 3 + 6), os 18 jogos e os jogos do Clausura no pacote (12-6-0, 31-11) fecham com 12 vitórias
- rebaixado nas fontes (Wikipédia (es_2011-12, "descienden")), mas joga a edição seguinte desta liga: Arroceros de Calabozo, não marcado
- rebaixado nas fontes (Wikipédia da temporada seguinte (es_2012-13, descendidos)), mas joga a edição seguinte desta liga: Deportivo Táchira (reservas), não marcado
- rebaixados: Atlético Socopó, Caroní FC, Deportivo Anzoátegui (reservas), Fundación Cesarger, Minasoro, Real Bolívar, UA Aragua (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (Julián Marulanda, 18 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2012/13

- A "Serie de Promoción y Permanencia" (os últimos da 2ª com os primeiros da Segunda División B, o 3º nível) fica de fora. O "Mineros de Guayana" da Serie de Ascenso é o time B (o Mineros jogou a 1ª). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_2012-13:360: Deportivo Metropolitano tabela [18, 9, 4, 5, 26, 20] jogos [18, 9, 4, 5, 25, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:360: Policía de Lara tabela [18, 8, 3, 7, 23, 25] jogos [18, 8, 3, 7, 24, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:360: Deportivo San Antonio tabela [18, 8, 4, 6, 25, 21] jogos [18, 8, 4, 6, 25, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:360: Universidad de Los Andes tabela [18, 4, 6, 8, 23, 31] jogos [18, 4, 6, 8, 23, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:549: Tucanes de Amazonas tabela [17, 8, 4, 5, 22, 16] jogos [17, 8, 4, 5, 21, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:549: Angostura FC tabela [18, 5, 6, 7, 33, 37] jogos [18, 5, 6, 7, 33, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:1201: Caracas FC (reservas) tabela [18, 8, 6, 4, 25, 20] jogos [18, 8, 6, 4, 24, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:1201: Deportivo Metropolitano tabela [18, 8, 5, 5, 20, 14] jogos [18, 8, 5, 5, 19, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:1201: Mineros de Guayana (reservas) tabela [18, 5, 6, 7, 22, 23] jogos [18, 5, 6, 7, 21, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012-13:1201: Atlético Miranda tabela [18, 5, 3, 10, 25, 34] jogos [18, 5, 3, 10, 24, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Deportivo Táchira (reservas), Estrella Roja, Monagas SC (reservas) (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (Alfredo Padilla, 15 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2013/14

- A "Serie de Promoción y Permanencia" fica de fora (como em 2012/13). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_2013-14:571: Metropolitanos tabela [18, 9, 5, 4, 29, 16] jogos [18, 9, 5, 4, 30, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:571: Guatire FC tabela [18, 7, 7, 4, 23, 15] jogos [18, 7, 7, 4, 22, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:571: Real Anzoátegui tabela [18, 5, 4, 9, 20, 32] jogos [18, 5, 4, 9, 21, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:571: Estudiantes de Caroní tabela [18, 5, 3, 10, 22, 39] jogos [18, 5, 3, 10, 21, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1288: Metropolitanos tabela [18, 10, 4, 4, 36, 14] jogos [18, 9, 4, 5, 36, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013-14:1288: SC Guaraní (Venezuela) tabela [18, 7, 4, 7, 27, 19] jogos [18, 8, 4, 6, 30, 20] — a outra tabela publicada (wiki-es_2013-14) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2013-14:1288: Angostura FC tabela [18, 5, 6, 7, 19, 28] jogos [18, 5, 6, 7, 19, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Caracas FC (reservas), Deportivo San Antonio, Estudiantes de Caroní, Real Anzoátegui, Universidad de Los Andes (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (Víctor Rentería, 16 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2014/15

- O "Torneo de Promoción y Permanencia 2015" fica de fora (como em 2012/13). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos); faltam na página 2 jogos do grupo Centro-Occidental (Atlético Socopó e Policía de Lara).
- tabela publicada x jogos — wiki-es_2014-15:371: Atlético Socopó tabela [16, 10, 3, 3, 23, 10] jogos [15, 9, 3, 3, 22, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:371: Ureña SC tabela [16, 8, 2, 6, 19, 19] jogos [16, 8, 2, 6, 20, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:371: Policía de Lara tabela [16, 5, 7, 4, 22, 17] jogos [15, 5, 7, 3, 21, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2014-15:371: Atlético El Vigía tabela [16, 7, 1, 8, 25, 31] jogos [16, 7, 1, 8, 25, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:532: Monagas SC tabela [18, 9, 4, 5, 23, 17] jogos [18, 9, 4, 5, 24, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:532: Angostura FC tabela [18, 7, 4, 7, 20, 21] jogos [18, 7, 4, 7, 21, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:1263: Estudiantes de Caracas SC tabela [18, 11, 3, 4, 32, 14] jogos [18, 10, 3, 5, 30, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014-15:1263: Diamantes de Guayana tabela [18, 6, 4, 8, 23, 32] jogos [18, 7, 4, 7, 25, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela wiki-es_2014-15:371, Atlético El Vigía: RC5-403: a página dá 16 jogos com 7 vitórias, 1 empate e 6 derrotas (14 jogos); os 22 pontos (7 x 3 + 1), os 16 jogos de cada clube do grupo (9 clubes, 2 turnos) e os 16 jogos do pacote (7-1-8) fecham com 8 derrotas; os gols contra (31 na página, 35 nos jogos) ficam como a página dá
- rebaixados: Carabobo FC (reservas), Deportivo Anzoátegui (reservas), Unión Lara, Zamora FC (reservas) (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (José Guerra, 24 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2015

- Torneo de Adecuación: a fase de grupos só tem as tabelas na Wikipédia (os números delas entram na campanha); os jogos são os da Serie de Ascenso. A "Permanencia" (playoff com a Segunda B) fica de fora.
- VEN2-024 (D-128 A, 16/12/2026): o Torneo de Adecuación conta título na 2ª divisão (Monagas SC campeão, Deportivo JBL Zulia vice): a lista da RSSSF, a Wikipédia em espanhol e a em inglês contam, e o torneio deu acesso; a D-47 (a Adecuación 2015 sem título) vale só para a 1ª divisão.
- VEN2-021 (parte 3b): a tabela da Serie de Ascenso (es_2015:492) agora é lida: Monagas SC 25, Deportivo JBL Zulia 17 (saldo +7) e UCV 17 (+4); o JBL é o vice e foi ao playoff de promoção contra o penúltimo da 1ª. Os jogos da página dão 18 pontos à UCV: a diferença é o Atlético Socopó 1-1 UCV de 14/11/2015 (es_2015:894), que a tabela conta como vitória de 1-0 do Socopó (fecham as duas linhas; sem outra fonte com os jogos, fica o placar da lista): a ordem fica JBL 2º (vice da lista e da tabela) e UCV 3º. O playoff do JBL não está na página nem na ven-1.
- Torneo de Adecuación: semestre de transição para o calendário anual
- tabela publicada x jogos — wiki-es_2015:492: Universidad Central tabela [10, 5, 2, 3, 15, 11] jogos [10, 5, 3, 2, 16, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2015:492: Atlético Socopó tabela [10, 4, 2, 4, 11, 12] jogos [10, 3, 3, 4, 11, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- fases só com a tabela publicada (sem os jogos): Primeira fase Central (wiki-es_2015:279); Primeira fase Occidental (wiki-es_2015:309); Primeira fase Oriental (wiki-es_2015:249): os números delas entram na campanha da classificação
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Guanare (Atlético Guanare, fora da edição); Carabobo FC B (Carabobo FC (reservas), fora da edição); Deportivo Táchira B (Deportivo Táchira (reservas), fora da edição); Fundación UDC; Madeira Club Lara; Politáchira FC
- artilheiro da ficha da Wikipédia (Richard Celis, 13 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2016

- A fase de grupos só tem a tabela na Wikipédia; os jogos são os dos quadrangulares finais e da final.
- VEN2-005 (parte 3b): a fase de grupos vai pela "Tabla acumulada 2016" de cada grupo (Apertura + Clausura, 28 jogos; Occidental, Central e Oriental, 24 clubes; antes não era lida e a classificação tinha só os 8 dos quadrangulares); a tabela geral de 24 clubes da mesma seção repete as três e fica de fora.
- tabela publicada x jogos — wiki-es_2016:976: Atlético El Vigía tabela [6, 3, 2, 1, 8, 3] jogos [6, 3, 2, 1, 8, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela wiki-es_2016:628, Mineros de Guayana B: RC5-403: a página dá 28 jogos com 3 vitórias, 7 empates e 19 derrotas (29 jogos); os 16 pontos (3 x 3 + 7), os 28 jogos de cada clube do grupo Oriental (8 clubes, 4 turnos) e o saldo da linha (23-61, -38) fecham com 18 derrotas
- fases só com a tabela publicada (sem os jogos): Primeira fase Central (wiki-es_2016:519); Primeira fase Occidental (wiki-es_2016:410); Primeira fase Oriental (wiki-es_2016:628): os números delas entram na campanha da classificação
- rebaixados das fontes não reconhecidos como clube desta edição: A.C.C.D. Mineros de Guayana "B"; Policía de Lara F.C.
- rebaixados: Arroceros de Calabozo, Deportivo La Guaira (reservas), Mineros de Guayana (reservas), Policía de Lara (fontes: Wikipédia)
- artilheiro da ficha da Wikipédia (Julián Pino, 22 gols) fora do pacote: sem 2ª fonte (D-75, VEN2-016)

### 2017

- As tabelas dos hexagonais finais da Wikipédia param na 9ª rodada; os jogos da página têm as 10 rodadas (cada clube tem um jogo a mais que a tabela). O "Atlético Falcón" dos jogos é o UA Falcón das tabelas e o "Zamora FC" do grupo do rebaixamento é o time B. A fase de grupos só tem as tabelas.
- tabela publicada x jogos — wiki-es_2017:724: GV Maracay tabela [9, 6, 1, 2, 15, 8] jogos [10, 7, 1, 2, 18, 9] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:724: Academia Puerto Cabello tabela [9, 5, 0, 4, 12, 8] jogos [10, 5, 1, 4, 13, 9] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:724: Ureña SC tabela [9, 4, 2, 3, 9, 8] jogos [10, 5, 2, 3, 10, 8] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:724: Petroleros de Anzoátegui tabela [9, 4, 1, 4, 13, 14] jogos [10, 4, 1, 5, 13, 15] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:724: Angostura FC tabela [9, 4, 1, 4, 8, 9] jogos [10, 4, 1, 5, 9, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:724: Universidad de Los Andes tabela [9, 1, 1, 7, 9, 21] jogos [10, 1, 2, 7, 12, 22] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: Estudiantes de Caracas SC tabela [9, 6, 2, 1, 14, 8] jogos [10, 6, 2, 2, 15, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: Llaneros de Guanare tabela [9, 4, 4, 1, 12, 6] jogos [10, 5, 4, 1, 13, 6] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: Atlético El Vigía tabela [9, 3, 4, 2, 13, 9] jogos [10, 4, 4, 2, 17, 10] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: Universidad Central tabela [9, 2, 4, 3, 11, 11] jogos [10, 2, 4, 4, 11, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: Unión Atlético Falcón tabela [9, 1, 3, 5, 7, 17] jogos [10, 2, 3, 5, 9, 18] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1106: LALA FC tabela [9, 0, 5, 4, 10, 16] jogos [10, 0, 5, 5, 11, 18] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_2017:1934: Chicó de Guayana tabela [6, 4, 0, 2, 12, 6] jogos [6, 4, 0, 2, 12, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2017:1934: Tucanes de Amazonas tabela [6, 0, 1, 5, 3, 15] jogos [6, 0, 1, 5, 4, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- fases só com a tabela publicada (sem os jogos): Primeira fase Central (wiki-es_2017:490); Primeira fase Occidental (wiki-es_2017:446); Primeira fase Oriental (wiki-es_2017:532): os números delas entram na campanha da classificação
- grupo do rebaixamento fora da ordem dele (ordem_final.ordem_rebaixamento): a tabela publicada de Oriental (wiki-es_2017:1934) não fecha com os jogos; a ordem fica pelos pontos da campanha
- rebaixados: Atlético Guanare, Atlético Venezuela (reservas), Caracas FC (reservas), Tucanes de Amazonas, Zamora FC (reservas) (fontes: Wikipédia)

### 2018

- A Wikipédia só tem as tabelas da fase de grupos e a final (os números das tabelas entram na campanha).
- tabela wiki-es_2018:403, F.A. El Vigía F.C.: VEN2-017: a página dá 36 jogos com 9 vitórias, 13 empates e 18 derrotas (40 jogos); os 40 pontos (9 x 3 + 13) e os 36 jogos fecham com 14 derrotas
- fases só com a tabela publicada (sem os jogos): Primeira fase Centro-Occidental (wiki-es_2018:403); Primeira fase Centro-Oriental (wiki-es_2018:452): os números delas entram na campanha da classificação
- rebaixados: Margarita FC, Unión Atlético Falcón (fontes: Wikipédia)

### 2019

- A Wikipédia só tem as tabelas do Apertura e do Clausura e a final.
- tabela wiki-es_2019:415, Fundación AIFI: VEN2-017: a página dá 12 jogos com 4 vitórias, 1 empate e 6 derrotas (11 jogos); os 16 pontos (5 x 3 + 1), os 12 jogos e a tabela acumulada da mesma página (es_2019:481, 12-3-9, com o Apertura 7-2-3) fecham com 5 vitórias
- fases só com a tabela publicada (sem os jogos): Primeira fase Central (wiki-es_2019:297); Primeira fase Central (wiki-es_2019:387); Primeira fase Occidental (wiki-es_2019:266); Primeira fase Occidental (wiki-es_2019:357); Primeira fase Oriental (wiki-es_2019:326); Primeira fase Oriental (wiki-es_2019:415): os números delas entram na campanha da classificação

### 2020

- corrigido — Llaneros de Guanare x Barquisimeto SC (2020-11-20): VEN2-012: 2-1 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 2-0)
- corrigido — Universidad Central x Llaneros de Guanare (2020-11-23): VEN2-012: 2-0 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 1-0)
- corrigido — Barquisimeto SC x Angostura FC (2020-11-23): VEN2-012: 1-1 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 0-1)
- Soccerway: clube não reconhecido em Universidad Central x Estudiantes Caracas (2020-03-04): fica de fora
- Soccerway: clube não reconhecido em Estudiantes Caracas x Yaracuy FC (2020-02-29): fica de fora

### 2021

- sem ocorrências

### 2022

- sem ocorrências

### 2023

- Duas tabelas da Wikipédia diferem de 1 gol ou de um resultado dos jogos da página; a outra tabela da mesma fase fecha com os jogos.
- tabela publicada x jogos — wiki-es_2023:224: Trujillanos tabela [14, 4, 7, 3, 11, 10] jogos [14, 4, 7, 3, 11, 9] — a outra tabela publicada (wiki-es_2023) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2023:224: Atlético El Vigía tabela [14, 2, 4, 8, 12, 19] jogos [14, 2, 4, 8, 11, 19] — a outra tabela publicada (wiki-es_2023) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2023:2276: Anzoátegui FC tabela [14, 4, 7, 3, 14, 11] jogos [14, 3, 7, 4, 13, 12] — a outra tabela publicada (wiki-es_2023) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2023:2276: Deportivo Italia tabela [14, 3, 4, 7, 15, 17] jogos [14, 4, 4, 6, 15, 17] — a outra tabela publicada (wiki-es_2023) fecha com os jogos: o erro é desta tabela

### 2024

- A Wikipédia só tem as tabelas e o mata-mata. VEN2-001 (parte 3b): a tabela "Clausura" de cada grupo é a fase regular inteira (28 jogos), igual clube a clube à tabela oficial da Liga FUTVE nas 14 linhas que a página da liga mostra (ela perdeu as dos dois promovidos, Yaracuyanos e Anzoátegui FC; revisao/VEN2/oficial_x_pacote.txt); a "Apertura" (14 jogos) é a 1ª metade dela e sai. Antes as duas eram somadas (48 jogos para os finalistas).
- tabela wiki-es_2024:218 fora da conferência: VEN2-001: a tabela "Apertura" (14 jogos) é a 1ª metade da fase regular, que a tabela "Clausura" (28 jogos) já tem inteira
- tabela wiki-es_2024:264 fora da conferência: VEN2-001: a tabela "Apertura" (14 jogos) é a 1ª metade da fase regular, que a tabela "Clausura" (28 jogos) já tem inteira
- tabela wiki-es_2024:310 ("Clausura") é a da fase regular inteira (28 jogos): VEN2-001
- tabela wiki-es_2024:356 ("Clausura") é a da fase regular inteira (28 jogos): VEN2-001
- fases só com a tabela publicada (sem os jogos): Primeira fase Centro-Oriental (wiki-es_2024:356); Primeira fase Occidental (wiki-es_2024:310): os números delas entram na campanha da classificação

### 2025

- A Wikipédia só tem as tabelas da fase regular e parte do mata-mata. Parte 3b: a fase regular vai pelas tabelas oficiais da Liga FUTVE (as da Wikipédia têm 3 linhas com erro de digitação: VEN2-017) e o mata-mata pelo quadro da fase final da Liga FUTVE (14 jogos: 8 das quartas, 4 das semifinais e a final), com as datas do Soccerway (VEN2-003). A Wikipédia lia as semifinais como quartas, não lia as quartas (moldes numa linha só) e dava a final 1-0 e 3-1 sem datas; a Liga FUTVE e o Soccerway dão Titanes FC 1-2 Trujillanos (08/11/2025) e Trujillanos 2-1 Titanes FC (16/11/2025). O campeão (Trujillanos) e o vice (Titanes FC) são os mesmos.
- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024)
- tabela wiki-es_2025:230 fora da conferência: VEN2-017: a fase regular vai pela tabela oficial da Liga FUTVE (data/coleta/ven-2/ligafutve/); a da Wikipédia tem erros de digitação (Angostura FC com 27 pontos, são 22)
- tabela wiki-es_2025:332 fora da conferência: VEN2-017: a fase regular vai pela tabela oficial da Liga FUTVE (data/coleta/ven-2/ligafutve/); a da Wikipédia tem erros de digitação (Real Frontera com 2 derrotas, são 12; Ureña SC 5-10-13, é 4-10-14)
- fases só com a tabela publicada (sem os jogos): Primeira fase Centro-Occidental (ligafutve_2025_occ:0); Primeira fase Centro-Oriental (ligafutve_2025_or:0): os números delas entram na campanha da classificação

### 2026

- Final Absoluta: Deportivo Lara 1-0 Barquisimeto SC (28/11/2026) e Barquisimeto SC 1-0 Deportivo Lara (06/12/2026), 6-5 nos pênaltis para o Barquisimeto SC (Liga FUTVE e Soccerway; VEN2-006). Antes, sem datas nem pênaltis (a Wikipédia não dá).
- VEN2-002 (parte 3b): a fase regular vai pelos jogos da Wikipédia (que vêm sem grupo e param antes do fim) e por 31 jogos do Soccerway (as rodadas que a página não tem; 10 deles W.O. contra o CS Marítimo, 0-3), com o grupo de cada jogo pelas tabelas oficiais da Liga FUTVE (Centro-Occidental, 9 clubes, 32 jogos; Centro-Oriental, 8 clubes, 28 jogos). No Centro-Occidental, as rodadas 32 e 33 da página estão trocadas (5 jogos saem, ver as correções) e o grupo fecha com a tabela oficial nas 9 linhas. No Centro-Oriental faltam 4 jogos do CS Marítimo (contra Monagas SC B, Aragua FC, Deportivo Miranda e Atlético Ávila: derrotas pela tabela oficial, que dá ao Marítimo 28 jogos, 5-5-18, 16-55; nenhuma fonte baixada tem o mando e a data): ficam de fora, e as 5 linhas desses clubes não fecham por um jogo. As tabelas da Wikipédia (es_2026:2025 e 2140) são de antes da última rodada (31 e 27 jogos) e não entram.
- VEN2-002 (parecer de 29/12/2026; D-02, D-74): na classificação, os números da fase regular são os das tabelas oficiais da Liga FUTVE (17 clubes; os 4 W.O. 0-3 do CS Marítimo que faltam nos jogos estão nelas), somados aos jogos das fases finais; antes eram a soma dos jogos. Muda a ordem de quem tem os mesmos pontos de antes: o Deportivo Italia (51 pontos) passa à frente do Zamora FC B (49), e o Atlético Ávila (20, saldo -17) à frente do CS Marítimo (20, saldo -39), como no grupo Centro-Oriental. Campeão, vice e 3º não mudam.
- campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024; D-30: a temporada terminou em 06/12/2026)
- tabela publicada x jogos — ligafutve_2026_co:0: Monagas SC (reservas) tabela [28, 16, 6, 6, 47, 29] jogos [27, 15, 6, 6, 44, 29] — a diferença vem de CS Marítimo x Monagas SC (reservas) (2026-09-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — ligafutve_2026_co:0: Aragua FC tabela [28, 13, 10, 5, 37, 21] jogos [27, 12, 10, 5, 34, 21] — a diferença vem de CS Marítimo x Aragua FC (2026-10-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — ligafutve_2026_co:0: Deportivo Italia tabela [28, 14, 6, 8, 39, 24] jogos [27, 13, 6, 8, 36, 24] — a diferença vem de Deportivo Italia x CS Marítimo (2026-09-26), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — ligafutve_2026_co:0: Atlético Ávila tabela [28, 3, 11, 14, 19, 36] jogos [27, 2, 11, 14, 16, 36] — a diferença vem de Atlético Ávila x CS Marítimo (2026-09-12), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — ligafutve_2026_co:0: CS Marítimo tabela [28, 5, 5, 18, 16, 55] jogos [24, 5, 5, 14, 16, 43] — a diferença vem de CS Marítimo x Aragua FC (2026-10-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — Atlético El Vigía x Barquisimeto SC (2026-09-30): VEN2-002: Atlético El Vigía 1-1 Barquisimeto SC (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- corrigido — Real Frontera x Atlético Barinas (2026-09-30): VEN2-002: Real Frontera 1-2 Atlético Barinas (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- corrigido — Deportivo Lara x Ureña SC (2026-09-30): VEN2-002: Deportivo Lara 0-1 Ureña SC (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- corrigido — Atlético El Vigía x Barquisimeto SC (2026-10-03): VEN2-002: Atlético El Vigía 2-4 Barquisimeto SC (03/10/2026) está com o mando invertido: no Soccerway (data/coleta/ven-2/soccerway/) é Barquisimeto SC 2-4 Atlético El Vigía, que fecha a tabela oficial; entra o do Soccerway
- corrigido — Deportivo Lara x Real Frontera (2026-10-04): VEN2-002: Deportivo Lara 4-0 Real Frontera é da 32ª rodada, em 30/09/2026 (Soccerway (data/coleta/ven-2/soccerway/)); a página o põe na 33ª, em 04/10; entra o do Soccerway
- corrigido — Deportivo Lara x Barquisimeto SC (2026-11-28): VEN2-006: data pelo Soccerway (data/coleta/ven-2/soccerway/)
- corrigido — Barquisimeto SC x Deportivo Lara (2026-12-06): VEN2-006: data pelo Soccerway (data/coleta/ven-2/soccerway/); pênaltis 6-5 para o Barquisimeto SC pela Liga FUTVE (data/coleta/ven-2/ligafutve/) ("VUELTA: Barquisimeto 1-0 Lara (p. 6-5)") e pela notícia da liga de 06/12/2026 ("sellaron el 6-5 final")
- VEN2-002: 31 jogos da fase regular que faltam na Wikipédia entram pelo Soccerway (data/coleta/ven-2/soccerway/sw_2026.txt)
- VEN2-002: a campanha da classificação usa a fase regular das tabelas oficiais da Liga FUTVE (Centro-Occidental: 9 clubes; Centro-Oriental: 8 clubes) e os jogos das outras fases; 5 clubes com números diferentes dos jogos
- rebaixados das fontes não reconhecidos como clube desta edição: Tercera División de Venezuela
- decidido fora de campo — CS Marítimo Dynamo Puerto (2026-10-24): jogo dado (W.O.; "Awarded" no Soccerway), 0-3 como na tabela oficial da Liga FUTVE
- decidido fora de campo — Mineros de Guayana CS Marítimo (2026-10-17): jogo dado (W.O.; "Awarded" no Soccerway), 3-0 como na tabela oficial da Liga FUTVE
- decidido fora de campo — CS Marítimo Bolívar SC (2026-10-10): jogo dado (W.O.; "Awarded" no Soccerway), 0-3 como na tabela oficial da Liga FUTVE
- decidido fora de campo — CS Marítimo Aragua FC (2026-10-04): jogo dado (W.O.; "Awarded" no Soccerway), 0-3 como na tabela oficial da Liga FUTVE
- decidido fora de campo — Deportivo Italia CS Marítimo (2026-09-26): jogo dado (W.O.; "Awarded" no Soccerway), 3-0 como na tabela oficial da Liga FUTVE
- decidido fora de campo — CS Marítimo Monagas SC (reservas) (2026-09-20): jogo dado (W.O.; "Awarded" no Soccerway), 0-3 como na tabela oficial da Liga FUTVE
- decidido fora de campo — Atlético Ávila CS Marítimo (2026-09-12): jogo dado (W.O.; "Awarded" no Soccerway), 3-0 como na tabela oficial da Liga FUTVE
- decidido fora de campo — Dynamo Puerto CS Marítimo (2026-09-02): jogo dado (W.O.; "Awarded" no Soccerway), 3-0 como na tabela oficial da Liga FUTVE
- decidido fora de campo — CS Marítimo Mineros de Guayana (2026-08-29): jogo dado (W.O.; "Awarded" no Soccerway), 0-3 como na tabela oficial da Liga FUTVE
- decidido fora de campo — Bolívar SC CS Marítimo (2026-08-22): jogo dado (W.O.; "Awarded" no Soccerway), 3-0 como na tabela oficial da Liga FUTVE

