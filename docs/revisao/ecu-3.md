# Revisão: 3º nível equatoriano (`ecu-3`, Segunda Categoría)

Revisor ECU3, 23/12/2026 (1ª revisão). Pacote `data/coleta/ecu-3/pacote/` do commit 5bf45d00 ("Coleta 3º nível equatoriano
(ecu-3): 49 edições, 3.602 jogos"), que é o último do pacote. A competição não está no banco local (`db/futebol.db`, só
leitura) nem no site (`https://clubeanalitico.pages.dev/dados/ecu-3.js` devolve a página inicial), então não há telas
(bloco F). Teste de carga OK nos dois testes (49 edições, 3.602 jogos, 220 clubes novos; aviso: 138 sem cidade).

**Resumo.** Os campeões batem com a Wikipédia es (Historial do artigo principal, que a coleta não usou) e a en em 45 de
46 edições; a exceção é 1977, que depende de decisão. Os vices batem em 36 de 41, e os acessos de 2003-2025 fecham com a
ecu-2 seguinte do banco (42 de 44; a exceção é 2018). Há três erros sérios. (1) O 3º e o 4º de 2005, 2007, 2009 e 2026
estão errados, porque a "Fase final" é tratada como mata-mata no código comum (D-02). (2) Duas Patrias foram juntadas
em 2025 e 2026. (3) Seis homônimos de outra província foram ligados ao clube errado: América, Rocafuerte, Politécnico,
Brasilia e Santo Domingo. 26 achados (ECU3-001 a 026): 3 altos, 14 médios, 7 baixos e 2 `nao-e-erro`; 2 decisões
(ECU3-D1 e D2).

## Fontes usadas (a base da coleta é a RSSSF em 2002-2010 e as páginas das temporadas da es em 2011-2026)
- **Wikipédia es "Segunda Categoría de Ecuador"** (artigo principal: Historial com campeão, vice, 3º e 4º de 1967 a 2026,
  "Ascendidos"): `data/cache/revisao/ECU3/`. A coleta só usou as páginas das temporadas de 2011-2026.
- **Wikipédia en "Segunda Categoría"** (List of champions; é cópia da es).
- **Páginas das temporadas da es de 2000-2002 e 2006-2010** (anos que a coleta tirou da RSSSF) e de 1975-1977. As de
  2000, 2001 e 2006-2009 têm os quadros de resultados vazios; a de 2010 tem 23 placares; as de 2009 e 2010 têm as tabelas.
- As páginas da RSSSF e da es que a coleta já tinha baixado, para ver o que o leitor perdeu: `linhas_perdidas.py`,
  `tabelas_rsssf.py`, `links_wiki.py` e `provincia_wiki.py`, que comparam o artigo linkado e a bandeira da es com o clube
  gravado.
- Testados sem resultado: Soccerway (a página virou aplicativo, sem dados no HTML), transfermarkt (não tem a Segunda
  Categoría: só Serie A, Serie B e copas). A RSSSF não tem a Segunda Categoría nas páginas de 2011-2025 e o ogol não a tem
  (a coleta já tinha dito). Para 2011-2026 a única fonte com jogos é a própria es, e isso é limite de fonte.

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 49 edições contra o Historial da es e a lista da en (`revisao/ECU3/podio_es.py`,
  saída `podio_es_saida.txt`). Campeões: 45 de 46 (a es não tem 1971, 1972 e 1974). Vices: 36 de 41 comparáveis (o pacote
  não tem vice em 1978-1982).
- **Achados:**
  - ECU3-015 (alta, D1) 1977: campeão Deportivo Quevedo e vice Milagro pela RSSSF. A es e a en dão Milagro campeão e
    América de Ambato vice; a página de 1977 cita El Comercio e El Telégrafo e explica que o Quevedo subiu como campeão
    provincial de Los Ríos.
  - ECU3-016 (média, D1) vices de 1975 (UD Valdez x Politécnico), 1976 (América de Ambato x UTM), 2000 (LDU de Loja x
    Deportivo Otavalo) e 2001 (América de Quito x LDU de Loja). Nos quatro anos subia só o campeão.
  - ECU3-017 (baixa, D1) 1978-1982 sem vice. A RSSSF dá dois nomes, e a es escolhe um deles em todos os 5 anos.
  - ECU3-018 (média, D2) 1971, 1972 e 1974. A es e a própria NB da RSSSF dizem que entre 1968 e 1974 só houve torneios
    provinciais de ascenso.
  - ECU3-021 (baixa): o formato "sem jogos (só a tabela final)" aparece em 24 edições que não têm tabela.
- **Ok:** 2025 e 2026 pela ficha da es (D-30; 2026 terminou em 19/12/2026). Os anos e rótulos estão certos: a 1975 começou
  em 18/01/1976, e a edição segue o ano do troféu.

