# Revisão: Campeonato Sírio (`syr-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS24, prefixo `SYR1`. Revisei o pacote **do commit 178c5f25d** (30/12,
"syr-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`, não do disco. É o último commit do pacote
no origin/main.

Achados com prefixo `SYR1`: 8 no total.
- Nenhum alto.
- 3 médios, 2 baixos abertos e 3 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma nova.

**Resumo.**
- **O que está certo:**
  - os 54 campeões, contra a Wikipédia ar (fonte nova);
  - os vices e os 3ºs, contra a Wikipédia en: as 3 diferenças são erro da Wikipédia, e a tabela da RSSSF confirma o
    pacote;
  - os 81 rebaixados, edição a edição, contra a RSSSF.
- **Problemas:**
  - três excluídos que a RSSSF dá como rebaixados estão fora da classificação, sem a marca (SYR1-001);
  - 1994/95: os dois rebaixados estão em 4º e 5º (SYR1-002);
  - 5 dos 11 artilheiros têm uma fonte só, e a lista da Wikipédia en os contradiz (SYR1-003).
- **Pode subir pelo 178c5f25d?** Sim. Não há alto. Os três médios podem vir no mesmo conserto.
- **No ar:** nada. A `syr-1` não está no banco nem no site.

## Pacote
- **Números:** 55 edições (1966/67 a 2025/26; 13 sem jogos), 5.995 jogos, 2.762 gols com autor (de 1998/99 a 2004/05),
  sem cartões, 36 clubes, 751 linhas de tabela publicada e 11 artilheiros.
- **Varredura** (`revisao/SYR1/varredura_pacote.py`; saída `varredura.txt`):
  - "mesmo mando repetido": o esperado (os 78 pares da lista da RSSSF e os jogos em Damasco);
  - "pontos != V*pv+E": só 1978/79, 1983/84 e 1993/94, com 4 por vitória e 2 por empate (`pontos_empate`). Ok;
  - "pontos fora de ordem": só entre fases e nos que desistiram da fase do título de 2011/12.
- **Consistência** (`consistencia.txt`): nenhum gol com autor acima do placar, nenhum nome com lixo e nenhum "awd" sem
  placar.
- **D-228:** 300 jogos com "data entre ...".

## A. Edições e títulos
- **SYR1-006 (`nao-e-erro`):**
  - os 54 campeões batem com a lista "سجل أبطال الدوري" da Wikipédia ar. A ar dá 2010–11 ao Al-Shorta, contra a decisão
    do Guilherme de 23/12 (sem campeão), que fica;
  - os vices e os 3ºs batem com a lista da Wikipédia en, menos 1966/67, 1969/70 e 2000/01. Nas três, a tabela final da
    RSSSF confirma o pacote.
- **Barada (1992):** separado do Barada dos dois títulos, pela D-29 a (refundação). O site do clube e a Wikipédia ar
  falam em 2ª fundação em 1992. Ok.

## B. Classificação e rebaixados (o foco)
- **SYR1-007 (`nao-e-erro`):** conferi edição a edição, com os nomes da reforma de 1971/72 (Al-Majd = Al-Ahli de
  Damasco, Al-Wathba = Homs Al-Fidaa, Al-Jalaa = Teshrin, Al-Yarmouk = Homenetmen). Casos especiais, todos certos:
  - 1990/91: o 7º caiu pela tabela combinada com os juniores;
  - 1996/97: caíram os de menos pontos;
  - 2011/12: o Hottin, o Nawair e o Teshrin "remained at top level";
  - 2014/15 e 2024/25 não tiveram rebaixamento.
- **SYR1-001 (médio):**
  - 2001/02: o Al-Jihad e o Teshrin foram excluídos ("are relegated and all their matches declared void");
  - 2015/16: o Umayya "withdrew, Relegated";
  - os três estão fora da classificação e sem a marca, e o 2001/02 só tem a nota;
  - pela D-18, entram no fim, sem números e com a marca (como a SAM1-001).
