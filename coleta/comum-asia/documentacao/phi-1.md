# Campeonato Filipino (`phi-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/phi-1/pacote/`, do código `coleta/phi-1/` e do relatório `docs/coleta/phi-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 8, de 2017 a 2025/26; 0 sem jogos.
- **Jogos:** 694 (694 com placar); **gols:** 2804; **gols com autor:** 1795 (64%); **cartões:** 1343.
- **Clubes:** 21; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 8 edições; **tabelas publicadas guardadas para conferência:** 81 linhas.
- **No banco:** sim; **último commit do pacote:** 28521e8f.
- **Observação da competição:** Philippines Football League (PFL), a liga nacional profissional, desde 2017 (8 edições até 2025/26; 2021 não houve); a UFL (liga de Manila, 2009/10 a 2016), a lista antiga de campeões nacionais (1911 a 2014/15) e as copas não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 8. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a Philippines Football League, a PFL, de 2017 a 2025/26, as 8 edições da contagem "Number of Wins PFL (8; since 2017)" da lista de campeões da RSSSF): 2017, 2018, 2019, 2020, 2022/23, 2024, 2024/25 e 2025/26 (2021 não houve, pela covid). Campeão: a lista da RSSSF (`philchamp.html`); vice: a final em 2017 e a tabela nas outras. Títulos: United City 4, Kaya-Iloilo 3, Manila Digger 1.

**Fontes:** RSSSF (`data/coleta/phi-1/rsssf/`, pasta `tablesp/`: uma página por temporada, `phil2017.html` a `phil2026.html`; a de 2022/23 é a `phil2022.html`, a de 2024/25 a `phil2025.html` e a de 2025/26 a `phil2026.html`); ogol (competição "Liga Filipina", que junta a UFL e a PFL; edições "2023" = 2022/23 e "2026" = 2025/26; jogos de 2018, 2019, 2020, 2024, 2024/25, 2025/26 e só o mata-mata de 2017; a de 2022/23 vazia; `data/coleta/phi-1/ogol/` e `data/cache/ogol-phi-1/`); Wikipédia em inglês (os artigos da liga, das temporadas, com a matriz de resultados e a tabela, às vezes num modelo à parte, e dos clubes, em `data/coleta/phi-1/wikipedia/`). A ESPN não tem a liga.

**Clubes:** 21, todos novos no banco, com o país PHI (novo). Nome sem o patrocinador, o último usado na PFL (motivos no `coleta/phi-1/clubes_phi.py`); "Loyola (Filipinas)", "Philippine Air Force" e "Philippine Army" porque "Loyola", "Air Force" e "Army" já são de clubes de outros países no banco. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF: United City = Ceres-Negros (vendido em 2020 com a história; a RSSSF soma os 4 títulos); Kaya-Iloilo = Kaya FC Makati; Loyola (Filipinas) = Meralco Manila (o artigo "F.C. Meralco Manila" é o do Loyola); Global Cebu = Global = Global Makati; Aguilas-UMak = Davao Aguilas; Mendiola 1991 = Valenzuela PB-Mendiola; Maharlika = Maharlika Manila = Maharlika Taguig; Cebu FC = Dynamic Herb Cebu; separados: Azkals Development Team (2020 e 2022/23, um clube da federação) e Philippine Youth National Team (2024/25, a seleção de base; a Wikipédia: "similar to the previous Azkals Development Team"). A cidade de cada época vai na observação do clube (`clubes.csv`).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2020: um empate dado, "awarded 0-0"); 2019: os 6 jogos que o Global Cebu não jogou entram como dados 0-3, como a RSSSF presume e as tabelas da RSSSF e da Wikipédia contam; 2022/23: os 6 jogos do ADT dados no dia da saída dele ficam com a data marcada; o jogo abandonado de 2017 fica de fora e o jogo de novo entra. Correções com prova em `coleta/phi-1/explicacoes.py` (só o texto da página: notas partidas em duas linhas); 2024/25: o mando de 5 jogos pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF (`importar.mando_ogol_wiki`). Classificação: a tabela final da RSSSF, com o campeão em cima; 2017 pela Final Series e pela fase regular; 2025/26 pelos dois grupos; 2022/23 com o ADT e o United City no fim, fora da classificação ("-." na RSSSF). Pontos por vitória: 3. Sem rebaixamento (a PFL não tem divisão de baixo). Artilheiro: o 1º da tabela "Top goalscorers" do artigo de cada temporada na Wikipédia, só quando uma segunda fonte confere (D-75): a RSSSF em 2024, a soma dos gols com autor das súmulas do transfermarkt em 2020, 2022/23, 2024/25 e 2025/26; 2017, 2018 e 2019 ficam sem (a Wikipédia é a única fonte).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 8.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 3 | 277 | 100% | 0% | 98% | 2% | 2% | 0% | 1% | 0.0 |
| 2020s | 5 | 417 | 100% | 0% | 100% | 48% | 47% | 0% | 99% | 3.2 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2017: 8 clubes
- 2018: 6 clubes
- 2019: 7 clubes
- 2020: 6 clubes
- 2022/23: 7 clubes
- 2024: 15 clubes
- 2024/25: 10 clubes
- 2025/26: 11 clubes

