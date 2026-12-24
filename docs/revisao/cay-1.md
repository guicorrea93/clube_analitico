# Revisão: Campeonato Caimanês (`cay-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo CAY1. Achados com prefixo `CAY1`: 14 no total, sendo 3 altos, 4 médios e 2
baixos abertos, e 5 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão
(reconferência de 15/12 e adendos de 16/12)"). **A cay-1 não está no banco local nem no site**: `db/futebol.db` (de 16/12) não tem
a competição nem o país CAY, e https://clubeanalitico.pages.dev/dados/cay-1.js devolve a página inicial. Nada desta revisão está no
ar. O teste de carga numa cópia do banco passa: "cay-1: 55 edições, 3074 jogos, 75 clubes novos -> OK".

**Resumo.** Os campeões e os jogos recentes estão certos:
- os 33 campeões que as Wikipédias en, es, fr e de dão para clubes das Ilhas Cayman batem (1970/71 a 1972/73 e 1996/97 a
  2025/26). Os 22 campeões de 1973/74 a 1995/96 só a RSSSF tem: as Wikipédias dizem "Unknown" ou trazem clubes de fora da liga;
- os vices com 2ª fonte batem (14 de 14), e as tabelas também: 82 de 82 linhas da Wikipédia en;
- dos 930 jogos que o ogol tem (2012/13 a 2025/26), 902 têm o mesmo placar. Nas diferenças, a RSSSF fecha com a tabela.

Os problemas estão em quatro pontos:
- **rebaixados.** Faltam 4: em 1989/90, 1990/91 e 2013/14. Em 2008/09 e 2016/17 o rebaixamento foi desfeito e a marca continua;
- **o aviso das edições incompletas.** Em 17 edições os números da classificação são de uma tabela do meio da temporada, e a
  edição não diz;
- **buracos que dá para fechar.** A 2011/12 não tem jogos, mas o ogol tem os 84, e eles fecham com a tabela. Não há artilheiro
  nenhum, mas 11 temporadas têm o mesmo artilheiro na RSSSF e na Wikipédia;
- **o efeito do 56be6d25 está certo.** O Nissan United (1989/90) e o Future SC (2024/25) perderam a marca, e as duas páginas
  dizem "relegated but (later) reprieved". 275 jogos ficaram sem data, com a nota "data entre", pela decisão de 23/12.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 55 edições (2 sem jogos: 2011/12 e 2024/25), 3.074 jogos (2.941 com placar), 409 gols
  com autor (nenhum jogo com mais autores que gols; `revisao/CAY1/clubes_e_gols.py`), 75 clubes, 33 rebaixados, 0 artilheiros e
  0 cartões.
- Regressão contra o pacote anterior (`git show 56be6d25~1`, `revisao/CAY1/regressao_56be6d25.py`). Mudaram só duas coisas, as
  duas esperadas:
  - 275 jogos perderam a data e ganharam "data entre ... (a página dá só o intervalo)";
  - duas linhas de classificação perderam o "rebaixado" (CAY1-011).
  Edições, clubes e placares não mudaram.
- Varredura de tela adaptada ao pacote (`revisao/CAY1/varredura_pacote.py`, cópia da LCA1; saída `varredura.txt`). Os avisos são
  esperados:
  - "jogou e não está na classificação": clubes que desistiram ou foram expulsos, com os jogos anulados (1970/71, 1971/72,
    1972/73, 1974/75, 1981/82, 2001/02, 2006/07, 2007/08 e 2022), o CNB de 1988/89 e o Boca de 1992/93, sem campanha na página,
    e os 10 clubes de 1984/85 (CAY1-006);
  - "na classificação sem jogar": 2000/01, 2002/03, 2011/12 e 2024/25, que têm só a tabela;
  - "pontos fora de ordem": é a fase alcançada (D-02) em 2001/02 a 2003/04 e no quadrangular de 1989/90, e as tabelas de outro
    momento em 1976/77 e 1981/82;
  - "mesmo mando repetido": é o turno triplo de 2008/09 a 2016/17;
  - dois jogos do Scholars no mesmo dia em 2006/07: está assim na página.
  Não achou clube contra ele mesmo, jogo repetido na mesma data, data fora dos anos da edição, campeão fora do 1º lugar nem
  posição repetida.