- **SYR1-002 (médio), 1994/95:**
  - a página só tem o campeão e "Relegated: Al Wathba and Al Jazira";
  - as linhas novas põem os dois em 4º e 5º, logo abaixo do pódio da lista;
  - a liga tinha 12 clubes, então os dois vão para o 11º e o 12º, com nota.
- **2015/16:** o Al-Nidal, rebaixado, fica em 15º, acima de dois que ficaram.
  - Segue a D-247 (pontos por jogo entre grupos de 10 e 9), e cada grupo rebaixava os seus. Não é erro.
- **SYR1-005 (`nao-e-erro`), ordem D-263/D-268:**
  - o `_chave_eliminados` da syr-1 usa os pontos da fase também sem isento (RC5-597);
  - aqui não muda nada: os eliminados só jogaram a fase em que caíram, ou estão na tabela publicada da fase final;
  - `revisao/SYR1/ordem.py` compara com a campanha toda: nenhuma posição muda.

## C. Jogos e datas
- **Sem fonte nova independente para a amostra:**
  - o transfermarkt não tem a liga síria (a competição não existe lá);
  - o kooora e o goalzz estão fora do ar para nós;
  - o ogol e a Wikipédia já foram usados pela coleta para conferir.
  - Fica o que a coleta conferiu: RSSSF contra ogol e matriz da Wikipédia, e Soccerway em 2010/11.
- **SYR1-004 (baixa), 1998/99 "[Feb 31-Mar 2]":**
  - os 7 jogos estão sem data, como manda a D-228;
  - a nota diz "entre 28/02 e 02/03", mas o intervalo garantido é o entre as rodadas vizinhas, de 20/02 a 03/03. A 16ª
    rodada foi em 18 e 19/02, e a 18ª em 4 e 5/03;
  - não é escolha do Guilherme.
- **2010/11:** a data e a rodada dos 105 jogos vêm do Soccerway. Os 6 mandos divergentes ficam com a matriz, com nota.
  Ok.

## D. Gols e artilheiros
- **SYR1-003 (médio), D-75:** os 11 artilheiros vêm só da RSSSF. A "List of Syrian Premier League top scorers" da
  Wikipédia en (fonte nova) dá:
  - o mesmo jogador e os mesmos gols em 6: 1988/89, 1989/90, 1991/92, 1998/99, 1999/00 e 2000/01;
  - gols diferentes em 5: 1987/88 (12 x 11), 1990/91 (12 x 11), 1995/96 (16 x 17), 1996/97 (24 x 25) e 2003/04
    (24 x 21).
  - Os 5 saem, com nota.
- Autores de 1998/99 a 2004/05, da RSSSF: fecham com o placar.
- **SYR1-008 (baixa), grafias:** 147 pares de nomes do mesmo clube e temporada não foram juntados, muitos só de
  apóstrofo ou de "Al-" ("Ziad Sha'abo" e "Shaabo", "Mohamed Al-Hamawi" e "Hamawi", "Raja Rafe'e", "Fafe'e" e
  "Nafe'e"). A parte 3 disse ter juntado as grafias tipográficas. Os artilheiros são os publicados e não mudam.

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum choque. Os nomes com a cidade (Al-Jaish de Damasco, Al-Ittihad de Alepo, Al-Ahli de
  Damasco...) evitam os homônimos de outros países. Não há clube sírio no banco.

## F. Painel
- A liga não está no banco nem no site.

## O que a coleta deixou para a revisão
- **2011/12 e 2025/26:** sem jogos, por limite da fonte.
  - Em 2025/26, a tabela da RSSSF e a da Wikipédia divergem em 6 linhas, e as duas fecham por dentro (602 e 604 gols).
    Fica a RSSSF até uma 3ª fonte.
  - Não é escolha do Guilherme.
- **"[Feb 31-Mar 2]":** ver o SYR1-004.

## Perguntas ao Guilherme
- Nenhuma nova.

## Fontes
- RSSSF: tabless/syr67 a syr2026, syrchamp e syrfound (cópias da coleta).
- Wikipédia ar: الدوري السوري الممتاز (lista de campeões). Wikipédia en: List of Syrian Premier League top scorers, e o
  artigo da liga (List of seasons). Cache em `data/cache/revisao/SYR1/`.