**Pontos por vitória:**

- 2017 a 2025/26: 3

**Nome oficial:**

- 2017 a 2025/26: Philippines Football League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2017: primeira fase em quatro turnos (8 clubes) e Final Series dos 4 primeiros (semifinais em ida e volta, disputa do 3º lugar e final)
- 2018: pontos corridos em cinco turnos, 6 clubes
- 2019: pontos corridos em quatro turnos, 7 clubes
- 2020: pontos corridos em turno único, 6 clubes
- 2022/23: pontos corridos em quatro turnos, 7 clubes
- 2024: pontos corridos em turno único, 15 clubes
- 2024/25: pontos corridos em turno e returno, 10 clubes (sem a Final Series, que é outra competição)
- 2025/26: primeira fase em turno e returno (11 clubes), segunda fase em dois grupos em turno único (título, 6 clubes; classificação, 5) com os pontos da primeira

**Fases e grupos de cada edição com mais de uma fase:**

- 2017: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 8 edições

**Observações das edições:**

- 2017: a primeira PFL, em quatro turnos (28 rodadas, 8 clubes) e a Final Series dos 4 primeiros (semifinais em ida e volta, disputa do 3º lugar e final, em dezembro); o campeão é o da final, o Ceres-Negros (hoje United City); o 1º da fase regular foi o Meralco Manila (hoje Loyola), que ficou em 3º; o ogol tem só a Final Series (5 jogos; falta a disputa do 3º lugar); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem a Final Series); o 1º da primeira fase foi o Loyola (Filipinas); sem artilheiro (D-75, duas fontes que se conferem): a Wikipédia dá Bienvenido Marañón (United City) com 22, sem dizer se soma a Final Series; a RSSSF não tem a lista de artilheiros, o ogol não tem os autores e as súmulas do transfermarkt dessa temporada vêm sem os gols
- 2018: cinco turnos (25 rodadas, 6 clubes) sem playoff; o Meralco Manila e o Ilocos United não entraram; o Global Cebu não foi a 5 jogos (dados 3-0 ao adversário) e o JPV Marikina x Davao Aguilas não foi jogado (campo sem condições; dado 0-3 ao JPV); Stallion Laguna: -3 pontos (3 pontos a menos por não cumprir a decisão nº 010318DC03 do comitê disciplinar da Liga Futbol Inc. (aviso da PFL de 12/04/2018, na tabela da Wikipédia)); JPV Marikina: -3 pontos (3 pontos a menos por não cumprir a decisão nº 010318DC02 do comitê disciplinar da Liga Futbol Inc. (aviso da PFL de 31/07/2018, na tabela da Wikipédia)); 31 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe todos os jogos da rodada no dia dela, e a RSSSF dá o dia em que o jogo remarcado foi jogado (fica a da RSSSF); sem artilheiro (D-75, duas fontes que se conferem): a Wikipédia dá Robert Lopez Mendy (Kaya-Iloilo) com 18; a RSSSF não tem a lista de artilheiros, o ogol não tem os autores e as súmulas do transfermarkt dessa temporada vêm sem os gols
- 2019: quatro turnos (24 rodadas, 7 clubes); o Global Cebu (que se dizia Global Makati) não jogou 6 jogos (2 em junho e os 4 que faltavam depois da derrota de 25/09): a RSSSF presume a derrota por 0-3 nos seis ("presumably awarded"; não houve tabela oficial depois de agosto) e a tabela da RSSSF e a da Wikipédia contam os seis assim; a Philippine Premier League de 2019, que a substituiria e foi abandonada depois de dois jogos, não entra; a tabela da Wikipédia dá o Philippine Air Force com 18-85 nos gols; os jogos da RSSSF e a própria matriz da Wikipédia somam 18-86, como a tabela da RSSSF; os dois placares do United City x Kaya-Iloilo da matriz da Wikipédia (2-0 e 0-1) divergem da RSSSF (1-0 e 0-2; o ogol confirma o 1-0), com os mesmos gols no par; 24 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe todos os jogos da rodada no dia dela, e a RSSSF dá o dia em que o jogo remarcado foi jogado (fica a da RSSSF); sem artilheiro (D-75, duas fontes que se conferem): a Wikipédia dá Jordan Mintah (Kaya-Iloilo) com 31; a RSSSF não tem a lista de artilheiros, o ogol não tem os autores e as súmulas do transfermarkt dessa temporada vêm sem os gols
- 2020: turno único em bolha no centro de treinamento da federação em Carmona (Cavite), de 28/10 a 09/11/2020, por causa da covid-19; o Mendiola x Stallion Laguna não foi jogado (tufão Ulysses) e foi dado como empate sem gols ("awarded 0-0"); 2021 não teve PFL; autores dos gols e cartões das súmulas do transfermarkt em 14 de 14 jogos (46 gols, 31 cartões)
- 2022/23: quatro turnos com 7 clubes (agosto de 2022 a junho de 2023); o United City desistiu na metade (12 jogos; os resultados dele valem para os adversários, e os jogos que faltavam não foram jogados) e o Azkals Development Team saiu em 23/05/2023, com os 6 jogos que faltavam dados 0-3 contra ele; a RSSSF põe os dois fora da classificação ("-."); a matriz da Wikipédia troca o mando dos dois jogos do returno entre o Mendiola 1991 e o Kaya-Iloilo (os placares são os mesmos, do lado de cada clube); sem o ogol (a edição dele está vazia), fica a RSSSF; o ogol não tem os jogos da temporada (a edição dele está vazia); autores dos gols e cartões das súmulas do transfermarkt em 64 de 64 jogos (223 gols, 220 cartões)
- 2024: turno único com 15 clubes (abril a julho de 2024); os 5 últimos não foram readmitidos; a matriz da Wikipédia diverge em 5 placares (Cebu FC 4-0 Loyola, Cebu FC 5-0 Philippine Air Force, Aguilas-UMak 5-0 Don Bosco Garelli United, Cebu FC 1-0 Aguilas-UMak e Philippine Army 0-1 Maharlika); o ogol dá os 105 jogos iguais à RSSSF, e a tabela da Wikipédia é igual à da RSSSF: os erros são da matriz; autores dos gols e cartões das súmulas do transfermarkt em 105 de 105 jogos (569 gols, 309 cartões)
- 2024/25: turno e returno com 10 clubes (setembro de 2024 a abril de 2025); o campeão é o 1º da fase regular; a Final Series dos 4 primeiros (abril e maio de 2025) vale uma vaga na Shopee Cup e é outra competição (RSSSF: "the champions and the qualifiers for the AFC club competitions are determined in the regular season"): não entra; o United City desistiu antes do começo; a matriz da Wikipédia diverge em 2 placares (Philippine Youth National Team 2-1 Mendiola 1991 e One Taguig 4-0 Philippine Youth National Team), que o ogol dá iguais à RSSSF; o ogol dá o Maharlika x Cebu FC de 23/11/2024 com o mando trocado, e a RSSSF e a Wikipédia concordam: fica a RSSSF; 5 jogo(s) com o mando do ogol e da Wikipédia, que concordam contra a RSSSF: 2024-11-13 Kaya-Iloilo 3-2 Loyola (Filipinas); 2025-04-02 Stallion Laguna 3-1 Cebu FC; 2025-02-09 Kaya-Iloilo 4-1 Philippine Youth National Team; 2025-04-02 Loyola (Filipinas) 0-1 Kaya-Iloilo; 2025-04-06 Cebu FC 1-0 Stallion Laguna; autores dos gols e cartões das súmulas do transfermarkt em 89 de 89 jogos (304 gols, 315 cartões)
- 2025/26: turno e returno com 11 clubes (fase regular, 22 rodadas) e depois os 6 primeiros na Final Series e os 5 últimos no grupo de classificação, cada um em turno único, com os pontos da fase regular; o campeão é o 1º da Final Series; a matriz da Wikipédia diverge em 8 placares (Mendiola 1991 0-9 Cebu FC, Tuloy 1-6 Kaya-Iloilo, Don Bosco Garelli United 9-1 Philippine Army, Stallion Laguna 1-1 One Taguig, One Taguig 3-0 Don Bosco Garelli United, Philippine Army 1-7 Don Bosco Garelli United, One Taguig 2-1 Stallion Laguna e Stallion Laguna 2-2 Aguilas-UMak), que o ogol dá iguais à RSSSF; a tabela da Wikipédia dá o Mendiola 1991 com 21-109 no grupo de classificação, e os jogos (RSSSF e ogol) somam 21-110, como a RSSSF; classificação: o grupo do título (1º ao 6º) e o de classificação (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo; autores dos gols e cartões das súmulas do transfermarkt em 135 de 135 jogos (648 gols, 468 cartões)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- United City: 4
- Kaya-Iloilo: 3
- Manila Digger: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2017 | United City | Global Cebu |
| 2018 | United City | Kaya-Iloilo |
| 2019 | United City | Kaya-Iloilo |
| 2020 | United City | Kaya-Iloilo |
| 2022/23 | Kaya-Iloilo | Cebu FC |
| 2024 | Kaya-Iloilo | Cebu FC |
| 2024/25 | Kaya-Iloilo | Manila Digger |
| 2025/26 | Manila Digger | One Taguig |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2018: Stallion Laguna -3
- 2018: JPV Marikina -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/phi-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **2018 · 1:** «JPV               awd Davao Aguilas     [awarded 0-3; match not played due to
[Jun 10]                                 adverse weather and unplayable pitch]» → «JPV               awd Davao Aguilas     [awarded 0-3; match not played due to adverse weather and unplayable pitch]
[Jun 10]»: a nota do JPV x Davao Aguilas (dado 0-3) continua na linha da data seguinte, "[Jun 10]", e o resto da nota virava o título da rodada (os jogos de baixo perdiam o número da rodada)
- **2022/23 · 1:** «-.United City FC                 withdrew at halfway stage;
   record at withdrawal:          12   7  3  2  27-13  24» → «-.United City FC                 12   7  3  2  27-13  24  withdrew at halfway stage»: a linha do United City (desistiu na metade; "record at withdrawal: 12 7 3 2 27-13 24") vem em duas linhas, com os números na de baixo: fica numa linha só, com os mesmos números
- **2024/25 · 1:** «Loyola              awd Davao Aguilas       [awarded 0-3; cancelled for
Maharlika Taguig    1-4 Stallion Laguna      undisclosed reasons]» → «Loyola              awd Davao Aguilas       [awarded 0-3; cancelled for undisclosed reasons]
Maharlika Taguig    1-4 Stallion Laguna»: a nota do Loyola x Davao Aguilas (dado 0-3) continua ao lado do jogo de baixo

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **2019:** a tabela da Wikipédia dá o Philippine Air Force com 18-85 nos gols; os jogos da RSSSF e a própria matriz da Wikipédia somam 18-86, como a tabela da RSSSF; os dois placares do United City x Kaya-Iloilo da matriz da Wikipédia (2-0 e 0-1) divergem da RSSSF (1-0 e 0-2; o ogol confirma o 1-0), com os mesmos gols no par
- **2022/23:** a matriz da Wikipédia troca o mando dos dois jogos do returno entre o Mendiola 1991 e o Kaya-Iloilo (os placares são os mesmos, do lado de cada clube); sem o ogol (a edição dele está vazia), fica a RSSSF
- **2024:** a matriz da Wikipédia diverge em 5 placares (Cebu FC 4-0 Loyola, Cebu FC 5-0 Philippine Air Force, Aguilas-UMak 5-0 Don Bosco Garelli United, Cebu FC 1-0 Aguilas-UMak e Philippine Army 0-1 Maharlika); o ogol dá os 105 jogos iguais à RSSSF, e a tabela da Wikipédia é igual à da RSSSF: os erros são da matriz
- **2024/25:** a matriz da Wikipédia diverge em 2 placares (Philippine Youth National Team 2-1 Mendiola 1991 e One Taguig 4-0 Philippine Youth National Team), que o ogol dá iguais à RSSSF; o ogol dá o Maharlika x Cebu FC de 23/11/2024 com o mando trocado, e a RSSSF e a Wikipédia concordam: fica a RSSSF
- **2025/26:** a matriz da Wikipédia diverge em 8 placares (Mendiola 1991 0-9 Cebu FC, Tuloy 1-6 Kaya-Iloilo, Don Bosco Garelli United 9-1 Philippine Army, Stallion Laguna 1-1 One Taguig, One Taguig 3-0 Don Bosco Garelli United, Philippine Army 1-7 Don Bosco Garelli United, One Taguig 2-1 Stallion Laguna e Stallion Laguna 2-2 Aguilas-UMak), que o ogol dá iguais à RSSSF; a tabela da Wikipédia dá o Mendiola 1991 com 21-109 no grupo de classificação, e os jogos (RSSSF e ogol) somam 21-110, como a RSSSF

### Identidade dos clubes

Regras em `coleta/phi-1/clubes_phi.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Philippines Football League (phi-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista
de campeões) aponta para um clube.

Nome de exibição: o último nome que o clube usou na PFL, sem o patrocinador e sem o "FC" ("Dynamic Herb Cebu FC" ->
Cebu FC, como o artigo da Wikipédia, "Cebu F.C.", "also known as Dynamic Herb Cebu FC for sponsorship reasons";
"Globe Green Archers United" -> Green Archers United). Exceções, com o motivo:
- Mendiola 1991: o nome de 2025/26, "Valenzuela PB-Mendiola", é a parceria de uma temporada com a cidade de Valenzuela
  (o artigo continua "Mendiola F.C. 1991" e dá o escudo "As Valenzuela PB-Mendiola (2025-2026)");
- Global Cebu: o nome oficial nas três temporadas da PFL (RSSSF 2019: "official name is Global Cebu FC due to licensing
  issues; however, the club refers to itself as Global Makati FC"); o artigo hoje é "Global Makati F.C.";
- Loyola (Filipinas): "Loyola" já é de um clube de outro país no banco; a cidade mudou (Manila até 2024, Victorias em
  2024/25), então o nome leva o país, como "Al-Nasr (Bahrein)" no bhr-1;
- Philippine Air Force e Philippine Army: os nomes oficiais (os artigos e a RSSSF), porque "Air Force" e "Army" já são
  de clubes de outros países no banco.

Identidade (regra D-29 a: (1) troca de nome ou mudança de cidade do mesmo clube = mesmo clube; (2) compra ou
transferência da vaga e refundação = outro clube; (3) a venda do clube que guarda a história é o mesmo clube; (4) a
fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes na Wikipédia
em inglês (data/coleta/phi-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pela lista de campeões
da RSSSF (rsssf/philchamp.html):
- United City = Ceres-Negros (2017 a 2019) = Ceres-La Salle (UFL, fora do escopo): o artigo ("From 2012 to 2020, the
  club was known as Ceres ... renamed Ceres-Negros in 2017"; "Yanson was forced to sell the club ... renamed United
  City") e a RSSSF ("Ceres-Negros FC were renamed United City FC", 2020; a lista conta os 4 títulos juntos). A venda de
  2020 levou o clube com a história e mudou a sede de Bacolod para Capas (regras 1 e 3). Saiu no meio de 2022/23 e
  antes de 2024/25;
- Kaya-Iloilo = Kaya FC Makati (2017) = Kaya FC (2018): o artigo ("Founded in 1996 as Kaya Futbol Club in Makati";
  mudou para Iloilo em 2018) e a RSSSF ("Kaya FC were renamed Kaya-Iloilo FC", 2019);
- Loyola (Filipinas) = FC Meralco Manila (2017) = Loyola FC (2024) = Loyola FC Victorias (2024/25): o artigo ("Founded
  as Loyola Agila Football Club in 2006, the club changed its name to Loyola Meralco Sparks in 2011 ... In 2017, the
  club changed its name to Meralco Manila ... In January 2018 ... renamed Loyola Football Club"; o artigo "F.C.
  Meralco Manila" redireciona para o "Loyola F.C."); a RSSSF de 2024/25: "Loyola had represented Manila in the 2024
  season";
- Global Cebu = Global (UFL) = Global Makati: o artigo ("In 2017, the club moved to Cebu City and renamed itself to
  Global Cebu F.C."); o "United Makati" de 2019, que não confirmou a participação na PFL, é o mesmo clube;
- Stallion Laguna = Stallion FC (UFL; "the club moved to the Biñan Football Stadium in Biñan, Laguna in 2016");
- Aguilas-UMak = Davao Aguilas (2017, 2018, 2024, 2024/25): o artigo ("It was formerly known as Davao Aguilas Football
  Club"; a pausa de 2019 a 2023 não refundou o clube: "the club resumed operations again in July 2020") e a RSSSF
  ("Davao Aguilas were renamed Aguilas-UMak", 2025/26; mudou para Makati);
- Mendiola 1991 = Mendiola FC 1991 = Valenzuela PB-Mendiola (2025/26; RSSSF: "Mendiola 1991 were renamed Valenzuela
  PB-Mendiola");
- Maharlika = Maharlika Manila (2020, 2022/23) = Maharlika Taguig (2024, 2024/25): a RSSSF ("Maharlika Manila FC were
  renamed Maharlika Taguig FC", 2024; "Maharlika Taguig were renamed Maharlika", 2025/26);
- Cebu FC = Dynamic Herb Cebu (o patrocinador; o artigo "Cebu F.C.");
- Green Archers United = Globe Green Archers United (2019, na Philippine Premier League, fora do escopo);
- JPV Marikina = JP Voltes (UFL): o artigo ("Japan Philippines Voltes Marikina Football Club, commonly known as JP
  Voltes");
- Don Bosco Garelli United = DB Garelli = Garelli United (ogol);
- separados: o Azkals Development Team (2020 e 2022/23, o time de base da federação; "-." na tabela de 2022/23) e o
  Philippine Youth National Team (2024/25, a seleção de base da federação que o artigo da temporada chama de "PFF
  Developmental Team"): a RSSSF diz que "it is yet to be confirmed whether Philippine Youth National Team is a
  continuation of the Azkals Development Team"; ficam dois clubes. Confirmado em 24/12/2026: o ADT era um clube
  (fundado em 2020, "managed similar to a professional club") que saiu da PFL em 23/05/2023; o artigo da temporada de
  2024/25 diz que a liga anunciou "the participation of the Philippine national youth team as the PFF Developmental
  Team, similar to the previous Azkals Development Team", e o artigo da seleção sub-20 diz que ela jogou a PFL de
  2024/25 como "PFF Youth National Team" (a seleção, e não o clube de 2020).

País: todos PHI (nenhum convidado de fora na PFL).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a UFL (United Football League, 2009/10 a 2016, liga de Manila, que pode virar competição à parte), a lista "nacional" antiga da RSSSF e da Wikipédia (1911 a 2014/15: torneios de Manila, seleções provinciais e o PFF National Men's Club Championship, uma copa), a Philippine Premier League de 2019 (abandonada depois de dois jogos, sem a sanção da federação), a Final Series de 2024/25 (outra competição: vale uma vaga na Shopee Cup, e o campeão sai da fase regular), as copas (Copa Paulino Alcantara, UFL Cup, Aboitiz Football Cup) e a 2026/27 (em andamento).
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/phi-1.md`):

