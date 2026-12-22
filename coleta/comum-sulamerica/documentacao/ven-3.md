# Terceira Divisão Venezuelana (`ven-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/ven-3/pacote/`, do código `coleta/ven-3/` e do relatório `docs/coleta/ven-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 24, de 1999/00 a 2026; 7 sem jogos.
- **Jogos:** 2865 (2859 com placar); **gols:** 8665; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 242; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 10 edições; **tabelas publicadas guardadas para conferência:** 794 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 3º nível venezuelano de cada época, de 1999/00 a 2026: o Torneo Aspirantes (1999/00 a 2005/06), a Segunda División B (2006/07 a 2011/12) e a Tercera División (2012/13 em diante; 2020 a 2022 sem torneio). Uma edição por título da lista da RSSSF (2026 pela Wikipédia). 2004/05 e 2012/13 a 2015 sem campeão único (sobe o 1º de cada grupo). Times reservas dos clubes da 1ª entram como clube à parte ("<clube> (reservas)"). Jogos de 2004/05 em diante (a Tercera de 2012/13 a 2018 com só parte dos jogos dos grupos; 2019, 2023 e 2024 só a fase final); antes, o campeão e o vice.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível venezuelano (ven-3): o 3º nível de cada época (escopo A, ok do Guilherme em 22/12/2026), 24 edições
de 1999/00 a 2026:
- Torneo Aspirantes (1999/00 a 2005/06): campeão e vice da lista da RSSSF (venez3champ.html, "Third Level"); jogos só de
  2004/05 e 2005/06 (RSSSF). 2004/05 sem campeão único (cinco campeões de grupo subiram);
- Segunda División B (2006/07 a 2011/12): lista da RSSSF; jogos da RSSSF até 2010/11 e da Wikipédia em espanhol em 2011/12;
- Tercera División (2012/13 em diante; até 2011/12 ela foi o 4º nível, e o "Torneo de Nivelación" do 1º semestre de 2012
  correu junto com a última Segunda B): 2012/13 a 2015 sem campeão (sobe o 1º de cada grupo), jogos da Wikipédia; 2016 a
  2024 com final (lista da RSSSF, "Fourth Level", que segue chamando a Tercera de 4º nível); jogos da Wikipédia (2016-2018)
  e da fase final da RSSSF. 2019, 2023 e 2024: a 1ª fase é de ligas estaduais (amadoras) e fica de fora; entra a fase
  nacional. 2020 a 2022: sem torneio (pandemia). 2025: fora (a lista da Wikipédia repete o campeão e o vice de 2024, sem
  página da temporada). 2026: só o campeão e o vice (lista da Wikipédia).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da ven-1
  (data/coleta/ven-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ven-3/wikipedia/es_<chave>.txt); nas edições com trechos, só
  as fases de wiki_fases (e as tabelas delas).
```

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/ven-1/rsssf/`): jogos e tabelas de 2004/05 a 2010/11 e as fases finais da Tercera de 2016 a 2024. Wikipédia em espanhol (`data/coleta/ven-3/wikipedia/`): jogos e tabelas da Segunda B de 2009/10 a 2011/12 e da Tercera de 2012/13 a 2018. A ESPN e o ogol não têm o 3º nível venezuelano.

**Clubes:** a identidade segue a ven-1, a ven-copa e a ven-2 (`coleta/ven-2/clubes_ven2.py`), com as regras da ven-3 antes (`coleta/ven-3/clubes_ven3.py`); cidade e estado pelas listas de clubes da RSSSF e pelas tabelas de participantes da Wikipédia.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). O "Torneo Permanencia 2012" (2011/12), que decidiu quem ficou na Segunda unificada, é uma fase da edição. Os desempates não contam na tabela. Pontos por vitória: 3.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 2004/05, 2011/12, 2012/13, 2013/14, 2014/15, 2016, 2017, 2018.
- **Edições sem tabela para conferir** (9): 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2019, 2023, 2024, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 1037 | 98% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1801 | 16% | 0% | 5% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 3 | 27 | 11% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1999/00 a 2003/04:  clubes
- 2004/05: 27 clubes
- 2005/06: 36 clubes
- 2006/07: 17 clubes
- 2007/08: 12 clubes
- 2008/09: 16 clubes
- 2009/10: 17 clubes
- 2010/11: 18 clubes
- 2011/12: 38 clubes
- 2012/13: 36 clubes
- 2013/14: 56 clubes
- 2014/15: 59 clubes
- 2015: 42 clubes
- 2016: 41 clubes
- 2017: 45 clubes
- 2018: 51 clubes
- 2019: 2 clubes
- 2023: 8 clubes
- 2024: 9 clubes
- 2026:  clubes

