# Revisão — Campeonato Egípcio (`egy-1`)

Revisão da 4ª rodada (grupo AFA), 03/12/2026. Ids `EGY1-001` a `EGY1-009` (entrega em `achados_AFA.csv`).

**Resumo.** Campeões das 67 edições com título e os 6 "sem campeão" batem com a Wikipédia fr e en; o número de
títulos (Al-Ahly 45, Zamalek 15) confere. Dois rebaixamentos errados (1977/78 e 1993/94, linha da tabela não lida) e
um defeito sistemático de datas: 2.812 jogos de 16 edições com o ano trocado. Achados: 2 altos, 3 médios, 4 baixos.

## A. Edições e títulos
- Conferido: 73 edições; campeão de todas contra a lista da Wikipédia fr (Palmarès, fonte que a coleta não usou) e a
  en; vice das 67 contra a lista en e o 2º do artigo de cada temporada na fr. Temporadas não disputadas (1951/52,
  1967/68 a 1970/71) e não terminadas (1954/55, 1971/72, 1973/74, 1989/90, 2011/12, 2012/13) iguais à fr
  ("non disputé", "arrêté", "annulées").
- Resultado: ok. W.O. e jogos dados entre Al-Ahly e Zamalek conferidos no pacote: 1998/99 (2-0, Zamalek saiu de
  campo), 2019/20 (2-0, Zamalek não jogou; Zamalek -3 na tabela), 2023/24 e 2024/25 (3-0 para o Zamalek, Al-Ahly não
  jogou) com `awd` e o motivo.
- Fontes: https://fr.wikipedia.org/wiki/Championnat_d%27%C3%89gypte_de_football (Palmarès);
  https://en.wikipedia.org/wiki/Egyptian_Premier_League.

## B. Classificação
- Conferido: 67 edições contra a tabela do artigo da temporada na fr (925 linhas): 35 edições idênticas; nas outras,
  139 linhas diferem quase sempre em 1 gol (a fr e a RSSSF vêm do mesmo autor, Tarek Said). Checagens internas
  (pontos = V×pv + E + ajuste; J = V+E+D; ordem): sem erro de conta.
- Achados: **EGY1-002** (1977/78: Factory 36 em 14º, "calculada", sem rebaixamento; a RSSSF e a fr dão 13º, 15 pts,
  rebaixado) e **EGY1-003** (1993/94: El-Merreikh de Port Said em 14º sem rebaixamento; RSSSF e fr: 13º, rebaixado).
  Causa: a linha da tabela não é lida (nome com número; linha que soma 25 jogos).
- Recado item 7, 1974/75 (Plastic x Suez): a fr dá os mesmos números da RSSSF (Plastic 10-8-16, Suez 7-14-13); o
  pacote usa os do ogol. É a mesma linhagem de fonte: não conclusivo.

## C. Jogos
- Totais: pacote 11.574 = banco 11.574; painel 11.573 (1 abandonado sem placar). Arquivo local = site.
- Placares: Wikipédia fr (tabelas de confrontos de 2009/10, 2010/11, 2011/12, 2015/16, 2016/17, 2017/18, 2025/26):
  1.633 de 1.701 iguais (o resto é nome mal ligado em 2025/26 e mando trocado). Transfermarkt (calendário completo):
  2000/01, 2005/06, 2010/11, 2015/16, 2020/21, 2024/25 — 1.311 jogos casados, 1.298 placares iguais (**EGY1-008**).
- Datas: **EGY1-001** — o transfermarkt mostra só o ANO diferente em 258 de 306 jogos (2015/16), 277 de 306
  (2020/21), 108 de 153 (2024/25) e 89 de 156 (2005/06). Causa na RSSSF: jogo adiado listado depois de janeiro faz o
  leitor avançar o ano de novo; o `alg-1` e todas as ligas seguintes já têm o acerto (`_acerta_anos`), o `egy-1` não.
- Varredura: 8 casos "clube com 2 jogos no mesmo dia" (1991/92, 1996/97, 1997/98, 2002/03, 2023/24): o de 2002/03
  (Aswan com 3 jogos em 2004-05-23) é o mesmo defeito do ano. Nota da RSSSF no campo de autores: **EGY1-007**.
- Não deu: de 1964/65 a 1996/97 os jogos vêm só do ogol e não achei fonte independente (o transfermarkt devolve a
  temporada atual para 1995; a fr não tem tabela de confrontos). Recado item 7 (1991/92 Damanhour x Zamalek, Sohag,
  Al-Shourta de 1975/76) não conferido.

## D. Artilheiros
- **EGY1-005**: nas 6 edições com dois artilheiros empatados (1948/49, 1976/77, 1993/94, 1994/95, 2008/09, 2010/11) o
  pacote só tem o primeiro (a linha de continuação do rowspan da lista en é ignorada). Outros 8 conferidos contra a
  fr: iguais.

## E. Clubes e escudos
- 74 clubes, nenhum nome repetido em outro país do banco (Al-Ahly puro x Al-Ahli de Jeddah, Shabab Al-Ahli e os
  Al-Ahli do Sudão; El-Merreikh de Port Said x Al-Merreikh; Al-Ittihad de Alexandria x Al-Ittihad). País EGY, CAF.
- Escudos: folha de contato com os 64 que existem, todos certos; 10 sem escudo (**EGY1-009**).

## F. Painel
- Telas no site (Chrome sem janela): História/Pódio, Resumo e Classificação de 2011/12, Classificação de 1974/75,
  Jogos de 2015/16 (datas de 2016-2017 visíveis), Resumo de 2024/25, Por clube Al-Ahly. Sem erro de JavaScript.
- **EGY1-004**: temporadas sem título (1989/90, 2011/12, 2012/13) dão vice e 3º no Pódio por clube (Al-Ahly com
  vice em 11/12; Zamalek em 89/90 e 12/13). **EGY1-006**: 1954/55, 1971/72 e 1973/74 não aparecem no painel.
- Já registrados antes (não repetidos): jogos sem placar fora do painel (PN4-014).

## Perguntas ao Guilherme
- D-AFA-03 (fontes da Wikipédia fr para preencher buracos) vale também aqui, se um dia houver fonte para 1964-1997.

Scripts: `revisao/AFA/` (campeoes_fr.py, comparar_tabelas_fr.py, matrizes_fr.py, transfermarkt.py, datas_fora.py,
checar_pacote.py, pacote_banco_painel.py, telas.py, folha_escudos.py).
