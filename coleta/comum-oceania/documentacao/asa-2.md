# Segunda Divisão Samoano-Americana (`asa-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/asa-2/pacote/`, do código `coleta/asa-2/` e do relatório `docs/coleta/asa-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 4, de 2012 a 2015; 0 sem jogos.
- **Jogos:** 102 (96 com placar); **gols:** 448; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 13; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 4 edições; **tabelas publicadas guardadas para conferência:** 24 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** 2ª divisão da Samoa Americana: a Division 2 da FFAS Senior League, a única que o país teve (2012 a 2015; antes e depois, uma liga só). 4 edições, pela RSSSF; 2012 e 2013 completas, com o playoff de acesso de 2013 contra o 7º da Divisão 1; 2014 e 2015 com parte dos jogos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Segunda Divisão Samoano-Americana (asa-2): a Division 2 da FFAS Senior League, a única 2ª divisão nacional que a Samoa
Americana teve (2012 a 2015; antes de 2012 e desde 2016, a FFAS National League, uma liga só). Grava o pacote em
data/coleta/asa-2/pacote/ e o relatório em docs/coleta/asa-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Samoa Americana, Tonga, Tuvalu e Kiribati"):
- as 4 edições, 2012 a 2015, todas pela RSSSF (as páginas da asa-1, copiadas para data/coleta/asa-2/rsssf/);
- 2012 e 2013 completas; 2014 e 2015 com "jogos incompletos" (2014: faltam as rodadas 7 a 9; 2015: só as rodadas 1 a 4
  e um jogo de 07/11);
- o playoff de acesso de 2013 (Vaiala Tongan 3-1 Black Roses, o 2º da Divisão 2 contra o 7º da Divisão 1, "[Dec 14?]")
  entra como fase da asa-2 ("Desempate da promoção (contra a 1ª divisão)"); o de 2012 (FC SKBC e Taputimu Youth contra
  Pago Youth B e Kiwi Soccers, sem placar conhecido) fica só na observação;
- clubes como na asa-1 (coleta/asa-1/clubes_asa.py): times B à parte (Lion Heart B, Vaiala Tongan B); nenhum clube novo.

Decisões da coleta (sem recomendação na pesquisa; a opção mais conservadora):
- 2015: os dois jogos jogados pelo Tafuna Jets (3-0 no Black Roses, 2-3 para o Green Bay) foram anulados com a exclusão
  dele (a tabela da página não os conta): "n/p", com o placar de campo na observação; os dois W.O. do Tafuna Jets ("n/p"
  na página) entram como "n/p" com a nota;
- "bt"/"lt" (só o vencedor, sem placar) = vitória sem placar ("vit_m"/"vit_v", revisão de 23/12), como na tuv-1 e na fij-copa;
- 2014 e 2015: a classificação final é a da página (2014: os números só dos 3 primeiros; 2015: os pontos só dos 2
  primeiros); as tabelas do meio da temporada (2014 depois da 6ª rodada, 2015 depois da 4ª) ficam fora das tabelas
  publicadas, mas são conferidas com os jogos;
- 2015: o jogo de 07/11 (Black Roses bt Pago Youth, depois da tabela da 4ª rodada) fica sem rodada.

Fora: a Divisão 1 (asa-1), a President's Cup (asa-copa) e o "Shield"/"Cup Match" (troféu de desafio dentro da liga: a nota
sai, como na asa-1).

Uso: python coleta/asa-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 4.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** 2014 (21 de 30).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 4 | 102 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2012: 8 clubes
- 2013 a 2014: 6 clubes
- 2015: 5 clubes

**Pontos por vitória:**

- 2012 a 2015: 3

**Nome oficial:**

- 2012 a 2015: FFAS Senior League <ano> Division 2

**Formato** (fases na ordem, do edicoes.csv):

