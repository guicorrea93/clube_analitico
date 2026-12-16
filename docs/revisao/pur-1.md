# Revisão: Campeonato Porto-Riquenho (`pur-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo PUR1. São 25 achados com prefixo `PUR1`: nenhum alto, 11 médios, 8 baixos abertos e 6
`nao-e-erro`. Revisei o pacote do commit 2fd710ea (16/12, "Coleta CONCACAF: Campeonato Porto-Riquenho (pur-1), 88 edições"). O
banco local já tem a carga, igual ao pacote: 88 edições, 1.197 jogos, 269 linhas de classificação e 223 gols com autor. **A pur-1
não está no site**: https://clubeanalitico.pages.dev/dados/pur-1.js devolve a página inicial, e não há `painel/dados/pur-1.js`.
Nada desta revisão está no ar.

**Resumo.** Os títulos estão certos e os jogos recentes também:
- os 88 campeões batem com a lista da Wikipédia en, e os 23 vices que ela traz também;
- 405 de 407 placares batem com o transfermarkt (fonte nova, Apertura e Clausura de 2024 a 2026), e 186 de 189 com o ogol, que a
  coleta baixou e não usou;
- as tabelas da Wikipédia en batem com o pacote em 76 de 86 linhas, e as 10 diferenças têm explicação.

Os problemas estão em cinco pontos:
- **identidade de clubes.** O futbolboricua, a fonte que a própria lista da RSSSF cita, e a Wikipédia en contam como um clube só:
  San Juan FC e Real San Juan; Interguayamés, Atlético Guayamés, Brujos e Guayama FC; Vaqueros e Bayamón FC. O pacote separa esses
  clubes sem prova. O Guaynabo do Apertura 2023 está no clube errado;
- **edições.** A temporada 2010 da PRSL é a Supercopa DirecTV, cuja página tem 31 jogos, e o pacote a deixou só com o campeão.
  Faltam 1982 e 1990, que duas e três fontes dão;
- **falta o vice de 1998/99**, que a página da RSSSF dá;
- **classificações.** A de 2016 tem só 2 clubes, e a de 2000/01 tem os gols copiados de 1999/00;
- **fases.** Os grupos de 2005 se perderam, e dois mata-matas foram lidos como liga.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 88 edições (64 sem jogos), 1.197 jogos (1.194 com placar), 5.297 gols, 223 com autor, 80
  clubes, 0 artilheiros e 0 rebaixados. Em nenhum jogo os autores somam mais que o placar (`revisao/PUR1/clubes_e_gols.py`, cópia
  do GUY1).
- Pacote x banco (`revisao/PUR1/pacote_banco_site.py`, saída `.txt`): são iguais em edições, campeão e vice, jogos (contando fase e
  grupo), classificação e gols. Não há painel nem site para comparar.
- Varredura de tela adaptada ao pacote (`revisao/PUR1/varredura_pacote.py`, cópia do GUY1; saída `revisao/PUR1/varredura.txt`). Não
  achou clube contra ele mesmo, jogo repetido, clube com 2 jogos no dia, campeão fora do 1º lugar nem posição repetida. Os avisos
  que deu:
  - 65 edições só com o campeão ou só com a tabela, o que é esperado. Uma delas é 2016, que é achado (**PUR1-008**);
  - em 1998/99, 8 clubes jogaram e estão fora da classificação: só o campeão está nela, e falta o vice (**PUR1-007**);
  - "mesmo mando duas vezes" em 2018/19 (28 pares, turno triplo: normal), em 2022 Apertura (o ogol concorda com a RSSSF) e em
    1998/99, 2005, 2006 e 2007, que seguem a ordem da página e não têm 2ª fonte;
  - "pontos fora de ordem" no Apertura 2023: é a fase alcançada (D-02), está certo.
- Duas frases do relatório e da ficha estão erradas: "Pontos: 3 por vitória" no topo do relatório, e "menos jogos que o esperado"
  em 2013, que tem jogos a mais (**PUR1-013**, o mesmo defeito do DOM1-015 e do GUY1-013).

