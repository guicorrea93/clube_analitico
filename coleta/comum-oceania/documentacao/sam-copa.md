# Copa de Samoa (`sam-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/sam-copa/pacote/`, do código `coleta/sam-copa/` e do relatório `docs/coleta/sam-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 9, de 1997 a 2014; 3 sem jogos.
- **Jogos:** 58 (48 com placar); **gols:** 211; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 22; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 8 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** As copas de clubes em mata-mata da federação de Samoa, que nunca teve uma copa contínua: a Cup de 1997 a 1999, a FA Cup de 2002, a National Cup de 2005 (campeão desconhecido) e a Samoa Cup de 2009/10 a 2014. Quase só finais, salvo 2005 e 2009/10.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Copa de Samoa (sam-copa): as copas de clubes em mata-mata da federação de Samoa, que nunca teve uma copa contínua: a Cup
de 1997 a 1999, a FA Cup de 2002, a National Cup de 2005 e a Samoa Cup de 2009/10, 2010/11, 2012/13 e 2014. Grava o pacote
em data/coleta/sam-copa/pacote/ e o relatório em docs/coleta/sam-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: essas 9 edições (pela lista de copas da RSSSF,
samoacuphist, e pelas páginas de temporada); 2005 sem campeão conhecido (D-31: sem campeão, com os jogos); 1998, 2002 e
2014 só com o campeão. Ficam para a fase 4 o Champ of Champs (2000-2008: grupos e mata-mata, clubes de todos os níveis;
a RSSSF o lista como copa de 2000 a 2003). Fora: a "Samoa Cup" de 2018 e a de junho de 2011 (seleções de zonas), as Samoa
Cups de 2002 e 2004 (convites com a Samoa Americana), os escudos (Challenge Shield, GM Bakery, President's Cup) e, em
2009/10, a Plate e a Bowl (consolação). Clubes: os da sam-1 (coleta/sam-1/clubes_sam.py).

Fontes: RSSSF (samoacuphist; samoa97, samoa99, samoa05, samoa2010, samoa2011, samoa2013) e a federação (footballsamoa.ws:
as finais de 2010 e 2013). Classificação calculada (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/sam-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (9): 1997, 1998, 1999, 2002, 2005, 2009/10, 2010/11, 2012/13, 2014.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 3 | 9 | 11% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 3 | 47 | 91% | 0% | 60% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 3 | 2 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1997 a 1998: sem a informação (só o campeão ou só a final)
- 1999: 9 clubes
- 2002: sem a informação (só o campeão ou só a final)
- 2005: 18 clubes
- 2009/10: 12 clubes
- 2010/11 a 2014: sem a informação (só o campeão ou só a final)

**Pontos por vitória:**

- 1997 a 2005: não se aplica (mata-mata ou sem tabela)
- 2009/10: 3
- 2010/11 a 2014: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1997 a 1999: Cup <ano>
- 2002: FA Cup <ano>
- 2005: National Cup <ano>
- 2009/10 a 2014: Samoa Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1997: só a final
- 1998: só o campeão (lista da RSSSF)
- 1999: jogos incompletos: mata-mata, a partir de: 1ª fase
- 2002: só o campeão (lista da RSSSF)
- 2005: jogos incompletos: mata-mata, a partir de: 1ª fase
- 2009/10: grupos e mata-mata, a partir de: fase de grupos
- 2010/11 a 2012/13: só a final
- 2014: só o campeão (lista da RSSSF)

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: 1ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: 1ª fase (mata_mata, jogo_unico); 2ª fase (mata_mata, jogo_unico); Fase intermediária (mata_mata, jogo_unico)
- 2009/10: Fase de grupos (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 5 edições
- só o campeão: 3 edições

**Observações das edições:**

- 1997: a RSSSF tem só a final (abandonada; taça dada ao Kiwi)
- 1998: só o campeão (lista da RSSSF)
- 1999: a RSSSF tem um jogo da 1ª fase ("other results unknown"), as quartas e a final só com o vencedor
- 2002: a FA Cup de 2002, só o campeão ("FA Cup Winners 2002: Strickland Brothers Lepea")
- 2005: sem campeão conhecido (D-31): a RSSSF lista os semifinalistas (Konica, Lupe ole Soaga, Fa'atoia, AST Central United) e a "Grand Final" de 24/09 sem resultado
- 2009/10: dois grupos de 6 (os 12 da liga), semifinais e final; a Plate e a Bowl (consolação) ficam de fora; no grupo B o Central United e o USP foram excluídos depois da 3ª rodada (os resultados valem para os adversários)
- 2010/11: a RSSSF tem só a final
- 2012/13: a RSSSF tem só a final (a federação confirma: footballsamoa.ws, archives-383)
- 2014: só o campeão (lista da RSSSF)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Kiwi: 3
- Moaula United: 2
- Togafuafua: 1
- Lepea: 1
- Lupe ole Soaga: 1
- Sem campeão: 2005

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1997 | Kiwi | Vaivase-Tai |
| 1998 | Togafuafua | — |
| 1999 | Moaula United | Moata'a |
| 2002 | Lepea | — |
| 2005 | — | — |
| 2009/10 | Kiwi | Moaula United |
| 2010/11 | Moaula United | Kiwi |
| 2012/13 | Lupe ole Soaga | Kiwi |
| 2014 | Kiwi | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sam-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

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

- **Edições sem jogos** (3): 1998, 2002, 2014.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- As copas de clubes em mata-mata da federação (Samoa nunca teve uma contínua): Cup 1997-1999, FA Cup 2002, National Cup 2005 (sem campeão conhecido) e Samoa Cup 2009/10, 2010/11, 2012/13 e 2014; o Champ of Champs (2000-2008) fica para a fase 4.
- Quase só finais (1998, 2002 e 2014 só o campeão); 2005 e 2009/10 com mais jogos (2009/10: grupos, semifinais e final; a Plate e a Bowl de consolação fora). Clubes da sam-1 e 2 novos (Mynas Aele, EFKS Sinamoga).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sam-copa.md`):

- SAMC-001 (baixa) C W.O. (texto) — 1999: RSSSF samoa99: "Moataa bt Faatoia", "Vaitoloa lt Maagao", "Vaivase-tai bt Sogi", "Toafuafua lt Moaula", "Final [Dec 8] Moataa lt Moaula": vitória sem placar conhecido, jogo disputado (os W.O. de verdade, "w/o" de 2005, e
- SAMC-002 (baixa) B classificação (edições só com o campeão) — 1998; 2002; 2014: regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha; a tuv-copa faz assim | SUGESTÃO: uma linha (o campeão) em 1998, 2002 e 2014; fonte: data/coleta/tuv-copa/pacote/classificacao_final.csv; 

## 10. Arquivos e comandos

Código em `coleta/sam-copa/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Copa de Samoa (sam-copa): as copas de clubes em mata-mata da federação de Samoa, que nunca teve uma copa contínua: a Cup |

- Fontes baixadas: `data/coleta/sam-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/sam-copa/pacote/`; relatório: `docs/coleta/sam-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sam-copa/importar.py
python coleta/sam-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py sam-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

