# Campeonato Guamês (1ª divisão) — coleta de dados

Gerado por `python coleta/gum-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/gum-1/pacote/`.

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a 1ª divisão de Guam (Guam Soccer League,
Budweiser Guam Men's Soccer League, G-League; a Håya Division desde 2025), de 1990 a 2026, a lista oficial inteira da
RSSSF (`guamchamp.html`, "Number of (Overall) Championships (34; since 1990)", atualizada em 09/11/2026), a mesma da
Wikipédia: 34 edições com campeão e 2019/20 sem campeão (abandonada pela covid, com a tabela do abandono); uma edição
por ano. Títulos: Guam Shipyard 9, Rovers FC (Guam) 7, Quality Distributors 6, University of Guam 4, Wings FC 3, Tumon Soccer Club 2, Anderson Bombers 1, Guam U-18 1, Cars Plus FC 1.

Decisões do Guilherme (23/12/2026): (1) as seleções de base (U-19, U-18, U-17, U-16, U-15, a Manhoben Lalåhi e a U16
National Academy) entram cada uma como clube à parte, com o nome da época; a Guam U-18 fica com o título de 2004; os
jogos "hors concours" da Fall de 2005 entram só com placar e fora da tabela; (2) de 2002 a 2006 entram os jogos com
placar e os W.O. com placar dado; as tabelas da RSSSF vão em tabelas_publicadas; o "quem ganhou, sem placar" ("bt",
"lt", "drw", "w/o") vai na observação da edição; (3) de 1998 a 2006 a Spring League e a Fall League ficam na mesma
edição, como fases, com a final geral de 2000 como fase à parte (a de 1998 e a de 1999 não têm o placar: o campeão e o
vice na edição); (4) 2017/18 com o NAPA Rovers campeão pelo playoff e a Isla de Ladrones (1ª da fase regular) na
observação; (5) o torneio de pré-temporada de 2022/23 fica fora; (6) a Fall Classic de 2010/11 e a GFA Cup ficam fora.

O que há em cada período: só o campeão de 1990 a 1997; o campeão e o vice em 1998 e 1999; de 2000 a 2006 a Spring e a
Fall com o que houver (poucos jogos em 2000 e 2001; de 2002 a 2006 dezenas por ano, muitos sem placar; tabelas
parciais ou "presumidas"); de 2007 em diante todos os jogos (turno único, ou turnos repetidos; em fases em 2017/18, 2024
e 2025). Autores dos gols só nas finais de 2017/18 e de 2024.

**Fora do pacote:** 2020/21 e 2021/22 (não houve); a 2026/27 (em andamento); a 2ª divisão (Division Two e Three, a
First Division de 2003 e 2004, a Amateur Soccer League de 2019/20 e 2022/23, a Lagu Division); a GFA Cup; a Fall
Classic de 2010/11; o torneio de pré-temporada de 2022/23; o Marianas Club Championship.

**Fontes:** RSSSF (`data/coleta/gum-1/rsssf/`, pasta `tablesg/`: a lista de campeões e as 25 páginas de temporada de
2000 a 2026); a temporada de cada página vem do rótulo da lista ("Guam 2003/04" é a liga de 2003; "Guam 2009/10" é a
`guam2010.html`; ver `ler_rsssf.ARQUIVO`); ogol (competição "liga-guam", id 630: jogos de 2008/09 a 2014/15, de 2017/18
a 2018/19 e de 2022/23 a 2026, com os rótulos do seletor deslocados: o jogo vai para a edição pelas datas;
`fontes.OGOL_EDICOES`; `data/coleta/gum-1/ogol/` e `data/cache/ogol-gum-1/`); Wikipédia em inglês (o artigo da liga,
com a lista de campeões e os artilheiros desde 2006; os artigos das temporadas, com a tabela, de 2006, 2007 e de 2007/08
a 2019/20, e a matriz de resultados de 2016/17; os artigos dos clubes em `data/coleta/gum-1/wikipedia/clubes/`).

**Clubes:** 59, todos de Guam (país novo: GUM). Nome sem o patrocínio quando a fonte o separa; com o país quando o
nome já existe em outro país ("Rovers FC (Guam)", "Islanders FC (Guam)", "Tigers FC (Guam)", "Navy (Guam)", "Pumas
(Guam)"). Identidade pela regra D-29 a (motivos no `coleta/gum-1/clubes_gum.py`): Guam Shipyard = Continental
Micronesia G-Force = Coors Light Silver Bullets = Staywell Zoom = Shipyard Haya (9 títulos, como a RSSSF conta); Tumon
Soccer Club = Tumon Taivon = CSX Tumon Club; University of Guam = UOG Tritons = Tumon FC University of Guam (2024);
Quality Distributors = Quality Distribution (o antigo "Wolverines I") = Quality Wolverines; Rovers FC = NAPA Rovers;
Strykers FC = Paintco Strykers = Benjamin Moore Strykers = Bank of Guam Strykers; Southern Cobras = Team No Ka Oi = NO
KA OI Guam SC; Crushers FC = Orange Crushers = Mobil Crushers = IT&E Crushers = Bank of Guam Crushers; Blue Dragons =
Coretech Blue Dragons = CoreTech; Toyota 4-Runners = AK 4-Runners = Masters (2002); Pumas (Guam) = IT&E Pumas;
Anderson Bombers = Anderson Soccer Club (1998) = Wild Bill's II (2008/09). À parte: os times B e reservas (Blue Dragons
B, Strykers B, Bobcat Rovers), o Haya United, o RII Wolverines, o Carpet Masters (sem prova de ser o Tumon Taivon), o
Beercelona (o "Strykers FC Beercelona" de 2024) e cada seleção de base.

**Regras:** placar oficial; o jogo dado ("awd") com o placar dado e o de campo na observação; a derrota por 0-3 dada
aos dois clubes (2017/18) sem placar, com `resultado_especial` "awd"; os jogos sem placar fora, na observação; os
jogos anulados da U16 National Academy (2025) fora, na observação; o jogo não jogado ("n/p") fora. Mando: o da lista da
RSSSF (os jogos são quase todos no mesmo campo, o da GFA em Dededo e Harmon; os turnos repetidos dão o mesmo par com o
mesmo mando, daí os avisos "mesmo mando repetido" da varredura). Classificação: a tabela final da RSSSF, com o campeão em
cima; nas edições em fases, o mata-mata e depois a tabela (de 2000 a 2006, a Fall League, depois os clubes que só
jogaram a Spring, sem os números); os eliminados na mesma rodada do mata-mata pela tabela da fase regular (uma tabela só;
em 2024 a tabela geral das três fases de grupos, com os números levados). O jogo da rodada de vários dias ("[Jun 7,8]",
"[Sep 15-17]", 2006) fica sem data, com "data entre 7 e 8/06 (a página dá só o intervalo)" (D-228). Pontos por vitória: 3 em todas as edições com tabela. Artilheiro: o publicado (a lista
"Topscorers" da RSSSF; a tabela "Top goalscorers" da Wikipédia, que cita a GFA).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições de 2007 em diante e nas fases
completas de 2004 e 2006); a tabela da RSSSF contra a da Wikipédia (igual em todas, menos 2016/17, que vem do
Soccerway); os placares da RSSSF contra os do ogol (iguais, menos jogos sem o placar lançado no ogol, "0-0", e 3 placares
explicados); a matriz de resultados da Wikipédia de 2016/17.