- 2012: pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2013: pontos corridos (6 clubes) + desempate da promoção (contra a 1ª divisão); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2014: jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2015: jogos incompletos: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 2013: Fase única (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 4 edições

**Observações das edições:**

- 2012: Divisão 2 da FFAS Senior League, 8 clubes, turno e returno; o 1º (FC SKBC) e o 2º (Taputimu Youth) foram ao playoff de acesso com o 7º e o 8º da Divisão 1 (Pago Youth B e Kiwi Soccers): os jogos não são conhecidos, mas o FC SKBC e o Taputimu Youth estão na Divisão 1 de 2013 (RSSSF; a Wikipédia, "2012 FFAS Senior League", só confirma o formato)
- 2013: Divisão 2 da FFAS Senior League, 6 clubes, turno único; o PanSa subiu direto; o Vaiala Tongan (2º) ganhou o playoff de acesso do Black Roses (7º da Divisão 1), 3-1, e subiu (a data, "Dec 14?", é aproximada)
- 2014: Divisão 2 da FFAS Senior League, 6 clubes, turno e returno; o Ilaoa & To'omata subiu; faltam as rodadas 7 a 9 ("Rounds 7-9 not available"); a tabela final só com os números dos 3 primeiros
- 2015: Divisão 2 da FFAS Senior League, 5 clubes (o Pago Youth e o Tafuna Jets voltaram depois de ficar fora em 2014); Tafuna Jets e Vaitogi United excluídos depois de 2 W.O. (os jogos do Tafuna Jets foram anulados, e ele fica fora da classificação; o Vaitogi, com os jogos valendo, fica no fim); em 2016 as duas divisões viraram uma liga só (FFAS National League), com os clubes da Divisão 2 marcados [P] pela RSSSF; a RSSSF só tem as rodadas 1 a 4 e um jogo de 07/11; a classificação final só com os pontos dos 2 primeiros

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- FC SKBC: 1
- PanSa: 1
- Ilaoa & To'omata: 1
- Pago Youth: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2012 | FC SKBC | Taputimu Youth |
| 2013 | PanSa | Vaiala Tongan |
| 2014 | Ilaoa & To'omata | Atu'u Broncos |
| 2015 | Pago Youth | Black Roses |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/asa-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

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

- Division 2 da FFAS Senior League, 2012-2015 (4 edições); o playoff de 2013 como fase; o de 2012 sem placar, só na observação (FC SKBC e Taputimu Youth estão na Divisão 1 de 2013).
- 2014 sem as rodadas 7 a 9 e a tabela final só com os 3 primeiros; 2015 só com as rodadas 1 a 4 e um jogo de 07/11, e a classificação só com os pontos dos 2 primeiros (o Pago Youth com 12 não fecha com os jogos conhecidos).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/asa-2.md`):

- ASA2-003 (baixa) C W.O. (bt/lt) — 2015: RSSSF amsamoa2015 (linha 137): "Black Roses bt Pago Youth [Cup Match; Black Roses win Cup]"; FFAS (archives-765): o Black Roses "wrested the Division 2 FFAS National Cup away from Pago Youth" em 07/11: jogo disputado, pl
- ASA2-004 (baixa) B excluídos na classificação (regra) — 2015: RSSSF amsamoa2015 (linhas 143-145): "-.Vaitogi United excluded after two forfeits", "-.Tafuna Jets excluded after two forfeits", sem posição. Na sam-2 de 2021 a mesma coleta deixou os excluídos com resultados anulados fo

## 10. Arquivos e comandos

Código em `coleta/asa-2/`:

| Arquivo | O que faz |
|---|---|
| `importar.py` | Segunda Divisão Samoano-Americana (asa-2): a Division 2 da FFAS Senior League, a única 2ª divisão nacional que a Samoa |

- Fontes baixadas: `data/coleta/asa-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/asa-2/pacote/`; relatório: `docs/coleta/asa-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/asa-2/importar.py
python coleta/asa-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py asa-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

