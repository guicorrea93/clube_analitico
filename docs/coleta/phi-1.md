# Campeonato Filipino (1ª divisão) — coleta de dados

Gerado por `python coleta/phi-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/phi-1/pacote/`.

**Edições:** 8. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a Philippines Football League, a PFL, de
2017 a 2025/26, as 8 edições da contagem "Number of Wins PFL (8; since 2017)" da lista de campeões da RSSSF): 2017,
2018, 2019, 2020, 2022/23, 2024, 2024/25 e 2025/26 (2021 não houve, pela covid). Campeão: a lista da RSSSF
(`philchamp.html`); vice: a final em 2017 e a tabela nas outras. Títulos: United City 4, Kaya-Iloilo 3, Manila Digger 1.

**Fora do pacote:** a UFL (United Football League, 2009/10 a 2016, liga de Manila, que pode virar competição à
parte), a lista "nacional" antiga da RSSSF e da Wikipédia (1911 a 2014/15: torneios de Manila, seleções provinciais e
o PFF National Men's Club Championship, uma copa), a Philippine Premier League de 2019 (abandonada depois de dois jogos,
sem a sanção da federação), a Final Series de 2024/25 (outra competição: vale uma vaga na Shopee Cup, e o campeão sai
da fase regular), as copas (Copa Paulino Alcantara, UFL Cup, Aboitiz Football Cup) e a 2026/27 (em andamento).

**Decisões do escopo (do agente, aprovadas):** 2017, o campeão é o da Final Series (o Ceres-Negros, hoje United City),
que fica como fase da edição, com o Meralco Manila (hoje Loyola), 1º da fase regular, na observação; 2025/26, a Final
Series dos 6 primeiros e o grupo de classificação dos 5 últimos são a segunda fase (dois grupos com os pontos da
primeira); 2024/25 sem a Final Series (o campeão é o 1º da fase regular).

**O que há:** todas as 8 edições com a tabela final e todos os jogos da RSSSF, com a data e a rodada (de 2024/25 em
diante também o estádio); autores de gol e cartões de 2020 em diante pelas súmulas do transfermarkt (as de 2017 a 2019
vêm sem os lances; em 2017, só os 5 gols da final, da RSSSF).

**Fontes:** RSSSF (`data/coleta/phi-1/rsssf/`, pasta `tablesp/`: uma página por temporada, `phil2017.html` a
`phil2026.html`; a de 2022/23 é a `phil2022.html`, a de 2024/25 a `phil2025.html` e a de 2025/26 a `phil2026.html`);
ogol (competição "Liga Filipina", que junta a UFL e a PFL; edições "2023" = 2022/23 e "2026" = 2025/26; jogos de 2018,
2019, 2020, 2024, 2024/25, 2025/26 e só o mata-mata de 2017; a de 2022/23 vazia; `data/coleta/phi-1/ogol/` e
`data/cache/ogol-phi-1/`); Wikipédia em inglês (os artigos da liga, das temporadas, com a matriz de resultados e a
tabela, às vezes num modelo à parte, e dos clubes, em `data/coleta/phi-1/wikipedia/`). A ESPN não tem a liga.

