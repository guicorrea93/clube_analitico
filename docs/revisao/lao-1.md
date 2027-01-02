# Revisão: Campeonato Laosiano (`lao-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS26 (prefixo `LAO1`). Revisei o pacote **do commit f33b456d** (30/12,
parte 3: pendências de fonte e rebaixamento), lido por `git show`. O disco é igual ao commit. A liga não está no banco
nem no site.

Achados com prefixo `LAO1`: 7 no total.
- Nenhum alto nem médio: 5 baixos abertos e 2 `nao-e-erro`.
- Uma pergunta ao Guilherme (LAO1-D1, regra comum dos readmitidos).

**Resumo.**
- **O que está certo:**
  - os campeões e os vices;
  - o rebaixamento: as 7 marcas batem com a página;
  - os placares: o transfermarkt bate em 884 de 902 jogos (2013 a 2025/26), e as diferenças são de mando, datas e um
    placar.
- **Problemas:**
  - o readmitido de 2012 depende da LAO1-D1;
  - os rebaixados de 2003 e 2005/06 estão só no texto;
  - os resultados "bt"/"lt" ficaram fora dos jogos;
  - 3 mandos "do ogol" que o transfermarkt contradiz.
- **Pode subir pelo f33b456d:** sim.

## A. Edições e títulos
- **Campeões:** os 33 campeões, os 3 co-campeões (1993, 1995 e 1997, D-07) e 2021 sem campeão batem com a lista da
  RSSSF. A lista da Wikipédia en é cópia dela.
  - De 2013 a 2025/26, o 1º e o 2º batem com a tabela que sai dos jogos do transfermarkt (os 884 jogos iguais).
  - https://www.rsssf.org/tablesl/laoschamp.html
- **Vices:** os das tabelas da RSSSF.
  - 1991, 2000, 2001 e 2002 vêm da página ("Runners-Up", a final).
  - 2001: o 3º (Vientiane Municipality) vem da disputa do 3º (D-295).

## B. Classificação e rebaixados
- **Rebaixamento, edição a edição** (LAO1-007, `nao-e-erro`):
  - as 7 marcas batem: 2004 (3, com o perdedor da repescagem), 2005 (2), 2010 e 2013;
  - de 2014 a 2025/26 a página não dá queda;
  - 2006/07 National University "Relegated" jogou 2008 ("possibly not held").
- **LAO1-001 (baixa):** 2012 Eastern Star (10º, "Relegated", "were readmitted") está sem a marca, com a nota (D-18 d).
  - Pela D-269 ficaria marcado, com a nota.
  - Pergunta LAO1-D1.
- **LAO1-002 (baixa):** os rebaixados de 2003 (National Radio, Education Ministry) e de 2005/06 (Vilakone) estão só na
  observação. A classificação dessas edições tem só o campeão, e a lista de rebaixados do painel não os mostra.
- **Ordem:** só pontos corridos; nada a mudar.
- **Varredura:** 75 "mesmo mando repetido", todos nos pares que a coleta nota (2004, 2005) e nos três turnos (2019,
  2022). O resto são as edições só com campeão.

## C. Jogos e datas
- **Transfermarkt** (LAO1; `comparar_tm2.py`; a coleta usou o TM só para a hora e os artilheiros): 902 jogos casados em 12
  temporadas, 884 iguais (LAO1-003, baixa). As diferenças:
  - **placar:** 2022 Master 7 1-1 Ezra (TM 2-2);
  - **mando, em 11 jogos:**
    - 4 no 3º turno de 2019;
    - 2 Hoang Anh Attapeu x Ezra em 2013;
    - os 3 mandos que a coleta tirou do ogol (2013 SHB Vientiane x Hoang Anh Attapeu; 2015 Savan United x Eastern Star
      e FC Chanthabouly x EDL): o TM põe o outro mandante, como a ordem da RSSSF;
  - **datas:** 2017 NUOL x DK (TM 01/07) e três jogos de 17/01/2026 (TM 18/01);
  - **erro do TM:** em 2013 ele chama o Ezra de Eastern Star em um jogo.

  A sugestão é conferir com uma 3ª fonte antes de mudar. Lista completa em `revisao/LAO1/comparar_tm.txt`.
- **LAO1-004 (baixa):** 7 resultados "bt"/"lt" ficaram fora dos jogos: 2001 (as semifinais e a disputa do 3º), 2002 (2)
  e 2006/07 (2). A regra comum é `vit_m`/`vit_v`.
- **Datas** (`datas.py`): nenhuma fora do ano. 2014-0090 em 18/05/2014: o TM confirma.

## D. Autores e artilheiros
- Os 4 artilheiros (2022, 2023, 2024/25, 2025/26) têm a Wikipédia e o transfermarkt.
- Os autores de 2013 em diante pelas fichas do TM seguem como pendência (jogo a jogo), não como "sem prova".

## E. Clubes
- **LAO1-006 (`nao-e-erro`):** os ids do transfermarkt batem com a coleta (Lanexang, Champasak United/Avenir, Savan).
  - O TM dá um id só ao SHB e ao CSC Champa (42842).
  - A separação fica: a prova da coleta é o ZNews de 20/03/2016 e o "founded 2016" do artigo.
- **LAO1-005 (baixa):** BIS Master = Master 7 fica, pela RSSSF ("renamed") e pelo "formerly known as Master" da
  Wikipédia. Mas o TM dá um id novo em 2025/26, e a Wikipédia põe "founded 2025": falta a nota.
- Nenhum nome coincide com clube do banco ou de outro pacote.
- Os "a confirmar" fechados sem prova (Vientiane Municipality x Vientiane FC; Education Team x Education Ministry) ficam
  aceitos: a coleta tentou o TM, o Web Archive e os blogs.

## Perguntas ao Guilherme
- **LAO1-D1:** rebaixado em campo e readmitido: sem a marca (D-18 d, como hoje) ou com a marca e a nota (D-269)?
  - Recomendo a D-269, como regra comum.
  - Casos: lao-1 2012, mac-1 2005 e 2007/08, sri-1 2003.
  - Ver `decisoes_LAO1.md`.

## Arquivos
- Saídas em `revisao/LAO1/`: `comparar_tm.txt`, `varredura.txt`, `datas.txt`, `clubes_banco.txt`.
- Scripts em `revisao/BRU1/`.
- Cache: `data/cache/revisao/LAO1/` (transfermarkt LAO1, 12 temporadas).
