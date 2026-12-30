# 3ª reconferência do inventário (30/12/2026): commit 75a286c18

Siga as regras de projeto/revisao/RC6/brutos/brief-inv-reconf2-30-12.md (pastas, saídas, formato), com <G> = IU1, estas trocas:
- **Leia o inventário NO COMMIT 75a286c18**; **base da regressão: cdedbc9c2**. O que o agente diz: docs/inventario/COMECE-AQUI.md
  seção 7 e duvidas.md no 75a286c18 (os 10 ids RC5-554 a 563 feitos; 4.786 competições e 420 partes, sem mudança).
- Entrada: SCRATCH/RC6/abertos_IU1.csv (10 ids). Saídas: SCRATCH/RC6/reconf_IU1.csv (uma linha por id da entrada) e novos_IU1.csv
  (situacao "aberto").

## O que conferir
1. Cada um dos 10 ids. Em especial: RC5-554 (a parte do bol-1 "(1950-1957)" contra as edições 1950-1957 do pacote bol-1; a linha
   "(desde 1958)" sem ano já coletado); RC5-559 (a Série B de volta à camada 5 e NADA mais do Brasil mudou de camada); RC5-560 (as
   26 copas novas na COPA_EPOCA: cada uma é mesmo antecessora sem unificação da copa da camada 4 do país, pela observação e pela
   fonte? nenhuma copa ativa ou secundária entrou; as soviéticas e a SASF Cup ficaram na 13 com o motivo no guia); RC5-557 (Dhaka
   1915-1946, e 1947 sem edição); RC5-558 (as 8 partes que passaram a "(desde AAAA)" mudaram de id: nenhum parte_de, slug, relação,
   recado (docs/inventario/recado-coleta-oceania.md) ou página aponta para um id antigo que sumiu); RC5-561 (a tabela antiga x nova
   no guia 2.1 está certa); RC5-562 e 563 (o guia sem contradição).
2. Os 2 consertos fora do recado: a Liga Mayor de Lima (o ";" a mais: as duas linhas com as colunas no lugar) e as relações da Central
   e Southern League (desde 2022) com a D-304.
3. **Regressão contra cdedbc9c2:** toda linha que mudou tem id ou decisão; as camadas 1 a 4 sem mudança (o agente diz); compare a
   camada de cada linha nos dois commits e explique toda troca (as 26 copas para a 8; a Série B para a 5; mais alguma?); o CSV
   abre com o número certo de colunas em todas as linhas.
4. No fim, o parecer por confederação: pronto para ser a base da coleta?

## Resposta final (curta, em português)
Ids corrigidos/abertos; regressões; achados novos por gravidade; parecer. Caminhos dos CSVs. No fim, apague SCRATCH/RC6/IU1/.
