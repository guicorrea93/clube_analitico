# Revisão: 3º nível paraguaio (`par-3`)

Revisor PAR3, 23/12/2026 (1ª revisão). Pacote `data/coleta/par-3/pacote/` do commit 2c8553c8 ("Pendências da América do
Sul: identidade de clubes e os achados da arg-3"; antes, 492d2db3). A liga não está no banco local (`db/futebol.db`, só
leitura: nenhuma competição `par-3`) nem no site (`https://clubeanalitico.pages.dev/dados/par-3.js` devolve a página
inicial) nem em `painel/dados/`. Por isso não há telas (bloco F) e nenhum achado está no ar. Teste de carga: OK nos dois
testes (`par-3: 83 edições, 4024 jogos, 10 clubes novos -> OK`; aviso: 8 clubes sem cidade). O banco de teste foi apagado.

**Resumo.** Os 83 campeões batem com a Wikipédia en, es e pt, os vices com a en (1997-2025) e a pt (44 de 45), os 37
rebaixados com as fichas da es, e o campeão de cada ano está na par-2 seguinte nos 26 anos em que dá para ver. Os três
General Caballero e os 61 clubes estão certos contra o banco. Sem fonte independente para os jogos: a RSSSF é a única
de 2000 a 2010 e a Wikipédia es de 2012 a 2026. Os defeitos: 2004 com os números de 167 dos 210 jogos (PAR3-001) e um
W.O. de 2006 contra a regra da própria coleta (PAR3-002). 13 achados: 0 altos, 2 médios, 6 baixos e 5 `nao-e-erro`.
Nenhuma decisão para o Guilherme.

## Fontes usadas (diferentes das da coleta)
- **Wikipédia en "Primera División B Metropolitana"**: campeões de 1939 a 2025 (cita a RSSSF), vices de 1997 a 2025,
  artilheiros de 2005 a 2008: https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana
- **Wikipédia pt "Primera División B Metropolitana"**: campeões e vices de 1952 a 1996 (cópia da es):
  https://pt.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana
- **Wikipédia es, páginas de clube:** "Club General Bernardino Caballero" (Luque), "Club General Caballero (Juan León
  Mallorquín)", "Club Silvio Pettirossi".
- **Banco local:** par-1, par-2 e par-copa (acesso, queda e identidade).
- **Testados sem resultado:** Soccerway (só a 1ª divisão e a Intermedia), transfermarkt (sem a Primera B paraguaia),
  apf.org.py (página da Primera B só com notícias de 2026; os resultados não estão no HTML), páginas en de 2023 e 2024
  (só a tabela). As páginas es de 2005-2010 não têm os jogos.

## Bloco A: edições e títulos
- **Conferido:** campeão das 83 edições contra a en (83), a es (83) e a pt (1952-1996); vice contra a en (1997-2025, 28)
  e a pt (1952-1996, 45). Script `revisao/PAR3/campeoes.py`, saída `campeoes_saida.txt`.
- **Resultado:** 83 de 83 campeões; 28 de 28 vices na en; 44 de 45 na pt. O vice de 1971 é Fernando de la Mora na es e
  Sportivo Ameliano na pt (PAR3-005, baixa). Os times B campeões ficam como "(reservas)", como a es e a en (PAR3-010).
- 1945-1947 sem torneio, 1954 não terminou e 2020 cancelado: certo nas três listas.

## Bloco B: classificação, acesso e queda
- **Conferido:** acesso e queda de 1999 a 2026 contra a par-2 do banco e as fichas da es (`revisao/PAR3/sobe_desce.py`,
  saída `sobe_desce_saida.txt`); os 37 rebaixados contra as fichas "descendidos" (2005-2026) e a "Final Standing" da
  RSSSF (2004); as repescagens contra o 2º nível seguinte; a D-02 nas edições com fases; a varredura do pacote
  (`varredura_pacote.py`, cópia da da arg-3; `varredura_saida.txt`).
- **Ok (PAR3-011):** campeão na par-2 seguinte em 26 de 26 anos (1999-2025). O vice sobe direto em 2005, 2006, 2008,
  2009, 2011, 2019, 2022 e 2024 e pela repescagem em 2012-2015, 2021 e 2025. Os 9 vencedores das repescagens que estão no
  pacote estão na par-2 seguinte. Os 37 rebaixados batem e nenhum volta no ano seguinte. O Sport Colombia, que some em
  2018, foi excluído (licença negada), não rebaixado. Desempates e repescagens ficam fora da tabela, como manda o plano.
- **Achados:**
  - PAR3-001 (média) 2004: a ordem é a da "Final Standing", mas os números são de 22 ou 23 jogos (são 28) e os pontos
    recalculados (Pettirossi 54, e não 58; General Díaz 2º com 39, abaixo do Trinidense com 41). Faltam as punições de
    -1 (General Díaz) e -6 (Colegiales).
  - PAR3-003 (baixa) 2015: quatro ajustes de ±3 sem o motivo; a página diz que foram dois protestos ganhos.
  - PAR3-006 (baixa) 2011 e 2014 sem classificação, embora a es dê a ordem, os pontos e os rebaixados (2011 Silvio
    Pettirossi; 2014 Atlántida e Presidente Hayes); 1964 tem as tabelas de pontos das duas séries na RSSSF.
  - PAR3-007 (baixa) 2000: classificação de 18 jogos (3 ou 4 por clube), com o vice em 2º com 0 pontos.
