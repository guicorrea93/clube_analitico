# Revisão: Campeonato São-Cristovense (`skn-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo SKN1. Achados com prefixo `SKN1`: 21 no total, sendo 3 altos, 7 médios e 6 baixos
abertos e 5 `nao-e-erro`. Dois revisores fizeram o grupo SKN1 ao mesmo tempo; este relatório junta os dois (os
achados SKN1-017 a 021 e os complementos de SKN1-004 e 011 são do 2º revisor). Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão (reconferência de
15/12 e adendos de 16/12)").

**Banco e site.** O banco local tem a carga de 16/12, feita do pacote anterior (c9c0d3b4): 50 edições, 2.295 jogos, 261 linhas de
classificação e 906 gols com autor. Banco e pacote só diferem numa observação, que é a única mudança do 56be6d25 na skn-1:
- o Conaree x Mantab de 25/10/2007 ganhou o fim da nota ("due to heavy rain").

**A skn-1 não está no site.** https://clubeanalitico.pages.dev/dados/skn-1.js devolve a página inicial, e não há
`painel/dados/skn-1.js`.

**Resumo.** Os títulos e os jogos estão certos:
- os 50 campeões batem com a Wikipédia en;
- os placares das 25 séries finais batem com a lista da RSSSF;
- 1.098 dos 1.107 jogos que o site da SKNFA tem (2015/16 a 2025/26) têm o mesmo placar.

Os problemas estão em quatro pontos:
- **a ordem do 3º para baixo** não segue a fase final (D-02). O 3º do pódio está errado em 7 edições;
- **os rebaixados.** Há duas marcas a mais em 2011/12 ("eventually retained"), e faltam St. Peter's (1999 e 2001/02), St. Thomas
  (2008/09) e Cayon (2006/07);
- **a leitura da coluna da direita da página.** Ela trouxe 3 datas erradas e 6 notas cortadas;
- **o que a página tem e o pacote não:** a 1ª divisão de 1978 inteira (tabela, 37 jogos e 2 rebaixados; SKN1-017) e os dois
  empates "drw" de 2004/05 (SKN1-018).

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 50 edições (23 sem jogos) e 2.295 jogos (2.282 com placar);
  - 7.208 gols, 906 com autor, e 34 clubes;
  - 33 rebaixados em 17 edições, 0 artilheiros e 0 cartões.
- Gols com autor x placar: nenhum problema (`revisao/SKN1/cc_clubes.py`).
- Varredura adaptada ao pacote (`revisao/SKN1/cc_varredura.py`, cópia do ATG1; resumo em `revisao/SKN1/cc_resumo.py`). Os avisos que
  deu:
  - edições só com o campeão (1951/52 a 1998) e com a classificação parcial (1996, 1997, 1999 e 2001/02): é o esperado;
  - o Cayon com 2 jogos em 28/03/2007: vem da página, e um dos jogos foi abandonado. Já está explicado;
  - "mesmo mando repetido": são os três turnos de 2013/14 a 2017/18, em campo neutro (Warner Park).
- Efeitos do 56be6d25 na skn-1:
  - o intervalo de datas não mexeu em nenhum jogo. O único da página ("[Jan 16,17]", stkitts2010) é da Division One;
  - o rebaixamento negado não mexeu em nada. Mas a frase desta liga é "eventually retained", que o `_REL_NEGADO` não conhece
    (**SKN1-002**).

## A. Edições e títulos
- **Campeões** (**SKN1-014**, `nao-e-erro`):
  - Wikipédia en (SKNFA Premier League, "Previous winners"): 50 de 50 iguais;
  - 2018/19 ("abandoned") e 2020/21 ("not held") estão sem edição, nas duas fontes;
  - a RSSSF conta "49 since 1963" e deixa o Rovers de 1951/52 fora da contagem, mas lista o título. A Wikipédia dá "Rovers 1".
