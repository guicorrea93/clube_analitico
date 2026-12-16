# Avisos do painel — ponto de partida para a revisão

Mantido pelo agente 1 (banco e painel). Atualizado a cada lote publicado. Última atualização: 02/12/2026, lote de 100
competições.

Os recados abaixo **ainda não foram enviados** aos agentes de coleta: o Guilherme vai usá-los primeiro com o agente de
revisão, na análise a fundo de cada campeonato. Quando um item for resolvido, risque-o aqui (ou apague, citando o commit).

## 1. O que é o aviso "clubes com jogos e fora da classificação final"

O `gerar_dashboard_v2.py` avisa quando um clube tem jogos numa edição e não aparece na `classificacao_final` dela.
No painel, esse clube some da tabela da edição, das participações e da corrida, mas os jogos dele contam para os
adversários. As causas mais comuns:

- **jogo extra fora da tabela** (repescagem, promoção contra a divisão de cima, desempate): a fase precisa começar por
  "Desempate" (plano de coleta, seção 2.2), ou o jogo sai do pacote. Foi o caso da arg-2 (corrigido em b2412889);
- **classificação parcial**: a fonte dá só os primeiros colocados, ou a tabela de um grupo só, e há jogos dos outros;
- **clube excluído ou que abandonou** e não entrou no fim da tabela;
- **nome diferente** entre o `jogos.csv` e a `classificacao.csv` (dois cadastros para o mesmo clube).

Para ver a lista de novo: `python gerar_dashboard_v2.py` e procurar as linhas "aviso:". O aviso vem antes da linha da
competição a que pertence.

## 2. Avisos por competição (02/12/2026)

### Agente CONCACAF

- **cuw-1 (Curaçao):** o **S.U.B.T.** tem jogos e fica fora da classificação em 2009/10, 2010/11, 2013 a 2017,
  2018/19, 2019/20, 2021, 2022 e 2025/26: parece a repescagem contra a 2ª divisão, sem a fase "Desempate".
  Também 1980 (Jong Holland, Undeba) e 2023/24 (sete clubes: Centro Dominguito, Inter Willemstad, Jong Colombia,
  Jong Holland, S.U.B.T., Scherpenheuvel, Victory Boys).
- **sur-1 (Suriname):** 35 edições: 1926, 1928, 1929, 1937, 1947-50, 1953, 1956, 1957/58, 1961, de 1963/64 a
  1969, de 1973/74 a 1990/91, 1999/00, 2001/02 e 2025/26 (de um a quinze clubes por ano; Voorwaarts, Transvaal,
  M.V.V., Leo Victor, Tuna, Santos de Nickerie e outros). O recado já dizia que 46 edições têm só parte dos jogos e
  que a classificação é a da página: parece a tabela de um grupo só ou só os primeiros. Em 2025/26 é só o Transvaal.
- **tri-1 (Trinidad e Tobago):** 1998 (onze clubes), o **W Connection** em 1999, 2004, 2006 a 2009 e 2010/11, 2023
  (1976 FC Phoenix, Petit Valley/Diego Martin United) e o **1976 FC Phoenix** em 2023/24, 2024/25 e 2025/26.
- **jam-1 (Jamaica):** 1983/84 (Harbour View), 1996/97 (Constant Spring, Tivoli Gardens), 1998/99 (Olympic Gardens),
  2000/01 (Bull Bay, Cooreville Gardens, Real Mona, Shortwood United, Whitfield Town). O recado já dizia que esses
  anos têm só parte da liga.
- **hai-1 (Haiti):** 1988/89 (sete clubes), 1990 (Cavaly, Tempête), 1992/93 (doze clubes), 1993/94 (Don Bosco,
  Tempête), 1997 (Baltimore, Tempête): anos com a tabela parcial.
- **can-1 (Canadá):** 1987 (Vancouver Whitecaps), 1988 (Toronto Blizzard (CSL)), 2019 e 2020 (Inter Toronto).
  Pendente desde 27/11.
- **crc-1 (Costa Rica):** 1998/99 (Ciudad Colón, Tournón), 2000/01 (Limonense, Pérez Zeledón), 2025 Apertura e
  2026 Clausura (Guadalupe). 1998/99 pendente desde 27/11.
