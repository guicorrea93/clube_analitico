# 3ª divisão peruana (Copa Perú, Liga 3) — coleta de dados

Gerado por `python coleta/per-3/importar.py`. Pacote em `data/coleta/per-3/pacote/`.

**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível de cada época, de 2006 a 2026. **Edições:** 20: a Copa Perú de 2006 a 2024 (o 3º nível desde que a Segunda División virou nacional; 2020 sem torneio, pela pandemia), uma edição por título da lista da RSSSF (`perucuphist.html`), e a Liga 3 (2025 e 2026). A Copa Perú de 1967 a 2005 (rota de acesso paralela à Segunda de Lima) e de 2025 em diante (4º nível) fica para uma competição à parte.

**Clubes da Copa Perú (opção B, ok do Guilherme, 22/12/2026):** só o mata-mata da Etapa Nacional, organizado pela federação: a repescagem (2015-2018) ou os dezesseis avos (2019, 2022-2024) até a final, e a fase final em grupo quando houve (2008, 2016-2019, 2022); em 2021 (pandemia), da segunda fase à final. Ficam de fora as etapas distrital, provincial e departamental, a Etapa Regional (2006-2014, 2021) e a primeira fase nacional de 50 clubes (2015-2024): centenas de clubes amadores por ano, com grafias soltas. A liguilla da promoção de 2018 e 2019 (contra clubes da Liga 2) também fica de fora.

