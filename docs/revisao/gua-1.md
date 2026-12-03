# Revisão: Campeonato Guatemalteco (`gua-1`)

4ª rodada, grupo CCB, 03/12/2026. Achados em `SCRATCH/achados_CCB.csv` (ids `GUA1-*`); scripts em `revisao/CCB/`.

**Resumo.** Os 100 campeões estão certos, mas **37 vices estão errados no ar**: o pacote usa o 2º da tabela da fase regular, não o finalista
(23 torneios curtos, GUA1-001) nem o 2º da fase final (14 temporadas longas, GUA1-002). Placares batem com o transfermarkt (796 de 799).
10 achados: 3 altos, 3 médios, 4 baixos.

## A. Edições e títulos
- Campeão: **100 de 100** contra a Wikipédia es (2020 Clausura sem campeão, certo). Ordem Clausura/Apertura no painel certa.
- Vice: **63 de 100**. **GUA1-001 (alta, no ar):** 23 torneios curtos (ex.: 2023 Apertura, o site mostra Achuapa 2º; a final foi
  Comunicaciones x Guastatoya). **GUA1-002 (alta, no ar):** 14 temporadas longas com fase final (1957/58, 1969/70, 1975... 1998/99).
- Fonte: https://es.wikipedia.org/wiki/Liga_Nacional_de_F%C3%BAtbol_de_Guatemala#Historial e RSSSF guat58, guat70, guat75, guat94, guat99.

## B. Classificação
- A classificação final dos torneios curtos é a tabela da fase regular com o campeão puxado para o 1º (sem fase alcançada): é a causa do GUA1-001.
- **GUA1-003 (média; aviso 1998/99):** repescagem contra a 2ª divisão (Achuapa, Chimaltenango, Jalapa) dentro do "Grupo do rebaixamento". ERRO DO PACOTE.
- **GUA1-004 (média; aviso 1996/97):** "Fundazúcar" é o Azucareros (o mesmo clube com outro nome num jogo). ERRO DO PACOTE.
- **GUA1-007 (alta, só no banco):** rebaixados dos torneios curtos não marcados (ex.: Chiantla e Petapa 2018/19).
- **GUA1-009 (baixa):** num_clubes errado em 9 edições (conta a repescagem).

## C. Jogos
- Placares: transfermarkt Apertura 2004, 2008, 2013, 2016, 2023 e Clausura 2015 e 2018 — **796 de 799 iguais**: Cobán x Marquense de
  2004 Apertura com o mando trocado nos dois jogos (só 2 fontes; não registrado) e um jogo abandonado (certo no pacote). ESPN: 4.417 casados, 31 diferentes (a ESPN erra).
- Anos 1990: sem fonte independente jogo a jogo (transfermarkt a partir de 2004).
- **GUA1-005 (média):** 306 jogos de mata-mata com data herdada. **GUA1-006 (baixa):** o hexagonal de 1997/98 se chama "Final".

## D. Gols e artilheiros
- 2.991 gols com autor; artilheiro só em 2009 Clausura. **GUA1-008 (baixa):** "Miguel Fern?ez" (6 gols), "Tr?ito Montepe" e uma nota como autor.

## E. Clubes e escudos
- 73 clubes; nomes únicos (Aurora, Hércules, Racing, España, América e Eureka "de Guatemala"). USAC com escudo da UCR: já no CL4-031.
- Escudos: folha `SCRATCH/CCB/folha_gua-1_1.png` — os demais 27 certos. **GUA1-010 (baixa):** 40 de 68 sem escudo (Tipografía Nacional 37 temporadas).

## F. Painel
- Telas: Resumo e Classificação de 2023 Apertura (pódio com Achuapa 2º). Sem erro de JavaScript.

## Perguntas ao Guilherme
- Nenhuma.
