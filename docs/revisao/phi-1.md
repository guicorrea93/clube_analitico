# Revisão: Philippines Football League (`phi-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS24, prefixo `PHI1`. Revisei o pacote **do commit 2a055650d** (30/12,
"phi-1: pendências de fonte (parte 3)"), lido por `git show`, não do disco. É o último commit do pacote no
origin/main.

Achados com prefixo `PHI1`: 6 no total.
- Nenhum alto nem médio.
- 1 baixo aberto (PHI1-001) e 5 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma.

**Resumo.**
- **O que está certo:**
  - os 8 campeões e os 8 vices (RSSSF e Wikipédia en);
  - sem rebaixamento, o que está certo: a PFL não tem 2ª divisão;
  - 255 jogos contra o transfermarkt, com 254 placares e datas iguais;
  - os autores de 2020 em diante fecham com o placar.
- **O que a coleta deixou para a revisão:**
  - 2024/25 Maharlika x Cebu: fica o mando da RSSSF, que a matriz da Wikipédia confirma. Não é escolha do Guilherme
    (PHI1-001);
  - 2022/23 Mendiola x Kaya: o fechamento por falta de prova se sustenta, porque o transfermarkt também não desempata
    (PHI1-002);
  - ADT x PYNT: separados, como a Wikipédia (PHI1-003).
- **Pode subir pelo 2a055650d?** Sim. Não há alto.
- **No ar:** nada. A `phi-1` não está no banco nem no site.

## Pacote
- **Números:** 8 edições (2017 a 2025/26; 2021 não houve), 694 jogos, 1.795 gols com autor, 1.343 cartões, 21 clubes,
  81 linhas de tabela publicada e 5 artilheiros.
- **Varredura** (`revisao/PHI1/varredura_pacote.py`; saída `varredura.txt`):
  - "mesmo mando repetido": as temporadas de quatro e cinco turnos (2017 a 2019, 2022/23), como esperado;
  - "pontos fora de ordem": só entre fases (2017 Final Series, 2025/26 grupos) e nos dois que saíram de 2022/23 (ADT e
    United City, fora da classificação no fim, como a RSSSF).
- **Consistência** (`consistencia.txt`): nenhum gol com autor acima do placar, nenhum nome com lixo e nenhum "awd" sem
  placar.

## A. Edições e títulos
- **PHI1-004 (`nao-e-erro`):** os 8 campeões e os 8 vices batem com a lista da RSSSF (philchamp) e com a tabela
  "Champions" da Wikipédia en:
  - 2017: o campeão é o da Final Series (Ceres-Negros, hoje United City), e o 1º da fase regular (Meralco, hoje Loyola)
    fica na observação;
  - 2024/25: o campeão é o 1º da fase regular;
  - United City = Ceres-Negros: um artigo só na Wikipédia ("known as Ceres–Negros until 2020"), e a RSSSF soma os 4
    títulos.

## B. Classificação e rebaixados
- **Sem rebaixado em nenhuma edição:** certo, porque a PFL não tem 2ª divisão.
  - Os 5 "Not Readmitted" de 2024 (RSSSF phil2024) ficam só com a nota. A ausência sozinha não é rebaixamento (D-140).
- **2022/23:** o United City desistiu na metade e o ADT saiu em 23/05/2023. Os dois vão para o fim, fora da
  classificação ("-." na RSSSF). Ok.
- **2025/26:** a fase regular e depois os dois grupos com os pontos somados. A classificação é a das tabelas dos grupos.
  Ok.
- **Ordem D-263/D-268:** a `phi-1` não usa o `_ordem_eliminados` (RC5-597), e não há isento. Nada a registrar.

## C. Jogos e datas
- **Amostra transfermarkt** (`revisao/PHI1/tm_amostra.py`; PFL1, saison 2019, 2023 e 2025): 255 jogos, com 254
  placares e datas iguais.
  - A diferença é um mando no grupo do título de 2025/26, em que os jogos eram todos no Rizal Memorial (PHI1-005,
    `nao-e-erro`).
  - O transfermarkt não tem os jogos de 2017.
  - A coleta já tinha conferido os placares com o ogol, a Wikipédia e o transfermarkt.
- **PHI1-001 (baixa), 2024/25 Maharlika 0-1 Cebu** (ponto da coleta):
  - a matriz da Wikipédia concorda com a RSSSF: Maharlika em casa, e o 3-0 do returno em casa do Cebu;
  - o ogol e o transfermarkt põem o Cebu em casa nos dois jogos, o que não fecha num turno e returno;
  - a regra da coleta resolve: fica a RSSSF. Falta só a nota.
- **PHI1-002 (`nao-e-erro`), 2022/23 Mendiola x Kaya** (fechado pela D-266):
  - o transfermarkt, que a coleta tinha na pasta, põe o Kaya em casa nos dois jogos e os dois no mesmo dia. Não
    desempata;
  - o fechamento se sustenta. Basta acrescentar o transfermarkt às fontes tentadas.
- **D-228:** nenhum intervalo.

## D. Gols e artilheiros
- **Autores e cartões de 2020 em diante:** das súmulas do transfermarkt. Fecham com o placar.
- **Os 5 artilheiros** (2020, 2022/23, 2024, 2024/25, 2025/26) têm duas fontes: a Wikipédia, mais a soma das súmulas ou
  a RSSSF.
- **PHI1-006 (`nao-e-erro`):** 2017 a 2019 ficam sem artilheiro, o que está certo pela D-75. A Wikipédia é a fonte
  única, e o transfermarkt não tem os gols desses anos (em 2019 dá o Mintah com 3).

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum choque.
  - "Loyola (Filipinas)", "Philippine Air Force" e "Philippine Army" já levam o país para não colidir.
  - Não há clube das Filipinas no banco.
- **PHI1-003 (`nao-e-erro`):** o Azkals Development Team e o Philippine Youth National Team ficam separados. A
  Wikipédia da 2024–25 chama o segundo de "similar to the previous Azkals Development Team". Aceito o fechamento da
  D-266.

## F. Painel
- A liga não está no banco nem no site.

## Perguntas ao Guilherme
- Nenhuma. O mando de 2024/25 (PHI1-001) segue a regra da coleta.

## Fontes
- RSSSF (tablesp/phil2017 a phil2026 e philchamp; cópias da coleta em `data/coleta/phi-1/rsssf/`).
- Wikipédia en: o artigo da liga e os das temporadas (cópias da coleta).
- transfermarkt: gesamtspielplan e torschuetzenliste PFL1 (cache em `data/cache/revisao/PHI1/`).
