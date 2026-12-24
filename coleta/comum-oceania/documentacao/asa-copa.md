# FFAS President's Cup (`asa-copa`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/asa-copa/pacote/`, do código `coleta/asa-copa/` e do relatório `docs/coleta/asa-copa.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 4, de 2010 a 2014; 0 sem jogos.
- **Jogos:** 17 (17 com placar); **gols:** 90; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 16; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 4 edições; **tabelas publicadas guardadas para conferência:** 0 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** A copa em mata-mata da federação da Samoa Americana (FFAS): 2010, 2012, 2013 e 2014. A de 2010 completa; das outras, só a final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
FFAS President's Cup (asa-copa): a copa em mata-mata da federação da Samoa Americana, criada em 2010 ("American Samoa's
premier knockout tournament", Wikipédia); houve em 2010, 2012, 2013 e 2014 (não em 2011; nenhuma depois de 2014). Grava o
pacote em data/coleta/asa-copa/pacote/ e o relatório em docs/coleta/asa-copa.md.

Escopo aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo: as 4 edições; 2010 completa (RSSSF); 2012 e 2013
só a final (RSSSF); 2014 só a final, pelo site da federação (ffas.as, archives-557: Utulei Youth 2-1 Lion Heart no Pago
Park; o dia fica vazio, porque a FFAS diz "sábado, 28/11" e o sábado foi 29/11). Fora: o "Shield" / "National Cup" (troféu
de desafio dentro da liga, na asa-1), as Samoa Cups de 2002 e 2004 (convites com clubes das duas Samoas) e a President's
Cup feminina (7 contra 7). Clubes: os da asa-1 (coleta/asa-1/clubes_asa.py; "Lion Heart A" = Lion Heart).

Fontes: RSSSF (amsamoacuphist; amsamoa2010, 2012, 2013), FFAS (2014) e Wikipédia ("FFAS President's Cup": as finais batem).
Classificação calculada só em 2010 (fase alcançada; depois pontos, 3 por vitória, saldo e gols pró).

Uso: python coleta/asa-copa/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 0.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (4): 2010, 2012, 2013, 2014.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 4 | 17 | 100% | 0% | 0% | 53% | 12% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2010: 15 clubes
- 2012 a 2014: sem a informação (só o campeão ou só a final)

**Pontos por vitória:**

- 2010 a 2014: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 2010 a 2014: FFAS President's Cup <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2010: mata-mata, a partir de: 1ª fase
- 2012 a 2014: só a final

**Fases e grupos de cada edição com mais de uma fase:**

- 2010: 1ª fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 4 edições

**Observações das edições:**

- 2010: mata-mata com 15 clubes (1ª fase, quartas, semifinais e final, no Kananafou)
- 2012: a RSSSF tem só a final; houve uma fase de grupos antes (Samoa News), sem os resultados
- 2013: a RSSSF tem só a final
- 2014: 3 grupos de 4 (1ª e 2ª divisões juntas, com a seleção sub-17 como convidada, sem valer), sorteio e final; só a final, pelo site da federação

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Vailoatai Youth: 1
- Taputimu Youth: 1
- FC SKBC: 1
- Utulei Youth: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2010 | Vailoatai Youth | Lion Heart |
| 2012 | Taputimu Youth | Lion Heart |
| 2013 | FC SKBC | Taputimu Youth |
| 2014 | Utulei Youth | Lion Heart |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/asa-copa/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/asa-1/clubes_asa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Samoa Americana (asa-1): todos de Tutuila (a ilha principal); cada grafia da RSSSF vira um
clube, com a vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- times B (e "2") são clubes separados: Pago Youth B, Lion Heart B, Atu'u Broncos B, Vaiala Tongan B, Tafuna Jets B
  ("Tafuna Jets 2" em 2007, "Tafuna Jets B" em 2010); o time A fica com o nome do clube ("Pago Youth A" = Pago Youth);
- "Konica" ganha o país entre parênteses ("Konica (Samoa Americana)", o Konica FC campeão de 2007), porque há um Konica
  em Samoa (sam-1); o Konica Machine (campeão de 1999; "Konica" em 2000 e 2005, "Konika Machine" em 1996/97) e o Konica
  Airbase (2007) são outros clubes, como na lista de campeões da RSSSF (que conta Konica FC e Konica Machine FC à parte);
- "PanSa" = PanSa Soccer Club = PanSa SC = Pansa Men's = PanSa East; "Pago Youth" = Pago Youth A = Pago Pago Youth
  (2004/05); "Fagatogo" (2008) = Fagatogo Blue; "Fagasa Youth" = Fagasa CCCAS Youth; o Tupulaga Fagasa (2024, novo na
  liga pela RSSSF) é outro clube; "Utulei" (2002) = Utulei Youth; "Kiwi Soccers" (Faga'alu) não é o Kiwi de Samoa;
- o "Pago Boys" do ogol de 2013 é o Pago Youth B da RSSSF (mesmos jogos); o Pago Boys de 1996/97 é anterior ao Pago Youth
  (fundado em 2002) e fica como outro clube.

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A FFAS President's Cup: 2010 (completa), 2012 e 2013 (só a final, RSSSF) e 2014 (só a final, pelo site da FFAS; sem data). Não houve em 2011 nem depois de 2014. Clubes = os da asa-1.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/asa-copa.md`):

- ASAC-001 (baixa) C data (final) — 2014: Samoa News, 05/12/2014, "Utulei Youth wins President's Cup in 2-1 thriller" (FFAS Media): o texto repete "Saturday, Nov. 28", mas as duas legendas das fotos dizem "on Saturday, November 29, 2014 at Pago Park Soccer Stadi
- ASAC-002 (baixa) C estádio e autores (final) — 2013: Samoa News 17/12/2013, "FC SKBC wins thrilling President's Cup final" (FFAS Media): 3-2 em 14/12 no Pago Park Soccer Stadium; Gun Kang fez os 3 gols do SKBC, todos de pênalti (o Taputimu empatou 2-2 antes do intervalo); 

## 10. Arquivos e comandos

Código em `coleta/asa-copa/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | FFAS President's Cup (asa-copa): a copa em mata-mata da federação da Samoa Americana, criada em 2010 ("American Samoa's |

- Fontes baixadas: `data/coleta/asa-copa/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/asa-copa/pacote/`; relatório: `docs/coleta/asa-copa.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/asa-copa/importar.py
python coleta/asa-copa/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py asa-copa <scratchpad>
python coleta/comum-oceania/documentar.py
```