## Bloco B — classificação, acesso e queda
- **Conferido:** a ordem das 25 edições com jogos contra a tabela da última fase (varredura) e o 3º e 4º da es; as 60
  tabelas do pacote contra os jogos (`tabelas_x_jogos.py`: 52 fecham, e as outras 8 são as divergências que o relatório da
  coleta já explica); todas as tabelas das páginas da RSSSF de 2002-2010 (`tabelas_rsssf.py`: 30 lidas, 16 fecham);
  campeão e vice contra a ecu-2 seguinte do banco e clubes nas duas divisões no mesmo ano (`acesso.py`).
- **Achados:**
  - ECU3-001 (alta) D-02: do 3º para baixo a ordem segue os pontos da campanha, não a Fase final. Erram 2005 (Venecia 3º,
    não Star Club), 2007 (LDU de Cuenca 3º), 2009 (UTE 3º, Quevedo 4º, Panamá 5º) e 2026 (Insutec 3º). Causa:
    `eh_mata()` da ecu-3 (vindo da uru-2) inclui "Fase final", e `ordem_final.ordem_fases` só trata como liga as fases de
    `_GRUPOS`. É código comum: `fase_final_banco.py` acha 67 edições do banco com a mesma cara para conferir (ex.: ecu-2
    2007, ecu-1 2001 e 2006).
  - ECU3-013 (média): a conferência só lê 60 tabelas. As tabelas sem ponto depois da posição (2007) e as com cidade no
    nome (2010) ficam fora, e por isso passaram os jogos errados do bloco C.
  - ECU3-014 (média) 2011: só a final e 2 clubes, embora a página da es tenha as tabelas das zonas e dos hexagonais.
  - ECU3-019 (baixa): os 3ºs que subiram em 2007 (LDU de Cuenca) e 2009 (UTE) estão sem observação. Os dois estão na ecu-2
    seguinte.
  - ECU3-020 (baixa) 2006: o Segundo Hoyos Jácome aparece como "rebaixado". A RSSSF diz que ele caiu na divisão da
    associação provincial, não da Segunda Categoría.
  - ECU3-024 (baixa) 2018: Alianza Cotopaxi e Duros del Balón "ascendidos" pela es, mas fora da ecu-2 2019 do banco.
- **Ok:** os acessos de 2003-2025 batem com a ecu-2 seguinte (campeão e vice). Em 2000-2002 subia só o campeão (a es diz
  "un solo boleto"), e os três estão lá. O pacote não tem rebaixados, e está certo: a Segunda Categoría não tem queda
  para baixo (o que há são os campeonatos provinciais). Os clubes que estão ao mesmo tempo na ecu-2 e na ecu-3 são todos
  homônimos mal ligados (ECU3-003, 004, 007 e 009).

## Bloco C — jogos e datas
- **Amostra:** a única fonte independente com jogos é a página da es de 2010 (`es2010_x_pacote.py`): 23 jogos. 21 placares
  são iguais. Nas 2 diferenças (Teodoro Gómez x Rocafuerte e Racing Junior x Politécnico), a tabela da RSSSF confirma o
  pacote, e o erro é da es. 19 datas são iguais; nas outras 4 a diferença é de 1 dia, e uma de 7 dias (a es agrupa datas).
  A tabela final de 2009 da es é igual à do pacote. Não há fonte independente para os jogos de 2002-2008 nem de 2011-2026
  (limite de fonte); para 2011-2026, a conferência interna da es fecha em 13 edições.
- **Achados:**
  - ECU3-008 (média) 2007: Valle del Chota 1-1 "Deportivo Cotopaxi" é contra o Deportivo Otavalo (erro da página; a
    tabela da página confirma). Explica o Cotopaxi com 2 jogos no mesmo dia e em dois grupos.
  - ECU3-009 (média) 2006: UT Loja 0-2 "LDU de Loja" é contra a LDU de Cuenca. A LDU de Loja estava na Serie B.
  - ECU3-010 (média) 2005: "Deportivo Cevallos 1-O Deportivo Patate" (letra O) foi descartado sem aviso.
  - ECU3-011 (média) 2010: "JVC FC awd Paladín 'S' [awarded to Paladín]" foi gravado sem vencedor, e o Paladín perde 3
    pontos.
  - ECU3-012 (média) 2003: 8 "Known results" ficaram com a data herdada do cabeçalho da zona anterior.
  - ECU3-022 (baixa): os 3 "lt" de 2004 e um jogo sem placar de 2010 estão fora da aba Jogos (D-36).
