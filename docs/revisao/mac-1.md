# Revisão: Campeonato Macaense (`mac-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS26 (prefixo `MAC1`). Revisei o pacote **do commit 57000bc0** (30/12,
"mac-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`. O disco é igual ao commit. A liga não está
no banco nem no site.

Achados com prefixo `MAC1`: 9 no total.
- 4 médios, 3 baixos abertos e 2 `nao-e-erro`. Nenhum alto.
- Nenhuma pergunta nova: os readmitidos dependem da LAO1-D1.

**Resumo.**
- **O que está certo:**
  - os 41 campeões e o não oficial de 2020 (D-10);
  - o rebaixamento: as 37 marcas batem com a página;
  - as tabelas: a Wikipédia zh, com a tabela da federação, bate em 114 de 118 linhas (2015 a 2026).
- **Problemas:**
  - 24 jogos "bt/lt/drw" sem código;
  - 3 vitórias sem gols de 2006 gravadas como W.O.;
  - a 9ª rodada de 2018 com o mês errado (5 jogos), como a RSSSF;
  - o -3 sem causa do Sporting em 2024, que a tabela da federação desmente;
  - 2003/04 sem linha na classificação.
- **Pode subir pelo 57000bc0:** sim. Os médios são de código de resultado, data e pontos; não mudam campeão, vice, ordem
  nem rebaixados.

## A. Edições e títulos
- **Campeões:** os 41 de 1984/85 a 2026 batem com a lista da RSSSF e com a da Wikipédia zh ("歷屆冠軍").
  - 1993/94 (Negro Rubro x Lam Pak da pt e da zh) é decisão do Guilherme de 23/12.
  - Os números do campeão na lista zh batem de 2005 a 2026 (a zh erra os pontos de 2023).
  - 2020 entra como não oficial, sem título.
  - https://www.rsssf.org/tablesm/macaochamp.html ; https://zh.wikipedia.org/wiki/澳門甲組足球聯賽
- **Vices:** o 2º da tabela da RSSSF.
  - A zh confirma 2016, 2018 e de 2021 a 2026.
  - 2003/04 (Polícia) é a Wikipédia pt, "a confirmar".

## B. Classificação e rebaixados
- **Wikipédia zh** (`revisao/MAC1/comparar_zh.py`; tabelas com a fonte macaufa.com, que a coleta não usou): 114 de 118
  linhas iguais (MAC1-007, `nao-e-erro`). As 4 que não batem:
  - 2015 Casa de Portugal e Lai Chi: um gol, e a RSSSF e o ogol batem entre si;
  - 2017 Benfica e Polícia: o erro da en, já explicado.
- **MAC1-003 (média):** 2024 Sporting de Macau com -3 sem causa (a RSSSF dá 9 para 3-3-11). A tabela zh do grupo do
  rebaixamento, com o PDF da federação, e a en dão 12.
  - O "fechado por falta de prova" não vale: tirar o ajuste.
  - A ordem não muda.
- **Rebaixamento, edição a edição** (MAC1-008, `nao-e-erro`):
  - as 37 marcas de 1999/00 a 2026 batem com a página;
  - as saídas sem marca têm a frase da página (desistências; 2013 "no clubs were relegated"; 2024 Sporting "reprieved";
    2020 sem queda).
- **MAC1-006 (baixa):** 2005 Kuan Tai e 2007/08 MFA Development caíram na tabela e ficaram; estão sem marca, com nota
  (D-18 d). Dependem da LAO1-D1.
- **MAC1-005 (baixa):** 2002/03 Hoi Fan e Kuan Tai rebaixados só na observação (a classificação tem só os 2 primeiros).
- **MAC1-004 (baixa):** 2003/04 não tem nenhuma linha na classificação, mas o texto diz "fica só com o campeão e o vice".
- **Ordem:** código próprio (não o bloco, RC5-597). Em 2024 e 2025, o grupo do título acima do do rebaixamento (fase
  alcançada); nada muda.

## C. Jogos e datas
- **MAC1-001 (média):** 24 jogos de 2001/02 a 2003/04 com os gols vazios e sem código.
  - O vencedor ou o empate está só no texto.
  - A regra comum (RC5-084, nmi-1) é `vit_m`/`vit_v`/`emp`, que o painel mostra; sem o código, o jogo aparece sem
    resultado.
- **MAC1-002 (média):** 2006: Kin Chong x Vá Luen, MFA Development x Vá Luen e Heng Tai x Kuan Tai estão como "awd"
  (W.O.).
  - A página dá "lt"/"bt", e "[*16] w/o goals" quer dizer "sem os gols", não walkover.
  - É o defeito conhecido "bt/lt gravado como W.O.".
- **MAC1-009 (média):** a 9ª rodada de 2018 está com o mês errado.
  - A RSSSF dá "[May 13]", "[May 14]" e "[Mar 15]", entre a 8ª (6 a 8/04) e a 10ª (27/04).
  - As caixas de jogo da Wikipédia en, cada uma com o relatório da federação, dão 13, 14 e 15/04; o ogol dá 14/04.
  - 5 jogos; daí os 4 "dois jogos em dias seguidos" da varredura de datas.
- **Caixas de jogo da Wikipédia en** (`revisao/MAC1/datas_caixas.py`; 2014, 2015, 2016 e 2018): 341 jogos casados.
  - Os placares batem.
  - A data bate em 335; o 2014-0047 é D-259, e os outros 5 são a MAC1-009.
- **Datas** (`datas.py`): nenhuma fora do ano.
- **Fonte de jogos fora da Wikipédia:** nenhuma.
  - O transfermarkt não tem Macau.
  - Os placares de 2014 a 2018 a coleta já conferiu com as caixas da en.
  - A zh tem as matrizes de 2024 a 2026 com a federação, mas não conferi jogo a jogo: as tabelas batem.

## D. Autores e artilheiros
- Os 2 artilheiros (2001/02 Beto; 2021 Carlos Leonel) têm a RSSSF e a en.
- 2019 tem dois empatados com 19 na zh (Diego, Gomes) e nenhuma 2ª fonte: fica sem.

## E. Clubes
- Nenhum nome coincide com clube do banco ou de outro pacote. Nas duplas mais arriscadas, o nome já traz "de Macau"
  (Benfica, Sporting, Porto).
- As identidades da D-29 a (Must IPO = Chao Pak Kei; MFA Development; Ka I) seguem a RSSSF e a zh.

## Perguntas ao Guilherme
Nenhuma nova. Os readmitidos de 2005 e 2007/08 esperam a LAO1-D1 (`decisoes_LAO1.md`).

## Arquivos
- `revisao/MAC1/`: `comparar_zh.py`, `comparar_zh.txt`, `datas_caixas.py`, `datas_caixas.txt`, `varredura.txt`,
  `datas.txt`, `clubes_banco.txt`.
- Os outros scripts estão em `revisao/BRU1/`.
- Cache: `data/cache/revisao/MAC1/` (Wikipédia zh: a lista e 11 temporadas).
