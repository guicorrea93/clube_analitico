# Reconferência do inventário de competições (30/12/2026): commit e7eb66540

Siga as regras do roteiro projeto/revisao/RC6/brutos/brief-inv-30-12.md (pastas, fontes, formato, gravidades), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Você NÃO corrige nada e NÃO usa git para escrever.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico (NUNCA crie uma pasta "projeto" dentro dele).
  SCRATCH: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- **Leia o inventário NO COMMIT e7eb66540** (`git show e7eb66540:docs/inventario/<arquivo>`), não o disco. **Base da regressão:
  fc675a484** (o que a revisão a fundo viu). O que o agente do inventário diz ter feito: docs/inventario/COMECE-AQUI.md seção 7 e
  docs/inventario/duvidas.md, "Revisão a fundo do inventário" (no e7eb66540). Decisões: docs/revisao/decisoes-guilherme.md, D-271
  a D-284 (inventário), D-279 (plano), D-280 (é da CONCACAF, não do inventário).
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (cabeçalho `id,situacao_nova,nota`; situação
  corrigido, aberto, nao-e-erro ou sem-prova; nota curta com a prova: o id da linha e o que está no e7eb66540) e
  SCRATCH/RC6/novos_<G>.csv (achados novos, cabeçalho do docs/revisao/achados.csv, ids <G>-N01..., quem_corrige "inventario")
  e, só se houver escolha do Guilherme, SCRATCH/RC6/decisoes_<G>.md. Scripts: projeto/revisao/RC6/<G>/. Rascunhos em
  SCRATCH/RC6/<G>/ (apague no fim). DISCO quase cheio: nada de cópias grandes.

## O que fazer (na sua parte)
1. Cada id da entrada: feito como o achado sugeriu (ou de outro jeito que resolve)? Prova pela linha no e7eb66540.
   Os não feitos que o agente cita (INVU1-014, INVF-007, INVC-023) e os "em parte" (INVC-016, INVO-021, INVR-012): o motivo é
   verdadeiro? (INVR-012 é do Guilherme pôr no plano: fica aberto, mas diga se o guia já basta.)
2. As decisões aplicadas na sua parte: D-271 (as linhas partidas: a parte com parte_de + slug + os anos na relação; o resto da
   linha com os anos que faltam; nenhum ano coletado duas vezes), D-272, D-273 (a marca: certa e não larga demais), D-274 (a copa
   da camada 4), D-275 a D-278, D-281 a D-284.
3. **Regressão contra fc675a484:** toda linha que mudou ou sumiu (4.779 -> 4.778 linhas; 357 -> 414 partes) tem de ter id ou
   decisão. Nenhuma competição importante saiu; nenhum slug de pacote existente ficou sem linha; nenhuma linha "falta" com anos que
   já estão num pacote ficou sem ser partida; nenhuma linha virou parte de um pacote errado.

## Grupos
- **IR1: UEFA** (ids INVU1 e INVU2 da entrada). Em especial: D-271 hun-1 Vidéki 1924-26, isr-1 Liga Leumit 1955-99 e Liga Alef
  1949-55, lva-1 RSS letã 1991, yug-1 grupos de 1939-40; Centenary Trophy e Cassar Cup fora, Euro Cup de Malta de volta;
  Veikkausliiga -> Jalkapalloliiga; D-283 Regionalliga; as 2ªs paralelas (Gales, Bósnia, ČNFL, SNL) na camada 5 (a D-277 diz
  camada 4: veja o que a camada 5 é na tabela nova das 15 camadas).
- **IR2: CONMEBOL** (INVS). Em especial: D-272 (326 estaduais e locais com a divisão nacional: ARG/UFI 5, PER 5, ECU 4, BOL 3 a 5;
  confira uma amostra de 30 contra a fonte), os 14 pacotes ligados (as supercopas, as copas da liga, bol-torneo-play-off), D-271
  (Intermedia, Primera C, Tercera A, Aspirantes, Intermedia peruana, Copa Perú: os anos de cada parte contra o pacote), D-284;
  Supercopa Movistar fora; Copa Pre-Libertadores no MUNDO.
