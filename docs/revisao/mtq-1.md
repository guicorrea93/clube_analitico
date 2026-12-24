# Revisão: Campeonato Martinicano (`mtq-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo MTQ1. Achados com prefixo `MTQ1`: 14 no total. Abertos: 3 altos, 5 médios e
2 baixos; 4 são `nao-e-erro`. Revisei o pacote do commit fb33efef (23/12, "Coleta CONCACAF: os 6 territórios fora do ranking
(guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)"), que é o último do pacote (`git log --oneline -1 -- data/coleta/mtq-1/pacote`).

**A mtq-1 não está no banco local nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/mtq-1.js devolve a página inicial, e não há `painel/dados/mtq-1.js`. Nada desta revisão está
no ar. O teste de carga numa cópia do banco deu `mtq-1: 108 edições, 4454 jogos, 65 clubes novos -> OK`, com o aviso de 8 clubes
sem cidade.

**Resumo.** Os títulos estão certos:
- os 104 campeões que a Wikipédia fr também dá são iguais;
- 1934 fica sem título nas quatro fontes;
- os 60 vencedores do ogol de 1919 a 1981 batem.

Os jogos de 2011/12 em diante também estão certos: 1.095 de 1.106 têm o mesmo placar no ogol.

Os problemas estão em quatro pontos:
- **rebaixados:**
  - faltam 62, de 1951/52 a 1978/79. São os clubes abaixo da linha de corte das tabelas;
  - sobram 2 em 2012/13, que a própria página diz que não caíram;
- **o vice de 1947** é um clube que não jogou o play-off do título;
- **dois campeões que a RSSSF não sabe** (1983 e 1986/87) a Wikipédia fr sabe. É a decisão MTQ1-D1;
- **pequenos defeitos:**
  - mandos que o ogol corrige;
  - grupos fundidos numa fase só nos anos 1940;
  - as datas de intervalo sem a nota da decisão de 23/12;
  - um artilheiro de fonte única.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 108 edições, 42 delas sem jogos;
  - 4.454 jogos, 4.433 com placar;
  - 65 clubes, 59 da Martinica e 6 de Guadalupe;
  - 894 linhas de classificação;
  - 0 gols com autor e 0 cartões;
  - 6 linhas de artilheiro.
- Varredura de tela adaptada ao pacote: `revisao/MTQ1/varredura_pacote.py`, cópia do ATG1 com a pontuação 3-2-1 e 4-2-1. A saída
  está em `revisao/MTQ1/varredura.txt`. A varredura não achou:
  - clube contra ele mesmo;
  - jogo repetido na mesma data;
  - data fora dos anos da edição;
  - campeão fora do 1º lugar;
  - posição repetida.
- Os avisos que a varredura deu:
  - 52 "na classificação sem jogar" e 27 "num_clubes x classificação": são as edições só com o campeão ou só com a tabela;
  - 8 "jogou e não está na classificação", em 1943, de 1946 a 1949/50, em 1954/55 e em 1957/58. São os resultados conhecidos sem a
    tabela do grupo, como a coleta escreveu. Em 1947 o caso esconde um vice errado (**MTQ1-003**);
  - 8 "pontos fora de ordem", em 1970/71, 1999/00, 2020/21, 2021/22 e 2022/23: é a fase alcançada (D-02), a tabela da última fase
    (D-74) ou a ordem da France Football em 1999/00. Está certo;
  - 2 "V+E+D diferente de jogos", em 1991/92 e 1992/93: são linhas da página que não fecham (**MTQ1-010**);
  - 24 "mesmo mando repetido na fase" (**MTQ1-005**, `revisao/MTQ1/mandos.txt`). Dois são as finais de 1939 e 1942, e 7 são jogos
    anulados e refeitos, que estão certos. Os outros 15 são o mando da página;
  - 1 "clube com 2 jogos no mesmo dia": o Club Franciscain em 25/04/2004, que é a data da própria página.
- A identidade contra o banco está em `revisao/MTQ1/clubes_e_gols.txt`. Nenhum nome colide com o banco. Os únicos nomes que colidem
  com outro pacote são os 12 clubes de 1996/97, que são os mesmos da glp-1. Os clubes da Martinica não estão em nenhuma competição
  do banco, nem nas da CONCACAF.

## A. Edições e títulos
- As 108 edições são as 108 linhas da lista da RSSSF (`martinchamp.html`), como no escopo A de 23/12.
- Campeões contra a 2ª fonte (**MTQ1-011**, `nao-e-erro`):
  - Wikipédia fr (Palmarès e Bilan par club): os 104 campeões que as duas fontes dão são iguais, e a contagem por clube também
    (Franciscain 20, Colonial 19, Golden Star 16...);
  - ogol (`revisao/MTQ1/ogol_vencedores.py`, com os calendários que a coleta baixou): de 1919 a 1981, os 60 vencedores batem. Depois
    o ogol segue a fr;
  - Wikipédia en: é cópia da RSSSF.
- **MTQ1-004** (media), decisão MTQ1-D1. A RSSSF não sabe o campeão de 1983 e de 1986/87 ("not known"). A Wikipédia fr dá o RC
  Rivière-Pilote em 1983 e o Excelsior em 1987, e os artigos do RC Rivière-Pilote (fr e en) contam 5 títulos, com 1982 e 1983. A
  recomendação é manter "desconhecido" com a nota: as fontes de B são da mesma linhagem, e a mesma Wikipédia fr erra três campeões de
  Guadalupe.
- **1934** (**MTQ1-012**, `nao-e-erro`). A RSSSF diz "annulled", com o Intrépide na frente. A Wikipédia fr diz "Pas de
  championnat", a en "not held", e o ogol não tem vencedor. Nenhuma das quatro dá título. O pacote está certo: sem campeão e sem
  vice (D-31).
- **Vices.** Os de 2000/01 a 2024/25 conferem com as páginas de temporada da Wikipédia fr: 22 de 22 nas temporadas de liga única
  (`revisao/MTQ1/wiki_tabelas.txt`). Os de 1919 a 1999/00 só a RSSSF tem.
- **MTQ1-003** (alta): o vice de 1947 está errado.
  - O pacote dá o Good Luck, que é o 2º do Groupe Centre.
  - Mas o título saiu do "Championship play-off" entre Aigle Sportif, Assaut e Club Franciscain, e a página não dá os resultados.
  - Pela D-02, o vice é desconhecido, com Assaut e Club Franciscain logo abaixo do campeão.
  - Em 1946, 1948, 1949, 1949/50 e 1950/51, o vice é o 2º do play-off, como deve.

## B. Classificação, rebaixados e pontos
- Tabelas contra a 2ª fonte:
  - **ogol** (`revisao/MTQ1/ogol_tabelas.py`). As tabelas calculadas com os jogos do ogol são iguais às do pacote em 2012/13 e
    2013/14, com 1 ou 2 gols de diferença em três clubes. Em 2011/12 e de 2023/24 a 2025/26, têm o mesmo campeão, vice e
    rebaixados;
  - **Wikipédia fr**, 24 páginas de temporada de 2000/01 a 2024/25 (366 linhas). As tabelas copiam a RSSSF. As poucas diferenças
    são erros da própria Wikipédia, como em 2018/19, onde ela troca as linhas do RC Rivière-Pilote e do Essor.
- **Rebaixados** (`revisao/MTQ1/rebaixados.py`, `rebaixados_tabela.py` e `linha_corte.py`):
  - **MTQ1-001** (alta): faltam 62 rebaixados em 23 temporadas, de 1951/52 a 1978/79 (lista em
    `revisao/MTQ1/linha_corte_faltam.txt`).
    - As tabelas da RSSSF têm a linha "-----" de corte, e nenhum dos clubes abaixo dela joga a temporada seguinte. O número bate com
      os promovidos da página.
    - Antes de 2000/01 o pacote não tem nenhum rebaixado: a marca só sai da palavra "Relegated".
    - Ficam de fora 1954/55, em que os três clubes abaixo da linha jogam a temporada seguinte, e 1979/80, porque 1980/81 só tem o
      campeão.
    - É o mesmo caso do ATG1-001 e do BOT1-001;
  - **MTQ1-002** (alta): sobram 2 rebaixados em 2012/13. CS Bélimois e US Marinoise estão marcados, mas a página diz, numa 2ª versão
    da tabela, que "Bélimois and Marinoise were not relegated". A liga ficou com 14 clubes, e os dois jogam 2013/14. A Wikipédia fr
    confirma. O `_REL_NEGADO` do código comum não pega "not relegated";
  - de 2000/01 em diante, os outros rebaixados batem com o "Tableau d'honneur" da Wikipédia fr. Os de 2021/22, que vêm das notas
    da repescagem, também batem (**MTQ1-013**, `nao-e-erro`).
- **D-02 e fases:**
  - a D-02 está certa em 1942 e 1943 (final), em 1970/71 (play-off com pontuação 2-1-0), de 1976/77 a 1979/80 (final e desempate) e
    em 2021/22 (mata-mata). O único erro é o de 1947;
  - em 2020/21 e 2022/23, a ordem segue a tabela da última fase (D-74);
  - **MTQ1-008** (media): de 1946 a 1949/50, os grupos Nord, Sud e Centre estão fundidos numa "Primeira fase" do tipo liga, sem o
    grupo. Em 1947, a fase é "Fase única" e não tem o play-off.
- **Pontuação:**
  - 1996/97 é 4-2-1. É a única pontuação que fecha com os jogos conhecidos e os pontos publicados: o Club Franciscain tem 72 pontos
    em 22 jogos;
  - **MTQ1-010** (baixa): o pacote põe 3-2-1 nas edições sem tabela, de 1919 a 1945 e de 1980/81 a 1998/99. A glp-1 deixa vazio;
  - **MTQ1-010** (baixa): o "+2 punição/bônus" do RC Arlésien de 1991/92 é a linha da página, que soma 24 jogos em 26. O mesmo
    achado cobre os textos de 1919 (3 clubes na página, 1 no pacote) e de 1986/87.

## C. Jogos e datas
- **ogol** (`revisao/MTQ1/ogol_x_pacote.py`, cache da coleta, que só o usou para os escudos):
  - 1.106 jogos casados, em 2011/12 a 2014/15, 2017/18 e de 2021/22 a 2023/24;
  - 1.095 têm o mesmo placar;
  - as datas são iguais ou com 1 dia de diferença (o ogol grava o dia seguinte). As de mais de 10 dias são jogos adiados
    (`datas_longe.txt`).
- **MTQ1-006** (media): 8 placares diferentes, além de 3 W.O. que o ogol mostra com o placar de campo:
  - em 2011/12, 4 jogos do Essor;
  - 2012/13, 2013/14, 2014/15 e 2023/24, um jogo em cada.

  A RSSSF fecha com a própria tabela. A recomendação é manter e anotar o placar do ogol.
- **MTQ1-005** (media): o ogol desfaz 3 mandos repetidos (2011/12, 2012/13 e 2013/14) e inverte 2 pares. Os outros 12 casos de
  mando repetido (de 1948 a 2010/11) não têm 2ª fonte. Em 1948, o "Club Colonial 2-1 Aigle Sportif" aparece duas vezes.
- Por década:
  - de 1920 a 2000, sem 2ª fonte. O ogol não tem jogos antes de 2011, e as páginas de temporada da Wikipédia não trazem os
    resultados;
  - 2010 em diante: os 1.106 jogos do ogol.
- **Buracos que o ogol cobre:** a coleta tem 2021/22 e 2024/25 só com as tabelas e 2025/26 só com a tabela final, mas o ogol tem
  os jogos (185, 182 e 177). É fonte para a coleta completar.
- **MTQ1-009** (baixa): as datas de dois dias ou de intervalo (cerca de 116 linhas) ficaram sem data, mas sem a nota "data entre ..."
  da decisão de 23/12. A mtq-1 tem leitor próprio e não foi refeita depois de 56be6d25.
- 1996/97: os 107 jogos são iguais, um a um, aos da glp-1.
  - Na mtq-1 a liga conjunta é o título da lista, com o Club Franciscain campeão e os 12 clubes na tabela. Os 23 jogos entre dois
    clubes de Guadalupe ficam, porque são jogos da mesma competição.
  - O que muda na glp-1 é decidido na GLP1-D1.

## D. Artilheiros
- **MTQ1-007** (media, D-75): 4 dos 5 anos com artilheiro batem com a Wikipédia fr: 2005/06, 2007/08, 2008/09 e 2021/22. O de
  1991/92 (Eric Jean Luis, 16 gols) só a RSSSF tem.
- Não há autores de gols.

## E. Clubes
- **MTQ1-014** (`nao-e-erro`), identidades e homônimos:
  - o Intrépide de Fort-de-France fica sem sufixo, e o de Guadalupe é "Intrépide (Guadalupe)", de Sainte-Anne. Não juntam;
  - o RC Rivière-Pilote foi fundado em 1961 (Wikipédia fr e en). Então o Racing Club de Fort-de-France, de 1949 a 1952/53, é outro
    clube;
  - os 6 clubes de Guadalupe têm o nome, o país, a cidade e a região da glp-1.
- As identidades que a coleta pediu para olhar (os dois Essor, os dois Trénelle, Rapid Club = RC Lorrain) não têm prova a favor
  nem contra fora da RSSSF.
- Escudos: o banco não tem os da Martinica, nem a bandeira MTQ, porque a competição ainda não foi carregada. O "Entente Lucéenne" do
  ogol é da repescagem de 2021/22, que fica fora do pacote.

## F. Painel
- Não se aplica: a mtq-1 não está no site.

## Perguntas ao Guilherme
1. **MTQ1-D1** 1983 e 1986/87: manter "campeão desconhecido" (RSSSF) ou dar os títulos ao RC Rivière-Pilote e ao Excelsior
   (Wikipédia fr)? Recomendação: A, manter com a nota (MTQ1-004).

Detalhes e provas: `decisoes_MTQ1.md` e `achados_MTQ1.csv` do grupo, e os scripts em `revisao/MTQ1/`.

## Fontes
- RSSSF, base da coleta: https://www.rsssf.org/tablesm/martinchamp.html , martinpre61, martinAA, martinguad97 e as
  https://www.rsssf.org/tablesf/frantAAAA.html . As páginas estão em `data/coleta/mtq-1/rsssf/`.
- Wikipédia fr:
  - https://fr.wikipedia.org/wiki/Championnat_de_Martinique_de_football ;
  - as páginas Championnat_de_la_Martinique_de_football_AAAA-AAAA, de 2000-2001 a 2024-2025 (não existem 2023-2024 nem 2025-2026);
  - https://fr.wikipedia.org/wiki/Racing_Club_de_Rivi%C3%A8re-Pilote .
- Wikipédia en:
  - https://en.wikipedia.org/wiki/Martinique_Championnat_National ;
  - https://en.wikipedia.org/wiki/RC_Rivi%C3%A8re-Pilote ;
  - as páginas da Copa dos Campeões CONCACAF de 1983 a 1989, 1994 e 1995.
- ogol, com o cache da coleta em `data/cache/ogol-mtq-1/`: calendários de 1919/20 a 2025/26 e os jogos de 2011 em diante.
- O cache da revisão está em `data/cache/revisao/MTQ1/`.
- Sem uso:
  - o site da Ligue de Football de la Martinique, que tem classificação dinâmica e não foi testado;
  - o France-Antilles, que não tem arquivo aberto.
