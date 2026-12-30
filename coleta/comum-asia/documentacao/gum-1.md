# Campeonato Guamês (`gum-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/gum-1/pacote/`, do código `coleta/gum-1/` e do relatório `docs/coleta/gum-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1990 a 2026; 10 sem jogos.
- **Jogos:** 1328 (1327 com placar); **gols:** 9174; **gols com autor:** 12 (0%); **cartões:** 0.
- **Clubes:** 59; **artilheiros:** 10 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 25 edições; **tabelas publicadas guardadas para conferência:** 302 linhas.
- **No banco:** ainda não; **último commit do pacote:** b2778463.
- **Observação da competição:** a Guam Soccer League (G-League; a Håya Division desde 2025), de 1990 a 2026: as 35 edições da lista de campeões da RSSSF (34 títulos e 2019/20 abandonada); de 1990 a 1999 só o campeão; de 2000 a 2006 a Spring League e a Fall League na mesma edição, com os dados que houver

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a 1ª divisão de Guam (Guam Soccer League, Budweiser Guam Men's Soccer League, G-League; a Håya Division desde 2025), de 1990 a 2026, a lista oficial inteira da RSSSF (`guamchamp.html`, "Number of (Overall) Championships (34; since 1990)", atualizada em 09/11/2026), a mesma da Wikipédia: 34 edições com campeão e 2019/20 sem campeão (abandonada pela covid, com a tabela do abandono); uma edição por ano. Títulos: Guam Shipyard 9, Rovers FC (Guam) 7, Quality Distributors 6, University of Guam 4, Wings FC 3, Tumon Soccer Club 2, Anderson Bombers 1, Guam U-18 1, Cars Plus FC 1.

**Fontes:** RSSSF (`data/coleta/gum-1/rsssf/`, pasta `tablesg/`: a lista de campeões e as 25 páginas de temporada de 2000 a 2026); a temporada de cada página vem do rótulo da lista ("Guam 2003/04" é a liga de 2003; "Guam 2009/10" é a `guam2010.html`; ver `ler_rsssf.ARQUIVO`); ogol (competição "liga-guam", id 630: jogos de 2008/09 a 2014/15, de 2017/18 a 2018/19 e de 2022/23 a 2026, com os rótulos do seletor deslocados: o jogo vai para a edição pelas datas; `fontes.OGOL_EDICOES`; `data/coleta/gum-1/ogol/` e `data/cache/ogol-gum-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões e os artilheiros desde 2006; os artigos das temporadas, com a tabela, de 2006, 2007 e de 2007/08 a 2019/20, e a matriz de resultados de 2016/17; os artigos dos clubes em `data/coleta/gum-1/wikipedia/clubes/`).

**Clubes:** 59, todos de Guam (país novo: GUM). Nome sem o patrocínio quando a fonte o separa; com o país quando o nome já existe em outro país ("Rovers FC (Guam)", "Islanders FC (Guam)", "Tigers FC (Guam)", "Navy (Guam)", "Pumas (Guam)"). Identidade pela regra D-29 a (motivos no `coleta/gum-1/clubes_gum.py`): Guam Shipyard = Continental Micronesia G-Force = Coors Light Silver Bullets = Staywell Zoom = Shipyard Haya (9 títulos, como a RSSSF conta); Tumon Soccer Club = Tumon Taivon = CSX Tumon Club; University of Guam = UOG Tritons = Tumon FC University of Guam (2024); Quality Distributors = Quality Distribution (o antigo "Wolverines I") = Quality Wolverines; Rovers FC = NAPA Rovers; Strykers FC = Paintco Strykers = Benjamin Moore Strykers = Bank of Guam Strykers; Southern Cobras = Team No Ka Oi = NO KA OI Guam SC; Crushers FC = Orange Crushers = Mobil Crushers = IT&E Crushers = Bank of Guam Crushers; Blue Dragons = Coretech Blue Dragons = CoreTech; Toyota 4-Runners = AK 4-Runners = Masters (2002); Pumas (Guam) = IT&E Pumas; Anderson Bombers = Anderson Soccer Club (1998) = Wild Bill's II (2008/09). À parte: os times B e reservas (Blue Dragons B, Strykers B, Bobcat Rovers), o Haya United, o RII Wolverines, o Carpet Masters (sem prova de ser o Tumon Taivon), o Beercelona (o "Strykers FC Beercelona" de 2024) e cada seleção de base.

**Regras:** placar oficial; o jogo dado ("awd") com o placar dado e o de campo na observação; a derrota por 0-3 dada aos dois clubes (2017/18) sem placar, com `resultado_especial` "awd"; os jogos sem placar fora, na observação; os jogos anulados da U16 National Academy (2025) fora, na observação; o jogo não jogado ("n/p") fora. Mando: o da lista da RSSSF (os jogos são quase todos no mesmo campo, o da GFA em Dededo e Harmon; os turnos repetidos dão o mesmo par com o mesmo mando, daí os avisos "mesmo mando repetido" da varredura). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, o mata-mata e depois a tabela (de 2000 a 2006, a Fall League, depois os clubes que só jogaram a Spring, sem os números); os eliminados na mesma rodada do mata-mata pela tabela da fase regular (uma tabela só; em 2024 a tabela geral das três fases de grupos, com os números levados). O jogo da rodada de vários dias ("[Jun 7,8]", "[Sep 15-17]", 2006) fica sem data, com "data entre 7 e 8/06 (a página dá só o intervalo)" (D-228). Pontos por vitória: 3 em todas as edições com tabela. Artilheiro: o publicado (a lista "Topscorers" da RSSSF; a tabela "Top goalscorers" da Wikipédia, que cita a GFA).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2016/17.
- **Edições sem tabela para conferir** (15): 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2005.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 11 | 453 | 98% | 0% | 77% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 659 | 100% | 0% | 78% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 216 | 100% | 0% | 91% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1990 a 1999:  clubes
- 2000 a 2001: 8 clubes
- 2002: 10 clubes
- 2003: 14 clubes
- 2004: 9 clubes
- 2005: 10 clubes
- 2006: 14 clubes
- 2007: 4 clubes
- 2007/08: 5 clubes
- 2008/09 a 2013/14: 6 clubes
- 2014/15: 7 clubes
- 2015/16: 6 clubes
- 2016/17: 5 clubes
- 2017/18: 17 clubes
- 2018/19: 8 clubes
- 2019/20: 9 clubes
- 2022/23: 5 clubes
- 2024: 15 clubes
- 2025: 8 clubes
- 2026: 7 clubes

**Pontos por vitória:**

- 1990 a 1999: 
- 2000 a 2026: 3

**Nome oficial:**

- 1990 a 2011/12: Guam Men's Soccer League <ano>
- 2012/13 a 2019/20: Guam Soccer League <ano>
- 2022/23: Guam Men's Premier League <ano>
- 2024: G-League <ano>
- 2025 a 2026: G-League Håya Division <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1990 a 1997: sem a tabela: só o campeão
- 1998 a 1999: sem a tabela: só o campeão e o vice
- 2000: Fall League: fase regular (8 clubes), semifinais, final; final geral
- 2001: Spring League: fase regular (2 clubes), finais (1º, 3º e 5º lugares); Fall League: fase regular (2 clubes), semifinais, disputa do 3º lugar, final
- 2002: Spring League: fase regular (8 clubes), semifinais do 5º ao 8º lugar, semifinais, disputa do 7º lugar, disputa do 5º lugar, disputa do 3º lugar, final; Fall League: fase regular (9 clubes), repescagem, quartas de final, semifinais, disputa do 3º lugar, final
- 2003: Spring League: fase regular (12 clubes), quartas de final, semifinais, disputa do 3º lugar, final; Fall League: fase regular (8 clubes)
- 2004: Spring League: fase regular (7 clubes), quartas de final, semifinais, disputa do 3º lugar, final; Fall League: fase regular (6 clubes), disputa do 3º lugar, final
- 2005: Spring League: fase regular (8 clubes), disputa do 5º lugar, disputa do 3º lugar, final; Fall League: fase regular (7 clubes), rodada preliminar, semifinais, disputa do 3º lugar, final
- 2006: Spring League: fase regular (5 clubes), semifinais, disputa do 3º lugar, final; Fall League: fase regular (12 clubes)
- 2007: pontos corridos, 4 clubes, três turnos
- 2007/08: pontos corridos, 5 clubes, cinco turnos
- 2008/09 a 2009/10: pontos corridos, 6 clubes, quatro turnos
- 2010/11: pontos corridos, 6 clubes, turno e returno
- 2011/12 a 2013/14: pontos corridos, 6 clubes, quatro turnos
- 2014/15: pontos corridos, 7 clubes, três turnos
- 2015/16: pontos corridos, 6 clubes, quatro turnos
- 2016/17: pontos corridos, 5 clubes, quatro turnos
- 2017/18: fase regular (17 clubes), quartas de final, semifinais, final
- 2018/19: pontos corridos, 8 clubes, três turnos
- 2019/20: pontos corridos, 9 clubes (abandonada)
- 2022/23: pontos corridos, 5 clubes, três turnos
- 2024: primeira fase de grupos (3 grupos), segunda fase de grupos (3 grupos), terceira fase de grupos (3 grupos), classificação do 5º ao 8º lugar: 1ª rodada, semifinais, classificação do 5º ao 8º lugar: 2ª rodada, disputa do 3º lugar, final, classificação do 5º ao 8º lugar: semifinais, disputa do 7º lugar, disputa do 5º lugar
- 2025: fase de grupo (8 clubes), semifinais, disputa do 3º lugar, final
- 2026: pontos corridos, 7 clubes, turno único

**Fases e grupos de cada edição com mais de uma fase:**

- 2000: Fall League: fase regular (liga); Fall League: semifinais (mata_mata, jogo_unico); Fall League: final (mata_mata, jogo_unico); Final geral (mata_mata, jogo_unico)
- 2001: Spring League: fase regular (liga); Spring League: finais (1º, 3º e 5º lugares) (mata_mata, jogo_unico); Fall League: semifinais (mata_mata, jogo_unico); Fall League: disputa do 3º lugar (mata_mata, jogo_unico); Fall League: final (mata_mata, jogo_unico)
- 2002: Spring League: semifinais do 5º ao 8º lugar (mata_mata, jogo_unico); Spring League: semifinais (mata_mata, jogo_unico); Spring League: disputa do 5º lugar (mata_mata, jogo_unico); Spring League: disputa do 3º lugar (mata_mata, jogo_unico); Spring League: final (mata_mata, jogo_unico); Fall League: fase regular (liga); Fall League: quartas de final (mata_mata, jogo_unico); Fall League: semifinais (mata_mata, jogo_unico); Fall League: disputa do 3º lugar (mata_mata, jogo_unico); Fall League: final (mata_mata, jogo_unico)
- 2003: Spring League: fase regular (liga); Spring League: quartas de final (mata_mata, jogo_unico); Spring League: semifinais (mata_mata, jogo_unico); Spring League: disputa do 3º lugar (mata_mata, jogo_unico); Spring League: final (mata_mata, jogo_unico); Fall League: fase regular (liga)
- 2004: Spring League: fase regular (liga); Spring League: semifinais (mata_mata, jogo_unico); Spring League: disputa do 3º lugar (mata_mata, jogo_unico); Spring League: final (mata_mata, jogo_unico); Fall League: fase regular (liga); Fall League: disputa do 3º lugar (mata_mata, jogo_unico); Fall League: final (mata_mata, jogo_unico)
- 2005: Spring League: fase regular (liga); Spring League: disputa do 3º lugar (mata_mata, jogo_unico); Spring League: final (mata_mata, jogo_unico); Fall League: fase regular (liga); Fall League: semifinais (mata_mata, jogo_unico); Fall League: final (mata_mata, jogo_unico)
- 2006: Spring League: fase regular (liga); Spring League: semifinais (mata_mata, jogo_unico); Spring League: disputa do 3º lugar (mata_mata, jogo_unico); Spring League: final (mata_mata, jogo_unico); Fall League: fase regular (liga)
- 2017/18: Fase regular (liga); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Primeira fase de grupos (grupos, 3 grupos); Segunda fase de grupos (grupos, 3 grupos); Terceira fase de grupos (grupos, 3 grupos); Classificação do 5º ao 8º lugar: 1ª rodada (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Classificação do 5º ao 8º lugar: 2ª rodada (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Classificação do 5º ao 8º lugar: semifinais (mata_mata, jogo_unico); Disputa do 7º lugar (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico)
- 2025: Fase de grupo (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 25 edições

**Observações das edições:**

- 1990: só o campeão (lista de campeões da RSSSF e da Wikipédia); de 1990 a 1997 uma temporada por ano
- 1991: só o campeão (lista de campeões da RSSSF e da Wikipédia)
- 1992: só o campeão (lista de campeões da RSSSF e da Wikipédia)
- 1993: só o campeão (lista de campeões da RSSSF e da Wikipédia)
- 1994: só o campeão (lista de campeões da RSSSF: "Tumon Taivon (Tamuning)"; o artigo da Wikipédia da temporada só dá o campeão)
- 1995: só o campeão (lista de campeões da RSSSF: "Continental Micronesia G-Force", o Guam Shipyard)
- 1996: só o campeão (lista de campeões da RSSSF: "Continental Micronesia G-Force", o Guam Shipyard)
- 1997: só o campeão (lista de campeões da RSSSF: "Tumon Soccer Club", o Tumon Taivon de 1994)
- 1998: só o campeão e o vice: a Spring League foi do Andersen Soccer Club e a Fall League do Island Cargo; o Anderson Soccer Club ganhou a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a data); de 1998 a 2006 houve a Spring e a Fall, e a final geral quando os campeões eram diferentes
- 1999: só o campeão e o vice: a Spring League foi do Carpet One e a Fall League dos Coors Light Silver Bullets (o Guam Shipyard), que ganharam a final geral (lista de campeões da RSSSF e da Wikipédia, sem o placar nem a data)
- 2000: a Spring League foi dos Coors Light Silver Bullets (o Guam Shipyard; a RSSSF só dá o campeão: "winners: Coors Light"); a Fall League, com 10 clubes, foi do Navy, que perdeu a final geral ("Overall Championship 2000") para os Coors Light por 4-2 em 21/01/2001; da Fall a RSSSF só tem 5 jogos da fase regular, o topo da tabela (sem os números), as semifinais e a final; os Coors Light: "played 23, won 20, drawn 2, lost 1" no ano; Fall League: fase regular: Tumon Soccer Club sem resultado contra Navy (Guam) [Dec 29]  [draw or away win] (RSSSF, sem placar); classificação: o vencedor e o vice da final geral, depois a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas)
- 2001: a Spring League foi dos Coors Light Silver Bullets ("Final Ranking" dos 6 do playoff, com três jogos de decisão das colocações em 29/04) e a Fall League do Staywell Zoom (os Coors Light com outro nome; "won both spring and fall season"); da fase regular das duas a RSSSF só tem um jogo e o topo da tabela; classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral); fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Fall League: fase regular
- 2002: o Guam Shipyard (os Coors Light com outro nome; "possibly reorganised") ganhou a Spring e a Fall; a fase regular da Spring não tem nenhum placar na RSSSF (só a "Presumable Final Ranking" e o mata-mata); a Fall foi interrompida pela destruição do estádio pelo tufão Pongsona (dezembro de 2002), e a final foi em 26/01/2003; a tabela da Fall é "based on known/inferred results" (sem os gols da 1ª rodada); Spring League: fase regular: Quality Distributors não jogou com Blue Dragons (2002-02-10) [withdrew] (RSSSF, sem placar); Spring League: fase regular: 28 jogo(s) da lista da RSSSF sem resultado ("-"): Guam Shipyard x Pumas (Guam) (2002-02-10); Crushers FC x Carpet Masters (2002-02-10); University of Guam x Toyota 4-Runners (2002-02-10); Quality Distributors x Guam Insurance Adjusters (2002-04-14); Guam Shipyard x Crushers FC (2002-02-17); University of Guam x Carpet Masters (2002-02-17); Pumas (Guam) x Guam Insurance Adjusters (2002-02-17); Quality Distributors x Toyota 4-Runners (2002-02-17); Pumas (Guam) x Quality Distributors (2002-03-03); Guam Shipyard x Guam Insurance Adjusters (2002-03-03); Crushers FC x University of Guam (2002-03-03); Toyota 4-Runners x Carpet Masters (2002-03-03); University of Guam x Guam Shipyard (2002-03-10); Carpet Masters x Quality Distributors (2002-03-10); Guam Insurance Adjusters x Toyota 4-Runners (2002-03-10); Pumas (Guam) x Crushers FC (2002-03-10); Carpet Masters x Pumas (Guam) (2002-03-17); Quality Distributors x University of Guam (2002-03-17); Toyota 4-Runners x Guam Shipyard (2002-03-17); Guam Insurance Adjusters x Crushers FC (2002-03-17); University of Guam x Guam Insurance Adjusters (2002-03-24); Pumas (Guam) x Toyota 4-Runners (2002-03-24); Guam Shipyard x Carpet Masters (2002-03-24); Crushers FC x Quality Distributors (2002-03-24); Carpet Masters x Guam Insurance Adjusters (2002-04-07); Crushers FC x Toyota 4-Runners (2002-04-07); University of Guam x Pumas (Guam) (2002-04-07); Quality Distributors x Guam Shipyard (2002-04-07); Spring League: disputa do 7º lugar: Quality Distributors ganhou de Carpet Masters (2002-05-05) (RSSSF, sem placar); Fall League: fase regular: Guam Shipyard ganhou de Guam Insurance Adjusters (RSSSF, sem placar); Fall League: fase regular: Pumas (Guam) ganhou de Quality Distributors (RSSSF, sem placar); Fall League: fase regular: Crushers FC ganhou de Toyota 4-Runners (RSSSF, sem placar); Fall League: fase regular: Carpet Masters ganhou de Blue Dragons (RSSSF, sem placar); Fall League: fase regular: Toyota 4-Runners perdeu para Carpet Masters (2002-09-15) (RSSSF, sem placar); Fall League: fase regular: Guam Insurance Adjusters ganhou de Toyota 4-Runners (2002-10-27) (RSSSF, sem placar); Fall League: fase regular: Toyota 4-Runners jogo dado, sem o placar, contra Pumas (Guam) (2002-11-03) [Pumas dns] (RSSSF, sem placar); Fall League: fase regular: 2 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Tigers FC (Guam) (2002-10-27); Crushers FC x Blue Dragons (2002-10-27); Fall League: fase regular: 27 dos 34 jogos da tabela na RSSSF; Fall League: repescagem: Blue Dragons perdeu para Tigers FC (Guam) (2002-11-17) (RSSSF, sem placar); Fall League: semifinais: Crushers FC perdeu para Guam Shipyard (2002-12-01) (RSSSF, sem placar); classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral); fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: fase regular, Spring League: disputa do 7º lugar, Fall League: repescagem
- 2003: o Guam Shipyard ganhou a Spring (com 12 clubes, mata-mata dos 8 primeiros) e a Fall ("Premier Division 2003/04", de novembro de 2003 a janeiro de 2004, a primeira vez com duas divisões; "apparently no playoffs"); a página da RSSSF se chama "Guam 2003/04"; vale o rótulo da lista, 2003; Spring League: fase regular: Tigers FC (Guam) perdeu para Crushers FC (2003-03-16) (RSSSF, sem placar); Spring League: fase regular: Pumas (Guam) ganhou de Blue Dragons B (2003-03-16) (RSSSF, sem placar); Spring League: fase regular: Quality Distributors ganhou de Frank Cable (2003-05-25) [by forfeit] (RSSSF, sem placar); Spring League: fase regular: Dededo A ganhou de Blue Dragons (2003-06-01) [by forfeit] (RSSSF, sem placar); Spring League: fase regular: Blue Dragons B ganhou de Frank Cable (2003-06-01) [by forfeit] (RSSSF, sem placar); Spring League: fase regular: Dededo B perdeu para Quality Distributors (2003-06-08) (RSSSF, sem placar); Spring League: fase regular: Frank Cable abandonado contra Tigers FC (Guam) (2003-06-15) [abandoned at 0-9 at half-time; Frank Cable started with only 7 players] (RSSSF, sem placar); Spring League: fase regular: Tigers FC (Guam) ganhou de Blue Dragons (2003-06-22) [forfeit Dragons] (RSSSF, sem placar); Spring League: fase regular: 6 jogo(s) da lista da RSSSF sem resultado ("-"): Carpet Masters x Toyota 4-Runners (2003-03-16); Dededo A x Frank Cable (2003-05-18); Crushers FC x Blue Dragons (2003-05-25); Frank Cable x Crushers FC (2003-06-08); Guam Shipyard x Carpet Masters (2003-06-08); Toyota 4-Runners x Dededo A (2003-06-08); Spring League: semifinais: Guam Shipyard empatou com Crushers FC (2003-08-10) [aet, 5-4 pen] (RSSSF, sem placar); Fall League: fase regular: Tigers FC (Guam) jogo dado, sem o placar, contra Carpet Masters (2003-12-07) [forfeit Tigers] (RSSSF, sem placar); Fall League: fase regular: Quality Distributors adiado contra Guam Korea TV (2003-12-07) (RSSSF, sem placar); Fall League: fase regular: Pumas (Guam) ganhou de Tigers FC (Guam) (2003-12-28) [by forfeit] (RSSSF, sem placar); Fall League: fase regular: Guam U-19 ganhou de Toyota 4-Runners (2003-12-28) [by forfeit] (RSSSF, sem placar); Fall League: fase regular: Guam Shipyard adiado contra Guam U-19 (2004-01-04) (RSSSF, sem placar); Fall League: fase regular: 15 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Pumas (Guam) (2003-11-02); Toyota 4-Runners x Carpet Masters (2003-11-02); Guam U-19 x Tigers FC (Guam) (2003-11-02); Guam Shipyard x Guam Korea TV (2003-11-02); Pumas (Guam) x Tigers FC (Guam) (2003-11-09); Quality Distributors x Guam U-19 (2003-11-09); Guam Korea TV x Pumas (Guam) (2003-11-30); Toyota 4-Runners x Quality Distributors (2003-11-30); Pumas (Guam) x Guam Shipyard (2003-12-14); Guam Korea TV x Tigers FC (Guam) (2003-12-14); Toyota 4-Runners x Carpet Masters (2004-01-04); Pumas (Guam) x Guam Korea TV (2004-01-04); Quality Distributors x Guam Korea TV (2004-01-18); Guam Shipyard x Guam U-19 (2004-01-18); Guam Korea TV x Guam U-19 (2004-01-25); classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral)
- 2004: a seleção sub-18 (Guam U-18) ganhou a Spring (final 5-0 contra o IT&E Pumas) e a Fall (final 4-0 contra o Guam Shipyard, em 30/01/2005), como a RSSSF e a Wikipédia contam (decisão do Guilherme (1)); Crushers, Carpet Masters e GKTV não entraram na Fall ("presumably relegated": presumido, sem prova, por isso sem a marca de rebaixado; os Crushers voltaram na Spring de 2005); Blue Dragons e Big Blue subiram; Spring League: fase regular: Guam Korea TV perdeu para Carpet Masters (2004-04-18) (RSSSF, sem placar); Spring League: fase regular: Quality Distributors ganhou de Carpet Masters (2004-04-25) (RSSSF, sem placar); Spring League: fase regular: Guam Korea TV perdeu (ou empatou) para Guam U-18 (2004-04-25) (RSSSF, sem placar); Spring League: fase regular: Guam U-18 ganhou de Crushers FC (2004-05-02) (RSSSF, sem placar); Spring League: fase regular: Pumas (Guam) ganhou de Guam Korea TV (2004-05-02) (RSSSF, sem placar); Spring League: fase regular: Carpet Masters perdeu para Guam Shipyard (2004-05-02) (RSSSF, sem placar); Spring League: fase regular: Guam Korea TV perdeu para Crushers FC (2004-05-09) (RSSSF, sem placar); Spring League: fase regular: Guam Shipyard empatou com Pumas (Guam) (2004-05-09) (RSSSF, sem placar); Spring League: fase regular: Quality Distributors empatou com (ou perdeu para) Guam U-18 (2004-05-09) (RSSSF, sem placar); Spring League: fase regular: Guam Korea TV perdeu para Quality Distributors (2004-05-16) [by default] (RSSSF, sem placar); Spring League: fase regular: Pumas (Guam) ganhou de Carpet Masters (2004-05-16) (RSSSF, sem placar); Spring League: fase regular: Guam Shipyard ganhou de Crushers FC (2004-05-16) (RSSSF, sem placar); Spring League: fase regular: Guam Korea TV perdeu para Guam Shipyard (2004-05-23) (RSSSF, sem placar); Spring League: fase regular: Crushers FC ganhou de Carpet Masters (2004-06-13) [by default] (RSSSF, sem placar); Spring League: quartas de final: Quality Distributors ganhou de Carpet Masters (2004-07-04) (RSSSF, sem placar); Spring League: quartas de final: Guam U-18 ganhou de Crushers FC (2004-07-04) (RSSSF, sem placar); Spring League: semifinais: Pumas (Guam) ganhou de Quality Distributors (2004-07-11) (RSSSF, sem placar); classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral); fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: quartas de final
- 2005: o Guam Shipyard ganhou a Spring (final 6-0 contra o Quality Distributors) e a Fall (4-3 na prorrogação contra os Crushers); na Spring a RSSSF tem só parte dos jogos ("FSM Recycling played only 3 matches, all others were forfeits"); na Fall a seleção sub-19 e a sub-16 jogaram "hors concours": os jogos com placar entram, fora da tabela (decisão do Guilherme (1)); a tabela da Fall League da RSSSF não fecha ("W-D-L records do not add up for any teams bar Crushers; 5 more wins than losses; total goal difference +15"): parece contar só as vitórias contra as seleções de base ("hors concours"), sem os empates e as derrotas; e a RSSSF só tem 6 dos 15 jogos entre os 5 clubes da tabela; fica a tabela da RSSSF em tabelas_publicadas; os artilheiros da fase regular da Fall (Randy Espinosa, da sub-19, e Eric Sotto, da sub-16, com 12) ficam fora da tabela de artilheiros (um torneio só); Spring League: fase regular: Quality Distributors ganhou de Military United (2005-04-15) (RSSSF, sem placar); Spring League: fase regular: Crushers FC ganhou de Pumas (Guam) (2005-04-17) (RSSSF, sem placar); Spring League: fase regular: Big Blue perdeu para Guam Shipyard (2005-04-17) (RSSSF, sem placar); Spring League: fase regular: FSM Recycling perdeu por W.O. para Military United (2005-04-23) (RSSSF, sem placar); Spring League: fase regular: Crushers FC ganhou por W.O. de Big Blue (2005-04-23) (RSSSF, sem placar); Spring League: fase regular: Military United adiado contra Crushers FC (2005-05-01) (RSSSF, sem placar); Spring League: fase regular: Pumas (Guam) perdeu por W.O. para FSM Recycling (2005-06-17) (RSSSF, sem placar); Spring League: fase regular: Guam U-16 perdeu para Quality Distributors (2005-05-06) (RSSSF, sem placar); Spring League: fase regular: FSM Recycling adiado contra Crushers FC (2005-05-07) (RSSSF, sem placar); Spring League: fase regular: Big Blue adiado contra Pumas (Guam) (2005-05-07) (RSSSF, sem placar); Spring League: fase regular: Military United adiado contra Guam Shipyard (2005-05-07) (RSSSF, sem placar); Spring League: fase regular: Pumas (Guam) ganhou por W.O. de Military United (2005-06-12) (RSSSF, sem placar); Spring League: fase regular: Crushers FC ganhou por W.O. de FSM Recycling (2005-06-04) (RSSSF, sem placar); Spring League: fase regular: Big Blue ganhou por W.O. de Pumas (Guam) (2005-06-05) [Pumas could field only 6 players] (RSSSF, sem placar); Spring League: fase regular: 9 jogo(s) da lista da RSSSF sem resultado ("-"): Guam U-16 x FSM Recycling (2005-04-17); Military United x Guam U-16 (2005-05-15); Guam Shipyard x Crushers FC (2005-05-20); Quality Distributors x FSM Recycling (2005-05-21); Military United x Big Blue (2005-05-21); Pumas (Guam) x Guam U-16 (2005-05-21); Guam U-16 x Crushers FC (2005-05-29); Big Blue x Quality Distributors (2005-05-29); Guam Shipyard x FSM Recycling (2005-05-29); Spring League: disputa do 5º lugar: Big Blue ganhou por W.O. de FSM Recycling (2005-06-18) (RSSSF, sem placar); Fall League: fase regular: 11 jogo(s) da lista da RSSSF sem resultado ("-"): Guam U-16 x Guam U-19 (2005-10-11); Guam U-19 x Big Blue (2005-09-30); Crushers FC x Guam U-16 (2005-10-02); Quality Distributors x Big Blue (2005-10-12); Guam U-19 x Crushers FC (2005-10-14); Guam U-19 x Quality Distributors (2005-10-21); Crushers FC x Blue Dragons (2005-11-09); Quality Distributors x Crushers FC (2005-10-26); Blue Dragons x Guam U-16 (2005-10-28); Guam U-16 x Quality Distributors (2005-11-06); Big Blue x Blue Dragons (2005-11-11); Fall League: fase regular: 6 dos 15 jogos da tabela na RSSSF; Fall League: rodada preliminar: Big Blue ganhou de Blue Dragons (2005-12-01) (RSSSF, sem placar); Fall League: disputa do 3º lugar: 1 jogo(s) da lista da RSSSF sem resultado ("-"): Quality Distributors x Big Blue (2005-12-07); classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral); fases sem nenhum jogo com placar na RSSSF (fora de fases.csv; os resultados sem placar na observação): Spring League: disputa do 5º lugar, Fall League: rodada preliminar, Fall League: disputa do 3º lugar
- 2006: o Guam Shipyard ganhou a Spring (5 clubes, semifinais e final) e a Fall (12 clubes em turno único, sem playoff; a 2ª divisão foi extinta); na Fall a seleção sub-17 e a sub-15 jogaram como clubes; a tabela da Fall League da RSSSF fecha com os 66 jogos; a federação dava outros gols a três clubes ("[46-12?]" ao Quality Distributors, "[43-44?]" à sub-15 e "[6-68?]" ao Han Ma Um): a RSSSF explica que a GFA contou a vitória do Quality sobre a sub-15 na 1ª rodada como 2-0 para a sub-15 e o 8-0 sobre o Han Ma Um como 16-0; ficam os números da RSSSF; artilheiros só de um torneio (a Spring: Zach Pangelinan, do Shipyard, 10; a Fall, pela Wikipédia: Eric Sotto, da sub-17, 32), fora da tabela de artilheiros; Spring League: fase regular: Crushers FC perdeu para Guam Shipyard (2006-04-30) (RSSSF, sem placar); Spring League: fase regular: Quality Distributors ganhou de Samurai Restaurant (2006-04-30) (RSSSF, sem placar); Spring League: fase regular: Guam Shipyard ganhou de Samurai Restaurant (2006-05-02) (RSSSF, sem placar); Spring League: fase regular: Crushers FC perdeu para Quality Distributors (2006-05-11) (RSSSF, sem placar); Spring League: fase regular: Guam Shipyard ganhou de Dodge Rams (2006-05-12) (RSSSF, sem placar); Spring League: fase regular: Samurai Restaurant perdeu para Crushers FC (2006-06-01) (RSSSF, sem placar); Spring League: fase regular: Samurai Restaurant perdeu para Dodge Rams (2006-05-14) (RSSSF, sem placar); Spring League: fase regular: Crushers FC perdeu para Guam Shipyard (2006-05-16) (RSSSF, sem placar); Spring League: fase regular: Quality Distributors ganhou de Samurai Restaurant (2006-05-16) (RSSSF, sem placar); Spring League: fase regular: Samurai Restaurant perdeu para Crushers FC (2006-06-01) (RSSSF, sem placar); Spring League: fase regular: 10 dos 20 jogos da tabela na RSSSF; classificação: a Fall League (o mata-mata, depois a tabela), depois os clubes que só jogaram a Spring League; sem os números (as tabelas da RSSSF, parciais, estão em tabelas_publicadas); sem o vice do ano: o mesmo clube ganhou a Spring e a Fall (não houve a final geral)
- 2007: só a Spring League, com 4 clubes em três turnos (não houve a Fall: a liga passou a ir do outono à primavera, em 2007/08); a seleção sub-19 jogou como clube ("U19 National Team"); sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Eric Sotto (sub-19) com 16 gols na Spring de 2007; sem 2ª fonte (a RSSSF não tem a lista)
- 2008/09: o ogol tem os 60 jogos com os mesmos placares (58 casados pelo par e pela data), mas com a data um dia antes em todos (o fuso de Guam, UTC+10): fica a data da RSSSF
- 2009/10: o ogol dá a data um dia antes em 51 dos 53 jogos casados (o fuso); o ogol repete o Quality Distributors 5-0 Carpet Masters de 13/12/2009 (duas vezes, com a data de 12/12) e não tem o 9-3 de 09/12 (a conferência casa a cópia com o 9-3; o 9-3 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF
- 2010/11: 6 clubes em dois turnos, de fevereiro a maio de 2011 (antes, a Fall Classic, copa fora do pacote); a página da RSSSF dá 185 gols em 30 jogos
- 2012/13: o ogol dá 0-0 no Strykers 2-4 Quality Distributors de 23/03/2013 (o 0-0 do ogol é o jogo sem o placar lançado; o 2-4 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF; sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Scott Spindel (Quality Distributors) com 42 gols; sem 2ª fonte (a RSSSF não tem a lista; a GFA e o Guam Sports Network só têm a corrida no meio da temporada)
- 2013/14: sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Ashton Surber (Southern Cobras) e Jason Cunliffe (Rovers) com 32 gols; sem 2ª fonte
- 2014/15: o ogol dá Quality Distributors 4-6 Rovers em 18/10/2014 (a RSSSF 4-5, que fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF; sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Ian Mariano (Rovers) com 32 gols; a GFA confirma que ele ganhou a chuteira de ouro ("last season's winner, Ian Mariano", na nota de 2016) mas não dá o número
- 2016/17: a tabela da Wikipédia vem do Soccerway e difere da RSSSF num jogo: a matriz de resultados da Wikipédia dá Guam Shipyard 1-2 Quality Distributors no 1º jogo do par (a RSSSF 2-1), por isso o Shipyard 12-0-4 e 86-27 e o Quality 7-1-8 e 42-45 na Wikipédia (a RSSSF 13-0-3 e 87-26, 6-1-9 e 41-46, que fecham com os jogos dela); a matriz também põe o 0-10 entre os Strykers e o Rovers com o mando trocado (a RSSSF: NAPA Rovers 10-0 BOG Strykers); fica a RSSSF; sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Min Sung Choi (Guam Shipyard) com 32 gols, pela planilha da GFA da semana 20, que não se lê (guamfa.com e o Web Archive recusam); sem 2ª fonte
- 2017/18: 17 clubes em turno único na fase regular e o playoff dos 8 primeiros (quartas, semifinais e final, em 27/05/2018, no centro de treinamento da GFA, em Dededo); o NAPA Rovers é o campeão pelo playoff (lista da RSSSF e Wikipédia; decisão do Guilherme (4)); a Isla de Ladrones ganhou a fase regular (16 jogos, 16 vitórias) e caiu nas quartas (5-6 para o LOA Heat); o Guam Shipyard jogou como "Shipyard Haya" ("Guam Shipyard and Haya United apparently merged"); o jogo Shipyard Haya x Pago Bay Disasters de 06/04/2018 foi dado como derrota por 0-3 aos dois ("awarded 0-3 against both, both forfeited"): entra sem placar (resultado_especial "awd"), e a tabela da RSSSF conta a derrota e os 3 gols contra para os dois ("2 more losses than draws and overall goal difference -6"); o U.O.G. Tritons x BOG Strykers de 26/04 não foi jogado ("no referees; match apparently cancelled"), por isso os dois com 15 jogos; Fase regular: University of Guam não jogou com Strykers FC (2018-04-26) [no referees; match apparently cancelled] (RSSSF, sem placar); classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da fase regular
- 2018/19: 8 clubes em quatro turnos; a Manhoben Lalåhi é o grupo de treino da seleção sub-19 ("the Guam U-19 Training Squad"), um clube à parte (decisão do Guilherme)
- 2019/20: abandonada, sem campeão: a liga parou em 16/03/2020 pela pandemia de covid-19 ("league suspended as of Mar 16 due to Covid-19 pandemic and eventually abandoned") e não voltou; a tabela é a do abandono (RSSSF); 2020/21 e 2021/22 não foram disputadas; 12 jogo(s) da lista da RSSSF sem resultado ("-"): Strykers FC x Guam Shipyard; Sidekick SC x Rovers FC (Guam); Strykers FC x Rovers FC (Guam); Islanders FC (Guam) x Quality Distributors; Manhoben Lalåhi x Sidekick SC; Guam Shipyard x University of Guam; Strykers FC x Islanders FC (Guam); LOA Heat x Quality Distributors; LOA Heat x Rovers FC (Guam); Manhoben Lalåhi x Quality Distributors; Strykers FC x University of Guam; Guam Shipyard x Sidekick SC; sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Marcus Lopez (Strykers) com 27 gols até o abandono; a GFA só tem os 25 até a semana 11
- 2022/23: 5 clubes em três turnos, de janeiro a novembro de 2023, com a parada pelo tufão Mawar (maio de 2023; "rounds 9-12 played after rounds 13-15"); o NAPA Rovers desistiu antes de jogar ("withdrew"); o torneio de pré-temporada (6 clubes, 15 jogos) fica fora (decisão do Guilherme (5)); a Wings representou Guam no Marianas Club Championship de 2023; sem artilheiro (D-75: só com duas fontes que se conferem): a Wikipédia dá Marcus Lopez (Strykers) com 16 gols; sem 2ª fonte (a GFA só tem a corrida no meio da temporada)
- 2024: a G-League, com 15 clubes (os da Men's Premier League e os da Amateur Soccer League de 2022/23): três fases de grupos (três grupos de 5 em cada, redistribuídos, "carry over first phase records"), depois o playoff do título entre os 4 primeiros (semifinais, 3º lugar e final, em 08/09/2024, em Dededo) e o do 5º ao 8º lugar entre os outros 11; os 8 primeiros formaram a Håya Division de 2025; o ogol dá 0-0 no University of Guam 4-3 Dededo SC de 11/08/2024 (o jogo sem o placar lançado); a RSSSF dá "also reported 14-0" no Rovers 14-2 Islanders e "also reported 10-0" no Southern Heat 9-0 DSC: fica a RSSSF, que fecha as tabelas; classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da tabela geral das três fases de grupos
- 2025: a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora), com 9 clubes em turno e returno e o playoff dos 4 primeiros; a U16 National Academy (a seleção sub-16) desistiu depois da rodada 10 e todos os jogos dela foram anulados ("withdrew after round 10; all results annulled"): ficam fora, na observação, como em Hong Kong e Mianmar; o Rovers FC representou Guam no Marianas Club Championship de 2025; Fase de grupo: Rovers FC (Guam) não jogou com U16 National Academy (2025-08-10) (RSSSF, sem placar); Fase de grupo: U16 National Academy não jogou com Southern Heat Omega (2025-08-17) (RSSSF, sem placar); Fase de grupo: Quality Distributors não jogou com U16 National Academy (2025-08-24) (RSSSF, sem placar); Fase de grupo: U16 National Academy não jogou com Sidekick SC (2025-08-31) (RSSSF, sem placar); Fase de grupo: U16 National Academy não jogou com Wings FC (2025-09-07) (RSSSF, sem placar); Fase de grupo: Southern Cobras não jogou com U16 National Academy (2025-09-21) (RSSSF, sem placar); Fase de grupo: U16 National Academy não jogou com Guam Shipyard (2025-09-28) (RSSSF, sem placar); Fase de grupo: anulado, fora dos jogos: Sidekick SC 0-3 U16 National Academy (2025-04-06) [RSSSF: "awarded 0-3; later annulled"]; Fase de grupo: anulado, fora dos jogos: U16 National Academy 1-9 Strykers FC (2025-04-13) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: U16 National Academy 2-0 Quality Distributors (2025-04-27) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: Southern Heat Omega 3-4 U16 National Academy (2025-05-28) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: Guam Shipyard 3-3 U16 National Academy (2025-05-14) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: U16 National Academy 4-0 Southern Cobras (2025-05-21) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: Wings FC 7-0 U16 National Academy (2025-06-04) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: U16 National Academy 1-5 Rovers FC (Guam) (2025-06-14) [RSSSF: "annulled"]; Fase de grupo: anulado, fora dos jogos: Strykers FC 3-2 U16 National Academy (2025-08-02) [RSSSF: "annulled"]; classificação: o mata-mata (final, 3º lugar, semifinais, quartas) e depois a tabela da fase regular; os números são os da fase regular
- 2026: a Håya Division (o nome da 1ª divisão desde 2025; a 2ª é a Lagu Division, fora) em turno único com 7 clubes; o Guam Shipyard desistiu antes do começo ("withdrew before start season"); o ogol tem 19 dos 21 jogos (até 23/07/2026), 3 com 0-0 (sem o placar lançado: Strykers 7-1 Southern Heat, Quality Distributors 0-10 Wings, com o mando trocado, e Rovers 5-0 Sidekick) e o Quality Distributors 3-5 Strykers de 24/05 com 2-5: fica a RSSSF, que fecha a tabela

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Guam Shipyard: 9
- Rovers FC (Guam): 7
- Quality Distributors: 6
- University of Guam: 4
- Wings FC: 3
- Tumon Soccer Club: 2
- Anderson Bombers: 1
- Guam U-18: 1
- Cars Plus FC: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1990 | University of Guam | — |
| 1991 | University of Guam | — |
| 1992 | University of Guam | — |
| 1993 | University of Guam | — |
| 1994 | Tumon Soccer Club | — |
| 1995 | Guam Shipyard | — |
| 1996 | Guam Shipyard | — |
| 1997 | Tumon Soccer Club | — |
| 1998 | Anderson Bombers | Island Cargo |
| 1999 | Guam Shipyard | Carpet One |
| 2000 | Guam Shipyard | Navy (Guam) |
| 2001 | Guam Shipyard | — |
| 2002 | Guam Shipyard | — |
| 2003 | Guam Shipyard | — |
| 2004 | Guam U-18 | — |
| 2005 | Guam Shipyard | — |
| 2006 | Guam Shipyard | — |
| 2007 | Quality Distributors | Guam Shipyard |
| 2007/08 | Quality Distributors | Guam Shipyard |
| 2008/09 | Quality Distributors | Strykers FC |
| 2009/10 | Quality Distributors | Strykers FC |
| 2010/11 | Cars Plus FC | Quality Distributors |
| 2011/12 | Quality Distributors | Guam Shipyard |
| 2012/13 | Quality Distributors | Guam Shipyard |
| 2013/14 | Rovers FC (Guam) | Guam Shipyard |
| 2014/15 | Rovers FC (Guam) | Strykers FC |
| 2015/16 | Rovers FC (Guam) | Guam Shipyard |
| 2016/17 | Rovers FC (Guam) | Guam Shipyard |
| 2017/18 | Rovers FC (Guam) | LOA Heat |
| 2018/19 | Rovers FC (Guam) | Strykers FC |
| 2019/20 | — | — |
| 2022/23 | Wings FC | Strykers FC |
| 2024 | Wings FC | Rovers FC (Guam) |
| 2025 | Rovers FC (Guam) | Wings FC |
| 2026 | Wings FC | Rovers FC (Guam) |

**Rebaixados marcados na classificação:** 10 em 3 edições (só onde a tabela publicada marca a queda); quem mais caiu: Doosan FC (1), Southern Cobras (1), Sidekick SC (1), University of Guam (1), Islanders FC (Guam) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gum-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 10)

- **2005:** a tabela da Fall League da RSSSF não fecha ("W-D-L records do not add up for any teams bar Crushers; 5 more wins than losses; total goal difference +15"): parece contar só as vitórias contra as seleções de base ("hors concours"), sem os empates e as derrotas; e a RSSSF só tem 6 dos 15 jogos entre os 5 clubes da tabela; fica a tabela da RSSSF em tabelas_publicadas; os artilheiros da fase regular da Fall (Randy Espinosa, da sub-19, e Eric Sotto, da sub-16, com 12) ficam fora da tabela de artilheiros (um torneio só)
- **2006:** a tabela da Fall League da RSSSF fecha com os 66 jogos; a federação dava outros gols a três clubes ("[46-12?]" ao Quality Distributors, "[43-44?]" à sub-15 e "[6-68?]" ao Han Ma Um): a RSSSF explica que a GFA contou a vitória do Quality sobre a sub-15 na 1ª rodada como 2-0 para a sub-15 e o 8-0 sobre o Han Ma Um como 16-0; ficam os números da RSSSF; artilheiros só de um torneio (a Spring: Zach Pangelinan, do Shipyard, 10; a Fall, pela Wikipédia: Eric Sotto, da sub-17, 32), fora da tabela de artilheiros
- **2008/09:** o ogol tem os 60 jogos com os mesmos placares (58 casados pelo par e pela data), mas com a data um dia antes em todos (o fuso de Guam, UTC+10): fica a data da RSSSF
- **2009/10:** o ogol dá a data um dia antes em 51 dos 53 jogos casados (o fuso); o ogol repete o Quality Distributors 5-0 Carpet Masters de 13/12/2009 (duas vezes, com a data de 12/12) e não tem o 9-3 de 09/12 (a conferência casa a cópia com o 9-3; o 9-3 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF
- **2012/13:** o ogol dá 0-0 no Strykers 2-4 Quality Distributors de 23/03/2013 (o 0-0 do ogol é o jogo sem o placar lançado; o 2-4 fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF
- **2014/15:** o ogol dá Quality Distributors 4-6 Rovers em 18/10/2014 (a RSSSF 4-5, que fecha a tabela da RSSSF e a da Wikipédia): fica a RSSSF
- **2016/17:** a tabela da Wikipédia vem do Soccerway e difere da RSSSF num jogo: a matriz de resultados da Wikipédia dá Guam Shipyard 1-2 Quality Distributors no 1º jogo do par (a RSSSF 2-1), por isso o Shipyard 12-0-4 e 86-27 e o Quality 7-1-8 e 42-45 na Wikipédia (a RSSSF 13-0-3 e 87-26, 6-1-9 e 41-46, que fecham com os jogos dela); a matriz também põe o 0-10 entre os Strykers e o Rovers com o mando trocado (a RSSSF: NAPA Rovers 10-0 BOG Strykers); fica a RSSSF
- **2017/18:** o jogo Shipyard Haya x Pago Bay Disasters de 06/04/2018 foi dado como derrota por 0-3 aos dois ("awarded 0-3 against both, both forfeited"): entra sem placar (resultado_especial "awd"), e a tabela da RSSSF conta a derrota e os 3 gols contra para os dois ("2 more losses than draws and overall goal difference -6"); o U.O.G. Tritons x BOG Strykers de 26/04 não foi jogado ("no referees; match apparently cancelled"), por isso os dois com 15 jogos
- **2024:** o ogol dá 0-0 no University of Guam 4-3 Dededo SC de 11/08/2024 (o jogo sem o placar lançado); a RSSSF dá "also reported 14-0" no Rovers 14-2 Islanders e "also reported 10-0" no Southern Heat 9-0 DSC: fica a RSSSF, que fecha as tabelas
- **2026:** o ogol tem 19 dos 21 jogos (até 23/07/2026), 3 com 0-0 (sem o placar lançado: Strykers 7-1 Southern Heat, Quality Distributors 0-10 Wings, com o mando trocado, e Rovers 5-0 Sidekick) e o Quality Distributors 3-5 Strykers de 24/05 com 2-5: fica a RSSSF, que fecha a tabela

### Identidade dos clubes

Regras em `coleta/gum-1/clubes_gum.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga de Guam: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade (a vila).

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. Em Guam quase todo clube leva o nome do
patrocinador da temporada (Budweiser, Paintco, Bank of Guam, IT&E, Coors Light, NAPA...), e o nome muda com ele. As
fontes de identidade são a lista de campeões da RSSSF (guamchamp.html, de 09/11/2026, com a contagem de títulos), as
notas das páginas de temporada ("[*1] Andersen were renamed Wild Bill's II", 2008/09), os artigos dos clubes na
Wikipédia em inglês (wikipedia/clubes/) e os artilheiros (o mesmo jogador no mesmo clube com outro nome). As regras
foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números (importar.py).

Os casos (decisões do agente pela D-29 a):
- Guam Shipyard = Continental Micronesia G-Force (campeão de 1995 e 1996) = Coors Light Silver Bullets (1999 a 2001;
  "Silver Bullets", "Coors Light") = Staywell Zoom (Fall de 2001) = Shipyard Haya (2017/18). A RSSSF: "Coors Light Silver
  Bullets were renamed to Staywell Zoom for the 2001 fall season and then to Guam Shipyard for 2002" e conta os 9
  títulos juntos ("9 Guam Shipyard (includes Continental Micronesia G-Force, Coors Light Silver Bullets, Staywell
  Zoom)"); a Wikipédia (artigo "Guam Shipyard", hoje "Windward Wolverines") também. Em 2017/18 "Guam Shipyard and Haya
  United apparently merged into Shipyard Haya": o clube volta a se chamar Guam Shipyard em 2018/19 e fica com a história
  dele (a fusão continua o Shipyard); o Haya United (2016/17) fica à parte.
- Quality Distributors = Quality Distribution (2000, "formerly Wolverines I") = Quality Wolverines (2003) = "Quality
  Distributors/Wolverines" (2002); as grafias "Quality Distributers", "Quality Distrubuters", "Qual. Distributors",
  "Quality Distr." e "Distributors". O RII Wolverines ("formerly Wolverines II", 2000; "Wolverines" nos jogos) é outro
  clube: "Wolverines 3-0 Quality Distribution" (2000).
- University of Guam = University of Guam Tritons = UOG Tritons (U.O.G. Tritons, 2017/18 e 2019/20) = Tritons (2000 a
  2002): o time da universidade, campeão de 1990 a 1993 (lista da RSSSF). Em 2002 "University of Guam Tritons (who do
  not enter the Fall League) were renamed Harley Davidson" e em 2005 "E-Depot formerly University of Guam Tritons" (os
  dois na 2ª divisão, fora). O "Tumon FC University of Guam" de 2024 ("Tumon UOG") é o mesmo clube: a University of
  Guam ganhou a Amateur Soccer League de 2022/23, e "all clubs ... admitted to new G-League for 2024" (RSSSF 2022/23); a
  Wikipédia põe os "UOG Tritons", com os 4 títulos, entre os 15 clubes de 2024, e a RSSSF dá o "Tumon FC University of
  Guam" no lugar (em 2025 o time joga a Lagu Division como "Tumon FC"; a troca de nome não muda o clube). Confirmado
  em 24/12/2026: o site da universidade (uog.edu, notícias de 30/01/2025) chama o time dela de "UOG Tumon Tritons"
  ("The UOG Tumon Tritons defeated Crushers FC 7-2 in the Guam Football Association Futsal League"), e a lista de
  clubes da GFA tem o "Tumon FC UOG Tritons" com o contato do atletismo da UOG.
