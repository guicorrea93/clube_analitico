# Revisão: Campeonato Nicaraguense (`nca-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo NCA1. Revisei o pacote do commit 81bd364e (23/12, "Coleta CONCACAF: Apertura 2026
da Nicarágua e ogol de São Martinho (pendências da revisão)").

Achados com prefixo `NCA1`: 15 no total.
- Abertos: 10, sendo 2 altos, 4 médios (um deles do banco e painel) e 4 baixos.
- `nao-e-erro`: 5.

**Está no site desde 16/12, publicada antes da revisão.** Pacote, banco e site estão assim:
- **site = banco:** o site e o `painel/dados/nca-1.js` local são o mesmo arquivo (mesmo md5). O banco tem o pacote de 16/12
  (e3514d61): 94 edições, 4.678 jogos e 451 linhas de classificação, sem nenhuma diferença;
- **banco ≠ pacote:** falta a recarga do pacote atual (**NCA1-008**). No ar falta isto:
  - o 2026 Apertura (98 jogos);
  - os 105 jogos de 2004 Apertura, 2005 Clausura, 2005/06 e 2006/07 que agora ficam sem data, com "data entre ...". É a decisão de
    23/12, e no site eles ainda estão com o 1º dia;
  - a ordem nova da D-02 em 2005/06, 2009/10 e 2014/15 (DOM1-002).

**Resumo.** Os títulos e os jogos estão certos. Os erros estão nos rebaixados:
- **títulos:** os 95 campeões batem com a Wikipédia es e a en, e os vices conferidos também (19 de 19 desde 2017 e as 5 finais de
  2005/06 a 2015/16);
- **jogos:** batem os 357 jogos da fase regular que a Wikipédia es tem em matriz, fora 3 (dois desses são erro da própria
  Wikipédia), e 108 das 112 fichas de jogo. Os 4 jogos que faltam são playoffs de acesso, que ficam fora de propósito;
- **Apertura 2026:** está certo (campeão Real Estelí, vice Managua FC, final de 19/12 nos pênaltis por 4-3 e o W.O. Diriangén 3-0
  San Marcos). Tem uma divergência: o San Marcos x Matagalpa de 24/10 é W.O. 0-3 na RSSSF e 0-0 na Liga Primera;
- **rebaixados:** faltam 5. Quatro deles estão no texto das páginas da RSSSF (é o defeito comum do leitor) e um está na La Prensa.
  Os 5 estão no ar.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs:
  - 95 edições, 46 delas sem jogos;
  - 4.776 jogos (4.762 com placar) e 13.970 gols, 3.389 deles com autor;
  - 48 clubes, 461 linhas de classificação e 32 rebaixados.
- Gols: os autores nunca passam do placar e não há nome com lixo (`revisao/NCA1/clubes_e_gols.py`, saída `.txt`).
- Varredura adaptada ao pacote (`revisao/NCA1/varredura_pacote.py`, saída `varredura.txt`). Não achou clube contra ele mesmo, jogo
  repetido na mesma data, clube com 2 jogos no dia, campeão fora do 1º lugar nem posição repetida. Os avisos que deu:
  - "jogou e não está na classificação" (1988 a 1996/97): são as edições que só têm o campeão e o vice. É o esperado, e o site
    mostra esses clubes sem posição;
  - "mesmo mando repetido": são os turnos triplos de 1997/98 a 1999/00, os jogos refeitos (2006/07, 2010/11, 2013/14) e a ordem da
    página. Não há 2ª fonte para esses anos;
  - "pontos fora de ordem": é a fase alcançada (D-02), conferida abaixo;
  - "pódio x final": é a "Final do Apertura", que não é a final da temporada.
- Pacote x banco x site: `revisao/NCA1/pacote_banco_site.py`, saída `.txt`. Os jogos são casados por temporada, data e clubes.

