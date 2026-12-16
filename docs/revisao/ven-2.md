# Revisão: 2ª divisão venezuelana (`ven-2`)

Revisor VEN2, 16/12/2026 (1ª revisão). Pacote `data/coleta/ven-2/pacote/` do commit 1cc43352 (`git log --oneline -2 --
data/coleta/ven-2`: só esse). A ven-2 está no banco local (`db/futebol.db`, competição 114) e o banco = pacote (48 edições,
4.259 jogos, 2.670 gols com autor, 15 artilheiros; as 34 linhas a mais na classificação são o campeão e o vice que a carga põe
nas edições sem tabela). Não está no site (`https://clubeanalitico.pages.dev/dados/ven-2.js` devolve a página inicial) nem em
`painel/dados/`, então não há telas (bloco F).

**Resumo.** Campeões das 47 edições com 2ª fonte e 45 de 46 vices batem com as listas (o 1980 é a Wikipédia que erra); 440 de
455 jogos de 2019-2026 batem com o Soccerway (10 das 15 diferenças são o "+1" que o Soccerway dá a quem ganha nos pênaltis), e
197 de 197 jogos de 2000/01-2001/02 com a Wikipédia es. Os erros sérios estão nas temporadas recentes, que vêm da Wikipédia: 2024
com a fase regular contada duas vezes, 2026 com 30 jogos e as tabelas faltando, 2025 sem 8 jogos do mata-mata e com a final
errada, 2016 com só 8 clubes, e nenhum rebaixado marcado de 2008/09 a 2018. 28 achados: 5 altos, 11 médios, 8 baixos e 4
`nao-e-erro`. O item 1 do recado da coleta (título de 2026) está resolvido: Barquisimeto nos pênaltis, 6-5.

## Fontes usadas (diferentes das da coleta)
- **Liga FUTVE (oficial, nova):** tabelas da fase regular de 2023 a 2026 (`https://ligafutve.org/table/liga-futve-2-<ano>-...`) e
  as fases finais de 2025 e 2026 (`https://ligafutve.org/clasificacion-liga-futve-2-fase-final-temporada-2025/`); notícia da final
  de 2026. Leitor: `revisao/VEN2/ligafutve.py`.
- **Soccerway:** 2019-2026 (o arquivo começa em 2019; ~110 jogos mais recentes de cada ano). Atenção: nos jogos decididos nos
  pênaltis, o placar do feed soma 1 gol ao vencedor (2020, 2022, 2023, 2024, 2026: 10 jogos); use só a data. Leitor
  `revisao/VEN2/sw_ler.py`, comparação `sw_x_pacote2.py`.
- **Wikipédia en** "Venezuelan Segunda División" (campeão e vice 1979-2026) e as páginas es de 2000/01-2010/11 (a coleta usou a
  RSSSF nesses anos; a Wikipédia só como ficha).
- Testados sem resultado: transfermarkt (só a temporada atual da Venezuela), ogol e ESPN (sem a 2ª, como diz a coleta).

## Bloco A — edições e títulos
- **Conferido:** campeão de 1962 contra o historial da es e de 1979 a 2026 contra a lista da en: 47 iguais (1944 só tem a
  RSSSF). Vice de 1979-2026 contra a en: 45 iguais. 2026 também pela Liga FUTVE e pelo Soccerway.
- **Ok / não é erro:** 1980 vice Unión Deportiva Valera (VEN2-025: a UD Lara das Wikipédias só existe de 1986 em diante);
  1995/96 sem torneio (VEN2-026: o Llaneros jogou a 1ª, venez96); 1962 Canarias (VEN2-028: está na ven-1 de 1963, coerente com
  o acesso; fica a nota de fonte única); 2026 campeão Barquisimeto (Liga FUTVE: "Barquisimeto 1-0 Lara (p. 6-5)").
- **Achados:** VEN2-003 (alta; 2025: faltam 6 jogos das quartas e as 2 semis Titanes x Miranda, a semifinal Dynamo x
  Trujillanos está como "Quartas", e a final é Titanes 1-2 e Trujillanos 2-1, não 1-0 e 3-1); VEN2-006 (média; 2026: os pênaltis
  6-5 e as datas 28/11 e 06/12 da final); VEN2-024 (baixa; Adecuación 2015 conta título, pergunta VEN2-D2).

