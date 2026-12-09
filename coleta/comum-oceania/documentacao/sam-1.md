# Campeonato Samoano (`sam-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/sam-1/pacote/`, do código `coleta/sam-1/` e do relatório `docs/coleta/sam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 36, de 1979 a 2026; 13 sem jogos.
- **Jogos:** 1451 (1440 com placar); **gols:** 7306; **gols com autor:** 23 (0%); **cartões:** 0.
- **Clubes:** 41; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 36 edições; **tabelas publicadas guardadas para conferência:** 249 linhas.
- **No banco:** ainda não; **último commit do pacote:** 50978005.
- **Observação da competição:** 1ª divisão de Samoa: a Samoa National League (a liga de Upolu, a ilha da capital; Upolu Premier League desde 2014/15), de 1979 a 2026, uma edição por título, como na lista de campeões da RSSSF (1986-1996 sem campeão conhecido). Até 2008 quase só o campeão ou parte dos jogos; jogos completos em 2004, 2009/10, 2010/11 e de 2018 em diante.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Samoa (sam-1): a Samoa National League (a liga de Upolu, a ilha da capital; "Upolu Premier
League" desde 2014/15), uma edição por título, como na lista de campeões da RSSSF (samoachamp.html). Escopo aprovado pelo
Guilherme em 02/12/2026, depois de pesquisa a fundo:
- 1979 a 2026; 1986-1996 sem campeão conhecido (não entram); fora a liga de Savai'i, as copas (fase 2), a 2ª divisão, a
  liga feminina e os torneios entre ilhas;
- campeões pela lista da RSSSF (bate com a Wikipédia): 1997-1999 pelo playoff entre campeões ("Championship of
  Champions"); 2000 Titavi (combinado de elite); 2001 Sogi (líder da liga; o Lepea ganhou o playoff); 2003 Lepea (a ANZ
  Cup; a Premier League/GM Bakery foi do Sogi); 2006 e 2007 pela final do playoff; 2019 Lupe ole Soaga (temporada
  interrompida pelo sarampo); 2024 Vaipuna (tabela somada de todas as fases; o Lupe ganhou o mata-mata dos 8 primeiros);
- 1981: título dividido (Vaivase-tai e SCOPA).

O nome do arquivo da RSSSF nem sempre é o ano da temporada (samoa2010 = 2009/10, samoa2023 = 2022, samoa2025 = 2024,
samoa2025a = 2025). Pontuação 2-1-0 em 1984, 1985, 1999, 2000 e 2002; 3-1-0 nos demais.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2009/10.
- **Edições sem tabela para conferir** (24): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2005, 2006, 2007, 2008, 2011/12, 2012/13, 2013/14, 2014/15, 2016, 2017.
- **Edições com menos jogos que o esperado:** 2009/10 (103 de 111).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 3 | 12 | 67% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 298 | 90% | 0% | 98% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 9 | 461 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 680 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1979 a 1980: 1 clubes
- 1981: 2 clubes
- 1982 a 1983: 1 clubes
- 1984: 12 clubes
- 1985 a 1998: 1 clubes
- 1999: 8 clubes
- 2000: 12 clubes
- 2001: 6 clubes
- 2002 a 2005: 10 clubes
- 2006: 1 clubes
- 2007: 10 clubes
- 2008: 9 clubes
- 2009/10: 12 clubes
- 2010/11: 10 clubes
- 2011/12: 1 clubes
- 2012/13: 11 clubes
- 2013/14: 1 clubes
- 2014/15 a 2025: 12 clubes
- 2026: 10 clubes

**Pontos por vitória:**

- 1979 a 1983: 
- 1984 a 1985: 2
- 1997 a 1998: 
- 1999 a 2000: 2
- 2001: 3
- 2002: 2
- 2003 a 2005: 3
- 2006: 
- 2007 a 2010/11: 3
- 2011/12: 
- 2012/13: 3
- 2013/14: 
- 2014/15 a 2026: 3

**Nome oficial:**

- 1979 a 2026: Samoa National League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1979 a 1983: só o campeão (sem jogos nem tabela)
- 1984: só a tabela final (sem jogos); 2 pontos por vitória
- 1985 a 1998: só o campeão (sem jogos nem tabela)
- 1999: jogos incompletos: grupo do título; 2 pontos por vitória, 1 por empate e 0 por derrota
- 2000: jogos incompletos: pontos corridos (1 clubes); 2 pontos por vitória, 1 por empate e 0 por derrota
- 2001: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2002: jogos incompletos: pontos corridos (2 clubes); 2 pontos por vitória, 1 por empate e 0 por derrota
- 2003: jogos incompletos: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2004: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2005: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2006: só o campeão (sem jogos nem tabela)
- 2007: jogos incompletos: pontos corridos + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2008: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2009/10: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2010/11: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2011/12: só o campeão (sem jogos nem tabela)
- 2012/13: só a tabela final (sem jogos); 3 pontos por vitória
- 2013/14: só o campeão (sem jogos nem tabela)
- 2014/15 a 2017: jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2018 a 2019: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2020: fase regular (12 clubes) + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2021 a 2023: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2024: fase regular (12 clubes) + fase de grupos (8 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2025: fase regular (12 clubes) + grupo do título (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2026: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 2007: Fase única (liga); Final (mata_mata, jogo_unico)
- 2020: Fase regular (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024: Fase regular (liga); Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025: Fase regular (liga); Grupo do título (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 20 edições
- lista de campeões da RSSSF: 16 edições

**Observações das edições:**

- 1979: só o campeão na RSSSF
- 1980: só o campeão na RSSSF
- 1981: título dividido entre Vaivase-tai e SCOPA (Samoa College Old Pupils Association)
- 1982: só o campeão na RSSSF
- 1983: só o campeão na RSSSF
- 1984: 12 clubes, turno único; só a tabela final na RSSSF
- 1985: 12 clubes, turno único; só a tabela final na RSSSF, sem os gols
- 1997: campeão do playoff entre campeões ("Champ of Champions")
- 1998: campeão do playoff entre campeões ("Championship of Champions")
- 1999: grupos Norte e Sul (sem dados) e o torneio final dos 8 primeiros ("Championship of Champions"); a RSSSF só tem parte dos jogos
- 2000: o Titavi era um combinado de elite quase igual à seleção, e jogou também a seleção sub-20; depois a liga, a "Cup Championship" (sem os dois) foi do Sogi; a RSSSF só tem parte dos jogos
- 2001: campeão o líder da liga (Sogi); o Lepea ganhou o playoff entre campeões; a RSSSF só tem parte dos jogos
- 2002: ANZ Premier League; a RSSSF só tem parte dos jogos
- 2003: a ANZ Cup, que a RSSSF e a Wikipédia contam como o título; a Premier League (GM Bakery Trophy) foi do Sogi; a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 5)
- 2004: turno único (9 rodadas)
- 2005: campeão o Tuanaimoto Breeze, o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004); a RSSSF só tem parte dos jogos
- 2006: da liga só se conhece a final do playoff entre campeões, vencida pelo Vaivase-tai (sem placar)
- 2007: campeão o vencedor da final do playoff entre campeões ("Champ of Champs"); a RSSSF só tem parte dos jogos
- 2008: a RSSSF só tem parte dos jogos
- 2009/10: Central United e USP excluídos na metade (os resultados continuaram valendo)
- 2011/12: só o campeão na RSSSF
- 2012/13: só a tabela final na RSSSF (falta um clube)
- 2013/14: só o campeão na RSSSF
- 2014/15: o Leauvaa desistiu depois de 4 jogos (o resto foi dado 0-3); a RSSSF só tem parte dos jogos com placar (as rodadas 8 a 11 só com o resultado)
- 2016: a RSSSF só tem parte dos jogos com placar (15 sem placar)
- 2017: a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 8)
- 2018: Vaimoso excluído depois de 3 ausências (o resto foi dado 0-3); Kiwi campeão pelo saldo sobre o Lupe ole Soaga
- 2019: interrompida depois de 16 rodadas pelo estado de emergência do sarampo; o líder foi declarado campeão
- 2020: turno único e mata-mata dos 8 primeiros; o Lupe ole Soaga ganhou as duas fases
- 2021: Moata'a excluído depois da 19ª rodada (o resto foi dado 0-3)
- 2023: Togafuafua e Alamagoto saíram (o resto foi dado 0-3)
- 2024: fase regular, dois grupos dos 8 primeiros e mata-mata; o Vaipuna é o campeão pela tabela somada de todas as fases (RSSSF); o Lupe ole Soaga ganhou a final, nos pênaltis; Faleasi'u, Kiwi e Sogi excluídos por W.O.
- 2025: fase regular e o turno único dos 8 primeiros; Moata'a excluído
- 2026: 10 clubes, turno e returno

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Vaivase-Tai: 7
- Kiwi: 7
- Lupe ole Soaga: 7
- Lepea: 4
- Vaipuna: 4
- Alafua: 1
- Moata'a: 1
- Titavi: 1
- Sogi: 1
- Cruz Azul (Samoa): 1
- Sinamoga: 1
- Moaula United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1979 | Vaivase-Tai | — |
| 1980 | Vaivase-Tai | — |
| 1981 | Vaivase-Tai | — |
| 1982 | Alafua | — |
| 1983 | Vaivase-Tai | — |
| 1984 | Kiwi | Lotopa |
| 1985 | Kiwi | — |
| 1997 | Kiwi | — |
| 1998 | Vaivase-Tai | — |
| 1999 | Moata'a | — |
| 2000 | Titavi | — |
| 2001 | Sogi | — |
| 2002 | Lepea | Sogi |
| 2003 | Lepea | Sinamoga |
| 2004 | Lepea | Lupe ole Soaga |
| 2005 | Lepea | — |
| 2006 | Vaivase-Tai | — |
| 2007 | Cruz Azul (Samoa) | Lepea |
| 2008 | Sinamoga | — |
| 2009/10 | Moaula United | Cruz Azul (Samoa) |
| 2010/11 | Kiwi | Moaula United |
| 2011/12 | Kiwi | — |
| 2012/13 | Lupe ole Soaga | Moaula United |
| 2013/14 | Kiwi | — |
| 2014/15 | Lupe ole Soaga | Vaimoso |
| 2016 | Lupe ole Soaga | Vaimoso |
| 2017 | Lupe ole Soaga | Lepea |
| 2018 | Kiwi | Lupe ole Soaga |
| 2019 | Lupe ole Soaga | Kiwi |
| 2020 | Lupe ole Soaga | Vaipuna |
| 2021 | Lupe ole Soaga | Vaipuna |
| 2022 | Vaivase-Tai | Vaipuna |
| 2023 | Vaipuna | Lupe ole Soaga |
| 2024 | Vaipuna | Lupe ole Soaga |
| 2025 | Vaipuna | Lupe ole Soaga |
| 2026 | Vaipuna | Lupe ole Soaga |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000: Titavi +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **samoa04 · 176:** ({'gm': 4, 'gv': 0, 'especial': ''}, 'abandonado com 4-0 para o Kiwi; o resultado ficou (a tabela o conta)')
- **samoa00 · 38:** ({'gm': 1, 'gv': 1}, "abandonado aos 45' com 1-1")
- **samoa2017 · 131:** ({'gm': 1, 'gv': 5}, 'abandonado com 1-5, faltando 20 minutos')
- **samoa2017 · 132:** ({'gm': 0, 'gv': 0}, 'abandonado com 0-0 no intervalo')

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2009/10:** 8 jogos do 2º turno estão na página só com o resultado, sem placar ("bt", "lt", "drw"); a tabela os conta e eles ficam de fora dos jogos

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

- **Edições sem jogos** (13): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1997, 1998, 2006, 2011/12, 2012/13, 2013/14.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1979-1983, 1997, 1998, 2006, 2011/12 e 2013/14 só com o campeão; 1984, 1985 e 2012/13 só a tabela; 1999-2003, 2005, 2007, 2008 e 2014/15-2017 com parte dos jogos; 1986-1996 sem campeão conhecido (não entram).
- Campeão por critério que muda: playoff entre campeões (1997-1999), líder da liga (2001), ANZ Cup (2003), final do playoff (2006, 2007), tabela somada (2024; o Lupe ole Soaga ganhou a final).
- 2005: o Tuanaimoto Breeze tratado como o Lepea (decisão do Guilherme; a RSSSF de 2005 tem dúvida e o ogol separa).
- 2026: a Wikipédia em espanhol dá o Lupe ole Soaga; vale a RSSSF (Vaipuna).
- Cidade (vila) desconhecida de vários clubes; autores dos gols só em 2004; artilheiros, cartões, estádio e público não coletados.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sam-1.md`):

- SAM1-001 (media) B classificação (excluídos) — 2009/10; 2018; 2024: RSSSF lista todos no fim da tabela com "-.": samoa2010 "Central United 11 2 0 9 20-44 6", "USP 11 0 1 10 12-42 1"; samoa2018 "Vaimoso 11 0 0 11 6-75 0 Relegated"; samoa2025 "Kiwi 11 5 0 6 21-20 15 Excluded", "Sogi 11 4 0
- SAM1-002 (media) B classificação (critério 2024) — 2024: RSSSF samoa2025: "Vaipuna reportedly overall champions based on aggregate table of all stages"; somando fase regular e grupos do Top-8: Vaipuna 46 pts (saldo +114), Vaivase-Tai 46 (+67), Lupe 39 | SUGESTÃO: classificação

## 10. Arquivos e comandos

Código em `coleta/sam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_ogol.py` | Baixa os calendários do ogol da liga de Samoa ("Liga Samoa", competição 2875) para data/cache/ogol-sam-1/ e grava o |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF de Samoa para data/coleta/sam-1/rsssf/ (lista de campeões e páginas por temporada). O nome do |
| `baixar_wikipedia.py` | Baixa o wikitexto da página "Samoa National League" da Wikipédia em inglês (lista de campeões) para |
| `clubes_sam.py` | Identidade dos clubes de Samoa (sam-1): todos de Upolu; cada grafia da RSSSF vira um clube, com a vila (cidade) e a ilha |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão de Samoa (sam-1): a Samoa National League (a liga de Upolu, a ilha da capital; "Upolu Premier |
| `explicacoes.py` | Correções e decisões da coleta de Samoa (sam-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão de Samoa (a Samoa National League, de Upolu) e grava o pacote em data/coleta/sam-1/pacote/ |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/sam-1/rsssf/), trecho a trecho (edicoes.py), |

- Fontes baixadas: `data/coleta/sam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-sam-1/`.
- Pacote: `data/coleta/sam-1/pacote/`; relatório: `docs/coleta/sam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sam-1/baixar_ogol.py
python coleta/sam-1/baixar_rsssf.py
python coleta/sam-1/baixar_wikipedia.py
python coleta/sam-1/importar.py
python coleta/sam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py sam-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

