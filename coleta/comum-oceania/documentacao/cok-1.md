# Campeonato Cookense (`cok-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/cok-1/pacote/`, do código `coleta/cok-1/` e do relatório `docs/coleta/cok-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1950 a 2026; 25 sem jogos.
- **Jogos:** 817 (815 com placar); **gols:** 3679; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 11; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 53 edições; **tabelas publicadas guardadas para conferência:** 129 linhas.
- **No banco:** sim; **último commit do pacote:** fe0dc4e07.
- **Observação da competição:** 1ª divisão das Ilhas Cook: a Round Cup, a liga de clubes de Rarotonga (a ilha principal; as outras ilhas têm ligas próprias), uma edição por título, como na lista de campeões da RSSSF. A federação reconhece os títulos de 1992 em diante; 1950-1991 entram como não oficiais, só com o campeão (1984 com a tabela e o mata-mata). Jogos completos de 2009 a 2026; de 1998/99 a 2008, só parte.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão das Ilhas Cook (cok-1): a Round Cup, a liga de clubes de Rarotonga (a ilha principal), uma edição
por título, como na lista de campeões da RSSSF (cookchamp.html, "Rarotonga club championship"). Escopo aprovado pelo
Guilherme em 02/12/2026, depois de pesquisa a fundo:
- é a única liga masculina que a federação (CIFA) reconhece; as ligas das outras ilhas, o campeonato de distritos e ilhas de
  2018 (seleções), a 2ª divisão, a liga feminina e os torneios de pré-temporada ficam de fora; a copa fica para a fase 2;
- 1950 a 2026, com 1950-1991 marcados como não oficiais (a CIFA e a Wikipédia só reconhecem os títulos de 1992 em diante);
  anos sem campeão conhecido (1951-1970, 1986, 1988-1990) não entram;
- jogos completos de 2009 a 2026; de 1998/99 a 2008 só parte dos jogos; 1984 com a tabela e o mata-mata; o resto só o
  campeão;
- 1999 = Avatiu (RSSSF, artigo da temporada na Wikipédia e ogol; a lista da CIFA e a da Wikipédia dão Tupapa).

Os arquivos da RSSSF de 1999 a 2006 têm o nome do ano seguinte (cook00 = 1999, cook01 = 2000 ... cook06 = 2005, cook06a =
2006); cook09 = 2009; de 2010 em diante, cookAAAA. Pontuação 3-1-0 (1984: 2-1-0, pela tabela).

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2026.
- **Edições sem tabela para conferir** (35): 1950, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1987, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998/99, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008.
- **Edições com menos jogos que o esperado:** 2026 (37 de 45).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 7 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 4 | 25% | 0% | 50% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 94 | 82% | 0% | 82% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 426 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 290 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1950 a 1983: 1 clubes
- 1984: 7 clubes
- 1985 a 1997: 1 clubes
- 1998/99: 5 clubes
- 1999: 2 clubes
- 2000: 10 clubes
- 2001: 7 clubes
- 2002: 2 clubes
- 2003: 1 clubes
- 2004: 7 clubes
- 2005: 3 clubes
- 2006: 6 clubes
- 2007 a 2017: 7 clubes
- 2018 a 2026: 6 clubes

**Pontos por vitória:**

- 1950 a 1983: não se aplica (mata-mata ou sem tabela)
- 1984: 2
- 1985 a 1997: não se aplica (mata-mata ou sem tabela)
- 1998/99: 3
- 1999: não se aplica (mata-mata ou sem tabela)
- 2000 a 2002: 3
- 2003: não se aplica (mata-mata ou sem tabela)
- 2004 a 2026: 3

**Nome oficial:**