## A. Edições e títulos
- As 55 edições são os 55 títulos da lista da RSSSF (`caymanchamp.html`), como no escopo A de 22/12. Os anos de um ano só
  (1987, 1988 e 2022) seguem a lista.
- Campeões contra a 2ª fonte (**CAY1-010**, `nao-e-erro`):
  - Wikipédia en, es, fr e de: 33 de 33 iguais onde dão um clube da liga. O "B-Rite Stars" é o By-Rite Stars;
  - de 1973/74 a 1995/96 elas não servem. Dizem "Unknown" ou trazem o "Yama Sun Oil" em 1979/80 e 1980/81, que é o YaMa Sun Oil
    de Porto Rico, campeão da `pur-1` em 1980. Trazem também o "St. George's" em 1982/83, ano sem liga na RSSSF, e o "Mont
    Joly" em 1983/84. A fr dá ainda o "Interpol FC" em 1978/79, mas o Interpool não joga a liga desde 1975/76. O título de
    1978/79 é do Woods United, pela média de gols;
  - a imprensa local e a CIFA não deram. O Cayman Compass responde 403, e não insisti. O caymanfootball.ky manda para uma
    página de domínio à venda, e o caymanfootball.com é o site antigo, de 2013.
- Vices com 2ª fonte: 14 de 14 iguais.
  - 2009/10 a 2020/21: Wikipédia en (tabelas) e ogol;
  - 2022/23: a manchete do Cayman Compass que a Wikipédia fr cita, "Scholars wins league title over Elite on goal difference";
  - 2025/26: ogol, com a temporada incompleta.
  Os vices de 1970/71 a 2008/09, 2022, 2023/24 e 2024/25 só a RSSSF tem.
- **CAY1-006** (media), o aviso das edições incompletas. A observação diz só "jogos incompletos: a página tem só parte dos jogos
  (fonte de jornal)". Mas, em 17 edições de 1974/75 a 1996/97 e em 2006/07 e 2007/08, os números da classificação são de uma
  tabela do meio da temporada. A posição é a da tabela final. Exemplos:
  - 1990/91: o campeão CNB aparece com 9 pontos, atrás de Scholars e Strikers, com 10, porque a tabela é a de 27/12;
  - 1977/78 e 1993/94: os números são da "Halfway Table";
  - 1984/85: a classificação tem só os 3 do "Top Final Table", e os jogos têm 13 clubes.
  O painel vai mostrar esses números como finais. Sugestão: dizer na observação de que data é a tabela.

## B. Classificação e rebaixados
- Tabelas contra a 2ª fonte (**CAY1-013**, `nao-e-erro`):
  - Wikipédia en: 82 de 82 linhas iguais em 2010/11, 2011/12 e 2015/16 a 2020/21 (`revisao/CAY1/wiki_tabelas.py`). As de 2009/10
    e 2014/15 são do meio da temporada;
  - tabelas montadas com os jogos do ogol (`revisao/CAY1/ogol_tabela.py`):
    - 2012/13 8/8, 2014/15 8/8, 2019/20 12/12 e 2020/21 10/10 linhas iguais;
    - 2018/19 13/14: a diferença é o jogo com a derrota dada aos dois.
- D-02, conferida nas 8 edições com fases:
  - 1988: final, disputa do 3º lugar e depois a fase de grupos pelos pontos;
  - 2001/02 a 2006/07: os semifinalistas pela campanha toda, depois o resto;
  - 1989/90: o quadrangular final dá do 1º ao 4º.
  Está certa. A exceção é **CAY1-005** (baixa): em 1989/90 o "Desempate do rebaixamento" (Boca 3-2 Nissan) põe o Boca em 7º e o
  Nissan em 8º, e o pacote está ao contrário.
