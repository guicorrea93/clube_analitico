# 2ª reconferência do inventário de competições (30/12/2026): commit cdedbc9c2

Siga as regras do roteiro projeto/revisao/RC6/brutos/brief-inv-reconf-30-12.md (pastas, saídas, formato, gravidades), com estas
trocas. Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Você NÃO corrige nada e NÃO usa git para escrever.

- **Leia o inventário NO COMMIT cdedbc9c2** (`git show cdedbc9c2:docs/inventario/<arquivo>`), não o disco. **Base da regressão:
  e7eb66540** (o que a 1ª reconferência viu). O que o agente diz ter feito: docs/inventario/COMECE-AQUI.md seção 7 e duvidas.md no
  cdedbc9c2 (37 dos 39; não feitos INVU1-014 e INVR-012; 4.786 competições e 420 partes; a ordem tem 16 camadas). Decisões: D-271
  a D-284 e D-297 a D-305 em docs/revisao/decisoes-guilherme.md (D-297 MUNDO; D-298 2ªs extintas e copa de outra época logo depois
  da camada 7; D-299 camada 7 como está; D-300 copas sub-regionais da CONCACAF continentais; D-301 linha com buraco em duas
  linhas; D-302 Nepal própria, outros torneios nacionais; D-303 Liga Mayor de Lima parte do per-2; D-304 nzl-1 2021; D-305
  Championnat des Îles fora).
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (`id,situacao_nova,nota`), novos_<G>.csv (achados
  novos com o cabeçalho do achados.csv, ids <G>-N01..., quem_corrige "inventario", situacao "aberto") e, só se houver escolha do
  Guilherme, decisoes_<G>.md. Scripts em projeto/revisao/RC6/<G>/; rascunhos em SCRATCH/RC6/<G>/ (apague no fim).

## Grupos
- **IT1: as linhas** (os 23 ids da entrada). Em especial, as partidas da D-301 e do RC5-526: Bangui (1948-1967) e (desde 2025);
  Maekel (2006) e (desde 2024); Dhaka (1915-1947) e (1993-2006); Capital Premier e Central Federation; Copa Perú (1967-2005) e
  (desde 2025); Primera C (1911-1932) e (desde 1986); La Paz em 3 (1914-1949 camada 7; 1950-1953 parte do bol-1; desde 1954): os
  anos de cada linha da lista contra as edições dos pacotes (nenhum ano coletado duas vezes, nenhum ano que falta perdido). As
  partes com slug vazio do RC5-529 (devem dizer "ajuste do pacote" e não ficar na lista); os slugs do RC5-530; o RC5-531; a UFI
  em divisão 4 (RC5-527); o RC5-528 ("as 2 paulistas de reservas com tipo reservas" e o Aspirantes da Venezuela fora da camada de
  reservas?); a Legends Cup de Névis (INVC-023); a Liga Mayor de Lima (D-303: 1976-1982 parte do per-2, 1983-1986 na lista: certo?).
  **Regressão contra e7eb66540** em todas as confederações: toda linha que entrou, saiu ou mudou (4.778 -> 4.786; 414 -> 420
  partes) com id ou decisão; nenhum pacote sem linha; nenhuma parte com pai inexistente; nenhuma linha "falta" com anos já em pacote.
- **IT2: a ordem, o código e o guia** (os 16 ids da entrada; não refaça as linhas). As regras novas no futebol/montar_inventario.py
  (cdedbc9c2): a camada 5 (RC5-546: só a 2ª nacional ou regional, numa subdivisão só a que é o topo dela; o Brasil fora: os
  estaduais de 2ª onde ficaram, e antes ou depois dos de 1ª?); a camada 8 nova (D-298: 2ªs extintas e a COPA_EPOCA; as outras
  andaram uma casa: confira que nada caiu de camada sem querer, comparando a camada de cada linha no e7eb66540 e no cdedbc9c2);
  as camadas 13 e 14 (a copa não vai atrás das ligas); a 16 (reservas pelo tipo). O MUNDO pela D-297 (camadas 1, 2 e 6: os passos
  e os nomes; a Club Challenge e a Brion na ORDEM_MUNDO; o aviso do montar). A D-300 na CONCACAF (camada 1 com as 3 sub-regionais).
  A D-302 (Nepal na camada 10: é a de "outros torneios nacionais"?). A camada 4 sem o Lesoto (RC5-553). O guia e o COMECE-AQUI do
  inventário (RC5-535, 542, 544, 550, 551, 552, a frase da D-301, os passos da D-297): claros e sem contradição com o plano e com as
  decisões D-01 a D-305. **No fim, diga se o inventário está pronto para ser a base da coleta** (por confederação), ou o que falta.

## Resposta final (curta, em português)
Ids corrigidos/abertos/nao-e-erro (os altos um a um); regressões; achados novos por gravidade; perguntas ao Guilherme com a
recomendação; o parecer (pronto para a coleta?). Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
