# Decisões para o Guilherme — PN4 (painel nas 100 competições), 03/12/2026

### PN4-D1 Jogos sem placar (W.O., tribunal, não disputados, abandonados): mostrar no painel? (PN4-014)
- Hoje: 2.949 jogos não aparecem em lugar nenhum (931 W.O., 502 tribunal sem gols, 8 W.O. de um lado, 1.041 não disputados, 467 abandonados); a observação de 57.901 jogos também não. As tabelas estão certas.
- Opções:
  1. Deixar como está.
  2. Mostrar só os decididos (W.O. e tribunal) na aba Jogos, com "W.O." no lugar do placar e o vencedor destacado.
  3. Mostrar os decididos e também os não disputados e abandonados (linha cinza), com a observação como dica (ícone i).
- E nos totais do clube (Jogos e vitórias, Pontuação histórica, Confrontos): o W.O. conta como jogo e vitória?
  a. não (como hoje: só jogo com placar);
  b. sim, sem gols.
- Prova: revisao/PN4/jogos_sem_placar.txt (por competição); arg-1 709, arg-2 356, cod-1 160, mli-1 142, sur-1 115.
- Recomendação: **opção 3 com totais "a"**. Os W.O. já pesam na tabela; quem abre a lista de jogos de 1929 na Argentina não entende por que o Quilmes tem uma vitória a mais. Os totais seguem só com placar, para não inventar gols nem misturar critérios entre fontes.

### PN4-D2 Campeão oficial fora da tabela (uae-1 1982/83, 1985/86, 1989/90; ecu-2 1988) (PN4-002)
- Hoje: o Por campeonato põe em ouro o 1º da tabela (Sharjah, Al-Wasl, 9 de Octubre); a História mostra o campeão oficial.
- Opções:
  1. Pódio só com o campeão oficial e o vice oficial, tabela sem cores de pódio e nota automática ("a tabela é parcial/de uma fase; o título foi decidido fora dela").
  2. Esconder o pódio nessas edições e deixar só a nota.
  3. Manter (e a coleta completa a tabela quando houver fonte).
- Prova: docs/revisao/avisos-do-painel.md, seção 2; telas uae-1 1985/86 e ecu-2 1988.
- Recomendação: **opção 1**. A coleta pode nunca achar a tabela completa (limite de fonte), e o painel não pode dizer na mesma página dois campeões diferentes.

### PN4-D3 Clubes que jogaram e não estão na classificação (120 edições, 18 competições) (PN4-018)
- Hoje: entram no fim da tabela com "—" e o cartão diz "N sem posição na fonte".
- Opções:
  1. Manter as linhas "—".
  2. Tirar da tabela e listar embaixo ("Jogaram nesta edição, fora da classificação final: ..."), com nota automática "Classificação parcial".
- Recomendação: **opção 2**. Lanterna, destaques e Participantes deixam de pegar esses clubes (hoje sai "Lanterna nullº"), e fica claro que a tabela é parcial. Repescagem, promoção e desempate continuam sendo arrumados na coleta (fase "Desempate").

### PN4-D4 "Títulos por estado" nas ligas estrangeiras (PN4-015)
- Opções: 1. manter "estado"; 2. "Títulos por região" fora do Brasil; 3. esconder o bloco fora do Brasil.
- Recomendação: **opção 2** (as regiões estão preenchidas em 60 das 80 estrangeiras e o bloco é útil: Buenos Aires x interior, Cairo x resto).

### PN4-D5 Escudo da linhagem para clubes que o plano separa (PN4-008)
- O ogol junta a linhagem (compra de vaga, mudança de cidade): Polokwane City x Bay United, Royal AM x Bloemfontein Celtic, Legon Cities x Wa All Stars, Gimcheon/Gwangju/Sangju Sangmu, Dukla Praga x Příbram, Green Cross de Santiago x Deportes Temuco, Atlético Tetuán x Moghreb Tétouan, Guaratinguetá x Americana.
- Opções: 1. cada clube do banco com o escudo da sua época (sem escudo quando não houver); 2. aceitar o escudo da linhagem.
- Prova: revisao/PN4/escudos_colisao.txt (30 pares do ogol_auto.json com o mesmo id de equipe).
- Recomendação: **opção 1 só nos casos de clube diferente** (compra de vaga e mudança de cidade, como o plano manda: Bay United, Bloemfontein Celtic, Wa All Stars, Green Cross de Santiago); nos que são o mesmo clube com outro nome (AZ/Alkmaar '54, GVAV/Groningen, Montpellier, Troyes) o escudo da linhagem está certo. A Sanjoanense brasileira com o escudo da portuguesa é erro, não decisão.