- **IR3: CAF e AFC** (INVF e INVA). Em especial: D-271 CAF (Coupe du Congo 1964-97 cod-1, Maekel League eri-1, Ligue de Bangui cta-1,
  Distrito de Bamako mli-1, Bujumbura 2001, 2003, 2004 bdi-1, Lesotho Independence Cup 1999), D-281 Cabo Verde 1952-1974, Botsuana
  Norte e Sul escopo nacional; D-271 AFC nas 12 linhas (hkg-1 1908-2013, ind-1 I-League, sri-1, sgp-1 NFL, irn-1 Azadegan, afg-1,
  ban-1 Dhaka, bhu-1 Thimphu, phi-1 Finals Series 2017, lao-1 National Games 2000, ksa-1 Western Region 1957-60); o Nepal "aguarda
  decisão" (ANFA National League: parte do nep-1 ou própria? se der para decidir pela fonte, diga; senão, pergunta ao Guilherme).
- **IR4: CONCACAF, OFC e MUNDO** (INVC e INVO). Em especial: D-281 (New Providence 1954-1990, St. Croix 1968-1997, St. Thomas and
  St. John 1971-1997), LMFN de Porto Rico até 2005, os inícios de SKN, ATG, GRN, DMA; D-271 OFC (Central, Southern, NRFL, Capital,
  Central Federation, Nelson Bays na nzl-2; Lifou, Maré, Ouvéa na ncl-2; Vanuatu Club Championship na van-1); D-282 (Niue, Palau,
  Port Vila, Honiara, Luganville); o recado da Oceania refeito (docs/inventario/recado-coleta-oceania.md: o 1º lote Niue, Palau,
  Ligue 2 Moorea, VFF Cup, PNG National Club Championship: faz sentido pela ordem e pelas marcas?); o MUNDO (D-276): a ordem à mão,
  Arab Club Champions Cup intermitente, Coupe Outre-Mer desde 1996, Copa Rio e a exceção de escopo (Octogonal, Supercopa de
  Campeones Intercontinentales); "Leagues Cup como zona".
- **IR5: a ordem e o guia, todas** (INVR; não refaça os itens linha a linha). A ordem nova em 15 camadas (ordem-de-importancia.csv
  e .md): camada 1 continentais ativas, 2 extintas (D-275), 3 1ª divisão de cada país pelo ranking do plano, 4 copa principal
  (D-274), e as outras 11: estão coerentes com o plano de coleta (docs/coleta/plano-de-coleta.md, seção 1) e com a D-275 a D-279?
  As escolhas que o agente pede para conferir: camada 7 com as ligas regionais/estaduais/locais de divisão 1 extintas que foram o
  topo do país; as copas da camada 4 (Lesoto Independence Cup, Coupe du Bénin, Ingwenyama Cup, ABSA Cup, Hong Kong FA Cup, Malaysia
  FA Cup, Taça 12 de Novembro; Cuba, Vanuatu, PNG, Kiribati, Peru e Bolívia sem copa: certo? o Peru e a Bolívia não têm mesmo uma
  copa nacional oficial em nenhuma época?); as classes (Fairs Cup e International Football Cup "zona"). O MUNDO todo na camada 1,
  antes das continentais ativas: certo pela D-276? A marca (D-273): o agente de coleta consegue pular sem travar o lote? O guia
  (GUIA-PARA-COLETA.md no e7eb66540): claro, sem contradição com o plano, com as decisões D-01 a D-296 e com o COMECE-AQUI do
  inventário? Liste cada contradição. **No fim, diga se o inventário está pronto para ser a base da coleta**, ou o que falta.

## Resposta final (curta, em português)
Por grupo: ids corrigidos/abertos/nao-e-erro (os altos um a um); regressões; achados novos por gravidade; perguntas ao Guilherme
com a recomendação; a sua parte está pronta para a coleta? Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
