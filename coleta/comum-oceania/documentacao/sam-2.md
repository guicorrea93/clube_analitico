# Segunda Divisão Samoana (`sam-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/sam-2/pacote/`, do código `coleta/sam-2/` e do relatório `docs/coleta/sam-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 13, de 1984 a 2023; 10 sem jogos.
- **Jogos:** 288 (270 com placar); **gols:** 1373; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 49; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 12 edições; **tabelas publicadas guardadas para conferência:** 104 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** 2º nível de Samoa: a divisão logo abaixo da liga nacional em Upolu, a ilha da capital (Division Two em 1984, First Division de 2001 a 2013, Upolu First Division de 2014/15 a 2023), com acesso e rebaixamento. Uma edição por temporada com campeão ou tabela conhecidos (13, de 1984 a 2023); jogos completos em 2004, 2010/11 e 2018; times B dos clubes da 1ª divisão como clubes à parte; 2023 em dois grupos, sem campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Segunda Divisão Samoana (sam-2): o 2º nível de Upolu, a ilha da capital, logo abaixo da liga nacional (sam-1), com acesso
e rebaixamento ("Division Two" em 1984; "Division One"/"First Division" de 2001 a 2013; "Upolu First Division" de 2014/15 a
2023). Grava o pacote em data/coleta/sam-2/pacote/ e o relatório em docs/coleta/sam-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Ilhas Cook e Samoa", inclusive as decisões menores):
- uma edição por temporada com campeão ou tabela: 1984, 2001, 2004, 2010/11, 2012/13, 2014/15, 2016, 2017, 2018, 2020,
  2021, 2022 e 2023 (13 edições); jogos completos só em 2004, 2010/11 e 2018 (os decididos na mesa como W.O. ou "awd");
- 1984, 2001 e 2012/13 só com o campeão; 2017 (os 3 primeiros) e 2020 (os 4 primeiros, pelo Samoa Observer de 11/12/2020)
  só com a ordem do topo;
- campeão pelo 1º da tabela onde não houve final: 2014/15 Vaiusu; 2016 Togafuafua (pelo saldo, empatado em pontos com o
  Lepea); 2022 Moata'a;
- 2021 pela tabela revisada (depois de anulados os resultados do USP B, do Alamagoto e do Sogi B: Lepea 1º); a original
  (Moaula 1º) na observação;
- 2023 (1ª e 2ª divisões fundidas num 2º nível só, Pool A e Pool B, sem final): sem campeão, sem vice e sem classificação
  (D-31), com as tabelas dos dois grupos;
- 2020: campeão o "Lupe o le Soaga" do Samoa Observer, que é o time B (o principal ganhou a Premier no mesmo ano);
- times B e C dos clubes da Premier são clubes à parte ("Kiwi B", "Lupe ole Soaga B"); os outros com o nome da sam-1
  (coleta/sam-1/clubes_sam.py);
- fora: o 3º nível (Division Three de 1984; Second Division de 2004, 2021 e 2022), a liga de Savai'i, os anos só com
  fragmentos (2000, 2002, 2003, 2005, 2007, 2008) e os playoffs de acesso e rebaixamento com a Premier (só na observação);
- pontuação 3-1-0 (1984 só com o campeão: sem pontuação).

Fontes: RSSSF (as páginas de temporada da sam-1, copiadas para data/coleta/sam-2/rsssf/) e o Samoa Observer (premiações de
2020, sport/75329, e de 2018, sport/16667, em data/coleta/sam-2/samoaobserver/).

Uso: python coleta/sam-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 3.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (10): 1984, 2001, 2012/13, 2014/15, 2016, 2017, 2020, 2021, 2022, 2023.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 2 | 45 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 6 | 243 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 0 | — | — | — | — | — | — | — | — |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1984 a 2001: sem a informação (só o campeão ou só a final)
- 2004: 10 clubes
- 2010/11: 12 clubes
- 2012/13: sem a informação (só o campeão ou só a final)
- 2014/15: 12 clubes
- 2016: 13 clubes
- 2017: sem a informação (só o campeão ou só a final)
- 2018: 16 clubes
- 2020: sem a informação (só o campeão ou só a final)
- 2021 a 2022: 12 clubes
- 2023: 17 clubes

**Pontos por vitória:**

- 1984 a 2001: não se aplica (mata-mata ou sem tabela)
- 2004 a 2010/11: 3
- 2012/13: não se aplica (mata-mata ou sem tabela)
- 2014/15 a 2016: 3
- 2017: não se aplica (mata-mata ou sem tabela)
- 2018: 3
- 2020: não se aplica (mata-mata ou sem tabela)
- 2021 a 2023: 3

**Nome oficial:**

