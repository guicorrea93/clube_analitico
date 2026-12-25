# Terceira Divisão Boliviana (`bol-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/bol-3/pacote/`, do código `coleta/bol-3/` e do relatório `docs/coleta/bol-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 5, de 2012 a 2016; 1 sem jogos.
- **Jogos:** 136 (136 com placar); **gols:** 489; **gols com autor:** 2 (0%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 5 edições; **tabelas publicadas guardadas para conferência:** 77 linhas.
- **No banco:** ainda não; **último commit do pacote:** 952a1422c.
- **Observação da competição:** 3º nível boliviano: a Copa Bolivia (2012-2016), na época da Nacional B (2º nível de 2011/12 a 2015/16). O 3º nível de fato eram as ligas departamentais (os campeões delas e o do Torneo Nacional Interprovincial iam direto à Nacional B); a Copa Bolivia era o torneio de promoção dos vices departamentais, criado para que os segundos tivessem mais uma chance (Wikipédia em espanhol, Nacional B 2013/14 e Copa Bolivia de Ascenso): grupos numa sede e mata-mata, e os primeiros subiam à Nacional B (em 2016, à Copa Simón Bolívar 2016/17). O campeão dela não é o campeão do 3º nível. Uma edição por título da lista da RSSSF. 2016 só com as tabelas dos grupos; em 2015 e 2016 o 3º lugar e a final foram cancelados e o campeão foi declarado (D-208 A). Ficam de fora o Torneo Nacional Interprovincial (2011-2019) e as ligas departamentais (Primera A).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível boliviano (bol-3): a Copa Bolivia (escopo A, aprovado pelo Guilherme em 22/12/2026), 5 edições de
2012 a 2016, uma por título da lista da RSSSF (bolcuphist.html, seção "Copa Bolivia" de 2012-2016, na pasta da bol-1).

A Copa Bolivia foi o 3º nível nacional na época da Nacional B (2º nível de 2011/12 a 2015/16): os vices das 9 ligas
departamentais (e, em alguns anos, o vice do Torneo Nacional Interprovincial e os 3ºs de La Paz e Santa Cruz), em grupos
numa sede e mata-mata; os primeiros sobem à Nacional B. Ficam de fora o Torneo Nacional Interprovincial (2011-2019, rota
paralela dos clubes de província) e as ligas departamentais (Primera A), que podem virar competições à parte; e a "Copa
Bolivia" de 1976-2002 da mesma página (copa da liga da 1ª divisão, depois Copa Aerosur).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção da Copa Bolivia das páginas anuais da bol-1
  (data/coleta/bol-1/rsssf/, só leitura), 2013 a 2016;
- wiki: chave da página da Wikipédia em espanhol "Copa Bolivia <ano>" (data/coleta/bol-3/wikipedia/es_<chave>.txt): os
  jogos de 2012 (a RSSSF não tem a Copa Bolivia de 2012) e a ficha (campeão, vice) de todas.
```

**Fontes:** RSSSF (seção da Copa Bolivia das páginas anuais em `data/coleta/bol-1/rsssf/`, 2013 a 2016): os jogos de 2013, o 3º lugar e a final de 2014 e as tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/bol-3/wikipedia/`, páginas "Copa Bolivia <ano>"): os jogos de 2012 (a RSSSF não tem a edição) e os dos grupos de 2014 e 2015 (a RSSSF só tem as tabelas); a ficha é a segunda fonte do campeão e do vice. 2016 só com as tabelas dos grupos (nenhuma das duas tem os jogos).