**Edições sem jogos:** 10 (1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999).

**Resumo:** 1328 jogos, 12 gols com autor; sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1990 |  | 0 | 0 | 0 | nenhuma | University of Guam | — |
| 1991 |  | 0 | 0 | 0 | nenhuma | University of Guam | — |
| 1992 |  | 0 | 0 | 0 | nenhuma | University of Guam | — |
| 1993 |  | 0 | 0 | 0 | nenhuma | University of Guam | — |
| 1994 |  | 0 | 0 | 0 | nenhuma | Tumon Soccer Club | — |
| 1995 |  | 0 | 0 | 0 | nenhuma | Guam Shipyard | — |
| 1996 |  | 0 | 0 | 0 | nenhuma | Guam Shipyard | — |
| 1997 |  | 0 | 0 | 0 | nenhuma | Tumon Soccer Club | — |
| 1998 |  | 0 | 0 | 0 | nenhuma | Anderson Bombers | Island Cargo |
| 1999 |  | 0 | 0 | 0 | nenhuma | Guam Shipyard | Carpet One |
| 2000 | 8 | 9 | 54 | 0 | RSSSF | Guam Shipyard | Navy (Guam) |
| 2001 | 8 | 8 | 31 | 0 | RSSSF | Guam Shipyard | — |
| 2002 | 10 | 41 | 230 | 0 | RSSSF | Guam Shipyard | — |
| 2003 | 14 | 62 | 471 | 0 | RSSSF | Guam Shipyard | — |
| 2004 | 9 | 42 | 228 | 0 | RSSSF | Guam U-18 | — |
| 2005 | 10 | 23 | 175 | 0 | RSSSF | Guam Shipyard | — |
| 2006 | 14 | 80 | 544 | 0 | RSSSF | Guam Shipyard | — |
| 2007 | 4 | 18 | 122 | 0 | RSSSF | Quality Distributors | Guam Shipyard |
| 2007/08 | 5 | 50 | 302 | 0 | RSSSF | Quality Distributors | Guam Shipyard |
| 2008/09 | 6 | 60 | 369 | 0 | RSSSF | Quality Distributors | Strykers FC |
| 2009/10 | 6 | 60 | 358 | 0 | RSSSF | Quality Distributors | Strykers FC |
| 2010/11 | 6 | 30 | 185 | 0 | RSSSF | Cars Plus FC | Quality Distributors |
| 2011/12 | 6 | 60 | 382 | 0 | RSSSF | Quality Distributors | Guam Shipyard |
| 2012/13 | 6 | 60 | 392 | 0 | RSSSF | Quality Distributors | Guam Shipyard |
| 2013/14 | 6 | 60 | 391 | 0 | RSSSF | Rovers FC (Guam) | Guam Shipyard |
| 2014/15 | 7 | 63 | 467 | 0 | RSSSF | Rovers FC (Guam) | Strykers FC |
| 2015/16 | 6 | 60 | 495 | 0 | RSSSF | Rovers FC (Guam) | Guam Shipyard |
| 2016/17 | 5 | 40 | 286 | 0 | RSSSF | Rovers FC (Guam) | Guam Shipyard |
| 2017/18 | 17 | 142 | 953 | 7 | RSSSF | Rovers FC (Guam) | LOA Heat |
| 2018/19 | 8 | 84 | 508 | 0 | RSSSF | Rovers FC (Guam) | Strykers FC |
| 2019/20 | 9 | 60 | 418 | 0 | RSSSF | — | — |
| 2022/23 | 5 | 30 | 213 | 0 | RSSSF | Wings FC | Strykers FC |
| 2024 | 15 | 105 | 944 | 5 | RSSSF | Wings FC | Rovers FC (Guam) |
| 2025 | 8 | 60 | 486 | 0 | RSSSF | Rovers FC (Guam) | Wings FC |
| 2026 | 7 | 21 | 170 | 0 | RSSSF | Wings FC | Rovers FC (Guam) |

## Conferência e observações, edição a edição

### 1990

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF e da Wikipédia); de 1990 a 1997 uma temporada por ano.

### 1991

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF e da Wikipédia).

### 1992

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF e da Wikipédia).

### 1993

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF e da Wikipédia).

### 1994

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Tumon Taivon (Tamuning)"; o artigo da Wikipédia da temporada só dá o campeão).

### 1995

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Continental Micronesia G-Force", o Guam Shipyard).

### 1996

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Continental Micronesia G-Force", o Guam Shipyard).

### 1997