**Pontos por vitória:**

- 1999/00 a 2026: 3

**Nome oficial:**

- 1999/00 a 2005/06: Torneo Aspirantes <ano>
- 2006/07 a 2011/12: Segunda División B <ano>
- 2012/13 a 2014/15: Tercera División <ano>
- 2015: Tercera División <ano> (Torneo de Adecuación)
- 2016 a 2026: Tercera División <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1999/00 a 2003/04: sem jogos (só o campeão e o vice)
- 2004/05: 2 grupos
- 2005/06: 6 grupos
- 2006/07 a 2009/10: pontos corridos + mata-mata
- 2010/11: 2 grupos + pontos corridos
- 2011/12: 3 grupos
- 2012/13: 6 grupos + 2 grupos
- 2013/14: 6 grupos
- 2014/15: 5 grupos
- 2015: sem jogos (só as tabelas dos grupos)
- 2016: 2 grupos + mata-mata
- 2017: 7 grupos + 2 grupos + mata-mata
- 2018: 8 grupos + 2 grupos + mata-mata
- 2019 a 2024: mata-mata
- 2026: sem jogos (só o campeão e o vice)

**Fases e grupos de cada edição com mais de uma fase:**

- 2004/05: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos)
- 2006/07: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta)
- 2007/08: Apertura (liga); Clausura (liga); Apertura: Final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Apertura (liga); Clausura (liga); Apertura: Final (mata_mata, jogo_unico); Clausura: Final (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2009/10: Apertura (liga); Clausura (liga); Apertura: Fase final (liga); Clausura: Fase final (liga); Final (mata_mata, jogo_unico)
- 2010/11: Clausura (grupos, 2 grupos); Apertura (liga); Clausura: Fase final (liga); Apertura: Fase final (liga)
- 2011/12: Apertura (grupos, 3 grupos); Permanencia (grupos, 3 grupos)
- 2012/13: Clasificatorio (grupos, 6 grupos); Clausura (grupos, 2 grupos)
- 2014/15: Clasificatorio (grupos, 5 grupos); Nivelación (grupos, 5 grupos)
- 2016: Clausura (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2017: Apertura (grupos, 7 grupos); Clausura (grupos, 7 grupos); Quadrangulares finais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2018: Apertura (grupos, 8 grupos); Quadrangulares finais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2023: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 10 edições

**Observações das edições:**

- 1999/00: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2000/01: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2001/02: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2002/03: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2003/04: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2004/05: sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- 2012/13: sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- 2013/14: sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- 2014/15: sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- 2015: Torneo de Adecuación: semestre de transição para o calendário anual; sem campeão único: sobe o 1º de cada grupo (lista da RSSSF e da Wikipédia em espanhol)
- 2026: só o campeão e o vice (lista do artigo "Tercera División de Venezuela" da Wikipédia em espanhol; a lista da RSSSF vai até 2024 e não há página da temporada)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Zulia FC: 2
- Deportivo Galicia: 1
- Caracas FC (reservas): 1
- Atlético El Piñal: 1
- Deportivo Anzoátegui: 1
- Hermandad Gallega: 1
- Yaracuyanos: 1
- Unión Atlético San Antonio: 1
- Lotería del Táchira: 1
- SC Guaraní (Venezuela): 1
- Universidad de Los Andes: 1
- Yaracuy FC: 1
- Madeira Club Lara: 1
- Alianza Monay: 1
- Fundación Lara Deportiva: 1
- Minet FC: 1
- Parcell FC: 1
- Academia Deportiva César Maita: 1
- Sem campeão: 2004/05, 2012/13, 2013/14, 2014/15, 2015

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1999/00 | Deportivo Galicia | Zulianos |
| 2000/01 | Caracas FC (reservas) | Club Paracotos |
| 2001/02 | Atlético El Piñal | Llaneros de Guanare |
| 2002/03 | Deportivo Anzoátegui | UPEL Andina |
| 2003/04 | Hermandad Gallega | Deportivo Galicia |
| 2004/05 | — | — |
| 2005/06 | Zulia FC | Iberoamericano FC |
| 2006/07 | Zulia FC | Iberoamericano FC |
| 2007/08 | Yaracuyanos | Unión Atlético Piar |
| 2008/09 | Unión Atlético San Antonio | Fundación Cesarger |
| 2009/10 | Lotería del Táchira | Minasoro |
| 2010/11 | SC Guaraní (Venezuela) | Deportivo Anzoátegui (reservas) |
| 2011/12 | Universidad de Los Andes | Real Anzoátegui |
| 2012/13 | — | — |
| 2013/14 | — | — |
| 2014/15 | — | — |
| 2015 | — | — |
| 2016 | Yaracuy FC | Ureña SC (reservas) |
| 2017 | Madeira Club Lara | Atlético Furrial |
| 2018 | Alianza Monay | Ciudad Vinotinto |
| 2019 | Fundación Lara Deportiva | Minervén |
| 2023 | Minet FC | Catia FC |
| 2024 | Parcell FC | Guárico FC |
| 2026 | Academia Deportiva César Maita | Academia HG Sport |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ven-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 17)

- **2000/01:** O campeão "Caracas FC B" é o time B do Caracas FC ("Caracas FC (reservas)").
- **2004/05:** Sem campeão único: a fase final teve cinco grupos (por zona) e os cinco vencedores subiram (RSSSF e Wikipédia). A RSSSF dá a primeira fase (grupos por zona) e a "Final Phase" (a segunda fase); os grupos são numerados por zona ("Group 1", "Group 2") e ficam sem nome no pacote.
- **2004/05:** FA San Cristóbal e Zulia FC: a tabela do Grupo 2 da Zona Ocidental dá 1 gol a mais a um e a menos ao outro do que os jogos da página (sem nota).
- **2005/06:** O "Trujillanos FC" dos Aspirantes é o time B (o Trujillanos jogou a 1ª divisão em 2005/06).
- **2011/12:** O "Torneo Permanencia 2012" (2º semestre) decidiu quem ficou na Segunda unificada de 2012/13: entra como a fase "Permanencia" da edição.
- **2011/12:** A tabela da Wikipédia em espanhol não bate com os resultados da própria página por 1 gol em cinco clubes (Pellícanos, CALH, Caracas FC B, Estrella Roja, Valencia SC; sem outra fonte com os jogos).
- **2012/13:** Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2012" e o Clausura; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos).
- **2013/14:** Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2013" (só as tabelas, sem os jogos) e a "Nivelación 2014"; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos). O "UCV FC" é o time B da Universidad Central (o time principal jogou a 2ª divisão em 2013/14).
- **2014/15:** Sem campeão único (sobe o 1º de cada grupo). Dois torneios: o "Clasificatorio 2014" e a "Nivelación 2015"; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos).
- **2015:** Torneo de Adecuación (semestre de transição): sem campeão único; a página só tem as tabelas dos grupos, sem os jogos.
- **2016:** Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos).
- **2017:** Fase de grupos (Apertura e Clausura) e quadrangulares pela Wikipédia, final pela RSSSF; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos). Zulia FC, Yaracuy FC, Monagas SC, Deportivo La Guaira, Metropolitanos, Carabobo FC e Deportivo Anzoátegui sem o "B" são os times B (o principal jogou a 1ª ou a 2ª divisão em 2017).
- **2018:** Fase de grupos (Apertura) e quadrangulares pela Wikipédia, final pela RSSSF; a página da Wikipédia em espanhol traz só parte dos jogos dos grupos (vários grupos só com a tabela, outros com rodadas faltando): as tabelas não fecham com os jogos e a edição fica sem classificação final (sem outra fonte com os jogos). Zulia FC, Deportivo La Guaira e Caracas FC sem o "B" são os times B.
- **2019:** A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; a RSSSF só dá a final (Fundación Lara Deportiva x Minervén). A lista da Wikipédia dá a Academia Rey campeã; a RSSSF e a página da temporada, a Fundación Lara Deportiva: fica a RSSSF.
- **2023:** A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da RSSSF.
- **2024:** A 1ª fase foi de ligas estaduais (amadoras) e fica de fora; entram as quartas, as semifinais e a final da RSSSF.
- **2026:** Só o campeão e o vice, pela lista do artigo "Tercera División de Venezuela" da Wikipédia em espanhol (sem página da temporada; a lista da RSSSF vai até 2024). A mesma lista repete em 2025 o campeão e o vice de 2024 (Parcell e Guárico): 2025 fica de fora.

