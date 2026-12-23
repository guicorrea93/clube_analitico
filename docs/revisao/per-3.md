# Revisão: 3º nível peruano (`per-3`)

Revisor PER3, 23/12/2026 (1ª revisão). Pacote `data/coleta/per-3/pacote/` do commit `2c8553c8` ("Pendências da América do
Sul: identidade de clubes e os achados da arg-3"; antes `811e84e8`, a coleta). 20 edições, 1.459 jogos.

**Resumo.** O escopo da opção B está respeitado em todas as edições e os 20 campeões e 20 vices batem com a Wikipédia en;
168 de 173 placares da Etapa Nacional de 2006 a 2012 batem com a Wikipédia es (fonte que a coleta não usou nesses anos).
Os erros: o campeão de 2018 num cadastro separado do Pirata FC, uma nota da RSSSF aplicada ao jogo errado em 2019 (o ADT
perde um jogo que ganhou), 2 rebaixados de 2026 sem marca, a derrota dupla e os W.O. do Rauker FC fora da campanha, e as
datas das finais de 2010. 12 achados: 1 alto, 5 médios, 5 baixos e 1 `nao-e-erro`; nenhuma decisão nova.

## Banco e site
- Não está no banco local (`db/futebol.db` só tem per-1 e per-2) nem no site (`https://clubeanalitico.pages.dev/dados/per-3.js`
  devolve a página inicial) nem em `painel/dados/`. Sem telas; nenhum alto no ar.
- **Testes de carga:** OK nos dois testes (192 clubes novos contra o banco de hoje, 40 sem cidade). Bancos de teste
  apagados.

## Escopo (opção B, ok do Guilherme em 22/12)
- O 3º nível desde 2006: a Copa Perú de 2006 a 2024 (2020 sem torneio), só a Etapa Nacional organizada pela federação, e a
  Liga 3 inteira (2025-2026). Ficam fora as etapas distrital, provincial, departamental e regional, a primeira fase nacional
  de 50 clubes (2015-2024), a liguilla da promoção de 2018-2019 contra clubes da Liga 2, a "Tradición Copera 2026" e a
  Copa Perú de 1967-2005 e de 2025 em diante (4º nível), que fica para uma competição à parte.
- **O pacote respeita:** por edição, só as fases da Etapa Nacional: oitavas a final (2006-2014; 2008 com quadrangular
  final), repescagem + oitavas a final ou quadrangular (2015-2018), dezesseis avos a final ou quadrangular (2019, 2022-2024),
  2021 da segunda fase à final, e a Liga 3 com primeira fase, liguillas e playoffs. Nenhum jogo das etapas regionais (os
  jogos regionais que a Wikipédia es lista não casam com o pacote). As fases de mata-mata de 2015-2024 estão com o tipo
  errado (PER3-009).

## Fontes usadas (diferentes das da coleta)
- **Wikipédia en:** "Copa Perú" (campeão e vice de 1967 a 2026) e "Liga 3 (Peru)" (campeão, vice e 3º de 2025 e 2026);
  "Pirata FC".
- **Wikipédia es "Copa Perú <ano>"** de 2006 a 2022 (a coleta só usou 2023, 2024 e a Liga 3 2026): jogos da Etapa
  Nacional. Leitor `revisao/PER3/eswiki_x_pacote.py` (saída `SCRATCH/RC6/PER3/eswiki_x_pacote.txt`); bom de 2006 a 2012;
  de 2013 em diante a página muda de formato e quase não casa.
- **RSSSF:** notas e marcas de rebaixamento da Liga 3 (`peru2025`, `peru2026`) e as notas da Copa Perú de 2019.
- **Testados sem resultado:** transfermarkt não tem a Liga 3 nem a Copa Perú (`PER3` devolve a página de competições).

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 20 edições contra a en: 20 de 20 iguais nos dois (nomes de época: Total Clean = Total
  Chalaco, Real Garcilaso = Cusco FC, Pirata = Molinos El Pirata, San Marcos = FC San Marcos, Cajamarca = FC Cajamarca,
  Sport Huancayo II e Alianza Lima II = os reservas); 3º da Liga 3 igual (Universitario II em 2025, Sporting Cristal II em
  2026). PER3-012 (`nao-e-erro`).
- O campeão de 2018 está no cadastro "Molinos El Pirata", separado do Pirata FC da per-1 e da per-2 (PER3-001).

## Bloco B — classificação, rebaixados e acessos
- **D-02:** aplicada (fase alcançada; campeão e vice em cima; o "Desempate do acesso" de 2025, CNI x ANBA Perú, fora da
  tabela, com o ANBA Perú fora da classificação). Copa Perú: 12 edições sem tabela (mata-mata), as fases finais de grupo
  fecham com a RSSSF.
- **Acessos:** o campeão da Copa Perú está na per-1 do ano seguinte em todas as edições até 2019 e 2021-2022 (2018: o
  Pirata FC, cadastro diferente: PER3-001); o vice está na per-2 do ano seguinte, ou na per-1 quando subiu pela liguilla
  (2008 CNI, 2018 Alianza Universidad, 2019 Deportivo Llacuabamba); só o de 2014 (Unión Fuerza Minera) não aparece na
  per-2 de 2015 (pista para a coleta). Liga 3: Sport Huancayo (reservas) e CNI (2025) na per-2 de 2026.
- **Rebaixados da Liga 3:** 2025 bate (Sport Bolognesi, Juventud Santo Domingo, Diablos Rojos, Rauker FC); 2026 sem o José
  María Arguedas e o Corazón de León, excluídos ("-." sem posição): PER3-004.
- **Campanha:** a derrota dupla de 2026 vira vitória do visitante (PER3-003); os 14 W.O. do Rauker FC de 2025 não existem
  no pacote (PER3-006); as punições não entram na campanha calculada (o mesmo código da PER2-008; aqui só a Fase final de
  2022, Deportivo Garcilaso -6, sem efeito no título).

## Bloco C — jogos
- **Amostra (Wikipédia es, 2006-2012):** 173 jogos casados de 211; placar igual em 168 (os 5 diferentes são voltas e o
  classificado é o mesmo: PER3-011); data igual em 156 (quase todas as outras a ±1 dia; 2010 semifinais e final a +3 dias,
  com 2 clubes jogando 2 vezes em 12/12: PER3-005). 2013-2022: 35 casados (o leitor não pega o formato novo), 2014 Juventud
  América x Sport Loreto diverge (PER3-011).
- **Mando presumido da volta** ("ida e volta numa linha só"): conferido na mesma amostra; uma inversão só, num jogo de
  sede neutra (2008, quadrangular final em Lima).
- **Varredura** (`revisao/PER3/varredura_pacote.py`, `SCRATCH/RC6/PER3/varredura_saida.txt`): 2010 (datas, PER3-005);
  2026 4 clubes com 2 jogos no mesmo dia (10/10 e 28/10: a RSSSF põe a rodada 18 em 10/10 e parte da 17 em 28/10, já
  durante as liguillas; limite da fonte, a conferir quando houver outra); "Semifinal" e "Pré-semifinal" saem como inglês (falso positivo).
- **W.O. e notas:** 2019 nota [3] aplicada ao ADT x Agomarca (PER3-002); 2021 W.O. com pênaltis (PER3-010).

## Bloco D — gols e artilheiros
- Só 3 gols com autor (2008) e nenhum artilheiro no pacote. A en dá os artilheiros da Liga 3 (2025 Juan Martínez, Sport
  Huancayo II, 18; 2026 Jorge Jiménez, Unión Santo Domingo, 16): pista para a coleta, com 2ª fonte (D-75).

## Bloco E — clubes
- **Contra a per-1 e a per-2** (`revisao/PER3/clubes_parecidos.py`, 189 pares parecidos olhados): as decisões de 23/12
  valem (Alianza Unicachi, ADA Jaén, Los Chankas e o Deportivo Coopsol de Lima na Liga 3 2026). Erros: Molinos El Pirata =
  Pirata FC (PER3-001); UCV Moquegua (2023) = Deportivo Moquegua (PER2-017); Sport Pizarro = Sporting Pizarro (PER3-007);
  suspeita: Deportivo Cristal (Tumbes) 2015 = Sporting Cristal de Tumbes 2014 (PER3-008).
- **Onde a coleta pediu para olhar (item 7):** UD Ascensión um clube só, de Huancavelica: certo (Wikipédia es "Copa Perú
  2018": "UDA de Huancavelica"); Deportivo Volante e Cultural Volante, U.N.A.P. de Iquitos e Universitario UNAP de Puno,
  os "Deportivo Municipal <cidade>" separados: sem prova contra. As mudanças de nome de 2026 seguem as notas da RSSSF.
- Nenhum nome da per-3 existe no banco ligado a outro país.

## Bloco F — painel
- Não há: a per-3 não está no site nem em `painel/dados/`.

## Perguntas ao Guilherme
- Nenhuma nova. As identidades acima seguem a D-29 a (troca de nome = mesmo clube).
