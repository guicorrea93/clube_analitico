# Revisão: Campeonato Dinamarquês (`den-1`)

Data: 03/12/2026 (4ª rodada). Revisor: grupo EUD. Achados com prefixo `DEN1`.

**Resumo.** Títulos certos (112 campeões e 112 vices iguais à da.wikipedia) e placares muito bons (731 de 733 contra o
haslund.info; todos os da fase regular contra o transfermarkt). Erros: três jogos anulados pela DBU (1951/52 e 1965) com placar
inventado, e 24 artilheiros de clubes de Copenhague no ar como "Copenhague" (FC København, de 1992). Uma decisão de identidade
(clubes de base x overbygninger).

## Pacote x banco x painel
- 112 edições, 14.016 jogos, 72 clubes nos três; site igual ao local (md5). Campeão, vice, jogos e clubes por edição iguais.
- Nenhum clube com jogos fora da classificação; os play-offs (europeu e de rebaixamento) só têm clubes da Superliga. País
  Dinamarca (DEN) certo.

## A. Edições e títulos
- da.wikipedia (Danmarksmesterskab): 112 campeões iguais, 112 vices iguais, 98 terceiros iguais (2 só de nome: "B1903", "Farum BK").
  1914/15 e 1927/28 fora (decisão de 25/11). Fonte: https://da.wikipedia.org/wiki/Danmarksmesterskab_(fodbold)

## B. Classificação
- haslund.info, 8 temporadas (1945/46, 1951/52, 1960, 1965, 1970, 1975, 1983, 1988): 102 linhas, 97 iguais; as 5 diferentes são
  dos jogos anulados (**DEN1-001**). Rebaixados: nenhum erro (a única saída sem queda, B 1903 em 1991/92, está explicada).
- 1991/92-1994/95: grupo final com metade dos pontos, em `ajuste_pontos` (a ficha lista isso como "punições", só texto).
- Não conferido: a ordem do 7º ao 14º de 2016/17 a 2019/20.

## C. Jogos
- haslund.info (fonte nova, com data): 733 jogos das 8 temporadas, 731 iguais (os 2 são os anulados). O pacote não tem nenhuma
  data até 1990, e o haslund tem todas (**DEN1-004**).
- transfermarkt, 1991, 1993/94, 2005/06, 2006/07, 2016/17, 2022/23: todos os placares da fase regular iguais; datas com 1 dia de
  diferença em 8 jogos (1993/94 e 2005/06). Os grupos finais não estão no transfermarkt.
- Varredura: só "fase fora de ordem" dos grupos finais simultâneos (normal) e "pódio x final" pelo play-off europeu (normal).
- Não deu: 1912/13-1944/45 (só tabelas e mata-mata; sem fonte de jogos em lote).

## D. Gols e artilheiros
- 71 temporadas contra a da.wikipedia: 46 iguais. **DEN1-002** (media, no ar): "Copenhague" em 22 temporadas de 1936/37 a 1989
  para artilheiros de KB, B 1903, B 93, Frem e AB, e OB em 1963 (era B 1909) — a RSSSF escreve "Frem Kobenhavn", "B 1909 Odense".
  **DEN1-003**: faltam 11 temporadas que a da.wikipedia tem; 1956/57, 1989 e 2013/14 em dúvida.

## E. Clubes e escudos
- 72 clubes, nenhum nome repetido no banco. **DEN1-006** (decisão): B 1901/Nykøbing FC, Horsens fS/AC Horsens, Haderslev/SønderjyskE
  e Helsingør IF/FC Helsingør juntos, mas KB, B 1903 e FC København separados.
- Escudos: folha de todos; os 33 que existem estão certos; 39 faltam, entre eles o KB (15 títulos) (**DEN1-005**).

## F. Telas no site
- Pódio, Classificação 1965 e 1991/92, Artilharia 1965 (mostra "Per Petersen · Copenhague", DEN1-002): sem erro de tela.

## Perguntas ao Guilherme
- DEN1-006: separar os clubes de base das overbygninger (como já é o FC København)? Recomendação: separar.