- 1984: Division Two <ano>
- 2001: Division One <ano>
- 2004 a 2012/13: First Division <ano>
- 2014/15 a 2023: Upolu First Division <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1984 a 2001: só o campeão (sem jogos nem tabela)
- 2004: pontos corridos (turno único); 3 pontos por vitória
- 2010/11: pontos corridos (turno e returno); 3 pontos por vitória
- 2012/13: só o campeão (sem jogos nem tabela)
- 2014/15 a 2016: só a tabela final (sem jogos); 3 pontos por vitória
- 2017: só os 3 primeiros (sem jogos nem tabela)
- 2018: pontos corridos (turno único); 3 pontos por vitória
- 2020: só os 4 primeiros (sem jogos nem tabela)
- 2021 a 2022: só a tabela final (sem jogos); 3 pontos por vitória
- 2023: dois grupos, sem final: só as tabelas (sem jogos); 3 pontos por vitória

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- tabela da RSSSF: 7 edições
- RSSSF: 4 edições
- Samoa Observer, 11/12/2020: 1 edições

**Observações das edições:**

- 1984: só o campeão da Division Two ("Division Two Champions: Togafuafua"); o Togafuafua subiu com o Marist pelo playoff de acesso e rebaixamento com o FOPA e o YFC, os dois últimos da 1ª divisão (tabela sem gols: Marist 6 pontos, Togafuafua 4, FOPA 2, YFC 0); a Division Three (3º nível, do Instant Printing) fica de fora
- 2001: só o campeão; os 4 primeiros (Togafuafua, Adidas, Sinamoga e Hosanna, sem a ordem dos outros três) foram ao playoff de acesso com os 4 últimos da Premier League
- 2004: turno único de 10 clubes (9 rodadas); os W.O. não dão gols ("no goals are awarded for forfeited matches"); os 4 primeiros foram ao playoff de acesso e rebaixamento com os 4 últimos da 1ª divisão, e só o Faatoia subiu (o Maagao, o Apia Youth e o Vaipuna ficaram)
- 2010/11: turno e returno de 12 clubes; 9 jogos não foram disputados ("remaining matches probably never played due to irrelevance"); o Lupe ole Soaga é o time principal (não estava na 1ª divisão de 2010/11)
- 2012/13: só o campeão ("Champions: Vaitele Uta Sports Club"); subiram o Vaitele-Uta e o Vaipuna
- 2014/15: só a tabela divulgada ("Reported Table", 12 clubes com 10 jogos cada: não fecha um turno); campeão o 1º (Vaiusu), que subiu pelo torneio de acesso com o Vaipuna, 11º da Premier (o Faatoia United, 2º, ficou); o "YVAM" da página é o YWAM
- 2016: só a tabela divulgada ("Reported Final Table", 13 clubes); campeão o Togafuafua pelo saldo (empatado com o Lepea em 30 pontos); a RSSSF diz que o saldo do Vaitele-Uta B (17-5) é absurdo e que falta uma derrota dos dois lados (provável W.O. duplo); o Togafuafua e o Lepea subiram pelo playoff com o One Way Wind e o Central United, os dois últimos da Premier
- 2017: só os 3 primeiros ("Top Final Table", sem números): o time B do Lupe ole Soaga em 1º; o Sogi e o Moata'a foram ao playoff de acesso com o Adidas e o Vaitoloa, e o Moata'a (refundado em 2017) subiu
- 2018: turno único de 16 clubes; o Togafuafua B, o Marist Saint Joseph e o Adidas B foram excluídos depois de três W.O., e os jogos que faltavam foram dados 0-3 contra eles; o Faatoia United (campeão, confirmado pelo Samoa Observer de 16/12/2018) e o Sogi subiram pelo playoff com o Adidas (sem placares conhecidos)
- 2020: só os 4 primeiros, pela premiação da federação no Samoa Observer de 11/12/2020 ("First Division Men's": 1 Lupe o le Soaga, 2 USP, 3 Lion of Judah, 4 Faleasi'u SC; artilheiro Fredly Nipiko, do USP, sem o número de gols); o "Lupe o le Soaga" é o time B, porque o principal ganhou a Premier no mesmo ano; a RSSSF não tem o 2º nível de 2020; o USP jogou a Premier de 2021 (a RSSSF o marca como promovido) e o Lion of Judah também (a RSSSF o chama de clube novo)
- 2021: a tabela revisada, depois de anulados todos os resultados do USP B, do Alamagoto e do Sogi B (9 clubes, 8 jogos cada); a tabela original tinha 12 clubes com 11 jogos: 1 Moaula 28 pontos, 2 Lepea 27, 3 Lotopa 26, 4 USP B 22, 5 Lupe ole Soaga B 22, 6 Vaitele-Uta B 18, 7 Vaivase-Tai B 13, 8 Vaipuna B 10, 9 Alamagoto 9, 10 Lion of Judah B 7, 11 Kiwi B 7, 12 Sogi B 3; o Lepea e o Moaula subiram nas duas; a Second Division (3º nível, grupos e semifinais) fica de fora
- 2022: só a tabela final (12 clubes, turno único; a página é a samoa2023); subiram o Moata'a, o Alamagoto (4º), o Lotopa (5º) e o Togafuafua (10º; a RSSSF não sabe por que ele e não o Saleimoa); a Second Division (3º nível) fica de fora
- 2023: a 1ª e a 2ª divisões foram fundidas num 2º nível só, com dois grupos (Pool A com 9 clubes, Pool B com 8) e sem final: sem campeão (D-31), com as tabelas dos dois grupos (a página é a samoa2024); subiram o Faleasi'u e o Brothers United (1º e 2º do A) e o Fa'atoia United (1º do B)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Togafuafua: 3
- Fa'atoia United: 2
- Lupe ole Soaga B: 2
- Vaimoso: 1
- Vaitele-Uta: 1
- Vaiusu: 1
- Lepea: 1
- Moata'a: 1
- Sem campeão: 2023

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1984 | Togafuafua | — |
| 2001 | Togafuafua | — |
| 2004 | Fa'atoia United | Maagao |
| 2010/11 | Vaimoso | Lupe ole Soaga |
| 2012/13 | Vaitele-Uta | — |
| 2014/15 | Vaiusu | Fa'atoia United |
| 2016 | Togafuafua | Lepea |
| 2017 | Lupe ole Soaga B | Sogi |
| 2018 | Fa'atoia United | Sogi |
| 2020 | Lupe ole Soaga B | USP |
| 2021 | Lepea | Moaula United |
| 2022 | Moata'a | USP B |
| 2023 | — | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sam-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/sam-1/clubes_sam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Samoa (sam-1): todos de Upolu; cada grafia da RSSSF vira um clube, com a vila (cidade) e a ilha
(região).

Decisões aprovadas pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- "Kiwi" = Kiwi SC = Vailima Kiwi FC (Malifa; um código só no ogol);
- "Sogi" = Gold Star (Sogi) = Goldstar Sogi FC = Sogi SC;
- "Lepea" = Strickland Brothers (Lepea) = Strickland Brothers Lepea = Lepea SC/FC; e o Tuanaimoto Breeze, campeão de 2005,
  é o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004: "Lepea apparently renamed Tuanaimato Breeze");