- **Vices e finais.** Os placares das 25 séries finais (1999 a 2025/26) batem com a lista da RSSSF (`stkittschamp`), inclusive
  os pênaltis (`revisao/SKN1/cc_finais.py`). De 2015/16 em diante, a SKNFA tem os mesmos jogos.
- **SKN1-021** (`nao-e-erro`): campeões e finais pela imprensa e pela SKNFA, independentes da RSSSF: 2008/09 (SKNVibes),
  2015/16 (SKNFA, Best of 3), 2019/20 (SKN Pulse), 2024 (SportsMax) e 2025 (SKNVibes). Todos batem.
- **Qual é a 1ª divisão.** É a liga de São Cristóvão:
  - a Wikipédia en a chama de "the Saint Kitts top division", e a SKNFA de "Premier League";
  - os clubes de Névis jogam nela desde 2015/16 (CCC Bath United);
  - a liga de Névis tem campeões próprios e é regional. Fica fora, como no escopo A;
  - **SKN1-020** (`nao-e-erro`): houve um só playoff entre os campeões das duas ilhas, o "Champion of Champions Cup 2005"
    (`stkitts05` l.149-158: Bath United 0-3 Village Superstars no 1º jogo, a volta sem resultado). Não há outra edição, a
    lista não o conta, e o Village já é o campeão de 2004/05. O Bath United (Névis) jogou a liga em 2015/16 e de 2021/22 a
    2025/26 e nunca foi campeão nem vice. Nenhum título saiu de torneio com clubes de Névis: não há pergunta.
- **SKN1-010** (baixa): o `nome_oficial` é "SKNFA Premier League" nas 50 edições. A liga foi Premier Division até 2007/08 e Super
  League de 2008/09 a 2018/19.
- **Edições abandonadas e sem campeão (D-31):**
  - 2018/19 foi abandonada e 2020/21 não houve. As duas estão sem edição, como na lista;
  - não há edição sem campeão no pacote.

## B. Classificação, rebaixados e acessos
- **SKN1-001** (alta), D-02. Do 3º para baixo, a ordem é a dos pontos de todos os jogos. Pela D-02 e pela D-32, deveria ser a da
  tabela da fase final (Final Four ou Super Six) que a página publica (`revisao/SKN1/cc_d02.py`).
  - O 3º está errado em 7 edições: 2002/03, 2004/05, 2005/06, 2010/11, 2012/13, 2015/16 e 2023;
  - em 2019/20 e 2021/22 estão errados do 4º ao 6º;
  - em 2005/06, o Garden Hotspurs jogou o Final Four no lugar do Conaree (decisão do SKNOC) e fica em 5º.
  - A causa: o `ler_rsssf.py` cria as tabelas com fase vazia (grava "Primeira fase" no `tabelas_publicadas.csv`), e a
    `classificacao_comum.d02()` só usa tabela com fase. Nas edições incompletas, o `importar.py` nem chama a d02. Nas outras 13
    edições, a ordem certa é coincidência.
- **SKN1-002** (alta). Em 2011/12, o Cayon e o Mantab estão marcados rebaixados. A página diz "eventually retained for the top
  level", e os dois jogam 2012/13. É código comum (`_REL_NEGADO`).
- **SKN1-003** (alta). Rebaixados escritos na página e que faltam:
  - 1999: o St. Peter's ("Relegated to First Division", na abertura de 2000/01);
  - 2001/02: o St. Peter's ("Relegated: Blackburns FC and St. Peter's FC").
  - O Blackburns de 2001/02 jogou a 1ª divisão de 2002/03 e deve ficar sem a marca, com nota.
  - É o LCA1-001: a classificação dessas edições só tem campeão e vice. Vale a D-134.
- **SKN1-004** (media). Rebaixados sem frase:
  - 2008/09: o St. Thomas está abaixo da linha de corte da tabela e jogou a Division One de 2009/10;
  - 2006/07: o Cayon, pela Wikipédia en;
  - complemento (24/12): 2002/03 Blackburns, 2003/04 Cayon ("Cayon promoted" da Division I de 2004/05) e 2009/10 CFBC e WAHS
    (na Division One de 2010/11) estão na 2ª divisão do ano seguinte, com a mesma prova do St. Thomas: entram no SKN1-004.