## A. Edições e títulos
- As 88 edições são os títulos da linha oficial da lista da RSSSF (`p-ricochamp.html`), escopo A aprovado em 16/12.
- Campeões contra a lista da Wikipédia en: 88 de 88. Também conferem com o futbolboricua (https://futbolboricua.co/historia-clubes-pr/)
  onde ele lista. O Apertura 2026, Quintana 3-1 Metropolitan, bate com a página en de 2026-27.
- Vices: 23 de 23 iguais à en (2005-2009, 2011-2016 e as 12 edições da Liga Puerto Rico). Os de 1999/00 a 2001/02 são o 2º da
  tabela, e só a RSSSF os tem (**PUR1-020**, `nao-e-erro`).
- Pontos que a coleta pediu para olhar:
  - a LMFN de 2006 e 2007 como Campeonato Nacional está certa: a lista da RSSSF, a en e a es dão as mesmas finais, e a RSSSF marca a
    Liga Premier desses anos como "2nd level";
  - a Liga Mayor dissidente e a Copa Excelencia 2017 ficam fora, como manda o escopo;
  - os resultados de 1911-1949 ficam fora, pelo "status uncertain" da página;
  - a 2019/20, abandonada por causa da Covid, fica fora, pelo escopo por título.
- **PUR1-001** (media): a PRSL 2010 é a Supercopa DirecTV 2010 (Wikipédia en e es). A p-rico2010, que a coleta já baixou, tem os 31
  jogos. O pacote deixou a edição só com o campeão e sem o vice, que é o Puerto Rico Islanders. Decisão PUR1-D1.
- **PUR1-002** (media): faltam 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul). O futbolboricua e a en dão os dois anos, e a es
  também dá 1990. A lista da RSSSF diz "1982 not known" e não tem a linha de 1990. Já o 2º campeão de 1994, o "Rafael Santiago", só
  aparece nas Wikipédias, e a recomendação é não incluí-lo. Decisão PUR1-D2.
- **PUR1-007** (media): falta o vice de 1998/99, a Academia Quintana ("Top of Final Table: 2.Academia Quintana 33"). Nessa
  temporada a vitória valia 3 pontos: o Nacional fez 36 pontos em 16 jogos, e com 2 por vitória o máximo seria 32.
- **PUR1-014** (baixa): as edições "2024" e "2025" são o Apertura 2024 e o Clausura 2025, segundo a en, o futbolboricua e o
  transfermarkt.

## B. Classificação
- Wikipédia en (Sports table das temporadas) contra as tabelas do pacote (`revisao/PUR1/wiki_tabelas.py`, saída `.txt`): 86 linhas,
  76 iguais (**PUR1-024**, `nao-e-erro`). As 10 diferentes:
  - 2011: a en conta os 2 jogos do Huracán que a RSSSF dá como "declared void";
  - 2014: o PR United tem 23 gols pró na en, igual à soma dos jogos (a coleta já explicou);
  - 2016: duas linhas do Clausura (no PUR1-008).
  As tabelas de 1999/00 a 2012 só a RSSSF tem.
- D-02 conferida em todas as edições com fases (2005-2009, 2011, 2013-2015, 2018/19, 2021 ao Apertura 2026): 3º lugar de 2007
  pelo jogo do 3º lugar, a repescagem do Apertura 2023, as quartas de 2013, 2014 e 2018/19. Nenhum erro.
- **PUR1-008** (media): a classificação de 2016 tem só o campeão e o vice, sem números. As tabelas do Apertura (14 clubes) e do
  Clausura (11) estão completas na página, e 5 clubes ficam no cadastro sem nenhuma linha.
- **PUR1-009** (media): em 2000/01, os gols pró e contra são os de 1999/00, posição a posição. A RSSSF avisa "goal differences
  obviously incorrect". A tabela de 1999/00 também não fecha (276 x 286 gols).
- **PUR1-012** (baixa): dois mata-matas foram lidos como liga (mesmo defeito do GUY1-006), mas a ordem final não muda:
  - 2011: o "Match Against Fourth/Third Place" está na "Primeira fase";
  - 2023 Clausura: o "Round 1" dos playoffs virou "Fase final", com tipo liga.
- Rebaixados: a liga oficial não tem rebaixamento nas páginas (os "Relegated" são da Liga Mayor, fora do escopo). Ajustes de pontos:
  não há.
