# Revisão: Campeonato Indonésio (`idn-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo IDN1. Revisei o pacote **do commit e025d6539** (26/12, "pendências de fonte:
ISL 2010/11 e 2011/12 com as datas do site da liga"), lido por `git show` e não do disco. O disco é igual ao commit. A
liga não está no site.

Achados com prefixo `IDN1`: 21 no total.
- 6 altos, 6 médios, 7 baixos abertos e 2 `nao-e-erro`.
- Perguntas ao Guilherme: 2 (IDN1-D1 e IDN1-D2).

**Resumo.**
- **O que está certo:** os 43 campeões e vices. As tabelas batem com a Wikipédia id em 607 das 647 linhas, e onde não
  batem o pacote está certo. Os placares batem com o transfermarkt em 1.750 de 1.750 jogos (2013 a 2025/26). As
  identidades dos clubes estão certas.
- **Problemas:**
  - faltam rebaixados em 6 edições (1995/96, 1998/99, 2003, 2005, 2008/09 e 2010/11): todos os que caíram na repescagem
    ou por uma nota fora da tabela;
  - 1999/00: a semifinal tem os pênaltis no lugar do placar, e 4 placares têm 1 gol errado;
  - 2 datas com o mês errado e 1 jogo que falta em 2002;
  - a ordem dos eliminados não segue a D-263.
- **Fonte nova:** o Arsip Sepakbola Indonesia (arsipsepakbolaindonesia.com). Cobre de 1994/95 a 2007 e a Liga 1, jogo a
  jogo: data, estádio, árbitro, público, autores dos gols e cartões vermelhos. Resolve parte do que a coleta deu como "sem
  fonte".

## Ligas paralelas e temporadas divididas
- **Galatama e Perserikatan:** entram as 13 Galatamas (1979/80 a 1993/94). A Perserikatan amadora fica fora (escopo opção A
  de 23/12). A lista da Wikipédia en põe as duas em tabelas à parte. Os rótulos "1980/82" e "1990/92" são os da RSSSF e da
  en. Não reabro.
- **ISL e IPL (2011/12 e 2013):** vale a ISL (Sriwijaya em 2011/12; em 2013 a IPL não terminou), como a RSSSF. A en lista a
  IPL de 2011/12 (Semen Padang) à parte.
  - **IDN1-018 (baixa):** o texto da competição chama a IPL de "rebelde". Em 2011/12 a liga da PSSI era a IPL, e a
    dissidente era a ISL. "Rebelde" só vale para a LPI de janeiro a maio de 2011.
  - **IDN1-019 (baixa):** 2010/11 não diz que PSM, Persema e Persibo saíram para a LPI (RSSSF indo2011).
- **2007 (fev. 2007 a fev. 2008):** fica "2007", com ano_fim 2008 (RSSSF). A en chama de 2007-08. É temporada de
  transição: **IDN1-012 / IDN1-D1**.
- **2016 (ISC A / Torabika):** não oficial e sem título, como a en ("not officially recognized"). Está certo.
- **Sem campeão:** 1997/98, 2015 e 2020, com a tabela da parada (D-31). Está certo.

## A. Edições e títulos
- **Campeões e vices:** os 43 batem com a lista da Wikipédia en. De 1994/95 a 2007 batem também com o Arsip.
  https://en.wikipedia.org/wiki/List_of_Indonesian_football_champions ; https://www.arsipsepakbolaindonesia.com/p/liga-indonesia.html
  - Fusão Petrokimia → Gresik United: decisão do Guilherme de 24/12. Está aplicada (vice de 1994/95, título de 2002).
  - IDN1-020 (`nao-e-erro`).
- **2017:** o Bhayangkara é campeão no confronto direto com o Bali United (68 pontos). Está certo.

