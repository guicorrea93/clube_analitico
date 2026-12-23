# Revisão: 3º nível chileno (`chi-3`)

Revisor CHI3, 23/12/2026 (1ª revisão). Pacote `data/coleta/chi-3/pacote/` do commit 2c8553c8 ("Pendências da América do Sul:
identidade de clubes e os achados da arg-3"; antes b6c216b1, a coleta). A liga não está no banco local (`db/futebol.db`: só
chi-1 e chi-copa do Chile) nem no site (`https://clubeanalitico.pages.dev/dados/chi-3.js` devolve a página inicial): não há
telas (bloco F). Teste de carga: OK nos dois (`coleta/comum-sulamerica/testar_carga.py` e `coleta/comum/testar_carga.py`: 48
edições, 7.515 jogos, 98 clubes novos; aviso: 11 sem cidade); o banco de teste foi apagado.

**Resumo.** Campeões e vices batem com três fontes que a coleta não usou para eles (Wikipédia en e pt; o historial es só
diverge onde o pacote erra), e os acessos de 1992 a 2025 fecham com a chi-2 do pacote. Mas o leitor da Wikipédia estraga a
2013/14 (10 placares "58-2" tirados do endereço do link e 43 jogos perdidos em `{{Enlace roto}}`), e as edições que têm
poucos jogos ficam sem as tabelas (2026 e 1985 Apertura com o vice errado; 1984-1986, 1997, 1998 incompletas). Faltam quase
todos os rebaixados (2 marcados em 48 edições) e os ajustes de pontos de 2020-2025 (2025: Melipilla 3º, quando caiu com -54).
21 achados: 5 altos, 9 médios, 7 baixos (3 deles `nao-e-erro`); 1 pergunta ao Guilherme.

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 48 edições (`revisao/CHI3/campeoes.py`) contra a Wikipédia en ("Tercera A (Chile)" e
  "Segunda División Profesional de Chile"), a pt ("Quarta Divisão" 1981-2011, que cita o Almanaque del fútbol chileno) e o
  historial es (fonte do vice da coleta): en 44/45 campeões e 43/45 vices; pt 31/32 e 27/32; es 48/48 e 46/48.
- **Divergências:** 1985 Apertura (vice Peumo, CHI3-004) e 2026 (vice General Velásquez, CHI3-003) são erro do pacote. 2024: a
  en dá Melipilla campeão, mas a ANFP tirou o título (desafiliação de 23/01/2025): o pacote está certo (falta o desempate,
  CHI3-008). 1992: vice Deportes Ovalle (es) x Curicó Unido (en e pt), sem 3ª fonte (CHI3-016, fica). 1985: en e pt contam um
  título só (CHI3-020, pergunta CHI3-D1). Pt diverge sozinha em 1988, 1990 e 1991.
- **Fontes:** https://en.wikipedia.org/wiki/Tercera_A_(Chile) ; https://en.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Chile ;
  https://pt.wikipedia.org/wiki/Campeonato_Chileno_de_Futebol_-_Quarta_Divis%C3%A3o

## Bloco B — classificação, acessos e rebaixados
- **Conferido:** varredura do pacote (`revisao/CHI3/varredura_pacote.py chi-3`, cópia da da uru-3); ordem pela D-02
  (`revisao/CHI3/d02.py`); acessos e rebaixados contra a chi-2 do pacote e a ficha de cada página es
  (`revisao/CHI3/acesso.py`, `revisao/CHI3/paginas_es.py`); tabelas do módulo `{{#invoke:Football table}}` das páginas es
  contra o pacote (`revisao/CHI3/modulo_es.py`).
- **Achados altos:** CHI3-003 (2026: só os 2 jogos da "Promoción"; 2 clubes, vice errado), CHI3-004 (1985 Apertura: a
  classificação é o desempate do rebaixamento; o campeão nem aparece), CHI3-006 (rebaixados: faltam ~60 em 36 edições, lista no
  CSV), CHI3-007 (ajustes de 2020, 2021, 2022, 2024 e 2025 não chegam à classificação calculada; 2025 Melipilla -54 e San
  Antonio -52, rebaixados, aparecem em 3º e 9º).
