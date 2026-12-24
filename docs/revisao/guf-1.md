# Revisão: Campeonato Franco-Guianense (`guf-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo GUF1. Achados com prefixo `GUF1`: 10 no total, sendo 1 alto, 2 médios e 3 baixos
abertos, e 4 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão (reconferência de
15/12 e adendos de 16/12)"). **A guf-1 não está no banco local nem no site**: `db/futebol.db` (de 16/12) não tem a competição nem o
país GUF, e https://clubeanalitico.pages.dev/dados/guf-1.js devolve a página inicial. Nada desta revisão está no ar. O teste de
carga numa cópia do banco passa: "guf-1: 63 edições, 3113 jogos, 46 clubes novos -> OK", com 0 linhas de tabela não lidas.

**Resumo.** Títulos, vices, rebaixados e jogos estão certos:
- campeões: 63 de 63 iguais à Wikipédia en e 62 de 62 à fr, inclusive 2020/21 e 2021/22 sem título. Para esses dois anos, a fr
  cita as atas da Ligue de Football de la Guyane;
- vices: 30 de 31 iguais à fr. O 31º é um erro de digitação da Wikipédia;
- rebaixados: os 56 marcados conferem com as páginas, inclusive os que a nota desfaz e os da repescagem;
- jogos: das tabelas da Wikipédia fr, 41 de 43 linhas têm os mesmos números, e as outras 2 (campeão e vice de 2022/23) somam a
  final. Dos 599 jogos que o ogol tem, 580 têm o mesmo placar.

Os problemas são poucos:
- **um rebaixado fora da classificação**: o US Macouria de 2001/02, edição só com o campeão (D-134);
- **um clube com o nome errado e talvez partido em dois**: "AS Jahouvey" é o AS Javouhey de Mana, e a Wikipédia fr o trata como o
  mesmo clube que o "AOJ Mana" (pergunta GUF1-D1);
- **a 2024/25 sem jogos**: o ogol tem os 112 jogos das 16 rodadas (pergunta GUF1-D2);
- **pequenos defeitos de texto**: "0 clubes" e "só a tabela final" em edições sem tabela, artilheiros de uma fonte só e cidades
  que faltam.

O 56be6d25 quase não mexeu na guf-1: 3 observações de jogo ficaram inteiras e o clubes.csv ganhou os nomes do ogol.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 63 edições, 38 delas sem jogos;
  - 3.113 jogos, 3.095 com placar;
  - 0 gols com autor e 9 linhas de artilheiro;
  - 46 clubes;
  - 56 rebaixados em 25 edições.
- Regressão contra o pacote anterior (`git show 56be6d25~1`, `revisao/GUF1/regressao_56be6d25.py`): os mesmos 3.113 jogos.
  Mudaram 3 observações de 2009/10 e 2010/11, que agora vêm inteiras, e 3 linhas do clubes.csv, com os nomes do ogol. A
  classificação e as edições não mudaram.
- Varredura de tela adaptada ao pacote (`revisao/GUF1/varredura_pacote.py`, cópia da LCA1 com a pontuação 4-2-1 do
  `edicoes.csv`; saída `varredura.txt`):
  - nenhum ponto fora da conta V/E/D com a pontuação de cada ano;
  - os avisos que restam são esperados:
    - "na classificação sem jogar": 38 edições só com campeão, vice ou tabela;
    - "pontos fora de ordem": 1998/99, pela ordem dos pontos finais entre colchetes, e 2013/14 e 2014/15, com o último lugar
      pelas categorias de base;
    - "mesmo mando repetido": jogos refeitos e a página de 2002/03, que repete o mando nas rodadas 12, 13 e 22;
    - 4 clubes com 2 jogos em 07/05/2000: está assim na página;
  - "num_clubes x classificação" virou o **GUF1-004**.

## A. Edições e títulos
- As 63 edições são os 61 títulos da Ligue de Guyane na lista da RSSSF (`frguychamp.html`) e mais 2020/21 e 2021/22,
  abandonados, como no escopo A de 23/12.
- Campeões e vices (**GUF1-007**, `nao-e-erro`):
  - Wikipédia en ("Previous winners"): 63 de 63 iguais;
  - Wikipédia fr (Palmarès):
    - campeões: 62 de 62. Em 1986/87 ela diz "Classement inconnu", e a en dá o ASL Le Sport Guyanais, como o pacote;
    - 2020/21 e 2021/22 "Titre non décerné". A fr cita o relevé de décisions da Ligue (21/05/2021) e o PV da comissão de
      competições (17/05/2022), em https://guyane-foot.fff.fr;
    - vices: 30 de 31 iguais. Em 1996/97 ela repete "US Sinnamary", erro de digitação. O pacote dá o Geldar, 2º da tabela que a
      página diz estar errada, como decidido em 23/12;
  - os vices de 1985/86 e 1988/89 só a RSSSF tem;
  - D-31: 2020/21 e 2021/22 estão sem vice e sem pódio. Certo.
