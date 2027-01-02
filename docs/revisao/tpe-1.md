# Revisão: Campeonato de Taipé Chinesa (`tpe-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS24, prefixo `TPE1`. Revisei o pacote **do commit b62d87ac5** (30/12,
"tpe-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`, não do disco. É o último commit do pacote
no origin/main.

Achados com prefixo `TPE1`: 6 no total.
- Nenhum alto nem médio.
- 3 baixos abertos e 3 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma.

**Resumo.**
- **O que está certo:**
  - os 41 campeões e vices, contra a lista da RSSSF e as três listas da Wikipédia en (Enterprise, Intercity e TFPL);
  - os rebaixados, edição a edição, de 1983 a 2025/26, contra as páginas da RSSSF e a tabela da Wikipédia;
  - 336 jogos contra o transfermarkt, com todos os placares iguais.
- **Problemas, todos pequenos:**
  - faltam 4 artilheiros com duas fontes (TPE1-001);
  - 1993 e 1994: a RSSSF e a Wikipédia divergem no rebaixado, e falta a nota (TPE1-002);
  - 16 autores de 2005 e 2006 com o nome em caracteres chineses (TPE1-003).
- **Pode subir pelo b62d87ac5?** Sim. Não há alto.
- **No ar:** nada. A `tpe-1` não está no banco nem no site.

## Pacote
- **Números:** 41 edições (1983 a 2025/26; 21 sem jogos), 1.229 jogos, 1.511 gols com autor, 1.344 cartões, 37 clubes,
  217 linhas de tabela publicada e 1 artilheiro.
- **Varredura** (`revisao/TPE1/varredura_pacote.py`; saída `varredura.txt`):
  - "mesmo mando repetido" em quase todas as temporadas com jogos. São as sedes fixas por rodada e os três ou quatro
    turnos, já anotados pela coleta;
  - "pontos fora de ordem" só em 2017, em que o 3º vem da disputa do 3º lugar.
- **Consistência** (`consistencia.txt`): nenhum gol com autor acima do placar e nenhum "awd" sem placar. Há os nomes em
  chinês (TPE1-003).

## A. Edições e títulos
- **TPE1-005 (`nao-e-erro`):** os 41 campeões e vices (e o top-4 das edições que só têm ele) batem com a taiwanchamp da
  RSSSF e com as listas da Wikipédia en:
  - Enterprise Football League, de 1983 a 2008;
  - Intercity Football League, de 2009 a 2015/16;
  - Taiwan Football Premier League, de 2017 em diante.
- **Os nomes de época estão nos nomes_fonte:** Kaohsiung Yaoti = NTUS (2009), Chateau Kenting = NSTC (2007), Taiwan
  Shihu e Leopard Cat = Tatung (2023).
- **1994:** a página da temporada e a lista trocam o 3º e o 4º. O pacote segue a lista, que a Wikipédia confirma.
  - O Ta Tung de 1994 ("later disqualified") vai para o fim. Ok.
- **Identidades de 24/12** (Tainan City = Taipei PEC; Jing-feng ≠ Ming Chuan) são decisões do Guilherme. Não há prova
  nova.

## B. Classificação e rebaixados (o foco)
- **TPE1-004 (`nao-e-erro`):** conferi edição a edição. Os 26 rebaixados batem com a RSSSF ("[relegated]",
  "Relegated", o resultado da Qualification Playoff e da Promotion/Relegation Playoff).
  - 1986 a 1991, 1995 e 1996 batem também com a tabela "Promotions and relegations" da Wikipédia en.
  - As repescagens de 2019, 2020, 2022, 2024 e 2025/26 terminaram com "remain at former level", e ninguém ficou marcado.
  - Os que somem sem marca desistiram: NSTC em 2018, CPC em 2022, Chiayi em 2015 e Taipei Red Lions depois de 2020.
- **TPE1-002 (baixa):**
  - 1993: a RSSSF dá o Maritime College rebaixado, e a Wikipédia dá "None". O Maritime não joga a 1994, o que sustenta
    a RSSSF;
  - 1994: a Wikipédia dá o Jing-feng como rebaixado no lugar do Ming Chuan (ela junta os dois, que a decisão separou);
  - falta a nota nas duas edições.
- **Ordem D-263/D-268:** a `tpe-1` não usa o `_ordem_eliminados` (RC5-597), e não há isento. Em 2017, o 3º e o 4º vêm
  da disputa do 3º lugar (D-295). Nada a registrar.

## C. Jogos e datas
- **Amostra transfermarkt** (`revisao/TPE1/tm_amostra.py`; TFPL, saison 2019, 2022, 2023 e 2025): 336 jogos, com 336
  placares iguais e 335 datas iguais (TPE1-006, `nao-e-erro`).
  - A data que difere é a de um jogo suspenso e completado, que fica na data do início pela D-259, com a nota.
  - Há 7 mandos diferentes, de sedes fixas.
  - O transfermarkt não tem os jogos de 2017.
- **2005 a 2013:** só a RSSSF e a Wikipédia. O ogol não tem 1983 a 2008, 2010 e 2015/16. Sem fonte nova.
- **D-228:** nenhum intervalo.

## D. Gols e artilheiros
- **TPE1-001 (baixa), D-75:** a soma dos gols com autor do pacote (súmulas do transfermarkt) e a "Golden Boot" da
  Wikipédia en dão o mesmo artilheiro em mais 4 temporadas:
  - 2020: Kouamé, 20;
  - 2021: Fenelus, 11;
  - 2023: Huang Wei-chieh, 13;
  - 2024: Cortés, 13.
  - 2022 diverge (19 x 20), e 2017 a 2019 só têm a Wikipédia.
- **TPE1-003 (baixa):**
  - 13 gols e 8 cartões de 2005 estão com o nome só em caracteres chineses;
  - 3 gols e 2 cartões de 2006 estão com a romanização e os caracteres;
  - a coleta tem o `romanizar.py`.

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum choque com o banco nem com outros países. Não há clube de Taiwan no banco.

## F. Painel
- A liga não está no banco nem no site.

## Perguntas ao Guilherme
- Nenhuma.

## Fontes
- RSSSF: tablest/taiwan83 a taiwan2026 e taiwanchamp (cópias da coleta).
- Wikipédia en: Enterprise Football League (Results; Promotions and relegations), Intercity Football League e Taiwan
  Football Premier League (Champions; Golden Boot).
- transfermarkt TFPL, saison 2019, 2022, 2023 e 2025 (cache em `data/cache/revisao/TPE1/`).
