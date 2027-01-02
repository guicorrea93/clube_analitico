# Revisão: Campeonato Afegão (`afg-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS26 (prefixo `AFG1`). Revisei o pacote **do commit a93e93f2** (30/12,
parte 3: pendências de fonte e rebaixamento), lido por `git show`. O disco é igual ao commit. A liga não está no banco
nem no site.

Achados com prefixo `AFG1`: 3 no total.
- 1 baixo aberto e 2 `nao-e-erro`. Nenhum alto nem médio.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 37 campeões e os vices;
  - o rebaixamento: as 9 marcas batem com a página;
  - a ordem da APL: mesmo pela campanha toda, os 3º e 4º de 2018 a 2020 não mudam.
- **Problemas:** os rebaixados de 2021 estão só no texto.
- **Limite:** não há fonte independente para os placares. O transfermarkt não tem a liga, e o ogol e a Wikipédia já são
  da coleta.
- **Pode subir pelo a93e93f2:** sim.

## A. Edições e títulos
- **Campeões:** os 37 batem com a lista da RSSSF.
  - Os 9 da APL (2012 a 2020) batem também com as Wikipédias de e fa: Shaheen Asmayee 5, Toofan Harirod 3, De Spin Ghar
    Bazan 1.
  - https://www.rsssf.org/tablesa/afghchamp.html ; https://de.wikipedia.org/wiki/Afghan_Premier_League
- **Vices:** o perdedor da final de 2012 a 2020, e o 2º da tabela de 2022 em diante.
  - 2021 Istiqlal vem só da lista da Wikipédia (a RSSSF não tem o vice).

## B. Classificação, rebaixados e ordem
- **Rebaixamento, edição a edição** (AFG1-003, `nao-e-erro`):
  - as 9 marcas batem (2022, 2024, 2024/25, 2025, 2026);
  - 2024/25 Attack Energy (dissolvido) e 2025 Mawj Sahel (não se inscreveu) saem sem marca, com a frase da página;
  - a APL não tinha queda (8 franquias).
- **AFG1-001 (baixa):** 2021 Jabal Siraj e Jawanan (Laghman) estão só na observação ("Relegated"). A classificação tem
  só o campeão e o vice.
- **Ordem:** código próprio (não o bloco, RC5-597).
  - 2012 a 2017: o 3º pela disputa do 3º.
  - 2018 a 2020 (sem disputa): a campanha toda (D-295, grupo + semifinal) dá os mesmos 3º e 4º que a fase de grupos.
  - Os eliminados no grupo só jogaram o grupo.
- **Varredura:** só as edições sem tabela (liga de Cabul, 2021) e o "3º com menos pontos que o 4º" de 2016 (decidido na
  disputa do 3º).

## C. Jogos e datas
- **Datas** (`datas.py`): nenhuma fora do ano nem repetida. 2021 Istiqlal em 25 e 26/03 é da página ("[Mar 25?]", D-246).
- **Caixas de jogo da Wikipédia en** (`revisao/AFG1/datas_caixas.py`; 2012 a 2018, 2020, 2022 e 2024): 221 jogos casados.
  - A data bate em 220.
  - O outro é o Shaheen Asmayee x Oqaban Hindukush de 2013: a caixa põe o 1-1 do jogo de novo (23/09) na data do anulado
    (23/08). Fica a RSSSF.
  - O Toofan 0-2 De Maiwand Atalan de 2014 é a diferença de placar que a coleta já explica.
- **Placares:** não há fonte nova.
  - O transfermarkt não tem a liga (nem a APL nem a ACL).
  - A fa e a de não têm jogos.
  - Fica o que a coleta conferiu (RSSSF x ogol x caixas da Wikipédia, com as diferenças explicadas na ficha).

## D. Autores e artilheiros
- Nenhum artilheiro, e está certo (AFG1-002, `nao-e-erro`).
  - A Wikipédia de tem a lista de 2012 a 2019 e bate com a en em 2012 a 2015, mas nunca diverge dela: a D-312 não se
    aplica.
  - 2016 e 2017 (Amiruddin Sharifi, 6 e 5) estão só na de.
- Os "fechados por falta de prova" (liga de Cabul, ACL 2021, autores, identidade do Shiva e dos Toofan) ficam aceitos. A
  coleta tentou a busca em persa e o Web Archive do site da APL, e a fa não traz nada novo.

## E. Clubes
- Nenhum nome coincide com clube do banco ou de outro pacote. Os nomes com a cidade (Ariana de Cabul etc.) evitam a
  junção.
- As 8 franquias da APL estão à parte dos clubes de Cabul e da ACL, como a coleta decidiu.

## Perguntas ao Guilherme
Nenhuma (`decisoes_AFG1.md`).

## Arquivos
- `revisao/AFG1/` (`datas_caixas.py`, `datas_caixas.txt`, `varredura.txt`, `datas.txt`, `clubes_banco.txt`); os outros scripts
  estão em `revisao/BRU1/`.
- Cache: `data/cache/revisao/AFG1/` (Wikipédias de e fa).
