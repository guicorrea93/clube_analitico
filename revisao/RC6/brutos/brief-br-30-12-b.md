# Reconferência Brasil (30/12/2026, 2ª): o parecer de 30/12 (627db01fc, 17483fc10, 8e11eb4a8)

Siga o roteiro projeto/revisao/RC6/brutos/brief-br-29-12-b.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste (disco quase cheio).

- **Pacote no commit 8e11eb4a8** (`git show 8e11eb4a8:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco (o HEAD local
  diverge do GitHub; leia sempre do commit).
- **Base da regressão = o que está no site:** f0a64d701 para as 22 recarregadas em 30/12 (ac, al, ap, ce, df, es, go, ms, mt, pb,
  pe, pi, pr, rj, ro, rr, sp, to, bra-sp-2, bra-serie-c, bra-serie-d, bra-copa-do-brasil); 6121ddd97 para am, ba, ma, mg, pa, rs,
  sc, se; dfd9b513 para rn. Compare também TODAS com f0a64d701 (o que a revisão viu em 30/12), para separar o que é novo.
- O que a coleta diz ter feito: o fim de docs/coleta/pedidos.md, seções "Parecer da revisão de 30/12 (Brasil): parte 1", "parte 2"
  e "parte 3". O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção "Agente 2, coleta Brasil (30/12)". Decisões:
  D-01 a D-293; em especial D-02, D-74, D-247, D-262, D-263, D-266 (sem-prova), D-268 (o isento), D-269 (SC 2015), D-270 (TO
  2003), D-292 (a D-268 também quando as fases em comum são só mata-mata).
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (situação corrigido, aberto, nao-e-erro ou sem-prova,
  com a prova) e novos_<G>.csv (e decisoes_<G>.md só se houver escolha do Guilherme).
- Campeões: nenhum pode mudar. Vices: nenhum pode mudar neste parecer. Todo 3º e todo rebaixado que mudou contra o site tem de ter
  id ou decisão: liste-os.

## Grupos
- **BR26 (jogos, ids e textos, todas as 27 e as nacionais):** RC5-481 (a lista de partida_id: a coleta dá 1.403 contra a base
  ANTIGA; refaça a lista contra o site de HOJE (a base acima), liga por liga e edição, contando mandante, visitante ou data; ela é o
  que o agente 1 vai usar), RC5-436 (RN 2018: Santa Cruz 3-0 América em 09/02/2018, pelo Futebol Nacional), RC5-432 (MA
  1996-0004: o "Round 2" saiu da nota), RC5-486 ("[missing dates and results]" fora dos autores: AP 1975, AC 1957), RC5-429 (a
  coleta pede "sem-prova" pela D-266 para os 20 autores com letra perdida: GO 2001 16, RJ 2003 3, BA 1; veja se procurou de verdade
  em outra fonte: ogol, Futebol Nacional, imprensa; se sim, sem-prova). Regressão de jogos em todas: jogos que entraram ou saíram
  (a coleta lista novos e sumidos por liga), placares e datas mudados, nenhum jogo certo sumido, nenhum clube com 2 jogos no dia
  novo; e o SC 2022 (RC5-489): os colchetes de autores fechados não engoliram outros títulos nem autores.
- **BR27 (a ordem: D-268 e os outros casos, todas as 27):** RC5-487 (D-268: AM 2002, MG 1999 e 2000, PA 2003, RN 2013, RS 1978,
  2000, 2001 e 2002, SE 2002: a coleta diz "todos como o site"; e a regra dela: "as fases da mesma ordem somam (os dois turnos)";
  "quem caiu no mata-mata fica pela campanha" (PE 2014 Salgueiro): confira com a D-268 e a D-292), RC5-488 (BA 1997 Juazeiro 3º;
  PR 1993 o -5 do Paranavaí), RC5-489 (SC 2022 Concórdia 3º), RC5-480 (MA 1974 Sampaio 3º), RC5-478 (PE 2020: Petrolina e Decisão
  rebaixados, Sport 7º, Vitória das Tabocas 8º; RS 1996 e PR 1965; "o torneio de rebaixamento comum é a última fase de liga do
  nível": confira), RC5-485 (SE 2017 Frei Paulistano 6º), RC5-491 (ES 1977: Santo Antônio 7º, Vitória 8º; III de Maio 11º,
  Caxias 12º), RC5-492 (MG 1956: Siderúrgica 3º, Democrata-SL 4º), RC5-430 (D-269: SC 2015 Marcílio Dias e Guarani de Palhoça
  rebaixados, com a nota). Também: D-270 (TO 2003 Tocantins 6º, Interporto 7º); os rebaixados novos MS 2003 Paranaibense e RJ 2018
  Bonsucesso (a página: "os 2 últimos do Grupo X são rebaixados"; o América joga 2019): certo?; e o diff completo de 3º e rebaixados
  contra o site nas 27, cada mudança com id ou decisão. **Pergunta da coleta ao Guilherme (ES 1977):** o "Grupo dos perdedores" é
  a mesma fase do grupo dos vencedores (como hoje) ou um nível abaixo (D-02)? Leia a página (RSSSF/Futebol Nacional), diga o que ela
  mostra e escreva a pergunta em SCRATCH/RC6/decisoes_BR27.md com a recomendação.
- **BR28 (a classificação final da página, RC5-490):** a coleta diz que vale do 3º para baixo, com campeão, co-campeões e vice em
  cima, também quando o 2º da página não é o vice ou faltam clubes (com metade ou mais); o leitor marca a tabela depois de "Overall
  Table", "Final standings" ou "Final division standings"; vale em 127 edições. Confira: as 11 que ela diz que ficaram como a página
  (CE 1994, RO 1975, PI 1961, CE 2004, GO 1959, MA 1986, MG 1952, PA 2008, AL 2007, AM 2006, RJ 2012), uma amostra de 30 das outras
  116 contra a página (a tabela certa da página, não a de uma fase; nenhum clube que falta na tabela da página ficou num lugar sem
  sentido; uma página com metade dos clubes não empurrou para baixo quem chegou mais longe), RC5-014 (CE 1994: o Icasa com 29 jogos
  na "Overall Table": a coleta "corrigiu na página"; diga se a correção é razoável e com nota), RC5-439 (RO 1975 Cruzeiro 3º),
  BRPI1-018 (PI 1961 Comercial 3º; o PI 1963 segue?), RC5-484 (MS 2003 Mundo Novo 9º e os 4 rebaixados), RC5-482 (SE 1953 Sergipe
  3º, Confiança 4º; SE 1954 não feito), RC5-483 (SE 1989 não feito), RC5-479 (PB 1996 Conceição 6º, 24 J, 40 pts). Os não feitos
  (BA 1949, MG 1989, RS 1989, SE 1947, SE 1954, SE 1989: "a tabela se parte na leitura"): motivo verdadeiro? Fica aberto como
  médio (é conserto página a página), salvo prova contrária. E AL 1996: a coleta diz não-é-erro pela D-74 (a geral põe o Zumbi 6º,
  27 pontos, rebaixado): confira.

## Resposta final (curta, em português)
Por grupo: ids corrigidos/abertos/nao-e-erro/sem-prova (um a um); campeões, vices, terceiros e rebaixados que mudaram contra o site e
com que autorização; regressões; achados novos por gravidade; por liga, pode ser recarregada pelo 8e11eb4a8? (só altos abertos e
regressões impedem). Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
