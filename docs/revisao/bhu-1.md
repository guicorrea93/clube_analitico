# Revisão: Campeonato Butanês (`bhu-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS25, prefixo BHU1. Revisei o pacote **do commit bbc09381** (30/12, parte 3 das
pendências de fonte), lido por `git show` e não do disco. O disco é igual ao commit. A liga não está no banco nem no site.

Achados com prefixo `BHU1`: 5 no total.
- 1 alto e 1 médio abertos; 3 `nao-e-erro`.
- Pergunta ao Guilherme: nenhuma.

**Resumo.**
- **Certo:**
  - os 32 campeões e os 24 vices;
  - os 11 rebaixados marcados;
  - placares: 135 de 138 jogos iguais ao transfermarkt (fonte nova); os 3 diferentes são datas, e nelas fica a RSSSF.
- **Errado:**
  - faltam 5 rebaixados de 2019 a 2022. É o mesmo caso que o pacote marca em 2023 a 2025: o clube perde a vaga automática e
    não volta;
  - 7 artilheiros têm uma fonte só (D-75).
- **Pode subir pelo bbc09381?** Depois do BHU1-001 (dicionário `REBAIXAMENTO`) e do BHU1-002 (`ARTILHEIRO`). Os dois são só
  dicionários; campeão e vice não mudam.

## A. Edições e títulos
- **Campeões (32):** batem com a Wikipédia fr (Championnat du Bhoutan de football), com a de (Bhutan Premier League) e com a
  RSSSF.
  - **BHU1-004 (`nao-e-erro`):** a de dá o Druk Pol em 1986. A RSSSF e a fr dão o Royal Bhutan Army (Tensung), como o pacote.
- **Vices (24):** são o 2º da tabela ou o da final (2001: Samtse, final 0-3). As tabelas da coleta fecham.

## B. Classificação e rebaixados
**Rebaixados, edição a edição, contra a página** (`revisao/MNG1/tabelas_rsssf.py` sobre as páginas da coleta):
- certos:
  - 2003 Druk United;
  - 2007 RIHS (repescagem; o Rigzhung, 2º, ficou);
  - 2009 Rigzung e Royal Bhutan Army (Tensung, que abandonou);
  - 2023 Ugyen Academy, Thimphu Raven e Namlha ("Relegated" nos Qualifiers 2024);
  - 2024 Phuentsholing Heroes e Daga United;
  - 2025 Southern City e Samtse (fora dos Qualifiers 2026 e da liga de 2026);
- 2008: "no clubs relegated or promoted";
- de 2012/13 a 2018 a liga nacional é por classificação (a Thimphu League e as regionais), sem queda. Os "Relegated" das páginas
  de 2012, 2017 e 2018 são da Thimphu League.
- **BHU1-001 (alta):** 2019 a 2022 ficam sem a marca de propósito (`explicacoes.REBAIXAMENTO`: "a RSSSF só diz que não
  ficaram com a vaga automática"). Mas há as mesmas provas que valeram em 2023 a 2025:
  - 2019: Phuentsholing United 10º. A Wikipédia marca "REL" ("Relegated to 2020 Bhutan Super League"), e o clube não jogou a
    Super League 2020 nem a liga de 2020;
  - 2021: "bottom-5 not automatically qualified". O Gomo 8º ficou fora dos Qualifiers 2022. O FC Gelephu 9º ("Gel-Sar
    United") foi 7º nos Qualifiers 2022, abaixo da linha;
  - 2022: "bottom-4 not automatically qualified". O FC Takin 9º e o Paro Rinpung 10º ficaram fora dos Qualifiers 2023 e da
    liga de 2023.
  - Os que requalificaram ficam sem a marca, como os readmitidos. O 2020 fica sem marca: a página não diz como a liga de 2021
    foi formada.
- **BHU1-003 (`nao-e-erro`):** 2009, o Tensung abandonou e vem com a posição 8 e a nota. A RSSSF dá "-." (sem posição): está certo.

**Ordem (D-263, D-268, D-295; RC5-597).** Só 2001 tem fases (grupos e mata-mata), sem isento. Nada muda: o 5º e o 6º saem
pelo saldo da 1ª fase.

## C. Jogos
- **Varredura:** `revisao/BHU1/varredura_pacote.py`, saída `varredura.txt`. Achou:
  - os "mesmo mando repetido" (38) de 2009 e 2010, todos em Thimphu. É o mando não conhecido, fechado pela D-266;
  - 2006 e 2008 "jogou e não está na classificação": são as edições só com o campeão e jogos soltos (D-38);
  - 2001 e 2009 "pontos fora de ordem": a final e o Tensung.
- **Transfermarkt** (`revisao/BHU1/comparar_tm.py`, gesamtspielplan BH1L, fonte nova), **BHU1-005 (`nao-e-erro`):**
  - 2024: 48 de 48 iguais (a página só tem 48 dos 90);
  - 2025: 87 de 90 iguais. Nas 3 datas diferentes, a RSSSF (e o ogol num deles) ficam com o pacote.
- O Soccerway já foi usado pela coleta (2014, 2017 a 2019, 2021).

## D. Gols e artilheiros
- **BHU1-002 (média, D-75):**
  - 2007 (RSSSF; a Wikipédia cita a própria RSSSF), 2015, 2017, 2019, 2021 e 2022 (só o quadro da Wikipédia; em 2022 a seção é
    "unsourced") têm uma fonte só;
  - 2024: o transfermarkt confirma o nome (Richard Gadze, 1º) com 23 gols, a Wikipédia dá 27;
  - só 2016 tem duas fontes.
  - Sugestão: tirar os seis e deixar 2024 sem o número, com a nota.

## E. Clubes
- Nenhum clube do Butão no banco, nenhum homônimo nos outros pacotes (`revisao/MNG1/clubes_banco.py`, `homonimos_pacotes.py`).
- A identidade do Samtse FC (2012/13 = 2024, 2025) foi fechada pela D-266. Aceito.

## F. Painel
- Não se aplica: a liga não está no banco nem no site.

## Fechados por falta de prova (D-266)
- Aceitos: as tabelas de 1996 a 2008, os autores de 2009 a 2026, o mando de 1986, 2009 e 2010 e o Samtse.
- Para os artilheiros recentes, o transfermarkt tem a lista de goleadores de 2024 e 2025 (BHU1-002).

## Arquivos
- Scripts em `revisao/BHU1/`: `comparar_tm.py`, `varredura_pacote.py` (e `varredura.txt`), `baixar.py`.
- Usados também: `revisao/MNG1/tabelas_rsssf.py`, `clubes_banco.py` e `homonimos_pacotes.py`.
- Cache: `data/cache/revisao/BHU1/`.