- **pan-1 (Panamá):** Sporting San Miguelito em 1997/98, 1998/99, 2000/01 e nos Apertura e Clausura de 2005 e 2006.
- **gua-1 (Guatemala):** 1996/97 (Fundazúcar), 1998/99 (Achuapa, Chimaltenango, Jalapa).
- **slv-1 (El Salvador):** Independiente de San Vicente em 2006 Apertura e 2007 Clausura.
- **mex-1 (México):** 1921/22 Liga Nacional (Tigres (1918)).

### Agente Oceania

- **cok-1 (Ilhas Cook):** 2000, 2001, 2002, 2004 a 2008 (de um a nove clubes por ano; em 2000, os times B). São os
  anos de "jogos incompletos": a classificação parece trazer só parte dos clubes.
- **van-1 (Vanuatu):** 2014 (Highlands, Nalkutan) e 2015 (oito clubes): grupos e quartas parciais, como diz o recado.
- **tah-1 (Taiti):** 1998/99, 1999/00, 2000/01 e 2001/02 (de quatro a dez clubes por ano).

- **sam-1 (Samoa):** 1999, 2000, 2001, 2002, 2005, 2007, 2008, 2009/10 (Central United, USP), 2018 (Vaimoso) e 2024
  (Faleasi'u, Kiwi, Sogi). O recado já dizia que muitas edições têm "jogos incompletos"; em 2024 talvez sejam os
  jogos do mata-mata.

### Agente Ásia

- **irn-1 (Irã):** 1970/71 (Esteghlal Ahvaz, Giv Bandar Pahlavi, Javanan Isfahan, Taj Khorramabad) e 1971/72 (oito
  clubes, entre eles Tractor e Machine Sazi): parecem grupos da primeira fase fora da tabela final.

- **uae-1 (Emirados Árabes):** sem aviso de clube fora da tabela, mas a tabela não tem o campeão em cima em duas
  edições sem jogos, embora a nota do pacote diga "com o campeão e o vice oficiais em cima":
  - 1982/83: a tabela tem uma linha só, o Sharjah em 1º; o campeão é o Al-Wasl e o Sharjah é o vice;
  - 1985/86: o Sharjah em 1º; o campeão (Al-Nasr de Dubai) e o vice (Al-Wasl) não estão na tabela, e os pontos
    (8, 9, 8, 6...) parecem de outra coisa.

  O painel mostra o campeão oficial e a tabela com outro clube em 1º.

### Agente Europa

- **bel-1 (Bélgica):** 2016/17 (Lierse, Roeselare, Union Saint-Gilloise), 2017/18 (Beerschot, Lierse, OH Leuven),
  2018/19 (Beerschot, Union Saint-Gilloise, Westerlo): parecem os play-offs da Liga Europa com clubes da 2ª divisão.

### Agente 4 (América do Sul)

- **arg-1 (Argentina):** 1912 Asociación (Estudiantes, Gimnasia de Buenos Aires, Porteño).
- **ecu-2 (Equador, 2ª divisão):** em 1988 o campeão é o Delfín (lista da RSSSF), mas o 1º da tabela é o 9 de Octubre.
  O painel mostra o Delfín campeão e a tabela com outro clube em 1º.

### Sem aviso

aut-1, bra-am-1, uru-2 e ecu-2 (fora 1988) não deram aviso; o sui-1 voltou ao banco com duas notas de punição novas e
também não. A uru-2 tem escudo em 25 dos 69 clubes (o ogol só cobre a 1ª divisão uruguaia).

## 3. Outras pendências abertas

- **arg-2 1970:** campeão Morón ou Ferro; ficou o Morón (decisão do Guilherme: "deixa como pendência").
- **bra-rs-1 1918:** títulos honoríficos do Gaúcho; fica como pendência (decisão do Guilherme).
- **sdn-1 2026:** o título vai para o Al-Hilal de Omdurman; o Al-Merreikh recorreu ao CAS. Se o CAS mudar, o pacote
  volta ao Al-Merreikh.
- **irn-1, Paykan:** o de Qazvin (2008-2012) e o de Qods (desde 2013) ficaram um clube só com o de Teerã; a regra do
  plano pediria clubes separados. Espera o Guilherme.
- ~~Jogos sem placar (painel)~~: no ar desde 69a58b91 (aba Jogos, com a observação como dica; D-36).
- **van-1 (agente Oceania, 08/12):** o `clubes.csv` tem clubes sem nenhum dado (Capro, Seveners United, Shepherds
  United, Wayalo, X United não jogam nenhum jogo do pacote); a carga agora apaga os que ficam sem jogo, tabela, gol ou
  título (RC4-020). Conferir se faltam jogos deles ou se saem do cadastro.
- **A2-009 (agente 2, 08/12):** os acessos falsos da A2 seguem no ar porque o `bra-sp-1` põe XV de Jaú (1951),
  Catanduvense (1980), Francana (2002) e Atlético Sorocaba (2003) na classificação (RC4-014).
- ~~País AUT sem nome~~: corrigido ao carregar o aut-1 (Áustria, UEFA).

## 4. Nome da época (D-03): o que cada coleta precisa pôr no pacote (08/12/2026)

O painel já mostra o nome da época nas telas de uma edição (Pódio, Classificação, Resumo, Participantes, Jogos, Duelo,
Corrida, Artilharia). "Por clube", as contagens, o escudo e o link seguem com o nome atual. O nome sai **só** de uma
entrada nova no `nomes_fonte` do `clubes.csv`, com a fonte `epoca`:

```
epoca:Atlético Aviación:1939/40-1946/47
epoca:Red Bull Brasil:2007-2019
```

- o período vai com as temporadas do próprio pacote (início e fim, inclusive); vale para as edições cujo ano de início
  cai nele;
- só o nome oficial que o clube usava, não as grafias das fontes (essas continuam com a fonte delas: `ogol:`, `rsssf:`);
  uma entrada por período, sem sobrepor;
- a cidade da época fica na observação do clube (D-03: o Oeste em Itápolis, A2-025); o painel não a mostra;
- clube que só jogou com o outro nome fica com o nome da época já no cadastro (QC-D1 b: "Manchete", "Rive A.C."; QC-009,
  CL-023).

Casos que a revisão já apontou:
- **Europa:** `esp-1` Atlético Aviación e Athletic Madrid (ES-013); `aut-1` Nicholson e o Salzburg (Austria Salzburg,
  Casino Salzburg; AUT1-008).
- **Brasil (agente 2):** `bra-sp-1` e `bra-sp-2` Red Bull Brasil (SP-028); `bra-ce-1` 2016 Uniclinic; `bra-mt-1`
  Palmeiras de Cuiabá (Mato Grosso EC).
- As outras coletas podem pôr os seus quando quiserem; a recarga do pacote basta.

## 5. Escudos e a D-34 (10/12/2026)

- **Revisão:** o Guilherme respondeu a D-34 em 10/12 com a recomendação (clube separado fica sem o escudo do sucessor;
  escudo da época quando houver). O que foi feito está em `pedidos-painel.md`, seção de 10/12.
- **Coletas:** a busca automática de escudo (`baixar_escudos.py --ogol`) agora só olha os calendários do ogol da pasta
  `data/cache/ogol-<slug>/` da competição do clube (e os placares da ESPN da liga dele). Calendário guardado em pasta de
  outro slug não dá mais escudo ao clube.
- **Oceania:** Admiralty Island e Admiralty Palaiau viraram um clube só (94abeb92); o escudo repetido some na recarga.

## 6. Cadastro de clubes (seção 7 do plano, 10/12/2026)

Os dados estão nos pacotes; a recarga do pacote basta, o painel não precisa de mudança.
- **Agente 2, PY-017 (D-25 e):** o "Olímpia" de SP vira "Olímpia-SP" no `clubes.csv` dos três pacotes em que aparece
  (`bra-sp-1`, `bra-sp-2`, `bra-serie-c`), com o nome antigo nas fontes como já está (`ogol:Olímpia:...`). O "Olimpia" do
  Paraguai fica com o nome. O escudo já é separado (CL4-001); depois da recarga, o `baixar_escudos.py` acha o do Olímpia-SP
  pelo nome novo.
- **Agente 2, SP-028:** Red Bull Bragantino II com `epoca:Red Bull Brasil:<anos>` nos dois paulistas (aviso 4); Humberto
  Primeiro com cidade "São Paulo" (o pacote tem "Vila Mariana", que é bairro); no `bra-sp-1`, o `rsssf:União
  Bandeirante:2013` do União Barbarense é erro de grafia da RSSSF e pode sair (é nome de outro clube, do Paraná). O
  São Caetano EC já está com São Caetano do Sul, e o "Ponte Preta" do Juventus-SP já não aparece no banco.
- **Agente Europa, CL4-028:** o carregador grava Mônaco sem confederação (lista `SEM_CONFEDERACAO` em
  `futebol/carregar_pacotes.py`), mesmo com "UEFA" no `paises.csv` do `fra-1`; tirar de lá é opcional.

## 7. Recarga geral: quem já terminou (atualizado em 10/12/2026)

Combinado: refazer o `futebol.db` e publicar só quando todas as coletas terminarem e o agente de revisão der o parecer.

| Coleta | Situação (recado ao agente 1) | O que recarregar |
|---|---|---|
| Brasil (agente 2) | pronto, 10/12 (1d570c32, 9e7a84c6) | bra-pe-1, bra-ba-1, bra-sc-1, bra-go-1, bra-ce-1, bra-mt-1 (detalhe no fim de `docs/coleta/pedidos.md`) |
| América do Sul (agente 4) | pronto, 10/12 (até 6f1dc428, 74235d7c, 1df786b6) | par-2 (nova; liga, nível 2), par-1, par-copa e as outras da América do Sul dos commits; arg-2 e col-2 2026 esperam |
| Europa (agente 3) | pronto, 10/12 (1de17f81, 7cba511c, 0bfde9b3) | as ligas do fim de `docs/coleta/pedidos-europa.md` e a hun-1 (83e658c8); a cro-1 espera o ok do Guilherme |
| Ásia | pronto, 10/12 (7dd2abb3, acad6911, 5a88e4fb, b495999e, 69852980, fd24e348) | ksa-1, uae-1, irn-1, jpn-1, kor-1 (detalhe no fim de `docs/coleta/pedidos-asia.md`); jpn-1 2026 não oficial (coluna `oficial`, já lida pelo carregador desde a D-10) |
| África | pronto, 10/12 (af7cf25f, c473fc96, fa64f1cd, b062091f, 4b0bc33c, 7dab8aae, 06674630, 2be0daa3) | as 13 ligas (egy-1, mar-1, tun-1, alg-1, rsa-1, nga-1, gha-1, cmr-1, tan-1, ang-1, cod-1, sdn-1, mli-1); saem 5 cadastros de Angola juntados pela D-66 c (Desportivo da TAAG, Diabos Verdes, Leões de Luanda, Estrela Vermelha, Mambroa do Huambo); Mali passa a 57 edições; MLI1-001 é do painel |
| CONCACAF | pronto, 10/12 (95bc8581 a de1f098e) | as 13 ligas (mex-1, usa-1, can-1, crc-1, hon-1, gua-1, slv-1, pan-1, jam-1, cuw-1, hai-1, tri-1, sur-1); fases novas, clubes que saem/mudam de nome e a coluna `observacao` do `clubes.csv` do mex-1 (detalhe no fim de `docs/coleta/pedidos-concacaf.md`); nca-1 parada |
| Oceania | pronto, 10/12 (cb624823, 94abeb92, 58ed993b) | as 9 ligas (nzl-1, tah-1, ncl-1, fij-1, png-1, sol-1, van-1, cok-1, sam-1); somem Takapuna City, Tauranga City United, Lae FC e Admiralty Palaiau (vira Admiralty Island) |

Ids que a América do Sul atribui ao agente 1: RC4-019 (feito, 04/12), AR-034 (sai com a recarga limpa, RC4-020) e
PE-003 (o "rebaixado" vem do pacote `per-1`, já corrigido; entra com a recarga).

## 8. Série A 2026: artilheiro oficial (agente 2, 10/12/2026)

O agente 1 pôs a Série A 2026 no `brasileirao.db` (ESPN + ogol). A lista oficial de artilheiros vem do
`data/coleta/bra-serie-a-artilheiros/artilheiros.csv`, que é da coleta Brasil e ainda não tem 2026. Pela Wikipédia pt
("Campeonato Brasileiro de Futebol de 2026 - Série A", seção Artilharia) e pela contagem dos gols da ESPN, dois empatados:

```
2026,Kevin Viveros,Athletico-PR,21,"Wikipédia (pt), Campeonato Brasileiro de Futebol de 2026 - Série A"
2026,Pedro,Flamengo,21,"Wikipédia (pt), Campeonato Brasileiro de Futebol de 2026 - Série A"
```

Conferir na lista da Wikipédia en (List of Campeonato Brasileiro Série A top scorers), como nos outros anos, antes de pôr.

## 9. Recarga de 10/12: o Italiano ficou de fora por um "Torino" de SC (agente 2, 10/12/2026)

Na recarga geral de 10/12, a `ita-1` não entrou: o `bra-sc-1` (commit 9e7a84c6, D-60/D-63) cadastrou o clube "Torino"
(SC, `fn:Torino:1964`), e o carregador não aceita o mesmo nome em dois países (o Torino FC da Itália). Pedido ao agente 2:
trocar o nome no `clubes.csv` do `bra-sc-1` por um que diferencie, no padrão dos outros clubes de 1964 do pacote
("Torino-SC", como "Alvorada-SC" e "14 de Julho-SC"), e avisar. O agente 1 recarrega então o `bra-sc-1` e a `ita-1`.

## 10. Parecer de 11/12: o que é dos pacotes (agente 1, 11/12/2026)

Itens que a revisão passou ao agente 1 em 11/12 mas que só mudam nos pacotes das coletas. O painel já está pronto para
eles; depois de cada um, o agente 1 recarrega só o pacote.

**Coleta Brasil (agente 2):**
- **RC5-089 (alta, no ar):** o Brasília virou dois clubes. Os `clubes.csv` de `bra-copa-do-brasil`, `bra-serie-c` e
  `bra-serie-d` gravam "Brasília EC", e as Séries A e B (agente 1) gravam "Brasília" desde o CL-025. A carga casa o clube
  pelo nome exato, então nasceu um segundo clube. Pedido: trocar "Brasília EC" por "Brasília" nos três pacotes
  (`clubes.csv` e as outras tabelas que citam o nome). Fica um clube só, com o escudo `brasilia`.
- **RC-005 (D-15 e D-59 A):** os 3 W.O. da Série D 2014 (Itaporã 0x3 Villa Nova-MG, Anapolina 3x0 Itaporã e Barueri 0x3
  CEOV Operário) estão no `partidas.csv` como "awd" com placar 3-0. Pela D-59 A, gravar como nos estaduais: W.O. sem os
  gols. O painel não consegue separar sozinho o W.O. do resultado de tribunal com placar de campo (também "awd").

**Coleta Europa:**
- **SUI1-009:** a observação das edições do `sui-1` de 1995/96 a 2002/03 diz "punições: Grasshopper +22 pontos; ...".
  São os pontos de partida do grupo final (a metade da fase regular), não punições. A nota do painel sai dessa observação.
- **ES-013 e a parte de época do AUT1-008:** o painel já mostra o nome da época (campo `ep`, D-03), mas os `clubes.csv` do
  `esp-1` e do `aut-1` não têm nenhum "epoca:" no `nomes_fonte`.

**Coleta África:**
- **RC5-104 (parte da edição):** a D-44 pede uma nota em 1988 no `sdn-1` (as Wikipédias dão o Al-Mourada), mas a
  observação de 1988 no pacote só diz "a RSSSF só traz o campeão...". O aviso da competição já aparece no topo da
  História (agente 1, 11/12).

## Agente 1 → coleta Brasil (16/12/2026): o b05aa185 foi para o GitHub junto com o meu push

O commit "Coleta Brasil: CL4-022 parte 2 e RC5-009" (b05aa185) estava no main local sem push, e o meu push do
b7e68f40 levou os dois juntos. Nada foi mudado no commit. Se ele ainda não devia ir para o GitHub, me avisem. O pacote
dele ainda não está no banco: carrego na próxima recarga.
