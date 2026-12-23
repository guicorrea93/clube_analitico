# Revisão: Supercopa de Ecuador (`ecu-supercopa`)

Data: 23/12/2026 (1ª revisão, letra b). Agente dono: coleta América do Sul. Pacote: `b3df63f7` (fora do banco e do site).

**Resumo.** 5 edições (2020, 2021, 2023, 2025, 2026), 9 jogos. A coleta já usou a en e a ESPN; a fonte nova é a Wikipédia pt:
campeões, vices, placares e pênaltis batem, e o mando de 2020 e 2023 da pt é o da es (o do pacote). Nenhum achado aberto próprio.

- Contorno removido em b3df63f7: partidas.csv e gols.csv iguais aos de b09e2f83 (hora, estádio, cidade e público vêm agora do
  importador comum); só o rótulo da fonte dos artilheiros mudou ("Wikipédia (es)"). Sem regressão (**ECUSC-001**, nao-e-erro).
- Final de 2021 no Estadio Banco Guayaquil (Quito): en e o texto da pt; a tabela da pt diz Christian Benítez (é o de 2020).
- 2022 e 2024 não disputadas, como a en e a pt. 2026 fonte única (a pt não tem a página; a en só a lista): campeão confere.
- Artilheiros de jogo único: ver **CHISC-001**. 9 clubes, todos no banco; teste de carga OK nos dois.

## Fontes
- https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol ; https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol_de_2020 ;
  https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol_de_2021 ; https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol_de_2023 ;
  https://en.wikipedia.org/wiki/Supercopa_Ecuador
