# Revisão: 3º nível uruguaio (`uru-3`)

Revisor URU3, 16/12/2026 (1ª revisão). Pacote `data/coleta/uru-3/pacote/` do commit 04970464 ("Coleta 3º nível uruguaio
(uru-3): 111 edições, 2.840 jogos"). A liga está no banco local (`db/futebol.db`, competição 168) e o banco é igual ao pacote
(111 edições, 2.840 jogos, a classificação igual; o banco acrescenta o campeão das 80 edições sem tabela). Não está no site
(`https://clubeanalitico.pages.dev/dados/uru-3.js` devolve a página inicial) nem em `painel/dados/`, então não há telas
(bloco F).

**Resumo.** Os campeões batem com a Wikipédia es em 106 das 111 edições (as outras 5, 1913 e 1932-1935, dependem de decisão), e os
acessos de 2009/10 a 2025 fecham com a uru-2 do banco; 151 de 153 placares de 2024 batem com a Wikipédia es. O erro sério é o
vice e a ordem: 10 dos 32 vices de 1994-2026 diferem da es, 7 por erro do pacote (1994, 1999, 2010/11, 2020, 2023, 2025, 2026):
a regra do 3º acesso copiada da uru-2, a "Tabla Anual" oficial ignorada e 7 jogos de 1999 descartados pelo filtro de notas.
24 achados (URU3-001 a 024): 5 altos, 10 médios, 6 baixos e 3 `nao-e-erro`; 2 decisões para o Guilherme.

## Fontes usadas (diferentes da base da coleta, que é a RSSSF)
- **Wikipédia es "Primera División Amateur de Uruguay"** (Ediciones disputadas 1972-2026: campeão, resultado, subcampeón,
  outros acessos, goleador, notas) e **"Tercera categoría de fútbol en Uruguay"** (Títulos por año 1913-2026, com subcampeón e
  terceiro). Texto em `revisao/URU3/es_primera_amateur.txt` e `es_tercera_categoria.txt`.
- **Wikipédia es "Torneo Apertura/Clausura de la Primera División Amateur 2024"** (as únicas páginas de temporada do 3º nível).
- **Wikipédia es "Segunda División Amateur de Uruguay"** (a Divisional D desde 2021, para os acessos da D).
- A RSSSF só para ver o texto que a coleta leu (as tabelas e as notas das mesmas páginas).
- Testados sem resultado: ogol ("Serviço Temporariamente Suspenso"), Soccerway (sem a liga, 404). A API da Wikipédia estava
  limitando (429); usei o HTML das páginas.

## Bloco A — edições e títulos
- **Conferido:** campeão das 111 edições contra as duas páginas da es (`revisao/URU3/acesso.py`): 1972-2026 54 de 54, 1942-1971
  30 de 30 (1948 sem campeão nas duas), Extra 22 de 22 fora 1913 e 1932-1935 (URU3-022, `nao-e-erro`). Vice de 1994-2026 (32
  edições com vice na es): 22 iguais.
- **Achados:**
  - URU3-001 (alta) 1999: vice Huracán; o certo é Uruguay Montevideo, que perdeu a "Promotion Final" de 3 jogos (o pacote
    perdeu 7 jogos de 1999, ver bloco C).
  - URU3-002 (alta) 2010/11 e 2020: vice Platense e Basáñez; o certo é Colón, finalista. A regra `playoff_acesso` (ano >= 2009,
    do URU2-001) foi copiada da uru-2, mas no 3º nível a final decide o título ("Final ... between winners Tabla Anual and
    winners semifinal").
  - URU3-003 (alta) 2023 e 2025: vice Basáñez e Durazno; o certo é Cooper e Huracán de Paso de la Arena, 2º da Tabla Anual
    e promovidos (a RSSSF e a es).
  - URU3-004 (alta) 1994: vice Villa Teresa; o certo é Juventud (2º da Liguilla Final; es).
  - URU3-005 (alta) 2026: vice Deutscher FK, que é o 13º do Torneo Final. O 2º do Torneo Final é o Colonia, mas falta a
    última rodada e o Segundo Ascenso; a es já dá "Ascensos: Bella Vista y Bella Italia". Vice vazio até fechar (D-01/D-30).
  - URU3-009 (média) 2011/12: sem vice; Canadian (Table Anual da RSSSF e es).
  - URU3-015 (baixa): os vices de 1913-1993 que a es tem (9 de 1974-1993 e 11 da Extra/Intermedia), com a nota de fonte única
    (precedente URU2-002).
  - URU3-016 (baixa) 1996 (Salus na es) e 2012/13 (Uruguay Montevideo na es): divergência de critério ou de fonte. Manter, com
    nota.
  - URU3-017 (baixa): a edição "2007/08" é o campeonato de 2007 (jogos de agosto a dezembro de 2007; RSSSF: "championship
    2007"; es: 2007).
  - URU3-020 (média, D2) 1913: Independencia (RSSSF) ou Defensor (es)? O Independencia é também o campeão da 2ª em 1913.
  - URU3-021 (média, D1) 1932-1935: a es põe no 3º nível a Intermedia da Liga Amateur (Wilson, Montevideo Olimpia, Maroñas,
    Miramar). A uru-2 já usa a Primera da Liga Amateur como 2º nível.
- **Fontes:** https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_Amateur_de_Uruguay ;
  https://es.wikipedia.org/wiki/Tercera_categor%C3%ADa_de_f%C3%BAtbol_en_Uruguay ; https://www.rsssf.org/tablesu/uru3champ.html ;
  https://www.rsssf.org/tablesu/uruexchamp.html

## Bloco B — classificação, acesso e queda
- **Conferido:** as 30 classificações contra a soma dos jogos, com e sem as fases "Desempate", contando os W.O. sem placar
  (`revisao/URU3/recalc.py`); a ordem de 8 temporadas contra a "Tabla Anual" da RSSSF (`tabla_anual.py`); os acessos contra a
  uru-2 seguinte do banco, os clubes nas duas divisões no mesmo ano e os que caem da uru-2 (`acesso.py`); a varredura do
  pacote (`varredura_pacote.py`, cópia da bol-2).
- **Achados:**
  - URU3-003 (alta): onde a página traz a Tabla Anual (2011/12 em diante), a ordem é calculada por fase alcançada e pontos com
    o mata-mata, não pela Tabla Anual. Afeta os vices de 2023 e 2025, o 3º de 2014/15 (Potencia acima do Albion) e o 4º de 2024
    (Colonia acima do Durazno).
  - URU3-004 (alta) 1994: só a 1ª fase, com 7 dos 10 clubes; faltam Villa Española, Huracán e Parque del Plata.
  - URU3-005 (alta) 2026: a ordem põe os semifinalistas do Torneo Inicial acima do Torneo Final (Colonia, o 2º, aparece em 8º).
  - URU3-006 (média) 1998: a final Cerrito x Villa Teresa e o playoff de março de 1999 Villa Teresa x El Tanque Sisley (vaga na
    2ª) estão dentro da "Fase final". Com isso o El Tanque, clube da uru-2 de 1998, aparece em 4º na uru-3.
  - URU3-009 (média) 2011/12: sem classificação, embora a Table Anual de 14 clubes esteja na página.
  - URU3-010 (média): RC5-137 herdado. Os desempates de 2002, 2006, 2008/09, 2021 e 2024 somam na tabela (10 linhas).
  - URU3-011 (média): punições ignoradas (1998 Platense -2, 1999 -5, 2002 -3, 2010/11 Oriental -12, 2020 Platense -3).
  - URU3-018 (baixa) 2006: Huracán Buceo e Villa Española (excluídos antes de jogar) estão na tabela com 0 jogos.
- **Ok:** fora os casos acima, a classificação = soma dos jogos em todas as edições. O campeão de 2009/10 a 2024 está na uru-2
  seguinte; os outros promovidos também (2021 La Luz; 2022 Oriental, Bella Vista e Potencia; 2023 Cooper; 2024 Central Español).
  2007 e 2008/09: o Oriental não subiu (a es explica: requisitos administrativos; em 2009/10 não jogou). Nenhum clube na uru-2 e
  na uru-3 no mesmo ano, fora o El Tanque em 1998 (URU3-006). Os 2 novos de 2026 (Deportivo LSM e Los Gorriones) são os
  promovidos da Divisional D em 2025 (es).
- **Rebaixados:** nenhum, e está certo (URU3-023, `nao-e-erro`). A es diz que "no existen los descensos hacia esa divisional";
  o REBAIXADOS vazio (VEN2-004, PAR2-002) não faz falta aqui.
- **Fontes:** https://www.rsssf.org/tablesu/uru94.html ; uru98 ; uru2012 ; uru2023 ; uru2024 ; uru2025 ; uru2026 (mesma pasta)

## Bloco C — jogos e datas
- **Amostra:** a única fonte independente com jogos é a es de 2024 (Apertura e Clausura). Casei 153 jogos (11 do Alto Perú
  ficaram fora por causa do nome) e 151 placares são iguais. As 2 diferenças não são erro: a final do Apertura com o mando
  trocado e a final do Clausura listada pela es como jogo de série (`revisao/URU3/wiki2024_saida.txt`). A es só tem a data das
  3 primeiras rodadas, então não há amostra de datas. Os anos 1990, 2000 e 2010 não têm fonte independente: os jogos só
  existem na RSSSF (limite de fonte).
- **Achados:**
  - URU3-001 (alta) 1999: o filtro "linha de nota que repete o jogo" (`coleta/uru-3/conferir.py`) apaga as linhas que terminam
    em 5 letras e ponto. O abreviado "Uruguay Mvdeo." cai nele: saem 7 jogos (5 da liga e 2 da final). É o único caso da
    coleta (o log só tem 1999).
  - URU3-007 (média): títulos da página que a coleta não reconhece viram jogos da fase anterior. Casos: "Apertura Playoff",
    "Clausura Playoff" e "Championship Final" de 2004; as semifinais e a final do Apertura e a final do Clausura de 2024 e 2025.
    A Final Promoción de 2024 está sem data.
  - URU3-008 (média): o Clausura de 2017, 2024 e 2025 tem 2 séries, mas tudo está no grupo "B"; o Cooper de 2026 está sem grupo.
    É o mesmo tipo do PAR2-007 (`acerta_grupos`).
  - URU3-019 (baixa) 2006: Huracán x Boston River aparece duas vezes, uma como "abd" e outra com o "result stood" de 01/11.
- **Varredura:** nenhum clube contra ele mesmo, nenhum jogo repetido e nenhuma data fora do ano. Os "2 jogos no mesmo dia" de
  2006 são o URU3-019. "Pódio x final" em 2010/11, 2020, 2024 e 2026 aponta o URU3-002 e o URU3-005 (em 2024 a "Final" é a Final
  Promoción, não a do título: certo). "Semifinal" como fase em inglês é falso positivo. Os outros abandonados com jogo
  refeito (2017, 2018, 2023, 2026) estão certos, com o "abd" fora da tabela. Os W.O. em que o resultado do campo vale (2020,
  2022, 2024-2026) entram na tabela pela observação: certo.
- **Defeitos de 16/12 da coleta América do Sul:**
  - RC5-137: herdado (URU3-010).
  - VEN2-004 e PAR2-002 (rebaixados): não se aplicam (URU3-023).
  - PAR2-007 (acerta_grupos): parecido (URU3-008).
  - BOL2-001 (tabela e jogos da mesma fase somados duas vezes): não herdado. As tabelas são só de conferência; a única edição
    só com tabela é 1994 (URU3-004 é outro defeito).
  - VEN2-001/005 e BOL2-009 (leitor da Wikipédia, "{{fecha|d|m|}}"): não se aplicam. A uru-3 não lê a Wikipédia: os arquivos
    `wikipedia_jogos.py` e `wiki_tabelas.py` estão na pasta, mas não são usados.
  - RC5-033 (datas com intervalo): não achei intervalos no 3º nível.
  - Novo: o filtro de notas do `conferir.py` (URU3-001). O código é o mesmo da uru-1 e da uru-2, mas lá não apagou nada.

## Bloco D — gols e artilheiros
- **Conferido:** os 19 artilheiros contra a coluna "Goleador" da es e os "Topscorers" das páginas da RSSSF. Batem 2000, 2003,
  2013/14, 2018, 2020 e 2023-2026. Gols com autor nunca passam do placar (varredura).
- **Achados:**
  - URU3-013 (média), pela D-75: divergem 1999, 2010/11, 2019 e 2022; os empates de 2007/08, 2015/16 e 2021 estão incompletos;
    1998 (Bazzano: RSSSF e es) falta.
  - URU3-014 (baixa): 184 autores de 1999 com o nome começando por ": ".

## Bloco E — clubes
- **Conferido:** os 71 clubes contra o banco, pelo nome sem acento: o mesmo cadastro (nome, cidade e departamento) dos que
  estão na uru-1, na uru-2 e na uru-copa. Os 12 novos não colidem com clube de outro país. A exceção é o Independencia, que
  já junta com o Independência brasileiro no painel (CL4-004, já conhecido).
- **Pontos do recado da coleta:**
  - Sportivo x Deportivo Italiano: certo na uru-3 (a es dá o Deportivo Italiano fundado em 1999). Mas a uru-copa, já no site,
    chama o mesmo "Italiano" de 2022-2023 de Sportivo Italiano (URU3-012, média).
  - Huracán: certo nos jogos ("Huracán" de 1954 em diante é o de Paso de la Arena; os títulos de 1960 e 1967 são do Huracán
    Buceo). Nas tabelas de 2006 e 2007/08, "CSyD Huracán [Paso de la Arena]" foi ligado ao Huracán Buceo (URU3-018).
  - Campeões da Extra "de Montevideo": sem outra fonte que dê a cidade. Os nomes batem com a es.
  - "CA Artigas (Artigas)" de 2023-2026: o mesmo cadastro da uru-2, que já decidiu que é o Artigas de Montevideo com o mando
    no departamento de Artigas (D-29 a 1). Falta a nota da cidade (URU3-024, `nao-e-erro`).
  - Identidade (D-29 a, caso Pas Hamedan/D-90): não achei compra de vaga nem refundação nos clubes da uru-3. Montevideo City
    Torque = o "CA Torque" da RSSSF; Miramar, Misiones e Miramar Misiones separados, como na uru-2.
- **Escudos:** fora (o pacote não traz escudos; ficam com o agente 1 na carga).

## Bloco F — painel e documentação
- Sem telas: a liga não está no site. Banco = pacote (`revisao/URU3/pacote_x_banco.py`).
- A ficha diz "No banco: ainda não", mas o banco local já tem a uru-3. É o mesmo aviso do BOL2-023; não registrei de novo.

## O que não deu para conferir
- Jogos e datas de 1996-2023: só a RSSSF tem.
- Vices e tabelas de 1913-1993: só a lista da es (fonte única).
- 2026: a última rodada do Torneo Final e o Segundo Ascenso.

## Perguntas ao Guilherme
- **URU3-D1:** 1932-1935: o 3º nível é a Extra da AUF (hoje) ou a Intermedia da Liga Amateur (Wilson, Montevideo Olimpia,
  Maroñas, Miramar)? Recomendação: a Intermedia da Liga Amateur, coerente com a uru-2.
- **URU3-D2:** 1913: Independencia (RSSSF; também campeão da 2ª no mesmo ano) ou Defensor (es)? Recomendação: Defensor, com
  nota.

Arquivos: achados e decisões no scratchpad da sessão (`RC6/achados_URU3.csv`, `RC6/decisoes_URU3.md`); scripts e saídas em
`revisao/URU3/`; páginas baixadas em `data/cache/revisao/URU3/`.
