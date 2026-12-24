# Revisão: Campeonato Bonairiano (`bon-1`)

Data: 24/12/2026 (1ª revisão). Grupo BON1. Pacote revisado: `56be6d25` (23/12). **Não está no banco local nem no site**
(https://clubeanalitico.pages.dev/dados/bon-1.js devolve a página inicial).

**Resumo.** Nenhum erro achado. Os 48 campeões que a Wikipédia en, a fr e a pap têm batem com o pacote. O ogol, que a coleta
usou só para os escudos, confere 340 de 346 jogos, e as 5 diferenças são erros do ogol. 2 achados, os dois `nao-e-erro`.

## Pacote
- 52 edições, 1.258 jogos (1.242 com placar), 15 clubes, 379 gols com autor, 250 linhas de classificação: os números da ficha.
  Gols com autor nunca passam do placar (`revisao/BON1/resumo_pacote.txt`).
- Teste de carga (`coleta/comum/testar_carga.py`): `bon-1: 52 edições, 1258 jogos, 15 clubes novos -> OK`.
- Regressão (`56be6d25`): 2 jogos de 1977 ficaram sem data, com "data entre ..." (decisão do Guilherme).
- Varredura (`revisao/BON1/varredura.txt`): só os casos do recado. São as edições sem jogos, 1976 sem tabela, o Estrellas de
  2015/16 com os jogos anulados e o Vitesse com 2 jogos em 21/04/2010. Os "pontos fora de ordem" de 1977, 1999/00, 2001/02,
  2004/05, 2015/16, 2017/18 e 2023/24 são a D-02.
- Pontos: 201 linhas completas, todas fecham (`revisao/BON1/pontos.txt`).

## A. Edições e títulos (BON1-001, `nao-e-erro`)
- Wikipédia en, fr e pap: 48 de 48 iguais. Só muda o rótulo (a fr diz "1977-1978" para 1978, a en "1991–92" para 1992).
- Os três torneios de transição (2000/01, 2002/03, 2005/06): as Wikipédias contam, a RSSSF não ("no official championships"), e
  a fr marca 2005-06 como "non officiel". Ficam fora, como no escopo A.
- 2025/26 não tem campeão certo:
  - a en dá o Vespo;
  - a pap dá o Atlétiko Flamingo;
  - a bonaire2026 (23/08/2026) diz "league suspended".
  Fica fora até uma fonte fechar a temporada.
- 2019/20 está sem campeão e sem vice (D-31).
- Vices: só a RSSSF.

## B. Classificação
- As classificações montadas com a fase final e a regular (1977, 1999/00, 2001/02, 2004/05) seguem a D-02.
- Os ajustes de 1973 (-2) e 2007/08 (+3) são os da tabela da página. Sem fonte para explicar.

## C. Jogos (BON1-002, `nao-e-erro`)
- ogol (cache da coleta; `revisao/ARU1/comparar_ogol.py bon-1`, saída `revisao/BON1/comparar_ogol.txt`): 340 de 346 iguais.
  2017/18, 2021 e 2022 batem em todos os jogos.
- As diferenças são de 2014, e o erro é do ogol: 10-0, 18-0 e 15-0, contra 2-1, 2-0 e 3-0 da página, que fecham com a tabela.

## D. Artilheiros
- Nenhum no pacote. A Wikipédia en tem artilheiros de 2017-18 a 2025-26, sem 2ª fonte (D-75).

## E. Clubes
- Os homônimos levam "(Bonaire)": Juventus, Vitesse, Uruguay, Young Boys, Independiente e Flamingo.
- Nenhuma colisão pela D-35 (`revisao/BON1/homonimos.txt`).
- O Atlétiko Flamingo foi fundado em 2008 (infobox da Wikipédia en). Isso confirma a separação do Flamingo dos anos 60 a 80.
- País novo BOE (Bonaire, CONCACAF). Não há bandeira (é do agente 1).

## F. Painel
- Não se aplica.

## Fontes
- RSSSF: https://www.rsssf.org/tablesb/bonairechamp.html e bonaire2026.html (páginas em `data/coleta/bon-1/rsssf/`).
- Wikipédia, em cache em `data/cache/revisao/BON1/`:
  - https://en.wikipedia.org/wiki/Bonaire_League ;
  - https://fr.wikipedia.org/wiki/Championnat_de_Bonaire_de_football ;
  - https://pap.wikipedia.org/wiki/Liga_Boneiru ;
  - https://en.wikipedia.org/wiki/SV_Atl%C3%A9tiko_Flamingo .
- ogol: https://www.ogol.com.br/competicao/liga-bonaire/2861 (cache da coleta em `data/cache/ogol-bon-1/`).