- Rebaixados (`revisao/CAY1/rebaixados.py` e `continuidade.py`). Conferi as linhas "Relegated", as notas e as repescagens de todas
  as páginas. Dos 33 marcados, 31 estão certos.
  - **CAY1-001** (alta), 1989/90: falta o Soweto United. A nota diz "Soweto (ninth) relegated", e o leitor comum não lê o nome
    separado do "relegated" por "(ninth)";
  - **CAY1-002** (alta), 1990/91: faltam o Hadsphaltic Eagles e o Ramoon's Rangers. A linha "Relegated:" vem sozinha, com os nomes
    nas linhas de baixo. É o defeito comum CUB1-002/LCA1-001;
  - **CAY1-003** (alta), 2013/14: falta o Academy SC. A página diz só "NB: Academy lost the relegation playoff against Cayman
    Brac", sem os jogos, e a de 2014/15 tem "Promoted: Academy";
  - **CAY1-004** (media): em 2008/09 (Roma United) e 2016/17 (Cayman Athletic SC) o rebaixamento foi desfeito depois:
    - 2008/09: "Roma FC enter instead of Latinos FC", na página de 2009/10;
    - 2016/17: "later ... promoted (along with ... relegated Cayman Athletic) as the top level was extended to 14 clubs".
    Os dois deveriam ficar sem a marca. Em 1991/92 (East End), 2000/01 (Sunset) e 2023/24 (Future) a tabela marca a queda e o clube
    joga a liga seguinte, que foi ampliada, sem nota na página: fica a marca, com uma observação.
  - **CAY1-011** (`nao-e-erro`): o 56be6d25 está certo. O Nissan United de 1989/90 tem "relegated but reprieved" e o Future SC de
    2024/25, "relegated but later reprieved". O Roma United de 2024/25 continua rebaixado, como a página.
- Ajustes de pontos: os 21 da ficha. Conferi os de 2010/11 (Tigers -6, jogador irregular, "[-6]" na tabela) e 2016/17 (Roma -3,
  "Roma apparently had 3 points deducted") contra a página: certos. Os de 1997/98 a 1999/00 são os pontos dos pênaltis nos
  empates ("2/0" na tabela), e a varredura não acha conta errada.

## C. Jogos
- Fonte nova: o **ogol**, no cache que a coleta baixou e só usou para os escudos (`data/cache/ogol-cay-1/`,
  `revisao/CAY1/comparar_ogol.py`; saídas `comparar_ogol.txt` e `comparar_ogol_10dias.txt`). **CAY1-012**, `nao-e-erro`:
  - 930 jogos casados, de 2012/13 a 2025/26, com 902 placares iguais;
  - 2017/18: os 8 placares diferentes são erro do ogol, porque a tabela do pacote é igual à da Wikipédia (Soccerway) nos 14
    clubes;
  - 2023/24: 9 jogos que o ogol dá 0-0 nas últimas rodadas, porque não preencheu o placar;
  - sem 3ª fonte: 5 jogos de 2025/26, um de 2013/14 e um de 2015/16;
  - datas: o ogol dá o mesmo dia ou o seguinte (jogo à noite). Em 2018/19 as rodadas 1 a 4 do ogol estão uma semana depois, mas
    a Wikipédia en diz "began on 3 November 2018", como a RSSSF;
  - a página do ogol da 2024/25 mistura jogos de 2023/24 e não serve para completar a 2024/25.
- **CAY1-007** (media), 2011/12: o pacote não tem jogos, mas o ogol tem os 84 (`35022.json`). A soma dá a tabela da RSSSF em
  vitórias, empates, derrotas e pontos nos 8 clubes, e em gols em 5. Pela D-78/D-139, dá para importar.
- Por década:
  - anos 1970 a 2000: não há 2ª fonte dos jogos. O ogol só tem a lista das edições, e a imprensa local bloqueia. A amostra fica
    em zero, e digo isso como resultado;
  - anos 2010: 653 jogos casados com o ogol (2012/13 a 2019/20);
  - anos 2020: 277 (2020/21, 2023/24 e 2025/26).