- O site da Ligue (guyane-foot.fff.fr) não foi baixado: a fr já cita as atas que importam aqui, e os resultados antigos não estão
  lá.
- **GUF1-004** (baixa):
  - `num_clubes` é 0 em todas as edições sem jogos, também em 1985/86, 1990/91 e 2000/01, que têm a tabela com 12 clubes;
  - o formato "sem jogos (só a tabela final)" aparece nas 28 edições que só têm o campeão, onde não há tabela nenhuma.

## B. Classificação e rebaixados
- Tabelas contra a 2ª fonte (**GUF1-009**, `nao-e-erro`; `revisao/GUF1/wiki_fr_tabelas.py`):
  - Wikipédia fr: 2016/17 12/12 e 2018/19 12/12 linhas iguais;
  - 2022/23: os números de 17 dos 19 clubes são iguais, e o campeão e o vice somam a final (Etoile Matoury 3-0 Geldar). A
    posição do pacote segue a D-02 e junta os dois grupos;
  - a fr confirma a pontuação de 4 por vitória, 2 por empate e 1 por derrota.
- Tabelas montadas com os jogos do ogol (`revisao/GUF1/ogol_tabela.py`, saída `ogol_tabelas.txt`): em 2023/24 o campeão, o vice,
  o US Matoury e o Balata batem, e nos casos que olhei a diferença vem dos jogos dados pela liga e das punições, que o ogol não
  mostra. A 2021/22 e a 2022/23 do ogol estão incompletas.
- Os pontos que a coleta pediu para olhar seguem a página:
  - 1996/97: a tabela que a página diz estar errada;
  - 1998/99: a tabela dos jogos conhecidos, com a ordem pelos pontos finais entre colchetes;
  - os quatro jogos com derrota dada aos dois, em 2014/15 e 2022/23, estão com a observação, e a tabela conta as duas derrotas.
- Rebaixados (**GUF1-008**, `nao-e-erro`; `revisao/GUF1/rebaixados.py` e `continuidade.py`). Conferi as linhas "Relegated", as notas
  e as repescagens de todas as páginas. Os 56 batem, inclusive:
  - os desfeitos em nota: 2009/10, o Oyapock no lugar do Olympique ("eventually Oyapock were relegated instead of Olympique"), e
    2015/16, o Iracoubo cai e o Cosma fica;
  - os da repescagem:
    - 2012/13 Black Stars ("Grand Santi promoted, Black Stars relegated");
    - 2013/14 Saint-Georges;
    - 2024/25 Kouroucien;
  - 2005/06: só o Olympique cai, e a ampliação da liga salvou o Iracoubo e o Saint-Georges;
  - os 7 da 2022/23, nos dois grupos.
- **GUF1-001** (alta), 2001/02: falta o US Macouria. A página só tem o campeão e "Relegated: US Macouria / Promoted: EF
  Iracoubo", e o Macouria volta em 2003/04, promovido. Pela D-134 ele entra na lista de baixo com a marca.
- Acessos: a guf-1 é a 1ª divisão, e não há marca de acesso.

## C. Jogos
- Fonte nova: o **ogol**, no cache que a coleta baixou só para os escudos (`data/cache/ogol-guf-1/`,
  `revisao/GUF1/comparar_ogol.py`; saídas `comparar_ogol.txt` e `comparar_ogol_10dias.txt`):
  - 599 jogos casados (2011/12, 2017/18, 2018/19 e 2021/22 a 2023/24), com 580 placares iguais;
  - das 13 diferenças, 6 são jogos dados pela liga, que o ogol mostra com o placar de campo, e 7 são de 2011/12, sem 3ª fonte. A
    tabela da RSSSF fecha com os jogos dela;
  - datas: 97% no mesmo dia de 2021/22 a 2023/24, e 84 de 106 em 2011/12;
  - a página do ogol de 2022/23 traz também jogos do início de 2022, da 2021/22;
  - o ogol usa o mesmo "Oyapock" (equipe 63593) para o AS Oyapock de 2011/12 e o FC Oyapock de 2018/19. Ver a seção E.
- **GUF1-002** (media), 2024/25: o pacote não tem jogos, mas o ogol tem os 112 das 16 rodadas jogadas (`189053.json`). As rodadas 17
  a 26 vêm "ANU". A soma dá a tabela da RSSSF em vitórias, empates e derrotas em 9 dos 14 clubes, e as diferenças são de clubes
  punidos. A 2020/21, abandonada, tem 60 jogos com placar. Pergunta GUF1-D2.
- Por década:
  - anos 1980 a 2000: os 1.468 jogos do pacote (12, 501 e 955) não têm 2ª fonte. O ogol tem só a lista das edições, e as
    páginas da Wikipédia fr que testei (2002-2003, 2005-2006, 2008-2009, 2011-2012 e 2014-2015) não existem;
  - anos 2010: 198 jogos casados com o ogol;
  - anos 2020: 401.

