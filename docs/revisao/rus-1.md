# Revisão: Campeonato Russo (`rus-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo URS1/RUS1. Achados com prefixo `RUS1` (11: 2 altos, 5 médios, 2 baixos,
2 `nao-e-erro`). Pacote do commit 001dfcbb ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"); a
rus-1 não está no banco local nem no site (https://clubeanalitico.pages.dev/dados/rus-1.js devolve a página inicial).

**Resumo.** Campeão, vice e 3º das 34 edições e os rebaixados batem com a Wikipédia russa, e 2.930 de 2.932 placares de 12
temporadas batem com o transfermarkt (as duas fontes são novas). Os erros estão na ordem de 1993, 2001 e 2006 (a da Wikipédia
en, contra a RSSSF e a ru; em 2006 um clube com 38 pontos à frente de um com 41), nos números de 1992 (todos os jogos com os
pontos da tabela final e um "ajuste" de até -20), em ~314 datas de um dia até 2006 que o transfermarkt resolve, numa data com
ano errado (1999), no artilheiro de 2004 que falta e em duas identidades (Torpedo-ZIL/FC Moscow e o Rotor refundado).

## Pacote (números da ficha)
- 34 edições, 8.516 jogos, 21.311 gols (11.467 com autor), 21.321 cartões, 53 clubes: conferem com os CSVs. Teste de carga:
  "rus-1: 34 edições, 8516 jogos, 53 clubes novos -> OK" (banco de teste no scratchpad, apagado).
- Varredura adaptada ao pacote (`revisao/RUS1/varredura_pacote.py`, saída `revisao/RUS1/varredura.txt`): 1999 com um jogo em
  2000-04-07 (**RUS1-005**); "pontos fora de ordem" em 1992 (entre os grupos, esperado) e em 2006 (**RUS1-001**). Nada mais
  (sem jogo repetido, 2 jogos no mesmo dia, clube contra ele mesmo, posição repetida).

## A. Edições e títulos
- 34 edições (1992 a 2025/26; 2011/12 de 18 meses). Campeão, vice e 3º contra a tabela "Призёры" da Wikipédia ru
  (`revisao/RUS1/podio_ru.py`, saída `podio_ru.txt`): **34/34** (**RUS1-010**, não é erro). 1996 e 2002: o jogo extra pelo título
  fora da classificação, certo.

## B. Classificação
- Tabelas contra a Wikipédia ru (modelo ФТ-команда, módulo Sports table e wikitable; `revisao/RUS1/comparar_tabelas_rus.py` e
  `tabela_1993.py`, saída `comparar_tabelas.txt`): 1993 a 2025/26, 528 de 534 linhas iguais (posição, V, E, D, gols; os pontos
  e as punições do KAMAZ em 1997 e do Akhmat em 2005 também). 1992: a ru é gerada da RSSSF (não é independente), conferido
  contra a RSSSF.
- **RUS1-001** (alta) 2006: 9º Krylia Sovetov (38) e 10º Spartak Nalchik (41); a RSSSF e a ru dão o Nalchik em 9º.
- **RUS1-002** (alta) 1993 (9º KAMAZ, 10º CSKA) e 2001 (11º Rostov, 12º Alania): a RSSSF e a ru, pelo confronto direto, dão
  CSKA e Alania na frente. Nas três temporadas o pacote segue a ordem da Wikipédia en.
- **RUS1-003** (media) 1992: os 20 clubes com os números de todos os jogos (26 ou 30) e os pontos da tabela final, acertados
  por `ajuste_pontos` de -2 a -20 (Spartak 26 j 18-7-1, 24 pts, -19); a tabela publicada é de 14 jogos (grupo do título) e 22
  (rebaixamento): D-74 A.
- 2011/12: a fase regular e os grupos finais (pontos levados) iguais à ru e ao transfermarkt (352 rodadas iguais).
- Rebaixados (`revisao/RUS1/rebaixados_rus.py`, saída `rebaixados.txt`): iguais às marcas da ru em todas as temporadas; as
  marcas a mais da ru são desistência, licença ou dissolução (2009 FC Moscow, 2010 Saturn, 2017/18 Amkar), já tratadas pela D-18;
  as repescagens perdidas (2013/14, 2015/16, 2016/17, 2021/22, 2023/24) estão marcadas; 1992 (16º a 20º) e 1993 (4) certos.

## C. Jogos
- Fonte nova: o calendário do transfermarkt (gesamtspielplan RU1; `revisao/RUS1/comparar_tm.py`, saídas `comparar_tm.txt` e
  `comparar_tm_det.txt`), 12 temporadas: 1992 (180 dos 284 jogos), 1995, 1998, 2003, 2008, 2009, 2010, 2011/12, 2014/15, 2018/19,
  2021/22, 2024/25. **2.932 jogos casados; placar 2.930 iguais; data 2.815 iguais, 112 a um dia, 5 a 2 dias ou mais.**
  - **RUS1-004** (media) os 112 de um dia são quase todos as "datas do ogol a um dia das da RSSSF" que a coleta deixou com o
    ogol (1995 6, 1998 14, 2003 64, 1992 23): o transfermarkt dá a data da RSSSF; é a 3ª fonte para as 314 até 2006.
  - **RUS1-005** (media) 1999 Spartak x Krylia Sovetov em 2000-04-07: é 07/04/1999.
  - **RUS1-009** (baixa) 2010 Lokomotiv x Anzhi (CORRIGE_MANDO 1205831): o transfermarkt fica com o ogol e a ESPN, a matriz da
    ru com a RSSSF (3 x 3); mais 2 datas de 2010 e 1 de 1992.
  - Os outros 5 mandos corrigidos (2009 x2, 2011, 2015, 2018) e as datas remarcadas da RSSSF em 1995, 1998 e 2003 (26) batem
    com o transfermarkt. Datas das temporadas que cruzam o ano (2011/12 a 2024/25): todas iguais.
- W.O. e resultados técnicos (17): conferidos com as notas da RSSSF no relatório; os placares do transfermarkt são os técnicos.

## D. Gols e artilheiros
- Artilheiros contra a infobox das páginas da ru: 31 de 32 com o mesmo número de gols.
  - **RUS1-006** (media) 2004 sem artilheiro: Aleksandr Kerzhakov (Zenit) 18 (RSSSF e ru); o leitor da rustops perde a linha
    porque "Kerzhakov Zenit" tem um só espaço (o mesmo defeito da urs-1, URS1-004).
  - 1992: Kasumov 16 fica (RSSSF e en: "the official top scorer"; a ru põe Matveev 20 na infobox): **RUS1-011**, não é erro.
- Gols com autor nunca acima do placar; nomes sem lixo.

## E. Clubes
- Continuidade com a urs-1 (`revisao/URS1/identidade.py rus-1`): Spartak, CSKA, Dinamo, Lokomotiv e Torpedo de Moscou, Zenit,
  Krylia Sovetov, Rotor, Shinnik, Ural, Fakel, Kuban e Spartak Vladikavkaz (Alania) têm a mesma chave nas duas ligas. O Volga
  de 2011/12 a 2013/14 recebe o Volga soviético de 1964, que é outro clube: **URS1-001** (no relatório da urs-1).
- Nomes de época (`epoca:`) em 13 clubes (Alania, Torpedo-Luzhniki...), como pede a D-03.
- **RUS1-008** (baixa) Torpedo-ZIL e FC Moscow separados pela PE-43; prova nova (a ru tem um artigo só, a en diz "became FC
  Moscow"): pergunta RUS1-D1.
- **RUS1-007** (media) o Rotor de 2020/21 é o "Rotor-Volgograd" criado em 2016, depois da liquidação de 2015, e está na chave do
  Rotor soviético: pergunta RUS1-D2 (a mesma regra da URS1-D1).
- Separados com artigos próprios e sem prova de continuidade (certos): Zhemchuzhina-Sochi x PFC Sochi, Volga x Nizhny
  Novgorod (Pari NN), Kuban x Krasnodar, Torpedo-ZIL x Torpedo Moscow. Nenhum homônimo de outro país.
- Escudos: fora do pacote (virão do ogol); não conferidos.

## F. Painel
- Não se aplica: a rus-1 não está no banco nem no site.

## Perguntas ao Guilherme
1. **RUS1-D1** Torpedo-ZIL (2001-2003) e FC Moscow (2004-2009): juntar, com a prova nova (rec.), ou manter a PE-43?
2. **RUS1-D2** O Rotor de 2020/21 com chave própria (D-29 a, rec.) ou na chave do Rotor de sempre (identidade 1)? Vai com a URS1-D1.

Detalhes, opções e provas: `decisoes_RUS1.md` do grupo (scratchpad da RC6).

## Fontes
- Wikipédia ru (fonte nova): https://ru.wikipedia.org/wiki/Чемпионат_России_по_футболу ("Призёры"), as 34 páginas
  "Чемпионат России по футболу <ano>" e os modelos "Шаблон:Таблица чемпионата России по футболу <ano>/<ano>" (desde 2015/16).
- transfermarkt (fonte nova): https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/<ano> (o
  saison_id é o ano anterior nas temporadas de ano civil: 2002 = 2003; 2010 = 2011/12).
- RSSSF (já da coleta, como 3ª opinião): https://www.rsssf.org/tablesr/rus92.html , rus93, rus01, rus06, rustops.html.
- Scripts e saídas: `revisao/RUS1/` (comparar_tabelas_rus.py, tabela_1993.py, rebaixados_rus.py, podio_ru.py, tm.py (cópia do
  HUN1), comparar_tm.py, varredura_pacote.py) e os comuns em `revisao/URS1/`; cache em `data/cache/revisao/RUS1/`.
