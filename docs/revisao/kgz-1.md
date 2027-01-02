# Revisão: Campeonato Quirguiz (`kgz-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS23. Revisei o pacote do commit **8418f9666** (30/12, "kgz-1: pendências
de fonte (parte 3) e rebaixamento"), lido por `git show`. A kgz-1 não está no banco nem no site.

Achados com prefixo `KGZ1`: 7 no total.
- 1 alto (KGZ1-001) e 6 baixos.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 34 campeões e os 34 vices de 1992 a 2025 batem com a Wikipédia ru;
  - os 191 jogos comparados com o transfermarkt têm o mesmo placar e o mesmo mando.
- **Problemas:**
  - faltam 3 rebaixados em 2003: o Orto-Nur, o Olimpia-85 e o Dinamo Bishkek jogaram o torneio de acesso e descenso e
    não ficaram (KGZ1-001, alto);
  - há 2 notas de rebaixamento por fazer (1992 e 1999);
  - os artilheiros têm uma fonte só.
- **Não sobe pelo 8418f966:** o KGZ1-001 vem antes.

## A. Edições e títulos
- **Campeões, vices e 3º:** comparei com a Wikipédia ru, artigo Чемпионат Киргизии по футболу, tabela dos призёры (1992
  a 2025), saída pelo `revisao/RC6/AS23/podio_ru.py`.
  - **Batem:** 34 de 34 campeões e 34 de 34 vices, com as identidades da ficha. Por exemplo: SKA-Dostuk = Orto-Nur;
    Spartak Tokmak = Ak-Maral; Semetei = Shakhtyor Kyzyl-Kiya; AiK e a Guarda Nacional = RUOR-Guardia; SKA-PVO e
    Shoro-SKA = Alga Bishkek.
  - **3º:** bate em 33 de 34. A diferença é 2025: a ru dá o Dordoy, e o pacote dá o Abdysh-Ata, como a RSSSF (54 pontos
    cada).
- **Títulos e 3º dividido:** não há título dividido. O 3º de 1999 é dividido, com a nota.

## B. Classificação, rebaixados e acessos
- **Rebaixamento, edição a edição:** comparei as 35 edições com as páginas da RSSSF (saída
  `revisao/KGZ1/rebaixamento.txt`).
  - **Batem:** os 19 rebaixados de 8 edições:
    - 1994;
    - 1995, o Ak-Maral pela repescagem da zona norte;
    - 1998, os 9 das zonas;
    - 1999, 2000, 2009 e 2015;
    - 2026.
  - **Sem queda, certo:** as edições com "No relegation" (1997), as desistências e exclusões (1994, 2004 a 2008, 2010 a
    2012, 2018, 2020, 2022) e as repescagens em que "both remain" (2023).
  - **KGZ1-001 (alta):** em 2003, o Orto-Nur, o Olimpia-85 e o Dinamo-Polyot (o Dinamo Bishkek) jogaram o "Zone A
    Promotion/Relegation Tournament". A página diz: "Abdysh Ata Kant and Jayil Baatyr Kara-Balta apparently remained
    at top level, no other teams qualified for the 2004 top level". Os três estão sem a marca e não jogam 2004.
  - **KGZ1-002 (baixa):** em 1992, o Namys-APK e o Ala-Too foram "removed from the league", e falta a nota.
  - **KGZ1-003 (baixa):** em 1999, o Dinamo Jalal-Abad foi "Expelled and Relegated" e jogou 2000. Pela D-269, a marca
    fica, com a nota. A coleta tirou a marca.
- **Ordem (D-263/D-295):** os "pontos fora de ordem" de 1995, 1998 e 2013 são dos grupos finais, que seguem a tabela da
  última fase (D-02). Por exemplo, em 1995 a segunda fase não levava os pontos da primeira. Os eliminados das zonas de
  1998 e 2003 estão por pontos por jogo (D-247). Não achei caso da RC5-597.

## C. Jogos e datas
- **Varredura:** `revisao/KGZ1/varredura.txt`.
  - Clube com 2 jogos no dia: em 2004 e 2007 são os jogos dados aos desistentes, na data da rodada. O de 2013 é o
    KGZ1-005.
  - O 1998 Dinamo Bishkek x Dinamo Alamedin sem placar é o "bt", com nota, e está certo.
- **Comparação com o transfermarkt** (fonte nova): 2020 e 2023, saída `revisao/KGZ1/comparar_tm.txt`.
  - 191 jogos casados; placar igual em 191, mando em 191 e data em 187.
  - As 4 datas diferentes são da 14ª rodada de 2020 (KGZ1-005).
  - O transfermarkt não tem jogos de 2012 nem de 2016: os saison_id 2011 e 2015 voltam vazios.
- **Fechados por falta de prova (D-266):** aceitos. Não há fonte nova para 1995 a 2001, e o transfermarkt não cobre
  esses anos.

## D. Gols e artilheiros
- **KGZ1-004 (baixa):** os 8 artilheiros (2006, 2008, 2022, 2025, 2026) vêm só da soma dos autores da RSSSF, uma fonte
  só.
- **Fonte nova para os anos sem artilheiro:** a Wikipédia en dá o artilheiro de 1992, 2002, 2009 a 2015, 2018, 2020,
  2021 e 2023. O de 1992 (Igor Sergeev) bate com a lista da RSSSF.
- **KGZ1-006 (baixa):** há 4 pares de grafias e 48 casos de "inicial + sobrenome" (`revisao/KGZ1/grafias.txt`).

## E. Clubes
- **Homônimos:** os 72 nomes são únicos no banco e nos pacotes.
- **Identidades:** seguem a ficha (Alga ≠ Alga 2010 e Ala-Too ≠ Ala-Too 2012, pelas decisões de 24/12; FC-96 = Manas =
  KG United).
- **KGZ1-007 (baixa):** o Dordoy era de Naryn até 2010, e falta a cidade de época (D-29 a, item 1).

## F. Painel
A kgz-1 não está no banco nem no site, então não há tela para conferir.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Киргизии_по_футболу
- transfermarkt: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/KG1L/saison_id/2019 (e 2022)
- RSSSF: https://www.rsssf.org/tablesk/ (kyrg92, kyrg99, kyrg00, kyrg03, kyrg04, kyrg2013, kyrg2020)
- Cache em `data/cache/revisao/KGZ1/`. Saídas em `revisao/KGZ1/`. Scripts em `revisao/RC6/AS23/`.
