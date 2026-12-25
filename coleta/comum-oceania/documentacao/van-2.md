# Liga de Port Vila (`van-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/van-2/pacote/`, do código `coleta/van-2/` e do relatório `docs/coleta/van-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 17, de 2009/10 a 2025/26; 0 sem jogos.
- **Jogos:** 1067 (1059 com placar); **gols:** 3386; **gols com autor:** 107 (3%); **cartões:** 0.
- **Clubes:** 20; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 17 edições; **tabelas publicadas guardadas para conferência:** 149 linhas.
- **No banco:** sim; **último commit do pacote:** 54b4adaf9.
- **Observação da competição:** 2º nível de Vanuatu, que nunca teve 2ª divisão nacional: a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super League desde 2024/25), que classifica para o campeonato nacional (National Soccer League, VFF Champions League: a van-1), de 2009/10 a 2025/26, uma edição por título da lista de campeões da RSSSF. Campeão o da temporada regular; o Top-4 de 2016 a 2019/20, que dava a vaga na Liga dos Campeões da OFC, é uma fase à parte, fora da tabela. As outras ligas das associações (Luganville e províncias) não têm fonte e ficam de fora; as edições de 1975 a 2009, quando a liga de Port Vila era a 1ª divisão de fato, ficam para depois.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 2º nível de Vanuatu (van-2): a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super League desde
2024/25), de 2009/10 a 2025/26, uma edição por título da lista de campeões da RSSSF (vanuatuchamp.html, "Port Vila
Football League"): 17 edições.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Vanuatu", opção A, com as recomendações das decisões menores):
- Vanuatu nunca teve 2ª divisão nacional: o campeonato nacional (van-1, desde 2010) é um torneio curto entre os classificados
  das ligas das associações; a liga de Port Vila, a única com fonte boa, é o 2º nível do país desde que existe o nacional
  (2009/10 deu os 5 clubes da NSL de 2010), como as ligas regionais da nzl-2;
- campeão pela lista da RSSSF (a temporada regular); o Top-4 de 2015/16 a 2019/20 (a vaga na Liga dos Campeões da OFC e,
  em 2018 e 2019, na final do título geral) entra como fase à parte ("Desempate da vaga (Top-4)"), fora da tabela, sem mudar
  o campeão; as repescagens com a 2ª divisão de Port Vila ficam de fora;
- a Super League (6 clubes, desde 2024/25) é a mesma competição da Premia Divisen;
- as edições de 1975 a 2009 (quando a liga de Port Vila era a 1ª divisão de fato) ficam para a fase 4, como torneio regional;
  a 2ª divisão de Port Vila (First Division, Premier League desde 2024/25) fica de fora;
- nomes das edições pelo título da página da RSSSF ("2009/10", "2016", "2017", "2017/18", "2024", "2024/25"); pontuação
  3-1-0 em todas.

A RSSSF nomeia a página pelo ano em que termina a temporada (vanuatu09 = 2009/10, vanuatu2011 = 2010/11 ... vanuatu2016 =
2016, vanuatu2017 = 2017, vanuatu2018 = 2017/18 ...). Cada trecho é (página, linha inicial, linha final, fase, grupo), em
linhas do texto puro (rsssf_oce.texto, a partir de 0).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2011/12, 2018/19.
- **Edições sem tabela para conferir** (1): 2009/10.
- **Edições com menos jogos que o esperado:** 2009/10 (27 de 55).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 1 | 27 | 81% | 0% | 81% | 0% | 100% | 0% | 35% | 0.0 |
| 2010s | 10 | 599 | 99% | 0% | 97% | 0% | 100% | 0% | 4% | 0.0 |
| 2020s | 6 | 441 | 100% | 0% | 100% | 0% | 100% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2009/10 a 2014/15: 8 clubes
- 2016: 9 clubes
- 2017 a 2019/20: 8 clubes
- 2020/21 a 2021/22: 10 clubes
- 2022/23 a 2024: 12 clubes
- 2024/25 a 2025/26: 6 clubes

**Pontos por vitória:**

- 2009/10 a 2025/26: 3

**Nome oficial:**