**Clubes:** 21, todos novos no banco, com o país PHI (novo). Nome sem o patrocinador, o último usado na PFL
(motivos no `coleta/phi-1/clubes_phi.py`); "Loyola (Filipinas)", "Philippine Air Force" e "Philippine Army" porque
"Loyola", "Air Force" e "Army" já são de clubes de outros países no banco. Identidade pela regra D-29 a, pelos artigos
dos clubes e pelas notas da RSSSF: United City = Ceres-Negros (vendido em 2020 com a história; a RSSSF soma os 4
títulos); Kaya-Iloilo = Kaya FC Makati; Loyola (Filipinas) = Meralco Manila (o artigo "F.C. Meralco Manila" é o do
Loyola); Global Cebu = Global = Global Makati; Aguilas-UMak = Davao Aguilas; Mendiola 1991 = Valenzuela PB-Mendiola;
Maharlika = Maharlika Manila = Maharlika Taguig; Cebu FC = Dynamic Herb Cebu; separados: Azkals
Development Team (2020 e 2022/23, um clube da federação) e Philippine Youth National Team (2024/25, a seleção de base;
a Wikipédia: "similar to the previous Azkals Development Team"). A
cidade de cada época vai na observação do clube (`clubes.csv`).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2020: um empate dado, "awarded 0-0"); 2019: os 6 jogos
que o Global Cebu não jogou entram como dados 0-3, como a RSSSF presume e as tabelas da RSSSF e da Wikipédia contam;
2022/23: os 6 jogos do ADT dados no dia da saída dele ficam com a data marcada; o jogo abandonado de 2017 fica de fora e
o jogo de novo entra. Correções com prova em `coleta/phi-1/explicacoes.py` (só o texto da página: notas partidas em duas
linhas); 2024/25: o mando de 5 jogos pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF
(`importar.mando_ogol_wiki`). Classificação: a tabela final da RSSSF, com o campeão em cima; 2017 pela Final Series e
pela fase regular; 2025/26 pelos dois grupos; 2022/23 com o ADT e o United City no fim, fora da classificação ("-." na
RSSSF). Pontos por vitória: 3. Sem rebaixamento (a PFL não tem divisão de baixo). Artilheiro: o 1º da tabela "Top
goalscorers" do artigo de cada temporada na Wikipédia, só quando uma segunda fonte confere (D-75): a RSSSF em 2024, a
soma dos gols com autor das súmulas do transfermarkt em 2020, 2022/23, 2024/25 e 2025/26; 2017, 2018 e 2019 ficam sem
(a Wikipédia é a única fonte).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o jogo suspenso e terminado na mesma noite (2024/25,
Stallion Laguna x Kaya-Iloilo) leva a nota "suspenso em 10/11/2024 e completado em 10/11/2024" (D-259). Sem intervalo de
datas (D-228) nem dia com "?" (D-246) na PFL. A ordem de 2017 (final, 3º lugar, fase regular) e a de 2025/26 (grupo do
título e grupo de classificação, cada um pela tabela) já seguem a fase alcançada: não mudaram.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha nas 8 edições); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol, contra o calendário do transfermarkt (todas as temporadas) e contra
a matriz da Wikipédia.

**Resumo:** 694 jogos, 1795 gols com autor.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 2017 | 8 | 118 | 376 | 5 | RSSSF | United City | Global Cebu |
| 2018 | 6 | 75 | 289 | 0 | RSSSF | United City | Kaya-Iloilo |
| 2019 | 7 | 84 | 322 | 0 | RSSSF | United City | Kaya-Iloilo |
| 2020 | 6 | 15 | 46 | 46 | RSSSF | United City | Kaya-Iloilo |
| 2022/23 | 7 | 72 | 247 | 223 | RSSSF | Kaya-Iloilo | Cebu FC |
| 2024 | 15 | 105 | 569 | 569 | RSSSF | Kaya-Iloilo | Cebu FC |
| 2024/25 | 10 | 90 | 307 | 304 | RSSSF | Kaya-Iloilo | Manila Digger |
| 2025/26 | 11 | 135 | 648 | 648 | RSSSF | Manila Digger | One Taguig |

## Conferência e observações, edição a edição

### 2017

- Formato: primeira fase em quatro turnos (8 clubes) e Final Series dos 4 primeiros (semifinais em ida e volta, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a primeira PFL, em quatro turnos (28 rodadas, 8 clubes) e a Final Series dos 4 primeiros (semifinais em ida e volta, disputa do 3º lugar e final, em dezembro); o campeão é o da final, o Ceres-Negros (hoje United City); o 1º da fase regular foi o Meralco Manila (hoje Loyola), que ficou em 3º; o ogol tem só a Final Series (5 jogos; falta a disputa do 3º lugar).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem a Final Series); o 1º da primeira fase foi o Loyola (Filipinas).
- ogol: 5 iguais, 0 diferentes.
- transfermarkt: 110 iguais, 0 diferentes.
- Wikipédia: 112 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2018