- 1950 a 2026: Round Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1950 a 1983: só o campeão (sem jogos nem tabela)
- 1984: jogos incompletos: fase regular (7 clubes) + semifinais + final; 2 pontos por vitória, 1 por empate e 0 por derrota
- 1985 a 1997: só o campeão (sem jogos nem tabela)
- 1998/99: jogos incompletos: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 1999: só o campeão (sem jogos nem tabela)
- 2000 a 2002: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2003: só o campeão (sem jogos nem tabela)
- 2004 a 2008: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2009 a 2017: pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2018 a 2026: pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 1984: Fase regular (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 33 edições
- RSSSF: 20 edições

**Observações das edições:**

- 1950: só o campeão na RSSSF
- 1971: só o campeão na RSSSF
- 1972: só o campeão na RSSSF
- 1973: só o campeão na RSSSF
- 1974: só o campeão na RSSSF
- 1975: só o campeão na RSSSF
- 1976: só o campeão na RSSSF
- 1977: só o campeão na RSSSF
- 1978: só o campeão na RSSSF
- 1979: só o campeão na RSSSF
- 1980: só o campeão na RSSSF
- 1981: só o campeão na RSSSF
- 1982: só o campeão na RSSSF
- 1983: só o campeão na RSSSF
- 1984: liga dos 7 clubes e mata-mata dos 4 primeiros; o campeão saiu da final; a RSSSF só tem a tabela da liga e o mata-mata
- 1985: só o campeão na RSSSF
- 1987: só o campeão na RSSSF
- 1991: só o campeão na RSSSF
- 1992: só o campeão na RSSSF
- 1993: só o campeão na RSSSF
- 1994: só o campeão na RSSSF
- 1995: só o campeão na RSSSF
- 1996: só o campeão na RSSSF
- 1997: só o campeão na RSSSF
- 1998/99: 5 clubes, turno único (jogos em janeiro de 1999); a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 1999: vice Nikao Sokattak
- 2000: jogaram também os times B de Nikao, Avatiu e Arorangi; a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2001: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2002: "Edgewater Resort Cup" (patrocínio); a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2003: só o campeão na RSSSF
- 2004: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2005: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2006: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2007: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2008: a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada)
- 2009: turno único (temporada começou tarde)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Tupapa Maraerenga: 20
- Titikaveka: 14
- Nikao Sokattak: 8
- Avatiu: 6
- Puaikura: 4
- PTC Coconuts: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1950 | Titikaveka | — |
| 1971 | Titikaveka | — |
| 1972 | Titikaveka | — |
| 1973 | Titikaveka | — |
| 1974 | Titikaveka | — |
| 1975 | Titikaveka | — |
| 1976 | Titikaveka | — |
| 1977 | Titikaveka | — |
| 1978 | Titikaveka | — |
| 1979 | Titikaveka | — |
| 1980 | Avatiu | — |
| 1981 | Titikaveka | — |
| 1982 | Titikaveka | — |
| 1983 | Titikaveka | — |
| 1984 | Titikaveka | Puaikura |
| 1985 | Puaikura | — |
| 1987 | Puaikura | — |
| 1991 | Avatiu | — |
| 1992 | Tupapa Maraerenga | — |
| 1993 | Avatiu | — |
| 1994 | Avatiu | — |
| 1995 | PTC Coconuts | — |
| 1996 | Avatiu | — |
| 1997 | Tupapa Maraerenga | — |
| 1998/99 | Tupapa Maraerenga | Avatiu |
| 1999 | Avatiu | Nikao Sokattak |
| 2000 | Nikao Sokattak | — |
| 2001 | Tupapa Maraerenga | — |
| 2002 | Tupapa Maraerenga | — |
| 2003 | Tupapa Maraerenga | — |
| 2004 | Nikao Sokattak | — |
| 2005 | Nikao Sokattak | — |
| 2006 | Nikao Sokattak | — |
| 2007 | Tupapa Maraerenga | — |
| 2008 | Nikao Sokattak | — |
| 2009 | Nikao Sokattak | Tupapa Maraerenga |
| 2010 | Tupapa Maraerenga | Nikao Sokattak |
| 2011 | Tupapa Maraerenga | Nikao Sokattak |
| 2012 | Tupapa Maraerenga | Nikao Sokattak |
| 2013 | Puaikura | Tupapa Maraerenga |
| 2014 | Tupapa Maraerenga | Puaikura |
| 2015 | Tupapa Maraerenga | Titikaveka |
| 2016 | Puaikura | Tupapa Maraerenga |
| 2017 | Tupapa Maraerenga | Nikao Sokattak |
| 2018 | Tupapa Maraerenga | Nikao Sokattak |
| 2019 | Tupapa Maraerenga | Nikao Sokattak |
| 2020 | Tupapa Maraerenga | Nikao Sokattak |
| 2021 | Nikao Sokattak | Tupapa Maraerenga |
| 2022 | Tupapa Maraerenga | Nikao Sokattak |
| 2023 | Tupapa Maraerenga | Nikao Sokattak |
| 2024 | Tupapa Maraerenga | Matavera |
| 2025 | Tupapa Maraerenga | Nikao Sokattak |
| 2026 | Nikao Sokattak | Tupapa Maraerenga |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cok-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **cook2012 · 62:** ({'gm': 1, 'gv': 5, 'especial': 'wo_m', 'gols_contam': True}, '1-5 em campo, mas a vitória foi dada ao Arorangi (o Nikao usou jogador irregular); a tabela conta a vitória para o Arorangi e os gols de campo')
- **cook2013 · 48:** ({}, "abandonado aos 20' (chuva forte) e jogado de novo")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 3)

