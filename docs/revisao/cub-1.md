# Revisão: Campeonato Cubano (`cub-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo CUB1. São 25 achados com o prefixo `CUB1`: 5 altos, 11 médios, 5 baixos
abertos e 4 `nao-e-erro`. Revisei o pacote do commit 1c8d53b2 (16/12). O banco local é igual ao pacote: 107 edições,
3.724 jogos, 493 linhas de classificação e 3.459 gols com autor. **A cub-1 não está no site**: `/dados/cub-1.js` devolve
a página inicial, e o `painel/dados/cub-1.js` ainda não existe.

**Resumo.** Os títulos estão certos. A Wikipédia es dá os mesmos 102 campeões e 47 vices; as outras 5 edições são
diferenças da própria nota [Pra 13] da RSSSF, e o escopo é a lista dela. Os placares também: 514 de 526 iguais ao ogol, que
a coleta baixou e não usou para os jogos. As identidades La Habana / Provincia de La Habana estão certas.

Os problemas estão na classificação e nos rebaixados:
- em 1980 a linha "=8." não foi lida;
- em 2025 o NIVEL_FASE põe os perdedores do Play-In acima do 3º lugar (DOM1-002);
- o 3º de 2002/03 está trocado;
- de 1999/00 a 2003 a classificação soma jogos que faltam e perde os pontos dos pênaltis;
- faltam 15 rebaixados (1980, 1982, 2009/10).

Há ainda dois defeitos de código comum e três identidades sem prova.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 107 edições (69 sem jogos), 3.724 jogos (3.602 com placar), 8.663 gols, 3.459 com
  autor, 48 clubes e 7 linhas de artilheiro.
- Pacote x banco (`revisao/CUB1/pacote_banco_site.py`, saída `.txt`): iguais em edições, jogos (incluindo grupo e fase),
  classificação e gols. O país novo CUB (CONCACAF) já está no banco.
- Varredura de tela adaptada ao pacote (`revisao/CUB1/varredura_pacote.py`, cópia da do GUY1; saída `varredura.txt`). Não achou
  clube contra ele mesmo, jogo repetido, clube com 2 jogos no dia nem campeão fora do 1º. Os avisos:
  - 69 edições só com campeão (e vice): esperado;
  - "pontos fora de ordem" em 1980 (CUB1-001), 2025 (CUB1-003), em 1999/00 a 2003 (CUB1-005) e nas edições com fase final, onde
    está certo pela D-02;
  - 1998 "36 pts em 15 jogos" (CUB1-008);
  - 1956 e 1997 com clubes que jogaram e estão fora da tabela (CUB1-012);
  - 2025 com "fase fora de ordem" (CUB1-010);
  - 330 "mesmo mando repetido": turnos múltiplos, sedes únicas (1967 a 1969, 2017, 2018) e grupos sem marca (CUB1-009); sem 2ª
    fonte para conferir os mandos antigos.
- Textos da ficha (CUB1-020, baixa):
  - "menos jogos que o esperado" em 2008/09, 2009/10, 2015 e 2016, quando são jogos a mais (como DOM1-015);
  - "No banco: ainda não", mas o banco já tem a cub-1.

## A. Edições e títulos
- As 107 edições são os 107 títulos da lista da RSSSF (`cubachamp.html`), escopo A aprovado em 16/12. O Profesional de
  1948-1956 fica fora, e 1956 é o Torneo de dezembro de 1955 (CUB1-025).
- Campeões e vices contra a Wikipédia es, "Títulos nacionales por años" (`revisao/CUB1/eswiki_campeoes.txt`):
  - campeões: 102 de 107 iguais;
  - **CUB1-017** (baixa): em 1913, 1914, 1916 e 1918 a es dá o "championship leader" do [Pra 13], que a própria lista cita
    nas notas [*1] a [*4] ([*5] fala de 1930). Recomendação: manter e pôr a nota (CUB1-D4). A es usa um ano só para as
    temporadas divididas (1999 = 1999/00); 1945 e 1946 = 1944/45 e 1947;
  - vices: 47 de 47 (FAR = Fuerzas Armadas Revolucionarias).
  - A en (Liga Nacional de Cuba) copia a lista da RSSSF.
- **CUB1-011** (media): faltam vices que as páginas baixadas pela coleta dão:
  - 1931 e 1933, Iberia;
  - 1941, Centro Gallego;
  - 1948, Deportivo España, depois do playoff (clube de Havana; não é o Deportivo Español de Santiago);
  - 1949, Juventud Social Ceiba, na final;
  - 1912 e 1925 só a es tem.
- **CUB1-012** (media): faltam o 3º da lista de 1978/79 a 1997, os semifinalistas de 1956 e os pontos do hexagonal de 1997.
- **CUB1-018** (baixa): 1912 tem jogos e tabela na `cuba12`, e 1948 tem a tabela final, mas as duas edições dizem "a RSSSF
  não tem os jogos".