- Formato: pontos corridos em cinco turnos, 6 clubes.
- Jogos: RSSSF.
- cinco turnos (25 rodadas, 6 clubes) sem playoff; o Meralco Manila e o Ilocos United não entraram; o Global Cebu não foi a 5 jogos (dados 3-0 ao adversário) e o JPV Marikina x Davao Aguilas não foi jogado (campo sem condições; dado 0-3 ao JPV).
- Stallion Laguna: -3 pontos (3 pontos a menos por não cumprir a decisão nº 010318DC03 do comitê disciplinar da Liga Futbol Inc. (aviso da PFL de 12/04/2018, na tabela da Wikipédia)).
- JPV Marikina: -3 pontos (3 pontos a menos por não cumprir a decisão nº 010318DC02 do comitê disciplinar da Liga Futbol Inc. (aviso da PFL de 31/07/2018, na tabela da Wikipédia)).
- 31 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe todos os jogos da rodada no dia dela, e a RSSSF dá o dia em que o jogo remarcado foi jogado (fica a da RSSSF).
- ogol: 69 iguais, 0 diferentes.
- transfermarkt: 69 iguais, 0 diferentes.
- Wikipédia: 75 iguais, 0 diferentes.
- tabela da Wikipédia: 6 iguais, 0 diferentes.

### 2019

- Formato: pontos corridos em quatro turnos, 7 clubes.
- Jogos: RSSSF.
- quatro turnos (24 rodadas, 7 clubes); o Global Cebu (que se dizia Global Makati) não jogou 6 jogos (2 em junho e os 4 que faltavam depois da derrota de 25/09): a RSSSF presume a derrota por 0-3 nos seis ("presumably awarded"; não houve tabela oficial depois de agosto) e a tabela da RSSSF e a da Wikipédia contam os seis assim; a Philippine Premier League de 2019, que a substituiria e foi abandonada depois de dois jogos, não entra.
- a tabela da Wikipédia dá o Philippine Air Force com 18-85 nos gols; os jogos da RSSSF e a própria matriz da Wikipédia somam 18-86, como a tabela da RSSSF; os dois placares do United City x Kaya-Iloilo da matriz da Wikipédia (2-0 e 0-1) divergem da RSSSF (1-0 e 0-2; o ogol confirma o 1-0), com os mesmos gols no par.
- 24 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe todos os jogos da rodada no dia dela, e a RSSSF dá o dia em que o jogo remarcado foi jogado (fica a da RSSSF).
- ogol: 78 iguais, 0 diferentes.
- transfermarkt: 78 iguais, 0 diferentes.
- Wikipédia: 82 iguais, 2 diferentes.
- tabela da Wikipédia: 6 iguais, 1 diferentes.
- Diferenças: 2019-08-03 United City 1-0 Kaya-Iloilo (Wikipédia 2-0); 2019-09-18 Kaya-Iloilo 0-2 United City (Wikipédia 0-1); tabela RSSSF x Wikipédia, Philippine Air Force: 24 3-2-19 18-86 x 24 3-2-19 18-85.

### 2020

- Formato: pontos corridos em turno único, 6 clubes.
- Jogos: RSSSF.
- turno único em bolha no centro de treinamento da federação em Carmona (Cavite), de 28/10 a 09/11/2020, por causa da covid-19; o Mendiola x Stallion Laguna não foi jogado (tufão Ulysses) e foi dado como empate sem gols ("awarded 0-0"); 2021 não teve PFL.
- autores dos gols e cartões das súmulas do transfermarkt em 14 de 14 jogos (46 gols, 31 cartões).
- ogol: 14 iguais, 0 diferentes.
- transfermarkt: 14 iguais, 0 diferentes.
- Wikipédia: 15 iguais, 0 diferentes.
- tabela da Wikipédia: 6 iguais, 0 diferentes.
- Artilheiro: Bienvenido Marañón (United City), 7.

### 2022/23

