# Revisão: Campeonato Tajique (`tjk-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS23. Revisei o pacote do commit **c044c2dc9** (30/12, "tjk-1: pendências
de fonte (parte 3) e rebaixamento"), lido por `git show`. A tjk-1 não está no banco nem no site.

Achados com prefixo `TJK1`: 5 no total.
- Nenhum alto nem médio: 4 baixos e 1 `nao-e-erro`.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 33 campeões e os 33 vices de 1992 a 2024 batem com a Wikipédia ru;
  - a tabela de 2016 bate com a ru, 10 de 10;
  - o rebaixamento bate com a página nas 35 edições.
- **Problemas:**
  - 3 rebaixados no campo ficaram sem a marca (D-269, TJK1-001);
  - faltam notas de saída em 1998, 2003 e 2008 (TJK1-002);
  - os irmãos Dzhalilov estão com duas grafias (D-313, TJK1-003).
- **Pode subir pelo c044c2dc.**

## A. Edições e títulos
- **Pódio:** comparei com a Wikipédia ru, artigo Чемпионат Таджикистана по футболу, tabela "Все призёры Высшей лиги"
  (1992 a 2024). O 2025 e o 2026 não estão na ru. A saída é a do `revisao/RC6/AS23/podio_ru.py`.
  - **Campeões:** 33 de 33.
  - **Vices:** 33 de 33. O "Ранджбар (Восе)" de 1997 é o Hulbuk Vose.
  - **3º:** 32 de 33. A diferença é 2023, onde o pacote segue a RSSSF: o Eskhata ganha o confronto direto do Kuktosh
    (TJK1-005, `nao-e-erro`).
- **O campeão de 1995:** é o Pamir, pela decisão de 23/12. A página da temporada marca o Sitora.

## B. Classificação, rebaixados e acessos
- **Rebaixamento, edição a edição:** comparei as 35 edições com as páginas da RSSSF (saída
  `revisao/TJK1/rebaixamento.txt`).
  - **Batem:** os 28 rebaixados de 19 edições, incluindo:
    - o Dinamo de 2006, que fica pela fusão;
    - o Guardia de 2009, pela Wikipédia;
    - 2022, pelo grupo do rebaixamento;
    - 2025, o Hulbuk, que perdeu a repescagem.
  - **Sem queda, certo:** 2000 ("no promotion nor relegation"), 2023 ("eventually no clubs were relegated"), as
    repescagens em que os dois ficam (2024 e 2026) e o "[relegated?]" de 1995, que tem nota.
  - **TJK1-001 (baixa), D-269:** estes três caíram no campo e ficaram, e estão sem a marca:
    - em 1999, o Lokomotiv e o Vakhsh ("Relegated" e jogam 2000);
    - em 2008, o CSKA Pamir, abaixo da linha, que ficou porque outros três saíram.
  - **TJK1-002 (baixa):** faltam notas em saídas que não são queda. São os 8 que "disappeared" na redução de 2003, as
    exclusões de 1998 e as saídas de 2008.
- **Ordem (D-263/D-295):** o único "ponto fora de ordem" é em 2022 (o 5º do grupo do título abaixo do 6º do outro
  grupo), e está certo pela D-02. Não achei caso da RC5-597.

## C. Jogos e datas
- **Varredura:** `revisao/TJK1/varredura.txt`.
  - Os 2 jogos no mesmo dia de 2011 são os do ogol, que a coleta já anotou.
  - O de 2008 (Ravshan em 03/12) inclui um jogo dado.
  - O V+E+D diferente dos jogos do Hulbuk em 1993 tem nota.
- **Sem fonte nova de jogos:**
  - O transfermarkt não tem 2017 nem 2018: o gesamtspielplan volta vazio. De 2019 a 2024, a coleta já usou.
  - A Wikipédia ru das temporadas não tem a matriz de resultados.
  - Por isso a conferência ficou na tabela da ru de 2016 e no pódio.
- **Fechados por falta de prova (D-266):** aceitos. A coleta tentou o transfermarkt de 2011, o Sport-Express, o
  footballfacts e o fft.tj.

## D. Gols e artilheiros
- **Artilheiros de 2020 e de 2022 a 2026:** têm duas fontes. São a soma das súmulas do transfermarkt ou a lista da
  RSSSF, junto com a Wikipédia en.
- **TJK1-003 (baixa), D-313:** os irmãos Dzhalilov estão com duas grafias, conforme a fonte.
  - "Manuchekhr Dzhalilov" vem do transfermarkt (2020, 2021, 2023 e 2024) e "Manuchehr Jalilov" vem da RSSSF (2022 e
    2025).
  - O mesmo acontece com o Alisher.
  - Os dois jogam no Istiqlol em temporadas seguidas, então pela D-313 é juntar. A coleta pediu para a revisão olhar
    este caso.
- **TJK1-004 (baixa), fonte nova:**
  - Em 2016, a ru ("Бомбардиры") e a en dão Manuchekhr Dzhalilov com 22. São duas Wikipédias que batem (D-312).
  - A en tem o artilheiro de quase todos os anos de 1992 a 2021.

## E. Clubes
- **Homônimos:** os 57 nomes são únicos no banco e nos pacotes.
- **Identidades:** as refundações (Istaravshan 2017, Hulbuk 2005) seguem as decisões de 24/12. Barkchi Hisor =
  Energetik = Barki Tojik, pelo artigo do clube. O Saykhun de 1992 é de Khujand, com o CIDADE_EPOCA.

## F. Painel
A tjk-1 não está no banco nem no site, então não há tela para conferir.

## Fontes
- Wikipédia ru:
  - https://ru.wikipedia.org/wiki/Чемпионат_Таджикистана_по_футболу
  - https://ru.wikipedia.org/wiki/Чемпионат_Таджикистана_по_футболу_2016
- RSSSF: https://www.rsssf.org/tablest/ (taji98, taji99, taji00, taji03, taji08, taji2023)
- transfermarkt: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/TAD1/saison_id/2017 (vazio)
- Cache em `data/cache/revisao/TJK1/`. Saídas em `revisao/TJK1/`. Scripts em `revisao/RC6/AS23/`.
