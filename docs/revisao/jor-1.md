# Revisão: Campeonato Jordaniano (`jor-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo JOR1. Revisei o pacote **do commit 99cf6ae9f** (25/12, "pendências de
fonte: 2010/11 pelo Soccerway, 2011/12 completo; D-228 em 89 jogos de 1998 e 1999"), lido por `git show`, não do disco.

Achados com prefixo `JOR1`: 10 no total.
- 0 altos, 3 médios, 6 baixos abertos e 1 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (JOR1-D1).

**Resumo.**
- **O que está certo:**
  - os 74 campeões, contra a lista da Wikipédia ar, que cita a federação;
  - os desempates do título de 1972, 1977, 1996/97 e 2011/12;
  - o vice de 2003/04, pelo grupo do título;
  - 2024/25 e 2025/26 contra o transfermarkt: 245 de 245 placares e 240 de 245 datas.
- **Problemas:**
  - 3 rebaixados sem marca, que perderam a repescagem (JOR1-001);
  - 4 artilheiros que a Wikipédia contradiz, entre eles o de 1996/97, tirado de um só jogo, o desempate (JOR1-002);
  - os 20 jogos das rodadas 1 a 4 de 2002/03 com o ano 2003 em vez de 2002 (JOR1-003).
- **Sem 2ª fonte:** os vices. As Wikipédias ar, ru e de só listam o campeão, e o transfermarkt tem tabelas incompletas
  nos anos antigos.
- **No ar:** nada. A `jor-1` não está no banco local nem no site.

## Pacote
- **Números:** 74 edições, 4.121 jogos, 1.836 gols com autor, 40 clubes, 525 linhas de classificação. Conferem com os
  CSVs do commit.
- **Varredura** (`revisao/JOR1/varredura_pacote.py`; saída `varredura.txt`):
  - "fase sem jogos" e "na classificação sem jogar": as edições só com a tabela, como esperado;
  - 1998, Shabab Al-Hussein 3+4+5 ≠ 13 jogos: erro da tabela da RSSSF, já explicado pela coleta;
  - 2025/26, o Al-Baqa'a com dois jogos em 31/10/2025 (JOR1-004);
  - "mesmo mando repetido": 45 avisos em 2025/26 (três turnos: normal) e 31 de 1998 a 2006/07, como na RSSSF.
- **D-228:** os 89 jogos com "data entre" estão sem data.

## A. Edições e títulos
- **Campeões** (`revisao/JOR1/campeoes.py`): comparei com a lista "سجل الأبطال" da Wikipédia ar, que cita jfa.jo.
  - Bateram 66 de 66 pelo script e 8 conferidos à mão (1991/92 a 1997, que a ar escreve só com o 1º ano).
  - 1998 está fora da lista: abandonado e sem campeão, como no pacote.
  - A "2020" da ar é a 2020/21 do pacote (março de 2020 a janeiro de 2021).
  - Resultado na JOR1-010, `nao-e-erro`.
- **JOR1-005 (baixa):** 1986. O título saiu de um desempate abandonado em 2-0 para o Faysali (RSSSF). O Al-Wehdat
  tinha os mesmos 25 pontos e saldo melhor, e falta a nota na edição.
- **Vices:** não achei 2ª fonte independente. Ficam conferidos só pela tabela da Wikipédia en, que a coleta já usou.

## B. Classificação e rebaixados
- **Tabela dos jogos x tabela final:** conferi todas as edições de fase única. As que não fecham são as já explicadas
  (1984, 1998, 2010/11).
- **JOR1-001 (média), rebaixados sem marca:**
  - 1976, Al-Wehdat: perdeu a repescagem para o Al-Jazira (1-2);
  - 1988, Amman: não jogou a repescagem contra o Sahab ("w/o");
  - 2013/14, Al-Arabi de Irbid: perdeu a repescagem nos pênaltis.
  - Os três estão fora da temporada seguinte.