- PHI1-001 (baixa) C mando — 2024/25: a matriz da Wikipédia en da temporada dá "match_MAH_DHC=0–1" (Maharlika em casa) e "match_DHC_MAH=3–0", como a RSSSF; o ogol e o transfermarkt (PFL1, saison 2024) põem o Cebu em casa nos dois jogos, o que não fecha num t

## 10. Arquivos e comandos

Código em `coleta/phi-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga das Filipinas ("Philippines League"; a edição 2025/26 é a 220734, achada pela página do país, |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do futebol das Filipinas para data/coleta/phi-1/rsssf/: a lista de campeões |
| `baixar_transfermarkt.py` | Baixa do transfermarkt (competição PFL1), para data/coleta/phi-1/transfermarkt/ (pendências de fonte de 30/12/2026): |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/phi-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da Philippines Football League pela lista da RSSSF (data/coleta/phi-1/rsssf/philchamp.html), |
| `clubes_phi.py` | Identidade dos clubes da Philippines Football League (phi-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista |
| `explicacoes.py` | Correções e casos especiais da Philippines Football League (phi-1), com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da PFL, já com o nome de exibição dos clubes (clubes_phi.py). A temporada é a da lista |
| `importar.py` | Monta o pacote da Philippines Football League (phi-1) em data/coleta/phi-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da Philippines Football League (data/coleta/phi-1/rsssf/, pasta tablesp/ da RSSSF). |
| `parte2.py` | Temporadas da PFL em fases, pela página da RSSSF. Cópia adaptada do coleta/cam-1/parte2.py (o mesmo mecanismo: o |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/phi-1.md) a partir do pacote e de data/coleta/phi-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela e matrizes de resultados dos artigos de temporada da PFL na Wikipédia em inglês |

- Fontes baixadas: `data/coleta/phi-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-phi-1/`.
- Pacote: `data/coleta/phi-1/pacote/`; relatório: `docs/coleta/phi-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/phi-1/baixar_ogol.py
python coleta/phi-1/baixar_rsssf.py
python coleta/phi-1/baixar_transfermarkt.py
python coleta/phi-1/baixar_wikipedia.py
python coleta/phi-1/importar.py
python coleta/phi-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py phi-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