- Tumon Soccer Club = Tumon Taivon (campeão de 1994, "Tumon Taivon (Tamuning)") = CSX Tumon Club (2000; "CSX" é o
  patrocínio): a RSSSF conta os 2 títulos juntos ("2 Tumon Taivon (includes Tumon SC)"). Os Carpet Masters, de Tamuning,
  "possibly successors of former champions Tumon Taivon" (RSSSF 2003): sem prova, à parte.
- Rovers FC = NAPA Rovers (NAPA é o patrocínio) = Rovers: a Wikipédia ("Rovers FC (Guam)", fundado em 2009, na 1ª
  divisão desde 2013/14) e a RSSSF contam os 7 títulos juntos. O Bobcat Rovers de 2017/18 ("apparently reserve side of
  NAPA Rovers") é o time reserva, à parte.
- Strykers FC = Paintco Strykers (2006 a 2013/14; "PaintCo") = Benjamin Moore Strykers (2010/11; a Paintco vende as
  tintas Benjamin Moore) = Strykers (2014/15, 2015/16) = Bank of Guam Strykers (2016/17 em diante; "BOG Strykers"): o
  clube de Keith Dickson, fundado em 2005 (Wikipédia, "Bank of Guam Strykers FC"), que tinha o Christian Dickson no
  time desde 2005 ("Christian Dickson (Strykers)", 2ª divisão de 2005; "Christian Dickson (Paintco Strykers)", 2007/08).
  O Bank of Guam Strykers B (2017/18, "reserve side of Bank of Guam Strykers") fica à parte. O "Strykers FC Beercelona"
  de 2024 é o Beercelona de 2017/18 (o mesmo nome no fim; em 2025 na Lagu Division), à parte.
- Southern Cobras = Team No Ka Oi (2006 a 2007/08; "No Ka Oi") = NO KA OI Guam SC (2008/09 e 2009/10; "[*2] No Ka Oi
  were renamed NO KA OI Guam SC") = MDA Cobras (2010/11, 2ª divisão: "NO KA OI Guam SC were renamed MDA Cobras"): o
  Ashton Surber foi artilheiro pelo "Team No Ka Oi" (2007/08) e é o 3º artilheiro pelos Southern Cobras (2015/16). O
  "Dededo A" de 2003, que "another source lists as No Ka Oi" (na 2ª divisão de 2003), fica à parte, sem prova.
- Crushers FC = Orange Crushers (2002 a 2006) = Mobil Crushers (2004, "Orange Crushers were renamed Mobil Crushers";
  "Crushers I" na tabela) = IT&E Crushers (2007/08; "ITE Crushers") = Bank of Guam Crushers (2008/09, 2009/10) = Crushers
  (2017/18) = Crushers FC (2024): o mesmo clube com o patrocinador de cada época. O "Orange Crushers" da 2ª divisão de
  2007/08 ("the reserve side of IT&E Crushers"), o "Orange Crushers 2" e o "Crushers II" ficam fora (2ª divisão).
- Blue Dragons = Blue Dragons A (2003, 2004; "Blue Dragons A" e "Blue Dragons B" na Spring de 2003) = Coretech Blue
  Dragons (2005) = CoreTech (Fall de 2006; "Core Tech"); o Blue Dragons B (2003) é o segundo time, à parte. O "Dragons"
  da Spring de 2002 ("n/p Dragons [withdrew]") é o Blue Dragons.
- Toyota 4-Runners = Toyota-4 Runners = Toyota 4Runners = AK 4-Runners (2003; "AK 4 Runners", "AK-4 Runners": na mesma
  tabela da Fall de 2003/04 o "GKTV 4-1 Toyota 4-Runners" é o jogo do AK-4 Runners) = "Toyota 4-Runners/Guam Masters"
  (Fall de 2002) = "Masters" (Spring de 2002: "Toyota 4-Runners [new name Masters?]"; a tabela tem o Toyota 4-Runners e
  os jogos o Masters).
- Pumas (Guam) = IT&E Pumas (2001 a 2005; "IT&E", "IT&T Pumas", "I&TE Pumas", "Pumas"): o nome sem o patrocínio (a IT&E
  é a telefônica) leva o país, porque já há os Pumas do México no banco.
- Guam Insurance Adjusters = GIA (2001) = "Guam Insurance Injusters" (2002, grafia).
- Anderson Bombers = Anderson Soccer Club (campeão de 1998; "Andersen Soccer Club" na Spring) = Anderson Bombers (2000,
  2001, 2017/18) = Wild Bill's II (2008/09, "[*1] Andersen were renamed Wild Bill's II": o Andersen AFB, campeão da 2ª
  divisão de 2007/08) : o time da base aérea de Andersen (Yigo). A Wikipédia liga o "Anderson Soccer Club" ao artigo
  "Wild Bill's II" (que não existe); a RSSSF de 2007/08 chama o Big Navy, desclassificado da 2ª divisão, de "Wild Bill's
  II (Navy)" (fora do escopo; a nota de 2008/09 vale para a 1ª divisão).
- Navy (Guam) = Navy FC (campeão da Fall de 2000): o time da Marinha; o nome leva o país (há o Navy da Tailândia).
- Wings FC, Islanders FC (Guam), Tigers FC (Guam): os nomes já existem em outros países (Wings, de Vanuatu; Islanders FC,
  das Ilhas Virgens Britânicas; Tigers FC, das Ilhas Cayman); os dois últimos levam o país. Tigers FC (Guam) = Tigers
  (2002, 2003) = TakeCare Tigers (Fall de 2006; "Take Care Tigers", "Tigers [aka Take Care]") = Tigers FC (2024): o mesmo
  nome, sem prova de refundação (a confirmar: não aparece de 2007 a 2023).
- Sidekick SC = Sidekicks = Sidekicks FC = Sidekicks SC = Paradise Sidekicks (ogol).
- Espada FC = Fuji-Ichiban Espada FC (2010/11, 2011/12; "Fuji-Ichiban" é o patrocínio) = Espada (Table 35 Espada FC na
  Wikipédia).
- LOA Heat = LOA Heat SC = Lots of Art Heat (Wikipédia). O Southern Heat Omega (2024 em diante), sem prova de ligação, à
  parte.
- Dededo A e Dededo B (2003) à parte; o Dededo SC ("DSC", 2024) à parte.
- Big Blue = Big Blue Drydock of Guam (2005); "unclear whether Big Blue are new name for Guam Shipyard II" (RSSSF 2004):
  à parte.
- Guam Korea TV = GKTV (2003/04, 2004); KFA Guam = KFA ("Korean Football Association of Guam", 2000).
- As seleções de base (decisão do Guilherme de 23/12/2026): cada uma é um clube à parte, com o nome da época, como a
  sub-23 da Taipé Chinesa: Guam U-19 ("Under-19", "U19 National Team", "Guam U-19"), Guam U-18 ("Under-18", campeã de
  2004), Guam U-17 ("Under-17", "U17 National Team"), Guam U-16 ("Under-16", "Guam U-16"), Guam U-15 ("Under-15", "U15
  National Team"), Manhoben Lalåhi (2018/19 e 2019/20, "the Guam U-19 Training Squad") e U16 National Academy (2025).
- Os outros clubes de uma época só (Carpet One, Lai National Football, Frank Cable, Military United, FSM Recycling,
  Dodge Rams, Samurai Restaurant, Han Ma Um, Biohazard, Cars Plus FC, Guahan ICRC, Doosan FC, Haya United, EuroCar,
  Familia, Pago Bay Disasters, Isla de Ladrones, Tumon Typhoons, Southern Heat Omega) ficam com o nome da RSSSF.
Nome de exibição: o nome de agora sem o patrocínio quando a fonte o separa ("Strykers FC", "Crushers FC", "Rovers FC");
com o país quando o nome já existe em outro país do banco ou nos outros pacotes (conferido em 23/12/2026).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região, país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** 2020/21 e 2021/22 (não houve); a 2026/27 (em andamento); a 2ª divisão (Division Two e Three, a First Division de 2003 e 2004, a Amateur Soccer League de 2019/20 e 2022/23, a Lagu Division); a GFA Cup; a Fall Classic de 2010/11; o torneio de pré-temporada de 2022/23; o Marianas Club Championship.
- **Edições sem jogos:** 10 (1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999).
- **Edições sem jogos** (10): 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

## 10. Arquivos e comandos

Código em `coleta/gum-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa a liga de Guam no ogol ("liga-guam", id 630; as edições com o nome "guam-soccer-league-AAAA") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Guam para data/coleta/gum-1/rsssf/: a lista de campeões (guamchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/gum-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga de Guam (Guam Soccer League, hoje G-League Håya Division). |
| `clubes_gum.py` | Clubes da liga de Guam: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade (a vila). |
| `explicacoes.py` | Correções e casos especiais da liga de Guam, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Guam, já com o nome de exibição dos clubes (clubes_gum.py). |
| `importar.py` | Monta o pacote do Campeonato Guamês (gum-1) em data/coleta/gum-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Guam (data/coleta/gum-1/rsssf/, pasta tablesg/ da RSSSF). |
| `parte2.py` | As edições da liga de Guam em fases, pela página da RSSSF (o mesmo mecanismo do coleta/mng-1/parte2.py, adaptado): |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/gum-1.md) a partir do pacote e de data/coleta/gum-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/gum-1/wikipedia/temporadas/), pelo módulo |

- Fontes baixadas: `data/coleta/gum-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-gum-1/`.
- Pacote: `data/coleta/gum-1/pacote/`; relatório: `docs/coleta/gum-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/gum-1/baixar_ogol.py
python coleta/gum-1/baixar_rsssf.py
python coleta/gum-1/baixar_wikipedia.py
python coleta/gum-1/importar.py
python coleta/gum-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py gum-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

