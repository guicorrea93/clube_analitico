# Revisão: Campeonato das Marianas do Norte (`nmi-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS27 (prefixo `NMI1`). Revisei o pacote **do commit 0b347abd9** (30/12,
"nmi-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`. É o último commit do pacote no
origin/main. A liga não está no banco nem no site.

Achados com prefixo `NMI1`: 3, todos `nao-e-erro`. Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 31 campeões e os 29 vices;
  - os 5 rebaixados;
  - o 3º pela disputa do 3º lugar (2019 Spring) e pela fase alcançada (2017 Fall);
  - os "bt"/"lt" como "vit_m"/"vit_v" (33 jogos) e os "drw" como "emp" (7);
  - a 2021 Fall com os 15 jogos do site da NMIFA.
- **O que não deu:** os placares só têm as fontes da coleta (RSSSF, Wikipédia, NMIFA). O Saipan Tribune e o Marianas
  Variety recusam o acesso, e o transfermarkt não tem a liga.
- **Pode subir pelo 0b347abd9:** sim.

## A. Edições e títulos
- **Campeões** (NMI1-003, `nao-e-erro`): os 31 batem com a lista da RSSSF (nmarianaschamp). Os nomes de época estão
  ligados como no `clubes_nmi.py`:
  - Fiesta Inter Saipan = Inter Godfather's;
  - Tan Holdings = Latte;
  - Marianas Pacific United = MP United;
  - Eleven Tiger = Matansa;
  - CNMI U-18 = Teen Ayuyu.
- **2011:** a pendência (Division A ou a Cup de dezembro, que o Marianas Variety chama de "men's league title") não muda
  o campeão: os dois torneios são do Inter Godfather's. Fica a Division A, que a lista marca.
- **Sem campeão:** 2018 Fall e 2020 Spring abandonadas (D-31); 2015 Fall e 2020 Fall não houve.

## B. Classificação, rebaixados e acessos
- **Rebaixados** (NMI1-001, `nao-e-erro`): batem com as únicas marcas "Relegated" das páginas:
  - 2012 Spring: SKY FC;
  - 2012 Fall: Paire;
  - 2013/14: Matansa;
  - 2016 Fall: Matansa e KFAS.
- **Ordem:**
  - 2019 Spring: Latte 3º pela disputa do 3º (7-2);
  - 2017 Fall e 2021 Fall: os semifinalistas acima dos que caíram nas quartas (fase alcançada).
  - Não achei caso do RC5-597.
- **Tabelas x jogos:** 106 de 176 linhas fecham. As outras são das edições de jogos incompletos, que a coleta lista
  (2010, 2011, 2013/14, 2016 Fall, 2021 Fall, 2022 Spring, 2023 Fall, 2024 Spring e outras).

## C. Jogos e datas
- **NMI1-002 (`nao-e-erro`):** 2024 Fall, a disputa do 3º (20/11) depois da final (17/11). A página dá assim.
- **Varredura:**
  - os "mesmo mando repetido" são da ordem da lista (campo único por rodada);
  - nenhum jogo repetido, nenhum clube com 2 jogos no dia, nenhuma data fora da temporada.
- **W.O. e vitórias sem placar:** os 7 W.O. ("wo_m"/"wo_v") e os 16 "awd" com placar estão certos.

## D. Autores e artilheiros
- Os 3 artilheiros (2009, 2024 Fall, 2025 Spring) têm duas fontes (RSSSF, Wikipédia, NMIFA).
- Os de edição incerta ("2016", "2018" na Wikipédia) ficam fora, certo.

## E. Clubes
- **Seleções de base** (Teen Ayuyu = U-16/U-18, All Blue = U-19, U-15, U-17) estão como clubes, como a RSSSF e a lista
  de campeões.
- **Homônimos:** nenhum nome coincide com clube de outro país, no banco ou nos pacotes.
- **Sem prova:** Marianas Development Team x Men's Development Team 1 e Korean One x KFAS continuam sem prova (D-266).

## Perguntas ao Guilherme
Nenhuma.

## Arquivos
- Scripts: `revisao/NMI1/` (`txt`, `baixar`, `varredura_pacote`).
- Scripts comuns do grupo: `revisao/SRI1/ordem.py`, `revisao/SRI1/datas.py` e `revisao/PAK1/fecha_tabela.py`.
