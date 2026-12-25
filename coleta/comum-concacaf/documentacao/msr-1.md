# Campeonato Montserratense (`msr-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/msr-1/pacote/`, do código `coleta/msr-1/` e do relatório `docs/coleta/msr-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 9, de 1974 a 2016; 7 sem jogos.
- **Jogos:** 3 (3 com placar); **gols:** 14; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 7; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 8 edições; **tabelas publicadas guardadas para conferência:** 9 linhas.
- **No banco:** ainda não; **último commit do pacote:** d7f51b4da.
- **Observação da competição:** 1ª divisão de Montserrat, uma edição por título conhecido da lista de campeões da RSSSF (8 títulos de 1974 a 2016), e 1996/97, abandonado depois da erupção do vulcão Soufrière Hills. Só 2000 e 2001 têm a tabela final; os outros anos quase só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Montserrat (msr-1), uma por título, como na lista de campeões da RSSSF
(tablesm/montserratchamp.html, 8 títulos conhecidos de 1974 a 2016). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A):

- os 8 títulos e 1996/97 (a Carib Football League, abandonada depois da erupção do vulcão Soufrière Hills, com 2 jogos e sem
  campeão);
- 2000 e 2001 com a tabela final da página; 2002/03 com um jogo e o topo da tabela; os outros só com o campeão; "not known",
  "no championship" e "not contested" (2018) sem edição.
```

**Edições:** 9, uma por título conhecido, como a lista de campeões da RSSSF (`montserratchamp.html`, 8 títulos de 1974 a 2016; os anos "not known", "no championship" e "not contested" sem edição), e 1996/97, abandonado depois da erupção do vulcão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A).

**Clubes:** nomes e identidades no começo de `coleta/msr-1/clubes_msr.py` (o Police de 1974 separado do Royal Montserrat Police Force, como a RSSSF conta; Ideal SC = Ideal Boys = Ideal Printers).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (9): 1974, 1975, 1995/96, 1996/97, 2000, 2001, 2002/03, 2004, 2016.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 2): 1996/97, 2002/03.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 2 | 2 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 4 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1 | 0 | — | — | — | — | — | — | — | — |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1974 a 1995/96: 0 clubes
- 1996/97 a 2000: 4 clubes
- 2001: 5 clubes
- 2002/03: 2 clubes
- 2004 a 2016: 0 clubes

**Pontos por vitória:**

- 1974 a 1975: 2
- 1995/96 a 2016: 3

**Nome oficial:**

- 1974 a 2016: Campeonato de Montserrat <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1974 a 1995/96: só o campeão
- 1996/97: jogos incompletos; pontos corridos
- 2000 a 2001: sem jogos (só a tabela final)
- 2002/03: jogos incompletos; pontos corridos
- 2004 a 2016: só o campeão

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 6 edições
- RSSSF: 2 edições

**Observações das edições:**

- 1974: só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada
- 1995/96: só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: jogos incompletos: a página da RSSSF tem só 2 jogos; campeonato abandonado depois da erupção do vulcão Soufrière Hills (lista da RSSSF: "abandoned"), sem título
- 2000: só a tabela final da página (montserrat00), sem os jogos
- 2001: só a tabela final da página (montserrat01), sem os jogos
- 2002/03: jogos incompletos: a página da RSSSF tem só o jogo da fase final e o topo da tabela
- 2004: só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada
- 2016: só o campeão (lista da RSSSF, montserratchamp.html): a RSSSF não tem os jogos desta temporada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Royal Montserrat Police Force: 5
- Police (Montserrat): 1
- Bata Falcons: 1
- Ideal SC: 1
- Sem campeão: 1996/97

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1974 | Police (Montserrat) | — |
| 1975 | Bata Falcons | — |
| 1995/96 | Royal Montserrat Police Force | — |
| 1996/97 | — | — |
| 2000 | Royal Montserrat Police Force | Ideal SC |
| 2001 | Royal Montserrat Police Force | Ideal SC |
| 2002/03 | Royal Montserrat Police Force | Ideal SC |
| 2004 | Ideal SC | — |
| 2016 | Royal Montserrat Police Force | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/msr-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 2)

- **1996/97:** a Carib Football League, abandonada depois da erupção do vulcão Soufrière Hills: a página tem 2 jogos e os participantes (um deles "N.N."); o torneio de 1º de setembro de 1996, no começo da página, é outro
- **2002/03:** a página tem o jogo da fase final (Police 1-1 Ideal) e o topo da tabela (com o saldo, sem os gols): campeão Royal Montserrat Police Force e vice Ideal SC

### Identidade dos clubes

Regras em `coleta/msr-1/clubes_msr.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Montserrat: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesm/montserratchamp.html, em data/coleta/msr-1/rsssf/) e as páginas das temporadas:
- como a RSSSF conta: o "Police" campeão de 1974 separado do Royal Montserrat Police Force (5 títulos de 1995/96 a 2016); o
  Royal Montserrat Police Force = "Police FC" = "Police" das páginas de 1996/97 em diante;
- pelas páginas: Ideal SC = Ideal Boys SC = Ideal Printers ("Ideal Printers (formerly Ideal Boys SC) (Ideal SC)", 2002/03);
  Montserrat Volcano Observatory Tremors = MVO Tremors = Tremors; Seventh Day Adventists Trendsetters = Trendsetters;
- homônimo de clube do banco leva o país: Police (Montserrat).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (7) e com parte dos jogos (2):** 2000 e 2001 só a tabela final; 1996/97 e 2002/03 com um ou dois jogos; os outros só o campeão.
- **Edições sem jogos** (7): 1974, 1975, 1995/96, 2000, 2001, 2004, 2016.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Só 8 títulos conhecidos (1974 a 2016) e 1996/97 abandonado; 2000 e 2001 com a tabela final, 2002/03 com um jogo e o topo da tabela, o resto só com o campeão. Fonte que resolveria: a MFA (Montserrat Football Association) ou o Montserrat Reporter da época.
- Identidades como a RSSSF: o Police de 1974 separado do Royal Montserrat Police Force; Ideal SC = Ideal Boys = Ideal Printers.
- A ESPN não cobre a liga; o ogol não tem a liga (sem escudos pelo ogol).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/msr-1.md`):

- MSR1-001 (baixa) D artilheiros — 2001; 2002/03: D-75: a Wikipédia en (Montserrat Championship, "Topscorers") dá os mesmos dois, mas cita montserrat00 e montserrat02 da RSSSF: é a mesma fonte | SUGESTÃO: tirar até haver 2ª fonte (ou nota "uma fonte"); fonte: https://en

## 10. Arquivos e comandos

Código em `coleta/msr-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Montserrat para data/coleta/msr-1/rsssf/: a lista de campeões |
| `clubes_msr.py` | Identidade dos clubes da 1ª divisão de Montserrat: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Montserrat (msr-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Montserrat, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Montserrat e grava o pacote em data/coleta/msr-1/pacote/ e o relatório em docs/coleta/msr-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Montserrat nas páginas da RSSSF (data/coleta/msr-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/msr-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`.
- Pacote: `data/coleta/msr-1/pacote/`; relatório: `docs/coleta/msr-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/msr-1/baixar_rsssf.py
python coleta/msr-1/importar.py
python coleta/msr-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py msr-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