- **JOR1-007 (baixa), ordem: D-263/D-268:** 2003/04. Os 4 da repescagem do rebaixamento estão pela primeira fase, e
  os 2 rebaixados ficaram acima do Al-Ahli, que ficou na liga.

## C. Jogos e datas
- **Amostra transfermarkt** (`revisao/JOR1/tm_jogos.py`, com o calendário que a coleta guardou só para a hora):
  2024/25 e 2025/26 têm 245 de 245 placares iguais e 240 datas iguais. Três datas diferem em um dia (fuso).
  **JOR1-004 (baixa):** duas datas de 2025/26 estão erradas (Al-Wehdat x Al-Baqa'a, adiado para 20/01/2026; Shabab
  Al-Ordon x Al-Ahli, em 25/09/2025).
- **JOR1-003 (média):** 2002/03. As rodadas 1 a 4 (20 jogos) são de julho de 2002, e o pacote pôs 2003. Causa:
  `ler_rsssf.JANELA` não tem a 2002/03.
- **Antes de 2017:** sem fonte nova. O kooora antigo saiu do ar, e as Wikipédias ar das temporadas são esboços.

## D. Gols e artilheiros
- Nenhum gol a mais que o placar e nenhum autor com lixo cp1252.
- **JOR1-002 (média), D-75:** 4 artilheiros que a Wikipédia en contradiz:
  - 1996/97: dois jogadores com 1 gol, do único jogo da edição no pacote. A Wikipédia dá Jeris Tadrus, 13.
  - 2002/03: o pacote tem Shalabaya, 11; a Wikipédia dá 22.
  - 2003/04: o pacote tem 3 jogadores com 6; a Wikipédia dá Hassan Abdel-Fattah, 7.
  - 2004/05: o pacote tem Shahda, 12; a Wikipédia dá Alaa Ibrahim, 14.
  - Os de 2000 e 2001 têm duas fontes.
- **JOR1-006 (baixa):** em mais 12 temporadas (1980 a 1988, 1990, 1993/94, 1999), a RSSSF e a Wikipédia dão o mesmo
  artilheiro com os mesmos gols (`revisao/JOR1/artilheiros.txt`).
- **JOR1-009 (baixa):** o mesmo jogador aparece com duas grafias, "Jerus Tadrus" e "Jeries Tadros".

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum dos 40 nomes colide com o banco nem com clube de outro país. Os nomes com a cidade
  ("Al-Faisaly de Amman", "Al-Ahli de Amman"...) evitam o choque com os da Arábia, do Catar, da Síria e da Líbia.
- Al-Wehdat = Al-Deffatain: a RSSSF diz "forcibly renamed". Ok.
- **JOR1-008 / JOR1-D1:** Shabab Al-Ordon = Al-Qadisiya. A coleta deixou "a confirmar" (ver as perguntas).

## F. Painel
- A liga não está no banco nem no site. Não há telas para conferir.

## Perguntas ao Guilherme
- **JOR1-D1:** o Shabab Al-Ordon (desde 2002) é o mesmo clube que o Al-Qadisiya (de 1980 a 2001)? Recomendação A,
  manter os dois juntos. A RSSSF e o nome oficial ("Shabab Al-Ordon Al-Qadisiya") tratam como um clube só, e o
  Al-Qadisiya não tem título, então nada muda nos títulos.

## Fontes
- RSSSF: https://www.rsssf.org/tablesj/jordchamp.html e as páginas das temporadas (cópias da coleta em
  `data/coleta/jor-1/rsssf/`).
- Wikipédia ar, ru e de (listas de campeões; cache em `data/cache/revisao/JOR1/`).
- Wikipédia en: as temporadas (cópias da coleta) e https://en.wikipedia.org/wiki/Shabab_Al-Ordon_Club.
- transfermarkt JO1L 2024 e 2025 (`data/cache/tm-jor-1/`).
