# Revisão: Campeonato Azerbaijano (`aze-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo AZE1. Achados com prefixo `AZE1` (14: 3 altos, 6 médios, 2 baixos,
3 `nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"). A aze-1 está no banco local
(igual ao pacote, fora a hora) e não está no site (https://clubeanalitico.pages.dev/dados/aze-1.js devolve a página inicial;
não há `painel/dados/aze-1.js`).

**Resumo.** Os 33 campeões e vices batem com a Wikipédia russa (fonte nova). Os erros estão na classificação: rebaixados que só
saíram da liga (4, até um 7º colocado), a ordem da en contra a RSSSF e a ru em 1996/97 e 2012/13, as temporadas com fase final
somadas (D-74) e 1992; e nos jogos: 148 W.O. gravados como jogo normal, o jogo extra pelo título de 2000/01 que falta e datas do
ogol que a RSSSF e o transfermarkt corrigem. Nada disso está no ar.

## Pacote, banco e site
- 33 edições, 5.937 jogos, 15.254 gols, 55 clubes: conferem com os CSVs.
- Banco local = pacote em edições (33), jogos (5.937, casados por temporada, data e clubes) e classificação (409 linhas)
  (`revisao/AZE1/pacote_banco_site.py`). Mas o banco tem a hora antiga em 2.467 jogos e 9 observações diferentes: foi
  carregado antes do PE-T1 (**AZE1-010**, baixa, banco-painel: recarregar).
- Varredura adaptada ao pacote (`revisao/AZE1/varredura_pacote.py`): sem clube contra ele mesmo, jogo repetido, 2 jogos no
  mesmo dia, campeão fora do 1º. Avisos: "pontos fora de ordem" em 1993/94 (AZE1-005) e em 1996/97 (AZE1-002), os outros por
  grupos finais (normal); "na classificação sem jogar" Xəzri Buzovna 1997/98 e Araz-Naxçıvan 2014/15 (conhecidos).
- País AZE; o Sabah como "Sabah Bakı" (nome único).

## A. Edições e títulos
- 33 edições = escopo A (sem 2001/02, anulado, e 2002/03, que não houve; a ru: "не признан УЕФА"). Campeões e vices das 33
  iguais à tabela de medalhistas da ru; 3ºs iguais em 32 (1993: dois eliminados nas semifinais, sem jogo de 3º; D-02)
  (AZE1-011, `nao-e-erro`).

## B. Classificação e rebaixados
- **Pacote x tabelas publicadas** (en e RSSSF, guardadas no pacote; `classif_x_publicada.txt`): 351 de 407 linhas iguais.
  As 56 que faltam: **AZE1-003** (alta) 1995/96, 1998/99 e 2009/10 somam as fases (30 a 36 jogos) com os pontos do grupo
  final (D-74; o importador tem `ULTIMA_FASE` vazio; a arm-1 já faz certo); **AZE1-004** (media) 1992: 18 clubes com
  números diferentes (os W.O. do clube retirado fora dos jogos, +4 sem explicação, ou com os 3-0 contados como gols);
  **AZE1-005** (media) 1993/94 İnşaatçı Bakı com 26 pontos (as tabelas dão 28: os dois W.O. com o Viləş ficaram n/p).
- **Wikipédia ru** (fonte nova; 32 páginas, sem a de 1999/00): 299 de 397 linhas casadas pelos números, 293 na mesma posição.
  As que não casam são as temporadas com fases e os formatos que o leitor não abre. **AZE1-002** (alta) 1996/97 (9º a 12º) e
  2012/13 (8º e 9º) seguem a ordem da en; a RSSSF e a ru dão outra (em 1996/97 a en põe 37 pontos no 11º lugar).
- **AZE1-001** (alta) rebaixados fora da zona de queda, por não estarem na temporada seguinte: 1996/97 Fərid Bakı (7º),
  1999/00 Xəzər Sumqayıt (9º), 2004/05 Karat Bakı (10º) e Şəmkir (13º). A RSSSF marca em 2004/05 do 15º ao 18º, e a ru o 15º e
  o 18º. 1997/98 (Kür-Nur, U-18 e Qarabağ Bərdə) bate com a RSSSF.
- Não caíram (D-18) e reprieved (ficaram): coerentes com a ru (2000/01 Şahdağ, 2010/11 Muğan, 2011/12 sem queda, 2014/15
  Simurq, 2021/22 Səbail). Punição: 2015/16 Rəvan -6, igual à ru.

## C. Jogos
- **Transfermarkt** (fonte nova; 2009/10 a 2025/26, só a 1ª fase até 2012/13; `comparar_tm.txt`): 2.409 jogos casados; datas
  2.330 iguais, 47 com 1 dia, 32 diferentes; 16 placares diferentes, quase todos jogos repetidos do par ou W.O. Achados:
  **AZE1-008** (media) 2023/24 Kəpəz x Qarabağ e 2024/25 Şamaxı x Qarabağ com data e rodada trocadas entre os dois jogos
  do par (o defeito do ogol que a arm-1 corrige); **AZE1-014** (media) 10 datas de 2023/24 que o ogol põe na quinta-feira
  antes da rodada (a RSSSF rodada a rodada e o transfermarkt dão o dia do jogo) e 5 de 2017/18 a conferir; **AZE1-013**
  (`nao-e-erro`) 2009/10 Qarabağ 1-0 Xəzər: o transfermarkt erra (a ordem final das três tabelas só sai com o 1-0).
- **AZE1-006** (media) 147 jogos de 1992 a 2000/01 com a nota "Walkover." da matriz gravados como jogo normal, sem `awd`, e
  o 3-0 técnico de 2014/15 (Sumqayıt x Qarabağ, "[[Walkover|3–0]]"; em campo 0-3).
- **AZE1-007** (media) falta o jogo extra pelo título de 2000/01: Şəmkir 1-0 Neftçi, 15/05/2001, em Sumqayıt (RSSSF e ru).
- **Matriz da ru**: 294 jogos lidos (2000/01 em parte, 2003/04, 2006/07), 294 iguais. De 1992 a 2000/01 não há 3ª fonte
  de placares além das tabelas (a ru só tem as tabelas da 1ª fase de 1992, iguais à en).

## D. Artilheiros
- 33 temporadas contra a ru (`artilheiros_ru.txt`): 27 iguais. **AZE1-009** (baixa) 1994/95 e 2000/01 com 1 gol de
  diferença, 1995/96 com um empatado a menos, 2018/19 e 2019/20 com dois nomes para Mahir Emreli (ex-Madatov).

## E. Clubes
- Continuidade com a urs-1: Neftçi Bakı e Kəpəz com as mesmas chaves. Linhagens com nome de época (Şamaxı = Xəzər
  Universiteti/İnter/Keşla; FK Bakı = Dinamo; Şüvəlan = Olimpik/AZAL; Kəpəz = FK Gəncə): troca de nome na mesma cidade,
  certa pela D-29 a 3 (AZE1-012, `nao-e-erro`). Nenhum nome colide com clube de outro país no banco nem nos pacotes.
- Escudos: não conferidos nesta revisão.

## F. Painel
- Não se aplica (não está no site; sem `painel/dados/aze-1.js`).

## Perguntas ao Guilherme
- Nenhuma: os achados seguem decisões já tomadas (D-18, D-59, D-74).

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Азербайджана_по_футболу e "Чемпионат Азербайджана по футболу <ano>"
- transfermarkt: https://www.transfermarkt.com/premyer-liqasi/gesamtspielplan/wettbewerb/AZ1/saison_id/<ano>
- RSSSF (páginas já baixadas pela coleta): https://www.rsssf.org/tablesa/azer97.html , azer01, azer05, azer2013, azer2024
- Wikipédia en (páginas já baixadas pela coleta): 1992, 1993–94, 1998–99, 1999–2000, 2009–10, 2014–15