- "Lupe ole Soaga" (Lupe o le Soaga, Lupe Ole Soaga; Magiagi); "Moaula United" (Moaula, Mouala, Moaula FC); "Moata'a"
  (Moataa); "Fa'atoia United" (Faatoia, Faiatoia); "Vaivase-Tai" (Vaivasetai, Vaivase FC; o Vaivase-Uta é outro clube);
  "Vaitele-Uta" (BSL Vaitele Uta); "Lotopa" (Lotopa Rams em 2026); "Togafuafua" (Saints, SC, FC); "Sinamoga" (OSM
  Sinamoga); "One Way Wind" (Moamoa Roosters por alguns meses em 2016; sem ligação com o Moamoa de 1999-2008);
- "Titavi" (2000: o combinado de elite, como clube) e "Samoa U-20" (a seleção sub-20, na liga de 2000);
- homônimos de outros países já no banco: "Central United (Samoa)" (AST Central United; o Central United é da Nova
  Zelândia) e "Cruz Azul (Samoa)" (o Cruz Azul é do México); cidade desconhecida nos dois.

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (10): 1984, 2001, 2012/13, 2014/15, 2016, 2017, 2020, 2021, 2022, 2023.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2º nível de Upolu, 13 edições (1984-2023); jogos completos em 2004, 2010/11 e 2018; 2023 sem campeão (dois grupos sem final, D-31).
- Campeão de 2020 só pelo Samoa Observer (a RSSSF não tem o 2º nível de 2020); 2021 pela tabela revisada.
- Tabela de 2016 com saldo absurdo do Vaitele-Uta B (17-5) e uma derrota a mais (provável W.O. duplo); a de 2014/15 tem 12 clubes com 10 jogos cada.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sam-2.md`):

- SAM2-005 (baixa) C datas (2 jogos no mesmo dia) — 2010/11: RSSSF samoa2011 (linhas 269-529): as datas são as da página, rodada a rodada (ex.: "Round 1 [Sep 1] Vaiala 0-0 Faatoia United" e "Round 2 [Sep 1] Faatoia United 0-0 Lupe o le Soaga"). Não há 2ª fonte dos jogos | SUGESTÃO

## 10. Arquivos e comandos

Código em `coleta/sam-2/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Segunda Divisão Samoana (sam-2): o 2º nível de Upolu, a ilha da capital, logo abaixo da liga nacional (sam-1), com acesso |

- Fontes baixadas: `data/coleta/sam-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/sam-2/pacote/`; relatório: `docs/coleta/sam-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sam-2/importar.py
python coleta/sam-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py sam-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

