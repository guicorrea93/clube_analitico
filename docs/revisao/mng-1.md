# Revisão: Campeonato Mongol (`mng-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS25, prefixo MNG1. Revisei o pacote **do commit e67674a0** (30/12, parte 3 das
pendências de fonte), lido por `git show` e não do disco. O disco é igual ao commit. A liga não está no banco nem no site.

Achados com prefixo `MNG1`: 6 no total.
- 1 alto, 1 médio e 1 baixo abertos; 3 `nao-e-erro`.
- Pergunta ao Guilherme: nenhuma.

**Resumo.**
- **Certo:** os 57 campeões e os 35 vices. Os 15 rebaixados marcados batem com a página, edição a edição. Placares: os 384
  jogos comparados com o Soccerway têm os mesmos placares (diferem 2 datas, a um dia, e 3 mandos). Os clubes estão certos e
  não há homônimos nos outros pacotes.
- **Errado:**
  - falta o rebaixado de 2015 (o Soyombiin Barsuud);
  - 3 mandos de 2024/25 estão contra o ogol e o Soccerway;
  - o UB United tem dois jogos no mesmo dia em 2007, sem nota.
- **Pode subir pelo e67674a0?** Sim, depois do MNG1-001 (uma linha no `REBAIXADOS`). O resto não muda pódio nem tabela.

## A. Edições e títulos
- **Campeões (57 e 2006 sem campeão):**
  - batem com a lista da Wikipédia en (Mongolian Premier League), que copia a RSSSF;
  - de 1996 em diante, batem também com a lista da Wikipédia de (National Premier League (Mongolei), "Fußballmeister der
    Mongolei"), que dá 2006 ao Khasiin Khulguud "(inoffiziell)", como a decisão de 23/12.
- **Vices (35):** batem com a lista da Wikipédia en, inclusive o "Soyol-2nd team" de 1955, que fica na observação, e o
  "Strength" de 1987 (o Khuch).
- **Terceiros:** batem onde a lista da Wikipédia os dá (2003 a 2025/26).
- **MNG1-004 (`nao-e-erro`):** a Wikipédia en dá campeões de 1986 (Nairamdal) e de 1991 a 1993 (Sor, Idsskh, Udriin-Od), sem
  fonte. A RSSSF diz "not known (Bairamdal?)". O escopo A de 23/12 fica; cabe uma frase na observação da competição.

## B. Classificação, rebaixados e ordem
**Rebaixados, edição a edição, contra a página.** As páginas da RSSSF guardadas pela coleta foram passadas para texto por
`revisao/MNG1/tabelas_rsssf.py`, que também lista as marcas. Conferi:
- certos: 2016, 2017, 2018, 2019, 2020 (o Mazaalaynuud ficou: "apparently not played"), 2021 (Khoromkhon na repescagem e
  Mazaalaynuud), 2022/23 (BCH Lions na repescagem), 2023/24, 2024/25 e 2025/26;
- certo também sem marca: 2021/22, porque "BCH Lions reprieved ... due to withdrawal or exclusion Athletic 220" e o Khovd
  ficou na repescagem ("both remain at former level");
- 2007 a 2014 não têm marca nem prova de queda (a liga mudava de tamanho por convite).
- **MNG1-001 (alta):** 2015, o Soyombiin Barsuud (9º e último) caiu. A tabela da 2ª divisão de 2016 da RSSSF o marca
  "[R]", e a liga de 2016 tem 10 clubes sem ele (os 8 de cima e os dois promovidos da 1st League de 2015).

**Tabelas.** A conferência da coleta fecha as 23 edições que têm tabela. As amostras do Soccerway (bloco C) batem jogo a jogo.

**Ordem (D-263, D-268, D-295; RC5-597).** **MNG1-005 (`nao-e-erro`):** nenhuma temporada tem isento. Com a regra certa (sem
isento, a campanha toda), nenhuma posição muda. Exemplo: 2010, Erchim 5º (3 pontos na fase e 14 na campanha) e Khoromkhon 6º
(0 e 7). Em 2009, o 5º e o 6º saem da disputa do 5º lugar; em 2011, 2013 e 2014 os eliminados só jogaram a 1ª fase.

## C. Jogos
- **Varredura:** `revisao/MNG1/varredura_pacote.py` (cópia do QAT1), saída `varredura.txt`. Os "mesmo mando repetido" (167)
  são os três turnos de 2022/23 a 2024/25 e os pares sem mando de 1997, 2003 e 2008 (esperado). Os "na classificação sem jogar"
  são as edições sem jogos.
  - **MNG1-003 (baixa):** 2007, o UB United joga duas vezes em 28/07 e em 24/08. É o que a página dá, e falta a nota.
- **Soccerway** (fonte nova, `revisao/MNG1/comparar_soccerway.py`; a página "results" tem os últimos ~100 jogos da temporada):
  - 2015: 72 de 72 iguais;
  - 2019: 104 de 106 iguais (2 datas a um dia);
  - 2023/24: 103 de 103 iguais, mais os 2 jogos da repescagem, que ficam fora pelo plano 2.2;
  - 2024/25: 103 de 103 iguais no placar, com 3 mandos diferentes (MNG1-002); o resumo das amostras está no MNG1-006.
  - O Khangarid 11-0 Bavarians do ogol (21/06/2024) é erro do ogol: o Soccerway e a RSSSF dão 3-0.
- **MNG1-002 (média):** 2024/25, rodada 10. O ogol e o Soccerway dão o outro mando em 202425-0047, 0048 e 0049.
  `revisao/MNG1/mando_ogol.py` compara os 1.299 jogos do ogol da coleta: 1.194 iguais, 24 mandos e 5 placares diferentes.
  Fora os 3 de 2024/25, só o ogol diverge (6 jogos de 2012, 10 de 2013 e outros). A lista está em `revisao/MNG1/mando_ogol.txt`,
  como pista.
- **Datas (D-228, D-246):** 2010 (1 jogo, intervalo) e 2003 ("?") estão com a nota.

## D. Gols e artilheiros
- Só 2003 tem artilheiro (Bajarzorig, 24): a soma cobre 184 de 184 gols e a Wikipédia confere (D-75). Está certo.

## E. Clubes
- `revisao/MNG1/clubes_banco.py`: nenhum clube da Mongólia no banco e nenhum nome igual de outro país.
- `revisao/MNG1/homonimos_pacotes.py`: nenhum homônimo nos pacotes das outras coletas.
- Os "a confirmar" (Darkhan, Zamchin, Udriin Od, ITR Bank, ITI Bank-Bars) foram fechados pela D-266. Aceito: as fontes
  novas que achei (Soccerway, Wikipédia de) não cobrem os anos deles.

## F. Painel
- Não se aplica: a liga não está no banco nem no site.

## Fechados por falta de prova (D-266)
- Aceitos: as tabelas de 1955 a 2005, as datas de 1997, 2003 e 2006, e o -3/+3 de 2008. O Soccerway só tem jogos de 2015
  em diante.

## Arquivos
- Scripts em `revisao/MNG1/`:
  - `tabelas_rsssf.py`: texto e marcas das páginas;
  - `comparar_soccerway.py`;
  - `mando_ogol.py` e `mando_ogol.txt`;
  - `clubes_banco.py` e `homonimos_pacotes.py`, usados também pelo grupo;
  - `varredura_pacote.py` e `varredura.txt`;
  - `baixar.py`.
- Cache: `data/cache/revisao/MNG1/` (Wikipédia de e en, Soccerway).