- Formato: pontos corridos em quatro turnos, 7 clubes.
- Jogos: RSSSF.
- quatro turnos com 7 clubes (agosto de 2022 a junho de 2023); o United City desistiu na metade (12 jogos; os resultados dele valem para os adversários, e os jogos que faltavam não foram jogados) e o Azkals Development Team saiu em 23/05/2023, com os 6 jogos que faltavam dados 0-3 contra ele; a RSSSF põe os dois fora da classificação ("-.").
- a matriz da Wikipédia troca o mando dos dois jogos do returno entre o Mendiola 1991 e o Kaya-Iloilo (os placares são os mesmos, do lado de cada clube); sem o ogol (a edição dele está vazia), fica a RSSSF.
- o ogol não tem os jogos da temporada (a edição dele está vazia).
- autores dos gols e cartões das súmulas do transfermarkt em 64 de 64 jogos (223 gols, 220 cartões).
- transfermarkt: 59 iguais, 0 diferentes.
- transfermarkt (mando trocado): 4 iguais, 0 diferentes.
- Wikipédia: 69 iguais, 2 diferentes.
- tabela da Wikipédia: 7 iguais, 0 diferentes.
- Diferenças: 2022-10-08 Stallion Laguna 4-0 Maharlika (mando trocado no transfermarkt: Maharlika 0-4 Stallion Laguna); 2023-03-18 Azkals Development Team 1-3 Kaya-Iloilo (mando trocado no transfermarkt: Kaya-Iloilo 3-1 Azkals Development Team); 2023-04-15 Kaya-Iloilo 3-2 Azkals Development Team (mando trocado no transfermarkt: Azkals Development Team 2-3 Kaya-Iloilo); 2023-05-27 Kaya-Iloilo 3-1 Stallion Laguna (mando trocado no transfermarkt: Stallion Laguna 1-3 Kaya-Iloilo); 2023-02-26 Mendiola 1991 0-4 Kaya-Iloilo (Wikipédia 1-6); 2023-04-30 Kaya-Iloilo 6-1 Mendiola 1991 (Wikipédia 4-0).
- Artilheiro: Daizo Horikoshi (Kaya-Iloilo), 15.

### 2024

- Formato: pontos corridos em turno único, 15 clubes.
- Jogos: RSSSF.
- turno único com 15 clubes (abril a julho de 2024); os 5 últimos não foram readmitidos.
- a matriz da Wikipédia diverge em 5 placares (Cebu FC 4-0 Loyola, Cebu FC 5-0 Philippine Air Force, Aguilas-UMak 5-0 Don Bosco Garelli United, Cebu FC 1-0 Aguilas-UMak e Philippine Army 0-1 Maharlika); o ogol dá os 105 jogos iguais à RSSSF, e a tabela da Wikipédia é igual à da RSSSF: os erros são da matriz.
- autores dos gols e cartões das súmulas do transfermarkt em 105 de 105 jogos (569 gols, 309 cartões).
- ogol: 105 iguais, 0 diferentes.
- transfermarkt: 105 iguais, 0 diferentes.
- Wikipédia: 97 iguais, 5 diferentes.
- tabela da Wikipédia: 15 iguais, 0 diferentes.
- Diferenças: 2024-04-06 Cebu FC 4-0 Loyola (Filipinas) (Wikipédia 5-0); 2024-05-19 Cebu FC 5-0 Philippine Air Force (Wikipédia 4-0); 2024-05-25 Aguilas-UMak 5-0 Don Bosco Garelli United (Wikipédia 4-0); 2024-06-09 Cebu FC 1-0 Aguilas-UMak (Wikipédia 2-0); 2024-06-15 Philippine Army 0-1 Maharlika (Wikipédia 1-1).
- Artilheiro: Jarvey Gayoso (Kaya-Iloilo), 23.

### 2024/25

- Formato: pontos corridos em turno e returno, 10 clubes (sem a Final Series, que é outra competição).
- Jogos: RSSSF.
- turno e returno com 10 clubes (setembro de 2024 a abril de 2025); o campeão é o 1º da fase regular; a Final Series dos 4 primeiros (abril e maio de 2025) vale uma vaga na Shopee Cup e é outra competição (RSSSF: "the champions and the qualifiers for the AFC club competitions are determined in the regular season"): não entra; o United City desistiu antes do começo.
- a matriz da Wikipédia diverge em 2 placares (Philippine Youth National Team 2-1 Mendiola 1991 e One Taguig 4-0 Philippine Youth National Team), que o ogol dá iguais à RSSSF; o ogol dá o Maharlika x Cebu FC de 23/11/2024 com o mando trocado, e a RSSSF e a Wikipédia concordam: fica a RSSSF.
- 5 jogo(s) com o mando do ogol e da Wikipédia, que concordam contra a RSSSF: 2024-11-13 Kaya-Iloilo 3-2 Loyola (Filipinas); 2025-04-02 Stallion Laguna 3-1 Cebu FC; 2025-02-09 Kaya-Iloilo 4-1 Philippine Youth National Team; 2025-04-02 Loyola (Filipinas) 0-1 Kaya-Iloilo; 2025-04-06 Cebu FC 1-0 Stallion Laguna.
- autores dos gols e cartões das súmulas do transfermarkt em 89 de 89 jogos (304 gols, 315 cartões).
- ogol: 88 iguais, 0 diferentes.
- ogol (mando trocado): 1 iguais, 0 diferentes.
- transfermarkt: 86 iguais, 0 diferentes.
- transfermarkt (mando trocado): 3 iguais, 0 diferentes.
- Wikipédia: 87 iguais, 2 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- Diferenças: 2024-11-23 Maharlika 0-1 Cebu FC (mando trocado no ogol: Cebu FC 1-0 Maharlika); 2025-01-19 Kaya-Iloilo 2-0 Philippine Youth National Team (mando trocado no transfermarkt: Philippine Youth National Team 0-2 Kaya-Iloilo); 2024-11-23 Maharlika 0-1 Cebu FC (mando trocado no transfermarkt: Cebu FC 1-0 Maharlika); 2025-01-26 Mendiola 1991 0-3 Aguilas-UMak (mando trocado no transfermarkt: Aguilas-UMak 3-0 Mendiola 1991); 2024-11-12 Philippine Youth National Team 2-1 Mendiola 1991 (Wikipédia 3-1); 2024-11-23 One Taguig 4-0 Philippine Youth National Team (Wikipédia 1-0).
- Artilheiro: Saikou Ceesay (Manila Digger), 16.