**Clubes:** a identidade segue a da bol-2 e a da bol-1 (`coleta/bol-2/clubes_bol2.py`, `coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a Copa Bolivia estão em `coleta/bol-3/clubes_bol3.py` (com as decisões de identidade). Nomes genéricos ("Universitario") com o departamento pelo grupo.

**Regras:** o placar é o da RSSSF (e o da Wikipédia onde ela é a fonte). O jogo do 3º lugar é a fase "Disputa do 3º lugar" (em 2013 o vencedor também subiu à Nacional B). A classificação é a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 3.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 2.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2012, 2014, 2015.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 5 | 136 | 100% | 0% | 93% | 3% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2012 a 2014: 12 clubes
- 2015: 13 clubes
- 2016: 10 clubes

**Pontos por vitória:**

- 2012 a 2016: 3

**Nome oficial:**

- 2012 a 2016: Copa Bolivia <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2012 a 2014: 2 grupos + mata-mata
- 2015 a 2016: 2 grupos

**Fases e grupos de cada edição com mais de uma fase:**

- 2012: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 5 edições

**Observações das edições:**

- 2012: campeão: o Real Trópico de Entre Ríos, que comprou a franquia da Escuela de Fútbol Enrique Happ (Cochabamba) e jogou com o nome "Enrique Happ Real Trópico" (Wikipédia em espanhol, Copa Bolivia 2012): outro clube pela D-29 a 2 (BOL3-002)
- 2013: os 3 primeiros subiram à Nacional B 2013/14: o Calleja, 3º, ganhou a disputa do 3º lugar (BOL3-001)
- 2015: o 3º lugar e a final foram cancelados ("organisatorial problems") e a RSSSF dá o campeão como declarado (Royal Pari Sión "declared champions on better goal difference", bol2015); o artigo da Wikipédia em espanhol "Copa Bolivia de Ascenso" diz "Solo ganadores por zonas, sin campeón general", mas o mesmo artigo conta 1 título ao Royal Pari e 1 ao Destroyers. D-208 A (23/12/2026): campeão declarado, com esta nota; os primeiros de cada série subiram à Nacional B 2015/16
- 2016: o 3º lugar e a final foram cancelados ("organisatorial problems") e a RSSSF dá o campeão como declarado (Destroyers "declared champions on better record than Always Ready", bol2016); o artigo da Wikipédia em espanhol "Copa Bolivia de Ascenso" diz "Solo ganadores por zonas, sin campeón general", mas o mesmo artigo conta 1 título ao Royal Pari e 1 ao Destroyers. D-208 A (23/12/2026): campeão declarado, com esta nota; os primeiros de cada série subiram à Copa Simón Bolívar 2016/17 (a Nacional B acabou em 2016); só as tabelas dos dois grupos (nenhuma fonte tem os jogos)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Real Trópico: 1
- ABB: 1
- El Torno FC: 1
- Royal Pari: 1
- Destroyers: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2012 | Real Trópico | Ciclón |
| 2013 | ABB | García Agreda |
| 2014 | El Torno FC | Atlético Bermejo |
| 2015 | Royal Pari | García Agreda |
| 2016 | Destroyers | Always Ready |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bol-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2015 · wiki-es_2015:174:** [gm = 3, gv = 1] placar invertido na Wikipédia (1-3): as tabelas da RSSSF e da própria página só fecham com Guaraní 3-1 Ramiro Castillo
- **2015 · wiki-es_2015:554:** [data = 2015-10-06, obs = data: a Wikipédia em espanhol dá 07/10/2015, o mesmo dia da rodada 5 dos dois clubes; os outros jogos da rodada 4 são de 06/10 (sem 3ª fonte)] a Wikipédia dá o jogo da rodada 4 em 07/10, o dia da rodada 5 dos dois clubes; os outros jogos da rodada 4 são de 06/10 (BOL3-005)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **2012:** Jogos da Wikipédia em espanhol (a RSSSF não tem a Copa Bolivia de 2012): dois grupos, semifinais, 3º lugar e final; as rodadas da fase final só em negrito na página.
- **2012:** Enrique Happ e Emilio Alave: 1 gol de diferença entre a tabela e os jogos (o jogo entre os dois, provavelmente; a página não diz qual).
- **2013:** Jogos da RSSSF (grupos em Tarija e Guayaramerín, semifinais, 3º lugar e final).
- **2014:** Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas); 3º lugar e final da RSSSF.
- **2014:** A tabela da Serie B da Wikipédia tem erros (Atlético Bermejo 5 vitórias, 10-1; Ramiro Castillo 14 gols sofridos); a da RSSSF fecha com os jogos, menos o Stormers (1 gol a mais pró e contra nos jogos).
- **2015:** Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas). O 3º lugar e a final foram cancelados: os dois primeiros de cada série subiram à Nacional B e o Royal Pari foi declarado campeão pelo saldo de gols.
- **2015:** A tabela da Serie B da Wikipédia dá 13 gols sofridos ao Deportivo Tiluchi; a da RSSSF (11) fecha com os jogos.
- **2015:** D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição.
- **2016:** Só as tabelas dos grupos (nem a RSSSF nem a Wikipédia têm os jogos): os números delas entram na campanha. O 3º lugar e a final foram cancelados: o Destroyers foi declarado campeão pela campanha melhor que a do Always Ready.
- **2016:** D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição. Jogos: o jornal Los Tiempos tem alguns (BOL3-006), não procurados ainda.

### Identidade dos clubes

Regras em `coleta/bol-3/clubes_bol3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível boliviano (bol-3, Copa Bolivia 2012-2016): os da bol-2 (coleta/bol-2/clubes_bol2.py, que já inclui a
bol-1) mais os que só jogaram o 3º nível. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos: primeiro com
o que vem entre parênteses ("Universitario (Trinidad)"), depois sem ele.

A Copa Bolivia junta os vices departamentais: nomes iguais em departamentos diferentes ("Universitario"). Quando a página
escreve só o nome, o leitor põe o departamento pelo grupo (CONTEXTO_3, abaixo; depois o da bol-2).
Nome único no mundo (plano de coleta): cidade antes; sem cidade, o departamento; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (1): 2016.
- **Décadas com menos da metade dos gols com autor:** 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível da Bolívia; escopo A: a Copa Bolivia, 2012-2016, o 3º nível nacional da época da Nacional B). Ainda não está no banco.
- 2016 só com as tabelas dos grupos (nenhuma fonte tem os jogos); em 2015 e 2016 o 3º lugar e a final foram cancelados (campeão pelo saldo ou pela campanha).
- Fora, e podem virar competições à parte: o Torneo Nacional Interprovincial (2011-2019, rota paralela dos clubes de província; só a Wikipédia, com jogos em parte dos anos) e as ligas departamentais (Primera A).
- Divergências jogos x tabela de 1 ou 2 gols em 2012, 2014 e 2015 (explicadas no relatório); 2015: placar invertido na Wikipédia (Guaraní de Sucre 3-1 Ramiro Castillo, pelas duas tabelas).
- Identidade a conferir: o San Joaquín de 2013 (Guayaramerín) separado do San Joaquín Gota de Oro da bol-2 (a Wikipédia tem um artigo para cada); "Universitario" pelo grupo (Pando em 2012; Cochabamba e Beni em 2013); "Mariscal Sucre" (2016) como o de Cobija e "Stormers" como o de Sucre.
- 1 clube sem cidade (Interfi, de Potosí, como já estava na bol-2).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bol-3.md`):

- BOL3-001 (media) B classificação (3º lugar) e ordem das fases — 2013 (e a ordem das fases de 2012 a 2014): RSSSF bol2013 (3º lugar Calleja 2-2 Destroyers, pênaltis; 'Los 3 primeros clasificaron al Nacional B'); Wikipédia es 'Nacional B 2013/14': Calleja 'Tercer lugar Copa Bolivia 2013'. Em 2012 e 2014 o vencedor do 3º lugar (
- BOL3-002 (media) E clubes (compra de franquia) — 2012 (e bol-1/bol-2 1989-2024): Wikipédia es 'Copa Bolivia 2012': 'Real Trópico de Entre Ríos (Trópico Cochabambino), compró la franquicia de la Escuela de Fútbol Enrique Happ y fusionó el nombre a Enrique Happ-Real Trópico'; 'Escuela de Fútbol Enrique
- BOL3-003 (media) E clubes (cidade) — 2012; 2013: RSSSF bol2013: 'Academia del Balompié Boliviano (ABB) (third place La Paz)' e 'ABB (La Paz)' na tabela; Wikipédia es 'Nacional B 2013/14': localidade La Paz; 'Copa Bolivia de Ascenso': departamento La Paz. É o BOL2-014 (
- BOL3-004 (media) A campeão de 2015 e 2016 (pergunta) — 2015; 2016: RSSSF bol2015 'third place match and final cancelled due to organisatorial problems; Royal Pari Sión declared champions on better goal difference' e bol2016 'Destroyers declared champions on better record than Always Rea
- BOL3-005 (baixa) C datas — 2013; 2015: 2015: a página es dá as duas rodadas no mesmo dia (erro dela; as rodadas do grupo B vão de 02 a 07/10). 2013: a página es dá 26/09, 28/09 e 30/09 para as mesmas rodadas (os placares das duas fontes são iguais nos 34 jogo
- BOL3-006 (baixa) C jogos de 2016 (fonte nova, parcial) — 2016: O jornal Los Tiempos (Cochabamba) tem jogos da Copa Bolivia 2016: 16/09/2016 Always Ready 1-1 Aurora no Hernando Siles (La Paz), com o saldo da série 'gol diferencia (11 contra 4)', que bate com a tabela da RSSSF (Always
- BOL3-007 (baixa) F texto da competição e formato de 2016 — todas; 2016: Wikipédia es 'Nacional B 2013/14': os participantes da Nacional B eram os campeões das 9 associações departamentais, o campeão do Interprovincial, os 3 primeiros da Copa Bolivia e os 2 rebaixados da Liga; 'Copa Bolivia d
- BOL3-010 (baixa) E clubes (mesmo clube em dois cadastros? pergunta) — 2014: Página es 2014: '[[Escara]]' (o link é o da localidade, sem artigo do clube); a bol-2 tem 'Deportivo Escara' pela Wikipédia es (2016-2026). Escara é um município pequeno (província Litoral, Oruro): o mais provável é ser 

## 10. Arquivos e comandos

Código em `coleta/bol-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas da Copa Bolivia (3º nível boliviano, bol-3) para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da per-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_bol3.py` | Clubes do 3º nível boliviano (bol-3, Copa Bolivia 2012-2016): os da bol-2 (coleta/bol-2/clubes_bol2.py, que já inclui a |
| `conferir.py` | Conferência de cada edição da per-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível boliviano (bol-3): a Copa Bolivia (escopo A, aprovado pelo Guilherme em 22/12/2026), 5 edições de |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível boliviano (bol-3, Copa Bolivia), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível boliviano (Copa Bolivia, 2012-2016) e grava o pacote em data/coleta/bol-3/pacote/ e o |
| `ler_rsssf.py` | Lê os jogos de cada edição da bol-3 (Copa Bolivia 2012-2016): a seção da Copa Bolivia das páginas anuais da bol-1 |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da per-2 (data/coleta/bol-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/bol-3/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (2ª divisão chilena: "Local / Resultado / Visita", data sem ano em temporada de dois |

- Fontes baixadas: `data/coleta/bol-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/bol-3/pacote/`; relatório: `docs/coleta/bol-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bol-3/baixar_wikipedia.py
python coleta/bol-3/importar.py
python coleta/bol-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py bol-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

