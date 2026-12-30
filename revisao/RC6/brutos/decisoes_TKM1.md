# Decisões para o Guilherme: `tkm-1` (1ª revisão, 30/12/2026)

Pacote revisado: commit `330f3215b` (`data/coleta/tkm-1/pacote`).

### TKM1-D1 Vice de 1997/98: Nisa (tabela parcial da RSSSF) ou Dagdan (tabela final do Sport-Express)?

- **Hoje:** a classificação é a tabela da RSSSF depois de 20 das 28 rodadas. A própria página diz "Final table unavailable".
  Dá Köpetdag 55, **Nisa 43 (vice)**, Dagdan 40.
- **A pergunta veio da coleta** (`docs/coleta/pedidos-asia.md`, lote 3, pergunta 2). A coleta recomendou A.
- **Opções:**
  - **A)** a tabela final do Sport-Express vira a classificação final: Köpetdag 75, **Dagdan 64 (vice)**, Nisa 60,
    Nebitçi 41, Lebap 29, Büzmeýin 26, Merw 24, Şagadam 5. Corrige uma digitação: o Şagadam tem 1-2-24 e o certo é
    1-2-25. Só o 2º e o 3º trocam; do 4º ao 8º a ordem é a mesma da tabela de 20 rodadas (a coleta disse "muda do 3º ao
    8º", o que não confere). O Dagdan fica com o vice e uma nota: "time B do Köpetdag (RSSSF)".
  - **B)** fica como está (a tabela de 20 rodadas, com o Nisa vice), com a nota de que a tabela final do Sport-Express
    dá o Dagdan em 2º.
- **Prova:**
  - **Sport-Express de 20/08/1998** (a coleta guardou a página em `data/cache/se-tkm-1/`; Web Archive
    https://web.archive.org/web/20230317193326/https://www.sport-express.ru/newspaper/1998-08-20/14_1/ ). Diz
    "Чемпионат проводится в четыре круга" e lista os artilheiros: Agabaev 28, Kuljagazov (Dagdan) 21, Gulyan 19.
  - **Conferência feita pela revisão (3ª checagem, interna):** comparei a tabela do Sport-Express com a de 20 rodadas da
    RSSSF, clube a clube.
    - Nenhum número desce, e os jogos chegam a 28 com o Şagadam em 1-2-25.
    - As 8 rodadas que faltam fecham: 29 vitórias e 29 derrotas, 8 empates, 119 gols pró e 119 contra.
    - O Dagdan faz 8-0-0 nelas (40 → 64) e o Nisa 5-2-1 (43 → 60).
    - Os totais da tabela final também fecham: 100 vitórias e 100 derrotas, 386 gols pró e 386 contra.
    - É uma continuação coerente da tabela da RSSSF, e não outra competição.
  - **Outras fontes, nenhuma independente:**
    - Wikipédia ru: artigo da temporada, lista "Все призёры" e artigo do Dagdan ("Серебряный призёр ... 1997/98"). As
      três citam o Sport-Express.
    - Wikipédia en (https://en.wikipedia.org/wiki/1997%E2%80%9398_%C3%9Dokary_Liga): copia a ru com o Nebitçi 43-38, e por
      isso a tabela dela "não fecha".
    - national-football-teams (https://www.national-football-teams.com/club/5971/1997_1/Dagdan_Asgabat.html): Dagdan 3º e
      Nisa 2º, copiando a RSSSF de 20 rodadas.
    - A frase da RSSSF "won the championship with 4 matches to spare, having a 16-point lead over Nissa" é do momento do
      título, não da tabela final, e não decide.
  - **Fontes que procurei e não acharam nada:** busca na web em russo, turcomeno e inglês. O transfermarkt não tem a
    liga, o KLISF está fora do ar, o footballfacts não tem a liga e o worldfootball bloqueia.
  - **Uma 3ª fonte de verdade independente não existe hoje.**
- **A regra do time B:**
  - As decisões já tomadas tratam o time reserva como clube à parte, que pode ter título ou vice quando a fonte dá:
    - D-51: "Estudiantes (reservas)" fica como está;
    - D-69 a: "Cerro Porteño (reservas)" é o vice de 1917, porque foi o finalista.
  - Só a D-57 a tirou um vice de um time reserva, porque a lista **oficial** homologada (Dimayor) dava outro, e o reserva
    não podia subir.
  - No Turcomenistão:
    - nenhuma fonte diz que o Dagdan não podia ter medalha;
    - a Wikipédia ru diz que ele "завоевал серебряные медали";
    - não há lista oficial de vices da federação.
  - A identidade já está decidida: o Dagdan é cadastro separado do Köpetdag (`clubes_tkm.py`; RSSSF "Dagdan is in fact
    Kopet-Dag's B-team").
  - Pela regra da casa, o time B fica com a posição que a tabela dá.
- **Recomendação: A.** É a única tabela final, da mesma época (jornal de agosto de 1998). Ela fecha, e a revisão
  conferiu que continua a tabela da RSSSF sem contradição. Vale a classificação final publicada (D-74, item 4 da D-263) e a
  regra de aceitar a fonte nova que fecha (a mesma das D-78 e D-139, que valem para jogos). A RSSSF não dá outra classificação final, só uma parcial. A regra do time B (D-51, D-69) não
  impede o vice.
  - Pôr no vice a nota "Dagdan, time B do Köpetdag (RSSSF); tabela final do Sport-Express de 20/08/1998, a RSSSF só tem 20
    rodadas".
  - Os gols do Nebitçi ficam 43-48 (Sport-Express; a ru e a en erram em 43-38).
  - Junto com a A, o Büzmeýin (6º) ganha a marca de rebaixado: a RSSSF diz "Relegated: Bezmeyin" (TKM1-002).
  - **Se o Guilherme preferir não dar título nem vice a time B**, a opção B fica de pé, mas aí a regra deve ser geral: hoje
    a D-69 a dá o vice a um reserva.
- **Ids:** TKM1-004 (e TKM1-002, parte de 1997/98).