## Bloco B — classificação, acesso e queda
- **Conferido:** as 77 linhas das tabelas oficiais de 2023-2026 contra as tabelas e os jogos do pacote
  (`revisao/VEN2/oficial_x_pacote.txt`); 2005/06 e 2006/07 contra as tabelas do Clausura da RSSSF; acesso e queda pela presença
  nas temporadas seguintes da ven-2 e da ven-1 (`acesso_queda.txt`) e pelas listas "Descendidos" da Wikipédia es
  (`descensos_wiki.txt`); a varredura do pacote (`varredura_pacote.py`, cópia da da par-2; saída `varredura_saida.txt`).
- **Achados:**
  - VEN2-001 (alta) 2024: a tabela "Clausura" da Wikipédia é a fase regular inteira (28 jogos, igual à oficial em 14 de 14), e o
    pacote ainda soma a "Apertura" (14): J de 42 a 48, pontos e ordem do 9º para baixo errados.
  - VEN2-002 (alta) 2026: 226 de 256 jogos da fase regular, sem grupo, e nenhuma tabela lida; CS Marítimo 14 jogos (28 na
    oficial). Os números de todos e a ordem do 9º ao 17º mudam (D-74).
  - VEN2-004 (alta) rebaixados: só 2007/08 marcado; faltam ~40 de 2005/06 e 2008/09 a 2018 (lista no achado); `REBAIXADOS`
    vazio em `coleta/ven-2/importar.py` (o mesmo defeito do PAR2-002).
  - VEN2-005 (alta) 2016: classificação só com os 8 dos quadrangulares; a "Tabla acumulada 2016" (24 clubes) não foi lida.
  - VEN2-010 (média) D-02 em 2005/06 e 2006/07: finalistas do Apertura em 3º e 4º, acima da tabela do Clausura que deu o título.
  - VEN2-011 (média) 2023: Yaracuyanos -6 pontos (resoluções da FVF) não aplicados.
  - VEN2-017, 018, 021 (baixas): tabelas da Wikipédia com V+E+D ≠ J (2018, 2019, 2025), fases fora de ordem, tabela da Serie de
    Ascenso de 2015 não lida.
- **Ok:** acesso: o campeão está na ven-1 seguinte em quase todos os anos; não estão: 2003/04 UD Marítimo (a ven-1 de 2004/05 tem
  o Deportivo ItalMaracaibo como clube novo), 2021 Titanes e 2023 Ureña (a ven-1 de 2022 e a de 2024 não têm clube novo); são
  dados da ven-1, não conferidos aqui. Quem cai da ven-1 aparece na ven-2 seguinte. A promoção contra a 1ª ("Desempate da promoção") fica fora da tabela: o RC5-137 não foi herdado (VEN2-027). Os
  cortes de 2004/05 (Aspirantes, linha 1401) e 2005/06 (Torneo de Ascenso y Permanencia, linha 1295) estão certos (RSSSF:
  3º nível e série mista).

## Bloco C — jogos e datas
- **Amostra por década:** 2000s: 197 jogos de 2000/01 e 2001/02 contra as matrizes e listas da Wikipédia es: 197 iguais;
  2009/10: 226 casados, 218 iguais (2 são W.O. com o placar original; 6 de fonte única cada); 2002/03 e 2008/09: as matrizes da
  es têm um resultado por par (3 turnos) ou estão desalinhadas, inconclusivo. 2010s: 2010/11 com 308 casados e 258 iguais
  (as diferenças estão em duas linhas da matriz que o casamento por nome confundiu, inconclusivo); 2011/12-2018 sem fonte
  independente (o Soccerway começa em 2019; a RSSSF não tem a 2ª depois de 2010/11). 2020s: Soccerway 455 casados, 440 iguais;
  das 15 diferenças, 10 são o "+1 dos pênaltis" do Soccerway e 5 são erros do pacote (VEN2-012: 3 de 2020, que a tabela da
  própria Wikipédia também desmente; VEN2-003: a final de 2025). Datas iguais em 431 de 435 (4 com 1 dia de diferença).
- **Itens do recado:** 2026 (VEN2-006, resolvido); 2004/05 e 2005/06 (cortes certos); times B sem "B" (Caracas 2000-2011,
  Trujillanos 2005/06, Mineros 2012/13, Zamora 2017: conferidos pela ven-1, certos).