- **Código comum (PUR1-022, `nao-e-erro`):** a pur-1 não herdou nenhum defeito aberto em caso concreto:
  - `rebaixados_do_ano()` (RC5-107 a 110, 114): não há frase de queda nos trechos da liga;
  - `d02()` (RC5-111, 113): não há fase "Desempate";
  - NIVEL_FASE (DOM1-002): Apertura e Clausura são edições, não fases;
  - nota de várias linhas no `rsssf_concacaf.py` (GUY1-003): só aparece em trechos da Liga Mayor e da Liga Premier, fora do escopo;
  - "Finale" (GUY1-005): não aparece.
- Consertos da coleta conferidos:
  - 2001/02, "Sporting 5-1 Quintana" virou 1-5: a tabela dá o Quintana sem derrota, com 75-12;
  - W.O. de 2013, 2014, 2015, 2018/19 e Apertura 2025: seguem a nota da página. O 3-0 do Taurinos também está no transfermarkt.

## C. Jogos
- Fontes novas e o que deram (saídas em `revisao/PUR1/`):
  - **transfermarkt** (PRA1 = Apertura, PRC1 = Clausura, de 24/25 a 26/27; `comparar_tm.py`): 407 jogos casados, 405 placares
    iguais, datas iguais ou com +1 dia (fuso). O 4-0 do Metropolitan sobre o Fraigcomar em 2024 é erro do tm: o ogol e a tabela
    ficam com o 4-1 do pacote;
  - **ogol** (cache da coleta: 2022 Apertura, 2023 Apertura, 2024 e 2025 Apertura; `comparar_ogol.py`): 189 casados, 186 iguais.
    As 3 diferenças: o ogol inverte o Fraigcomar x Caguas; o San Juan 1-6 PR Surf do pacote fecha com a tabela; o ogol dá o placar
    de campo do 3-0 do Taurinos. Os 7 jogos do Guaynabo que ficaram sem par são o PUR1-006;
  - **Wikipédia en** (football boxes; `wiki_jogos.py`): 104 casados, 103 iguais, mais 6 jogos de 2013 com o placar igual e só a
    data da rodada (**PUR1-023**, `nao-e-erro`).
- Por década:
  - anos 1990 (28 jogos, 1998/99) e anos 2000 (280 jogos: 2001/02 e 2005-2009): sem 2ª fonte. Só a RSSSF tem os jogos; as páginas
    en de 2008 e 2009 não têm resultados, e o transfermarkt e o ogol não cobrem esses anos;
  - anos 2010: 31 jogos conferidos (2013, 2015 e 2018/19, na Wikipédia en);
  - anos 2020: cerca de 480 jogos conferidos (tm, ogol e en).
  No total, cerca de 510 jogos distintos.
- **PUR1-010** (media): em 2005 se perderam os grupos 1 e 2, e os 8 clubes ficaram numa tabela só. Os jogos das "Rounds 1-2" do
  grupo 2 ficaram com a rodada 4, e o "[Oct 23; inferred]" virou data.
- **PUR1-011** (media): no Apertura 2025, os dois mandos de DS Edusoccer x San Juan FC estão invertidos (pelo transfermarkt; no
  jogo de 04/10, também pelo ogol).
- **PUR1-018** (baixa): no Apertura 2026, o Caguas x Quintana decidido fora de campo tem 5-0 na RSSSF e 3-0 no transfermarkt.

## D. Artilheiros
- **PUR1-025** (`nao-e-erro`): nenhuma temporada tem duas fontes que se conferem (D-75). O de 2001/02, Wilfredo Rivera (21), só está
  na RSSSF. O de 2018/19, Josep Becerra (32), só está na en: ela cita a ligapuertorico.com, mas o arquivo dessa página no
  web.archive é da 2019/20. Autores de gols: só onde a RSSSF dá (223, em 2007, 2008, 2009, 2014 e 2022).

## E. Clubes
- Os 80 nomes só colidem com eles mesmos no banco, porque a carga é da pur-1. Os homônimos levam o país, e está certo: River Plate
  Ponce, Sevilla FC, Don Bosco (o Don Bosco do Haiti está no banco), España FC e Deportivo Español. O país novo, PUR (CONCACAF),
  está no banco; falta a bandeira, que é pedido da coleta.
