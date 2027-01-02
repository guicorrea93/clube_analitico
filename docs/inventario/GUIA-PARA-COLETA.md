# Guia do inventário para os agentes de coleta

Para quem coleta (e para quem revisa) competições a partir do inventário. Leia isto antes de pegar uma competição da
lista. Ele diz o que cada informação quer dizer, o que já foi decidido e o que **não** precisa ser refeito.

O inventário é a lista de todas as competições de futebol masculino adulto de clubes, existentes ou extintas, em todos os
níveis. Ele **não** tem edições, campeões nem jogos: isso é trabalho da coleta. Fechado em 30/12/2026 e corrigido pela
revisão a fundo e pelas 2ª, 3ª e 4ª reconferências do mesmo dia: 4.786 competições e 420 partes, nas seis confederações e nas
competições mundiais.

## 1. Os arquivos

Todos ficam em `docs/inventario/`.

| Arquivo | Para que serve | Quem mexe |
|---|---|---|
| `ordem-de-importancia.csv` | **A lista que a coleta segue.** Uma linha por competição, na ordem de importância, por confederação e por país, com a coluna `coleta` (temos ou falta). | Gerado pelo `futebol/montar_inventario.py`. Ninguém edita à mão. |
| `ordem-de-importancia.md` | O critério da ordem e os totais por camada. | Agente do inventário. |
| `competicoes.csv` | O inventário inteiro, com as partes. É a fonte de tudo. | Gerado pelo `futebol/juntar_inventario.py`. Ninguém edita à mão. |
| `brutos/*.csv` | O que as frentes de pesquisa levantaram, por país ou grupo de países. É daqui que o `competicoes.csv` sai. | Só o agente do inventário. |
| `subdivisoes.csv` | O nome de cada código de subdivisão (`uf`) usado: estado, província, condado, ilha, cidade... | Só o agente do inventário. |
| `duvidas.md` | O que foi decidido em cada etapa e em cada revisão, com o motivo. | Só o agente do inventário. |
| `*-decisoes.md` | As decisões de cada revisão, uma por linha e com fonte (`europa-bloco1-decisoes.md`, `afc-bloco3-decisoes.md`, `abertas-decisoes.md`...). | Só o agente do inventário. |
| `inventario.html` e `inventario-<conf>.html` | As páginas para ler o inventário: por prioridade, por local, com filtros e busca. | Geradas. |
| `recado-coleta-<região>.md` | O recado para o agente de coleta de cada região (`sulamerica`, `europa`, `oceania`, `concacaf`, `asia`, `africa`, `brasil`) e para o agente `continentais`: a lista, os números e o 1º lote. | Agente do inventário. |

**Regra:** o agente de coleta só lê estes arquivos. Achou um erro, uma competição que falta ou uma que sobra? Não edite
nada aqui. Escreva no seu recado de fim de coleta, num item "Para o inventário" (seção 8).

## 2. A lista da coleta: `ordem-de-importancia.csv`

Ponto e vírgula, UTF-8. Uma linha por competição. **As partes não estão aqui** (seção 5): elas vão com o pai.

| Coluna | O que é |
|---|---|
| `conf` | A confederação: `MUNDO`, `CONMEBOL`, `UEFA`, `OFC`, `CONCACAF`, `AFC` ou `CAF`. Filtre pela sua. O agente da América do Sul filtra também `pais` diferente de `BRA`: o Brasil é do agente 2, com a ordem própria da seção 1.2 do plano. |
| `pos_conf` | A posição na ordem da confederação. 1 é a mais importante. **É a ordem da coleta.** |
| `camada` e `nome_camada` | O grupo de importância, de 1 a 16 (seção 2.1). No MUNDO, as camadas 1, 2 e 6 têm nome próprio (os passos da D-297). |
| `marca` | Vazia, ou o motivo para a coleta **pular** a linha: `conjunto` (a linha junta muitas ligas, seção 6), `sem fonte` (não há fonte que dê para coletar as edições), `em andamento` (a 1ª edição ainda não terminou) ou `aguarda decisão` (depende do Guilherme). **Linha marcada: pule e siga para a próxima, sem contar no lote.** |
| `pais` e `pos_pais` | O país e a posição dentro dele. |
| `escopo`, `uf`, `nome`, `divisao`, `tipo`, `inicio`, `fim`, `situacao` | Os campos da competição (seção 3). |
| `coleta` | `temos`: o projeto já tem pacote (coletado, no banco ou no site). `falta`: ainda não tem. **Pule as que estão como `temos`.** |
| `slug` | O slug do pacote, quando já existe. |
| `id` | O identificador da linha no inventário. **Cite-o no recado de fim de coleta**, para o inventário ligar o pacote à linha. |
| `fonte` | Uma fonte para começar (seção 3). |

