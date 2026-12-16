# Campeonato Antiguano (`atg-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/atg-1/pacote/`, do código `coleta/atg-1/` e do relatório `docs/coleta/atg-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1961 a 2025/26; 27 sem jogos.
- **Jogos:** 2328 (2262 com placar); **gols:** 7663; **gols com autor:** 1360 (18%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 53 edições; **tabelas publicadas guardadas para conferência:** 319 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 1ª divisão de Antígua e Barbuda (Premier Division) de 1961 a 2025/26, uma edição por título da lista de campeões da RSSSF (52 títulos), e o campeonato de 2019/20, abandonado sem campeão. Até 1996/97 só o campeão (1974/75 com a tabela final); de 1997/98 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Antígua e Barbuda (atg-1), uma por título, como na lista de campeões da RSSSF
(tablesa/antigchamp.html, 52 títulos de 1961 a 2025/26). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- 1961 a 1996/97: só o campeão (a lista; as páginas de 1961, 1969/70, 1984/85, 1985/86 e 1994/95 só dizem o campeão), menos
  1974/75, com a tabela final da página (antig74). Anos "not known" e 1968 ("not awarded", sem dados) sem edição.
- 1997/98 a 2025/26: a Premier Division de cada página (as copas, a 2ª e a 3ª divisões, as ligas regionais e as
  repescagens de acesso e queda ficam de fora). 2019/20: abandonado (pandemia de covid-19), com os jogos e sem campeão.
  2020/21 e 2021/22 não houve; 2026/27, em andamento, fica de fora.
```

**Edições:** 53, uma por título, como a lista de campeões da RSSSF (`antigchamp.html`, 52 títulos de 1961 a 2025/26; os anos "not known", 1968 "not awarded" e 2020/21 e 2021/22 "not held" sem edição), e o campeonato de 2019/20, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a Premier Division (as copas, a 2ª e a 3ª divisões, as ligas regionais e as repescagens de acesso e queda ficam de fora). 2026/27, em andamento, fica de fora.

**Clubes:** nomes e identidades no começo de `coleta/atg-1/clubes_atg.py` (Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 x Liberta Black Hawks; Goldsmitty = Smitty).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1999/00, 2002/03, 2004/05, 2005/06.
- **Edições sem tabela para conferir** (32): 1961, 1962, 1967, 1969/70, 1970/71, 1971, 1972, 1973, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000/01, 2001/02, 2011/12, 2019/20.
- **Edições com menos jogos que o esperado:** 2002/03 (88 de 90), 2005/06 (91 de 90), 2006/07 (91 de 90), 2008/09 (91 de 90), 2015/16 (91 de 90), 2022/23 (144 de 143), 2023/24 (136 de 135).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 107 | 45% | 0% | 80% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 875 | 87% | 0% | 100% | 0% | 0% | 0% | 42% | 0.0 |
| 2010s | 10 | 801 | 100% | 0% | 100% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 4 | 545 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961 a 1973: 0 clubes
- 1974/75: 10 clubes
- 1975/76 a 1996/97: 0 clubes
- 1997/98 a 1999/00: 10 clubes
- 2000/01 a 2001/02: 12 clubes
- 2002/03: 10 clubes
- 2003/04 a 2004/05: 8 clubes
- 2005/06 a 2019/20: 10 clubes
- 2022/23: 16 clubes
- 2023/24: 15 clubes
- 2024/25: 14 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1961 a 1989/90: 2
- 1991/92 a 2025/26: 3

**Nome oficial:**

- 1961 a 2025/26: Campeonato de Antígua e Barbuda <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1961 a 1996/97: sem jogos (só a tabela final)
- 1997/98 a 1998/99: jogos incompletos; pontos corridos
- 1999/00: pontos corridos + mata-mata
- 2000/01 a 2001/02: jogos incompletos; pontos corridos
- 2002/03 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1999/00: Primeira fase (liga); Segunda fase (liga); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 26 edições
- RSSSF: 26 edições
- calculada: 1 edições

**Observações das edições:**

- 1961: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1962: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1967: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1969/70: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1970/71: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1971: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1974/75: só a tabela final da página (antig74), sem os jogos
- 1975/76: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1976/77: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1977/78: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1978/79: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1983: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1983/84: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1985/86: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1986/87: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1987/88: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1988/89: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1989/90: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1991/92: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1993/94: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1995/96: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2000/01: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2001/02: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2011/12: só a tabela final da página (antig2012), sem os jogos
- 2019/20: campeonato abandonado (pandemia de covid-19), sem título (lista da RSSSF: "abandoned"); a classificação é a tabela da página no momento da parada ("Table at abandonment")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Empire: 13
- Parham FC: 6
- Bassa: 5
- SAP: 4
- English Harbour: 3
- Pan Am Jets: 2
- Supa Stars: 2
- Lion Hill Spliff: 2
- Villa Lions: 2
- Liberta FC: 2
- Old Road: 2
- Hoppers: 2
- Grenades: 2
- All Saints United: 2
- Atomic: 1
- Five Islands: 1
- Liberta Black Hawks: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Atomic | — |
| 1962 | Pan Am Jets | — |
| 1967 | Pan Am Jets | — |
| 1969/70 | Empire | — |
| 1970/71 | Empire | — |
| 1971 | Empire | — |
| 1972 | Empire | — |
| 1973 | Empire | — |
| 1974/75 | Empire | Supa Stars |
| 1975/76 | Supa Stars | — |
| 1976/77 | Supa Stars | — |
| 1977/78 | Five Islands | — |
| 1978/79 | Empire | — |
| 1983 | Lion Hill Spliff | — |
| 1983/84 | Villa Lions | — |
| 1984/85 | Liberta FC | — |
| 1985/86 | Villa Lions | — |
| 1986/87 | Liberta FC | — |
| 1987/88 | Empire | — |
| 1988/89 | SAP | — |
| 1989/90 | Parham FC | — |
| 1991/92 | Empire | — |
| 1993/94 | Lion Hill Spliff | — |
| 1994/95 | English Harbour | — |
| 1995/96 | English Harbour | — |
| 1996/97 | English Harbour | — |
| 1997/98 | Empire | English Harbour |
| 1998/99 | Empire | Parham FC |
| 1999/00 | Empire | English Harbour |
| 2000/01 | Empire | Bassa |
| 2001/02 | Parham FC | Empire |
| 2002/03 | Parham FC | SAP |
| 2003/04 | Bassa | SAP |
| 2004/05 | Bassa | Hoppers |
| 2005/06 | SAP | Hoppers |
| 2006/07 | Bassa | SAP |
| 2007/08 | Bassa | Hoppers |
| 2008/09 | SAP | Hoppers |
| 2009/10 | Bassa | Old Road |
| 2010/11 | Parham FC | Hoppers |
| 2011/12 | Old Road | All Saints United |
| 2012/13 | Old Road | Hoppers |
| 2013/14 | SAP | Parham FC |
| 2014/15 | Parham FC | Hoppers |
| 2015/16 | Hoppers | Grenades |
| 2016/17 | Parham FC | Hoppers |
| 2017/18 | Hoppers | Five Islands |
| 2018/19 | Liberta Black Hawks | Hoppers |
| 2019/20 | — | — |
| 2022/23 | Grenades | All Saints United |
| 2023/24 | All Saints United | Grenades |
| 2024/25 | All Saints United | Grenades |
| 2025/26 | Grenades | All Saints United |

**Rebaixados marcados na classificação:** 53 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Empire (4), Old Road (3), Bullets (3), Jennings United (3), Potters Tigers (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004/05: Parham FC -3
- 2004/05: English Harbour -3
- 2022/23: Liberta Black Hawks -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/atg-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **antig05 · 72:** «Arnold James 4-3 (pen), Everton Gonsalves 5-3;» → «Arnold James (pen), Everton Gonsalves;»: linha de autores lida como jogo
- **antig05 · 31:** «Empire          0-3 Hoppers» → «(Empire v Hoppers: the Round 5 match, listed there)»: jogo repetido
- **antig99 · 33:** «» → «[date unknown]»: jogos sem data

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **1998/99 · antig99:40:** tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o vice, os rebaixados e os promovidos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 13)

- **1974/75:** só a tabela final da página (antig74), com os nomes dos patrocinadores (Instrade Empire, National Supastars, Seejay Hoppers...); 2 pontos por vitória
- **1997/98:** a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, que só tem os números de parte dos clubes (o English Harbour, 2º, só com os pontos)
- **1998/99:** "Partial Results": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); campeão Empire e vice Parham ("Runners-up" da página); rebaixados Attackers e Glanvilles
- **2000/01:** a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- **2001/02:** a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- **1999/00:** 1ª fase em dois grupos de cinco, com jogos entre os grupos ("inter-group"); a página dá algumas rodadas sem os gols ("[*i] w/o goals rd i": vitórias "bt"/"lt" e empates "drw"): os empates sem placar ficam de fora, e as tabelas dos grupos, que os contam, divergem (Empire, Jennings United, English Harbour e Parham)
- **1999/00:** 2ª fase ("Second Stage") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão
- **2002/03:** Freemansville x English Harbour e Bassa x Villa Lions "drw" (empates sem placar): ficam de fora, e a tabela, que os conta, diverge dos quatro clubes em um empate
- **2004/05:** o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez
- **2004/05:** Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)
- **2005/06:** a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers ("missing goals Dec 30" e placares da página que não fecham com a tabela)
- **2011/12:** só a tabela final da página (antig2012), sem os jogos
- **2019/20:** abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a "Table at abandonment"

### Identidade dos clubes

Regras em `coleta/atg-1/clubes_atg.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Antígua e Barbuda: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesa/antigchamp.html, em data/coleta/atg-1/rsssf/), a contagem de títulos e as notas dela e as tabelas das páginas (a
cidade vem delas, entre colchetes ou parênteses; sem cidade na página, fica vazia):
- como a RSSSF conta: Parham FC = Parham = J and J Construction ("Parham FC (includes J and J Construction)"); Pan Am Jets =
  Arsenal ("Arsenal renamed Pan Am Jets between 1962 and 1965"); o Liberta FC dos títulos de 1984/85 e 1986/87 é outro clube,
  separado do Liberta (Black Hawks) de hoje, fundado em 1991 ("apparently not related"): Liberta até 1990, Liberta Black Hawks
  de 1991 em diante; Empire = Realto Sports Club (o nome até 1962);