## B. Classificação, rebaixados e acessos
**Amostra: Wikipédia id.** `revisao/IDN1/comparar_idwiki.py` compara as "sports table" das 33 temporadas com artigo (saída
`.txt`): 647 linhas, 607 iguais a uma linha do pacote. As 40 diferentes têm explicação:
- 1994/95: 6 linhas com 1 ou 2 gols de diferença. A tabela da RSSSF fecha com os jogos;
- 2005 (Persik), 2007 (Persik, 2ª fase) e 2013 (Persidafon): erros de 1 a 5 gols na id;
- 2011/12: as 4 linhas que a coleta já explica;
- 1982/83: a tabela da Divisi Satu (a 2ª divisão);
- 2010/11: os 3 clubes que saíram para a LPI, com 0 jogos.

**Tabela calculada dos jogos x tabela da RSSSF** (`revisao/IDN1/fecha_tabela.py`): 733 linhas, 39 diferentes. São todas
casos que a coleta conhece (1980/82, 1994/95, 1998/99, 1999/00, 2005, 2011/12) ou que achei:
- 2002: falta um jogo (IDN1-010);
- 2005: o awd 3-0 do Gresik United x Persegi (a tabela usa o 4-1 de campo).

**Rebaixados.** Conferi as 43 edições com as notas das páginas da RSSSF, os infoboxes da en e da id e o Arsip.
- **Altos.** O `importar.py` (l.613) só marca o "Relegated" da linha da tabela e pula a "Relegation Playoff". O
  `parte2.py` tem `REBAIXADOS = {}`. Por isso faltam:
  - **IDN1-001:** 1995/96, Persegres (repescagem) e BPD Jateng (desistiu antes dela). Fontes: en e Arsip;
  - **IDN1-002:** 1998/99, Persiba (direto), Persita e Persikabo (repescagem). Fontes: RSSSF, en e Arsip;
  - **IDN1-003:** 2003, Perseden (repescagem). Fontes: RSSSF e Arsip;
  - **IDN1-004:** 2005, Pelita Jaya, PSPS e Gresik United (repescagem dos 4 rebaixados). Fontes: RSSSF, en e Arsip;
  - **IDN1-005:** 2008/09, PSMS (perdeu a repescagem para o Persebaya). Fontes: RSSSF e id;
  - **IDN1-006:** 2010/11, Bontang (perdeu a repescagem para o Persidafon). Fontes: RSSSF e id.
- **IDN1-012 (média):** 2007, os 18 que ficaram fora da ISL. Pergunta IDN1-D1.
- **IDN1-013 (baixa):** 2004, três rebaixados que a PSSI anulou em 30/01/2005. Pergunta IDN1-D2.
- O resto está certo:
  - 1994/95, 1996/97, 1999/00, 2001, 2002, 2003 (os 4 diretos), 2009/10, 2011/12, 2013, 2014 e 2017 a 2025/26;
  - sem rebaixamento em 2006 (ampliação), 2015, 2016, 2020 e 2022/23.

**Ordem (D-263/D-268).** **IDN1-011 (média):** nas temporadas em fases, os eliminados da mesma fase estão pela posição no
grupo e depois pelos pontos. Exemplos estão em `revisao/IDN1/ordem.txt`:
- 1994/95: 16º Persita 45 pontos, à frente do 17º Persebaya 46;
- 2007: 10º Persib 54, à frente do 11º Persiter 57;
- 1998/99: grupos de 5 e 6, sem pontos por jogo.

Vai com o bloco de regras comuns. A varredura (`varredura.txt`) dá os mesmos casos nos 91 "pontos fora de ordem".

## C. Jogos e datas
**Varredura.** `revisao/IDN1/varredura_pacote.py` (cópia do QAT1) e `datas.py`. Só acharam casos que a coleta conhece:
- mandos repetidos em 1990/92 e 1994/95;
- Barito em 24/02/1991 e PSM em 29/11/1998;
- 1986/87 com V+E+D igual a 16;
- 1993/94 com 2 e 3 pontos por vitória.

Não há datas fora da temporada. Dois clubes jogam em dias seguidos: os dois estão na IDN1-009.

**Placares e datas: transfermarkt** (`comparar_tm.py`, gesamtspielplan IN1L; fonte que a coleta só usou em 2011/12 e para a
hora):
- 2013, 2014, 2017, 2021/22, 2023/24 e 2025/26: 1.750 jogos, todos com o mesmo placar;
- 8 datas com 1 dia de diferença (IDN1-015).

