# Revisão: Campeonato Nepalês (`nep-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS26 (prefixo `NEP1`). Revisei o pacote **do commit 66b2d781** (30/12,
parte 3: pendências de fonte e rebaixamento), lido por `git show`. O disco é igual ao commit. A liga não está no banco
nem no site.

Achados com prefixo `NEP1`: 5 no total.
- 2 baixos abertos e 3 `nao-e-erro`. Nenhum alto nem médio.
- Nenhuma pergunta ao Guilherme. 2023 já está decidido e espera a ANFA.

**Resumo.**
- **O que está certo:**
  - os 45 campeões e os vices;
  - o rebaixamento: as 23 marcas batem com a página;
  - o escopo: a National League fica fora (D-302).
- **Problemas:**
  - 2000 Bansbari sai sem nota, e há prova indireta de queda;
  - o artilheiro de 2021/22 é empatado, e falta o 2º.
- **Limite:** não há fonte independente de placares. O transfermarkt não tem a A-Division, e o ogol e a Wikipédia en já
  são da coleta.
- **Pode subir pelo 66b2d781:** sim.

## A. Edições e títulos
- **Campeões:** os 45 batem com a lista da RSSSF e com a da Wikipédia ne ("विजेताहरू", de 1954/55 a 2018/19).
  - A ne dá o título de 2030 BS (1973/74) ao Ranipokhari e não tem 1974, como a en. O New Road Team de 1974 é decisão do
    Guilherme de 23/12.
  - O "Friends Union" de 1967/68 é ligado ao Friends Club na ne; está à parte no pacote, pela regra da coleta (a RSSSF
    conta à parte).
  - https://www.rsssf.org/tablesn/nepalchamp.html ; https://ne.wikipedia.org/wiki/सहिद_स्मारक_ए-डिभिजन_लिग
- **Vices:** o 2º da tabela da RSSSF; 1981/82 e 1985 pela página.

## B. Classificação, rebaixados e ordem
- **Rebaixamento, edição a edição** (NEP1-003, `nao-e-erro`):
  - as 23 marcas de 1997 a 2023 batem;
  - 2018/19 sem queda ("no clubs are to be relegated"; os pontos tirados em 2019/20 estão no ajuste);
  - 2012/13 New Road Team sai sem marca ("unclear why").
- **2023:** vale a tabela do campo (decisão do Guilherme de 23/12).
  - O 3-0 dado ao Jawalakhel em 2025 foi revogado pelo Tribunal de Patan em 25/02/2026, e o caso voltou à ANFA.
  - Não há escolha nova até sair a decisão.
- **NEP1-001 (baixa):** 2000 Bansbari (12º) sai sem marca nem nota.
  - A página não escreve "Relegated".
  - Mas o Galaxian subiu da B-Division em 2000, e o Bansbari está na 2ª divisão em 2003 (nepal03).
  - Sugiro a nota, sem a marca.
- **Ordem** (NEP1-004, `nao-e-erro`): código próprio (não o bloco, RC5-597). Em 2004, 2012/13 e 2013/14, a Super League e
  depois a 1ª fase; sem isento, a D-295 dá o mesmo.
- **Varredura:**
  - 163 "mesmo mando repetido": os pares que a coleta nota, porque a liga é toda no Dasharath;
  - as edições só com tabela (1997, 2011).

## C. Jogos e datas
- **Datas** (`datas.py`):
  - nenhuma fora do ano;
  - 2000 sem data (D-228, a página dá só o intervalo da rodada);
  - os 18 "dois jogos em dias seguidos" de 2005/06 estão na página, que tem rodada todo dia em janeiro e fevereiro de
    2006.
- **Placares:** não há fonte nova.
  - O transfermarkt só tem a Nepal Super League (outra competição).
  - A ne tem artigos de algumas temporadas, mas sem os jogos.

## D. Autores e artilheiros
- Os artilheiros de 2003, 2004, 2005/06 (dois), 2013/14, 2019/20 e 2023 têm duas fontes.
- **NEP1-002 (baixa):** 2021/22: a ANFA dá o Francois empatado com o Messouke Oloumou em 7. O prêmio foi pelo tempo em
  campo, e o pacote põe só um. Nas outras edições empatadas, o pacote põe os dois.
- **NEP1-005 (`nao-e-erro`):** 2000: a Wikipédia ne dá o Niranjan Rayamajhi com 23, mas a lista dela é a "Topscorers
  (incomplete)" da RSSSF, copiada. Não é 2ª fonte.

## E. Clubes
- Nenhum nome coincide com clube do banco ou de outro pacote.
- "Police Force" (1955/56, 1956/57) = Nepal Police Club: a ne liga ao artigo do Nepal Police, como a en. Fica como está
  (D-266; a RSSSF conta à parte).

## Perguntas ao Guilherme
Nenhuma (`decisoes_NEP1.md`).

## Arquivos
- `revisao/NEP1/` (`varredura.txt`, `datas.txt`, `clubes_banco.txt`); scripts em `revisao/BRU1/`.
- Cache: `data/cache/revisao/NEP1/` (Wikipédia ne).