## D. Artilheiros
- **GUF1-005** (baixa), D-75. A Wikipédia en confirma só o 1º de cada ano:
  - 2004/05 Golitin, 20;
  - 2005/06 Diagne, 23;
  - 2006/07 "Anson Hudson", 19. A RSSSF escreve "Udson".
  Os outros 6 da lista (4 de 2004/05 e 2 de 2006/07) têm uma fonte só. Os de 2022/23 a 2024/25 da Wikipédia (Charlot, Soga e
  Haabo) não têm 2ª fonte e ficam fora, certo.
- Autores de gols: nenhum, porque a RSSSF não dá.

## E. Clubes
- Homônimos (**GUF1-010**, `nao-e-erro`; `revisao/GUF1/homonimos.py`):
  - nenhum nome de exibição colide com o banco, com a glp-1, com a mtq-1 ou com outro pacote, e o Racing Club e o Red Star levam
    "(Guiana Francesa)";
  - o "Club Colonial" da Martinica é outro clube. Ele só divide a grafia com o CSC de Cayenne, e o carregador casa pelo nome de
    exibição;
  - o banco não tem a Copa do Caribe nem copa da CONCACAF, então não há clube da Guiana Francesa para ligar.
- **GUF1-003** (media), AS Javouhey:
  - o nome certo é "Javouhey" (a aldeia de Javouhey, em Mana): está assim nas Wikipédias fr e en, no Soccerway e no ogol, que
    escreve "AO Javouhey de Mana";
  - a Wikipédia fr põe os dois títulos do AS Javouhey (1994/95 e 1997/98) no artigo do "Association omnisports Javouhey de
    Mana", que é o AOJ Mana. Pergunta GUF1-D1.
- Identidades que a coleta pediu para olhar:
  - "Mana" de 1990/91 e 1992/93 = AS Javouhey: a D1 resolve. Se for "juntar", deixa de ser presunção;
  - US Saint-Élie = AS Saint-Elie: a página de 2000/01 dá o "AS Saint-Elie" de volta depois da queda do "US Saint Elie". Fica;
  - AS Sinnamary (1985/86) x US Sinnamary: o US é de 1952 (Wikipédia fr), mas nada liga os dois. Ficam separados;
  - AS Oyapock x FC Oyapock: o ogol usa a mesma equipe, e não há outra fonte. Pela regra do Pas Hamedan, ficam separados.
- **GUF1-006** (baixa): 10 de 46 clubes estão sem cidade. A Wikipédia dá 6:
  - Agouado: Apatou;
  - Karib: Cayenne;
  - Ouest: Saint-Laurent-du-Maroni;
  - Loyola: Rémire-Montjoly;
  - Dynamo de Soula: Macouria;
  - Cosma Foot: Saint-Laurent-du-Maroni.
- País novo (GUF, CONCACAF) e escudos: pedidos ao agente 1 no recado de 23/12. Não há tela para conferir.

## F. Painel
- Não se aplica: a guf-1 não está no site.

## Perguntas ao Guilherme
1. **GUF1-D1** O AS Javouhey (ASJ Mana, campeão de 1994/95 e 1997/98) e o AOJ Mana são o mesmo clube? Recomendação: A, juntar
   como "AS Javouhey", porque a Wikipédia fr diz que é o mesmo clube e o ogol usa o mesmo nome. Achado GUF1-003.
2. **GUF1-D2** Importar os 112 jogos da 2024/25 do ogol? Recomendação: A, a 2024/25 sim e a 2020/21 não, com a tabela da RSSSF
   como classificação. Achado GUF1-002.

Detalhes, opções e provas: `decisoes_GUF1.md` no SCRATCH da rodada RC6, e `revisao/GUF1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesf/frguychamp.html e frguyAA.html/frguyAAAA.html. As páginas estão em
  `data/coleta/guf-1/rsssf/`.
- Wikipédia:
  - https://fr.wikipedia.org/wiki/Championnat_de_Guyane_de_football (palmarès com vice);
  - as páginas fr de 2016-2017, 2018-2019, 2019-2020 e 2022-2023 (as outras temporadas não têm página);
  - https://en.wikipedia.org/wiki/French_Guiana_R%C3%A9gional_1 (campeões, clubes e artilheiros);
  - https://fr.wikipedia.org/wiki/AS_Javouhey , https://fr.wikipedia.org/wiki/Union_sportive_de_Sinnamary ,
    https://fr.wikipedia.org/wiki/Club_sportif_et_culturel_de_Cayenne .
  O cache está em `data/cache/revisao/GUF1/`.
- ogol (cache da coleta, `data/cache/ogol-guf-1/`): https://www.ogol.com.br/jogo/<data>-<clubes>/<id>.
