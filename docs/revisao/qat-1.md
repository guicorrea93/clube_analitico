# Revisão: Campeonato Catariano (`qat-1`)

Data: 26/12/2026 (1ª revisão). Revisor: grupo QAT1. Revisei o pacote **do commit 084313d39** (26/12, "D-246: data incerta
no Al-Ahli 4-2 Al-Rayyan de 2000/01"), lido por `git show` e não do disco. O disco é igual ao commit.

Achados com prefixo `QAT1`: 16 no total.
- 1 alto, 7 médios, 6 baixos abertos e 2 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (QAT1-D1).

**Resumo.**
- **O que está certo:** os 62 campeões e os 36 vices. Os placares batem em 1.566 dos 1.574 jogos comparados com a
  Wikipédia en, e onde não batem o pacote está certo. A identidade dos clubes está certa.
- **Problemas:**
  - falta 1 rebaixado: o Al-Markhiya em 2023/24, que perdeu o playoff contra a 2ª divisão;
  - um awd caiu no jogo errado em 2003/04;
  - os artilheiros de 2002/03 e 2005/06 vêm de uma soma que separa as grafias do mesmo jogador na RSSSF;
  - erros pequenos de leitura: "[later]", nomes com bytes do cp1252, autores sem minuto e uma observação misturada.
- **Recarga:** o pacote é muito melhor que o site e não tem regressão. Pode ser recarregado pelo 084313d39. O alto
  QAT1-001 já está no ar hoje e continua até a coleta corrigir.

## O site hoje e o que muda com o pacote de 084313d39
`revisao/QAT1/pacote_banco_site.py` (saída `.txt`) compara o pacote com o banco local, e o banco local com o site.
https://clubeanalitico.pages.dev/dados/qat-1.js é igual a `painel/dados/qat-1.js`. A qat-1 está em LIBERADAS.

**O que não muda.** O site e o pacote são iguais em:
- edições (62) e jogos (3.606);
- classificação: as 398 linhas;
- campeões e vices.

**O que o site mostra hoje** é a carga de antes das pendências de fonte (25/12) e da correção da hora (17/12):
- **gols com autor:** 1.950, só os da RSSSF de 1996/97 a 2005/06. No pacote são 8.732, com os 6.782 do transfermarkt de
  2011/12 a 2025/26;
- **artilheiros:** 5 linhas em 4 edições (a soma de 2002/03 a 2005/06). No pacote são 51 linhas em 44 edições;
- **hora:** a hora de Brasília do ogol. No pacote, a hora do Catar muda em 2.323 jogos;
- **datas:**
  - os 76 jogos de rodadas de vários dias (1996/97, 1998/99 e 1999/00) aparecem com o 1º dia. No pacote ficam sem data,
    com "data entre ..." (D-228);
  - 61 datas de 2010/11 são as do ogol. No pacote são as do qsl.qa;
  - 1 data de 2011/12 muda;
- **2011/12:** o site tem Umm Salal x Al-Ahli com o mando do ogol. No pacote fica Al-Ahli 3-1 Umm Salal;
- **observações:** as de 22 edições mudam (autores, artilheiros, D-228, D-246).

**No ar e errado, também no pacote:**
- QAT1-001: 2023/24, falta o rebaixado (alto);
- QAT1-002: 2003/04, o awd está no jogo errado;
- QAT1-003: 2002/03, o artilheiro é o Akwa 12;
- QAT1-004: 2005/06, o empate de artilheiros;
- QAT1-005: grafias do mesmo jogador separadas (no site, a artilharia por clube divide o jogador);
- QAT1-006: nomes com bytes de controle;
- QAT1-007: data herdada;
- QAT1-008: mando;
- QAT1-009: data do ogol.

## A. Edições e títulos
- **Campeões:** os 62, de 1963/64 a 2025/26, batem com a lista da Wikipédia ar (دوري نجوم قطر, "سجل البطولة"). Os 18 de
  2008/09 em diante batem também com o qsl.qa. A lista da Wikipédia en e a da ar copiam a da RSSSF, então não são
  independentes nos anos antigos; para esses anos não achei outra fonte.
- **Não oficiais:** de 1963/64 a 1971/72, só o campeão e com aviso (escopo de 02/12). O site mostra 18 títulos do Al-Sadd,
  sem o de 1971/72.
- **Al-Oruba:** separado do Qatar SC pela D-29 a. A Wikipédia en e a ar dão os 5 títulos dele ao Qatar SC. Não reabro.
- **1974/75:** sem campeonato e sem edição (RSSSF e ar: "لم تقم"). Nenhuma edição foi abandonada ou ficou sem campeão,
  então a D-31 não se aplica. Não há título dividido.
- **Vices (36):** batem com a tabela da Wikipédia en em todas as temporadas que têm tabela (1983/84 e de 2000/01 a
  2022/23) e com a tabela do qsl.qa de 2008/09 a 2025/26. De 1979/80 a 1997/98 só a RSSSF tem tabela: a en e a ar copiam
  dela.
- **Desempates:** o de 1979/80 (Al-Sadd 1-0 Al-Arabi) bate com a Wikipédia ar. O de 2010/11 está certo.

## B. Classificação final, rebaixados e acessos
**Amostra: Wikipédia en.** `revisao/QAT1/comparar_enwiki.py` compara com as tabelas "Sports table" da Wikipédia en, de
2000/01 a 2022/23: 264 linhas, 225 iguais. As 39 diferentes têm explicação:
- a en tem números errados;
- a "status" da en não marca o rebaixado;
- a ordem da en é a de antes do desempate de 2010/11.

**Amostra: qsl.qa.** `revisao/QAT1/comparar_qsl.py` compara com a tabela do qsl.qa, de 2008/09 a 2025/26: 222 linhas, 209
iguais. As 13 diferentes são:
- diferenças de 1 gol na tabela do qsl.qa;
- 2009/10: o qsl.qa não conta o Al-Arabi 3-0 Qatar SC "awd", e o 3º muda;
- 2010/11: a ordem de antes do desempate.

Tudo isso está em QAT1-015 (`nao-e-erro`).

**Rebaixados (30)**, conferidos com o infobox da en (2007/08 em diante), com as linhas "NB:" da RSSSF e com a lista de quem
sai e entra de um ano para o outro:
- **QAT1-001 (alta, no ar):** 2023/24, o Al-Markhiya perdeu o playoff (RSSSF qat2024: "Markheya relegated") e não está
  marcado. É a única temporada de 2017/18 a 2025/26 em que o 11º caiu.
- O resto está certo: 2012/13 sem queda (liga ampliada), 2016/17 com três quedas, 1999/00 com o Al-Shamal salvo no playoff.

**D-02:** só 1979/80 e 2010/11 têm mais de uma fase, as duas com um jogo de desempate. Está certo.

**Ajustes de pontos:**
- 1997/98 Al-Gharafa -3 e 2002/03 Qatar SC -1: batem com as tabelas (a ar dá 34 para 10-5-3).
- **QAT1-013 (baixa):** 1995/96, a tabela da RSSSF tem 71 dos 72 jogos (o Al-Gharafa e o Al-Ahli somam 15 com 16 jogos) e
  dá +1 ao Al-Khor. É limite da fonte e precisa de uma nota.

## C. Jogos
**Varredura.** `revisao/QAT1/varredura_pacote.py`, cópia do LCA1, lendo o pacote extraído (saída `varredura.txt`). Achou:
- "na classificação sem jogar" e "fase sem jogos" nas edições sem jogos (esperado);
- "mesmo mando repetido" (262), quase todos dos três turnos de 2004/05 a 2008/09 (esperado);
- 2 linhas "V+E+D != jogos" em 1995/96 (QAT1-013).

Não achou clube com 2 jogos no mesmo dia, jogo repetido nem data fora da temporada.

**Placares e mandos.** `revisao/QAT1/comparar_matriz.py` compara com as matrizes da Wikipédia en, de 2009/10 a 2012/13 e de
2018/19 a 2025/26:
- 1.574 jogos: 1.566 iguais, 2 "awd" (a en dá o placar de campo) e 8 diferentes;
- nos 8 diferentes, o pacote é igual à RSSSF ou ao qsl.qa (QAT1-016, `nao-e-erro`);
- **QAT1-008 (média):** 2009/10, o Al-Sailiya é mandante nos dois jogos com o Al-Kharaitiyat. A RSSSF dá o Al-Kharaitiyat
  mandante em 20/02/2010.

**Anos 2000.** De 1996/97 a 2007/08 não há fonte independente dos jogos. A en e a ar copiam a tabela da RSSSF, e a ESPN, o
ogol e o transfermarkt não cobrem esses anos. A conferência ficou na leitura da própria página:
- **QAT1-002 (média):** 2003/04, o 2-0 de 17/10/2003 virou 3-0 "awd" com a nota do jogo de 05/02/2004. Em
  `importar.py`, o alvo do awd é o 1º jogo do par, sem olhar a data. Com o 2-0, a tabela de 2003/04 fecha com a RSSSF e a
  en.
- **QAT1-007 (média):** 1999/00, o Al-Rayyan 1-1 Al-Gharafa está marcado "[later]" na página e herdou 19/11/1999.
- **QAT1-014 (baixa):** 2017/18, uma observação de awd ficou com o texto do jogo de baixo.

**Datas.**
- **D-228:** os 76 jogos sem data estão todos sob um cabeçalho de intervalo na página (1996/97 rodada 10; 1998/99 rodadas
  1 a 9; 1999/00 rodadas 2 a 10 e 14). Nenhum jogo de data simples perdeu a data: banco x pacote só muda nesses 76, nas 61
  de 2010/11 e em 1 de 2011/12.
- **D-245:** não há caso (nenhuma fonte independente tem o dia).
- **D-246:** o Al-Ahli 4-2 Al-Rayyan ("[Jan 2?]") está certo. O "[date?]" de 2001/02 ficou sem data, como deve.

**2010/11 x qsl.qa** (`revisao/QAT1/hora_qsl.py`):
- placares 133/133 e datas 128/133 (as 5 da regra "jogo adiado");
- amostra do transfermarkt, que tem só 14 jogos de 2010/11 (`datas_tm2010.py`): 14/14 placares e 11/14 datas;
- **QAT1-009 (média):** o Al-Ahli 1-7 Al-Gharafa foi adiado para 14/11/2010 (qsl.qa e transfermarkt), e o pacote ficou com
  a data da rodada no ogol;
- em 2 jogos o qsl.qa e o transfermarkt discordam por 1 ou 2 dias, sem decisão possível.

**QAT1-011 (baixa):** em 2010/11 e 2011/12, o qsl.qa tem a hora e o estádio de todos os jogos, que a coleta já baixou. O
pacote tem 145 jogos sem hora e 18 com hora diferente, entre eles 23:00 e 23:30.

## D. Gols e artilheiros
**Autores (8.732).**
- Em todos os 2.632 jogos com autor, a soma por clube é igual ao placar. Os gols são todos de clubes que jogaram, os
  minutos estão entre 1 e 130, e nenhum jogo "awd" tem autor.
- Os gols contra (184) ficam com o clube que ganhou o gol.

**Amostra x qsl.qa.** `revisao/QAT1/autores_qsl.py` compara a soma do transfermarkt com os 20 artilheiros do qsl.qa em cada
temporada, de 2011/12 a 2025/26: 280 jogadores-temporada. 219 dão o mesmo número, 44 diferem em 1 e 17 em mais de 1 (alguns
são casamentos errados de nome). Os 20 sem par são grafias diferentes.

**Problemas:**
- **QAT1-005 (média):** a RSSSF escreve o mesmo jogador de vários jeitos, e o pacote guarda as grafias separadas: 200
  pares no mesmo clube (`revisao/QAT1/variantes_nomes.txt`).
- **QAT1-006 (baixa):** 26 gols com 0x92, 0x93 ou 0x94 no nome.
- **QAT1-012 (baixa):** 1996/97, 17 gols de 7 jogos sem minuto ficaram só no gols_texto.

**Artilheiros** (51 linhas, 44 edições; D-75):
- **De 1972/73 a 2001/02:** os 22 batem entre a RSSSF `qattops` e a Wikipédia en. A en antiga copia a RSSSF.
- **2003/04:** Batistuta 25 está certo (qattops, en e soma).
- **QAT1-003 (média):** 2002/03, o certo é Rachid Rouki 15, e não Akwa 12. A qattops e a en dizem isso, e a soma dá 15
  juntando "Rouki", "Roki" e "Rouky".
- **QAT1-004 (média):** 2005/06, juntando as grafias a soma dá Súria 20 sozinho, e a en dá Tenorio 21. Nenhuma fonte
  confere com outra, então pela D-75 fica sem artilheiro.
- **De 2008/09 a 2025/26:** o nome bate com a Wikipédia en nos 18. O número diverge em 2011/12 e 2012/13 (o qsl.qa dá
  +1, contra a en e o transfermarkt) e em 2021/22. Ver QAT1-010 e a pergunta QAT1-D1.
- 2016/17: a soma do transfermarkt dá o Bounedjah empatado com 24. O qsl.qa e a en dão 23, então está certo.

**Cartões:** não há (o transfermarkt só tem os vermelhos).

## E. Clubes
- **Nomes:** os 20 nomes são únicos no banco. Al-Arabi de Doha e Al-Arabi de Unaizah (KSA) estão separados, e não há
  homônimo juntado.
- **Identidades:** conferidas com os artigos dos clubes (D-29 a):
  - Al-Duhail = Lekhwiya. O El Jaish, absorvido em 2017, fica à parte;
  - Qatar SC = Al-Esteqlal (a Wikipédia ar dá "الاستقلال" em 1972/73 e 1976/77);
  - Al-Gharafa = Al-Ittihad, Al-Khor = Al-Taawun, Al-Markhiya = Al-Ittifaq;
  - Al-Sailiya = Al-Qadsiyah (1995; a RSSSF dá "Promoted: Al-Qadisiya" em 2002/03);
  - Al-Rayyan nasceu em 1967 da fusão com o Al-Nusoor, e o Al-Arabi das trocas de nome Shabab Al-Sharq, Al-Tahrir e
    Al-Wehda. Esses nomes não aparecem em nenhuma temporada do pacote.
- **Escudos:** olhei os 12 da classificação de 2023/24 no site, e estão plausíveis. Al-Maref e Al-Oruba não têm escudo.

## F. Painel
- **Telas no site** (Chrome sem janela): Classificação de 2023/24 e Pódio. Mostram os mesmos números do banco.
- **Artilharia por clube:** o site divide o jogador pelas grafias (QAT1-005).

## Perguntas ao Guilherme
- **QAT1-D1:** artilheiro com o nome confirmado e o número de gols de uma fonte só (2011/12, 2012/13, 2004/05, 2021/22).
  Fica o número da lista oficial ou da soma, com as outras fontes na nota (A, recomendada), ou o número em que duas fontes
  concordam (B)? Está em `decisoes_QAT1.md`.

## Fontes
- https://ar.wikipedia.org/wiki/دوري_نجوم_قطر
- https://en.wikipedia.org/wiki/<ano>_Qatar_Stars_League, de 1972–73 a 2025–26
- https://www.rsssf.org/tablesq/ (qatNN.html, qattops.html)
- qsl.qa: o arquivo das temporadas que a coleta baixou, em `data/coleta/qat-1/qsl/`; a coleta usou só o campeão, o vice
  e os artilheiros
- https://www.transfermarkt.com/qatar-stars-league/gesamtspielplan/wettbewerb/QSL/saison_id/2010
- Cache em `data/cache/revisao/QAT1/`. Scripts e saídas em `revisao/QAT1/`.