## B. Classificação
- **CUB1-001** (alta), 1980: a linha "=8." não é lida pelo `_LINHA_TAB`. Guantánamo e Santiago de Cuba (8º empatados,
  desempate por W.O. do Guantánamo) ficaram em 14º e 13º.
- **CUB1-002** (alta): faltam 15 rebaixados:
  - 1980, os 6 de baixo para a Segunda División (CUB1-D5);
  - 1982, o Matanzas, que perdeu o "Relegation Playoff";
  - 2009/10, os 8 de baixo ("relegated to the Liga de Ascenso") e o Santiago, que perdeu a repescagem.
  O código só lê o "Relegated" na linha da tabela, o mesmo defeito do LBY1-001. Os 7 rebaixados que estão marcados batem com
  a página.
- **CUB1-003** (alta), 2025, NIVEL_FASE herdado (DOM1-002): as fases do Clausura têm nível 0 e a Repescagem (Play-In) tem 1.
  Guantánamo, que ganhou a disputa do 3º lugar, ficou em 6º, e Ciego de Ávila e Artemisa, que nem jogaram o Clausura, ficaram
  em 4º e 5º. Em 2022 e 2023 a ordem bate com a tabela do Clausura.
- **CUB1-004** (alta), 2002/03: o 3º é o Cienfuegos (página e lista), não o Pinar del Río.
- **CUB1-005** (alta), 1999/00 a 2003: a classificação é a soma dos jogos que a página tem (faltam muitos), com 3-1-0 e sem os
  pontos dos pênaltis. Exemplos:
  - em 2000/01, seis clubes têm 1 ou 2 jogos, e o campeão tem 23 jogos e 44 pontos;
  - em 1999/00 e 2001/02 a ordem dos eliminados muda.
  As tabelas publicadas de cada grupo e da 2ª fase estão completas, no formato "V E1/E2 D". Comparação clube a clube em
  `revisao/CUB1/tabelas_1999_2005.txt`.
- **CUB1-008** (media): 1998 era de 3 pontos por vitória (11-3-1 = 36). Hoje está com 2 pontos e um "ajuste" de +3 a +11.
- **CUB1-009** (media): os grupos sumiram em 16 edições. O `_GRUPO` recusa "Grupo A (Occidental)" e não conhece "Llave".
- **CUB1-010** (media), nomes e tipos de fase:
  - 1998: o hexagonal virou "Quartas de final" de ida e volta, com 38 jogos;
  - 1999/00 e 2000/01: a disputa do 3º está dentro da "Semifinal";
  - 2013: as etapas têm nomes trocados;
  - 2025: o Play-In vem depois da final.
- Conferido pela D-02 nas 26 edições com fases. Os 3º lugares das 26 edições de 1980 a 2025 batem com a lista, menos 2002/03 e
  2025.