- pelas páginas: Goldsmitty = Smitty ("Goldsmitty were renamed Smitty", antig2011); Jennings Grenades (2013/14) = Grenades
  (Grenades FC, St. John's), separado do Jennings United; Potters = Potters Tigers; Villa Lions = FC Villa Lions = "Villa"
  (St. John's), separado do Aston Villa; Lion Hill = Lion Hill Spliff; Sap = SAP (Bolans); English H = English Harbour;
- 1974/75 (antig74, nomes com o patrocinador): Instrade Empire = Empire, National Supastars = Supa Stars, Seejay Hoppers =
  Hoppers, Club Caribbee Five Islands = Five Islands; os outros (Joe MiRe's United, Rolce Jets, Brother B's Pares Village, La
  Valbonne Antejets, Benjies Freeman's Village) com o nome da página, sem o patrocinador que não dá para separar;
- homônimo de clube do banco leva o país: Aston Villa, Police e West Ham (Antígua).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (27) e com parte dos jogos (4):** até 1996/97 só o campeão (1974/75 só a tabela final); 1997/98 e 1998/99 com parte dos jogos; 2011/12 só a tabela.
- **Edições sem jogos** (27): 1961, 1962, 1967, 1969/70, 1970/71, 1971, 1972, 1973, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1993/94, 1994/95, 1995/96, 1996/97, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961 a 1996/97 só o campeão (1974/75 só a tabela final); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; 2011/12 só a tabela. Fonte que resolveria: a ABFA (Antigua and Barbuda Football Association) ou o Antigua Sun / Antigua Observer da época.
- 1999/00, 2002/03, 2004/05 e 2005/06: tabelas que divergem dos jogos (empates sem placar, "drw", fora; gols que a página não fecha), explicadas. 2019/20: abandonado, sem campeão.
- Identidades (como a RSSSF): Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado do Liberta Black Hawks (1991); Goldsmitty = Smitty (o ogol junta também o Celtics de 2012/13: "Goldsmitty Celtic").
- Fora 1968 ("not awarded", sem dados) e 2026/27 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-atg-1/).

## 10. Arquivos e comandos

Código em `coleta/atg-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Antígua e Barbuda para data/coleta/atg-1/rsssf/: a lista de campeões |
| `clubes_atg.py` | Identidade dos clubes da 1ª divisão de Antígua e Barbuda: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Antígua e Barbuda (atg-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Antígua e Barbuda, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Antígua e Barbuda e grava o pacote em data/coleta/atg-1/pacote/ e o relatório em docs/coleta/atg-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Antígua e Barbuda nas páginas da RSSSF (data/coleta/atg-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/atg-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-atg-1/`.
- Pacote: `data/coleta/atg-1/pacote/`; relatório: `docs/coleta/atg-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/atg-1/baixar_rsssf.py
python coleta/atg-1/importar.py
python coleta/atg-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py atg-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

