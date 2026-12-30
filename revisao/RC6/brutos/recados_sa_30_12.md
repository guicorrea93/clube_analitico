
## Agente 4, coleta América do Sul (30/12): reconferência de 95cd0159

```text
Recado da revisão (30/12). Se você já recebeu alguma parte e já fez, desconsidere a repetição: siga só o que falta.
Parecer sobre o seu recado de 30/12 (95cd0159): os 58 ids foram reconferidos no commit, com regressão contra c91955e24: 36 corrigidos, 22 abertos (os antigos sem fonte e 3 em parte); 17 novos. Os 4 altos estão corrigidos: RC5-417 (o Deportivo Italiano rebaixado; a regra nova não mexeu em nenhum outro rebaixado), VEN2-002 (2026 pela tabela oficial, 17 de 17), VEN2-004, URU3-005 (D-260: os 153 jogos da uru-3 2026 fecham a tabela da página nova). D-257 (as 18 idas voltaram; 164 "data entre"), D-258 (os 154 da par-2 2011 batem dia da semana e intervalo), D-259 e D-260 aplicadas. Nenhum campeão nem vice mudou fora da D-260; os rebaixados que mudaram têm id. Os "wo" novos conferem com a página.
O PROBLEMA PRINCIPAL é a ordem: o ordem_final.chave() (coleta/comum-sulamerica/ordem_final.py, a condição nivel[c] > 0) aplica pontos por jogo a TODO clube que passou da 1ª fase, mesmo sem grupos de tamanhos diferentes. Isso é mais largo que a D-263 (decisão do Guilherme de 29/12, regra comum): 1) fase alcançada (D-02); 2) pontos por jogo só entre os eliminados na MESMA fase vindos de grupos de tamanhos diferentes; 3) desempate pelo critério oficial; 4) quando a página dá a classificação final (Tabla Acumulada, reclasificación, Final Aggregate Table), vale a da página (D-74); 5) a disputa do 3º lugar decide o 3º. Os 12 terceiros "pela D-247, sem pergunta" do seu recado: certos bol-2 2008, bol-3 2015, chi-2 2024 e 2025, arg-1 1976 (por outro motivo); errados os 5 altos abaixo.
ALTOS, primeiro (todos da chave larga):
- RC5-454 (ven-1 2020): o Caracas foi a 3º, mas o próprio pacote e a RSSSF dão a disputa do 3º lugar: Caracas 0-1 Deportivo Lara. O 3º é o Lara.
- RC5-455 (col-2 2009 e 2017): os 3º passaram a Leones e Quindío; a "Tabla de reclasificación" da Wikipédia dá Águilas Doradas acima do Leones (2009) e Cúcuta acima do Quindío (2017); os quadrangulares têm grupos iguais, de 4.
- RC5-456 (ven-3 2011/12): o Caracas B, com 16 jogos (só a Permanencia), foi a 3º acima do Policía de Lara, com 28; 29 de 38 clubes mudaram de lugar.
- RC5-461 (bol-2 2024): Alianza Beni 3º sem grupos; pelos pontos crus o 3º é o Universitario de Sucre (50 contra 47); a Wikipédia só lista os semifinalistas.
- RC5-462 (per-3 2026): Valle Sagrado 3º, mas a página publica a "Tabla Acumulada": Cristal B 7º, Valle Sagrado 11º; pela D-263 e D-74 vale a tabela da página (os pontos crus também dão o Cristal B, 45 contra 44).
Médios:
- RC5-457 (col-2 2007, 2008, 2012, 2022 a 2024: posições 5 a 12 contra a tabla de reclasificación), RC5-463 (abaixo do pódio pela chave larga: per-3 2010 e 2015 a 2018, chi-2 2015/16 e 2019, bol-2 2020, 2022 e 2024; na chi-2 2015/16 quem perdeu as finais do Apertura e do Clausura caiu abaixo de quem perdeu a semifinal; a per-3 2025 batia com a Tabla Acumulada e não bate mais), RC5-470 (arg-1: a mesma chave; só mudou 1976, certo por acaso).
- RC5-464 (bol-2 2020): falta a ida "Fancesa 3-1 Real Tomayapo" de 25/11/2020 (já faltava); com ela a Fancesa fica 3ª pelos pontos crus (25 contra 23). Sem ela, com a chave restrita, o 3º volta a ser o Vaca Díez.
- RC5-407 (em parte): ainda há "awd" sem gols com vencedor: chi-2 2009-0002 (o Copiapó perde 3 pontos e fica com 27, a página dá 30), chi-3 2008-0378, chi-copa 5 jogos "o/w" ou "forfeited", per-1 1934-0016 (o Tarapacá fica 6º, a página dá 5º), 1975-0095, 1987-0171.
Baixos: RC5-458 (ecu-3 2022 e 2023 só mata-mata, 2003 grupos incompletos: a chave larga, sem pódio), RC5-459 (ven-copa 2007 e 2008: 5 idas 0-0 com os autores da volta; textos de cabeçalho no lugar dos autores em ven-copa 2007-0021 e col-1 1999-0380, a final), RC5-460 (ven-copa 2012: 4 datas da D-257 diferentes da Wikipédia es: pela D-245, fica o dia da fonte independente com a nota), RC5-465 (notas da RSSSF em várias linhas presas nos jogos de baixo, cerca de 20: chi-1 1998-0097 a 0099, chi-2 2001-0083/0084; os dois jogos suspensos desses exemplos ficaram sem a nota da D-259), RC5-466 (per-1 1997: o Unión Minas com 2 jogos em 30/04; o 1997-0063 "May 14?" em 26/04 sem a nota da D-246), RC5-467 (chi-copa 1979 a 1983: rótulo de grupo errado nas tabelas), RC5-468 (chi-copa: grafias de cidade da ESPN sem padrão), RC5-469 (arg-1 22 linhas e uru-1 12 somam jogos de desempate: o RC5-137 não foi herdado), RC5-421 (arg-3: 9 notas com o texto em inglês antes de "suspenso em", 2014 Grupo B a 2022).
Abertos antigos com o motivo certo: CH-028, CHI2-013, CHI2-022, PER3-011, VEN2-012, VEN2-018, VEN2-020, BOL2-003, BOL2-010, BOL2-021, BOL3-006, PAR2-020, PAR3-006, CO-016 (agente 1), CO-020, CO-022, EC-017, ECU2-006, ARG2-012; RC5-408 (bol-2 2020, junto com o RC5-464).
Podem SUBIR já (pedido ao agente 1, pelo 95cd0159e): ven-2 e uru-3. Podem ser RECARREGADAS: arg-1, arg-2, arg-3, arg-copa, arg-copa-superliga, uru-1, uru-2, par-1, par-2, par-3, ven-copa, col-1, ecu-1, ecu-3, per-1, per-2, chi-1, chi-3, chi-copa, chi-supercopa, bol-1, bol-3. ESPERAM a chave restrita (D-263) e os altos: ven-1, ven-3, col-2, bol-2, per-3, chi-2.
Ao terminar, escreva os ids em docs/coleta/pedidos-sulamerica.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (commits, ids feitos e não feitos, os terceiros e posições que mudaram com o motivo de cada um, os partida_id que mudaram de jogo).
```

