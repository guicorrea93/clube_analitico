# Revisão: Campeonato Turcomeno (`tkm-1`)

Data: 30/12/2026 (primeira revisão). Revisor: grupo TKM1, roteiro `revisao/RC6/brutos/brief-as-1a-30-12.md`. Achados com
prefixo `TKM1`: 10 no total, 2 altos, 2 médios, 4 baixos e 2 `nao-e-erro`. Coleta Ásia. O pacote revisado é o do commit
**`330f3215b`** (26/12, lote 3 das pendências de fonte), lido com `git show`. O disco é igual ao commit.

**Resumo.**
- **Títulos:**
  - os 34 campeões batem com a RSSSF;
  - pódio contra a Wikipédia ru: 28 de 32 edições iguais nos 3 lugares;
  - o vice de 1997/98 depende da tabela final de 28 rodadas do Sport-Express (TKM1-004). É a pergunta TKM1-D1,
    recomendação A: Dagdan vice.
- **Jogos:** fonte nova, o Soccerway. De 2012 a 2026 bateram 1.459 jogos em placar e data. Em 2011, 108 de 109
  placares estão no par certo. Ele confirma a RSSSF contra o ogol em 2024.
- **Erros sérios:**
  - 2002: o Ahal está marcado rebaixado, mas jogou a repescagem ("play-off" com hífen) e ficou (TKM1-001, alto, o defeito do
    UZB1-001);
  - seis rebaixados sem marca, entre eles o Büzmeýin de 1997/98, que a própria RSSSF dá como "Relegated" (TKM1-002).
- **No ar:** nada. A liga não está no banco nem no site.

## Pacote
- **Números:** 34 edições, 3.740 jogos, 33 clubes, 2.091 gols com autor e 3 artilheiros. Conferem com o relatório da coleta.
- **Varredura:** `revisao/TKM1/varredura_pacote.py`, cópia da QAT1; saída em `varredura.txt`.
  - 1.400 avisos de "mesmo mando repetido": são as ligas de 4 turnos, em que cada par tem 2 jogos em casa para cada um;
  - "fase sem jogos" e "na classificação sem jogar" só em 1995, 2000 e 2001, que só têm a tabela;
  - "pontos fora de ordem" só em 1993, entre o 5º do grupo do título e o 6º do rebaixamento. É a fase alcançada (D-02) e
    está certo.
  - Nenhum clube contra ele mesmo, jogo repetido ou posição repetida.
- **Nomes:** nenhum dos 33 colide com o banco nem com outro pacote (`revisao/TKM1/nomes.py`). Não há copa da AFC no banco
  para ligar os clubes.

## A. Edições e títulos
- **Campeões, 34/34:** pela lista da RSSSF (`turkmchamp.html`).
- **Campeão, vice e 3º:** contra a lista "Все призёры" da Wikipédia ru (32 edições; `revisao/TKM1/podio_ru.txt`), 28
  iguais. As outras 4:
  - **1997/98:** TKM1-004 e TKM1-D1;
  - **1993:** a lista ru dá "Balkan" 2º, mas o artigo ru da temporada e a RSSSF dão Büzmeýin 2º e Nebitçi 3º, como o
    pacote;
  - **2002 e 2005:** só a grafia do nome (Karakum = Lebap, Gazchi = Gazçy).
  - TKM1-010, `nao-e-erro`.
- **1996:** o Nisa foi aclamado campeão com a liga inacabada, como a RSSSF diz. A tabela ru é igual.
- **Pontos por vitória:** 2 até 1994 e 3 de 1995 em diante. As tabelas ru fecham assim.
- **TKM1-004 (alto, decisão TKM1-D1):**
  - **Hoje:** em 1997/98 a classificação é a tabela parcial de 20 das 28 rodadas da RSSSF, que diz "Final table
    unavailable".
  - **O Sport-Express de 20/08/1998** tem a tabela final, que a coleta achou, e ela dá o Dagdan em 2º. Conferi que é a
    continuação da de 20 rodadas: nenhum número desce, e as 8 rodadas que faltam fecham em vitórias e derrotas (29 = 29) e
    em gols (119 = 119).
  - **As outras fontes copiam:** as Wikipédias ru e en copiam o Sport-Express (a en com o Nebitçi 43-38, por isso não
    fecha), e a national-football-teams copia a RSSSF.
  - **Sem 3ª fonte:** não há uma 3ª fonte independente.
  - **Regra do time B:** pelas D-51 e D-69 a, o reserva é clube à parte e pode ser vice. Recomendação: A.

## B. Classificação
- **Amostra:** as tabelas dos artigos ru de 1992 a 2000, independentes da RSSSF nesses anos. De 72 linhas, 63 iguais
  (`revisao/TKM1/tabelas_ru.txt`). As diferenças são:
  - 1992: os 4 clubes da tabela de confrontos, já explicado pela coleta;
  - 1993: Turan (ru 9-5-19) e 1994: Lebap (ru 0 pontos), digitações da ru;
  - 1997/98: TKM1-004.
- **De 2001 em diante:** os artigos ru copiam a RSSSF e não servem como 2ª fonte. A conferência foi pelos jogos (bloco C).
- **Ordem (D-263/D-268):** só 1993 e 1997/98 passam pelo `parte2.py`. Nas duas a ordem segue a fase alcançada e os pontos
  da fase. Nenhum erro de ordem achado, e não abri achado de ordem.