- **Médios:** CHI3-005 (1984, 1985 Clausura, 1986, 1997, 1998 com 2 a 4 clubes: as tabelas do módulo não entram quando a
  edição tem algum jogo), CHI3-011 (1983-1996 e 2012 sem fases.csv: soma de pontos; em 1995 os grupos de rebaixamento ficam
  acima dos de acesso, os play-offs viram "Desempate" e falta a final Magallanes 3-2 General Velásquez), CHI3-012 (desempates
  somados à campanha em 1981, 2002, 2005 e a Final de Promoción de 2017 Transición; 2004, 2009 e 2010 certos).
- **Baixos:** CHI3-013 (2003, ordem), CHI3-017 (rótulo "contra a 1ª divisão" no playoff com a Tercera B de 2010).
- **Ok:** o campeão de 1992 a 2025 está na chi-2 seguinte (onde o campeão não subia, 2012, 2013 Transición e 2017 Transición,
  subiram Copiapó, Iberia na 2013/14 e Melipilla); os rebaixados da chi-2 de 1996 a 2023 estão na chi-3 seguinte (menos o Regional Atacama de 1998, a conferir; o Barnechea
  de 2024 não jogou a 2025, e o Santiago Morning de 2025 falta em 2026 por causa do CHI3-003); 2009 (os 2
  rebaixados marcados) certo; pontos por vitória (2 até 1994, 3 desde 1995) e os ajustes de 2014/15, 2018, 2019 e 2023 batem
  com as páginas. A chi-2 do pacote de 1984 a 1992 está incompleta (1985: 10 clubes, 1987: 7, 1992: 0; achados CHI2) e não
  serve de prova para 1981-1991.
- **Fontes:** https://www.rsssf.org/tablesc/chile95.html ; https://es.wikipedia.org/wiki/Liga_de_Segunda_2026 ;
  https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Chile_2025 ; as páginas es de cada edição
  (`data/coleta/chi-3/wikipedia/`).

## Bloco C — jogos
- **Amostra por década:**
  - 1980s e 1990s: sem fonte independente dos jogos (1981-1982 e 1997-1998 só na RSSSF; 1983-1996 sem jogos). Não deu.
  - 2000s: idem (só a RSSSF tem os jogos de 1999-2011); as tabelas do módulo da Wikipédia es dessas edições são cópia das da
    RSSSF (2002-2007: 39 a 57 de 42 a 60 linhas iguais), então não são prova independente.
  - 2010s: Transición 2013 contra a seção "Segunda División" da RSSSF chile2013 (que a coleta não usou para a chi-3): 132 jogos
    na RSSSF, 111 casados por data (±1) e placar, 3 que faltam no pacote (CHI3-002) e 18 com o mesmo placar em outra data (a
    RSSSF dá a data da rodada programada; sem 3ª fonte). 2013/14: CHI3-001.
  - 2020s: Soccerway (feed da página de resultados, ~105 jogos por temporada, `revisao/CHI3/sw_x_pacote.py`), 2020-2025: 636
    jogos casados, 633 placares iguais (2 erros do pacote, CHI3-009; 1 é o desempate de 2024 que falta, CHI3-008), 629 datas
    iguais (6 com o ano errado em 2020, CHI3-010). 2026: o Soccerway tem 101 jogos das zonas e liguillas que o pacote não tem.
- **Varredura:** jogo repetido, clube contra ele mesmo e data fora do ano: nenhum. Clube com 2 jogos no dia: Ferroviarios em 8
  datas de 2000 (dois clubes num só, CHI3-014); 1999 U. Católica (reservas), 2006 Santa Cruz, 2009 e 2010 (desempates no mesmo
  dia, da fonte). Gols com autor nunca passam do placar (6 gols com autor). W.O. e jogos de mesa: 42 "awd" com placar, 2 "awd"
  sem gols (2008, "awarded to", D-59), 1 W.O. (1999), 4 não jogados e 2 abandonados, como a RSSSF.