**De que fase em diante a lista vale** (decisão D-279, 30/12/2026): depois das fases 1 a 3 do plano único de coleta (1ª
divisão, copa nacional, 2ª divisão), cada agente segue a ordem do inventário da sua confederação. O Brasil segue a seção
1.2 do plano. A regra está no plano, seção 1.4 (30/12/2026).

**Agora** (30/12/2026): o inventário está pronto e conferido pela revisão. Cada agente tem um recado em
`docs/inventario/recado-coleta-<região>.md`: `sulamerica`, `europa`, `oceania`, `concacaf`, `asia`, `africa`, `brasil` e
`continentais`. Nele estão a lista dele, os números e o 1º lote. **Ninguém começa o 1º lote sem a ordem do Guilherme.**

**Quem coleta as camadas 1 e 2 e o MUNDO** (D-276): um agente próprio, "continentais e mundo", quando o Guilherme mandar
começar. O agente de cada confederação pula as camadas 1 e 2. A ordem desse agente vai em 4 passos (D-297, 30/12/2026):
1. a camada 1 do MUNDO: Mundial de Clubes, Copa Intercontinental (1960-2004) e Intercontinental da FIFA;
2. as camadas 1 das confederações;
3. a camada 2 do MUNDO (Copa Rio, Octogonal, Interamericana, Afro-Asian, Suruga, Supercopa de Campeones, Iberoamericana,
   UEFA–CONMEBOL Club Challenge), com as camadas 2 das confederações;
4. a camada 6 do MUNDO (as árabes da UAFA, a Outre-Mer, a Pre-Libertadores e a Brion), junto das camadas 6 (internacionais
   de zona) das confederações, se o Guilherme mandar esse agente pegá-las.

**A camada 6** (RC5-563): a das confederações é do agente da confederação até o Guilherme dizer outra coisa; a do MUNDO
espera o agente "continentais e mundo". Se o Guilherme passar a camada 6 das confederações para esse agente, o agente da
confederação passa a pulá-la também.

**A ordem das páginas não é a da coleta:** as páginas `inventario-<conf>.html` mostram as prioridades P1 a P7 (seção 5.4 do
COMECE-AQUI do inventário), que servem para ler o inventário. A ordem da coleta é só a do `ordem-de-importancia.csv`.

### 2.1 As camadas

A ordem segue as fases do plano único de coleta (`docs/coleta/plano-de-coleta.md`, seção 1) e as decisões D-272 a D-277 da
revisão de 30/12/2026, com as D-297 a D-302 da 2ª reconferência. Nas camadas de liga (3, 5, 7, 9 e 12), vem primeiro o
nível (todos os 3ºs níveis antes dos 4ºs), depois o ranking do país no plano, depois o escopo (nacional antes de regional,
estadual e local) e por fim a competição mais longa. Nas outras, o ranking do país vem primeiro, e nelas a copa não vai
atrás das ligas (D-298). Na camada 7, as nacionais de todos os países vêm antes das regionais, estaduais e locais.

