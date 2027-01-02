# Revisão: Campeonato Libanês (`lib-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS23. Revisei o pacote do commit **90bd63779** (30/12, "lib-1: pendências
de fonte (parte 3) e rebaixamento"), lido por `git show`. A lib-1 não está no banco nem no site.

Achados com prefixo `LIB1`: 5 no total.
- Nenhum alto nem médio: 4 baixos e 1 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (LIB1-D1).

**Resumo.**
- **O que está certo:**
  - os campeões batem com a Wikipédia ar em 61 de 62 temporadas. A diferente é só a identidade do de 2002/03;
  - o rebaixamento bate com a página nas 66 edições;
  - dos 485 jogos comparados com o transfermarkt, 474 têm o mesmo placar. As 11 diferenças têm explicação;
  - os 16 artilheiros têm duas fontes.
- **Pergunta:** o título de 2002/03 é do Olympic Beirut ou do Tripoli SC (LIB1-D1)?
- **Pode subir pelo 90bd6377.**

## A. Edições e títulos
- **Campeões:** comparei com a Wikipédia ar, artigo الدوري اللبناني الممتاز, tabela سجل الأبطال (1933/34 a 2023/24).
  - **Batem 61 de 62 temporadas,** incluindo os títulos da AUB e do DPHB nos anos 1930 e os do Nejmeh de 1972/73 e
    1974/75.
  - **Anos sem liga:** 1988/89, 2000/01 ("ملغي", anulada) e 2019/20 também não têm campeão na ar.
  - **A diferença, 2002/03:** a ar dá o título a "نادي طرابلس", o Tripoli SC. O pacote dá ao Olympic Beirut, um
    cadastro separado (LIB1-001 e a pergunta LIB1-D1). A ar não chega a 2024/25 e 2025/26.
- **Vices:** conferi por amostra nos artigos da ar das temporadas. Bateram 6 de 6: 2008/09, 2011/12, 2014/15, 2017/18,
  2022/23 e 2024/25.
- **Ordem inteira:** bate com a ordem da ar em 2022/23 e 2024/25 (12 de 12 em cada).

## B. Classificação, rebaixados e acessos
- **Rebaixamento, edição a edição:** comparei as 66 edições com as páginas da RSSSF (saída
  `revisao/LIB1/rebaixamento.txt`). Os 79 rebaixados de 35 edições batem. Isso inclui:
  - as repescagens de 1990/91, 1991/92 e 1992/93;
  - os "Relegated: Al Hikma, Racing and Al Reyada wa Al Adab" de 1997/98, que aparecem depois da tabela;
  - 2021/22, o Shabab Al-Bourj desclassificado ("Safa remained at top level due to exclusion Shabab Al-Bourj");
  - 2025/26, o Al-Bourj desistente.
- **Sem rebaixamento, certo:** 2000/01 (anulada, "no relegation") e 2019/20 (cancelada).
- **LIB1-002 (baixa):** os dois rebaixados de 1974/75 voltam na liga de 1987/88, depois de 13 anos de guerra. A marca
  fica, mas falta a nota.
- **Ordem (D-263/D-295):** a varredura não achou eliminados fora de ordem. Em 1991/92, os eliminados dos grupos seguem
  os pontos. Nas fases de grupo de 2002/03 e de 2020/21 a 2025/26, a ordem segue as tabelas da página.
- **Ajustes de pontos:** os -4 e -6 da RSSSF estão explicados na nota de cada edição (1987/88, 1991/92, 1992/93 etc.). A
  "metade dos pontos" de 2022/23 a 2025/26 bate com as tabelas dos grupos.

## C. Jogos e datas
- **Varredura:** `revisao/LIB1/varredura.txt`. Os pontos fora de ordem que ela marca são os dos grupos (D-02). Não há
  clube com 2 jogos no dia.
- **Comparação com o transfermarkt** (fonte nova): 2012/13, 2015/16, 2016/17, 2017/18 e 2021/22, saída
  `revisao/LIB1/comparar_tm.txt`. Foram 485 jogos casados:
  - placar igual em 474, mando em 478 e data em 458;
  - as diferenças estão explicadas na LIB1-005 (`nao-e-erro`): jogos anulados, uma tabela que fecha e dois pares com o
    mando trocado;
  - o transfermarkt não tem 2013/14 e 2014/15, e antes de 2012 devolve a temporada atual.
- **LIB1-003 (baixa):** o transfermarkt dá outra data para 5 jogos de 2012/13. São datas que vêm da linha da rodada da
  RSSSF ("Round 22 [Jun 16]").
- **Fechado por falta de prova (D-266), o mando de 68 pares:** aceito. Nos pares que o transfermarkt cobre, ele repete o
  mesmo mandante que a RSSSF.
- **2025/26:**
  - os jogos da 2ª fase não estão em nenhuma fonte (só as tabelas), e a classificação usa as tabelas;
  - o Racing Beirut x Al-Mabarra, "ANU" no ogol, fica fora.
  - Nada disso é escolha do Guilherme: é falta de fonte.

## D. Gols e artilheiros
- **Artilheiros:** os 16 têm a RSSSF e a lista da Wikipédia en (D-75). As diferenças de número seguem a D-253 (2003/04,
  2004/05).
- **LIB1-004 (baixa):** há 12 pares de grafias no mesmo clube e temporada e 7 casos de um nome dentro do outro
  (`revisao/LIB1/grafias.txt`).

## E. Clubes
- **Homônimos:** os 43 nomes são únicos no banco e nos pacotes.
- **Identidades:** as da ficha têm prova (Shabab Al-Bourj = Al-Irshad; Sagesse = Al-Hikma; Shabab Baalbek = Bekaa SC).
  A exceção é o Tripoli SC ≠ Olympic Beirut (LIB1-001).

## F. Painel
A lib-1 não está no banco nem no site, então não há tela para conferir.

## Perguntas ao Guilherme
- **LIB1-D1:** o campeão de 2002/03 é do Tripoli SC, se ele é o mesmo clube do Olympic Beirut (vendido e levado para
  Trípoli em 2005)?
  - Recomendação: A, um clube só, pela D-29 a, item 1.
  - É o que as Wikipédias ar e en contam. É também o que a coleta fez na ind-1 com o Hyderabad e o Delhi Dynamos.
  - Detalhes em `decisoes_LIB1.md`.

## Fontes
- Wikipédia ar: https://ar.wikipedia.org/wiki/الدوري_اللبناني_الممتاز e os artigos "الدوري اللبناني الممتاز 2008–09"
  etc.
- transfermarkt: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/LIB1/saison_id/2012 (e 2015, 2016, 2017,
  2021).
- RSSSF: https://www.rsssf.org/tablesl/ (leb75, leb88, leb2013, leb2022).
- Cache em `data/cache/revisao/LIB1/`. Saídas em `revisao/LIB1/`. Scripts em `revisao/RC6/AS23/`.