- **Varredura** (`varredura_pacote.py`): nenhum clube contra ele mesmo, nenhum jogo repetido, nenhuma data fora do ano.
  Os "2 jogos no mesmo dia" são o ECU3-002 (Patria 2026), o ECU3-008 (Cotopaxi 2007) e o ECU3-012 (2003). Os de 2007
  (Alfaro Moreno, Venecia, Quevedo e Panamá em 28/10) seguem a página, que põe "[Oct 28]" nas rodadas 5 e 6 do grupo H;
  é provável erro de data da fonte, e não há outra fonte para corrigir. "Semifinal" como fase em inglês é falso positivo. Os W.O. com placar ("awd" 2-0 e 3-0) seguem a regra
  do plano de coleta (o placar oficial); a D-59 é dos estaduais.
- **Defeitos que as outras coletas repetiram:** linha com placar que some sem aviso, sim (ECU3-010). "awd" sem vencedor,
  sim (ECU3-011). "lt" fora, sim (ECU3-022). Data herdada de cabeçalho, sim (ECU3-012). Tabela com posição sem ponto não
  lida, sim (ECU3-013). Pênaltis: estão no pacote nos mata-matas da amostra (2005, 2008 e
  2020-2025), sem conferência com a fonte jogo a jogo. Rebaixado a mais, sim
  (ECU3-020). "not continued" e título de grupo com data: não achei.

## Bloco D — gols e artilheiros
- Sem autores de gol e sem artilheiros. Pela D-75 está certo (a es dá goleadores só em alguns anos, sem 2ª fonte; ECU3-026,
  `nao-e-erro`).

## Bloco E — clubes
- **Conferido:** os 350 clubes do pacote contra o banco (`clubes_banco.py`: 130 já existem, 220 são novos e nenhum novo é
  cópia de um do banco); o artigo linkado e a bandeira da es em todas as tabelas de 2011-2026 contra o clube gravado
  (`links_wiki.py` e `provincia_wiki.py`); clube com jogos em dois grupos da mesma fase ou em dois confrontos da mesma
  rodada (`grupos_duplos.py`); e os casos do item 7 do recado da coleta.
- **Achados:**
  - ECU3-002 (alta) Patria 2025 e 2026: CS Patria (Guayas) e CSCD Patria (Los Ríos) num clube só (32 jogos em 2026, 4 nos
    32 avos de 2025).
  - ECU3-003 (média) "América" 2017-2018 = América de Ambato, gravado como América de Quito (que estava na ecu-2).
  - ECU3-004 (média) "Rocafuerte" 2012, 2013 e 2018 = Rocafuerte SC (Esmeraldas), gravado como Rocafuerte FC.
  - ECU3-005 (média) "Politécnico" 2023-2026 = Politécnico de Manabí, gravado como o Politécnico de Quito da ecu-1.
  - ECU3-006 (média) "Brasilia" 2014 = CD Brasilia (Cotopaxi), gravado como o de Quinindé.
  - ECU3-007 (média) "Deportivo Santo Domingo" 2026, gravado como a Sociedad Deportivo Santo Domingo da ecu-2 2026.
  - ECU3-023 (baixa) LDE Primero de Mayo e Primero de Mayo, ambos de Yantzaza: possível duplicado.
- **Item 7 do recado:** UT Loja ("Universidad Técnica de Loja" em 2004 e 2007, "Universidad Técnica Particular de
  Loja" em 2005 e 2006, os dois de Loja): provavelmente o mesmo clube (a UTPL); não achei prova contra. Águilas de 2007
  ("[Sangolquí, Pichincha]" na RSSSF) e Talleres (Santo Domingo): sem prova contra; ficam. Señor Montúfar 2026: a es linka
  o artigo do Inter de Quito, que não está no banco. Ficar separado está certo pela regra do Pas Hamedan. Os nomes
  "(Equador)" não têm homônimo no país, só fora dele: certo pela D-35. As identidades da coleta (Cuniburo = Vinotinto,
  José Terán = Independiente del Valle, Puerto Quito = Atlético Santo Domingo) estão conferidas (ECU3-025, `nao-e-erro`).
- **Escudos:** não há telas (a competição não está no site).

## Perguntas ao Guilherme (`decisoes_ECU3.md`)
- **ECU3-D1:** 1977 (Quevedo ou Milagro campeão) e os vices divergentes de 1975, 1976, 2000 e 2001 e os vazios de
  1978-1982. Recomendação B: Milagro em 1977; preencher 1978-1982 com o nome da es; nos outros vices, manter a RSSSF com
  nota.
- **ECU3-D2:** 1971, 1972 e 1974, quando as duas fontes dizem que só houve torneios provinciais. Recomendação B: edições
  com aviso, sem contar título.

## Arquivos
Scripts e saídas em `revisao/ECU3/`; páginas em `data/cache/revisao/ECU3/`; achados em `SCRATCH/RC6/achados_ECU3.csv`;
teste de carga em `SCRATCH/RC6/ECU3/carga_*.txt` (os bancos de teste foram apagados).
