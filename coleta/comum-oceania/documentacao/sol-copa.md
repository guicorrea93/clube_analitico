# Knockout Championship (Ilhas Salomão) (`sol-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/sol-copa/pacote/`, do código `coleta/sol-copa/` e do relatório `docs/coleta/sol-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 2, de 2011 a 2012; 0 sem jogos.
- **Jogos:** 24 (24 com placar); **gols:** 113; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 8; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 2 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** A copa nacional de clubes das Ilhas Salomão, em 2011 e 2012, entre os 8 clubes da S-League (quartas em ida e volta, semifinais, 3º lugar e final, no Lawson Tama, Honiara). Os dois títulos são do Solomon Warriors.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (2): 2011, 2012.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 2 | 24 | 100% | 0% | 0% | 100% | 100% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2011 a 2012: 8 clubes

**Pontos por vitória:**

- 2011 a 2012: 

**Nome oficial:**

- 2011 a 2012: Knockout Championship <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2011 a 2012: mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2011: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 2 edições

**Observações das edições:**

- 2011: o Solomon Warriors ganhou a vaga no playoff da Liga dos Campeões da OFC 2011 contra o Koloale, campeão da liga
- 2012: o Solomon Warriors ganhou a liga e o Knockout e foi à Liga dos Campeões da OFC 2012/13; a OFC chama a final de "final of the championship series"

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Solomon Warriors: 2

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2011 | Solomon Warriors | Koloale |
| 2012 | Solomon Warriors | Western United |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sol-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/sol-copa/clubes_sol.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```

```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Só 2011 e 2012: a única copa nacional de clubes das Ilhas Salomão (fora a Solomon Cup, de seleções provinciais).
- Sem autores dos gols, cartões e público; os clubes e a identidade deles são os da sol-1 (coleta/sol-1/clubes_sol.py).

## 10. Arquivos e comandos

Código em `coleta/sol-copa/`:

| Arquivo | O que faz |
|---|---|
| `baixar_rsssf.py` | Guarda as duas páginas da RSSSF com o Knockout Championship das Ilhas Salomão (solom2011, solom2012) em |
| `importar.py` | Knockout Championship das Ilhas Salomão (sol-copa): a copa nacional de clubes, em 2011 e 2012, entre os 8 clubes da |

- Fontes baixadas: `data/coleta/sol-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/sol-copa/pacote/`; relatório: `docs/coleta/sol-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sol-copa/baixar_rsssf.py
python coleta/sol-copa/importar.py
python coleta/sol-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py sol-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