- **cook03 · 51:** tabela de 07/11/2002, antes do fim da liga (não dá a classificação final)
- **cook06a · 62:** tabela de 2006 "based on known results" (faltam jogos; não dá a classificação final)
- **cook08 · 42:** tabela do começo de 2008 ("probably missing round 2"; não dá a classificação final)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2026:** 8 jogos estão na página só como vitória ou derrota, sem placar ("bt", "lt"), e ficam de fora dos jogos; a tabela é a "Reported Final Table" (oficial), que os conta, e a própria página avisa que o saldo total dá +1 (pelos resultados conhecidos, o Avatiu sofreu 25 gols, e não 24)

### Identidade dos clubes

Regras em `coleta/cok-1/clubes_cok.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes das Ilhas Cook (cok-1): todos de Rarotonga; cada grafia da RSSSF vira um clube, com a vila (cidade)
e a ilha (região).

Decisões aprovadas pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol, federação):
- "Puaikura" = Arorangi FC (renomeado em 2013; a RSSSF soma os títulos: "Puaikura FC [includes Arorangi FC]"; em 2001 a
  página usa os dois nomes);
- "Nikao Sokattak" (Nikao, Sokattack, Sokattack Nikao, Nikao Sokattack);
- "Tupapa Maraerenga" (Tupapa, Tupapa FC);
- "Matavera" = Matavera-Ngatangiia (o nome desde 2019; mesmo código no ogol);
- Avatiu, Takuvaine, Titikaveka; "PTC Coconuts" (campeão de 1995) é clube à parte;
- times B: em 2000 a liga teve times A e B de Nikao, Avatiu e Arorangi; os A são o próprio clube, e os B entram como clubes à
  parte, só nesse ano ("Nikao Sokattak B", "Avatiu B", "Puaikura B").

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (25): 1950, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1987, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1999, 2003.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1950-1997 (menos 1984), 1999 e 2003 só com o campeão; 1951-1970, 1986 e 1988-1990 sem campeão conhecido (não entram); 1998/99 a 2008 com parte dos jogos.
- 1950-1991 não oficiais (a federação só reconhece os títulos de 1992 em diante).
- 1999: Avatiu pela RSSSF, pelo artigo da temporada na Wikipédia e pelo ogol; a lista da federação e a da Wikipédia dão Tupapa Maraerenga.
- Jogos sem placar na página em 2017, 2023 e 2026 (8 em 2026).
- Autores dos gols quase nenhum; artilheiros, cartões, estádio e público não coletados.

## 10. Arquivos e comandos

Código em `coleta/cok-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_ogol.py` | Baixa os calendários do ogol da liga das Ilhas Cook ("Liga Ilhas Cook", competição 1691) para data/cache/ogol-cok-1/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF das Ilhas Cook para data/coleta/cok-1/rsssf/ (lista de campeões, lista de copas e as páginas |
| `baixar_wikipedia.py` | Baixa o wikitexto da página "Cook Islands Round Cup" da Wikipédia em inglês (lista de campeões) para |
| `clubes_cok.py` | Identidade dos clubes das Ilhas Cook (cok-1): todos de Rarotonga; cada grafia da RSSSF vira um clube, com a vila (cidade) |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão das Ilhas Cook (cok-1): a Round Cup, a liga de clubes de Rarotonga (a ilha principal), uma edição |
| `explicacoes.py` | Correções e decisões da coleta das Ilhas Cook (cok-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão das Ilhas Cook (a Round Cup de Rarotonga) e grava o pacote em data/coleta/cok-1/pacote/ |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/cok-1/rsssf/), trecho a trecho (edicoes.py), |

- Fontes baixadas: `data/coleta/cok-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-cok-1/`.
- Pacote: `data/coleta/cok-1/pacote/`; relatório: `docs/coleta/cok-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cok-1/baixar_ogol.py
python coleta/cok-1/baixar_rsssf.py
python coleta/cok-1/baixar_wikipedia.py
python coleta/cok-1/importar.py
python coleta/cok-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py cok-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

