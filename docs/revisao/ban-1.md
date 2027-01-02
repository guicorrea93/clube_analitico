# Revisão: Campeonato Bangladês (`ban-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS24, prefixo `BAN1`. Revisei o pacote **do commit b8c666a87** (30/12,
"ban-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`, não do disco. É o último commit do pacote
no origin/main.

Achados com prefixo `BAN1`: 9 no total.
- 1 alto, 2 médios, 3 baixos abertos e 3 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma.

**Resumo.**
- **O que está certo:**
  - os 69 campeões, contra a lista da Wikipédia en e a da Wikipédia bn (52 de 53 de 1948 a 2005; ver A);
  - os rebaixados de 1962 a 2025/26, edição a edição, contra a página da RSSSF e o artigo da Wikipédia: só falta a
    reforma de 1993;
  - 360 jogos contra o transfermarkt: 359 placares e 358 datas iguais.
- **Problemas:**
  - 1991/92: os 10 clubes que ficaram na First Division, que virou o 2º nível em 1993, estão sem a marca de rebaixado
    (BAN1-001, alto);
  - 1999: o Fakirerpool, rebaixado, está em 8º, acima do Brothers Union, que ficou na liga (BAN1-002);
  - 8 jogos sem placar gravados como "awd", que é a derrota dos dois (BAN1-003).
- **Pode subir pelo b8c666a87?** Sim, depois de consertar o BAN1-001 (alto). Os médios podem ir junto, se quiser.
- **No ar:** nada. A `ban-1` não está no banco local nem no site.

## Pacote
- **Números:** 71 edições (1948 a 2025/26; 38 sem jogos), 3.420 jogos, 2.878 gols com autor, 55 clubes, 538 linhas de
  tabela publicada.
  - A ficha (`documentacao/ban-1.md`) fala em 3.232 jogos e cita o commit 8125225e. Ela é de antes dos 78 jogos de 2001
    e dos 110 de 2012 que a parte 3 pôs no pacote.
- **Varredura** (`revisao/BAN1/varredura_pacote.py`; saída `varredura.txt`):
  - "mesmo mando repetido": 1962 a 1969 (as fichas dos jornais, sem mando), 2013/14 (três turnos) e 3 ou 4 pares
    soltos (2003/04, 2005, 2012, 2017/18). É a ordem da lista da RSSSF, já anotada pela coleta;
  - clube com 2 jogos no mesmo dia: 1999 (Fakirerpool, em 18/09) e 2000 (Rahmatganj, em 06/09). Estão na RSSSF e já
    explicados;
  - "pontos fora de ordem": só entre fases diferentes (1984, 1985, 1997/98, 1999 a 2002) e na tabela incompleta de 1969
    da Wikipédia;
  - 2000, Farashganj x Arambagh sem placar e sem código (BAN1-003).
- **Consistência** (`consistencia.txt`): nenhum gol com autor acima do placar e nenhum nome com lixo. As tabelas dos
  jogos batem com a classificação, menos nos jogos "awd" sem placar (BAN1-003).
- **D-228:** 9 jogos com "data entre ...".

## A. Edições e títulos
- **Campeões** (`revisao/BAN1/campeoes_wiki.py`, saída `campeoes_wiki.txt`): os 69 batem com a lista da Wikipédia en.
  A Wikipédia bn (3ª fonte, lista de 1948 a 2005) bate em 52 de 53.
  - A exceção é 1969, em que a bn dá o EPIDC. O artigo en da temporada e a tabela dão o Mohammedan invicto com 39
    pontos, como o pacote (BAN1-006, `nao-e-erro`).
- **Vices:** batem com as duas listas, menos em três edições (BAN1-005, baixa).
  - 1953 e 1954: só a Wikipédia en dá vice (Azad e EBG Press);
  - 1960: a RSSSF dá o Victoria e a Wikipédia en, o Mohammedan.
  - Sem 3ª fonte; sugiro deixar como está, com nota.
- 1962: o vice Dhaka Wanderers, pela tabela da Wikipédia, contra a lista da RSSSF: já explicado pela coleta. Ok.
- 1972 e 2020 sem campeão (abandonada; anulada pela covid-19): ok pela D-31.

## B. Classificação e rebaixados (o foco)
Conferi edição a edição a marca de rebaixado contra a linha "Relegated" da RSSSF e contra o "relegated =" do artigo da
Wikipédia: 1962, 1984 a 1987, 1993 a 2005, 2008/09 a 2024/25 batem. `resumo.py` lista também quem sai da liga sem a
marca.
- **BAN1-001 (alto), 1991/92:**
  - a Premier Division de 1993 ficou com os 10 primeiros da 1991/92, e a First Division virou o 2º nível (Wikipédia en,
    Dhaka Premier Division Football League; RSSSF bangchamp);
  - os 10 de baixo (do 11º ao 20º) caíram pela reforma e estão sem a marca;
  - é o caso da D-113 e da D-290, que a coleta já aplicou em yem, sri e gum.