- **TKM1-001 (alto):** 2002, o Ahal está marcado "rebaixado". A RSSSF dá "Relegation play-off" e o Ahal Ak-Dashayak joga
  2003. O leitor (`importar.py`, `caiu = ... not re.search("playoff")`) não pega "play-off" com hífen. É o mesmo defeito do
  UZB1-001 e está no código copiado.
- **TKM1-002 (médio):** rebaixados sem marca, todos fora no ano seguinte:
  - 1997/98 Büzmeýin: a RSSSF, depois da tabela, diz "Relegated: Bezmeyin";
  - 2006 Nisa, 2010 Talyp Sporty, 2014 Talyp Sporty e Lebap, 2015 Hazyna: a Wikipédia en dá "relegated".
  - O leitor só lê a marca da linha da tabela.
- **TKM1-003 (baixo):** saídas sem nota, de 1992 a 2017; a lista está no CSV. Entre elas os 4 clubes de 1993 que
  "disappeared" (a Wikipédia en marca "R"). Recomendo só a nota.
- **Punições e jogos dados:** 2003, 2008, 2011, 2016 e 2024 com a nota da RSSSF. Conferi as notas das edições, e as
  tabelas fecham.

## C. Jogos
- **Soccerway, fonte nova** (`revisao/TKM1/comparar_sw.py`, `comparar_sw.txt`). O feed da página de resultados traz os
  cerca de 105 últimos jogos de cada ano. De 2012 a 2026:
  - **iguais:** 1.459 jogos, em placar e data;
  - **datas:** 22 diferentes, a maioria com 1 dia (jogo da noite); nos outros a RSSSF e o ogol concordam com o pacote;
  - **jogos dados:** 45 em que o Soccerway põe 0-0 (no pacote ficam sem gols, certo);
  - **placares:** 4 só do Soccerway.
- **2011, que vem só da matriz da Wikipédia, sem data:** 108 de 109 placares do Soccerway estão no mesmo par e mando
  (`sw2011.txt`).
- **2024:** o ogol diverge da RSSSF em 30 jogos; o Soccerway fica com a RSSSF em 105 de 108 (TKM1-009, `nao-e-erro`).
- **2026-0088, FK Aşgabat 0-4 Altyn Asyr:** o ogol e o Soccerway dão 2-4, mas os 4 autores da RSSSF são do Altyn Asyr.
  Fica 0-4 (`nao-e-erro`).
- **TKM1-005 (médio):** as 3 correções de 2015 pela RSSSF.
  - Ahal x FK Aşgabat (26/09): o ogol, a matriz da Wikipédia en e o Soccerway dão 2-5, contra o 3-5 da RSSSF.
  - Ahal x Altyn Asyr (24/06): o ogol e a matriz dão 0-1, contra o 0-2 da RSSSF.
  - Recomendo a maioria das fontes nos dois.
- **TKM1-008 (baixo):** 2012-0122, a coleta trocou o mando pelo equilíbrio do par, mas o Soccerway dá o do ogol.
- **TKM1-006 (baixo):** a D-246 não foi aplicada. Os dias com "?" de 2007, 2008 e 2022 ("[Dec 9?]") estão sem a nota; é
  pendência conhecida do bloco de regras comuns.
- **D-228:** 83 jogos de 2008 a 2010 com "data entre ...", no formato. Os 8 com o dia do Soccerway em 2010 conferem.

## D. Gols e artilheiros
- **2025 e 2026:** Didar Durdyýew, 27 e 24. Confere com a Wikipédia en, que cita o globalsportsarchive em 2025.
- **TKM1-007 (baixo):** 2005, Samyradow 30, só pela lista da RSSSF; a soma dos autores dá 27. Vai contra a D-75.

## E. Clubes
- **Identidades:**
  - as decididas em 24/12 ficam como estão: Khazar ≠ Şagadam, Balkan Nebit-Dag = Arlan;
  - Dagdan e Köpetdag-2 são times B do Köpetdag, em cadastros separados, como a RSSSF diz ("Dagdan is in fact Kopet-Dag's
    B-team");
  - nenhum homônimo no banco.
- **País novo TKM:** falta a bandeira, pedido já feito ao agente 1.

## F. Painel
- A liga não está no banco nem em `painel/dados/`: não há tela para conferir.

## Perguntas ao Guilherme
- **TKM1-D1:** vice de 1997/98, Dagdan (A, recomendada) ou Nisa (B). Está em `decisoes_TKM1.md` no SCRATCH da revisão.

## Fontes
- RSSSF `tablest/turkm*.html`, cópia da coleta (só leitura).
- Wikipédia ru: a liga, as temporadas e o Dagdan, em `data/cache/revisao/TKM1/` e no cache da coleta
  `data/cache/ruwiki-tkm-1/`.
- Wikipédia en: 1997–98, 2005, 2025, 2026, Nisa e Köpetdag.
- Soccerway: https://www.soccerway.com/turkmenistan/yokary-liga-2011/results/ a 2026.
- national-football-teams.
- Sport-Express de 20/08/1998, do cache da coleta.
