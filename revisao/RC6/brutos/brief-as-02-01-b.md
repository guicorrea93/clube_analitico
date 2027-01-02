# Ásia (02/01/2027, 2ª): reconferência das 47 ligas (os dois recados de 02/01)

Siga o roteiro projeto/revisao/RC6/brutos/brief-as-02-01.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 02/01/2027. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste.

- **Pacote no commit de agora de cada liga** (lista abaixo; confira que é o último do pacote no origin/main). **Base da regressão:**
  o que está no site (o commit que o agente 1 carregou: lote 1 e 20 novas pelos commits dos recados 14º, 15º e 18º; as do site pelo
  15º) e, para kgz, ban, mng, bhu, mdv, sri e idn (não estão no site), o commit da última revisão (brief-as-1b-02-01.md e
  brief-as-02-01.md).
- O que a coleta diz: docs/coleta/pedidos-asia.md (2134c8cb), seções "Recados da revisão de 02/01/2027" e "Fechados por falta de
  prova (D-266), 02/01/2027, e reabertos". O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, "Agente Ásia (02/01/2027)" e
  "(02/01/2027, 2)". Decisões D-01 a D-320; em especial D-295, D-309 a D-320 (D-319: readmitido com a marca e a nota; só sem a marca
  o salvo por ampliação ou rebaixamento revogado).
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: reconf_<G>.csv (uma linha por id da entrada) e novos_<G>.csv; decisoes_<G>.md só se
  houver escolha do Guilherme.
- Campeões: nenhum pode mudar (a lib-1 2002/03 só muda o nome, D-318). Vices só pelas decisões: uae-1 2003/04 Shabab Al-Ahli, mdv-1
  2018 Maziya, sri-1 1997 Renown. Todo 3º e rebaixado que mudou contra a base: com id ou decisão. Regressão de jogos (entraram:
  uae-1 1997 120, cam-1 2008 11, tkm-1 2006 e 1998/99, ple-1 195, e os "resultados sem placar" que viraram vit_m/vit_v/emp em gum 58,
  sri 18, tjk 16, lao 7, bhu 7, yem 2, bru 2, ban 1; nenhum partida_id antigo troca de jogo).
- O código comum novo (a) a (i): confira em cada liga do seu grupo que está aplicado e não estragou nada (o resultado sem placar, a
  D-319 caso a caso, a D-75, as grafias, os rebaixados fora da tabela sem número inventado, a D-295, a cidade de época).

## Grupos (slug e commit de agora)
- **AS28:** irq 6732e403, jor 330ac261, vie 3d4b91ac, sgp 0a05ebaa, idn e8874797. Em especial idn-1 (RC5-596: 1999/00 Persija, 2006
  Persmin; e 1998/99 PSMS Medan pela campanha com a semifinal, 1,800 x 1,769: certo?).
- **AS29:** cam 0febb2b5, oma 797e123c, kuw 246ac1a6, bhr c6074573, tkm 95f720b5. Em especial kuw-1 2020/21 Al-Yarmouk e Al-Tadamon com
  a marca (caíram e voltaram pelo acesso: a D-319 é outro caso?); bhr-1 D-312 (o clube do Rico e do Kamil Al-Aswad).
- **AS30 (as do site):** qat 2e07122a, ksa fdd6edc9, uae 9b8f6fc4, irn 072e8456, tha 70a046d1, mas 52999cf7, uzb 9dc0a77c, kor
  e3706d73, aus 54455f88, chn 0014fdba, jpn bed3578d. Em especial os altos de rebaixamento (RC5-600 a 603: ksa, uae, aus, irn), D-309
  (uae vice), D-310 (chn-1 1961 os 19; o Heilongjiang à frente do Guangzhou Qianwei pela posição da página, contra a campanha: qual
  vale?), RC5-605 (uae-1 1996/97 os 120 jogos), kor 2026 Gimcheon Sangmu rebaixado; irn-1 os 6 rebaixados só das Wikipédias en e fa
  (a D-312 vale para rebaixamento? se for escolha, pergunta ao Guilherme); ksa-1 "Al-Ta'ee" de 1993/94 passa ao Ohod; uzb-1 2017 os
  7 "awarded 0-0 loss to Obod" (wo_m/wo_v?); uzb-1 1996 Khorazm e Surkhon sem a marca (um clube por província); MAS1-004, UZB1-011.
- **AS31:** hkg c7d97a96, lib 4e610670, ind 09fd3c0e, kgz 806ffd5f, tjk d1b9e423, ban b7e5bbae, phi 28521e8f, tpe c0e60da8, syr
  627a1225, mya 05cf28f9, mng 1fd86ade, bhu f4497fbf, prk 7e5b683b. Em especial os altos KGZ1-001, BAN1-001, MNG1-001, BHU1-001; D-318
  (lib-1); ind-1 2017/18 Churchill Brothers e 2020/21 NEROCA sem a marca (revogados); mya-1 2024/25 Rakhine United com a marca; os
  artilheiros (tjk-1 2021 en/ru 18 x soma 19, sem artilheiro; mya-1 a soma das caixas da Wikipédia não conta como 2ª fonte; hkg-1
  2014/15 Giovane 17 pela en e zh); HKG1-003 reaberto.
- **AS32:** mdv cceae99c, ple 0b5f5f8b, bru 248e7826, lao 296bc2c8, mac 72ce36bd, afg fd110e04, nep a16e057b, tls 85fa62ac, sri
  591b94de, yem 4b0c7c4a, pak f5d07a75, gum 2f7f5c9f, nmi 0b347abd. Em especial MDV1-001 (D-315), SRI1-001 (D-319; a liga de 15 a 16
  pode ser ampliação?), sri-1 2007 (a semifinal 2-2 nos pênaltis contada como empate), sri-1 2016/17 o artilheiro que saiu, pak-1
  1957 o 3º Balochistan (isento da 1ª fase: a D-268 dentro da D-295), mac-1 2013 Kei Lun e MFA Development, 2017 Lai Chi e 2024
  Sporting com a marca; ple-1 os 195 jogos novos; gum-1 os 58 sem placar.

## Resposta final (curta, em português)
Por liga: ids corrigidos/abertos/nao-e-erro/sem-prova (os altos um a um); campeões, vices, terceiros e rebaixados que mudaram e com
que autorização; regressões; achados novos por gravidade; as perguntas com a recomendação; pode subir (as que não estão no site) ou
ser recarregada (as do site) pelo commit de agora? Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