## A. Edições e títulos
- Os 95 títulos são os da lista da RSSSF, `nicachamp.html`, atualizada em 20/12, e a coleta segue a lista. A conferência com outras
  fontes deu isto (**NCA1-011**, `nao-e-erro`):
  - **Wikipédia es** (Liga Primera de Nicaragua: tabela de campeões, quadro Apertura/Clausura e Palmarés): os 95 campeões são
    iguais. Diriangén tem 34 títulos e Real Estelí 23, como no pacote. A es conta o Apertura 2015 do UNAN como título (96 no total),
    mas não conta as outras Aperturas de 2005/06 a 2016/17. É uma inconsistência da própria página;
  - **Wikipédia en** (Liga Primera e List of Liga Primera seasons): os mesmos campeões.
  - **Vices:**
    - de 2017 Apertura a 2026 Apertura, 19 de 19 iguais à es;
    - as finais entre campeões de 2005/06, 2009/10, 2010/11, 2014/15 e 2015/16 são iguais;
    - nas temporadas em que o Real Estelí ganhou os dois torneios (2007/08, 2008/09, 2011/12, 2012/13, 2013/14 e 2016/17), o vice
      sai da lista ou da D-02 (entre os finalistas, pelos pontos), e está certo.
- **Rótulo e ano das edições.** Do Apertura e do Clausura, estão certos:
  - "AAAA Apertura" é o torneio que começa em julho do ano AAAA, e "AAAA Clausura" é o de janeiro a maio do ano AAAA. É como a es
    chama ("Apertura 2026", "Clausura 2026") e como a en chama de 2009 a 2012;
  - 2003/04 e 2004/05 entram com dois títulos cada, como a lista e a es;
  - de 2005/06 a 2016/17 há um título por temporada, como a lista.

  Nas edições de 1951, 1956, 1961, 1965, 1977 e 1980, a es e a en chamam de 1951-52, 1956-57, 1961-62, 1964-65, 1977-78 e 1979-80.
  Os campeões são os mesmos, e fica o rótulo da lista, com uma nota (**NCA1-006**, baixa).
- **Apertura 2026** (**NCA1-012**, `nao-e-erro`), contra a página Torneo Apertura 2026 (Nicaragua) da es, que cita a
  ligaprimera.com e o flashscore:
  - campeão Real Estelí e vice Managua FC;
  - final de 12/12, Real Estelí 1-2 Managua FC;
  - final de 19/12, Managua FC 1-2 Real Estelí, com prorrogação e 3-4 nos pênaltis;
  - semifinais e repescagem com as mesmas datas e placares;
  - W.O. Diriangén 3-0 San Marcos de 17/07, também 3-0 na es (na RSSSF, "originally 1-1");
  - ordem da fase final pela D-02 certa: Real Estelí e Managua, depois os semifinalistas Diriangén (44 pontos) e UNAN (31), depois
    os eliminados na repescagem, Walter Ferretti e Sébaco;
  - **NCA1-004** (média): no San Marcos x Matagalpa de 24/10, a RSSSF dá W.O. 0-3 ("awarded 0-3; originally 0-0"). A es dá 0-0 na
    matriz e na tabela, que é a da Liga Primera de 03/12. A ordem final não muda, e não achei 3ª fonte.

## B. Classificação
- **Tabelas contra a 2ª fonte.** Comparei as tabelas da fase regular da es com a conta dos jogos do pacote
  (`revisao/NCA1/wiki_lote.py`, saída `.txt`). Bateram 59 de 71 linhas:
  - 2022 Clausura, 2023 Clausura, 2025 Apertura e 2026 Clausura estão inteiras iguais;
  - em 2026 Apertura, só San Marcos e Matagalpa diferem (é o NCA1-004);
  - 2023 Apertura (3 clubes) e 2025 Clausura (2 clubes, 1 gol cada) divergem sem causa clara (**NCA1-007**, baixa). Em 2025
    Clausura, os 90 jogos da mesma página batem com o pacote, então é a tabela da wiki que não fecha com os jogos;
  - a página de 2024 Clausura repete as tabelas de outra temporada e não serve.