O TM não tem 2008/09 nem 2010/11.

**Placares e datas: Arsip** (`comparar_arsip.py`, 12 temporadas de 1994/95 a 2007): 1.887 jogos casados, 1.843 iguais em
data e placar. Achados:
- **IDN1-007 (média):** 1999/00, semifinal Persikota 3-4 Bontang. Foi 0-0, com 3-4 nos pênaltis (en e Arsip);
- **IDN1-008 (média):** 1999/00, 4 placares com 1 gol de diferença (7-0, 2-0, 4-1, 9-1). Com eles fecham 5 das 10 linhas
  da tabela da RSSSF que a coleta não conseguiu explicar;
- **IDN1-009 (média):** o mês está errado em PSIM 1-0 PSIS (05/03/2000) e em PSIS 1-0 Persebaya (21/02/2002);
- **IDN1-010 (média):** 2002, falta Bontang 3-1 Persebaya (24/01/2002, o Persebaya saiu de campo). Com o jogo fecha a
  tabela;
- **IDN1-014 (baixa):** 1998/99, Gelora Dewata x Persebaya. O Arsip dá 2-2 com autores; a RSSSF dá 0-1, que fecha a
  tabela. Precisa de uma 3ª fonte;
- **IDN1-015 (baixa):** 29 datas com 1 a 3 dias de diferença do Arsip, mais as 8 do TM.

**D-228:** nenhum jogo do pacote está sob cabeçalho de vários dias. Os 27 sem data são os que só a tabela de confrontos
tem (1990/92, 1994/95, 1998/99, 2005), e isso está certo.

**Antes de 1994/95:** só a RSSSF tem jogos (a en copia). Não conferi placares da Galatama.

## D. Autores e artilheiros
- Os 15 artilheiros publicados batem com a en: 1982/83, 1993/94 a 1997/98 (a en não dá 1997/98), 1999/00 a 2005, 2007 e
  2008/09.
- **IDN1-016 (baixa):** o mesmo jogador com duas grafias: "Christian/Cristian Gonzales" e "Boaz Salossa/Boaz T. Erwin
  Salossa".
- **IDN1-017 (baixa):** faltam os artilheiros da Galatama e de 2009/10 em diante. A en dá todos; o Arsip e o TM servem de
  2ª fonte (D-75).
- 2006: a RSSSF dá Gonzales 25, a en 29 e a soma do pacote 18. Fica sem artilheiro, e está certo (D-75).

## E. Clubes
- **Homônimos:** nenhum nome dos 101 clubes (nem os nomes de fonte) coincide com um clube de outro país no banco ou nos
  outros pacotes.
- **Identidades:** conferi com a en, a id e o Arsip:
  - Mitra Kukar = NIAC Mitra;
  - Deltras = Gelora Dewata;
  - Bontang = Pupuk Kaltim;
  - Pelita Jaya = Pelita Krakatau Steel / Bakrie;
  - Gresik United = Petrokimia (decisão de 24/12);
  - Bhayangkara = o "Persebaya" da ISL de 2014 e 2015.

  Estão de acordo com a D-29 a e as decisões de 24/12. Não há AFC Cup no banco para casar.

## Perguntas ao Guilherme
Estão em `decisoes_IDN1.md`, no scratchpad:
- **IDN1-D1 (2007, os 18 fora da ISL):** A, marcar como rebaixados com nota (en: "relegated = 18 teams").
- **IDN1-D2 (2004, rebaixamento anulado em 30/01/2005):** A, tirar o "rebaixado" e pôr a nota.

## Arquivos
- Scripts e saídas: `revisao/IDN1/` (`comparar_idwiki`, `comparar_tm`, `comparar_arsip`, `fecha_tabela`, `datas`, `ordem`,
  `varredura_pacote`, `rsssf_txt`, `txt`, `baixar`, `baixar_idwiki`).
- Cache: `data/cache/revisao/IDN1/` (Wikipédia en/id, transfermarkt, Arsip).
