# Guia do inventário para os agentes de coleta

Para quem coleta (e para quem revisa) competições a partir do inventário. Leia isto antes de pegar uma competição da
lista. Ele diz o que cada informação quer dizer, o que já foi decidido e o que **não** precisa ser refeito.

O inventário é a lista de todas as competições de futebol masculino adulto de clubes, existentes ou extintas, em todos os
níveis. Ele **não** tem edições, campeões nem jogos: isso é trabalho da coleta. Fechado em 30/12/2026, com 4.779
competições e 357 partes, nas seis confederações e nas competições mundiais.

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
| `recado-coleta-<região>.md` | O recado para o agente de coleta de cada região. | Agente do inventário. |

**Regra:** o agente de coleta só lê estes arquivos. Achou um erro, uma competição que falta ou uma que sobra? Não edite
nada aqui. Escreva no seu recado de fim de coleta, num item "Para o inventário" (seção 8).

## 2. A lista da coleta: `ordem-de-importancia.csv`

Ponto e vírgula, UTF-8. Uma linha por competição. **As partes não estão aqui** (seção 5): elas vão com o pai.

| Coluna | O que é |
|---|---|
| `conf` | A confederação: `MUNDO`, `CONMEBOL`, `UEFA`, `OFC`, `CONCACAF`, `AFC` ou `CAF`. Filtre pela sua. |
| `pos_conf` | A posição na ordem da confederação. 1 é a mais importante. **É a ordem da coleta.** |
| `camada` e `nome_camada` | O grupo de importância, de 1 a 11 (seção 2.1). |
| `pais` e `pos_pais` | O país e a posição dentro dele. |
| `escopo`, `uf`, `nome`, `divisao`, `tipo`, `inicio`, `fim`, `situacao` | Os campos da competição (seção 3). |
| `coleta` | `temos`: o projeto já tem pacote (coletado, no banco ou no site). `falta`: ainda não tem. **Pule as que estão como `temos`.** |
| `slug` | O slug do pacote, quando já existe. |
| `id` | O identificador da linha no inventário. **Cite-o no recado de fim de coleta**, para o inventário ligar o pacote à linha. |
| `fonte` | Uma fonte para começar (seção 3). |

### 2.1 As camadas

A ordem segue as fases do plano único de coleta (`docs/coleta/plano-de-coleta.md`, seção 1). Dentro de cada camada, vem
primeiro o nível (todos os 3ºs níveis antes dos 4ºs), depois o ranking do país no plano, depois a competição mais longa.

| Camada | O que entra |
|---|---|
| 1 | Continentais e internacionais ativas da confederação. |
| 2 | 1ª divisão nacional de cada país, inclusive a dos países que não existem mais (URSS, Iugoslávia, Tchecoslováquia...). |
| 3 | Copa nacional principal: a que tem o slug `<pais>-copa`; sem ela, a mais antiga ativa. |
| 4 | 2ª divisão nacional. |
| 5 | 3ª divisão e abaixo, e as ligas regionais e estaduais ativas (fase 4a do plano). |
| 6 | Outros torneios nacionais ativos: supercopa, copa da liga, outras copas (fase 4b). |
| 7 | Copas regionais e estaduais ativas (fase 4c). |
| 8 | Históricas de alcance amplo: continentais, nacionais e regionais extintas. |
| 9 | Históricas estaduais e locais. |
| 10 | Campeonatos entre seleções regionais. |
| 11 | Times reservas. |

No Brasil, vale a ordem própria do agente 2 (seção 1.2 do plano). A ordem do Guilherme vale acima de qualquer uma: se ele
mandar outra, siga a dele.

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
- **Temporada que cruza o ano** usa o ano em que começou: 1952/53 é `1952`.
- **`fim`:** `atual` quando a competição ainda existe; `?` quando não se sabe.
- **`inicio` vazio** quando não se sabe.
- **Edição começada e não terminada** conta no `fim`.
- **Torneio curto, de uma sede e de um mês,** usa o ano em que foi jogado.
- **"Sem fonte":** quando o ano ficou vazio ou `?` por falta de fonte, a observação diz "sem fonte para o ano de início,
  decidido em 30/12/2026". Não é preciso procurar de novo para o inventário, mas, se a coleta achar o ano, diga no recado.

### `situacao`
- `ativo`: existe hoje e é disputada todo ano.
- `extinto`: acabou.
- `intermitente`: existe, mas teve anos sem edição ou não é jogada todo ano.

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
  inverno, de exibição, comemorativos ou beneficentes, **mesmo da federação**.
- Amadoras fora da pirâmide: ligas de empresa, de bairro, sociais, de veteranos. A amadora entra só quando dá acesso,
  rebaixa ou dá vaga numa disputa de título nacional.
- Do 6º nível para baixo, salvo o nível histórico (seção 6).
- De liga de cidade, só a 1ª divisão. As copas de liga de cidade saem.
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

Há três tipos:
- **Antecessora contada no mesmo campeonato:** a federação ou o pacote do projeto contam as duas como a mesma.
  Exemplos: a National Soccer League na A-League Men; a Japan Soccer League na J1 League; a Galatama na Super League
  indonésia.
- **Turno ou título interno:** Apertura e Clausura; a fase de liga que dá troféu (a Premiership da A-League); o playoff do
  título (a K League Championship).
- **Fase classificatória do título:** uma liga regional ou de ilha que só serve para mandar o campeão à fase nacional,
  quando o projeto conta só a fase final. Exemplos: as ligas de ilha das Bahamas e das Ilhas Virgens Americanas.

O que fazer com uma parte:
- **A parte já está no pacote do pai** (a linha tem o mesmo `slug` do pai): nada a fazer.
- **A parte não está no pacote do pai** (`slug` vazio): se o escopo do pai pede essas edições, é **ajuste do pacote do
  pai**, não competição nova. Decida com o Guilherme ou com a revisão.

**Antecessora ou sucessora sem unificação oficial** não é parte: é linha separada, e a observação cita a outra. Exemplo:
a NPL Finals Series (2013-2019) e o Australian Championship (2025-). Cada uma se coleta à parte, se estiver na lista.

## 6. Linhas que juntam muitas competições

Para não passar de ~25 linhas por nível num país, algumas linhas são **conjuntos**: uma linha `regional` para todas as
ligas do mesmo nível. Exemplos: `Indian State Leagues` (34 ligas estaduais, 5º nível); `Sudan Local Leagues`;
`Viloyat chempionatlari` (as 14 ligas regionais do Uzbequistão).
- **Onde estão as ligas:** a observação lista as subdivisões ou diz quantas são.
- **Antes de coletar uma linha dessas,** decida com o Guilherme se a coleta é uma por liga ou nenhuma. O inventário não
  tem uma linha para cada uma.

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