- 2009/10 a 2024: Premia Divisen <ano>
- 2024/25 a 2025/26: Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2009/10: jogos incompletos: pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2010/11 a 2014/15: pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2016: pontos corridos (turno e returno, 9 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2017 a 2018/19: pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2019/20: pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga no campeonato nacional; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2020/21 a 2021/22: pontos corridos (turno e returno, 10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2022/23: pontos corridos (turno e returno, 12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2024: pontos corridos (turno único, 12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2024/25 a 2025/26: pontos corridos (turno e returno, 6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 2016: Fase única (liga); Desempate da vaga (Top-4) (liga)
- 2017: Fase única (liga); Desempate da vaga (Top-4) (mata_mata, jogo_unico)
- 2017/18: Fase única (liga); Desempate da vaga (Top-4) (mata_mata, jogo_unico)
- 2018/19: Fase única (liga); Desempate da vaga (Top-4) (mata_mata, jogo_unico)
- 2019/20: Fase única (liga); Desempate da vaga (Top-4) (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 17 edições

**Observações das edições:**

- 2009/10: os 5 primeiros foram ao campeonato nacional de 2010 (National Soccer League); Teouma Academy é a seleção de base do país (provavelmente sub-17), admitida na liga; a RSSSF só tem parte dos jogos (a 1ª rodada e as rodadas 10 a 14)
- 2010/11: os 5 primeiros foram ao campeonato nacional de 2011
- 2011/12: os 5 primeiros foram ao campeonato nacional de 2012; os 56 jogos são do ogol (a RSSSF só tem a tabela final), conferidos com ela (VAN2-002)
- 2012/13: os 3 primeiros foram ao campeonato nacional de 2013 (National Super League); a liga foi toda jogada de setembro a dezembro de 2012
- 2013/14: os 4 primeiros foram ao campeonato nacional de 2014; a 1ª rodada foi jogada em dezembro, depois da 7ª
- 2014/15: os 4 primeiros foram ao campeonato nacional de 2015; rodadas fora de ordem (ciclone Pam e a Liga dos Campeões da OFC)
- 2016: não houve campeonato nacional em 2016 com os clubes de Port Vila; o Top-4 (dezembro, turno único) foi do Erakor Golden Star, que foi à Liga dos Campeões da OFC de 2017 e à decisão do título geral (VFF TVL Cup) com o campeão nacional
- 2017: o Top-4 ("AFIC Top 4 Competition", junho e julho) foi do Erakor Golden Star (2-0 na final sobre o Ifira Black Bird), que foi à Liga dos Campeões da OFC de 2018
- 2017/18: título no saldo de gols: o Erakor Golden Star se via campeão até 17/05, quando o W.O. da 6ª rodada contra o Shepherds United passou de 0-1 a 0-3; o Top-4 ("Super League", maio e junho) foi do Erakor Golden Star (2-0 na final sobre o Ifira Black Bird), que foi à Liga dos Campeões da OFC de 2019 e à final do título geral com o campeão nacional
- 2018/19: o Ifira Black Bird perdeu 1 ponto (jogador irregular na 2ª rodada); com a desistência do Amicale, o Yatel escapou do rebaixamento; o Top-4 ("Super League", abril e maio) foi do Galaxy (2-1 na final sobre o Tafea), que foi à Liga dos Campeões da OFC de 2020 e à final do título geral com o campeão nacional
- 2019/20: a liga parou de dezembro de 2019 a setembro de 2020 (ciclone Harold e covid-19); ninguém caiu (a liga passou a 10 clubes); o Top-4 ("Super League", outubro de 2020) foi do Galaxy (3-1 na final sobre o Ifira Black Bird), que foi ao campeonato nacional de 2020
- 2020/21: o Galaxy ganhou os 18 jogos
- 2021/22: a liga parou seis meses (de novembro de 2021 a maio de 2022) pela covid-19; ninguém caiu (a liga passou a 12 clubes)
- 2022/23: de outubro de 2022 a outubro de 2023
- 2024: de março a julho de 2024, em turno único; na reforma de 2024/25 os 6 primeiros formaram a Super League e os outros, menos o Penama (rebaixado), foram para a Premier League (o novo 2º nível de Port Vila)
- 2024/25: a primeira Super League (6 clubes); Galaxy e Ifira Black Bird empataram em pontos: campeão o Galaxy pelo confronto direto

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Amicale: 6
- Ifira Black Bird: 5
- ABM Galaxy: 3
- Erakor Golden Star: 1
- Tupuji Imere: 1
- Tafea: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2009/10 | Amicale | Tafea |
| 2010/11 | Amicale | Tafea |
| 2011/12 | Amicale | Tafea |
| 2012/13 | Amicale | Erakor Golden Star |
| 2013/14 | Amicale | Erakor Golden Star |
| 2014/15 | Amicale | Erakor Golden Star |
| 2016 | Erakor Golden Star | Amicale |
| 2017 | Ifira Black Bird | Erakor Golden Star |
| 2017/18 | Tupuji Imere | Erakor Golden Star |
| 2018/19 | Tafea | ABM Galaxy |
| 2019/20 | Ifira Black Bird | ABM Galaxy |
| 2020/21 | ABM Galaxy | Tafea |
| 2021/22 | Ifira Black Bird | Mauriki |
| 2022/23 | Ifira Black Bird | ABM Galaxy |
| 2024 | Ifira Black Bird | ABM Galaxy |
| 2024/25 | ABM Galaxy | Ifira Black Bird |
| 2025/26 | ABM Galaxy | Yatel |

**Rebaixados marcados na classificação:** 25 em 15 edições (só onde a tabela publicada marca a queda); quem mais caiu: Seveners United (4), Yatel (3), Shepherds United (3), Mauriki (2), Siaraga Port Vila (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2018/19: Ifira Black Bird -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/van-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **vanuatu09 · 239:** «[Sep-Nov]» → «Round 99»: jogos de rodadas desconhecidas, entre setembro e novembro de 2009: sem isso o leitor os punha na 1ª rodada, com a data dela, e o "Sep-Nov" ia para os autores do jogo de cima
- **vanuatu09 · 246:** «[date?]» → «[date unknown]»: data desconhecida: sem isso o "[date?]" ia para os autores do jogo de cima e o jogo de baixo herdava a data anterior
- **vanuatu09 · 272:** «[date?]» → «[date unknown]»: data desconhecida: sem isso o "[date?]" ia para os autores do jogo de cima e o jogo de baixo herdava a data anterior
- **vanuatu09 · 287:** «Moved Match [Mar 2]» → «Round 99 [Mar 2]»: jogo remarcado, de rodada desconhecida (o leitor o punha na 13ª)
- **vanuatu2018 · 149:** «[Mar 2,3?]» → «[Mar 2 or 3]»: dois dias possíveis: os jogos ficam sem data, com "data: 2 ou 3/03" na observação (antes ficavam com 02/03)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 5)

- **ogol · 1977244:** ({}, 'o ogol dá 4-0; a tabela da RSSSF conta 3-0 (o Spirit 08 com 18 gols pró e o Teouma com 36 contra)')
- **vanuatu2019 · 171:** ({'gm': 0, 'gv': 1, 'especial': '', 'data': '2019-03-30', 'nota': ''}, 'placar e data do ogol (jogo 6893651, rodada 14); a RSSSF dá só quem venceu, em "[Feb 9?]", e a tabela dela conta o jogo sem os gols')
- **vanuatu2019 · 167:** ({'data': '2019-03-23'}, 'data do ogol (jogo 6893650, rodada 13); a RSSSF põe o jogo em 30/03, o dia da rodada 14, em que o Tupuji Imere jogou com o ABM Galaxy')
- **vanuatu2019 · 156:** ({'data': '2019-03-16'}, 'data do ogol (jogo 6893645, rodada 12); a RSSSF põe o jogo em 23/03, o dia em que o Ifira jogou com o Tupuji Imere (rodada 13, ogol 6893650)')
- **vanuatu2018 · 154:** ({'gm_of': 0, 'gv_of': 3}, 'W.O. dado ao Shepherds United por 0-3, não 0-1: a decisão de 17/04 deu 0-1 e a de 17/05 mudou para 0-3 (regulamento), o que deu o título ao Tupuji Imere no saldo (nota da página; a tabela final conta o 0-3)')

### Divergências entre fontes já explicadas (`EXPLICACOES`, 2)

- **2018/19:** o Tupuji Imere 0-1 ABM Galaxy da rodada 14 tem o placar do ogol (VAN2-004); a tabela da RSSSF conta o jogo sem os gols ("[*] missing goals of match round 14"): 1 gol a menos para os dois na tabela
- **2011/12:** os jogos são do ogol; a tabela da RSSSF difere em 1 gol no Spirit 08 e no Teouma Academy, do mesmo jogo (Spirit 08 4-0 Teouma Academy, 26/11/2011: a tabela conta 3-0); pontos e V/E/D iguais nos 8 clubes

### Identidade dos clubes

Regras em `coleta/van-2/clubes_van2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Port Vila (van-2): os que já estão na van-1 ficam com o nome de lá (clubes_van.py, carregado
pelo caminho do arquivo, para o "import" não pegar os módulos desta pasta); os outros são clubes de Port Vila (Shefa).

Decisões (regra do plano único: na mesma cidade, troca de nome é o mesmo clube):
- "Galaxy" / "Galaxy FC" = "ABM Galaxy" (como na van-1; a lista da RSSSF escreve "Galaxy FC" e a 2ª divisão, "ABM Galaxy");
- "Amical" = "Amicale" (erro de digitação da página, como na van-1);
- "Siaraga Port Vila": o Siaraga FC da liga de Port Vila (Premia Divisen 2016 a 2020/21) é outro clube, não o Siaraga de
  Luganville que a van-1 tem (nacional de 2013 e 2022/23, pela LFA); a RSSSF já em 2006 lista um Siaraga na 1ª de Port Vila
  e outro "Luganville FA" no mesmo ano. O nome leva a cidade porque "Siaraga" já existe no banco (o de Luganville);
- clubes novos, de Port Vila: Yatel, Westtan Broncos, Narak Tegapu, Mauriki, Mauwia, North Efate United, Penama (o clube
  "Penama FC" de Port Vila, não a província), Naka, Pango Green Bird. Nenhum tem homônimo no banco nem nos clubes.csv.

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- A 1ª liga de Port Vila (Premia Divisen; Super League desde 2024/25) como 2º nível, 2009/10-2025/26 (17 edições); o Top-4 de 2016-2019/20 como fase à parte; as edições de 1975-2009 ficam para a fase 4.
- 2009/10 com 27 dos 55 jogos e 2011/12 só com a tabela (limite da RSSSF).
- Siaraga Port Vila separado do Siaraga de Luganville (van-1): confirmar; sem segunda fonte do campeão (o ogol 1748 não foi baixado; a Wikipédia tem títulos trocados).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/van-2.md`):

- RC5-212 (baixa) C datas / conferência (efeito do VAN2-004) — 2018/19: ogol (data/coleta/van-2/ogol/2018-19.json): rodada 13 Tupuji Imere 4-1 Ifira Black Bird em 23/03/2019 (jogo 6893650) e rodada 14 em 30/03; RSSSF vanuatu2019 linhas 166-167 '[Mar 30]' no jogo da rodada 13; a tabela da RSS

## 10. Arquivos e comandos

Código em `coleta/van-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol o calendário das edições da Premia Divisen de Port Vila (competição "Liga Vanuatu", 1748) que a RSSSF tem só |
| `clubes_van2.py` | Identidade dos clubes da liga de Port Vila (van-2): os que já estão na van-1 ficam com o nome de lá (clubes_van.py, carregado |
| `edicoes.py` | Edições do 2º nível de Vanuatu (van-2): a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super League desde |
| `explicacoes.py` | Correções e decisões da coleta da liga de Port Vila (van-2), sempre com o motivo. |
| `importar.py` | Liga de Port Vila (van-2), o 2º nível de Vanuatu: a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super |
| `ler.py` | Lê os jogos e as tabelas de cada edição da liga de Port Vila (van-2) nas páginas da RSSSF da van-1 (data/coleta/van-1/ |

- Fontes baixadas: `data/coleta/van-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-van-2/`.
- Pacote: `data/coleta/van-2/pacote/`; relatório: `docs/coleta/van-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/van-2/baixar_ogol.py
python coleta/van-2/importar.py
python coleta/van-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py van-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