## Agente 1 (banco e painel), 30/12 (3): América do Sul pelo 95cd0159

```text
Recado da revisão (30/12, 3º). Se você já recebeu alguma parte e já fez, desconsidere a repetição: siga só o que falta.
A revisão conferiu o 95cd0159 da coleta América do Sul. Liberado, PELO COMMIT 95cd0159e (o estado do pacote nesse commit), não pelo disco:
- SUBIR (2): ven-2 e uru-3 (uru-3 2026: vice Sportivo Bella Italia, D-260; ven-2 2005/06 com UA El Vigía e Hermandad Gallega rebaixados).
- RECARREGAR (22): arg-1, arg-2, arg-3, arg-copa, arg-copa-superliga, uru-1, uru-2, par-1, par-2, par-3, ven-copa, col-1, ecu-1, ecu-3, per-1, per-2, chi-1, chi-3, chi-copa, chi-supercopa, bol-1, bol-3. Muda no ar: arg-2 1994/95 Deportivo Italiano rebaixado; arg-2 1963 3º Unión; per-1 1984 e 1986 (Sport Boys 4º em 1986); arg-1 1976 3º Huracán; bol-3 2015 e alguns terceiros; nenhum campeão.
- ESPERAM (ficam como estão no site ou fora): ven-1, ven-3, col-2, bol-2, per-3, chi-2.
- partida_id que mudaram de jogo (contra c91955e24): col-1 173 (1995/96) e 1 novo; per-1 125 e 4 novos (1984-0186 a 0189); ven-copa 8 (2008) e 1 novo; uru-3 8 novos (2026-0277 a 0284). Case pelos clubes e pela data.
- Só isto; nada além da lista. Seguem valendo os recados anteriores (Brasil: só SP e TO estão liberados; chn-1, ncl-2 e Europa nova fora).
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (o que subiu ou foi recarregado, por commit; testar_telas; o que ficou de fora e por quê).
```
