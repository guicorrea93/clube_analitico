# Perguntas ao Guilherme: reconferência da ordem e do guia do inventário (IR5, 30/12/2026, commit e7eb66540)

### IR5-D1 O MUNDO e a ordem do agente "continentais e mundo"

- **Hoje:**
  - As 17 linhas do MUNDO estão todas na camada 1, com o nome "continentais oficiais ativas". Isso inclui as extintas e as menores:
    as três árabes da UAFA (11 a 13), a Coupe de l'Outre-Mer (14), a Copa Pre-Libertadores (15) e a Copa Gran Almirante Brion (17).
  - O agente do inventário tinha classificado as árabes como "zona" e a Brion e a Outre-Mer como "menor". Mas o código põe o MUNDO
    na camada 1 antes de olhar essa classe.
  - O guia não diz em que ordem o agente "continentais e mundo" (D-276) passa do MUNDO às camadas 1 e 2 de cada confederação.
- **Opções:**
  - A) Fica como está: o agente faz o MUNDO inteiro (até a Brion) antes da Libertadores e da Champions.
  - B) A ordem do agente vai em quatro passos:
    - 1º as do MUNDO da FIFA: Mundial de Clubes, Intercontinental de 1960-2004 e Intercontinental da FIFA;
    - 2º as camadas 1 das confederações;
    - 3º as outras intercontinentais oficiais (Copa Rio, Interamericana, Afro-Asian, Suruga, Supercopa de Campeones,
      Iberoamericana, Club Challenge, Octogonal) e as camadas 2;
    - por fim, as árabes (zona), a Outre-Mer, a Pre-Libertadores e a Brion (menores), junto da camada 6 das confederações.

    O nome da camada do MUNDO deixa de ser "continentais oficiais ativas".
- **Prova:** `ordem-de-importancia.csv`, MUNDO 1 a 17; `futebol/relacoes_inventario.py`, `INTERNACIONAL["MUNDO"]`;
  `montar_inventario.camada()` (`if x["pais"] == "MUNDO": return 1` vem antes da classe); D-275 (os torneios menores saem da
  camada 1); a Club Challenge é oficial da UEFA e da CONMEBOL: https://en.wikipedia.org/wiki/UEFA%E2%80%93CONMEBOL_Club_Challenge
- **Recomendação:** B. Ela segue a sua regra (oficial e mais ampla primeiro) e a D-275, sem pôr um jogo Venezuela x Curaçao antes da
  Libertadores.
- **Ids:** IR5-N02, IR5-N04.

### IR5-D2 Copa principal de outra época

- **Hoje:**
  - A D-274 põe na camada 4 uma copa por país.
  - Quando a copa principal mudou sem unificação, a antiga fica na camada 12, das históricas. Lá ela vem atrás de todas as ligas
    extintas, até do 5º nível, porque o código ordena a copa como divisão 99.
  - Exemplos:
    - Zâmbia: Independence Cup/Mosi Cup (1961-2007), "a copa principal da Zâmbia", em CAF 777;
    - Essuatíni: Swazi Cup (1969-2020), 803;
    - Benin: Coupe de l'Indépendance (até 2001), 809;
    - Tanzânia: Nyerere Cup, 763;
    - Arábia Saudita: Crown Prince Cup (1956-2017), AFC 440;
    - Singapura: SAFA Challenge Cup e FAS President's Cup, 468 e 469;
    - Malta: Cousis Shield, UEFA 1476;
    - México: Copa Tower e Copa Eliminatoria, CONCACAF 375 e 377.
  - Para as ligas, a D-277 já criou a camada das 1ªs divisões de outra época. Para as copas, não há camada assim.
- **Opções:**
  - A) Fica como está.
  - B) Uma lista à mão (como a `COPA_PRINCIPAL`) com a copa principal de cada época. Ela vai logo depois da camada 7, e nas camadas 12
    e 13 a copa deixa de ir atrás das ligas.
- **Prova:** as observações dessas linhas no `competicoes.csv` (e7eb66540); plano de coleta, fase 2 ("copa nacional de cada
  federação"); D-274 ("mesmo extinta").
- **Recomendação:** B. Vale decidir junto com a IR1-D1, que pede o mesmo para as 2ªs divisões extintas: a regra seria "nível de
  outra época logo depois da camada 7".
- **Ids:** IR5-N03, IR5-N10.

### IR5-D3 Camada 7: o tamanho dela e Liechtenstein

- **Hoje:**
  - A D-277 falava em 103 linhas (as 1ªs divisões nacionais de outra época). A camada 7 tem 545, porque o agente pôs nela também
    as 434 ligas regionais, estaduais e locais de divisão 1 extintas. Ele seguiu a D-281 ("as que foram o topo do país antes do título
    nacional").
  - Na UEFA são 271 linhas antes da 1ª 3ª divisão ativa. Exemplos: Gauligen e regionais alemãs, ligas regionais da USFSA, Klasa A
    polonesas, campeonatos distritais portugueses, ligas de guerra inglesas.
  - O campeonato de Liechtenstein 1934-37 também está na 7. A D-277 diz "(como o Sarre)", mas o Sarre está na camada 3.
- **Opções:**
  - a) As regionais de divisão 1 extintas:
    - A) ficam na 7, como estão;
    - B) só as nacionais na 7, e as regionais voltam para as históricas (12 e 13).
  - b) Liechtenstein:
    - A) na 7, como diz o plano ("país sem liga própria pula a fase 1");
    - B) na camada 3, como o Sarre.
- **Prova:** `ordem-de-importancia.csv`, camada 7 (UEFA 199 a 469); D-277 e D-281; `revisao/RC6/brutos/decisoes_INVU2.md`, INVU2-D3;
  `docs/coleta/plano-de-coleta.md`, seção 1 (exceção de Liechtenstein).
- **Recomendação:** a) A e b) A. Essas ligas foram de fato o 1º nível, e o campo `divisao` diz isso. Mas o volume atrasa as 3ªs
  divisões, e por isso precisa do seu ok antes de valer.
- **Ids:** IR5-N08.
