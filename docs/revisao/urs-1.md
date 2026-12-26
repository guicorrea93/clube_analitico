# Revisão: Campeonato Soviético (`urs-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo URS1. Achados com prefixo `URS1` (15: 1 alto, 5 médios, 6 baixos,
3 `nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"); a urs-1 não está no banco
local nem no site (https://clubeanalitico.pages.dev/dados/urs-1.js devolve a página inicial).

**Resumo.** Campeão, vice e 3º das 54 edições, o número de clubes, os gols e os rebaixados batem com a Wikipédia russa
(fonte nova), e 11.088 de 11.111 placares casados com as listas de jogos dela também (as 23 diferenças são jogos anulados,
um W.O. e 2 placares em que a própria tabela da ru fecha com o pacote). Os erros estão na ordem de 1980 (8º a 10º pela
Wikipédia en, contra a RSSSF e a ru), nos artilheiros de 1938, 1967 e 1968 (leitor da RSSSF), na identidade de clubes
refundados que herdaram a chave de outro (Volga de Gorky = Volga de 1998; Spartak Tbilisi = Spartaki de 2002) e na falta dos
nomes de época (D-03).

## Pacote (números da ficha)
- 54 edições, 12.296 jogos, 31.307 gols (31.249 com autor), 64 clubes (24 novos e 40 com a chave de outros cadastros):
  conferem com os CSVs. Teste de carga (coleta/comum/testar_carga.py, banco de teste no scratchpad, apagado): "urs-1: 54
  edições, 12296 jogos, 51 clubes novos -> OK".
- Varredura adaptada ao pacote (`revisao/URS1/varredura_pacote.py`, cópia da do HUN1; saída `revisao/URS1/varredura.txt`): sem
  clube contra ele mesmo, jogo repetido, 2 jogos no mesmo dia, data fora da temporada, campeão fora do 1º ou posição repetida.
  Os avisos são esperados: "pontos != V·pv+E" em 1936-1937 (sistema 3-2-1, a derrota vale 1) e em 1973 (empate 0, pênalti em
  `ajuste_pontos`), "pontos fora de ordem" entre grupos de colocação (1960, 1961, 1962, 1969), "mesmo mando repetido" no grupo
  do 15º ao 20º de 1969 (os clubes se enfrentam 3 ou 4 vezes) e no desempate de 1970, e os dois desistentes com jogos
  anulados (1940, 1990).

## A. Edições e títulos
- 54 edições = os 54 títulos da RSSSF (escopo A): duas em 1936 e duas em 1976, sem 1941 (abandonado) e sem 1942-1944.
- Contra a tabela de medalhistas da Wikipédia ru (`revisao/URS1/podio_ru.py`, saída `podio_ru.txt`): campeão, vice e 3º
  **54/54**, número de clubes 54/54, gols 54/54, jogos 52/54 (1940 e 1990: a ru não conta os jogos anulados, que o pacote tem
  como n/p). **URS1-013** (não é erro).
- 1936 primavera/outono e 1976 primavera/outono: campeões, vices, formatos (turno único) e a ausência de rebaixamento na
  primavera de 1976 certos.

## B. Classificação
- Tabelas finais contra as páginas de temporada da Wikipédia ru (`revisao/URS1/comparar_tabelas.py` e `ver_fases.py`; saída
  `comparar_tabelas.txt`): 42 temporadas iguais linha a linha (posição, J, V, E, D, gols e pontos); 1960, 1961, 1962 e 1969
  iguais grupo a grupo (a D-02 e a D-74 A: grupos de colocação com os números da 2ª fase como as tabelas os contam); nas outras
  8, só as diferenças abaixo.
- **URS1-003** (alta) 1980: 8º Dinamo Minsk, 9º Ararat, 10º SKA Rostov (ordem da Wikipédia en). A RSSSF (su80, a base da
  coleta) e a ru dão Ararat, SKA, Dinamo Minsk.
- Limite de empates 1978-1988: os ajustes negativos das 11 temporadas iguais aos "(-n)" da ru. 1973: os 66 empates têm os
  pênaltis, e os pontos batem com a ru.
- Rebaixados (`revisao/URS1/rebaixados.py`, saída `rebaixados.txt`): iguais às linhas vermelhas da ru nas temporadas em que a ru
  marca queda de fato; as linhas vermelhas sem queda (1936, 1937, 1946, 1947, 1959, 1965, 1967) são os salvos pelo aumento da
  liga, e o pacote acerta ao não marcar (D-18). 1940 (Serp i Molot pela marca da RSSSF; o clube foi desfeito no início de 1941)
  e 1961 (Kalev, o pior das repúblicas; a ru de 1962 confirma) certos.
- Desistentes: 1952 CDSA e 1953 MVO fora da tabela (a ru tem a linha com os jogos anulados); **URS1-008** (baixa): a ru lista
  os 9 jogos anulados com data e placar, que a coleta não achou.

## C. Jogos
- Fonte nova: as listas de jogos das páginas de temporada da Wikipédia ru (`revisao/URS1/comparar_jogos.py`; diferenças em
  `revisao/URS1/comparar_jogos_ru.txt`). 11.111 dos 12.296 jogos casados, por década: 1930s 200, 1940s 774, 1950s 1.518,
  1960s 2.941, 1970s 2.496, 1980s 2.788, 1990s 394.
  - Placar: 11.088 iguais. As 23 diferenças: 20 jogos anulados do Lokomotiv Tbilisi (1940, n/p no pacote), o W.O. de 1940
    (Dinamo x Zenit, sem gols pela D-59) e 1951 Torpedo x VVS (2 jogos; a lista da ru repete a matriz en, mas as tabelas da ru
    e da en fecham com a RSSSF: **URS1-014**, não é erro).
  - Data: 11.050 iguais, 46 a um dia, 15 a 2 dias ou mais; mando: 19 diferentes. A lista está no **URS1-011** (baixa): de 1970 a
    1991 a ru concorda com o ogol (2 x 2 com a RSSSF e a matriz en); 1980 Spartak x Dynamo Kyiv (ru 16/06) é erro da ru (rodada
    8, 15-17/05).
- W.O. (6) e n/p (21): conferidos com as notas da RSSSF e da ru; sem placar inventado.

## D. Gols e artilheiros
- Artilheiros contra a tabela de medalhistas da ru: 50 de 54 iguais.
  - **URS1-004** (media) 1967 com o Abduraimov (22) junto do Mustygin (19), e 1968 sem artilheiro: o leitor da ussrtops exige
    2 espaços entre o jogador e o clube ("Gavasheli Dinamo Tbilisi" tem um).
  - **URS1-005** (media) 1938: Ponomarev 19 (RSSSF); a Wikipédia en e a ru dão Makar Goncharenko (Dynamo Kyiv) 20 (D-75).
- Gols com autor nunca acima do placar. **URS1-009** (baixa): 1962 Pakhtakor 2-1 Moldova, gol de 48' com o nome vazio (RSSSF
  "?").

## E. Clubes
- Chaves contra os outros pacotes e o banco (`revisao/URS1/identidade.py`): as 40 chaves de outros cadastros existem lá com o
  mesmo país e a mesma cidade (rus, ukr, geo, blr, arm, aze, kaz, mda, ltu, lva, est, uzb, tjk; ukr-1, aze-1 e uzb-1 já estão no
  banco). Nenhum homônimo de outro país juntado.
- Linhagens conferidas pelos artigos da ru (`revisao/URS1/mapa_artigos.json`, cada artigo da ru casado a uma chave pelos
  números das tabelas): CDKA/CDSA/CSK MO/CSKA; Stalinets = Zenit e o Zenit de 1938 à parte (PE-46, decidido); Krasnaya Zarya =
  Elektrik (a ru redireciona um para o outro); Traktor/Torpedo Stalingrado = Rotor; Zenit Kuibyshev = Krylia Sovetov; SKVO =
  SKA Rostov; Avangard = Metalist; Spartak/Belarus = Dinamo Minsk; Dinamo/Spartak Yerevan = Ararat; Moldova = Zimbru; Spartak
  Vilnius = Žalgiris; Neftyanik = Neftçi; Daugava soviético à parte do de 2003 (lva-1); Pamir com a chave do tjk-1, coerente
  com a separação do CSKA Pamir (**URS1-015**, não é erro). Os Dínamo, Spartak, Lokomotiv e Torpedo de cada cidade têm um
  cadastro cada.
- **URS1-001** (media) o Volga de Gorky (1964; clube de 1963, dissolvido em 1984) usa a chave do Volga do rus-1 (fundado em
  1998). **URS1-002** (media) o Spartak Tbilisi de 1951 usa a chave do Spartaki do geo-1 (refundado em 2002). Pela D-29 a 2,
  outros clubes; pela identidade 1, como está: pergunta URS1-D1.
- **URS1-012** (baixa) o Dinamo Odessa de 1938-1939: a ru (e a história oficial do Chornomorets) o liga ao Chornomorets; a en
  tem artigo à parte. Pergunta URS1-D2.
- **URS1-006** (media) nenhum nome de época (D-03): o clubes.csv não tem "epoca:", e as 54 edições mostram os nomes de hoje
  (Zenit Saint Petersburg campeão de 1984, Zorya Luhansk de 1972, Dnipro de 1983 e 1988, Rotor Volgograd em 1938...).
  **URS1-007** (baixa) exibição "Torpedo NN Nizhny Novgorod".
- **URS1-010** (baixa) 7 observações em inglês (1946, 1947, 1976 primavera).
- Escudos: fora do pacote (virão do ogol, 1970-1991); não conferidos.

## F. Painel
- Não se aplica: a urs-1 não está no banco nem no site.

## Perguntas ao Guilherme
1. **URS1-D1** Refundação coberta por um artigo só da Wikipédia en (Volga de Gorky x Volga de 1998; Spartak Tbilisi de 1946 x
   Spartaki de 2002; e o Rotor de 2020/21 no rus-1): vale a D-29 a (outro clube, rec.) ou a identidade 1 (como está)?
2. **URS1-D2** O Dinamo Odessa de 1938-1939 fica à parte (como está, rec.) ou vai para o Chornomorets?

Detalhes, opções e provas: `decisoes_URS1.md` do grupo (scratchpad da RC6).

## Fontes
- Wikipédia ru (fonte nova): https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу (medalhistas e artilheiros) e as 54
  páginas "Чемпионат СССР по футболу <ano> (...)" (tabela final, grupos, lista de jogos com data e placar).
- Wikipédia en (artigos de clube): https://en.wikipedia.org/wiki/FC_Volga_Nizhny_Novgorod , FC_Dynamo_Odesa , FC_Spartaki_Tbilisi,
  1938_Soviet_Top_League.
- RSSSF (já da coleta, como 3ª opinião): https://www.rsssf.org/tabless/su80.html , su62.html, tablesu/ussrtops.html.
- Testadas e sem uso: klisf.info (não conecta), wildstat.ru (Cloudflare, 403), footballfakts.ru (o endereço antigo das tabelas
  dá 404 e a navegação é por script).
- Scripts e saídas: `revisao/URS1/` (baixar.py, ruwiki.py, ru_tabelas.py, comparar_tabelas.py, ver_fases.py, rebaixados.py,
  podio_ru.py, comparar_jogos.py, identidade.py, varredura_pacote.py, gera_csv.py); cache em `data/cache/revisao/URS1/`.