**Fontes:** RSSSF: as páginas da Copa Perú de 2006 a 2009 (`data/coleta/per-3/rsssf/`) e a seção da Copa Perú e da Liga 3 das páginas anuais (`data/coleta/per-1/rsssf/`) de 2010 a 2022 e em 2025 e 2026, com datas, ida e volta (numa linha só: o mando da volta é presumido), pênaltis e tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/per-3/wikipedia/`): os jogos de 2023 e 2024 (a RSSSF de 2023 não tem um jogo dos dezesseis avos; a de 2024 não tem a Copa Perú) e a segunda fase e os play-offs da Liga 3 2026 (a RSSSF ainda não os tem); a ficha dá o vice e o campeão da Liga 3.

**Clubes:** a identidade segue a da per-2 e a da per-1 (`coleta/per-2/clubes_per2.py`, `coleta/per-1/clubes_per.py`); os clubes que só jogaram o 3º nível estão em `coleta/per-3/clubes_per3.py` (com as decisões de identidade no começo do arquivo). Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (e o da Wikipédia onde ela é a fonte). O desempate pela vaga na Liga 2 de 2025 (o vice da Liga 3 contra o vice da Copa Perú) é a fase "Desempate do acesso": não conta na tabela, e quem só o joga fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos; o campeão e o vice ficam em 1º e 2º. Pontos por vitória: 3.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 2006 | 16 | 30 (30) | 62 | 0 | 0 / 0 | Total Chalaco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 16 | 30 (30) | 67 | 0 | 0 / 0 | Juan Aurich | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 16 | 30 (30) | 83 | 3 | 0 / 0 | Sport Huancayo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 16 | 30 (30) | 73 | 0 | 0 / 0 | León de Huánuco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 16 | 30 (30) | 100 | 0 | 0 / 0 | Unión Comercio | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 | 16 | 30 (30) | 59 | 0 | 0 / 0 | Cusco FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 | 16 | 31 (31) | 96 | 0 | 0 / 0 | UTC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 | 16 | 30 (30) | 83 | 0 | 0 / 0 | San Simón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 | 16 | 30 (30) | 92 | 0 | 0 / 0 | Sport Loreto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 24 | 46 (46) | 150 | 0 | 0 / 0 | Defensor La Bocana | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 24 | 46 (46) | 160 | 0 | 1 / 0 | Sport Rosario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 24 | 46 (46) | 149 | 0 | 2 / 0 | Binacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 24 | 46 (46) | 155 | 0 | 1 / 0 | Pirata FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 32 | 62 (62) | 206 | 0 | 1 / 0 | Carlos Stein | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 21 | 47 (47) | 139 | 0 | 1 / 0 | ADT | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 32 | 62 (62) | 197 | 0 | 1 / 0 | Deportivo Garcilaso | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 32 | 55 (55) | 189 | 0 | 0 / 0 | ADA Jaén | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 32 | 55 (55) | 148 | 0 | 0 / 0 | Bentín Tacna Heroica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 37 | 370 (370) | 1025 | 0 | 8 / 0 | Sport Huancayo (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 37 | 368 (368) | 1168 | 0 | 8 / 1 | Alianza Lima (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 2006

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Universidad Andina 3-0 Senati FC (es 3-1)

### 2007

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Sport Vallejo 1-0 Sport Pizarro (es 2-1), Cooperativa Bolognesi 1-1 Deportivo Hospital (es 0-1) e Juan Aurich 1-0 Sport Vallejo (es 2-0)

### 2008

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas às quartas e a fase final (um quadrangular em Lima: a "Final" da página).
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2009

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2010

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- corrigido — Unión Comercio x Deportivo Hospital (2010-12-08): PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- corrigido — Alianza Unicachi x ADT (2010-12-08): PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- corrigido — Unión Comercio x Alianza Unicachi (2010-12-15): PER3-005: a RSSSF (peru2010) dá "First Legs [Dec 5]" nas semifinais e "Final, First Leg [Dec 12]", o mesmo dia das voltas das semifinais; a Wikipédia em espanhol ("Copa Perú 2010", {{Partidos}} com estádio e árbitro) dá as idas das semifinais em 08/12/2010 e a ida da final em 15/12/2010 (volta em 19/12)
- abandonado/suspenso, sem valer — Sport Victoria ADT (2010-11-28): abandoned at 0-0, ADT qualified

### 2011

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2012

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final, com a pré-semifinal U.T.C. x Académicos Alfred Nobel (jogo extra mandado pela federação: nota 2 da página). O Binacional foi desclassificado e o Deportivo Credicoop passou às quartas (nota 1).
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2013

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2014

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a Etapa Regional e as etapas distrital, provincial e departamental ficam de fora; das oitavas à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- placar da RSSSF x Wikipédia em espanhol, sem 3ª fonte (PER3-011): fica a RSSSF, com o mesmo classificado nas duas: Juventud América 2-2 Sport Loreto (es 0-0)
- decidido fora de campo — Sport Águila 2-1 Player Villafuerte (2014-11-02): awarded 3-0

### 2015

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem (segunda fase) à final.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2016

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (um quadrangular: a "Final" da página).
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2017

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (quadrangular).
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2018

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; da repescagem às quartas e a fase final (quadrangular). A liguilla da promoção (o vice e o 3º da Copa Perú contra clubes da Liga 2) fica de fora.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2019

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos às quartas e a fase final (quadrangular). A liguilla da promoção (contra clubes da Liga 2) fica de fora.
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta
- decidido fora de campo — Deportivo Llacuabamba 2-2 Carlos Stein (2019-12-01): awarded 0-3, Res.100-CJ-FPF-2019
- decidido fora de campo — Carlos Stein 2-0 Miguel Grau (Abancay) (2019-11-03): ida e volta numa linha só; mando da volta presumido; volta dada 3-0 pela federação (nota da página)

### 2021

- Copa Perú da pandemia, com formato próprio: entram as fases nacionais (segunda e terceira fases, em jogo único; a liguilla de 8 em Lima; os play-offs: preliminar, semifinal e final). A primeira fase (regional, ida e volta) fica de fora (opção B).
- ADT x Unión Juventud (segunda fase): 0-0 e 5-6 nos pênaltis no campo; dado 3-0 ao ADT ("[Awd 3-0]" da página).
- decidido fora de campo — ADT 0-0 Unión Juventud (Peru) (2021-10-10): 5-6p [Awd 3-0][Daniel Hernani Tovar Stadium, Comas]; awarded 3-0; pênaltis em campo 5-6

### 2022

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos às quartas e a fase final (quadrangular).
- ida e volta numa linha só na RSSSF ("Nov 04/12  A - B  1-0 / 0-1"): os dois placares do lado do primeiro clube; a volta na casa do segundo (mando presumido), na segunda data; os pênaltis vão na volta

### 2023

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos à final, da Wikipédia em espanhol (a RSSSF não tem um jogo dos dezesseis avos).
- decidido fora de campo — Juan Pablo II 1-1 Deportivo Huracán (Peru) (2023-10-15): o tribunal deu 3-0 (nota da Wikipédia)
- decidido fora de campo — Miguel Grau (Abancay) 2-0 Deportivo Moquegua (2023-11-05): o tribunal deu 0-3 (nota da Wikipédia)

### 2024

- Copa Perú: só o mata-mata da Etapa Nacional (opção B); a primeira fase nacional (a tabela de 50 clubes, sem os jogos na página) e as etapas distrital, provincial e departamental ficam de fora; dos dezesseis avos à final, da Wikipédia em espanhol (a página da RSSSF não tem a Copa Perú).
- corrigido — Deportivo Municipal de Vice x Ecosem Pasco (2024-11-17): o link do jogo na Wikipédia é o Deportivo Municipal de Vice (Piura), não o de Lima
- corrigido — Ecosem Pasco x Deportivo Municipal de Vice (2024-11-24): o link do jogo na Wikipédia é o Deportivo Municipal de Vice (Piura), não o de Lima
- corrigido — Deportivo Municipal Pangoa x Juventud Cautivo (2024-11-17): o link do jogo na Wikipédia é o Deportivo Municipal Pangoa (Junín), não o de Lima
- corrigido — Juventud Cautivo x Deportivo Municipal Pangoa (2024-11-24): o link do jogo na Wikipédia é o Deportivo Municipal Pangoa (Junín), não o de Lima

### 2025

- Liga 3 inteira. O Rauker FC desistiu: a tabela publicada lhe dá 16 derrotas por 0-3, mas a página só lista 2 desses jogos; os outros 14 entram como W.O. 3-0 para cada adversário, sem data e com o mando presumido (um jogo em casa de cada clube), pela nota da tabela do grupo C (PER3-006, parecer de 23/12/2026).
- O desempate pela vaga na Liga 2 ("Requalification": o vice Estudiantil CNI contra o ANBA Perú, da Copa Perú) é a fase "Desempate do acesso": não conta na tabela, e o ANBA Perú fica fora da classificação.
- RC5-497: os 48 jogos das Liguillas, que vinham todos no grupo "4" (o último título "Group 4" da RSSSF antes das rodadas), ficam nos grupos A a D (as tabelas "Group 1" a "Group 4" da RSSSF, os mesmos clubes dos grupos A a D da Wikipédia em espanhol). Entre os eliminados na mesma fase, a posição no grupo publicada (com a bonificação da 1ª fase) e, na mesma posição, a Tabla Acumulada da Wikipédia em espanhol, no lugar dos pontos do grupo: 7º Unión Santo Domingo e 8º Alianza Lima B (2ºs de grupo, caídos nas quartas; antes ao contrário, pelo saldo do grupo); 9º Valle Sagrado e 10º Juventud Cautivo (3ºs); 15º Nuevo San Cristóbal e 16º Deportivo Lute (4ºs). Pódio e rebaixados iguais
- D-263/D-74: ordem dentro da fase alcançada pela Tabla Acumulada (wiki-es_2025:4596 (jogos diferentes: Ecosem Pasco 15 x 16))
- rebaixados: RSSSF x Wikipédia: Deportivo Municipal só na Wikipédia (ficha da Wikipédia (es_2025)); marcado (não joga a edição seguinte)
- rebaixado nas fontes (nota da tabela publicada ("Relegated")), mas joga a edição seguinte desta liga: Juventud Santo Domingo, não marcado
- rebaixados: Deportivo Municipal, Diablos Rojos, Rauker FC, Sport Bolognesi (fontes: Wikipédia; Wikipédia e RSSSF)
- decidido fora de campo — Cultural Volante 2-1 Sport Bolognesi (2025-04-26): awarded 0-3
- decidido fora de campo — Diablos Rojos Cienciano (reservas) (2025-04-26): awarded 0-3
- decidido fora de campo — Unión Huaral Centro Social Pariacoto (2025-04-27): awarded 3-0
- decidido fora de campo — Ecosem Pasco UD Ascensión (2025-04-29): awarded 0-3
- decidido fora de campo — Nuevo San Cristóbal Rauker FC (2025-05-04): didn’t played, awarded 3-0
- decidido fora de campo — Rauker FC UD Ascensión (2025-05-11): didn’t played, awarded 0-3][*
- decidido fora de campo — Unión Huaral Juventud Santo Domingo (2025-06-09): awarded 0-3
- decidido fora de campo — Melgar (reservas) Diablos Rojos (2025-06-12): awarded 0-3
- decidido fora de campo — Sport Bolognesi 4-0 Carlos Stein (2025-07-12): awarded 0-3
- decidido fora de campo — Ecosem Pasco 2-2 Deportivo Ucrania (2025-07-19): awarded 0-3
- decidido fora de campo — Ucayali FC UD Ascensión (2025-07-30): awarded 3-0
- decidido fora de campo — Diablos Rojos Melgar (reservas) (2025-08-03): awarded 0-3

### 2026

- Liga 3: a primeira fase da RSSSF; a segunda fase (a RSSSF tem 44 dos jogos; a Wikipédia, 47), as quartas, as semifinais e a final da Wikipédia em espanhol (na RSSSF, ainda "?  -  ?"). A "Tradición Copera 2026" que vem depois na página (torneio da LINFA) fica de fora.
- Mudanças de nome durante a temporada (notas da RSSSF): Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle Sagrado FC, Alto Rendimiento JVM -> Corazón de León, FCR San Antonio -> Sporting Company: um clube só, com o nome de 2026. O José María Arguedas (junho) e o Corazón de León (agosto) foram excluídos pela LINFA: os jogos que faltavam saem 0-3 ("awarded").
- RC5-497: os 48 jogos das Liguillas, que vinham sem grupo (a Wikipédia dá o grupo numa coluna da seção "Resultados"), ficam nos grupos A a D das tabelas da página; os 46 jogos da 1ª fase sem grupo também (o Juventud Santo Domingo, fora da tabela do grupo A da RSSSF (16 J e 6-2-6 na linha), e os excluídos Corazón de León e José María Arguedas, na linha "-." do grupo D, pelo grupo dos adversários). Entre os eliminados na mesma fase, a posição no grupo publicada (com a bonificação da 1ª fase: no grupo D o Melgar B é 1º com +2; pelos jogos seria o Ecosem Pasco, pelo saldo) e, na mesma posição, a Tabla Acumulada, no lugar dos pontos do grupo: 5º Melgar B e 6º Amigos Siempre Amigos (1ºs de grupo, caídos nas quartas); 11º Sporting Company e 12º Universitario B (3ºs); 13º Deportivo Ucrania e 14º Juan Aurich, 15º Cultural Volante e 16º UD Ascensión (4ºs). Pódio e rebaixados iguais
- tabela publicada x jogos — wiki-es_2026:3724: Amigos Siempre Amigos tabela [6, 5, 0, 1, 14, 2] jogos [6, 5, 0, 1, 14, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2026:3724: Deportivo Ucrania tabela [6, 1, 1, 4, 11, 17] jogos [6, 1, 1, 4, 11, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — José María Arguedas x ANBA Perú (None): jogo da 7ª rodada não jogado (dado 0-3 depois da exclusão do José María Arguedas): a página o põe sob "[Oct 10]", a data da 16ª rodada; fica sem data
- D-263/D-74: ordem dentro da fase alcançada pela Tabla Acumulada (wiki-es_2026:4296 (jogos diferentes: Corazón de León 14 x 16; José María Arguedas 14 x 16))
- rebaixados: RSSSF x Wikipédia: José María Arguedas só na RSSSF (RSSSF (peru2026, linha 1818)); marcado (não joga a edição seguinte; sem edição seguinte para conferir)
- rebaixados das fontes não reconhecidos como clube desta edição: Def. José María Arg.
- rebaixados: ADT (reservas), Amazon Callao, Carlos Stein, Corazón de León, Deportivo Coopsol, José María Arguedas, Juventus FC (Huamachuco), Ucayali FC (fontes: RSSSF; Wikipédia e RSSSF)
- decidido fora de campo — Carlos Stein Juventud Cautivo (2026-05-31): awarded 0-3
- decidido fora de campo — UD Ascensión Nuevo San Cristóbal (2026-05-31): awarded 0-3
- decidido fora de campo — Melgar (reservas) Sporting Company (2026-08-29): awarded 3-0
- decidido fora de campo — Nacional FBC (Mollendo) Corazón de León (2026-08-29): awarded 3-0
- decidido fora de campo — José María Arguedas Patriotas FC (2026-08-29): awarded 0-3
- decidido fora de campo — Valle Sagrado FC José María Arguedas (2026-09-02): awarded 3-0
- decidido fora de campo — AD Tahuishco UD Ascensión (2026-07-05): awarded 0-3][Originally 4-0
- decidido fora de campo — José María Arguedas Corazón de León (2026-10-01): both awarded 0-3
- decidido fora de campo — Corazón de León Melgar (reservas) (2026-09-16): awarded 0-3
- decidido fora de campo — José María Arguedas ANBA Perú (s/d): awarded 0-3
- decidido fora de campo — Nacional FBC (Mollendo) José María Arguedas (2026-07-27): awarded 3-0
- decidido fora de campo — José María Arguedas Cienciano (reservas) (2026-08-03): awarded 0-3
- decidido fora de campo — José María Arguedas Sporting Company (2026-08-10): awarded 0-3
- decidido fora de campo — Centro Social Pariacoto Pacífico FC (2026-08-19): awarded 0-3
- decidido fora de campo — ANBA Perú Corazón de León (2026-08-19): awarded 3-0
- decidido fora de campo — José María Arguedas Melgar (reservas) (2026-08-19): awarded 0-3
- decidido fora de campo — Corazón de León Nacional FBC (Mollendo) (2026-08-23): awarded 0-3
- decidido fora de campo — Patriotas FC José María Arguedas (2026-08-23): awarded 3-0
- decidido fora de campo — Cienciano (reservas) Corazón de León (2026-09-30): awarded 3-0
- decidido fora de campo — José María Arguedas Valle Sagrado FC (2026-09-30): awarded 0-3
- decidido fora de campo — Deportivo Coopsol Centro Social Pariacoto (2026-09-06): awarded 3-0, Originally 1-2
- decidido fora de campo — Corazón de León José María Arguedas (2026-09-06): both awarded 0-3
- decidido fora de campo — Melgar (reservas) Corazón de León (2026-10-05): awarded 3-0
- decidido fora de campo — ANBA Perú José María Arguedas (2026-10-10): awarded 3-0
- decidido fora de campo — Corazón de León Patriotas FC (2026-10-10): awarded 0-3
- decidido fora de campo — Juventus FC (Huamachuco) Carlos Stein (2026-10-10): awarded 0-3
- decidido fora de campo — Valle Sagrado FC Corazón de León (2026-10-14): awarded 3-0
- decidido fora de campo — José María Arguedas Nacional FBC (Mollendo) (2026-10-14): awarded 0-3
- decidido fora de campo — Deportivo Ucrania Deportivo Municipal Pangoa (2026-10-17): awarded 3-0
- decidido fora de campo — Sporting Company Corazón de León (2026-10-17): awarded 3-0
- decidido fora de campo — Cienciano (reservas) José María Arguedas (2026-10-17): awarded 3-0
- decidido fora de campo — Juventus FC (Huamachuco) Juventud Cautivo (2026-10-17): awarded 0-3
- decidido fora de campo — Juan Aurich 0-3 Juventud Cautivo (2026-10-24): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