- **SKN1-005** (media), 2001/02:
  - o vice está com os números da tabela depois de 3 rodadas;
  - o `num_clubes` é 6, e eram 7.
- **SKN1-016** (`nao-e-erro`):
  - 2017/18: o St. Thomas rebaixado em 8º está certo. A Wikipédia marca o Saddlers, mas o Saddlers jogou 2018/19;
  - 2004/05 e 2005/06 seguem a página: o playoff de 2005/06 foi cancelado.
- **Acessos.** É a 1ª divisão, então não há acesso para marcar. Os promovidos aparecem nas tabelas da Division One, que estão fora.
- **Ajustes de pontos.** São três, e conferem com as notas da página: St. Paul's -2 em 2004/05, e Village -2 e St. Paul's -6 em
  2025/26.
- Edições em que entra e sai clube sem texto na página (`revisao/SKN1/cc_sobe_desce.py`): 2002/03 (Blackburns), 2003/04 (Cayon) e
  2009/10 (CFBC e WAHS). A página do ano seguinte os põe na 2ª divisão: foram para o SKN1-004
  (`revisao/SKN1/rebaixados.py`).
- **SKN1-017** (media), 1978: a página `stkitts78` (da própria coleta) tem a 1ª divisão inteira: a tabela de 9 clubes
  (Superstars campeão, Newtown 2º, Santos 3º; Electrofab Soho e Sun Island Chelsea "relegated") e 37 jogos de 10/08 a
  25/10/1978. O pacote tem só o campeão e diz que "a RSSSF não tem os jogos". Em 1963 falta o 3º (Rivals, `stkitts63`).

## C. Jogos e datas
- **Fonte nova: o site da SKNFA** (sknfa.com, API do SportsPress; `revisao/SKN1/cc_sknfa.py`; **SKN1-015**, `nao-e-erro`):
  - 1.107 jogos casados, de 2015/16 a 2025/26: 1.098 placares iguais e 1.088 datas iguais;
  - das 19 datas diferentes, 1 é erro do pacote (SKN1-007) e 18 são de 1 a 3 dias, sem padrão;
  - os jogos do Super Six de 2019/20, em novembro e dezembro de 2020, batem;
  - o cache da SKNFA foi baixado por outro revisor do grupo, em `data/cache/revisao/SKN1/sknfa_ev_*.json`.
- **SKN1-012** (baixa): 7 placares divergem da SKNFA, e num deles muda o vencedor (25/09/2016, Village x UORJ). A recomendação é
  manter a RSSSF até ter uma 3ª fonte.
- **SKN1-007** (media): o cabeçalho de data que divide a linha com o fim de uma nota da coluna da direita não foi lido:
  - 2008/09: dois jogos com 14/05/2009 no lugar de 16/05;
  - 2019/20: o Cayon x St. Peter's com 24/11/2019 no lugar de 26/11. A SKNFA confirma o 26/11;
  - o Challengers 3-0 Parsons ("not played; apparently awarded") ficou como vitória normal.
- **SKN1-008** (baixa): 6 notas cortadas ou perdidas (1996, 1997, 2008/09, 2010/11, 2013/14 e 2025). É a nota na coluna da
  direita (`revisao/SKN1/cc_notas.py`).