- **Achados:** VEN2-013 (média; "[Dec ?]", "[Sep ?]", "[Oct ?]" herdam a data do bloco anterior: 2 jogos com mês errado), VEN2-014
  (média; 2010/11 Tucanes x Angostura com as datas das jornadas erradas da Wikipédia), VEN2-015 (média; finais do Apertura e do ano
  misturadas em 2003/04, 2004/05 e 2006/07), VEN2-019 (baixa; datas que o Soccerway tem em 2022, 2024 e 2025), VEN2-020 (baixa;
  mando trocado em 3 jogos de 2021, sem 3ª fonte), VEN2-022 (baixa; grupos "A"/"B" do `acerta_grupos()` herdado do PAR2-007, sem
  grupo falso).
- **Defeitos de 16/12 da coleta:** RC5-137 não herdado; PAR2-002 herdado (VEN2-004); PAR2-003 não se aplica (nenhum "Relegated"
  lido); PAR2-007 só no nome dos grupos (VEN2-022); RC5-033 (intervalo "[May 27-30]"): os intervalos das páginas são da Copa
  Venezuela, não da 2ª; a variante "[Mês ?]" é o VEN2-013.
- **Varredura:** sem clube contra ele mesmo, jogo repetido ou data fora do ano; "2 jogos no mesmo dia" só em 2010/11 (VEN2-014);
  "pódio x final" de 2006/07 e "Final com jogos demais" de 2003/04 são o VEN2-015; "fase em inglês" (Semifinal) é falso positivo.

## Bloco D — gols e artilheiros
- **Conferido:** os 15 artilheiros contra os "Topscorers" da RSSSF: 7 iguais (2002/03-2006/07, 2008/09, 2009/10).
- **Achado:** VEN2-016 (média; D-75: 2007/08 e 2010/11-2016 só pela ficha da Wikipédia; grafia "Zamir Valoyes" em 2006/07).

## Bloco E — clubes
- **Conferido:** os 147 clubes contra a ven-1 (67 em comum) e a ven-copa (104 em comum): nome, cidade e estado iguais em todos;
  contra todos os clubes do banco pelo nome sem acento (D-35); licenças compradas separadas como na ven-1 (Guaros x UPEL Nacional,
  Atlético El Vigía x ItalMaracaibo, Titanes x Casa D'Italia, Real Frontera x REDI Colón; D-29 a 2 e D-90).
- **Achados:** VEN2-007 (média; Deportivo Miranda = Deportivo Italia renomeado em 2023), VEN2-008 (média; "Falcón FC" junta com o
  "Falcon FC" brasileiro), VEN2-009 (média; a ven-copa liga o "El Vigía" de 2017-2025 ao El Vigía FC; pergunta VEN2-D1), VEN2-023
  (baixa; Peninsulares x Salineros de Araya, pergunta VEN2-D3).
- **Ok:** Universidad de Los Andes = ULA FC / Unión Local Andina (2020-2022); Academia Rey = Barquisimeto SC; Hermanos
  Colmenárez (Inter de Barinas no Soccerway); Atlético Zamora (até 2005) x Zamora FC, como a ven-1.
- **Escudos:** fora (o pacote não traz escudos; ficam com o agente 1 na carga).

## O que não deu para conferir
- 1944-1998/99: só campeão e vice; não há tabelas ou jogos em outra fonte.
- Jogos e datas de 2011/12 a 2018 (sem fonte independente; 2011/12-2014/15 sem nenhuma data no pacote).
- As matrizes da Wikipédia es de 2002/03 e 2008/09 (formato de 3 turnos e células sem placar).

## Perguntas ao Guilherme
- **VEN2-D1:** El Vigía FC (anos 1990) e Unión Atlético El Vigía (2001-2006): um clube só? Recomendação: separados (como está)
  até 2ª fonte; a ven-copa tem de seguir a ven-1/ven-2 em 2017-2025.
- **VEN2-D2:** Adecuación 2015 da 2ª conta título? Recomendação: sim (as três fontes contam; a D-47 é da 1ª).
- **VEN2-D3:** Peninsulares de Araya = Salineros de Araya? Recomendação: separados até 2ª fonte.

Arquivos: achados e decisões no scratchpad da sessão (`RC6/achados_VEN2.csv`, `RC6/decisoes_VEN2.md`); scripts em
`revisao/VEN2/`; páginas baixadas em `data/cache/revisao/VEN2/`.