- **Divergências tabela x jogos da coleta (2005, 2006, 2008, 2010, 2017-2019, 2022-2024):** sem 3ª fonte (a RSSSF não
  tem o 3º nível depois de 2010; nenhuma outra fonte tem os jogos). As explicações dela batem com as páginas.

## Bloco C: jogos e datas
- **Amostra por década:** não deu. A RSSSF é a única fonte dos jogos de 1964 e de 2000-2010 (as páginas es desses anos
  só têm a tabela) e a Wikipédia es, a única de 2012-2026 (Soccerway, transfermarkt e ogol não têm a Primera B; a APF só
  tem notícias). O que deu: a soma dos jogos contra as tabelas da RSSSF e da es (o que a coleta já fez) e a coerência
  interna (varredura).
- **Varredura:** nenhum clube contra ele mesmo, jogo repetido, clube com 2 jogos no dia ou data fora do ano. "Semifinal"
  como fase em inglês é falso positivo. Sem data: 1964, 2000, 2002, 2003 (a RSSSF não dá) e 26 jogos de 2012-2025.
- **Repescagens (2012-2025):** as 9 conferem com quem subiu, inclusive as 6 decididas nos pênaltis.
- **Achados:** PAR3-002 (média; 2006 Pilcomayo x Resistencia como W.O. sem gols, quando as duas tabelas e a classificação
  contam o 1-0 de campo: o jogo some do site e classificação e jogos não fecham); PAR3-008 (baixa; fases de 1964 fora de
  ordem e textos da edição); PAR3-009 (`nao-e-erro`; o "beat" de 2002 e o "bt" de 2004 ficam fora, com nota, e não viram
  W.O.).

## Bloco D: gols e artilheiros
- Sem gols com autor no pacote.
- **Achado:** PAR3-004 (baixa): os 6 artilheiros de 2006-2010 têm uma fonte só (a RSSSF; a lista da en a copia), contra
  a D-75.

## Bloco E: clubes
- **Conferido:** os 61 clubes contra o banco (`revisao/PAR3/clubes_x_banco.py`, saída `clubes_x_banco_saida.txt`) e os
  casos do recado (item 7).
- **Ok:** 51 clubes já no banco, com o mesmo nome e a mesma cidade; 10 novos, sem homônimo no banco. Os três General
  Caballero separados, o de Campo Grande em Luque (a es: "barrio Palma Loma de la ciudad de Luque") e o JLM só na
  repescagem de 2018, coerentes com a par-copa nova (PAR3-012). O banco ainda tem a par-copa antiga, com os jogos do de
  Campo Grande no de Zeballos Cué: falta a recarga já pedida em 23/12. O 8 de Diciembre de Caacupé e o 3 de Febrero de
  Assunção estão certos. O "Independiente" de 2000-2008 é o de Campo Grande, o vice de 2008 na en e na es. O "Silvio
  Pettirossi (Encarnación)" da RSSSF de 2000 ficou como o de Assunção, a escolha mais provável, sem 3ª fonte (PAR3-013).
- **Escudos:** fora (o pacote não traz escudos).

## Bloco F: painel e documentação
- Sem telas (fora do banco e do site).
- **Achado:** PAR3-008 (baixa): o formato "sem jogos (só a tabela final)" aparece nas 59 edições que não têm tabela; 1964
  tem duas observações que se contradizem; 2013 tem `num_clubes` 0 com 14 clubes na classificação.

## Defeitos conhecidos da coleta América do Sul
- `REBAIXADOS` vazio (VEN2-004, ARG3-002): **não herdado** (o `rebaixados_wiki()` lê as fichas da es; 37 de 37 certos).
- Fases "Desempate" somadas (RC5-137): não herdado.
- `NIVEL_FASE` com o título no playoff (ARG3-003): não se aplica (o título sai da tabela).
- Pênaltis e prorrogação: os pênaltis das 6 repescagens decididas assim estão lidos.
- "bt"/"beat" como W.O.: não herdado (PAR3-009). Mas o W.O. de 2006 contraria a regra do placar de campo (PAR3-002).
- Artilheiro de uma fonte só (D-75): herdado (PAR3-004).

## O que não deu para conferir
- Os placares e as datas, por falta de fonte independente (ver bloco C). Para cobrir: as notícias da ABC Color, da Última
  Hora e da APF, jogo a jogo, sem lote.
- O vice de 1971 e o Pettirossi de 2000, sem 3ª fonte.

## Perguntas ao Guilherme
- Nenhuma.

Arquivos: achados no scratchpad da sessão (`RC6/achados_PAR3.csv`); scripts e saídas em `revisao/PAR3/`; páginas baixadas
em `data/cache/revisao/PAR3/`; teste de carga em `RC6/PAR3/carga.log`.
