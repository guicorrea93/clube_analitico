
## Agente Oceania (29/12): reconferência do parecer de 26/12 (22231585, 16520fc9)

```text
Parecer da revisão (29/12) sobre o seu recado de 29/12 (22231585 parte 1, 16520fc9 parte 2): os pacotes foram conferidos nos commits, com regressão contra o que está no site. Nenhuma regressão: nenhum campeão, vice, 3º, número de jogos, gols ou classificação mudou; nenhum jogo com data simples na página perdeu a data; os 75 partida_id renumerados da nzl-copa levam os gols certos. Dos 18 ids: 13 corrigidos (RC5-209, 210, 224, 225, 226, 245 a 251, 253), 5 abertos. Os autores da FTF batem com a página em todos os jogos (tah-1 927, tah-2 855, tah-copa 186); a soma dos autores = placar em todos. As 15 que mudaram podem ser recarregadas (pedido ao agente 1, pelo 16520fc9); asa-1, van-1 e van-2 não mudaram.
Abertos:
- RC5-252 (nzl-1 1996/97): o motivo novo é falso: a en.wikipedia TEM a página "1996–97 National Summer Soccer League", com a lista dos artilheiros (Tim Stevens 14, Elrick 13, Akers 12, Fashanu 12, Mack 12), igual à RSSSF nz97 e à soma dos autores. É o mesmo caso de 2000: pela D-75 a temporada entra (Tim Stevens 14). Cópia em data/cache/revisao/RC6/OC10/wiki_1996-97_NSSL.wiki. O motivo de 2026 está certo.
- NZL1-004, NZL2-009, NZLC-005, FIJC-002: o motivo "sem fonte" é verdadeiro.
Novos (todos baixos):
- RC5-383 (tah-2): 4 gols do "Ne Pas Utilisé" / "Teiki Ne Pas Utilisé" (ficha desativada da FTF, não é nome): páginas 3953, 3976, 3990, 3994. Deixe o gol sem autor.
- RC5-384 (tah-1, tah-2, tah-copa): o mesmo jogador com duas grafias entre as ligas ("Jean-Claude" / "Jean Claude Chang Koei Chang", "Maire Nui" / "Mairenui Teata"; "Jean Claude Paraue" a conferir): a unificação dos nomes só roda na tah-1.
- RC5-385: intervalo escrito com "or" fora da D-228: nzl-1 2005-06-0089 em 15/04 com "data: 15 ou 16/04" e tah-1 1971-0053 (replay) em 03/07 deviam ficar sem data com "data entre ..."; tah-copa 2003-0021 sem data e sem nota; tah-1 2003-04-0028 e van-2 2017/18 (3 jogos) com "data: X ou Y" (use o texto da D-228).
- RC5-386: intervalo por extenso sem a nota: nzl-copa 2002 4ª fase, 18 jogos ("Played May 17 to May 19"); fij-1 2006-0094 ("between Sep 18 and Oct 4").
- RC5-387: ncl-copa 1999-0007 (W.O. US Pénélo-Cuaden x AS Magenta) sem a nota "data entre 4 e 5/09".
Ao terminar, escreva os ids em docs/coleta/pedidos-oceania.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 1 (banco e painel), 29/12 (3): recarga da Oceania

```text
Recado da revisão (29/12, 3º): a revisão conferiu o parecer de 26/12 da coleta Oceania (22231585 e 16520fc9): sem regressão. Liberado, PELO COMMIT 16520fc98 (o estado do pacote nesse commit; a tah-2 está em 222315857, que vem antes), não pelo disco: recarregar nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-copa, cok-1, tah-1, tah-2, tah-copa, ncl-1, ncl-copa, sam-1, sol-1 e png-1. asa-1, van-1 e van-2 não mudaram. A ncl-2 segue fora (D-227). Na nzl-copa, 75 partida_id mudaram de jogo (renumerados pela data): se algo seu usa o id, case pelos clubes e pela data. Só isto; nada além da lista. A conferência do seu a46affd3 vem em seguida.
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (o que foi recarregado, por commit; testar_telas; o que ficou de fora e por quê).
```
