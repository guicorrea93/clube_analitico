# Revisão: Campeonato Guadalupense (`glp-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo GLP1. Achados com prefixo `GLP1`: 11 no total. Abertos: 1 alto, 2 médios e
4 baixos; 4 são `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão (reconferência de
15/12 e adendos de 16/12)"), que é o último do pacote (`git log --oneline -1 -- data/coleta/glp-1/pacote`). Esse commit mudou 2
observações e os nomes do ogol em clubes.csv; a carga é a de fb33efef.

**A glp-1 não está no banco local nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/glp-1.js devolve a página inicial, e não há `painel/dados/glp-1.js`. Nada desta revisão está
no ar. O teste de carga numa cópia do banco deu `glp-1: 88 edições, 4012 jogos, 58 clubes novos -> OK`, com o aviso de 4 clubes sem
cidade.

**Resumo.** Os títulos estão certos:
- o ogol bate em 69 dos 70 campeões que dá;
- a Wikipédia fr bate em 69 de 72. Nos 3 anos em que ela diverge, o ogol e a Copa dos Campeões CONCACAF dão razão à RSSSF;
- 1945/46 e 1958/59 ficam sem campeão em todas as fontes.

Os jogos de 2017/18 em diante também estão certos: os 517 que o ogol tem são iguais.

Os problemas estão em quatro pontos:
- **um rebaixado a mais:** em 2012/13, o 3º colocado (La Gauloise de Basse-Terre) está marcado. É o "Relegated" da Gauloise de
  Trinité, da 2ª divisão da Martinica, lido na mesma página;
- **1996/97:** a liga conjunta das Antilhas está inteira nas duas ligas, com os 24 jogos entre clubes da Martinica também em
  Guadalupe. É a decisão GLP1-D1;
- **artilheiros:** os de 2002/03 a 2005/06 só a RSSSF tem (D-75);
- **pequenos defeitos de leitura:**
  - notas de várias linhas no jogo de baixo;
  - as datas de intervalo sem a nota da decisão de 23/12;
  - dois nomes do ogol sem clube;
  - textos.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 88 edições;
  - 4.012 jogos;
  - 58 clubes, 52 de Guadalupe e 6 da Martinica;
  - 510 linhas de classificação;
  - 0 gols com autor e 0 cartões;
  - 18 linhas de artilheiro.
- Varredura de tela adaptada ao pacote: `revisao/GLP1/varredura_pacote.py`, cópia do ATG1 com a pontuação 4-2-1. A saída está em
  `revisao/GLP1/varredura.txt`. A varredura não achou:
  - clube contra ele mesmo;
  - jogo repetido na mesma data;
  - data fora dos anos;
  - campeão fora do 1º lugar.
- Os avisos que a varredura deu:
  - 62 "na classificação sem jogar" e 59 "num_clubes x classificação": são as edições só com o campeão, com as posições da página
    ou só com a tabela;
  - 12 "posições com buraco", de 1945/46 a 1979/80: é a posição da página, e a coleta pediu ao painel que mostre assim;
  - 2 "jogou e não está na classificação": 1953/54, só com os jogos do Arsenal, e 1996/97, os 6 da Martinica (**GLP1-003**);
  - 5 "pontos fora de ordem":
    - 2020/21, 2021/22 e 2022/23 seguem a fase alcançada ou a tabela da última fase. Está certo;
    - 2023/24 (2 avisos) segue o número que a página dá a cada clube (`ORDEM_DA_PAGINA`). O SC Baie-Mahault é o 4º com 75 pontos,
      e o Etoile o 5º com 78. O Phare é o 8º com 68, à frente de dois clubes com 66 na linha. Não há 2ª fonte: nem a Wikipédia nem o
      ogol têm 2023/24. Fica como dúvida, sem achado;
  - 22 "mesmo mando repetido na fase" (`revisao/GLP1/mandos.txt`). Desses, 6 são jogos suspensos ou anulados e refeitos. Os outros
    16, de 1999/00 a 2013/14, são o mando da página, sem 2ª fonte, porque o ogol só tem 2017/18 em diante;
  - 2 "clube com 2 jogos no mesmo dia", em 18/03/2011: é a data da página, como a coleta explicou.
- A identidade contra o banco está em `revisao/GLP1/clubes_e_gols.txt`. Nenhum nome colide com o banco (o "AS Dragon" do Taiti, o
  "Red Star" da França e o "Arsenal" da Inglaterra estão separados pelo sufixo). Os únicos nomes que colidem com outro pacote são os
  12 de 1996/97, que são os mesmos da mtq-1.

## A. Edições e títulos
- As 88 edições são os 86 títulos da lista da RSSSF (`guadchamp.html`), com 1945/46 e 1958/59 sem campeão, como no escopo A de
  23/12.
- **GLP1-008** (`nao-e-erro`), campeões contra as outras fontes:
  - Wikipédia fr (Palmarès, de 1951/52 em diante): 69 de 72 iguais. Ela diverge em três anos:
    - 1983/84: CS Moulien, onde a RSSSF dá o JS Capesterre;
    - 1984/85: Siroco, onde a RSSSF dá o CS Moulien;
    - 1993/94: Jeunesse de Trois-Rivières, onde a RSSSF dá o CS Moulien.

    Nos três, a RSSSF tem mais apoio. O ogol dá JS Capesterre, CS Moulien e CS Moulien. Na Copa dos Campeões CONCACAF de 1985
    entraram JS Capesterre e Moulien, sem o Siroco, e na de 1995 entrou o Moulien. O artigo do Moulien na fr conta 1985 e não 1984;
  - ogol (vencedor de cada calendário, `revisao/GLP1/ogol_vencedores.txt`): 69 de 70 iguais. A diferença é 1951/52: o ogol dá o
    Arsenal, e a RSSSF e a fr dão o Red Star;
  - de 1937 a 1950/51, só a RSSSF. A Wikipédia en é uma cópia antiga dela, que ainda tinha 1937, 1939, 1957/58 e 1960/61
    "unknown". A RSSSF de agora tira 1957/58 e 1960/61 da história do Juventus (página guad58).
- **GLP1-009** (`nao-e-erro`): 1945/46 e 1958/59 ficam sem campeão em todas as fontes (RSSSF, Wikipédia fr e en, ogol). Estão sem
  vice, como manda a D-31. O texto de 1945/46 está no **GLP1-007**.
- **Vices:**
  - de 2009/10 a 2018/19, as páginas de temporada da Wikipédia fr dão os mesmos 2ºs colocados;
  - 2017/18, 2018/19 e 2022/23 batem também com o ogol;
  - 1993/94 vem da nota [*3] da lista;
  - os outros anos antigos só a RSSSF tem.
- **1996/97** (**GLP1-003**, decisão GLP1-D1):
  - o campeão é o Etoile, o clube de Guadalupe mais bem colocado na tabela conjunta (3º; nota [*2]). A Wikipédia fr e o ogol
    também dão o Etoile;
  - a classificação tem os 6 de Guadalupe, com o Red Star como vice (4º na tabela conjunta). A lista não dá esse vice;
  - os 107 jogos são iguais, um a um, aos da mtq-1: mesma data, mando, placar e rodada. Os 12 clubes têm o mesmo nome, país,
    cidade e região nas duas ligas;
  - 24 desses jogos são entre dois clubes da Martinica, e o escopo diz que os da Martinica entram "como adversários";
  - a pontuação 4-2-1 está certa: é a única que fecha com os jogos conhecidos e os pontos publicados.

## B. Classificação, rebaixados e pontos
- Tabelas contra a 2ª fonte:
  - **ogol** (`revisao/GLP1/ogol_tabelas.py`): as tabelas calculadas com os jogos do ogol são iguais às do pacote, clube a clube, em
    2017/18 e 2018/19, e nos 8 clubes da Poule haute de 2022/23;
  - **Wikipédia fr** (páginas de temporada de 2009/10 a 2022/23, `revisao/GLP1/wiki_tabelas.txt`): a ordem é a mesma nas
    temporadas de liga única. Os números diferem em poucos clubes, sem erro do pacote:
    - em 2009/10, os gols (o pacote é a RSSSF, que fecha com os jogos);
    - em 2011/12, a Wikipédia tem a tabela de antes do último jogo (o Evolucas com 25 jogos);
    - em 2016/17, o Juventus tem 56 pontos, sem o "-1" da RSSSF;
    - a tabela de 2010/11 da Wikipédia está incompleta.
- **Rebaixados** (`revisao/GLP1/rebaixados.py` e `rebaixados_tabela.py`):
  - **GLP1-001** (alta): em 2012/13, La Gauloise de Basse-Terre, a 3ª colocada, está marcada como rebaixada e joga 2013/14.
    - O "Relegated" é o da Gauloise de Trinité, da Promotion d'Honneur Régionale da Martinica, que está mais abaixo na mesma página
      frant2013.
    - O `rebaixados_do_ano` do código comum lê o resto da página até o título da 2ª divisão e, nas páginas que juntam os quatro
      territórios, passa da seção de Guadalupe.
    - A Wikipédia fr e a en dão só Stade Lamentinois, Evolucas e Phare;
  - de 2009/10 em diante, os outros rebaixados batem com a tabela ou com as notas da página (2019/20, 2020/21 e a repescagem de
    2021/22). Batem também com a Wikipédia fr e a en (**GLP1-011**, `nao-e-erro`);
  - antes de 2009/10, nenhuma tabela tem linha de corte sem a marca (`revisao/GLP1/linha_corte.py`). Os clubes que saem sem marca
    (1987/88, 2000/01) não têm frase nem linha na página. Isso é limite da fonte;
  - 2024/25: o US Cambrefort, "excluded" na página, não aparece em lugar nenhum da edição (**GLP1-006**, baixa).
- **D-02:**
  - 1944/45: a final está certa;
  - 2020/21, 2021/22 (semifinais, 3º lugar e final, com a repescagem do rebaixamento fora da ordem do título) e 2022/23 (Poule haute
    e Poule basse) seguem a fase alcançada.
- **Pontuação 4-2-1:** de 1987/88 em diante está certa. A observação da competição diz 4-2-1 para todas as edições (**GLP1-007**).

## C. Jogos e datas
- **ogol** (`revisao/GLP1/ogol_x_pacote.py`, cache da coleta, que só o usou para os escudos):
  - 517 jogos casados, de 2017/18 a 2022/23;
  - 517 têm o mesmo placar e o mesmo mando;
  - as datas a mais de 10 dias (2017/18 rodada 3, 2018/19 rodadas 1 e 21) são jogos adiados: o ogol põe a data da rodada, e a
    RSSSF a do jogo (`datas_longe.txt`).

  Para casar 50 desses jogos, foi preciso ligar o "USR Sainte-Rose" e o "AS Moulienne" do ogol ao USR e ao AS Le Moule
  (**GLP1-006**).
- Por década:
  - de 1940 a 2010, sem 2ª fonte, além da final de 1944/45, que o ogol tem com a data de 15/06/1945, que falta no pacote;
  - 2010 em diante: os 517 jogos do ogol.
- **Buracos que o ogol cobre:** a coleta tem 2021/22 só com as tabelas dos grupos e 2024/25 e 2025/26 só com a tabela final, mas o
  ogol tem os jogos (180, 182 e 182). É fonte para a coleta completar.
- **GLP1-004** (baixa): notas de várias linhas no jogo de baixo, em 2001/02 (2 jogos) e 2010/11 (2 jogos). É o GUY1-003: a glp-1
  tem leitor próprio, e o conserto de 56be6d25 não chegou nele.
- **GLP1-005** (baixa): as datas de dois dias ou de intervalo (cerca de 58 linhas) ficaram sem data, mas sem a nota "data entre ..."
  da decisão de 23/12.
- Os jogos que a coleta pediu para olhar não têm 2ª fonte:
  - 2005/06: o "Phare 0-3 CSM", deduzido ("inferred; awarded?; reported 1-0");
  - 2006/07: os 2 gols do CSM x Phare.

## D. Artilheiros
- **GLP1-002** (media, D-75): os 18 artilheiros de 2002/03, 2003/04 e 2005/06 só a RSSSF tem. Não achei 2ª fonte: as páginas de
  temporada da Wikipédia fr começam em 2008/09, sem artilheiro.
- Não há autores de gols.

## E. Clubes
- **GLP1-010** (`nao-e-erro`), o Intrépide e os homônimos:
  - o Intrépide de Sainte-Anne (2000/01, "Intrepide Ste A") é "Intrépide (Guadalupe)", e o de Fort-de-France é "Intrépide" na
    mtq-1. São clubes de cidades diferentes, nenhuma fonte os liga, e os nomes não juntam;
  - os outros homônimos têm o sufixo: Racing Club, Red Star, Arsenal, Juventus, Zénith e AS Dragon (Guadalupe). Etoile e La
    Gauloise levam a cidade.
- As identidades presumidas não têm prova contra. O ogol confirma USR = "USR Sainte-Rose" e AS Le Moule = "AS Moulienne"
  (**GLP1-006**).
- Escudos: o banco não tem os de Guadalupe, nem a bandeira GLP, porque a competição ainda não foi carregada.

## F. Painel
- Não se aplica: a glp-1 não está no site.

## Perguntas ao Guilherme
1. **GLP1-D1** 1996/97, a liga conjunta das Antilhas:
   - a) ficam na glp-1 os 107 jogos ou só os 83 com clube de Guadalupe?
   - b) o vice é o Red Star (o 2º de Guadalupe, 4º na tabela conjunta) ou fica vazio?

   Recomendação: a) B, só os 83; b) A, Red Star com a nota (GLP1-003).

Detalhes e provas: `decisoes_GLP1.md` e `achados_GLP1.csv` do grupo, e os scripts em `revisao/GLP1/`.

## Fontes
- RSSSF, base da coleta: https://www.rsssf.org/tablesg/guadchamp.html , guadAA, guadetoile,
  https://www.rsssf.org/tablesm/martinguad97.html e https://www.rsssf.org/tablesf/frantAAAA.html . As páginas estão em
  `data/coleta/glp-1/rsssf/`.
- Wikipédia fr:
  - https://fr.wikipedia.org/wiki/Championnat_de_Guadeloupe_de_football ;
  - as páginas Championnat_de_Guadeloupe_de_football_AAAA-AAAA, de 2008-2009 a 2022-2023 (não existem as de 2023-2024 em diante);
  - https://fr.wikipedia.org/wiki/Club_sportif_moulien .
- Wikipédia en:
  - https://en.wikipedia.org/wiki/Guadeloupe_Division_of_Honor ;
  - https://en.wikipedia.org/wiki/CS_Moulien ;
  - as páginas da Copa dos Campeões CONCACAF de 1984, 1985, 1987, 1988, 1994 e 1995.
- ogol, com o cache da coleta em `data/cache/ogol-glp-1/`: calendários de 1939/40 a 2025/26 e os jogos de 2017/18 em diante.
- O cache da revisão está em `data/cache/revisao/GLP1/`.
- Sem uso: o site da Ligue Guadeloupéenne de Football, que tem classificação dinâmica, e o France-Antilles.