- Formato: sem a tabela: só o campeão.
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Tumon Soccer Club", o Tumon Taivon de 1994).

### 1998

- Formato: sem a tabela: só o campeão e o vice.
- Jogos: nenhuma.
- só o campeão e o vice: a Spring League foi do Andersen Soccer Club e a Fall League do Island Cargo; o Anderson Soccer Club ganhou a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a data); de 1998 a 2006 houve a Spring e a Fall, e a final geral quando os campeões eram diferentes.

### 1999

- Formato: sem a tabela: só o campeão e o vice.
- Jogos: nenhuma.
- só o campeão e o vice: a Spring League foi do Carpet One e a Fall League dos Coors Light Silver Bullets (o Guam Shipyard), que ganharam a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a data).

### 2000

- Formato: Fall League: fase regular (8 clubes), semifinais, final; final geral.
- Jogos: RSSSF.
- a Spring League foi dos Coors Light Silver Bullets (o Guam Shipyard; a RSSSF só dá o campeão: "winners: Coors Light"); a Fall League, com 10 clubes, foi do Navy, que perdeu a final geral ("Overall Championship 2000") para os Coors Light por 4-2 em 21/01/2001; da Fall a RSSSF só tem 5 jogos da fase regular, o topo da tabela (sem os números), as semifinais e a final; os Coors Light: "played 23, won 20, drawn 2, lost 1" no ano.
- Fall League: fase regular: Tumon Soccer Club sem resultado contra Navy (Guam) [Dec 29]  [draw or away win] (RSSSF, sem placar).
- classificação: o vencedor e o vice da final geral, depois a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).

### 2001

- Formato: Spring League: fase regular (2 clubes), finais (1º, 3º e 5º lugares); Fall League: fase regular (2 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a Spring League foi dos Coors Light Silver Bullets ("Final Ranking" dos 6 do playoff, com três jogos de decisão das colocações em 29/04) e a Fall League do Staywell Zoom (os Coors Light com outro nome; "won both spring and fall season"); da fase regular das duas a RSSSF só tem um jogo e o topo da tabela.
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).
- fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Fall League: fase regular.

### 2002

- Formato: Spring League: fase regular (8 clubes), semifinais do 5º ao 8º lugar, semifinais, disputa do 7º lugar, disputa do 5º lugar, disputa do 3º lugar, final; Fall League: fase regular (9 clubes), repescagem, quartas de final, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- o Guam Shipyard (os Coors Light com outro nome; "possibly reorganised") ganhou a Spring e a Fall; a fase regular da Spring não tem nenhum placar na RSSSF (só a "Presumable Final Ranking" e o mata-mata); a Fall foi interrompida pela destruição do estádio pelo tufão Pongsona (dezembro de 2002), e a final foi em 26/01/2003; a tabela da Fall é "based on known/inferred results" (sem os gols da 1ª rodada).
- Spring League: fase regular: Quality Distributors não jogou com Blue Dragons (2002-02-10) [withdrew] (RSSSF, sem placar).
- Spring League: fase regular: 28 jogo(s) da lista da RSSSF sem resultado ("-"): Guam Shipyard x Pumas (Guam) (2002-02-10); Crushers FC x Carpet Masters (2002-02-10); University of Guam x Toyota 4-Runners (2002-02-10); Quality Distributors x Guam Insurance Adjusters (2002-04-14); Guam Shipyard x Crushers FC (2002-02-17); University of Guam x Carpet Masters (2002-02-17); Pumas (Guam) x Guam Insurance Adjusters (2002-02-17); Quality Distributors x Toyota 4-Runners (2002-02-17); Pumas (Guam) x Quality Distributors (2002-03-03); Guam Shipyard x Guam Insurance Adjusters (2002-03-03); Crushers FC x University of Guam (2002-03-03); Toyota 4-Runners x Carpet Masters (2002-03-03); University of Guam x Guam Shipyard (2002-03-10); Carpet Masters x Quality Distributors (2002-03-10); Guam Insurance Adjusters x Toyota 4-Runners (2002-03-10); Pumas (Guam) x Crushers FC (2002-03-10); Carpet Masters x Pumas (Guam) (2002-03-17); Quality Distributors x University of Guam (2002-03-17); Toyota 4-Runners x Guam Shipyard (2002-03-17); Guam Insurance Adjusters x Crushers FC (2002-03-17); University of Guam x Guam Insurance Adjusters (2002-03-24); Pumas (Guam) x Toyota 4-Runners (2002-03-24); Guam Shipyard x Carpet Masters (2002-03-24); Crushers FC x Quality Distributors (2002-03-24); Carpet Masters x Guam Insurance Adjusters (2002-04-07); Crushers FC x Toyota 4-Runners (2002-04-07); University of Guam x Pumas (Guam) (2002-04-07); Quality Distributors x Guam Shipyard (2002-04-07).
- Spring League: disputa do 7º lugar: Quality Distributors ganhou de Carpet Masters (2002-05-05) (RSSSF, sem placar).
- Fall League: fase regular: Guam Shipyard ganhou de Guam Insurance Adjusters (RSSSF, sem placar).
- Fall League: fase regular: Pumas (Guam) ganhou de Quality Distributors (RSSSF, sem placar).
- Fall League: fase regular: Crushers FC ganhou de Toyota 4-Runners (RSSSF, sem placar).
- Fall League: fase regular: Carpet Masters ganhou de Blue Dragons (RSSSF, sem placar).
- Fall League: fase regular: Toyota 4-Runners perdeu para Carpet Masters (2002-09-15) (RSSSF, sem placar).
- Fall League: fase regular: Guam Insurance Adjusters ganhou de Toyota 4-Runners (2002-10-27) (RSSSF, sem placar).
- Fall League: fase regular: Toyota 4-Runners jogo dado, sem o placar, contra Pumas (Guam) (2002-11-03) [Pumas dns] (RSSSF, sem placar).
- Fall League: fase regular: 2 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Tigers FC (Guam) (2002-10-27); Crushers FC x Blue Dragons (2002-10-27).
- Fall League: fase regular: 27 dos 34 jogos da tabela na RSSSF.
- Fall League: repescagem: Blue Dragons perdeu para Tigers FC (Guam) (2002-11-17) (RSSSF, sem placar).
- Fall League: semifinais: Crushers FC perdeu para Guam Shipyard (2002-12-01) (RSSSF, sem placar).
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).
- fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: fase regular, Spring League: disputa do 7º lugar, Fall League: repescagem.

