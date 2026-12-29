# Terceira Divisão Peruana (`per-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/per-3/pacote/`, do código `coleta/per-3/` e do relatório `docs/coleta/per-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 20, de 2006 a 2026; 0 sem jogos.
- **Jogos:** 1474 (1471 com placar); **gols:** 4401; **gols com autor:** 3 (0%); **cartões:** 0.
- **Clubes:** 258; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 20 edições; **tabelas publicadas guardadas para conferência:** 130 linhas.
- **No banco:** ainda não; **último commit do pacote:** e9465198d.
- **Observação da competição:** 3º nível peruano de 2006 a 2026: a Copa Perú (2006-2024; 2020 sem torneio), torneio amador nacional cujo campeão sobe à 1ª divisão e o vice à 2ª, e a Liga 3 (2025 em diante). Da Copa Perú, só o mata-mata da Etapa Nacional (repescagem ou dezesseis avos até a final ou a fase final); as etapas distrital, provincial, departamental e regional e a primeira fase nacional ficam de fora. A Liga 3 inteira. Times B dos clubes da 1ª entram como clube à parte ("<clube> (reservas)").

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível peruano (per-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 20
edições de 2006 a 2026:
- Copa Perú (2006-2024; 2020 sem torneio): o 3º nível desde que a Segunda División virou nacional (2006); o campeão sobe à
  1ª divisão e o vice, à 2ª. Só as etapas nacionais organizadas pela federação (Etapa Regional e Etapa Nacional); as etapas
  distrital, provincial e departamental (centenas de clubes amadores por ano) ficam de fora. Uma edição por título da lista
  da RSSSF (perucuphist.html);
- Liga 3 (2025 em diante): o 3º nível oficial (a Copa Perú vira o 4º).
A Copa Perú de 1967 a 2005 (rota de acesso paralela à Segunda de Lima) e de 2025 em diante (4º nível) fica para uma
competição à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]: as páginas da Copa Perú de 2006 a 2009 (copaperu06.html a
  copaperu09.html, em data/coleta/per-3/rsssf/) e a seção da Copa Perú / Liga 3 das páginas anuais da per-1
  (data/coleta/per-1/rsssf/, só leitura) de 2010 em diante;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/per-3/wikipedia/es_<chave>.txt): a ficha (campeão, vice) e,
  em 2024, os jogos da Etapa Nacional (a RSSSF dá a primeira fase só com a tabela e o mata-mata numa forma que o leitor não
  lê).
```

**Fontes:** RSSSF: as páginas da Copa Perú de 2006 a 2009 (`data/coleta/per-3/rsssf/`) e a seção da Copa Perú e da Liga 3 das páginas anuais (`data/coleta/per-1/rsssf/`) de 2010 a 2022 e em 2025 e 2026, com datas, ida e volta (numa linha só: o mando da volta é presumido), pênaltis e tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/per-3/wikipedia/`): os jogos de 2023 e 2024 (a RSSSF de 2023 não tem um jogo dos dezesseis avos; a de 2024 não tem a Copa Perú) e a segunda fase e os play-offs da Liga 3 2026 (a RSSSF ainda não os tem); a ficha dá o vice e o campeão da Liga 3.

**Clubes:** a identidade segue a da per-2 e a da per-1 (`coleta/per-2/clubes_per2.py`, `coleta/per-1/clubes_per.py`); os clubes que só jogaram o 3º nível estão em `coleta/per-3/clubes_per3.py` (com as decisões de identidade no começo do arquivo). Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (e o da Wikipédia onde ela é a fonte). O desempate pela vaga na Liga 2 de 2025 (o vice da Liga 3 contra o vice da Copa Perú) é a fase "Desempate do acesso": não conta na tabela, e quem só o joga fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos; o campeão e o vice ficam em 1º e 2º. Pontos por vitória: 3.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2026.
- **Edições sem tabela para conferir** (12): 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2023, 2024.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 4 | 120 | 100% | 0% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 2010s | 10 | 397 | 100% | 0% | 6% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 957 | 98% | 0% | 76% | 13% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2006 a 2014: 16 clubes
- 2015 a 2018: 24 clubes
- 2019: 32 clubes
- 2021: 21 clubes
- 2022 a 2024: 32 clubes
- 2025 a 2026: 37 clubes