### Identidade dos clubes

Regras em `coleta/ven-3/clubes_ven3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível venezuelano (ven-3): os da ven-2 (coleta/ven-2/clubes_ven2.py, que já inclui a ven-copa e a ven-1) mais
os que só jogaram o 3º nível (Aspirantes, Segunda División B, Tercera División). As regras daqui vêm antes e casam o nome
inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Deportivo Táchira B", "Caracas FC B") entram como clube à parte, "<clube> (reservas)",
como na ven-2. Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Venezuela)"; conferido com todos os
pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (6):** 1999/00 a 2003/04 (só o campeão e o vice da lista) e 2026.
- **Edições sem jogos** (7): 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2015, 2026.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível da Venezuela; escopo A: o 3º nível de cada época, 1999/00-2026: Aspirantes, Segunda División B, Tercera División). Ainda não está no banco.
- Sem jogos de 1999/00 a 2003/04 e em 2026 (só o campeão e o vice). 2025 fora (a lista da Wikipédia repete 2024).
- Sem campeão único em 2004/05 e de 2012/13 a 2015; sem classificação final também de 2016 a 2018 (as páginas da Wikipédia têm só parte dos jogos dos grupos).
- Tercera de 2019, 2023 e 2024: só a fase nacional (RSSSF); a 1ª fase de ligas estaduais fica de fora.
- Identidade a conferir: a Unión Deportiva Valera de 1980 (ven-2) junto do Deportivo Valera de 2005-2007; o UD Lara da Tercera junto da Unión Deportiva Lara; os dois Hermandad Gallega (Valencia e Caracas) separados; Orinoco FC e Orinoco SC separados; 2019: campeão Fundación Lara Deportiva (RSSSF) e não a Academia Rey (lista da Wikipédia).
- 43 clubes sem cidade.

## 10. Arquivos e comandos

Código em `coleta/ven-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível venezuelano para data/coleta/ven-3/wikipedia/ |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da ven-3: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_ven3.py` | Clubes do 3º nível venezuelano (ven-3): os da ven-2 (coleta/ven-2/clubes_ven2.py, que já inclui a ven-copa e a ven-1) mais |
| `conferir.py` | Conferência de cada edição da ven-3: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível venezuelano (ven-3): o 3º nível de cada época (escopo A, ok do Guilherme em 22/12/2026), 24 edições |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível venezuelano (ven-3), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível venezuelano (Torneo Aspirantes, Segunda División B, Tercera División) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da ven-3: trechos da seção do 3º nível ("Third Level", "Aspirantes", "Segunda División B", |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da ven-3 (data/coleta/ven-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/ven-3/wikipedia/es_<chave>.txt): cópia do leitor da ven-2 (que veio da col-2) com as fases do |

- Fontes baixadas: `data/coleta/ven-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/ven-3/pacote/`; relatório: `docs/coleta/ven-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ven-3/baixar_wikipedia.py
python coleta/ven-3/importar.py
python coleta/ven-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py ven-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