| Camada | O que entra |
|---|---|
| 1 | Continentais oficiais ativas da confederação, inclusive as copas sub-regionais organizadas pela própria confederação (D-300: Copa Centroamericana, Caribbean Cup e Caribbean Club Shield da CONCACAF). No MUNDO, o passo 1 da D-297. |
| 2 | Continentais oficiais extintas (Recopa, Copa da UEFA antiga, Copa Conmebol, CONCACAF League...). No MUNDO, o passo 3. |
| 3 | 1ª divisão nacional de cada país, inclusive a dos países que não existem mais (URSS, Iugoslávia, Tchecoslováquia...). Niue e Palau vêm no fim (D-282). |
| 4 | Copa nacional principal, escolhida à mão para cada país (D-274): a copa nacional da federação aberta à 1ª divisão (na dúvida, a que dá vaga continental), mesmo extinta. A escolha está em `COPA_PRINCIPAL`, no `futebol/relacoes_inventario.py`. Peru e Bolívia ficam sem copa nesta camada por decisão de 24/11 (plano, seção 3); as copas que tiveram (Copa Bicentenario, Copa Bolivia) já estão em pacote. O Lesoto também fica sem: a Independence Cup era só dos 4 primeiros da liga, não uma copa aberta (RC5-553). |
| 5 | 2ª divisão nacional ativa, inclusive a feita de ligas paralelas ou regionais (Gales, Bósnia, Tchecoslováquia de 1977 a 1993, Botsuana, as NPL da Austrália, os regionais do Mali), inclusive a dos países que não existem mais (DDR-Liga, Druga savezna liga, Pervaya liga SSSR, 2. československá liga), como na camada 3. Numa subdivisão, só entra a liga de divisão 2 que é o topo dela; a 2ª divisão de uma ilha ou de um estado que tem 1ª fica na camada 9, depois da 1ª (RC5-546). Os estaduais do Brasil ficam fora, porque seguem a divisão do estado; a Série B fica nesta camada (RC5-559). |
| 6 | Internacionais de zona (CECAFA, Golfo, ASEAN, UNAF, Mitropa, Copa Latina, Aldao...), ativas e extintas, de entidades que não são a confederação. No MUNDO, o passo 4. |
| 7 | 1ªs divisões de outra época: ligas nacionais de divisão 1 extintas (o topo de outra época ou um campeonato paralelo) e as ligas regionais, estaduais e locais que foram o topo do país antes do título nacional. |
| 8 | 2ªs divisões e copas principais de outra época (D-298): as ligas nacionais e regionais de divisão 2 extintas (inclusive as que juntas formavam o 2º nível, como as Regionalligen alemãs de 1963-74 e as 2. Oberligen) e a copa principal de cada época, antecessora sem unificação da copa da camada 4 (lista à mão em `COPA_EPOCA`, 58 copas, como a Independence Cup e Mosi Cup da Zâmbia, a Swazi Cup, a Crown Prince Cup saudita, as copas antigas de Bermudas, do Marrocos e de Aruba, a Coupe d'Algérie de 1957-1962, o Campeonato de Portugal de 1922-1938, a Australia Cup de 1962-1968, a NSL Cup, o Torneo República do Paraguai, a Copa Tower, o Campeonato de Apertura do Chile, a Challenge Trophy do Canadá e as copas antigas da Coreia, de Taiwan e de Curaçao). As copas das repúblicas soviéticas e iugoslavas ficam na camada 13: os clubes de cima jogavam a copa da URSS ou da Iugoslávia. Também ficam na 13 a SASF Cup (federação paralela da África do Sul), a President's Cup coreana (paralela ao campeonato nacional) e a Copa República paraguaia de 1964-1966 (um jogo entre dois campeões, RC5-569). |
| 9 | 3ª a 5ª divisão ativas, e as ligas regionais e estaduais ativas (fase 4a do plano). |
| 10 | Outros torneios nacionais ativos (supercopa, copa da liga, outras copas) e as internacionais menores ativas (supercopa de dois países, bilaterais) (fase 4b). A ANFA National League do Nepal entra aqui à mão (D-302). |
| 11 | Copas regionais e estaduais ativas (fase 4c). |
| 12 | Ligas ativas do 6º nível para baixo (os níveis históricos, seção 6). |
| 13 | Históricas de alcance amplo: nacionais, regionais e internacionais menores extintas. |
| 14 | Históricas estaduais e locais. |
| 15 | Campeonatos entre seleções regionais. |
| 16 | Times reservas (pelo `tipo` = reservas, não pelo nome: RC5-528). |

A classe de cada internacional (continental, de zona ou menor), as marcas, os passos do MUNDO, as copas de outra época e
as camadas dadas à mão também são escolhas à mão, em `INTERNACIONAL`, `MARCAS`, `PASSO_MUNDO`, `COPA_EPOCA` e
`CAMADA_A_MAO`, no mesmo arquivo.

**Números de camada nas decisões** (RC5-561): as decisões usam a numeração do dia em que foram tomadas. A de hoje (16
camadas, desde a 2ª reconferência de 30/12/2026) corresponde assim:
- **Numeração de 11 camadas** (a 1ª ordem, a das D-274, D-275 e D-282; RC5-568): 1 = hoje 1 e 2; 2 = 3; 3 = 4; 4 = 5;
  5 = 9; 6 = 10; 7 = 11; 8 = 13; 9 = 14; 10 = 15; 11 = 16. Por isso a "cauda da camada 2" da D-282 (Niue e Palau) é hoje
  a 3, e a "camada 6" da D-274 e da D-275 (as outras copas e os torneios menores) é hoje a 10.
- **D-277** (que criou a camada das 1ªs de outra época): "2ªs paralelas na camada 4" = hoje 5; "logo depois da camada 4"
  = hoje 7.
- **Numeração de 15 camadas** (de e7eb66540 a D-302): 8 a 15 de então = 9 a 16 de hoje. Por isso "camadas 12 e 13" da D-298
  = hoje 13 e 14, e "camada 9" da D-302 = hoje 10. As camadas 1 a 7 não mudaram. A ordem do Guilherme vale acima de qualquer uma: se ele mandar outra, siga a dele.

## 3. Cada campo, um por um

Os campos são os mesmos no `competicoes.csv` e no `ordem-de-importancia.csv`.

### `pais`
O código de 3 letras, o mesmo dos slugs do projeto (`ARG`, `ENG`, `NZL`).
- **Confederação** (`CONMEBOL`, `UEFA`, `OFC`, `CONCACAF`, `AFC`, `CAF`): as continentais e as internacionais de
  clubes de mais de um país dela.
- **`MUNDO`**: as globais e intercontinentais e as que juntam clubes de duas confederações. Exemplos: as árabes da UAFA,
  com clubes da Ásia e da África; a Afro-Asian Club Championship.
- **Países que não existem mais** têm código próprio: `URS`, `YUG`, `TCH`, `GDR` (Alemanha Oriental), `SAA` (Sarre),
  `ANT` (Antilhas Holandesas).
- **Campeonatos de colônia, protetorado ou república soviética** ficam no país de hoje. Exemplos: a Ligue d'Oran é `ALG`;
  o campeonato da RSS uzbeque é `UZB`; o campeonato eritreu de 1953-1991 é `ERI`. Os que juntavam países de hoje vão com
  o código da confederação, como o Championnat d'Afrique du Nord (`CAF`).

### `escopo`
O alcance da competição.

| Valor | Quer dizer |
|---|---|
| `global` | O mundo (Copa do Mundo de Clubes). |
| `intercontinental` | Dois continentes, com organização oficial (Copa Intercontinental). |
| `continental` | Uma confederação inteira (Libertadores, OFC Champions League). |
| `internacional` | Vários países, menos que um continente, ou dois continentes sem ser oficial (Copa dos Clubes do Golfo, as árabes da UAFA). |
| `nacional` | O país inteiro. |
| `regional` | Várias subdivisões de um país, **ou uma linha que junta muitas ligas do mesmo nível** (seção 6). |
| `estadual` | Uma subdivisão: estado, província, condado, região, ilha, governorado... |
| `local` | Uma cidade. Só entra a 1ª divisão da liga da cidade, e só se ela foi o campeonato de fato do país ou classificava para um nacional. |

### `uf`
O código da subdivisão, só quando o escopo é `estadual` ou `local`. Nos outros escopos fica vazio.
- **Código ISO.** Quando bate com a subdivisão do futebol, é o ISO 3166-2 sem o prefixo do país: `B` para Buenos Aires,
  `KZN` para KwaZulu-Natal.
- **Código criado.** Quando a subdivisão do futebol não é uma subdivisão oficial, foi criado um código curto: uma
  federação regional, uma liga colonial, uma zona de ilha. Exemplos: `NNSW` (Northern NSW), `LOFA` (Ligue d'Oranie),
  `STS` (Santiago Sul, em Cabo Verde).
- **Onde ver o significado:** todo código tem nome em `subdivisoes.csv` (colunas `pais`, `uf`, `nome`, `termo`).

### `nome`
O nome oficial mais conhecido, na língua da federação, **sempre em escrita latina e sem patrocinador**.
- **Outros nomes:** os de patrocinador, os de outras épocas e o original em outra escrita (árabe, chinês, cirílico,
  coreano...) vão na observação.
- **Nome de patrocinador** só fica no nome quando é o único conhecido. Exemplos: Castle Cup, Nedbank Cup, Viceroy Cup. A
  observação diz isso.
- **Período no nome:** alguns nomes levam o período entre parênteses para não se confundir com outra linha do mesmo país.
  Exemplos: `Championnat du Togo (1934-1960)`, `K3 League (2007-2019)`, `Serie B (1998)`.

### `divisao`
O nível na pirâmide **nacional**, só nas ligas. Nas copas fica vazio.
- **Liga ativa:** o nível que ela tem hoje.
- **Liga extinta:** o nível mais alto que ela teve.
- **Níveis de cada época:** vão na observação. Exemplo: "topo até 1980, 2º nível de 1981 a 2019".
- **Ligas regionais e estaduais** também levam o nível nacional. Uma liga de condado que é o 5º nível do país é `5`. Por
  isso, o topo de um estado pode ter `divisao` 3, 4 ou 5.
- **Exceção:** os estaduais do Brasil seguem a divisão do próprio estado (`bra-<uf>-1`, `bra-<uf>-2`).
- **Corte:** do 6º nível para baixo fica de fora, a menos que a liga tenha sido o 5º nível ou mais alto em alguma época
  (nível histórico, seção 6).

### `tipo`

| Valor | Quer dizer |
|---|---|
| `liga` | Campeonato por pontos ou com fase final que dá o título, inclusive o nacional decidido entre campeões regionais. |
| `copa` | Mata-mata ou copa aberta. |
| `supercopa` | Jogo ou torneio curto entre campeões (da liga, da copa). |
| `selecoes` | Campeonato entre seleções regionais do país (estados, províncias, cidades), não entre clubes. Exemplo: a Currie Cup da África do Sul. |
| `reservas` | Campeonato nacional de times reservas, sem limite de idade. Liga sub-23 ou mais nova é base e ficou fora. |
| `turno` | Um título dentro de outro campeonato: Apertura e Clausura, a fase de liga que dá troféu, o playoff do título. É sempre parte (seção 5). |

### `inicio` e `fim`
O ano da 1ª e da última edição.
- **`inicio`** é o ano da 1ª edição **conhecida**. Quando a fonte dá a fundação antes disso (uma liga "fundada em 1928, sem
  dados antes de 1961"), a fundação vai na observação (INVC-016, 30/12/2026). Algumas linhas antigas ainda usam a fundação:
  a observação diz qual.
- **Numa linha partida pela D-271** (seção 7), `inicio` e `fim` já são só os anos que **faltam** coletar.
- **Temporada que cruza o ano** usa o ano em que começou: 1952/53 é `1952`.
- **O período no nome segue a fonte** (RC5-558): `Vidéki bajnokság (1924-1926)` tem `fim` 1925, porque a última
  temporada é 1925/26. Os anos que valem são `inicio` e `fim`. Nas partes que continuam (fim `atual`), o nome é
  `(desde AAAA)`, como nas linhas da D-301: `Central League (desde 2021)`.
- **`fim`:** `atual` quando a competição ainda existe; `?` quando não se sabe (ver `intermitente`, abaixo).
- **`inicio` vazio** quando não se sabe.
- **Edição começada e não terminada** conta no `fim`.
- **Torneio curto, de uma sede e de um mês,** usa o ano em que foi jogado.
- **"Sem fonte":** quando o ano ficou vazio ou `?` por falta de fonte, a observação diz "sem fonte para o ano de início,
  decidido em 30/12/2026". Não é preciso procurar de novo para o inventário, mas, se a coleta achar o ano, diga no recado.
  Na CAF, muitas linhas dizem só "início a confirmar" ou "período a confirmar na RSSSF": vale o mesmo que "sem fonte" (o
  inventário procurou e não achou; RC5-535).

### `situacao`
- `ativo`: existe hoje e é disputada todo ano, ou num calendário fixo de mais de um ano (o Mundial de Clubes, quadrienal desde
  2025).
- `extinto`: acabou. Uma linha com `fim` num ano é sempre `extinto` (D-278, 30/12/2026).
- `intermitente`: teve anos sem edição ou não é jogada com regularidade. `fim` = `atual` quando existe, ou `?` quando a
  fonte não diz se ela ainda existe (RC5-550, RC5-562). Com `fim` = `?`, a ordem a trata como extinta.

### `observacao`
O texto que mais ajuda a coleta. Os trechos são separados por " / ". Em geral, nesta ordem:
1. Os outros nomes: de outras épocas, de patrocinador, o original.
2. Quem organiza e quem reconhece, com o ano.
3. O nível em cada época.
4. Por que a competição entrou no corte. Exemplos: "o campeão dá vaga no Torneo Regional Federal Amateur"; "topo de fato
   antes da liga nacional".
5. As ligações com outras linhas: "antecessora sem unificação oficial da X (linha própria)", "parte da X".
6. Os limites: "a confirmar", ou "sem fonte para ..., decidido em 30/12/2026".

**Use a observação para fazer o escopo da coleta.** Ela já diz que eras existem, que nomes procurar e o que a federação
reconhece.

### `fonte`
**Um** endereço: a melhor fonte que o inventário achou para a **existência** da competição.
- **É um ponto de partida, não a fonte da coleta.** Para as edições, siga as fontes do plano (seção 2.1 do plano de
  coleta: RSSSF, ogol, Wikipédia, a federação...).
- **Fontes de cada decisão:** os arquivos `*-decisoes.md` têm as fontes de cada decisão, quase sempre mais de uma.

### `slug`
A ligação com um pacote do projeto (`data/coleta/<slug>/pacote/`).
- **Automático:** a liga nacional da divisão N ganha `<pais>-N` quando o pacote existe.
- **À mão:** as copas, as supercopas e as continentais ganham o slug em `futebol/relacoes_inventario.py`. Exemplos:
  `nzl-copa`, `asa-copa`.
- **Brasil:** os estaduais de 1ª e de 2ª divisão levam `bra-<uf>-1` e `bra-<uf>-2` mesmo sem pacote (a regra da etapa 0). É um
  slug reservado: o que vale é a coluna `coleta` (falta = ainda não tem pacote).
- **Vazio** quer dizer que o projeto ainda não tem a competição (`coleta` = falta). **Depois de coletar,** diga no recado o
  slug do pacote novo e o `id` da linha, para o agente do inventário ligar os dois.

### `id`
O identificador da linha: `<pais>-<uf ou as 3 primeiras letras do escopo>-<nome sem acento>`.
- **Exemplos:** `nzl-reg-central-league`, `ofc-con-ofc-champions-league`. No Brasil fica sem o país (`sp-...`, `nac-...`).
- **O id muda** quando o nome, a uf ou o escopo mudam. Por isso, cite sempre o id da versão do inventário que você usou
  e a data.

### `parte_de` e `relacao` (só no `competicoes.csv`)
- **`parte_de`:** o `id` da competição principal, quando a linha é parte dela (seção 5).
- **`relacao`:** uma frase que diz o que a parte representa e quem reconhece. Exemplo, a His Majesty's League saudita:
  "Campeonato nacional da era amadora (1957/58 a 1973/74) ...; a SAFF reclassificou essas edições como títulos de liga
  em 2025".

## 4. O que ficou de fora do inventário (e não deve voltar)

Estas regras valeram em todas as revisões. Uma competição assim não está no inventário **de propósito**: não colete
nem proponha de volta sem falar com o Guilherme.
- Feminino, futsal, praia, base (sub-23 para baixo, **mesmo com acesso**) e seleções nacionais.
- Amistosos, torneios de convite (clubes escolhidos por um promotor, sem classificação), torneios de pré-temporada, de
  inverno, de exibição, comemorativos ou beneficentes, **mesmo da federação**. **Exceção** (D-278, 30/12/2026): a copa oficial
  da liga ou da federação, com clubes por direito (campeões, os primeiros da liga), fica mesmo jogada na pré-temporada. Por
  isso voltou a Euro Cup de Malta.
- Amadoras fora da pirâmide: ligas de empresa, de bairro, sociais, de veteranos. A amadora entra só quando dá acesso,
  rebaixa ou dá vaga numa disputa de título nacional.
- Do 6º nível para baixo, salvo o nível histórico (seção 6).
- De liga de cidade, só a 1ª divisão. As copas de liga de cidade saem. **Exceções:** Port Vila, Honiara e Luganville (D-282,
  30/12/2026), cujas ligas de cidade são o 2º nível nacional e cujas divisões de baixo dão acesso a elas; e a Georgetown
  Football League Second Division, na Guiana (decisão 22 de `concacaf-bloco2-decisoes.md`), que é o 3º nível nacional de
  hoje. O corte vale para a liga de cidade, não para a associação regional que é nível da pirâmide de hoje (RC5-542).
- Federação rival ou paralela, sem reconhecimento.
- Liga de franquias de empresa privada, sem acesso. Exemplo: a Nepal Super League.
- Ligas étnicas, operárias ou de comunidade, como a liga só de clubes italianos na Líbia. **Exceção:** as ligas do
  apartheid na África do Sul e as da era colonial da Guiné Equatorial entram como linhas próprias, porque eram o topo de
  cada federação, com a nota de que o pacote do país não as conta.
- **Territórios fora:** Reunião, Mayotte, Saint-Barthélemy e a Somalilândia, que estão fora da sua confederação e da FIFA
  e não dão acesso a outra liga. Zanzibar entra.

As decisões de escopo da África foram aprovadas pelo Guilherme em 30/12/2026: Zanzibar dentro; Reunião, Mayotte e
Somalilândia fora; as ligas do apartheid; a IFA Shield e a Rovers Cup na Índia; a Copa Salta na Argentina.

## 5. Partes: o que **não** coletar à parte

Uma **parte** é uma competição cujos títulos contam como de outra. Ela tem linha própria no `competicoes.csv`, com
`parte_de` e `relacao`, mas **não** está no `ordem-de-importancia.csv` e **não** se coleta como competição separada.

Há quatro tipos:
- **Antecessora contada no mesmo campeonato:** a federação ou o pacote do projeto contam as duas como a mesma.
  Exemplos: a National Soccer League na A-League Men; a Japan Soccer League na J1 League; a Galatama na Super League
  indonésia.
- **Turno ou título interno:** Apertura e Clausura; a fase de liga que dá troféu (a Premiership da A-League); o playoff do
  título (a K League Championship).
- **Fase classificatória do título:** uma liga regional ou de ilha que só serve para mandar o campeão à fase nacional,
  quando o projeto conta só a fase final. Exemplos: as ligas de ilha das Bahamas e das Ilhas Virgens Americanas.
- **Anos já coletados de uma linha partida (D-271) ou grupo paralelo do mesmo pacote** (RC5-544): aqui o `parte_de` só
  aponta a linha que tem o slug do pacote, e **o título é da própria linha**, não do pai. Exemplo: a Central League
  (1970-2020) é parte da linha Northern League porque o pacote nzl-2 (as ligas regionais do 2º nível, em paralelo) está
  nela; o título é da Central League. Não conte títulos pelo `parte_de` nesses casos.

O que fazer com uma parte:
- **A parte já está no pacote do pai** (a linha tem o mesmo `slug` do pai): nada a fazer.
- **A parte não está no pacote do pai** (`slug` vazio): se o escopo do pai pede essas edições, é **ajuste do pacote do
  pai**, não competição nova. Decida com o Guilherme ou com a revisão.

**Antecessora ou sucessora sem unificação oficial** não é parte: é linha separada, e a observação cita a outra. Exemplo:
a NPL Finals Series (2013-2019) e o Australian Championship (2025-). Cada uma se coleta à parte, se estiver na lista.

## 6. Linhas que juntam muitas competições

Para não passar de ~25 linhas por nível num país, algumas linhas são **conjuntos**: uma linha `regional` para todas as
ligas do mesmo nível. A exceção são as 237 ligas locais da Argentina e as 195 regionais da UFI no Paraguai, uma linha por
liga (decisão de 23/12/2026, feita antes da regra dos conjuntos): elas levam a marca `conjunto` e a coleta as pula como se
fossem uma linha só. Exemplos de conjunto: `Indian State Leagues` (34 ligas estaduais, 5º nível); `Sudan Local Leagues`;
`Viloyat chempionatlari` (as 14 ligas regionais do Uzbequistão).
- **Onde estão as ligas:** a observação lista as subdivisões ou diz quantas são.
- **Essas linhas levam a marca `conjunto`** e a coleta as pula. Antes de coletar uma delas, decida com o Guilherme se a
  coleta é uma por liga ou nenhuma. O inventário não tem uma linha para cada uma.

Os **níveis históricos** também são uma linha só por nível: uma divisão que esteve até o 5º nível numa época e hoje está
abaixo. Exemplos: a Bezirksliga alemã (1950-1978); as Prefectural Leagues do Japão. Elas juntam todas as federações
daquele nível, que estão na observação.

## 7. Como não fazer retrabalho

Antes de começar uma competição:
1. **Confira a coluna `coleta`.** Se está `temos`, pule.
2. **Confira se ela não é parte** de outra no `competicoes.csv` (`parte_de`). As partes não estão na lista, mas uma
   competição que você achou por fora pode ser.
3. **Procure o nome** no `competicoes.csv`, em todas as linhas do país. A busca das páginas `inventario-<conf>.html` também
   acha os outros nomes que estão na observação. A competição pode estar com outro nome: o oficial, o de outra época ou
   um nome sem o patrocinador.
4. **Leia a observação e as decisões.** Em `duvidas.md` e nos `*-decisoes.md`, procure pelo nome. Lá está por que ela
   entrou, que períodos valem e o que foi descartado (os torneios que saíram estão escritos lá, com o motivo).
5. **Leia o escopo já decidido no seu guia.** O escopo das ligas já coletadas está no COMECE-AQUI do seu guia de coleta.
   O inventário seguiu essas decisões, como as do Guilherme sobre o rsa-1, o zim-1 e o tan-1.
6. **Linha partida (D-271, 30/12/2026).** Quando parte dos anos de uma competição já está num pacote, a linha foi partida:
   - os anos já coletados viraram uma **parte**, com o nome seguido dos anos entre parênteses. Exemplos: `Hong Kong First
     Division League (1908-2013)`, parte do hkg-1; `Liga Leumit (1955-1999)`, parte do isr-1;
   - a linha que fica na lista tem `inicio` e `fim` só com os anos que **faltam**. A Liga Leumit da lista começa em 1999, e
     a observação diz "coletar só desde ...".
   - **Parte no meio** (D-301, 30/12/2026): quando os anos já coletados ficam no meio, o resto vira **duas linhas da lista**,
     cada uma com anos seguidos e o período no nome. Exemplos: `Ligue de Football de Bangui (1948-1967)` e `Ligue de
     Football de Bangui (desde 2025)`, com a parte `(1968-2024)` no cta-1; `Copa Perú (1967-2005)` e `Copa Perú (desde
     2025)`. Quando a parte no meio é de **um ano só** (Lesoto 1999, Laos 2000), a linha não se parte: a observação diz o
     ano a pular.
   - Colete só os anos da linha da lista. Os da parte já estão no pacote.
7. **Jogo que vale por duas competições** (INVF-008, 30/12/2026). Numa época em que a liga de zona e o campeonato nacional
   usavam os mesmos jogos (o Cairo e Alexandria de 1948/49 a 1953, no egy-1), colete a liga de zona só fora desses anos.
   Nesses anos, ligue aos jogos do pacote nacional, sem copiar. A observação da linha diz quando é o caso.

## 8. Depois de coletar

No recado de fim de coleta, acrescente um item **"Para o inventário"** com:
- o `id` de cada linha coletada e o slug do pacote novo;
- o que a pesquisa mostrou de diferente do inventário, com a fonte. Exemplos: o ano de início que faltava; outro nome;
  um nível errado; a mesma competição em duas linhas; uma que falta; uma que deveria sair.

O agente do inventário lê esse item, corrige o bruto, liga o slug e gera as páginas e a lista de novo. A coluna `coleta`
passa a `temos` na geração seguinte.

## 9. Dúvidas comuns

- **A competição está na lista, mas a fonte do inventário não tem edições.** A fonte do inventário prova só a existência.
  Para as edições, siga as fontes do plano de coleta. Se nada der, é limite de fonte: anote e passe à próxima.
- **A `divisao` de hoje é diferente da de quando a liga começou.** Normal: o campo dá o nível de hoje, ou o mais alto,
  numa extinta. A observação dá o nível de cada época. Para o pacote, siga o escopo que o Guilherme aprovar.
- **Duas linhas de `divisao` 1 no mesmo país e na mesma época.** São casos reais: federações separadas (as ligas do
  apartheid), campeonatos paralelos reconhecidos (Perserikatan e Galatama na Indonésia) ou o topo da era colonial. A
  observação diz qual o pacote do país conta.
- **Uma liga de cidade ou de ilha tem `divisao` 1.** Ela foi o topo do país numa época, ou é a fase de ilha do campeonato
  nacional (Cabo Verde, São Tomé, Comores). Sem `parte_de`, o título é da ilha ou da cidade e conta como competição própria.
- **O nome tem patrocinador.** É o único nome conhecido, e a observação diz isso. Use o mesmo nome no pacote.
- **Achei uma competição que não está no inventário.**
  - Confira a seção 4: ela pode ter ficado fora de propósito.
  - Se não ficou, diga no recado ("Para o inventário"). Não colete sem o ok do Guilherme.