- **D-02.** Conferi as 12 temporadas de 2005/06 a 2016/17, de 2017 a 2026 com repescagem e quartas, e de 1997/98 a 2005 Clausura
  com mata-mata. O campeão e o vice estão no topo, e os outros seguem pela fase alcançada e pelos pontos.
  - A ordem nova de 2005/06, 2009/10 e 2014/15 (DOM1-002, em 56be6d25) está explicada no recado e certa, mas ainda não está no
    banco (NCA1-008);
  - 2006/07: o Scorpión está em 9º e o Bluefields em 10º. Na página, o Scorpión foi rebaixado à força e sai da tabela, e o
    Bluefields é o 9º que vai à repescagem (**NCA1-003**, média).
- **NCA1-001** (alta): faltam 4 rebaixados que estão no texto da RSSSF:
  - 1998/99: o Matagalpa FC, último da tabela ("bottom team relegated");
  - 2006/07: o Scorpión ("-.Scorpión ... Relegated", "forcibly relegated");
  - 2007/08: o América de Managua, que perdeu a repescagem. A frase "America and / San Marcos relegated" quebra em duas linhas, e só
    o San Marcos foi marcado;
  - 2013/14: o San Marcos FC, que perdeu a repescagem para o Fox Villa. O bloco começa com um "NB:" de 6 linhas, e a leitura da
    repescagem para nele. A La Prensa confirma: o San Marcos voltou "luego de 12 años de ausencia".

  É o defeito comum CUB1-002 e LCA1-001: a regra está escrita no texto, numa linha "-." com números, numa frase em duas linhas ou
  numa repescagem com nota.
- **NCA1-002** (alta): em 2026 Clausura, o Real Madriz, que foi o último, caiu e não está marcado. A página nica2026 não diz nada,
  mas a La Prensa de 26/04/2026 diz "el Real Madriz descendió", a es dá "Descendidos: Real Madriz", e ele não joga o 2026 Apertura.
- Rebaixados que não são erro (**NCA1-015**):
  - 2009/10: a en marca o VCP Chinandega como rebaixado, mas a RSSSF diz que ele não se inscreveu para 2010/11;
  - 1999/00: o rebaixamento do Chinandega foi revogado.
- As outras 25 edições com rebaixados marcados conferem com as linhas "Relegated" das páginas, inclusive as repescagens de 2008/09,
  2012/13, 2015/16 e de 2017 em diante.

## C. Jogos
- Contra a Wikipédia es, nas páginas Torneo Apertura e Clausura (Nicaragua) de 2018 a 2026 (**NCA1-014**, `nao-e-erro`):
  - 2025 Clausura, 2025 Apertura e 2026 Clausura: 270 de 270 jogos iguais à matriz;
  - 2026 Apertura: 87 de 90 iguais. Das 3 diferenças, uma é o NCA1-004. As outras duas são erro da matriz da wiki: a tabela da
    própria wiki fecha com o pacote, e a RSSSF dá o Jalapa 0-1 San Marcos de 26/11;
  - fichas {{Partido}} de 2018 a 2026 (repescagens, semifinais e finais): 108 de 112 iguais. As 4 que faltam são repescagens de
    acesso e rebaixamento (2021 Clausura, Sébaco x Chinandega; 2022 Clausura, Junior x ART Jalapa), que ficam fora da tabela, como
    manda o plano 2.2.
- Por década:
  - anos 2020: 427 jogos com 2ª fonte;
  - anos 2010: 32 jogos de mata-mata (fichas de 2018 e 2019) e as 5 finais entre campeões;
  - anos 2000 e antes: sem 2ª fonte de jogos. A es só tem as finais de 2005/06 e 2009/10, e elas batem.
- As páginas da es de 2010/11 a 2016/17 não têm resultados. O transfermarkt não tem a liga com o código testado (NIC1).
- O W.O. com o placar 3-0 (awd) segue a convenção da CONCACAF, em que a tabela da RSSSF conta os gols. A D-59 é dos estaduais.

