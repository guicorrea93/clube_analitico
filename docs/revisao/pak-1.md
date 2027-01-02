# Revisão: Campeonato Paquistanês (`pak-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS27 (prefixo `PAK1`). Revisei o pacote **do commit b26ceb0ee** (30/12,
"pak-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`. É o último commit do pacote no
origin/main. A liga não está no banco nem no site.

Achados com prefixo `PAK1`: 5 no total.
- 0 altos, 3 médios, 1 baixo aberto e 1 `nao-e-erro`.
- 1 pergunta ao Guilherme (PAK1-D1, Karachi).

**Resumo.**
- **O que está certo:**
  - os 61 campeões e os 61 vices, contra a lista da RSSSF;
  - os 27 rebaixados, edição a edição, com as readmissões e os rebaixamentos revogados;
  - os 8 artilheiros, com duas fontes;
  - 294 de 303 linhas de tabela fecham com os jogos (2011 inteiro, do Soccerway, fecha com a tabela da RSSSF).
- **Problemas:**
  - **PAK1-001 (media):** o 2005-0001 ("bt") sem resultado;
  - **PAK1-003 (media):** 2000, a ordem do 6º e do 7º (RC5-597).
- **Pode subir pelo b26ceb0ee:** sim, porque não há alto. A pergunta do Karachi, pela recomendação A, não muda nada.

## A. Edições e títulos
- **Campeões e vices:** os 61 de cada batem com a lista da RSSSF (pakichamp), com os nomes de época já ligados (Sindh
  Red/Blue, Punjab Blue, Balochistan Red, Karachi White/Blue/Yellow/Red).
  - A Wikipédia en, a segunda fonte da coleta, dá o mesmo.
  - Não achei terceira fonte (o transfermarkt não tem a liga).
- **2021/22:** abandonada, sem campeão (D-31), certo.
- **PAK1-004 (media, pergunta PAK1-D1):** o Karachi até 1960 e o Karachi Division de 1961 em diante.
  - A Wikipédia en tem dois artigos; a RSSSF chama os dois de "Karachi".
  - Recomendo A (um clube só), como a coleta: mesma cidade, mesma base de jogadores (Turab Ali, Roshu e Mirdad nos
    dois) e o mesmo território.
  - A separação é de uma fonte só.

## B. Classificação, rebaixados e acessos
- **Rebaixados** (PAK1-005, `nao-e-erro`): conferi edição a edição contra a RSSSF e a temporada seguinte.
  - 2004: 5 rebaixados. "6 teams to be relegated ...", e o Panther escapou pela desistência do ABL.
  - 2005, 2007/08, 2008, 2010, 2011, 2012/13, 2014/15 e 2018/19: 2 cada.
  - 2013/14: 6, com o ZTBL, que desistiu com os 13 jogos dados 0-3.
  - 2006/07: o Habib Bank foi readmitido ("HBL and PIA readmitted"), sem a marca, como a BHR1-001.
  - 2009: nenhum ("relegations of PMC and Baloch later revoked").
  - 2018/19: o Ashraf Sugar Mills (resultados anulados) e o PIA (desistiu antes) ficam sem posição.
- **Ordem (D-295, RC5-597), PAK1-003 (media), 2000:** os que caíram nas quartas estão pela fase de grupos: KPT 6º e
  WAPDA 7º, os dois com 3 pontos.
  - Pela campanha toda, com as oitavas e as quartas, os dois ficam com 6 pontos; o WAPDA tem 7-6 e o KPT 5-5. O WAPDA
    fica à frente.
  - O pódio não muda.
  - As outras edições em fases devem ser refeitas pelo código novo: 1957, 1960, 1961/62, 1984, 1997-1, 1999, 2001 e 2003.
    O `ordem.py` mostra diferenças nelas, várias com jogos sem placar, que eu não conferi uma a uma.
- **Tabelas x jogos** (`revisao/PAK1/fecha_tabela.py`): 294 de 303 linhas fecham. Não fecham:
  - 2004 (4 clubes, pendência da coleta);
  - 2005 (Afghan e Panther: é a PAK1-001);
  - 1960 Punjab e 2000 grupo A (Police e Punjab), as tabelas da Wikipédia.

## C. Jogos e datas
- **PAK1-001 (media):** o 2005-0001 Afghan Chaman x Panther Club ("Afghan Club bt Panther Club" na RSSSF) está sem
  placar e sem `resultado_especial`. É o único jogo assim no pacote.
  - A tabela da RSSSF conta a vitória, e por isso os jogos dão 21 partidas ao Afghan e ao Panther (a tabela dá 22).
  - O certo é "vit_m".
- **PAK1-002 (baixa):** o 2000-0037 Navy x Habib Bank (semifinal, "awarded to HBL") está como "awd" com os gols vazios.
  - O plano de coleta lê esse caso como "derrota para os dois".
  - É o mesmo defeito da SRI1-004.
- **Varredura:**
  - os "mesmo mando repetido" são da ordem da lista;
  - nenhum jogo repetido, nenhum clube com 2 jogos no dia, nenhuma data fora da temporada.
- **Jogos sem data:** os sem data e sem nota (1981 a 2005, 2013/14) vêm de fontes que não dão a data (as fases de
  grupos das Wikipédias, os 13 jogos dados ao adversário do ZTBL).
- **Fonte independente para os placares:** não achei. O transfermarkt não tem a liga, o Dawn dá 403 e o British
  Newspaper Archive é pago.

## D. Autores e artilheiros
- Os 8 artilheiros (2000, 2003, 2005, 2007/08, 2008, 2009, 2010, 2012/13) têm a RSSSF e a Wikipédia.
- As outras temporadas ficam sem artilheiro, certo: só uma fonte, ou nenhuma.

## E. Clubes
- **Leste do Paquistão:** os clubes do Leste (East Pakistan, Dacca, Chittagong, Rajshahi e Khulna Division) têm o país
  BAN, por decisão do Guilherme.
- **Homônimos:** nenhum nome coincide com clube de outro país, no banco ou nos outros pacotes.
- **Segundos times** ("Karachi B", "Sindh B", "Punjab B", "Balochistan B", "NWFP B") ficam à parte, como a RSSSF diz
  ("the second-string team").

## Perguntas ao Guilherme
- **PAK1-D1:** Karachi e Karachi Division, um clube ou dois? Recomendação A (um só). Se B, muda o clube campeão de 1963,
  1964/65, 1966, 1973, 1979 e 1980 (`decisoes_PAK1.md`).

## Arquivos
- Scripts: `revisao/PAK1/` (`fecha_tabela.py`, que serve às 6 ligas do grupo, `txt`, `baixar`, `varredura_pacote`).
- Cache: `data/cache/revisao/PAK1/` (Wikipédia en, os dois artigos do Karachi).