### 2025/26

- Formato: primeira fase em turno e returno (11 clubes), segunda fase em dois grupos em turno único (título, 6 clubes; classificação, 5) com os pontos da primeira.
- Jogos: RSSSF.
- turno e returno com 11 clubes (fase regular, 22 rodadas) e depois os 6 primeiros na Final Series e os 5 últimos no grupo de classificação, cada um em turno único, com os pontos da fase regular; o campeão é o 1º da Final Series.
- a matriz da Wikipédia diverge em 8 placares (Mendiola 1991 0-9 Cebu FC, Tuloy 1-6 Kaya-Iloilo, Don Bosco Garelli United 9-1 Philippine Army, Stallion Laguna 1-1 One Taguig, One Taguig 3-0 Don Bosco Garelli United, Philippine Army 1-7 Don Bosco Garelli United, One Taguig 2-1 Stallion Laguna e Stallion Laguna 2-2 Aguilas-UMak), que o ogol dá iguais à RSSSF; a tabela da Wikipédia dá o Mendiola 1991 com 21-109 no grupo de classificação, e os jogos (RSSSF e ogol) somam 21-110, como a RSSSF.
- classificação: o grupo do título (1º ao 6º) e o de classificação (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- autores dos gols e cartões das súmulas do transfermarkt em 135 de 135 jogos (648 gols, 468 cartões).
- ogol: 134 iguais, 0 diferentes.
- ogol (mando trocado): 1 iguais, 0 diferentes.
- transfermarkt: 134 iguais, 0 diferentes.
- transfermarkt (mando trocado): 1 iguais, 0 diferentes.
- Wikipédia: 127 iguais, 8 diferentes.
- tabela da Wikipédia: 21 iguais, 1 diferentes.
- Diferenças: 2026-02-25 Philippine Army 2-2 Tuloy (mando trocado no ogol: Tuloy 2-2 Philippine Army); 2026-05-27 Kaya-Iloilo 0-3 Manila Digger (mando trocado no transfermarkt: Manila Digger 3-0 Kaya-Iloilo); 2025-11-29 Mendiola 1991 0-9 Cebu FC (Wikipédia 0-5); 2025-11-30 Tuloy 1-6 Kaya-Iloilo (Wikipédia 1-9); 2026-04-25 Don Bosco Garelli United 9-1 Philippine Army (Wikipédia 7-1); 2026-04-25 Stallion Laguna 1-1 One Taguig (Wikipédia 1-2); 2026-02-15 One Taguig 3-0 Don Bosco Garelli United (Wikipédia 7-0); 2026-03-11 Philippine Army 1-7 Don Bosco Garelli United (Wikipédia 1-9); 2026-03-11 One Taguig 2-1 Stallion Laguna (Wikipédia 1-1); 2026-05-30 Stallion Laguna 2-2 Aguilas-UMak (Wikipédia 2-0); tabela RSSSF x Wikipédia (grupo de classificação), Mendiola 1991: 24 3-2-19 21-110 x 24 3-2-19 21-109.
- Artilheiro: Ousman Gai (Manila Digger), 32.