**Pontos por vitória:**

- 2006 a 2026: 3

**Nome oficial:**

- 2006 a 2024: Copa Perú <ano>
- 2025 a 2026: Liga 3 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2006 a 2007: mata-mata
- 2008: mata-mata + pontos corridos
- 2009 a 2015: mata-mata
- 2016 a 2019: mata-mata + pontos corridos
- 2021: mata-mata + pontos corridos + mata-mata
- 2022: mata-mata + pontos corridos
- 2023 a 2024: mata-mata
- 2025: 4 grupos + mata-mata + pontos corridos + mata-mata + desempate
- 2026: 4 grupos + mata-mata + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2006: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2009: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Pré-semifinal (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2014: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015: Repescagem (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016: Repescagem (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2017: Repescagem (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2018: Repescagem (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2019: Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2021: Segunda fase (mata_mata, jogo_unico); Terceira fase (mata_mata, jogo_unico); Liguilla nacional (liga); Fase preliminar dos playoffs (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Fase final (liga)
- 2023: Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Dezesseis avos de final (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (grupos, 4 grupos); Quartas de final (mata_mata, ida_volta); Liguillas (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)
- 2026: Primeira fase (grupos, 4 grupos); Quartas de final (mata_mata, ida_volta); Liguillas (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 20 edições

**Observações das edições:**

- nenhuma

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Total Chalaco: 1
- Juan Aurich: 1
- Sport Huancayo: 1
- León de Huánuco: 1
- Unión Comercio: 1
- Cusco FC: 1
- UTC: 1
- San Simón: 1
- Sport Loreto: 1
- Defensor La Bocana: 1
- Sport Rosario: 1
- Binacional: 1
- Pirata FC: 1
- Carlos Stein: 1
- ADT: 1
- Deportivo Garcilaso: 1
- ADA Jaén: 1
- Bentín Tacna Heroica: 1
- Sport Huancayo (reservas): 1
- Alianza Lima (reservas): 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2006 | Total Chalaco | Hijos de Acosvinchos |
| 2007 | Juan Aurich | Sport Águila |
| 2008 | Sport Huancayo | CNI |
| 2009 | León de Huánuco | Tecnológico Suiza Campo Verde |
| 2010 | Unión Comercio | Alianza Unicachi |
| 2011 | Cusco FC | Pacífico FC |
| 2012 | UTC | Alfonso Ugarte |
| 2013 | San Simón | Unión Huaral |
| 2014 | Sport Loreto | Unión Fuerza Minera |
| 2015 | Defensor La Bocana | Academia Cantolao |
| 2016 | Sport Rosario | Deportivo Hualgayoc |
| 2017 | Binacional | Atlético Grau |
| 2018 | Pirata FC | Alianza Universidad |
| 2019 | Carlos Stein | Deportivo Llacuabamba |
| 2021 | ADT | Alfonso Ugarte |
| 2022 | Deportivo Garcilaso | Comerciantes FC |
| 2023 | ADA Jaén | FC San Marcos |
| 2024 | Bentín Tacna Heroica | FC Cajamarca |
| 2025 | Sport Huancayo (reservas) | CNI |
| 2026 | Alianza Lima (reservas) | Ecosem Pasco |

**Rebaixados marcados na classificação:** 12 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Deportivo Municipal (1), Sport Bolognesi (1), Diablos Rojos (1), Rauker FC (1), ADT (reservas) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/per-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **peru2014 · 1730:** «2-1*/ 2-0» → «2-1 / 2-0  [Awd 3-0]»: a ida (2-1 no campo) foi dada 3-0 ao Sport Aguila (nota * da página): o asterisco quebrava a linha
- **peru2014 · 1734:** «* Sport Aguila won the game board by 3-0 because they did not meet Villafuerte Player fielding an Under-18 player .» → «»: nota da página (a ida dada 3-0 ao Sport Aguila), não é jogo: entra na linha da ida

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **2010 · peru2010:1318:** [data = 2010-12-08] PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- **2010 · peru2010:1319:** [data = 2010-12-08] PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- **2010 · peru2010:1328:** [data = 2010-12-15] PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- **2024 · wiki-es_2024:2261:** [m = Deportivo Municipal de Vice] o link do jogo na Wikipédia é o Deportivo Municipal de Vice (Piura), não o de Lima
- **2024 · wiki-es_2024:2275:** [v = Deportivo Municipal de Vice] o link do jogo na Wikipédia é o Deportivo Municipal de Vice (Piura), não o de Lima
- **2024 · wiki-es_2024:2638:** [m = Deportivo Municipal Pangoa] o link do jogo na Wikipédia é o Deportivo Municipal Pangoa (Junín), não o de Lima
- **2024 · wiki-es_2024:2653:** [v = Deportivo Municipal Pangoa] o link do jogo na Wikipédia é o Deportivo Municipal Pangoa (Junín), não o de Lima
- **2026 · peru2026:2002:** [data = None] jogo da 7ª rodada não jogado (dado 0-3 depois da exclusão do José María Arguedas): a página o põe sob "[Oct 10]", a data da 16ª rodada; fica sem data

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 14)

- **2025:** Rauker FC 0-3 Deportivo Ucrania (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 Ucayali FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 Nuevo San Cristóbal (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 Sport Huancayo (reservas) (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 ADT (reservas) (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 Ecosem Pasco (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Rauker FC 0-3 Deportivo Municipal Pangoa (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Deportivo Ucrania 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Ucayali FC 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Sport Huancayo (reservas) 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** ADT (reservas) 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** UD Ascensión 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Ecosem Pasco 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido
- **2025:** Deportivo Municipal Pangoa 3-0 Rauker FC (, rsssf:peru2025:1657) W.O.: o Rauker FC, desclassificado, perdeu por 0-3 os jogos que faltavam (nota da tabela do grupo C da RSSSF peru2025); jogo não disputado, sem data; mando presumido

### Divergências entre fontes já explicadas (`EXPLICACOES`, 41)

- **2006:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2006:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2006:** placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Universidad Andina 3-0 Senati FC (es 3-1)
- **2007:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2007:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2007:** placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Sport Vallejo 1-0 Sport Pizarro (es 2-1), Cooperativa Bolognesi 1-1 Deportivo Hospital (es 0-1) e Juan Aurich 1-0 Sport Vallejo (es 2-0)
- **2008:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas às quartas e a fase final (um quadrangular em Lima: a "Final" da página).
- **2008:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2009:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2009:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2010:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2010:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2011:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2011:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2012:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final, com a pré-semifinal U.T.C. x Académicos Alfred Nobel (jogo extra mandado pela federação: nota 2 da página). O Binacional foi desclassificado e o Deportivo Credicoop passou às quartas (nota 1).
- **2012:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2013:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2013:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2014:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- **2014:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2014:** placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Juventud América 2-2 Sport Loreto (es 0-0)
- **2015:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem (segunda fase) à final.
- **2015:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2016:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (um quadrangular: a "Final" da página).
- **2016:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2017:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (quadrangular).
- **2017:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2018:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (quadrangular). A liguilla da promoção (o vice e o 3º da Copa Perú contra clubes da Liga 2) fica de fora.
- **2018:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2019:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos às quartas e a fase final (quadrangular). A liguilla da promoção (contra clubes da Liga 2) fica de fora.
- **2019:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2021:** Copa Perú da pandemia, com formato próprio: entram as fases nacionais (segunda e terceira fases, em jogo único; a liguilla de 8 em Lima; os play-offs: preliminar, semifinal e final). A primeira fase (regional, ida e volta) fica de fora (opção B).
- **2021:** ADT x Unión Juventud (segunda fase): 0-0 e 5-6 nos pênaltis no campo; dado 3-0 ao ADT ("[Awd 3-0]" da página).
- **2022:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos às quartas e a fase final (quadrangular).
- **2022:** ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- **2023:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos à final, da Wikipédia em espanhol (a RSSSF não tem um jogo dos dezesseis avos).
- **2024:** Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos à final, da Wikipédia em espanhol (a página da RSSSF não tem a Copa Perú).
- **2025:** Liga 3 inteira. O Rauker FC desistiu: a tabela publicada lhe dá 16 derrotas por 0-3, mas a página só lista 2 desses jogos; os outros 14 entram como W.O. 3-0 para cada adversário, sem data e com o mando presumido (um jogo em casa de cada clube), pela nota da tabela do grupo C (PER3-006, parecer de 23/12/2026).
- **2025:** O desempate pela vaga na Liga 2 ("Requalification": o vice Estudiantil CNI contra o ANBA Perú, da Copa Perú) é a fase "Desempate do acesso": não conta na tabela, e o ANBA Perú fica fora da classificação.
- **2026:** Liga 3: a primeira fase da RSSSF; a segunda fase (a RSSSF tem 44 dos jogos; a Wikipédia, 47), as quartas, as semifinais e a final da Wikipédia em espanhol (na RSSSF, ainda "?  -  ?"). A "Tradición Copera 2026" que vem depois na página (torneio da LINFA) fica de fora.
- **2026:** Mudanças de nome durante a temporada (notas da RSSSF): Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle Sagrado FC, Alto Rendimiento JVM -> Corazón de León, FCR San Antonio -> Sporting Company: um clube só, com o nome de 2026. O José María Arguedas (junho) e o Corazón de León (agosto) foram excluídos pela LINFA: os jogos que faltavam saem 0-3 ("awarded").

### Identidade dos clubes

Regras em `coleta/per-3/clubes_per3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível peruano (per-3): os da per-2 (coleta/per-2/clubes_per2.py, que já inclui a per-1) mais os que só
jogaram o 3º nível (a Copa Perú de 2006 a 2024 e a Liga 3). As regras daqui vêm antes e casam o nome inteiro, por faixa de
anos.

Times reservas de clubes da 1ª ("Sport Huancayo "B"") entram como clube à parte, "<clube> (reservas)", como na per-2.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Peru)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Peru; escopo A: o 3º nível de cada época, 2006-2026: Copa Perú até 2024, Liga 3 de 2025 em diante). Ainda não está no banco.
- Da Copa Perú, só o mata-mata da Etapa Nacional (opção B, ok do Guilherme em 22/12): a Etapa Regional, a primeira fase nacional de 50 clubes e as etapas distrital, provincial e departamental ficam de fora (centenas de clubes amadores por ano), e podem entrar depois numa competição à parte, com a Copa Perú de 1967 a 2005 e a de 2025 em diante (4º nível).
- 2023, 2024 e os play-offs da Liga 3 2026 vêm da Wikipédia em espanhol (a RSSSF não os tem ou tem incompletos).
- Divergências jogos x tabela só na Liga 3 (2025: o Rauker FC desistiu e a página não lista os jogos dados 3-0; 2026: jogos que faltam nas duas fontes), explicadas no relatório.
- Identidade a conferir: UD Ascensión como um clube só (Huancavelica; a RSSSF põe "(Abancay)" em 2018 e 2019); "Centro Social" (2024) como o Centro Social Pariacoto; os Maristas de Huacho (CSD, "Maristas Huacho", Deportivo) juntos; as mudanças de nome de 2026 (Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle Sagrado FC, Alto Rendimiento JVM -> Corazón de León, FCR San Antonio -> Sporting Company) como um clube só; Deportivo Volante e Cultural Volante (Bambamarca) separados.
- 40 clubes sem cidade.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/per-3.md`):

- PERTI-004 (baixa) E clubes (cadastro duplicado) — 2007; 2012: Wikipédia es 'Club Sporting Pizarro' e en 'Sporting Pizarro': na Copa Perú 2007 o Sporting Pizarro (Tumbes) chegou à Etapa Nacional e caiu diante do Sport Vallejo (2-2 em Tumbes, 0-1 fora): é o 'Sport Pizarro' da RSSSF c
- PER3-001 (media) E clubes — 2018: Wikipédia en 'Pirata FC': fundado em 15/11/2015 em José Leonardo Ortiz como Molinos El Pirata (dono G&B Molinos), campeão da Copa Perú 2018 e na 1ª em 2019; en.wiki Copa Perú: 2018 'Pirata' | SUGESTÃO: um clube só, 'Pira
- PER3-002 (media) C W.O. e notas — 2019: RSSSF peru2019 (Copa Perú, 1/8 Finals): 'Miguel Grau - FC Carlos Stein 3-0 / 0-2 [3]' e '[3] Second leg awarded 0-3, FC Carlos Stein passes to 1/4 finals be better placed'; 'Asoc. Deportiva Tarma - Deportivo Municipal Ag
- PER3-003 (media) C W.O. — 2026: RSSSF peru2026 (Liga 3): 'both awarded 0-3'; tabela: Corazón de León A.R. 16 2 1 13 5-40 7, José Maria Arguedas 16 0 1 15 4-47 1 | SUGESTÃO: derrota dupla sem vencedor (como PER2-012); fonte: https://www.rsssf.org/tables
- PER3-004 (alta) B rebaixados — 2026: RSSSF peru2026 (Liga 3): '-. Corazón de León A.R. (Espinar) ... [Excluded][Relegated]' e '-. José Maria Arguedas (Andahuaylas) ... [Excluded][Relegated]' (linhas sem posição) | SUGESTÃO: rebaixado nos dois; fonte: https:
- PER3-005 (media) C datas — 2010: RSSSF peru2010 dá 'First Legs [Dec 5]' e 'Final, First Leg [Dec 12]'; Wikipédia es 'Copa Perú 2010' ({{Partidos}} com estádio e árbitro): semifinais de ida em 08/12/2010, final de ida em 15/12/2010 (volta 19/12) | SUGEST
- PER3-006 (media) B classificação — 2025: RSSSF peru2025 (Liga 3): Rauker FC '16 - 0 - 0 - 16 - 0  48 - 0 [*][Relegated]', 'automatically disqualified ... lost the following matches' (os 3-0 de cada adversário) | SUGESTÃO: criar os 14 W.O. que faltam (awd 3-0 pa
- PER3-007 (baixa) E clubes — 2007; 2012: RSSSF copaperu07: o vice de Tumbes vem como 'Sport Pizarro' e o mesmo clube joga o grupo A como 'Sporting Pizarro' | SUGESTÃO: um clube só, 'Sporting Pizarro' (Tumbes); fonte: https://www.rsssf.org/tablesp/copaperu07.htm
- PER3-008 (baixa) E clubes — 2014; 2015: Wikipédia es 'Copa Perú 2015' chama o clube de 2015 de 'Cristal Tumbes' (o nome da RSSSF de 2014, 'Sporting Cristal Tumbes'); RSSSF peru2015: 'Deportivo Cristal (Tumbes)' | SUGESTÃO: conferir (imprensa de Tumbes, dechala
- PER3-009 (baixa) C fases — 2015-2024: RSSSF (Copa Perú das páginas anuais) e Wikipédia es: confrontos de ida e volta (ou jogo único) com classificado; as oitavas e quartas do mesmo pacote já estão como mata_mata | SUGESTÃO: tipo mata_mata e formato_serie ida
- PER3-010 (baixa) C W.O. — 2021: RSSSF peru2021: '0-0 5-6p [Awd 3-0]' | SUGESTÃO: placar dado 3-0 sem pênaltis (pênaltis e 0-0 de campo só na observação); fonte: https://www.rsssf.org/tablesp/peru2021.html ; mexer em: coleta/per-3/importar.py (esp 'awd'
- PER3-011 (baixa) C placares — 2006; 2007; 2014: Wikipédia es 'Copa Perú 2006/2007/2014' (não usada pela coleta nesses anos): 3-1, 2-1, 0-1, 2-0 e 0-0; o classificado de cada série é o mesmo nas duas fontes | SUGESTÃO: procurar 3ª fonte (dechalaca.com, imprensa regiona

## 10. Arquivos e comandos

Código em `coleta/per-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa as fontes do 3º nível peruano: |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da per-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_per3.py` | Clubes do 3º nível peruano (per-3): os da per-2 (coleta/per-2/clubes_per2.py, que já inclui a per-1) mais os que só |
| `conferir.py` | Conferência de cada edição da per-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível peruano (per-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 20 |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível peruano (per-3), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível peruano (Copa Perú de 2006 a 2024, Liga 3 de 2025 em diante) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da per-3: as páginas da Copa Perú da RSSSF (copaperu06.html a copaperu09.html) e a seção da |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da per-2 (data/coleta/per-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/per-3/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em temporada de dois |

- Fontes baixadas: `data/coleta/per-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/per-3/pacote/`; relatório: `docs/coleta/per-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/per-3/baixar_wikipedia.py
python coleta/per-3/importar.py
python coleta/per-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py per-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