### 2003

- Formato: Spring League: fase regular (12 clubes), quartas de final, semifinais, disputa do 3º lugar, final; Fall League: fase regular (8 clubes).
- Jogos: RSSSF.
- o Guam Shipyard ganhou a Spring (com 12 clubes, mata-mata dos 8 primeiros) e a Fall ("Premier Division 2003/04", de novembro de 2003 a janeiro de 2004, a primeira vez com duas divisões; "apparently no playoffs"); a página da RSSSF se chama "Guam 2003/04"; vale o rótulo da lista, 2003.
- Spring League: fase regular: Tigers FC (Guam) perdeu para Crushers FC (2003-03-16) (RSSSF, sem placar).
- Spring League: fase regular: Pumas (Guam) ganhou de Blue Dragons B (2003-03-16) (RSSSF, sem placar).
- Spring League: fase regular: Quality Distributors ganhou de Frank Cable (2003-05-25) [by forfeit] (RSSSF, sem placar).
- Spring League: fase regular: Dededo A ganhou de Blue Dragons (2003-06-01) [by forfeit] (RSSSF, sem placar).
- Spring League: fase regular: Blue Dragons B ganhou de Frank Cable (2003-06-01) [by forfeit] (RSSSF, sem placar).
- Spring League: fase regular: Dededo B perdeu para Quality Distributors (2003-06-08) (RSSSF, sem placar).
- Spring League: fase regular: Frank Cable abandonado contra Tigers FC (Guam) (2003-06-15) [abandoned at 0-9 at half-time; Frank Cable started with only 7 players] (RSSSF, sem placar).
- Spring League: fase regular: Tigers FC (Guam) ganhou de Blue Dragons (2003-06-22) [forfeit Dragons] (RSSSF, sem placar).
- Spring League: fase regular: 6 jogo(s) da lista da RSSSF sem resultado ("-"): Carpet Masters x Toyota 4-Runners (2003-03-16); Dededo A x Frank Cable (2003-05-18); Crushers FC x Blue Dragons (2003-05-25); Frank Cable x Crushers FC (2003-06-08); Guam Shipyard x Carpet Masters (2003-06-08); Toyota 4-Runners x Dededo A (2003-06-08).
- Spring League: semifinais: Guam Shipyard empatou com Crushers FC (2003-08-10) [aet, 5-4 pen] (RSSSF, sem placar).
- Fall League: fase regular: Tigers FC (Guam) jogo dado, sem o placar, contra Carpet Masters (2003-12-07) [forfeit Tigers] (RSSSF, sem placar).
- Fall League: fase regular: Quality Distributors adiado contra Guam Korea TV (2003-12-07) (RSSSF, sem placar).
- Fall League: fase regular: Pumas (Guam) ganhou de Tigers FC (Guam) (2003-12-28) [by forfeit] (RSSSF, sem placar).
- Fall League: fase regular: Guam U-19 ganhou de Toyota 4-Runners (2003-12-28) [by forfeit] (RSSSF, sem placar).
- Fall League: fase regular: Guam Shipyard adiado contra Guam U-19 (2004-01-04) (RSSSF, sem placar).
- Fall League: fase regular: 15 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Pumas (Guam) (2003-11-02); Toyota 4-Runners x Carpet Masters (2003-11-02); Guam U-19 x Tigers FC (Guam) (2003-11-02); Guam Shipyard x Guam Korea TV (2003-11-02); Pumas (Guam) x Tigers FC (Guam) (2003-11-09); Quality Distributors x Guam U-19 (2003-11-09); Guam Korea TV x Pumas (Guam) (2003-11-30); Toyota 4-Runners x Quality Distributors (2003-11-30); Pumas (Guam) x Guam Shipyard (2003-12-14); Guam Korea TV x Tigers FC (Guam) (2003-12-14); Toyota 4-Runners x Carpet Masters (2004-01-04); Pumas (Guam) x Guam Korea TV (2004-01-04); Quality Distributors x Guam Korea TV (2004-01-18); Guam Shipyard x Guam U-19 (2004-01-18); Guam Korea TV x Guam U-19 (2004-01-25).
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).

### 2004

