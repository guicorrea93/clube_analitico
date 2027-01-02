# Revisão: Campeonato Indiano (`ind-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS23. Revisei o pacote do commit **c542cfbdd** (30/12, "ind-1: pendências
de fonte (parte 3) e rebaixamento"), lido por `git show`. A ind-1 não está no banco nem no site.

Achados com prefixo `IND1`: 5 no total.
- Nenhum alto: 1 médio (IND1-001) e 4 baixos.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 38 campeões batem com as caixas das temporadas na Wikipédia en;
  - o rebaixamento bate com a página nas 38 edições;
  - os 290 jogos da ISL comparados com o transfermarkt têm o mesmo placar e o mesmo mando.
- **Problemas:**
  - o Vasco de 2008/09 ganhou 9 pontos por um erro de digitação da RSSSF (IND1-001);
  - faltam notas: a do Aizawl de 2015/16 (IND1-002) e as de nome e cidade de época do Odisha e do Hyderabad (IND1-004).
- **Pode subir pelo c542cfbd.**

## A. Edições e títulos
- **Campeões:** comparei os 38 com a caixa ("champions") dos artigos das temporadas da Wikipédia en. Batem todos: NFL,
  I-League, a ISL pelo playoff de 2014 a 2022/23, e a ISL pelo Shield em 2023/24 e 2024/25, pela regra da AIFF que a
  nota da edição cita.
- **O título da ISL 2021/22:** aparece como "Sporting Club Delhi", que é o Hyderabad FC. É o mesmo clube pela D-29 a,
  item 1, mas falta o nome de época (IND1-004).
- **Vices:** são o 2º da liga ou o finalista do playoff, como explica a nota de cada edição. Não achei 2ª fonte nova.
- **Edições não oficiais:** as ISL de 2014, 2015 e 2016 estão como "não", com aviso.

## B. Classificação, rebaixados e acessos
- **Rebaixamento, edição a edição:** comparei as 38 edições com as páginas da RSSSF (saída
  `revisao/IND1/rebaixamento.txt`). Batem os 38 rebaixados de 21 edições, incluindo:
  - 2000/01, 2001/02 e 2009/10, pela Wikipédia;
  - 2004/05, com 4 rebaixados;
  - 2011/12, com o Pailan Arrows isento;
  - 2013/14, com os excluídos por licença sem a marca;
  - 2025/26.
- **Sem rebaixamento, certo:** 1997/98 ("no teams were relegated"), 2019/20 (interrompida) e 2022/23 a 2024/25 (a ISL
  não rebaixa).
- **IND1-002 (baixa):** em 2015/16, o Aizawl foi rebaixado e reintegrado pela AIFF, e o DSK Shivajians era isento. Os
  dois estão sem a marca, o que está certo, mas falta a nota.
- **IND1-001 (média):** o Vasco de 2008/09 tem +9 pontos marcados como "punição". A linha da RSSSF dá 19 pontos para
  2-4-16, quando são 10 (a Wikipédia dá 10). A ordem não muda.
- **Ordem (D-263/D-295):** a varredura não achou eliminados fora de ordem. As segundas fases de 1996/97 e 1998/99 e os
  grupos de 2020/21 e 2021/22 da I-League seguem as tabelas da última fase.

## C. Jogos e datas
- **Varredura:** `revisao/IND1/varredura.txt`.
  - 37 pares com o mando repetido: o item que a coleta fechou por falta de prova.
  - 1 clube com 2 jogos no dia: o Mahindra em 08/01/1998, já com nota.
  - Os "pontos fora de ordem" são os do playoff (campeão e vice em cima).
- **Comparação com o transfermarkt** (fonte nova): ISL 2017/18, 2019/20 e 2022/23, saída `revisao/IND1/comparar_tm.txt`.
  - 290 jogos casados; placar igual em 290, mando em 290 e data em 288.
  - As 2 datas diferem em 1 dia: 201718-ISL-0053 e 202223-0109.
  - O transfermarkt não tem a NFL, e o código IND2 é o da I-League 2.
- **Fechados por falta de prova (D-266):** aceitos (as datas de 1996/97 e o mando de 1996/97 a 2005/06). Não há fonte
  aberta com a NFL jogo a jogo.

## D. Gols e artilheiros
- **IND1-003 (baixa):** os 10 artilheiros têm uma fonte só escrita (7 da RSSSF, 3 da soma).
  - A Wikipédia en (a caixa das temporadas da NFL, com a referência do the-aiff.com) confere os 9 da NFL em nome e
    número, e o de 2007/08 só pelo nome.
  - Ela também dá 1997/98 (Raman Vijayan 10) e 2006/07 (Okolie 18), que faltam no pacote.
- **IND1-005 (baixa):** há 11 pares de grafias no mesmo clube e temporada e 17 casos de um nome dentro do outro
  (`revisao/IND1/grafias.txt`).

## E. Clubes
- **Homônimos:** os 56 nomes são únicos no banco e nos pacotes.
- **Identidades:** estão com prova na ficha.
  - Mohun Bagan = ATK Mohun Bagan, pela decisão de 23/12.
  - ATK é um clube separado.
  - Odisha = Delhi Dynamos, e Sporting Club Delhi = Hyderabad, pela mudança de cidade.
- **IND1-004 (baixa):** faltam o nome e a cidade de época nas linhas das temporadas.

## F. Painel
A ind-1 não está no banco nem no site, então não há tela para conferir.

## Fontes
- RSSSF: https://www.rsssf.org/tablesi/india09.html e https://www.rsssf.org/tablesi/india2016.html.
- Wikipédia en: https://en.wikipedia.org/wiki/2008–09_I-League e os artigos das temporadas da NFL (as cópias estão em
  `data/coleta/ind-1/wikipedia/temporadas/`).
- transfermarkt: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/IND1/saison_id/2019 (e 2017, 2022).
- Cache em `data/cache/revisao/IND1/`. Saídas em `revisao/IND1/`. Scripts em `revisao/RC6/AS23/`.