- **Achados:** CHI3-001 (alto), 002, 008, 009, 010 (médios), 018 (baixo: local da RSSSF na observação).

## Bloco D — gols e artilheiros
- O pacote não tem artilheiros (nenhuma edição) nem autores, fora 6 gols de 2006-2007: nada a conferir pela D-75. A ficha da
  Wikipédia es tem "goleador" de várias edições de 2012 em diante (ex.: 2024 Ignacio Mesías, 19, Deportes Concepción): entra
  com uma 2ª fonte, se o Guilherme quiser.

## Bloco E — clubes
- **Conferido:** os 170 clubes contra o banco e todos os pacotes (`revisao/CHI3/clubes_x_banco.py chi-3 CHI`): nenhum nome com
  outro país; só o General Velásquez com outra cidade no banco (Puchuncaví), que é o banco desatualizado (CHI3-019); os 98 novos
  contra os parecidos do banco do Chile; os casos do recado da coleta.
- **Achados:** CHI3-014 (Ferroviarios de Santiago e U.D. Ferroviarios de Victoria juntados, 2000-2001), CHI3-015 (Unión Santa
  Cruz e Deportes Santa Cruz em dois cadastros: é o mesmo clube, D-29 a (3); o mesmo na chi-2, CHI2-021, e na chi-copa do banco).
- **Ok (recado da coleta):** Atlético Caupolicán = Deportes Rengo (nota da RSSSF); Unión Comercio = Deportes Santa Cruz (o
  artigo es confirma: fundado como Unión Comercio); Los Náuticos e Deportes Talcahuano = Naval (as páginas es ligam todos ao
  artigo do Naval); Green Cross de 2001 = UDE Temuco (RSSSF chile00 "aka Green Cross"); os times da 1ª sem o "B" de 1999-2001
  como reservas (o "B" aparece nos outros anos da mesma página); General Velásquez de San Vicente de Tagua Tagua (decisão de
  23/12; en e es confirmam). Times B nunca sobem nem caem (RSSSF 2013: "B teams cannot be promoted or relegated").
- **Escudos:** não revisados (o pacote não traz escudos).

## Bloco F — painel e documentação
- Sem telas (fora do site e do banco). O relatório da coleta explica errado as divergências de 2013 Transición (CHI3-002) e
  2021/2022 (CHI3-009), e conta os "jogos esperados" pelo próprio leitor (2013/14 "89 (89)").

## Defeitos que se repetem (código comum ou copiado)
- Leitor da Wikipédia (`wikipedia_jogos.py`, copiado da ven-2/chi-2): placar tirado do endereço do link e `{{Enlace roto}}`
  descartado (CHI3-001, 002); data sem ano em temporada que cruza o ano (CHI3-010, como CHI2-015).
- Edição com poucos jogos ignora as tabelas publicadas (CHI3-003, 004, 005).
- Rebaixados só pela nota "Relegated" da RSSSF, com a lista REBAIXADOS vazia (CHI3-006; o mesmo da CHI2-008).
- Ajuste de pontos da tabela publicada não chega à classificação calculada (CHI3-007; CHI2-010).
- Desempates somados em parte das edições (CHI3-012; RC5-137, BOL2-002).

## O que não deu para conferir
- Jogos de 1981-1982 e 1997-2011 fora da RSSSF (nenhuma fonte independente achada; o transfermarkt não tem o 3º nível chileno,
  o Soccerway só de 2020 em diante); jogos de 2012 (matriz da Wikipédia não lida, nenhuma outra fonte); vice de 1992.

## Perguntas ao Guilherme
- **CHI3-D1:** 1985 com dois títulos (Apertura, Deportes Laja; Clausura, Ñublense) como está (A, recomendado) ou um só
  (Ñublense, como a en e a pt) (B)?

Arquivos: `RC6/achados_CHI3.csv` e `RC6/decisoes_CHI3.md` no scratchpad da sessão; scripts e saídas em `revisao/CHI3/`;
páginas baixadas em `data/cache/revisao/CHI3/`; varredura e testes de carga em `RC6/CHI3/` do scratchpad.