- Formato: Spring League: fase regular (7 clubes), quartas de final, semifinais, disputa do 3º lugar, final; Fall League: fase regular (6 clubes), disputa do 3º lugar, final.
- Jogos: RSSSF.
- a seleção sub-18 (Guam U-18) ganhou a Spring (final 5-0 contra o IT&E Pumas) e a Fall (final 4-0 contra o Guam Shipyard, em 30/01/2005), como a RSSSF e a Wikipédia contam (decisão do Guilherme (1)); Crushers, Carpet Masters e GKTV não entraram na Fall ("presumably relegated": presumido, sem prova, por isso sem a marca de rebaixado; os Crushers voltaram na Spring de 2005); Blue Dragons e Big Blue subiram.
- Spring League: fase regular: Guam Korea TV perdeu para Carpet Masters (2004-04-18) (RSSSF, sem placar).
- Spring League: fase regular: Quality Distributors ganhou de Carpet Masters (2004-04-25) (RSSSF, sem placar).
- Spring League: fase regular: Guam Korea TV perdeu (ou empatou) para Guam U-18 (2004-04-25) (RSSSF, sem placar).
- Spring League: fase regular: Guam U-18 ganhou de Crushers FC (2004-05-02) (RSSSF, sem placar).
- Spring League: fase regular: Pumas (Guam) ganhou de Guam Korea TV (2004-05-02) (RSSSF, sem placar).
- Spring League: fase regular: Carpet Masters perdeu para Guam Shipyard (2004-05-02) (RSSSF, sem placar).
- Spring League: fase regular: Guam Korea TV perdeu para Crushers FC (2004-05-09) (RSSSF, sem placar).
- Spring League: fase regular: Guam Shipyard empatou com Pumas (Guam) (2004-05-09) (RSSSF, sem placar).
- Spring League: fase regular: Quality Distributors empatou com (ou perdeu para) Guam U-18 (2004-05-09) (RSSSF, sem placar).
- Spring League: fase regular: Guam Korea TV perdeu para Quality Distributors (2004-05-16) [by default] (RSSSF, sem placar).
- Spring League: fase regular: Pumas (Guam) ganhou de Carpet Masters (2004-05-16) (RSSSF, sem placar).
- Spring League: fase regular: Guam Shipyard ganhou de Crushers FC (2004-05-16) (RSSSF, sem placar).
- Spring League: fase regular: Guam Korea TV perdeu para Guam Shipyard (2004-05-23) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC ganhou de Carpet Masters (2004-06-13) [by default] (RSSSF, sem placar).
- Spring League: quartas de final: Quality Distributors ganhou de Carpet Masters (2004-07-04) (RSSSF, sem placar).
- Spring League: quartas de final: Guam U-18 ganhou de Crushers FC (2004-07-04) (RSSSF, sem placar).
- Spring League: semifinais: Pumas (Guam) ganhou de Quality Distributors (2004-07-11) (RSSSF, sem placar).
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).
- fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: quartas de final.

### 2005

- Formato: Spring League: fase regular (8 clubes), disputa do 5º lugar, disputa do 3º lugar, final; Fall League: fase regular (7 clubes), rodada preliminar, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- o Guam Shipyard ganhou a Spring (final 6-0 contra o Quality Distributors) e a Fall (4-3 na prorrogação contra os Crushers); na Spring a RSSSF tem só parte dos jogos ("FSM Recycling played only 3 matches, all others were forfeits"); na Fall a seleção sub-19 e a sub-16 jogaram "hors concours": os jogos com placar entram, fora da tabela (decisão do Guilherme (1)).
- a tabela da Fall League da RSSSF não fecha ("W-D-L records do not add up for any teams bar Crushers; 5 more wins than losses; total goal difference +15"): parece contar só as vitórias contra as seleções de base ("hors concours"), sem os empates e as derrotas; e a RSSSF só tem 6 dos 15 jogos entre os 5 clubes da tabela; fica a tabela da RSSSF em tabelas_publicadas; os artilheiros da fase regular da Fall (Randy Espinosa, da sub-19, e Eric Sotto, da sub-16, com 12) ficam fora da tabela de artilheiros (um torneio só).
- Spring League: fase regular: Quality Distributors ganhou de Military United (2005-04-15) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC ganhou de Pumas (Guam) (2005-04-17) (RSSSF, sem placar).
- Spring League: fase regular: Big Blue perdeu para Guam Shipyard (2005-04-17) (RSSSF, sem placar).
- Spring League: fase regular: FSM Recycling perdeu por W.O. para Military United (2005-04-23) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC ganhou por W.O. de Big Blue (2005-04-23) (RSSSF, sem placar).
- Spring League: fase regular: Military United adiado contra Crushers FC (2005-05-01) (RSSSF, sem placar).
- Spring League: fase regular: Pumas (Guam) perdeu por W.O. para FSM Recycling (2005-06-17) (RSSSF, sem placar).
- Spring League: fase regular: Guam U-16 perdeu para Quality Distributors (2005-05-06) (RSSSF, sem placar).
- Spring League: fase regular: FSM Recycling adiado contra Crushers FC (2005-05-07) (RSSSF, sem placar).
- Spring League: fase regular: Big Blue adiado contra Pumas (Guam) (2005-05-07) (RSSSF, sem placar).
- Spring League: fase regular: Military United adiado contra Guam Shipyard (2005-05-07) (RSSSF, sem placar).
- Spring League: fase regular: Pumas (Guam) ganhou por W.O. de Military United (2005-06-12) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC ganhou por W.O. de FSM Recycling (2005-06-04) (RSSSF, sem placar).
- Spring League: fase regular: Big Blue ganhou por W.O. de Pumas (Guam) (2005-06-05) [Pumas could field only 6 players] (RSSSF, sem placar).
- Spring League: fase regular: 9 jogo(s) da lista da RSSSF sem resultado ("-"): Guam U-16 x FSM Recycling (2005-04-17); Military United x Guam U-16 (2005-05-15); Guam Shipyard x Crushers FC (2005-05-20); Quality Distributors x FSM Recycling (2005-05-21); Military United x Big Blue (2005-05-21); Pumas (Guam) x Guam U-16 (2005-05-21); Guam U-16 x Crushers FC (2005-05-29); Big Blue x Quality Distributors (2005-05-29); Guam Shipyard x FSM Recycling (2005-05-29).
- Spring League: disputa do 5º lugar: Big Blue ganhou por W.O. de FSM Recycling (2005-06-18) (RSSSF, sem placar).
- Fall League: fase regular: 11 jogo(s) da lista da RSSSF sem resultado ("-"): Guam U-16 x Guam U-19 (2005-10-11); Guam U-19 x Big Blue (2005-09-30); Crushers FC x Guam U-16 (2005-10-02); Quality Distributors x Big Blue (2005-10-12); Guam U-19 x Crushers FC (2005-10-14); Guam U-19 x Quality Distributors (2005-10-21); Crushers FC x Blue Dragons (2005-11-09); Quality Distributors x Crushers FC (2005-10-26); Blue Dragons x Guam U-16 (2005-10-28); Guam U-16 x Quality Distributors (2005-11-06); Big Blue x Blue Dragons (2005-11-11).
- Fall League: fase regular: 6 dos 15 jogos da tabela na RSSSF.
- Fall League: rodada preliminar: Big Blue ganhou de Blue Dragons (2005-12-01) (RSSSF, sem placar).
- Fall League: disputa do 3º lugar: 1 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Big Blue (2005-12-07).
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).
- fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: disputa do 5º lugar, Fall League: rodada preliminar, Fall League: disputa do 3º lugar.

