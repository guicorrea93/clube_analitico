# Revisão: 2ª divisão chilena (`chi-2`)

Revisor CHI2, 23/12/2026 (1ª revisão). Pacote `data/coleta/chi-2/pacote/` do commit 2c8553c8 ("Pendências da América do
Sul: identidade de clubes e os achados da arg-3"; antes 7b851971, "Coleta 2ª divisão chilena (chi-2): 89 edições, 14.187
jogos"). De um commit para o outro só mudou a cidade do General Velásquez (Puchuncaví para San Vicente de Tagua Tagua). A
liga não está no banco local (`db/futebol.db` só tem chi-1 e chi-copa do Chile) nem no site
(`https://clubeanalitico.pages.dev/dados/chi-2.js` devolve a página inicial). Por isso não há telas (bloco F) e nenhum alto
está no ar. Teste de carga: OK nos dois testes (89 edições, 14.187 jogos, 12 clubes novos; aviso: 1 clube sem cidade).

**Resumo.** Os campeões batem com três listas que a coleta não usou para esses anos: en, pt e o historial da es. São 74 de
75 de 1952 a 2026 e 12 de 12 antes de 1952. A exceção é 1954, que é o O'Higgins Braden (pergunta D1). Os vices batem em 71
de 75; 1984, 1985, 1986 e 1988 estão errados. O resto não aguenta uma conferência:
- as classificações de 1976-1991 misturam clubes da 1ª divisão, zonas e liguillas;
- de 2008 a 2015/16 as tabelas são somadas duas vezes;
- faltam 39 rebaixados;
- as punições não viram ajuste (2024: Barnechea 6º, quando na tabela ele é 16º com -45);
- 109 jogos da es não foram lidos (o "limite de fonte" de 2018 é defeito do leitor);
- 4 das 11 artilharias estão erradas.

Os placares de 2019-2026 batem com o transfermarkt em 1.918 de 1.923. São 30 achados: 9 altos, 10 médios, 7 baixos e 4
`nao-e-erro`. Há 3 perguntas ao Guilherme.

## Fontes usadas (diferentes das da coleta)
- **Listas de campeões e vices:**
  - Wikipédia en "Campeonato Nacional Primera B" (List of champions): https://en.wikipedia.org/wiki/Campeonato_Nacional_Primera_B
  - pt "Campeonato Chileno de Futebol - Segunda Divisão" (cita o Almanaque de Gatica e a RedGol)
  - es "Liga de Ascenso de Chile" (Historial e "Goleadores por torneo"; a coleta só usou o historial de 2021 a 2026)
  - en e es "Serie B Profesional", "División de Honor Amateur" e "División de Ascenso de Chile" (antes de 1952)
  - es "Club Deportivo O'Higgins" e "Club de Deportes Santa Cruz"
  - leitor: `revisao/CHI2/campeoes_listas.py` (saída `campeoes_listas_saida.txt`)
- **Campos "ascendidos"/"descendidos" das fichas es de cada temporada** (cache da coleta, que leu só campeão, vice e
  goleador): `descensos_es.py`.
- **Transfermarkt:**
  - `gesamtspielplan` da Liga de Ascenso (CL2B, saison_id 2017-2025 = temporadas 2018-2026) e da liguilla (CL2P): `tm.py`;
  - as outras temporadas não estão no transfermarkt (CL2B vazio antes de 2018; CHL2 e CH2C com poucos jogos).
- **Vizinhos no banco e nos pacotes:** chi-1 (banco), chi-copa (banco e pacote), chi-3 (pacote): `clubes_x_banco.py`,
  `sobe_desce.py`.
- **Testadas sem resultado:**
  - Soccerway (a página da Primera B redireciona para a inicial);
  - as páginas es de 1952-2011 (só tabelas e as finais, sem os jogos; `es_x_pacote.py`).
- A RSSSF (fonte da coleta) foi relida só para ver o que o leitor deixou de fora (`titulos_rsssf.py`, `ajustes.py`).

## Bloco A — edições e títulos
- **Conferido:**
  - campeão e vice das 77 edições de 1952 a 2026 contra en, pt e es;
  - as 12 edições antes de 1952 contra en e es.
- **Campeões:** 74 de 75 iguais; 12 de 12 antes de 1952.
  - 1954 "O'Higgins" é o O'Higgins Braden: CHI2-001 (alto), pergunta D1.
  - 1974 Santiago Morning certo nas três listas: CHI2-028, `nao-e-erro`.
  - 1960 e 1963 com o Green Cross de Santiago, como manda a D-25 a, embora a RSSSF e a es somem esses títulos no Deportes
    Temuco: CHI2-029.
- **Vices:** 71 de 75. Errados 1984 (Concepción), 1985 (Fernández Vial), 1986 (O'Higgins) e 1988 (Unión San Felipe), todos
  pela tabela da zona: CHI2-002 (alto).
  - Antes de 1952 só há vice em 1945 e 1947; en e es dão mais 9: CHI2-020 (baixo).
- **Edições antes de 1952:**
  - a es e a en dão a Serie B até 1943, a "División de Ascenso" de 1943 a 1951 (com 1946) e a DIVHA de 1949 a 1953;
  - o pacote segue a lista da RSSSF ("1946 not held", "1950-51 not held") e chama 1943-1948 de DIVHA;
  - CHI2-019 (médio), pergunta D2.

## Bloco B — classificação, acesso e queda
- **Conferido:**
  - varredura do pacote (`varredura_pacote.py`, cópia da da arg-3): 230 avisos, explicados abaixo;
  - acesso e queda das 74 passagens de temporada contra a chi-1 seguinte, a chi-3 seguinte e as fichas es (`sobe_desce.py`,
    `descensos_es.py`);
  - pontos das tabelas publicadas contra pv*V+E (`ajustes.py`);
  - as fases da RSSSF contra as do pacote, de 1952 a 2011 (`titulos_rsssf.py`).
- **Achados altos:**
  - CHI2-003, 1984-1986: a classificação é só a tabela da Zona Norte.
    - os campeões de 1985 e 1986 ficam fora;
    - Zona Sur, liguillas e as finais (que a RSSSF tem) ficam de fora.
  - CHI2-004, 1987-1988: sem as tabelas da fase regular; a classificação tem 5 e 9 clubes.
    - clubes da 1ª divisão dentro (Lota 1987, O'Higgins 1988);
    - o campeão de 1988 fica fora.
  - CHI2-005, 1976-1982: a "Promotion/Relegation Liguilla" está dentro da "Fase única".
    - 14 clubes da 1ª divisão entram na tabela da 2ª, e 3 deles como rebaixados;
    - em 1976 as fases First/Promotion/Relegation Stage viraram uma só, e a ordem sai pelos pontos somados (D-02).
  - CHI2-008: faltam 39 rebaixados em 23 edições. O `REBAIXADOS` está vazio e o leitor não lê o "Relegated: ..." do resumo
    da RSSSF.
  - CHI2-010: as punições não viram ajuste.
    - a ordem fica errada em 2009 (Melipilla em 4º, -21), 2021 (San Marcos em 10º; é o 16º, com -23 e os 0-3), 2024
      (Barnechea em 6º, -45) e 2025 (Santiago Morning em 10º, -9);
    - mais 20 punições sem efeito no topo.
  - CHI2-012, 2008, 2009, 2011, 2012 e 2015/16: tabelas somadas aos jogos, com J=76-90. É o defeito do BOL2-001.
- **Achados médios:**
  - CHI2-006: promoção contra clubes da 1ª lida como "Primeira fase" ou como "Semifinal/Final" do título.
    - entram na tabela o San Felipe (1989), Everton e Naval (1990), Everton e U. de Chile (1991), o Wanderers (3º em 2017
      Transición) e o Huachipato (2021).
  - CHI2-007: liguilla interna da 2ª gravada como "Desempate da promoção (contra a 1ª divisão)" (2019, 2023-2025).
  - CHI2-009: rebaixados a mais. Iberia 1968 foi readmitido; os outros quatro são clubes da 1ª.
  - CHI2-011: bônus do Apertura de 1979-1983 fora (como o CH-005).
  - CHI2-013: de 1989 a 1991 os números são só da 2ª fase.
- **Ok:**
  - acessos: o campeão sobe em todas as passagens, menos 1953 (o Thomas Bata não subiu), 1985 (subiu o Fernández Vial,
    não o Trasandino) e 2025 (a chi-1 de 2026 não está no banco). Os vencedores das liguillas sobem como dizem as fichas es;
  - os 4 rebaixados de 1983 estão certos (CHI2-030);
  - os promovidos e rebaixados de 1996, 1998-2004 e 2006-2009 batem com a es;
  - 1983 segue a D-02 (Cobresal, San Luis, depois o grupo de promoção).
- **Avisos da varredura que não são erro:**
  - "Semifinal" lida como fase em inglês;
  - 1952 (o W.O. de Palestino);
  - 1996-2007 (os clubes da promoção fora da tabela, por regra);
  - 1989-1991, 2012 e 2013/14 "na classificação sem jogar" (clubes só da tabela).

## Bloco C — jogos e datas
- **Amostra por década:**
  - 1950s a 2000s: sem fonte independente jogo a jogo (as páginas es desses anos só têm tabelas e finais; o transfermarkt
    começa em 2018). A conferência fica pela soma das tabelas, que é a da coleta.
  - 2010s:
    - 2019: 213 jogos casados com o transfermarkt, 213 placares iguais;
    - 2018: só 15 casados (o transfermarkt tem 18), iguais;
    - 2012-2017: sem fonte independente.
  - 2020s (2020-2026): 1.710 casados (fase de liga) e mais 13 das liguillas, com 1.705 placares iguais;
  - total de 2018 a 2026: 1.918 de 1.923;
  - as 5 diferenças: 2 são jogos de mesa (CHI2-016) e 3 são placares a conferir (CHI2-017);
  - datas: 1.333 iguais e 577 a 1 dia, de 1.919.
- **Achados:**
  - CHI2-014 (alto): 109 jogos da es não lidos (o placar está dentro de {{Enlace roto}}): 2015/16 (13), 2016/17 (17), 2018
    (79).
  - CHI2-015 (médio): datas com um ano a menos nos playoffs de 1987-1990 e nas liguillas de 2019 e 2020; ano_fim errado
    em 1987-1990 e 2019-2021.
  - CHI2-016 (médio): jogos de mesa sem "awd" (2021, 2023, 2024).
  - Baixos:
    - CHI2-017: 3 placares a conferir;
    - CHI2-024: 2002, data herdada de cabeçalho com texto e o playoff do 6º lugar dentro do grupo;
    - CHI2-025: 2014/15 sem datas; pênaltis de 2017 T não lidos;
    - CHI2-026: 2015/16 com as liguillas do Apertura e do Clausura numa "Semifinal" e numa "Final".
- **Varredura:**
  - "clube com 2 jogos no dia" só em 2002 (CHI2-024);
  - "fase fora de ordem" de 1988-1990, 2019 e 2020 é o CHI2-015;
  - a de 2002, 2004 e 2009 é a fase de grupos que vai além do início da seguinte;
  - a de 2023-2025 é o CHI2-007;
  - sem clube contra ele mesmo e sem jogo repetido.

## Bloco D — gols e artilheiros
- **Conferido:**
  - os 6.407 gols com autor contra o placar: nunca passam;
  - os nomes, com 12 lixos: CHI2-023 (baixo);
  - os 11 artilheiros contra a lista "Goleadores por torneo" da es e a "Topscorers" da RSSSF.
- **Achado:** CHI2-018 (médio).
  - 2005, 2008, 2009 e 2010 diferem: a contagem dos gols com autor é parcial, e 2010 aponta outro jogador;
  - 1975 vem de fonte única e sem clube;
  - as duas listas juntas cobrem quase todos os anos (D-75).

## Bloco E — clubes
- **Conferido:** os 80 clubes contra o banco (`clubes_x_banco.py`).
  - 68 já estão no banco com a mesma cidade, menos o General Velásquez: o banco ainda o tem em Puchuncaví, porque falta a
    recarga da chi-copa;
  - 12 são novos.
- **Identidades conferidas pela es e pela RSSSF:**
  - Thomas Bata = Soinca Bata;
  - Lister Rossel = Deportes Linares ("changed name to Linares", RSSSF 1974);
  - San Bernardo Central = Maestranza Central;
  - Talagante Ferro = Ferroviarios;
  - Iberia (Puente Alto, Los Ángeles);
  - Bádminton de Curicó = Badminton (mesmo artigo na es);
  - Antofagasta Portuario = Deportes Antofagasta;
  - Ñuble Unido = Ñublense;
  - Deportes Arica = San Marcos de Arica (D-25 b);
  - Deportes Talcahuano = Naval (as três páginas da es redirecionam ao mesmo artigo);
  - Green Cross 1981-1982 = Deportes Temuco, como na chi-1;
  - tudo isso está certo (CHI2-029).
- **General Velásquez:** um só na chi-2, de San Vicente de Tagua Tagua (RSSSF chile83), igual à chi-copa e à chi-3. O de
  Puchuncaví está à parte na chi-copa (CHI2-027, `nao-e-erro`).
- **Achados:**
  - CHI2-001 (O'Higgins Braden, D1);
  - CHI2-021 (médio; Unión Santa Cruz = Deportes Santa Cruz pela es, D3; os pacotes chi-3 e chi-copa não concordam);
  - CHI2-022 (baixo; Iván Mayo é de Villa Alemana; região "Metropolitana"; cidades de época).
- **Times reservas:** só o Magallanes (reservas), campeão de 1941 (certo). As edições de 1942-1943 da pergunta D2 seriam
  reservas também.
- **Escudos:** fora, porque o pacote não traz escudos.

## Bloco F — painel e documentação
- Sem telas: a liga não está no banco nem no site.
- O relatório da coleta (`docs/coleta/chi-2.md`) chama de "limite de fonte" coisas que são do leitor:
  - 2018: CHI2-014;
  - 1984-1988: CHI2-003 e CHI2-004.
- O recado de 16/12 não lista os defeitos dos itens 3, 5, 8, 10 e 12.

## Perguntas ao Guilherme
- **CHI2-D1:** 1954. O campeão é o O'Higgins Braden (clube próprio) ou o O'Higgins? Recomendação: A, o O'Higgins Braden à
  parte (D-29 a 4; o O'Higgins não conta 1954).
- **CHI2-D2:** antes de 1952. Recomendação: B: trocar o nome de 1943-1948 para "División de Ascenso" e acrescentar 1946
  Fortín Mapocho e a DIVHA de 1950-1951 (Maestranza Central, Thomas Bata).
- **CHI2-D3:** Unión Santa Cruz (1983-1997) e Deportes Santa Cruz (2019-) são o mesmo clube? Recomendação: A, um só
  (D-29 a 3).

## Defeitos que se repetem (código comum)
- **Fases que se fundem** (CHI2-005, 006, 007, 026), por padrões que faltam ou estão a mais no FASES do `ler_rsssf.py` e do
  `wikipedia_jogos.py`:
  - "Promotion/Relegation Liguilla", "Promotion Stage" e "Relegation Stage";
  - "Liguilla de Promoción", que é interna desde 2019;
  - prefixo Apertura/Clausura nas liguillas.
- **`REBAIXADOS` vazio e o "Relegated:" do resumo não lido** (CHI2-008), como o VEN2-004, o PAR2-002 e o ARG3-002.
- **Tabela somada aos jogos da mesma fase** (CHI2-012), como o BOL2-001.
- **Ajuste 0 na classificação calculada:** punições e bônus fora (CHI2-010, 011).
- **Leitor da es:**
  - placar em {{Enlace roto}} (CHI2-014);
  - pênaltis em {{small}} (CHI2-025);
  - jogos de mesa sem "awd" (CHI2-016);
  - ano das datas em temporada que termina no ano seguinte (CHI2-015).
- **Intervalos fixos de linhas no `edicoes.py`**, que cortam a página (CHI2-003, 004).

Arquivos: achados e decisões no scratchpad da sessão (`RC6/achados_CHI2.csv`, `RC6/decisoes_CHI2.md`); scripts e saídas em
`revisao/CHI2/`; páginas baixadas em `data/cache/revisao/CHI2/`; logs do teste de carga em `RC6/CHI2/`.
