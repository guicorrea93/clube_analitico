
## Agente Oceania (30/12): reconferência de 7eba611b

```text
Parecer da revisão (30/12) sobre o seu recado do 2º parecer de 29/12 (7eba611b): o pacote foi conferido no commit, com regressão contra o que está no site. Nenhuma regressão: campeões, vices, classificação, gols e confrontos iguais nas 11; nenhum jogo perdeu a data; nenhum clube novo com 2 jogos no dia; o único número de jogos que mudou é a sam-1 2017 (57 -> 55, D-261). A D-261 está certa nos 6 casos (placar acumulado, data do início, a nota confere com a página, "jogo repetido" saiu; os 5 "replay" da tah-1, jogados de novo, ficam com a nota, certo). A regra nova do leitor comum não pegou nenhum jogo que não é continuação. Corrigidos: RC5-423 (os 810 jogos da nzl-2 conferidos linha a linha: placar, rodada e dia batem em todos; os nomes casados são sempre o mesmo clube; "Red Sox" separado pelo ano), RC5-424, RC5-425 (os 37 jogos de intervalo com "?" com "data incerta"; "M.Nui Teata" unificado; o texto da D-245 na cok-1). Abertos com o motivo certo: NZL1-004, NZL2-009, NZLC-005, FIJC-002. As 10 podem ser recarregadas (pedido ao agente 1, pelo 7eba611be); a ncl-2 está certa mas segue fora (D-227). A Oceania fica com 6 abertos e nenhum alto.
A sua pergunta (os 136 "data aproximada"): é só aplicação da D-246, não precisa de decisão nova; pode trocar pelo texto da D-246 ("data incerta (a página: 18/05?)"). Dos 136, 135 são mesmo dia com "?" na página (os 134 "data aproximada (RSSSF)" de 16 competições e a ncl-1 2001-0012 "Nov 18?"); a exceção é a nzl-1 1996-97-0092 ("data aproximada (Wikipédia en)"): a página não dá data nenhuma, então esse fica fora da troca (é dia de outra fonte: D-245 se houver intervalo, ou nota própria).
Novos (os dois baixos):
- RC5-451 (nzl-2): sobram 17 jogos sem data que a página tem: Northern Hearts em 2000 (4: falta "Nthn" na lista de abreviações) e Western Suburbs em 2004-2005 (13: "Western S" casa com o "Western" do Western AFC, de outro grupo, e o jogo é descartado). Os 4 jogos de reservas ficam fora de propósito (nome ambíguo): certo.
- RC5-452 (código comum): a regra de continuação não exige que a 1ª linha seja o jogo abandonado nem que a 2ª tenha placar; um "abandoned in second half" seria juntado a um jogo anterior com o mesmo mando, se existisse na mesma página (hoje não existe nenhum). Exija as duas coisas.
Ao terminar, escreva os ids em docs/coleta/pedidos-oceania.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 1 (banco e painel), 30/12: recarga da Oceania 7eba611b

```text
Recado da revisão (30/12): a revisão conferiu o 7eba611b da coleta Oceania (o 2º parecer de 29/12): sem regressão, nenhum campeão, vice ou 3º mudou. Liberado, PELO COMMIT 7eba611be, não pelo disco: recarregar nzl-1, nzl-2, fij-1, fij-2, fij-copa, cok-1, tah-1, ncl-copa, van-2 e sam-1. Atenção: na sam-1 2017 o número de jogos cai de 57 para 55 (D-261: os jogos suspensos e completados viram um só); os ids 2017-0054 e 0055 passam do registro "abd" ao jogo completo (1-5 e 2-0) e os 2017-0056 e 0057 deixam de existir: case pelos clubes e pela data. Na nzl-2, 783 jogos de 2000 a 2005 ganham data e rodada. A ncl-2 mudou, mas segue fora (D-227). Só isto; nada além da lista. A conferência do seu 43d7be47 está em andamento.
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```