### 2006

- Formato: Spring League: fase regular (5 clubes), semifinais, disputa do 3º lugar, final; Fall League: fase regular (12 clubes).
- Jogos: RSSSF.
- o Guam Shipyard ganhou a Spring (5 clubes, semifinais e final) e a Fall (12 clubes em turno único, sem playoff; a 2ª divisão foi extinta); na Fall a seleção sub-17 e a sub-15 jogaram como clubes.
- a tabela da Fall League da RSSSF fecha com os 66 jogos; a federação dava outros gols a três clubes ("[46-12?]" ao Quality Distributors, "[43-44?]" à sub-15 e "[6-68?]" ao Han Ma Um): a RSSSF explica que a GFA contou a vitória do Quality sobre a sub-15 na 1ª rodada como 2-0 para a sub-15 e o 8-0 sobre o Han Ma Um como 16-0; ficam os números da RSSSF; artilheiros só de um torneio (a Spring: Zach Pangelinan, do Shipyard, 10; a Fall, pela Wikipédia: Eric Sotto, da sub-17, 32), fora da tabela de artilheiros.
- Spring League: fase regular: Crushers FC perdeu para Guam Shipyard (2006-04-30) (RSSSF, sem placar).
- Spring League: fase regular: Quality Distributors ganhou de Samurai Restaurant (2006-04-30) (RSSSF, sem placar).
- Spring League: fase regular: Guam Shipyard ganhou de Samurai Restaurant (2006-05-02) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC perdeu para Quality Distributors (2006-05-11) (RSSSF, sem placar).
- Spring League: fase regular: Guam Shipyard ganhou de Dodge Rams (2006-05-12) (RSSSF, sem placar).
- Spring League: fase regular: Samurai Restaurant perdeu para Crushers FC (2006-06-01) (RSSSF, sem placar).
- Spring League: fase regular: Samurai Restaurant perdeu para Dodge Rams (2006-05-14) (RSSSF, sem placar).
- Spring League: fase regular: Crushers FC perdeu para Guam Shipyard (2006-05-16) (RSSSF, sem placar).
- Spring League: fase regular: Quality Distributors ganhou de Samurai Restaurant (2006-05-16) (RSSSF, sem placar).
- Spring League: fase regular: Samurai Restaurant perdeu para Crushers FC (2006-06-01) (RSSSF, sem placar).
- Spring League: fase regular: 10 dos 20 jogos da tabela na RSSSF.
- classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas).
- sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral).
- Wikipédia: 17 linhas da tabela iguais às da RSSSF.

### 2007

- Formato: pontos corridos, 4 clubes, três turnos.
- Jogos: RSSSF.
- só a Spring League, com 4 clubes em três turnos (não houve a Fall: a liga passou a ir do outono à primavera, em 2007/08); a seleção sub-19 jogou como clube ("U19 National Team").
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Eric Sotto (sub-19) com 16 gols na Spring de 2007; sem 2ª fonte (a RSSSF não tem a lista).
- Wikipédia: 4 linhas da tabela iguais às da RSSSF.

### 2007/08

- Formato: pontos corridos, 5 clubes, cinco turnos.
- Jogos: RSSSF.
- Wikipédia: 5 linhas da tabela iguais às da RSSSF.
- Artilheiro: Ashton Surber (Southern Cobras), 20.

### 2008/09

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- o ogol tem os 60 jogos com os mesmos placares (58 casados pelo par e pela data), mas com a data um dia antes em todos (o fuso de Guam, UTC+10): fica a data da RSSSF.
- ogol: 60 jogos; 58 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 58 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Artilheiro: Min Sung Choi (Strykers FC), 35.