- **Código comum (CUB1-024, `nao-e-erro`):**
  - não aparecem os defeitos de `rebaixados_do_ano()` com frase negada (RC5-107 a 110 e 114): não marcou nada em 2010/11 ("both
    teams remain at former level"), 2013 ("no relegation") e 2016;
  - não aparece o de `d02()` (RC5-111, 113): os desempates de 1927, 1966 e 1980 ficam fora da soma;
  - não há "Finale" (GUY1-005).
  - Herdados de fato: NIVEL_FASE (CUB1-003), nota em duas colunas (CUB1-006) e a falta de marca de rebaixado por frase ou
    playoff (CUB1-002).

## C. Jogos
- Fonte nova: o ogol, do cache da coleta (`revisao/CUB1/comparar_ogol.py`, saída `.txt`). 538 jogos casados em 2014, 2018,
  2022, 2023 e 2025, com 514 de 526 placares iguais (**CUB1-023**, `nao-e-erro`). Nos 12 diferentes, o pacote é igual à RSSSF
  e a tabela da página fecha. Datas: 525 de 538 iguais, 13 com 1 dia de diferença. As finais de 2022 e 2023 e a final do
  Apertura de 2025 também batem.
- 1966 e 1967: 67 de 67 datas iguais à página (`datas_1966_1970.txt`).
- **CUB1-006** (media), nota em duas colunas: é o GUY1-003 herdado.
  - Em 2003 o "awarded 0-3]" do Matanzas x Cienfuegos foi parar no Ciego de Ávila 3-0 Santiago, que virou 0-3.
  - Em 2004/05 o "abandoned at 0-2 in 80'" do Ciego x Las Tunas anulou o Sancti Spíritus 1-1 Santiago.
  - Com a leitura certa, a 2ª fase de 2003 e o grupo do Sancti Spíritus de 2004/05 fecham com a tabela. As explicações "placar
    trocado" e "falta um jogo" vêm deste erro.
- **CUB1-007** (media): há 8 jogos decididos fora de campo em que a nota diz o vencedor, mas o pacote não ("awarded to HOL",
  "w/o").
- **CUB1-019** (baixa): um autor de gol falso, "Grupo C vs Grupo D" (1999/00).
- Por década:
  - até 1999: sem 2ª fonte de jogos. Só a RSSSF tem jogos; o transfermarkt não tem a liga, e o Soccerway monta a página por
    script;
  - anos 2010 e 2020: ogol, como acima.

## D. Artilheiros
- **CUB1-013** (media): as 7 linhas do pacote vêm da contagem dos gols com autor, uma fonte só, contra a D-75, e 6 estão
  erradas. Exemplos:
  - 2006: Tielves 13 no pacote, mas Zuaznabar 15 na RSSSF, na es e na en;
  - 2009/10: Sander Fernández 23 no pacote, mas 29 nas três fontes;
  - 2007/08: Muñoz 16 no pacote, mas Ayala 22.
- Há duas fontes que se conferem (página da RSSSF + Wikipédia) em 10 temporadas: 1982, 1999/00, 2000/01, 2001/02, 2002/03,
  2003, 2004/05, 2006, 2009/10 e 2014.

## E. Clubes
- Os 48 nomes só colidem com eles mesmos no banco. Os homônimos com o país estão certos: Olimpia SC, Deportivo Español, Cerro,
  Racing e Azucareros (Cuba). O "Mineros" cubano convive com o "Mineros (Equador)".
- La Habana x Provincia de La Habana (**CUB1-022**, `nao-e-erro`): a separação está certa. As páginas põem as duas na mesma
  tabela (1980, 2000/01, 2005/06, 2009/10); "La Habana (Guanajay)", rebaixada em 2010/11, é a província; Artemisa e Mayabeque
  foram fundados em 2011.
- Sem prova de continuidade (D-29 a, Pas Hamedan):
  - **CUB1-014** (media, CUB1-D1): a "Habana" de 1965-1970/71, uma seleção provincial, está no La Habana FC de 1916;
  - **CUB1-015** (media, CUB1-D2): o Azucareros de 2004/05, criado para a vaga do Guantánamo, está junto do campeão de 1974 e
    1976;
  - **CUB1-016** (media, CUB1-D3): o Industriales de 1963-1977 está junto do Industriales (La Habana) de 1999-2010.
- **CUB1-021** (baixa, banco-painel): falta a bandeira e há 0 escudos no banco. Os 16 escudos já estão baixados; conferi todos
  na folha de contato.

## F. Painel
- Não se aplica: a cub-1 não está no site. Pela regra de 16/12, ela só entra depois dos altos CUB1-001 a 005.

## Perguntas ao Guilherme
1. **CUB1-D1:** separar a "Habana" de 1965 a 1970/71 (seleção provincial; títulos de 1965 a 1967) do La Habana FC de 1916?
   (rec.: separar; CUB1-014)
2. **CUB1-D2:** separar o Azucareros de 2004/05 do Azucareros campeão de 1974 e 1976? (rec.: separar; CUB1-015)
3. **CUB1-D3:** separar o Industriales de 1963-1977 do de 1999-2010 até haver uma 2ª fonte? (rec.: separar; CUB1-016)
4. **CUB1-D4:** manter os campeões da RSSSF em 1913, 1914, 1916, 1918 e 1930, com a nota do [Pra 13]? (rec.: sim; CUB1-017)
5. **CUB1-D5:** 1980: marcar como rebaixados os 6 que foram para a Segunda División? (rec.: sim; CUB1-002)

As opções e as provas estão nas entregas do grupo CUB1 (achados, decisões, fontes e plano); os scripts estão em
`revisao/CUB1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesc/cubachamp.html e cubaAA/cubaAAAA.html, em `data/coleta/cub-1/rsssf/`.
- Wikipédia es: https://es.wikipedia.org/wiki/Campeonato_Nacional_de_F%C3%BAtbol_de_Cuba
- Wikipédia en: https://en.wikipedia.org/wiki/Liga_Nacional_de_Cuba ; https://en.wikipedia.org/wiki/FC_Industriales ;
  https://en.wikipedia.org/wiki/FC_La_Habana ; https://en.wikipedia.org/wiki/FC_Artemisa ; https://en.wikipedia.org/wiki/FC_Mayabeque
  (cache em `data/cache/revisao/CUB1/`).
- ogol, cache da coleta: `data/cache/ogol-cub-1/` (https://www.ogol.com.br/jogo/...).
- Sem uso: transfermarkt (não tem a liga), Soccerway (página montada por script), BetExplorer (bloqueado no Brasil).