## D. Artilheiros
- **NCA1-005** (média), D-75: os 4 artilheiros do pacote vêm da contagem dos gols com autor, com uma fonte só. São Emilio Palacios
  (2008/09), Milton Bustos (2009/10), Herbert Cabrera (2010/11) e Juan Barrera (2013/14), e aparecem no site como artilheiros
  oficiais.
  - As páginas desses anos não têm lista de artilheiros;
  - a es tem os goleadores só de 2017 em diante, sem 2ª fonte;
  - em 2006/07 a nica07 dá "Topscorer: 32 Elmer Mejía", também sem 2ª fonte.

## E. Clubes
- Nenhum dos 48 nomes colide com clube de outro país, no banco ou em outro pacote. No banco eles só existem na nca-1, porque ainda
  não há competição internacional da CONCACAF carregada.
- **San Marcos** (**NCA1-013**, `nao-e-erro`): o clube que subiu em 2026 é o San Marcos FC de 1995/96 a 2013/14. A La Prensa de
  16/06/2026 diz "regresó a la Liga Primera luego de 12 años de ausencia" e "un equipo con historia en la Primera División", e a es
  tem a página "FC San Marcos", fundado em 1982.
- Outras identidades:
  - MINT = Walter Ferretti: é a nota da nica07;
  - Export Sébaco = Club Sport Sébaco: a es chama de "H&H Export Sébaco";
  - Indígenas de Matagalpa = Matagalpa FC: é a tabela da nica2027.

  As três batem.
- O Club de Sébaco de 2001/02, que a coleta pediu para olhar, não está no pacote (é da 2ª divisão). O Deportivo Sébaco (2014-2018)
  e o Club Sport Sébaco (2018 em diante) estão separados, como a nicafound.
- **NCA1-009** (baixa): no `clubes.csv`, a coluna `nomes_fonte` diz "wikipedia:" para 13 clubes que vêm da lista da RSSSF.

## F. Site
- Tela do site: `SCRATCH/RC6/NCA1/tela_2007-08.png`, rota `#campeonato/participantes`. A coluna "No ano seguinte" mostra "↓ caiu"
  pela marca de rebaixado, e é por isso que os NCA1-001 e NCA1-002 estão no ar.
- **NCA1-008** (média, banco-painel): falta a recarga do pacote de 23/12.
- **NCA1-010** (baixa, banco-painel): em 1997/98 o site mostra gols 0 e 0, onde o pacote não tem número.

## Perguntas ao Guilherme
Nenhuma. As divergências abertas precisam de uma 3ª fonte e não de uma escolha:
- o San Marcos x Matagalpa (NCA1-004);
- as tabelas de 2023 Apertura e 2025 Clausura (NCA1-007).

## Fontes
- **RSSSF** (base da coleta, em `data/coleta/nca-1/rsssf/`): https://www.rsssf.org/tablesn/nicachamp.html e as páginas nica99,
  nica00, nica07, nica08, nica2010, nica2014, nica2026 e nica2027.
- **Wikipédia es:**
  - https://es.wikipedia.org/wiki/Liga_Primera_de_Nicaragua;
  - as páginas Torneo_Apertura_AAAA_(Nicaragua) e Torneo_Clausura_AAAA_(Nicaragua), de 2018 a 2026;
  - https://es.wikipedia.org/wiki/FC_San_Marcos.
- **Wikipédia en:** https://en.wikipedia.org/wiki/Liga_Primera e https://en.wikipedia.org/wiki/List_of_Liga_Primera_seasons.
- **La Prensa:**
  - https://www.laprensani.com/2026/06/16/deportes/3716956-san-marcos-fc-acusacion-lavado;
  - https://www.laprensani.com/2026/04/26/deportes/3683390-conoce-al-campeon-goleador-y-los-cuatro-equipos-que-lucharan-por-dos-cupos-a-semifinal.
- **Site:** https://clubeanalitico.pages.dev/dados/nca-1.js.
- O cache está em `data/cache/revisao/NCA1/`, e os scripts em `revisao/NCA1/`: pacote_banco_site, varredura_pacote, clubes_e_gols,
  rebaixados, wiki_matriz, wiki_lote e gera_csv.