### 2009/10

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- o ogol dá a data um dia antes em 51 dos 53 jogos casados (o fuso); o ogol repete o Quality Distributors 5-0 Carpet Masters de 13/12/2009 (duas vezes, com a data de 12/12) e não tem o 9-3 de 09/12 (a conferência casa a cópia com o 9-3; o 9-3 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF.
- ogol: 60 jogos; 53 placares iguais, 1 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 52 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: 2009-12-09 Quality Distributors 9-3 Carpet Masters (ogol 5-0).
- Artilheiro: Min Sung Choi (Strykers FC), 28; Matthew Welton (Quality Distributors), 28.

### 2010/11

- Formato: pontos corridos, 6 clubes, turno e returno.
- Jogos: RSSSF.
- 6 clubes em dois turnos, de fevereiro a maio de 2011 (antes, a Fall Classic, copa fora do pacote); a página da RSSSF dá 185 gols em 30 jogos.
- ogol: 30 jogos; 30 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 1 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Artilheiro: Elias Merfalen (Cars Plus FC), 15.

### 2011/12

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- ogol: 60 jogos; 59 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Artilheiro: Jason Cunliffe (Guam Shipyard), 32; Scott Spindel (Quality Distributors), 32.

### 2012/13

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- o ogol dá 0-0 no Strykers 2-4 Quality Distributors de 23/03/2013 (o 0-0 do ogol é o jogo sem o placar lançado; o 2-4 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Scott Spindel (Quality Distributors) com 42 gols; sem 2ª fonte (a RSSSF não tem a lista; a GFA e o Guam Sports Network só têm a corrida no meio da temporada).
- ogol: 60 jogos; 58 placares iguais, 1 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: 2013-03-23 Strykers FC 2-4 Quality Distributors (ogol 0-0).

### 2013/14

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Ashton Surber (Southern Cobras) e Jason Cunliffe (Rovers) com 32 gols; sem 2ª fonte.
- ogol: 60 jogos; 59 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 19 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.

### 2014/15

- Formato: pontos corridos, 7 clubes, três turnos.
- Jogos: RSSSF.
- o ogol dá Quality Distributors 4-6 Rovers em 18/10/2014 (a RSSSF 4-5, que fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Ian Mariano (Rovers) com 32 gols; a GFA confirma que ele ganhou a chuteira de ouro ("last season's winner, Ian Mariano", na nota de 2016) mas não dá o número.
- ogol: 62 jogos; 50 placares iguais, 1 diferentes, 0 com o mando trocado, 2 jogos da RSSSF sem par no ogol; 2 datas diferentes.
- Wikipédia: 7 linhas da tabela iguais às da RSSSF.
- Diferenças: 2014-10-18 Quality Distributors 4-5 Rovers FC (Guam) (ogol 4-6).

### 2015/16

- Formato: pontos corridos, 6 clubes, quatro turnos.
- Jogos: RSSSF.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Artilheiro: Min Sung Choi (Guam Shipyard), 41.

### 2016/17

- Formato: pontos corridos, 5 clubes, quatro turnos.
- Jogos: RSSSF.
- a tabela da Wikipédia vem do Soccerway e difere da RSSSF num jogo: a matriz de resultados da Wikipédia dá Guam Shipyard 1-2 Quality Distributors no 1º jogo do par (a RSSSF 2-1), por isso o Shipyard 12-0-4 e 86-27 e o Quality 7-1-8 e 42-45 na Wikipédia (a RSSSF 13-0-3 e 87-26, 6-1-9 e 41-46, que fecham com os jogos dela); a matriz também põe o 0-10 entre os Strykers e o Rovers com o mando trocado (a RSSSF: NAPA Rovers 10-0 BOG Strykers); fica a RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Min Sung Choi (Guam Shipyard) com 32 gols, pela planilha da GFA da semana 20, que não se lê (guamfa.com e o Web Archive recusam); sem 2ª fonte.
- Wikipédia: 3 linhas da tabela iguais às da RSSSF.
- Matriz de resultados da Wikipédia: 38 jogos iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Guam Shipyard: (16, 13, 0, 3, 87, 26) x (16, 12, 0, 4, 86, 27); tabela RSSSF x Wikipédia, Quality Distributors: (16, 6, 1, 9, 41, 46) x (16, 7, 1, 8, 42, 45); matriz da Wikipédia Strykers FC 0-10 Rovers FC (Guam), sem jogo com esse placar na RSSSF (jogos: ); matriz da Wikipédia Guam Shipyard 1-2 Quality Distributors, sem jogo com esse placar na RSSSF (jogos: Guam Shipyard 2-1 Quality Distributors, Guam Shipyard 3-1 Quality Distributors).

### 2017/18

- Formato: fase regular (17 clubes), quartas de final, semifinais, final.
- Jogos: RSSSF.
- 17 clubes em turno único na fase regular e o playoff dos 8 primeiros (quartas, semifinais e final, em 27/05/2018, no centro de treinamento da GFA, em Dededo); o NAPA Rovers é o campeão pelo playoff (lista da RSSSF e Wikipédia; decisão do Guilherme (4)); a Isla de Ladrones ganhou a fase regular (16 jogos, 16 vitórias) e caiu nas quartas (5-6 para o LOA Heat); o Guam Shipyard jogou como "Shipyard Haya" ("Guam Shipyard and Haya United apparently merged").
- o jogo Shipyard Haya x Pago Bay Disasters de 06/04/2018 foi dado como derrota por 0-3 aos dois ("awarded 0-3 against both, both forfeited"): entra sem placar (resultado_especial "awd"), e a tabela da RSSSF conta a derrota e os 3 gols contra para os dois ("2 more losses than draws and overall goal difference -6"); o U.O.G. Tritons x BOG Strykers de 26/04 não foi jogado ("no referees; match apparently cancelled"), por isso os dois com 15 jogos.
- Fase regular: University of Guam não jogou com Strykers FC (2018-04-26) [no referees; match apparently cancelled] (RSSSF, sem placar).
- classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da fase regular.
- ogol: 124 jogos; 113 placares iguais, 0 diferentes, 0 com o mando trocado, 19 jogos da RSSSF sem par no ogol; 1 datas diferentes.
- Wikipédia: 17 linhas da tabela iguais às da RSSSF.
- Artilheiro: Ashton Surber (Isla de Ladrones), 38.

### 2018/19

- Formato: pontos corridos, 8 clubes, três turnos.
- Jogos: RSSSF.
- 8 clubes em quatro turnos; a Manhoben Lalåhi é o grupo de treino da seleção sub-19 ("the Guam U-19 Training Squad"), um clube à parte (decisão do Guilherme).
- ogol: 63 jogos; 60 placares iguais, 0 diferentes, 0 com o mando trocado, 23 jogos da RSSSF sem par no ogol; 7 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Artilheiro: Min Sung Choi (Rovers FC (Guam)), 36.

### 2019/20

- Formato: pontos corridos, 9 clubes (abandonada).
- Jogos: RSSSF.
- abandonada, sem campeão: a liga parou em 16/03/2020 pela pandemia de covid-19 ("league suspended as of Mar 16 due to Covid-19 pandemic and eventually abandoned") e não voltou; a tabela é a do abandono (RSSSF); 2020/21 e 2021/22 não foram disputadas.
- 12 jogo(s) da lista da RSSSF sem resultado ("-"): Strykers FC x Guam Shipyard; Sidekick SC x Rovers FC (Guam); Strykers FC x Rovers FC (Guam); Islanders FC (Guam) x Quality Distributors; Manhoben Lalåhi x Sidekick SC; Guam Shipyard x University of Guam; Strykers FC x Islanders FC (Guam); LOA Heat x Quality Distributors; LOA Heat x Rovers FC (Guam); Manhoben Lalåhi x Quality Distributors; Strykers FC x University of Guam; Guam Shipyard x Sidekick SC.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Marcus Lopez (Strykers) com 27 gols até o abandono; a GFA só tem os 25 até a semana 11.
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.

### 2022/23

- Formato: pontos corridos, 5 clubes, três turnos.
- Jogos: RSSSF.
- 5 clubes em três turnos, de janeiro a novembro de 2023, com a parada pelo tufão Mawar (maio de 2023; "rounds 9-12 played after rounds 13-15"); o NAPA Rovers desistiu antes de jogar ("withdrew"); o torneio de pré-temporada (6 clubes, 15 jogos) fica fora (decisão do Guilherme (5)); a Wings representou Guam no Marianas Club Championship de 2023.
- sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Marcus Lopez (Strykers) com 16 gols; sem 2ª fonte (a GFA só tem a corrida no meio da temporada).
- ogol: 30 jogos; 30 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.

### 2024

- Formato: primeira fase de grupos (3 grupos), segunda fase de grupos (3 grupos), terceira fase de grupos (3 grupos), classificação do 5º ao 8º lugar: 1ª rodada, semifinais, classificação do 5º ao 8º lugar: 2ª rodada, disputa do 3º lugar, final, classificação do 5º ao 8º lugar: semifinais, disputa do 7º lugar, disputa do 5º lugar.
- Jogos: RSSSF.
- a G-League, com 15 clubes (os da Men's Premier League e os da Amateur Soccer League de 2022/23): três fases de grupos (três grupos de 5 em cada, redistribuídos, "carry over first phase records"), depois o playoff do título entre os 4 primeiros (semifinais, 3º lugar e final, em 08/09/2024, em Dededo) e o do 5º ao 8º lugar entre os outros 11; os 8 primeiros formaram a Håya Division de 2025.
- o ogol dá 0-0 no University of Guam 4-3 Dededo SC de 11/08/2024 (o jogo sem o placar lançado); a RSSSF dá "also reported 14-0" no Rovers 14-2 Islanders e "also reported 10-0" no Southern Heat 9-0 DSC: fica a RSSSF, que fecha as tabelas.
- classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da tabela geral das três fases de grupos.
- ogol: 100 jogos; 79 placares iguais, 1 diferentes, 0 com o mando trocado, 18 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Diferenças: 2024-08-11 University of Guam 4-3 Dededo SC (ogol 0-0).
- Artilheiro: Ivan Tcheugoue (Wings FC), 37.

### 2025

- Formato: fase de grupo (8 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora), com 9 clubes em turno e returno e o playoff dos 4 primeiros; a U16 National Academy (a seleção sub-16) desistiu depois da rodada 10 e todos os jogos dela foram anulados ("withdrew after round 10; all results annulled"): ficam fora, na observação, como em Hong Kong e Mianmar; o Rovers FC representou Guam no Marianas Club Championship de 2025.
- Fase de grupo: Rovers FC (Guam) não jogou com U16 National Academy (2025-08-10) (RSSSF, sem placar).
- Fase de grupo: U16 National Academy não jogou com Southern Heat Omega (2025-08-17) (RSSSF, sem placar).
- Fase de grupo: Quality Distributors não jogou com U16 National Academy (2025-08-24) (RSSSF, sem placar).
- Fase de grupo: U16 National Academy não jogou com Sidekick SC (2025-08-31) (RSSSF, sem placar).
- Fase de grupo: U16 National Academy não jogou com Wings FC (2025-09-07) (RSSSF, sem placar).
- Fase de grupo: Southern Cobras não jogou com U16 National Academy (2025-09-21) (RSSSF, sem placar).
- Fase de grupo: U16 National Academy não jogou com Guam Shipyard (2025-09-28) (RSSSF, sem placar).
- Fase de grupo: anulado, fora dos jogos: Sidekick SC 0-3 U16 National Academy (2025-04-06) [RSSSF: "awarded 0-3; later annulled"].
- Fase de grupo: anulado, fora dos jogos: U16 National Academy 1-9 Strykers FC (2025-04-13) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: U16 National Academy 2-0 Quality Distributors (2025-04-27) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: Southern Heat Omega 3-4 U16 National Academy (2025-05-28) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: Guam Shipyard 3-3 U16 National Academy (2025-05-14) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: U16 National Academy 4-0 Southern Cobras (2025-05-21) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: Wings FC 7-0 U16 National Academy (2025-06-04) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: U16 National Academy 1-5 Rovers FC (Guam) (2025-06-14) [RSSSF: "annulled"].
- Fase de grupo: anulado, fora dos jogos: Strykers FC 3-2 U16 National Academy (2025-08-02) [RSSSF: "annulled"].
- classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da fase regular.
- ogol: 28 jogos; 28 placares iguais, 0 diferentes, 0 com o mando trocado, 32 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Artilheiro: Justin Cruz (Rovers FC (Guam)), 49.

### 2026

- Formato: pontos corridos, 7 clubes, turno único.
- Jogos: RSSSF.
- a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora) em turno único com 7 clubes; o Guam Shipyard desistiu antes do começo ("withdrew before start season").
- o ogol tem 19 dos 21 jogos (até 23/07/2026), 3 com 0-0 (sem o placar lançado: Strykers 7-1 Southern Heat, Quality Distributors 0-10 Wings, com o mando trocado, e Rovers 5-0 Sidekick) e o Quality Distributors 3-5 Strykers de 24/05 com 2-5: fica a RSSSF, que fecha a tabela.
- ogol: 19 jogos; 14 placares iguais, 3 diferentes, 2 com o mando trocado, 2 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Diferenças: 2026-03-28 Strykers FC 7-1 Southern Heat Omega (ogol 0-0); 2026-03-29 Quality Distributors 0-10 Wings FC (ogol, com o mando trocado: Wings FC 0-0 Quality Distributors); 2026-04-04 Rovers FC (Guam) 5-0 Sidekick SC (ogol 0-0); 2026-05-24 Quality Distributors 3-5 Strykers FC (ogol 2-5).