- **SKN1-006** (media): em 2001/02, o "Pre-Season Match" de 23/09/2001 está na fase de liga.
- **SKN1-018** (media): os dois "drw" de 2004/05 (Newtown x St. Peter's, 19/02/2005; St. Paul's x St. Peter's, 27/02/2005)
  ficaram de fora. O conserto do ATG1-006 ficou só no `ler_rsssf.py` do atg-1; o da skn-1 (copiado do guy-1) ainda descarta,
  e os do aru-1, bah-1, ber-1 e aia-1 também (`revisao/SKN1/linhas_fora.py`: fora disso, só ficaram de fora os terceiros
  jogos "n/p" e dois "abd" completados depois, como deve).
- **SKN1-019** (baixa): o autor 'Orlando "Mitchum' (2009/10, aspas da página) e os 3 gols do Garden 0-3 St. Paul's de
  16/07/2009 perdidos ("also credited to").
- **SKN1-009** (baixa): em 2001/02 a rodada foi herdada, e o "Rockets" foi parar na observação.
- **Datas** (`revisao/SKN1/cc_datas.py`): os cabeçalhos com "?" ("[Mar 30?]"), só com o mês ("[Dec]", "[Sep/Oct]") ou "[date?]"
  deixam o jogo sem data, como manda a regra. A 15ª rodada de 2005/06 está sem data de propósito (CONSERTA_TEXTO).
- **W.O. e "bt".** Em 2000/01, 2001/02 e 2004/05, o "bt" e o "lt" são W.O. com a observação "vitória ... sem placar conhecido"
  (LCA1-007; não abri achado). Os 21 "awd" levam o placar do W.O., como nas outras ligas da CONCACAF (a D-59 vale para os
  estaduais).
- **Por década:**
  - anos 1990: 6 jogos e 2000: 608, sem 2ª fonte;
  - anos 2010: 1.088 jogos, dos quais 571 conferidos (SKNFA, 2015/16 a 2017/18);
  - anos 2020: 593 jogos, dos quais 536 conferidos (SKNFA);
  - 2ª contagem, do 2º revisor (`revisao/SKN1/comparar_sknfa.py`, casando até 5 dias e lendo o gol de cada clube no
    campo "results" da API): 1.118 casados, 1.110 placares iguais (99,3%), 1.098 datas iguais; os mesmos placares divergentes.
    Imprensa (SKN1-021): 2 jogos do Final Four de 2009/10 e as finais de 2019/20 e de 2025 batem;
  - participantes de 2015/16 a 2025/26 iguais aos da SKNFA (`revisao/SKN1/participantes_sknfa.py`): os rebaixados marcados
    nesses anos não jogam o ano seguinte; os clubes a mais no site são de jogos da Division 1 com a etiqueta errada.

## D. Artilheiros
- O pacote não tem nenhum. A Wikipédia en dá os artilheiros de 2017/18 a 2025/26, e a RSSSF só os de 2003/04, 2006/07 e um de
  2008/09 (de Névis). Nenhuma temporada tem duas fontes que se conferem, então está certo pela D-75. Em 2019/20 o nome
  (Keithroy Freeman) tem duas fontes (Wikipédia e SKN Pulse, "Golden Boot"), mas o número só uma (SKN1-021).

## E. Clubes
- **Homônimos** (`revisao/SKN1/cc_clubes.py`). Os seis que colidem com clubes do banco levam o país: Rovers FC, Manchester United,
  Blackpool, Santos, Benfica e Chelsea. Isso os separa de Rovers FC (MEX e GUM), Santos (BRA, GUY, DOM...), Benfica (POR, BRB),
  Chelsea (ENG, NZL, LES) e Manchester United (ENG, SWZ). O "Blackburns" fica sem sufixo, e o da Dominica é "Blackburns
  (Dominica)": não colidem.
- **Outras competições.** Nenhum clube da skn-1 joga outra competição do banco, porque não há copa do Caribe nem da CONCACAF no
  banco.
- **Identidades:**
  - **SKN1-011** (media). O SPD United e o Saddlers United são o mesmo clube pela Wikipédia en ("formerly known as SPD United")
    e pela SKNFA (o mesmo patrocinador, "Fast Cash"). A própria RSSSF diz "SPD United were renamed Saddlers United"
    (`stkitts2018` l.38), e na SKNFA é o mesmo cadastro (team 144, `fast-cash-spd-united`). Decisão SKN1-D1;
  - Cayon FC = Cayon Rockets e Strikers = St. Thomas Trinity Strikers: confirmados pela SKNFA e pela Wikipédia (SKN1-016);
  - Old Road United e United Old Road Jets continuam separados. A SKNFA chama o UORJ de "Old Road United Jets" e a Wikipédia dá o
    artilheiro de 2025/26 ao "Old Road United", mas isso é pista, não prova.
- **SKN1-013** (baixa, banco-painel): não há a bandeira de SKN nem os escudos. A SKNFA e a Wikipédia têm os escudos.

## F. Painel
- Não se aplica, porque a skn-1 não está no site. Antes de entrar, faltam o SKN1-001 a 003.

## Código comum da coleta CONCACAF (para juntar com as outras ligas)
- `classificacao_comum._REL_NEGADO` não conhece "eventually retained" (SKN1-002);
- `classificacao_comum.d02()` só ordena pela fase final quando a tabela tem fase, e o leitor grava a tabela com fase
  vazia; nas edições "incompleta" o `importar.py` nem chama a `d02()` (SKN1-001; como DOM1-002 e CUB1-003);
- `rebaixados_do_ano()` só marca quem está na classificação: o rebaixado de edição com classificação parcial se perde
  (SKN1-003; LCA1-001, CUB1-002), e `REBAIXADOS_OUTRAS_FONTES` aceita um clube por temporada (SKN1-004);
- o leitor copiado do guy-1 ainda descarta "drw" (SKN1-018; o conserto do ATG1-006 ficou só no atg-1);
- a nota da coluna da direita que divide a linha com o cabeçalho de data: data perdida e nota cortada (SKN1-007, SKN1-008;
  o 56be6d25 juntou só as notas recuadas).

## Perguntas ao Guilherme
1. **SKN1-D1** O SPD United (2012/13 a 2016/17) e o Saddlers United (2017/18 em diante) são o mesmo clube? A recomendação é A,
   juntar com o nome de época (SKN1-011). Detalhes em `decisoes_SKN1.md`.

## Fontes
- RSSSF (base da coleta), as páginas em `data/coleta/skn-1/rsssf/`:
  - https://www.rsssf.org/tabless/stkittschamp.html
  - stkitts<aa>.html
- Wikipédia en (cache em `data/cache/revisao/SKN1/`):
  - https://en.wikipedia.org/wiki/SKNFA_Premier_League
  - 2014–15 a 2017–18 SKNFA Super/Premier League
  - SPD_United_FC, Cayon_Rockets, St_Thomas_Strikers_FC, United_Old_Road_Jets_FC, St._Peters_Strikers_FC
- SKNFA: https://sknfa.com/wp-json/sportspress/v2/events?leagues=19 (e 187, 70, 73), temporadas de 2015 a 2026.
- Nota: outros revisores trabalharam ao mesmo tempo em `revisao/SKN1/`. Os scripts do 1º revisor têm o prefixo `cc_`; os do
  2º, sem prefixo: `comparar_sknfa.py`, `participantes_sknfa.py`, `d02.py`, `rebaixados.py`, `linhas_fora.py`,
  `clubes_banco.py`, `homonimos.py`, `pacote_banco_site.py`, `juntar_achados.py` (cada um com a saída `.txt`).
- Imprensa (cache em `data/cache/revisao/SKN1/`): https://www.sknvibes.com/news/newsdetails.cfm/12585 ;
  https://www.sknvibes.com/news/newsdetails.cfm/14155 ; https://www.sknvibes.com/news/newsdetails.cfm/126522 ;
  https://sknpulse.com/?p=29157 ;
  https://sportsmax.tv/football/item/150858-s-l-horsfords-st-paul-s-united-crowned-2024-national-bank-premier-league-champions ;
  https://www.sknis.gov.kn/?p=23703 (Final Four de 2017).