- W.O. e "bt/lt": os 44 "wo" são vitórias sem placar e têm a observação "vitória do X sem placar conhecido". Os 61 "awd" e os 15
  abandonados têm a observação.

## D. Artilheiros
- **CAY1-008** (media), D-75. O pacote não tem artilheiro, porque os "Topscorers" das páginas não foram lidos. A RSSSF e a
  Wikipédia en (Top goalscorers) dão o mesmo artilheiro, com os mesmos gols, em 11 temporadas:
  - 2000/01 Fogarty, 21;
  - 2001/02 Whittaker, 23;
  - 2003/04 Wilks, 12;
  - 2010/11 D. Wright, 18;
  - 2013/14 Th. Wood, 28;
  - 2018/19 Reeves, 22;
  - 2019/20 Reeves e Finn, 13;
  - 2022/23 Finlayson, 17;
  - 2023/24 J. Ebanks, 18;
  - 2024/25 Reeves, 20;
  - 2025/26 Ch. Brown, 21.
  Em 2002/03 o jogador e os gols batem, mas o clube não.
- Autores de gols: 409, quase todos de 2007/08 a 2009/10. Nenhum incompleto.

## E. Clubes
- Homônimos (**CAY1-014**, `nao-e-erro`; `revisao/CAY1/homonimos.py`):
  - nenhum nome de exibição colide com o banco ou com outro pacote, e os 11 homônimos levam "(Ilhas Cayman)";
  - os nomes sem sufixo que existem em outro país só como grafia não se juntam, porque o carregador casa pelo nome de exibição:
    Tigers FC, George Town SC e Alliance FC.
  - O banco não tem a Copa do Caribe nem copa da CONCACAF, então não há clube das Ilhas Cayman para ligar.
- Identidades que a coleta pediu para olhar: Bodden Town Nissan = Nissan United, PC East End = East End United, Commodity
  Strikers, Cable & Wireless, Barclays, Barclays Eagles e West Bay Eagles à parte, e o CNB depois da fusão de 1997. Não achei fonte
  nova: o Cayman Compass bloqueia, e a Wikipédia e o ogol não cobrem os anos 1970 a 1990. Ficam como estão.
- **CAY1-009** (baixa): 46 de 75 clubes estão sem cidade. A Wikipédia dá George Town para Academy, Roma United, Sunset e 345 FC.
- País novo (CAY) e escudos: pedidos ao agente 1 no recado de 22/12. Não há tela para conferir.

## F. Painel
- Não se aplica: a cay-1 não está no site.

## Perguntas ao Guilherme
- Nenhuma. As correções seguem regras já decididas: rebaixamento desfeito não marca (56be6d25/D-140), D-02, D-75 e D-78/D-139.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesc/caymanchamp.html e caymanAA.html/caymanAAAA.html. As páginas estão em
  `data/coleta/cay-1/rsssf/`.
- Wikipédia:
  - https://en.wikipedia.org/wiki/Cayman_Islands_Premier_League (campeões, clubes e artilheiros);
  - as páginas de temporada en, de 2009–10 a 2020–21 (2012–13 e 2013–14 não existem);
  - https://de.wikipedia.org/wiki/Cayman_Islands_Premier_League ;
  - https://es.wikipedia.org/wiki/CIFA_Premier_League ;
  - https://fr.wikipedia.org/wiki/Championnat_des_%C3%8Eles_Ca%C3%AFmans_de_football .
  O cache está em `data/cache/revisao/CAY1/`.
- ogol (cache da coleta, `data/cache/ogol-cay-1/`): https://www.ogol.com.br/jogo/<data>-<clubes>/<id>.
- Testadas, sem uso:
  - o Cayman Compass (403);
  - o caymanfootball.ky (página de domínio);
  - o caymanfootball.com (site de 2013);
  - o int.soccerway.com, que devolve a página inicial do Soccerway novo.
