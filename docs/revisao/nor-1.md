# Revisão: Campeonato Norueguês (`nor-1`)

Data: 03/12/2026 (4ª rodada). Revisor: grupo EUD. Achados com prefixo `NOR1`.

**Resumo.** Os dados são muito bons: de 1963 a 2025, 10.458 de 10.474 placares e 820 de 825 linhas de tabela batem com o
rsssf.no (fonte que a coleta não usou), e os 80 campeões batem. Erros: 5 rebaixados sem marca (erro de código que se repete
no `sui-1` e no `aut-1`), um jogo decidido pela NFF em 1996 tratado como empate, um mando trocado (1971) e datas.
Nada alto está visível no site (a marca "rebaixado" não aparece na tela).

## Pacote x banco x painel
- 80 edições, 12.368 jogos, 128 clubes no pacote, no banco e em `painel/dados/nor-1.js`; o arquivo do site é igual ao local
  (md5). Campeão, vice, número de jogos e de clubes por edição: iguais nos três (`revisao/EUD/comparar.py`).
- Nenhum clube com jogos fora da classificação (`revisao/EUD/fora_tabela.py`); país Noruega (NOR, UEFA) certo.

## A. Edições e títulos
- 80 campeões contra a it.wikipedia (Albo d'oro da Eliteserien): 80 iguais. Vices e 3º de 1963 a 2025 conferidos pela tabela
  final do rsssf.no (63 temporadas): iguais. Escopo (sem 1914-16, 1939/40 e a copa) é decisão do Guilherme (25/11).
- Fontes: https://it.wikipedia.org/wiki/Eliteserien ; http://www.rsssf.no/<ano>/First.html (1963-1990) e Premier.html.

## B. Classificação
- 825 linhas (1963-2025) contra o rsssf.no: 820 iguais. Diferenças: **NOR1-001** (1996, Vålerenga x Kongsvinger: a NFF
  deu a vitória ao Kongsvinger; tabela oficial 36 e 27 pontos), **NOR1-005** (1973, ordem de Mjøndalen e Raufoss empatados
  em tudo) e uma linha de 1987 que o meu leitor não leu (pênaltis).
- Rebaixados: **NOR1-002** (alta, só no banco) — 1980 Molde, 1983 HamKam, 1987 HamKam e Start, 1988 Djerv 1919 sem marca.
  Causa: `clubes_de` junta as tabelas do play-off do artigo seguinte. Lista: `revisao/EUD/nor1_rebaixados_sem_marca.txt`.
- Norgesserien (1937/38, 1938/39, 1947/48): ordem pelo mata-mata e depois pelo grupo; a tela não mostra pontos (só J/V/E/D), o
  que é coerente. Hovedserien com "Grupos" e "Final": ok. 1987: pontos certos pelo ajuste dos pênaltis (NOR1-007 é só o texto).

## C. Jogos
- rsssf.no, 1963-2025 (todas as temporadas): 10.474 jogos comparados, 10.458 placares iguais. Os 16 que não casaram são erros
  de digitação do rsssf.no (2018: 13 jogos do Ranheim sem o hífen; 2015, 2016, 2019: um jogo cada), e o transfermarkt confirma o
  pacote nesses anos.
- transfermarkt, 6 temporadas (1982, 1984, 1987, 1995, 2017, 2018): todos os placares iguais onde ele tem os jogos.
- **NOR1-003**: 1971, Hødd x Fredrikstad com o mando trocado nos dois jogos.
- **NOR1-004**: datas — 10.199 iguais ao rsssf.no, 192 com 1 dia e 68 com 2+ dias (lista em
  `revisao/EUD/nor1_datas_divergentes.txt`). Sete confirmadas por duas fontes (1987, rodada de 15/07; 1995 Stabæk x Tromsø;
  2018 Lillestrøm x Brann). O bloco de 1982 (7 dias) o transfermarkt dá como o pacote: fica dúvida.
- Sem jogos até 1960/61 fora a matriz da Wikipédia en (base da coleta): **não deu para conferir** 1937/38-1961/62 (o rsssf.no
  não tem essas temporadas; a no.wikipedia só tem as tabelas).
- Varredura (`revisao/EUD/varredura.py`, `datas_repetidas.py`): nada de clube com 2 jogos no mesmo dia nem jogo repetido.
  "Grupo Grupo" (1948/49-1960/61) é só o rótulo "Grupos: Grupo A" — na tela aparece certo.

## D. Gols e artilheiros
- 76 temporadas contra a it.wikipedia: 71 iguais; diferenças em 1982, 2012 e 2014 (**NOR1-006**, a conferir com 3ª fonte).

## E. Clubes e escudos
- 128 clubes, nenhum nome repetido no banco. Clube x departamento de futebol juntos e refundados à parte (Sarpsborg, Kristiansund,
  Sandefjord): coerente com a regra; nada a decidir.
- Escudos: folha de contato de todos (`SCRATCH/EUD/folha_escudos.png`): 52 com escudo, todos certos à vista, menos o Sandefjord BK
  com o do Sandefjord Fotball; 76 sem escudo, quase todos da Norgesserien (**NOR1-008**).

## F. Telas no site
- Pódio, Classificação 1937/38, 1987 e 1996, Jogos 1948/49: sem erro de tela. 1987: o cartão diz "empate vale 1" sem falar dos
  pênaltis (**NOR1-007**). O Por clube dos 47 clubes sem jogo (Norgesserien) quebra: já registrado (PN4-003).

## Perguntas ao Guilherme
- Nenhuma.