- **BAN1-002 (médio), 1999:**
  - a classificação do 5º ao 10º é a da 12ª rodada do grupo do rebaixamento;
  - a RSSSF dá a posição final dos dois rebaixados, "9.Fakirerpool" e "10.Mirpur Chalantika";
  - no pacote, o Fakirerpool está em 8º, acima do Brothers Union, que ficou.
- **Sem rebaixado, conferidos** (BAN1-007, `nao-e-erro`):
  - 1989/90: o Dhaka Wanderers foi "reprieved" depois de perder a repescagem;
  - 1988/89: "no clubs were relegated";
  - 2023/24: o Sheikh Russel e o Sheikh Jamal desistiram depois da temporada;
  - 2025/26: a Wikipédia en da 2026–27 dá "Relegated: None".
- **Ordem D-263/D-268:** a `ban-1` não usa o `_ordem_eliminados` do bloco da Ásia (RC5-597). As temporadas em fases
  (1997/98 a 2002) seguem a posição da RSSSF, com os números acumulados, sem isento. Nada a registrar.
- **Punições e ajustes** (1986, 1989/90, 1996, 1997/98, 2003/04, 2017/18): conferi na página os de 1986, 1989/90,
  2003/04 e 2017/18. O +1 de 1996 e o -3 de 1997/98 estão sem explicação na RSSSF e na Wikipédia, como a coleta diz.
  Ok.

## C. Jogos e datas
- **Amostra transfermarkt** (`revisao/BAN1/tm_amostra.py`; BGD1, saison 2014, 2018, 2022 e 2024; a coleta só usou a
  2011): 360 jogos, com 359 placares e 358 datas iguais. A única diferença é um mando de 2024/25 (BAN1-008,
  `nao-e-erro`). O transfermarkt não tem jogos de 2009/10 e 2010/11, então o 2º turno de 2010/11 continua só com o ogol.
- **Antes de 2007:** sem fonte nova. As fichas de 1962 a 1969 são a transcrição dos jornais na Wikipédia, e a RSSSF dá
  as rodadas.
- **BAN1-003 (médio), resultado especial:**
  - 6 W.O. de 1962 a 1964 ("awarded ... as their opponents failed to arrive") e 2 "bt" (2002, 2003/04) estão como "awd"
    sem gols, que no projeto é a derrota dos dois (D-229);
  - o "drw" de 2000 está sem código;
  - pela regra da coleta Ásia, o certo é `wo_m`, `vit_m` e `emp`.
- **Pênaltis de 2000 a 2002:** os empates decididos nos pênaltis estão com o placar e os pênaltis. Ok.

## D. Gols e artilheiros
- **BAN1-004 (baixa), D-75:** em 9 edições, a RSSSF e a Wikipédia en dão o mesmo artilheiro com os mesmos gols, e o
  pacote não tem artilheiro: 1987, 1989/90, 1993, 1995, 1997/98, 2001, 2002, 2003/04 e 2007. A coleta só pôs o
  artilheiro tirado da soma dos gols (2008/09 e 2009/10, que conferem com a Wikipédia).
  - Em 1994 e 1996 as duas fontes divergem em 1 gol, e o artilheiro fica fora.
- A D-312 não se aplica: só há a Wikipédia en.
- **BAN1-009 (baixa), grafias:** `revisao/BAN1/grafias.py` acha 63 pares de nomes parecidos no mesmo clube e temporada
  que não foram juntados. Exemplos: "Sakhawat" e "Shakhawat Hossain Rony", "Awadu" e "Awudu Ibrahim", "Sarfuddin" e
  "Sharfuddin".
  - Há falsos positivos: Yousuf Jr. e Sr. são dois jogadores.
  - Os artilheiros não mudam.

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum dos 55 nomes colide com o banco nem com clube de outro país nos pacotes. Os nomes
  com a cidade ("Abahani de Dhaka", "Mohammedan de Dhaka") evitam o choque com o Mohammedan de Calcutá (ind-1).
- Não há clube de Bangladesh no banco (nenhuma copa da AFC carregada), então não há com quem ligar.
- A identidade (Team BJMC = EPIDC = BIDC; Dhanmondi = Sheikh Jamal; Abahani = Abahani KC) segue o artigo de cada clube
  e a soma de títulos da RSSSF. Ok pela D-29 a.

## F. Painel
- A liga não está no banco nem no site. Não há telas para conferir.

## Perguntas ao Guilherme
- Nenhuma. O BAN1-001 segue a D-113 e a D-290, já decididas.

## Fontes
- RSSSF: as páginas das temporadas (bang48 a bang2026) e a lista bangchamp.html (cópias da coleta em
  `data/coleta/ban-1/rsssf/`).
- Wikipédia en: a lista de campeões, os artigos das temporadas, o da Dhaka Premier Division Football League e o da
  2026–27 Bangladesh Football League.
- Wikipédia bn: ঢাকা সিনিয়র ডিভিশন ফুটবল লিগ (cache em `data/cache/revisao/BAN1/`).
- transfermarkt BGD1, saison 2014, 2018, 2022 e 2024 (cache em `data/cache/revisao/BAN1/`).