- Identidades da opção A, julgadas pela D-29 a (**PUR1-021**, `nao-e-erro`), com o futbolboricua e a en como prova:
  - Roosevelt antigo = moderno: certo;
  - Guayama FC de 1971/1974/1991 = o de hoje: certo;
  - Don Bosco antigo = moderno: certo (fundado em 1952, na Liga Puerto Rico);
  - Fraigcomar = Atléticos Fraigcomar: certo;
  - dois Leones: certo;
  - Nacional de Carolina separado dos Gigantes: certo, porque jogaram em paralelo de 1998 a 2001.
- Achados de identidade com prova (média, cada um com uma decisão):
  - **PUR1-003**: San Juan FC = Real San Juan FC. Há o edito real de 20/01/1921, que deu o título de "Real" ao San Juan FC;
  - **PUR1-004**: Interguayamés, Atlético Guayamés e Brujos de Guayama = Guayama FC;
  - **PUR1-005**: Vaqueros de Bayamón = Bayamón FC (a en diz "formed 1999 ... champions 2000 and 2002");
  - **PUR1-006**: o Guaynabo do Apertura 2023 é o Guaynabo Gol (Wikipédia en e ogol).
- Baixos:
  - **PUR1-015**: o nome é "Millonarios FC", não "Millionarios";
  - **PUR1-016**: a cidade do Don Bosco é San Juan, não Bayamón;
  - **PUR1-017**: o CF Maunabo de 2001/02 foi ligado aos Leones sem prova;
  - **PUR1-019**: o FC Leones de 2014 é de Ponce pela RSSSF e de Maunabo pela en.
- Escudos: o pacote não tem (pedido da coleta: 17 nomes do ogol). Não se aplica nesta revisão.

## F. Painel
- Não se aplica: a pur-1 não está no site. Os textos do pacote estão no PUR1-013.

## Perguntas ao Guilherme
1. **PUR1-D1** Importar os 31 jogos da Supercopa DirecTV como a PRSL 2010, com o vice Puerto Rico Islanders? (rec.: A, sim;
   PUR1-001)
2. **PUR1-D2** Criar as edições de 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul)? (rec.: A, sim; 1994 fica só com o Don
   Bosco; PUR1-002)
3. **PUR1-D3** Juntar o San Juan FC (1915, 1920) ao Real San Juan FC? (rec.: A, juntar; PUR1-003)
4. **PUR1-D4** Juntar Interguayamés, Atlético Guayamés e Brujos de Guayama ao Guayama FC, com os nomes de época? (rec.: A, juntar;
   PUR1-004)
5. **PUR1-D5** Juntar os Vaqueros de Bayamón (2005) ao Bayamón FC? (rec.: A, juntar; PUR1-005)
6. **PUR1-D6** Passar o Guaynabo do Apertura 2023 para o Guaynabo Gol? (rec.: A, sim; PUR1-006)
7. **PUR1-D7** Dar cadastro próprio ao CF Maunabo de 2001/02, separado dos Leones? (rec.: A, separar; PUR1-017)

Detalhes, opções e provas: entregas do grupo PUR1 (achados e decisões) e `revisao/PUR1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesp/p-ricochamp.html e p-rico<ano>.html (páginas da coleta em
  `data/coleta/pur-1/rsssf/`).
- futbolboricua: https://futbolboricua.co/historia-clubes-pr/ ;
  https://futbolboricua.co/se-redescubre-el-edicto-real-del-real-san-juan/
- Wikipédia en: https://en.wikipedia.org/wiki/List_of_Puerto_Rican_football_champions ; páginas de temporada (2010, 2011, 2013 a
  2016 e 2018-19 a 2026-27) e de clubes (Guayama_FC, Bayam%C3%B3n_FC, Don_Bosco_FC_(Puerto_Rico)), no cache
  `data/cache/revisao/PUR1/`.
- Wikipédia es: https://es.wikipedia.org/wiki/Liga_de_f%C3%BAtbol_de_Puerto_Rico ;
  https://es.wikipedia.org/wiki/Temporada_2010_de_la_PRSL
- transfermarkt: https://www.transfermarkt.com/liga-puerto-rico-apertura/gesamtspielplan/wettbewerb/PRA1/saison_id/<ano> e PRC1
  (só de 24/25 a 26/27).
- ogol (cache da coleta): `data/cache/ogol-pur-1/*.json`.
