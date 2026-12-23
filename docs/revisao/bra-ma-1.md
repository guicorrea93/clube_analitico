# Revisão: Campeonato Maranhense (`bra-ma-1`)

Primeira revisão, 23/12/2026 (RC6). Ids `BRMA1-001` a `BRMA1-017` em `achados_BRMA1.csv` (o agente principal junta no
`achados.csv`); perguntas em `decisoes_BRMA1.md`. Pacote revisado: `data/coleta/bra-ma-1/pacote/`, commit atual
`dbab141b` (`git log --oneline -1 -- data/coleta/bra-ma-1/pacote`).

**Resumo.** Os 105 campeões estão certos (quatro listas). Um erro alto: **o vice de 1980 é o Maranhão, não o Moto Club** (a
fase final triangular ficou dentro do "3º Turno - Final"). Sete médios: 1977 com a 5ª fase e a fase final dentro do "4º
Turno"; **nenhuma punição de pontos entra** (2024: Tuntum -6; o mesmo em todos os estaduais); 1975 sem a fase final;
datas, mando e um adversário errados em 2005 e 2008 (duas fontes concordam); 1999 com o Pindaré em último com 32 pontos;
vices de 1927 e 1928 perdidos na leitura do Futebol Nacional; Sírio e Syrio Brasileiro separados.

## Onde está

- **Banco local (`db/futebol.db`) e site:** não está (o `dados/bra-ma-1.js` do site devolve a página inicial). Revisado só
  o pacote; nada está no ar.
- **Números:** 105 edições (67 com jogos, 38 só com pódio), 4.580 jogos, 70 clubes (51 novos no banco), 12.254 gols (26%
  com autor), sem cartões. `testar_carga` OK (105 edições, 4.580 jogos, 51 clubes novos; aviso: 9 clubes sem cidade), banco
  de teste no SCRATCH, apagado.

## A. Edições e títulos

- **Campeões:** 105 de 105 certos contra o campeoesdofutebol.com.br (105/105), o resumo do Futebol Nacional (105/105), a
  Wikipédia en (103/103) e o almanaque da Bola n@ Área (103/103). Tabela em `revisao/BRMA1/podio_fontes.txt`.
- **Vices:** Futebol Nacional 91 de 93, Wikipédia en 82 de 83.
  - `BRMA1-001` (alta): **1980**, vice Maranhão (página: "FINAL STAGE" e "Final standings: 2.Maranhão ... Final stage 2nd
    place"; Futebol Nacional, campeoesdofutebol e Bola). O pacote junta a final do 3º turno e o triangular numa fase só e
    põe o Moto Club em 2º.
  - `BRMA1-007` (média): 1927 (Sampaio Corrêa) e 1928 (Luso Brasileiro) têm duas fontes (Wikipédia + Futebol Nacional): o
    resumo do FN tem duas linhas nesses anos ("1927 (FMS)" sem campeão e "1927 (AMEA)") e a coleta leu a errada.
  - `BRMA1-008` (baixa, pergunta D1): 1941, 1944, 1946 e 1955 têm vice pelo campeoesdofutebol + uma das outras.
  - Conferidos e certos: 1977 Bacabal (a "Final Phase" da página e o FN), 1943, 1945, 1952, 1984 e 1987 (o
    campeoesdofutebol diverge, mas FN e Wikipédia concordam com o pacote), 1935 sem vice (FN dá dividido).
- **Edições:** a lista bate com o FN (1929, 1931, 1936 e 1939 fora; 1927-1929 têm duas ligas no FN, FMS e AMEA, e o pacote
  segue a AMEA, que é a dos campeões das listas). `BRMA1-012` (baixa): `ano_fim` igual ao `ano_inicio` em 1935, 1947, 1962,
  1978 e 1990, que acabam no ano seguinte.
- `BRMA1-013` (baixa): o `competicao.json` traz a observação do Potiguar ("1ª divisão do Rio Grande do Norte ... Alecrim
  e ABC"), também no PB (já no banco), SE, MS e RR.

## B. Classificação

- Varredura do pacote em todas as edições (`revisao/BRMA1/varredura_pacote.py`, cópia da do LCA1; saída em
  `revisao/BRMA1/varredura.txt`).
- `BRMA1-002` (média): 1977, a "Fifth Stage" e a "Final Phase" (com pontos de bônus) viraram "4º Turno" (43 jogos); São
  José 8º (era da fase final: 6º) e Maranhão 4º (3º na fase final).
- `BRMA1-003` (média): nenhuma punição de pontos no pacote (`ajustes = {}` no `importar.py`): 1988 Tocantins -10, 1996
  -5, 2010 Bacabal (W.O.), 2012 -6 e -3, 2024 Tuntum -6 (a tabela da página: "6.Tuntum 14 -6 ... 13"; no pacote 5º com
  19). Os 27 pacotes de estaduais têm `ajuste_pontos` 0 em todas as linhas, e as páginas de 22 deles falam em pontos
  perdidos.
- `BRMA1-006` (média): 1999, Pindaré 12º com 32 pontos, atrás de três clubes que jogaram as mesmas fases (a "Repescagem" é
  do 1º turno da página, em paralelo à 2ª fase).
- Pontos por vitória: 2 até 1994 e 3 desde 1995, certo. "Pontos fora de ordem" de 1998-2024: quem caiu antes no mata-mata
  (D-02), certo.
- Não investigado a fundo (amostra): 1983 e 1985 ("3º Turno - Desempate" depois da final do turno) e 1987 (fase final do
  2º turno antes da 2ª fase); as 145 tabelas divergentes da conferência (olhei 1977, 1980 e 1999, que viraram achados).

## C. Jogos

- **Amostra contra o Futebol Nacional** (confere o que veio da RSSSF; 31 edições baixadas; as de 1983-1997 e 2003 vêm
  vazias no FN): 1.219 jogos casados, placar 1.206 e data 1.190. Por década: 1910s 17, 1920s 4, 1940s 40, 1960s 54, 1970s 249, 1980s
  89, 2000s 403, 2010s 246, 2020s 136. Sem amostra: 1930s e 1950s (só pódio ou FN, fonte da coleta) e 1981-1999 (o FN não
  tem os jogos; a Bola começa em 2003).
- **Bola n@ Área** (todas as 15 edições do site, 2003-2015, 2021, 2022): 1.166 jogos, placar 1.146, data 1.027. Onde o FN
  também cobre (2003, 2005, 2007, 2008, 2010, 2014), 57 diferenças são só da Bola (o FN = pacote) e 12 têm as duas fontes
  contra o pacote (`revisao/BRMA1/tres_fontes.txt`).
- `BRMA1-005` (média): 2005 (Imperatriz x Sampaio em 05/01 em vez de 05/05; finais Maranhão x Moto um dia depois; Santa
  Inês 3-2 "Sampaio" que é o Moto Club), 2008 (6 datas; 4 jogos em 21/09 que são de 28/09 e explicam 5 dos 13 "clube com
  2 jogos no mesmo dia"; mando trocado nos dois jogos da fase final, com o vencedor de cada jogo trocado) e 1982 (data
  "23.11.1981" da página).
- `BRMA1-004` (média): 1975 sem a fase final (3 jogos no FN; o "FINAL STAGE:" da página está vazio).
- `BRMA1-014` (baixa): 2000, dois placares e 4 jogos do FN sem par (uma fonte só; o FN de 2000 é "com pendências").
- `BRMA1-015` (baixa): final de 1997 sem data ("First Leg [Dec 7]" não é lido; mesmo defeito do Sergipano).
- `BRMA1-010` (baixa): 3 W.O. com gols (1996 e 2001), contra a D-59.
- 2024 certo: os jogos do Tuntum na semifinal e a final de 16/04 foram anulados (página e FN) e não estão no pacote.
- Sem data: 287 jogos (1973, 1989, 1990), limite das fontes (o FN não tem esses anos; a Hemeroteca seria jogo a jogo).

## D. Artilheiros

93 anos contra o resumo do Futebol Nacional: 90 batem (`revisao/BRMA1/artilheiros.txt`). `BRMA1-011` (baixa): 1953 com
três nomes nas três fontes (D-75: tirar), 1967, 2017 e 2020 com outro número no FN, e 1990, 2025 e 2026 sem artilheiro (o FN
tem; falta a 2ª fonte). 2024 só pela contagem dos autores: a Bola n@ Área dá o mesmo (Bruno Baio, 10).

## E. Clubes

- 70 clubes; os 19 que já estão no banco (Sampaio Corrêa, Moto Club, Maranhão, Imperatriz, Bacabal, Cordino, IAPE, JV
  Lideral, Ferroviário-MA, Tocantins-MA, Viana, Coroatá, Santa Inês, Chapadinha, Caxiense, Duque de Caxias-MA, Juventude-MA,
  Luminense, Tuntum) usam o nome e a cidade do banco; nenhum clube do MA do banco ficou de fora. Os nomes novos levam "-MA"
  quando há outro igual (Ajax-MA, Fênix-MA, Vasco da Gama-MA, Santa Cruz-MA...): nenhum repete outro do banco ou de outro
  pacote (`revisao/BRMA1/clubes_banco.txt`).
- Moto Club: é o cadastro 150 (São Luís) das Séries A-D e da Copa; o Moto Clube-MT e o Moto Club de Cobija (bol-2) são
  outros. `BRMA1-016` (baixa, banco-painel): o de Cobija tem "Moto Club" como nome de época no `clube_nome`; conferir no
  painel depois da carga. O Maranhão está com "São Luis" sem acento (banco e pacote).
- `BRMA1-009` (média, pergunta D2): Sírio (1930) e Syrio Brasileiro (1933-1935).
- Conferidos, certos: Boa Vontade = Lago Verde (o ogol casa os dois em 2000-2004), Americano de Bacabal, os São José e
  Nacional de São Luís à parte dos de Ribamar e Santa Inês, "Santa Quitéria" = Luminense (2010).
- Escudos: não se aplica (fora do banco).

## F. Painel

Não se aplica: a competição não está no site.

## Recado da coleta (item 7)

- Tabelas que não batem: olhei 1977, 1980 e 1999 (viraram `BRMA1-001`, `-002` e `-006`) e 2024 (`-003`).
- 13 casos de clube com 2 jogos no mesmo dia: 5 são as datas erradas de 2008 (`-005`); os de 1972-1977 e 2025 ficaram sem
  fonte para conferir.
- Página de 1993: a varredura não achou fase sem jogo nem clube contra ele mesmo; não conferi jogo a jogo (o FN não tem 1993).

## Perguntas ao Guilherme

- **BRMA1-D1:** vice das edições sem jogos pelo campeoesdofutebol como 2ª fonte (1941, 1944, 1946, 1955)? Recomendo A (sim,
  com nota).
- **BRMA1-D2:** juntar o Sírio de 1930 ao Syrio Brasileiro de 1933-1935? Recomendo A (sim).

## Fontes

- campeoesdofutebol: https://www.campeoesdofutebol.com.br/maranhao.html
- Bola n@ Área: https://www.bolanaarea.com/estaduais_ma_ranking.htm e `estaduais_ma_<ano>.htm`
- Futebol Nacional, resumo:
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=40BB76BAA72B75D2F7EAC21ECFDA62D541FE189105AADEF2244DF3E2A9B40A36&state=MA&country=BR
  (edições: `module=championship&code=<código>`, códigos em `revisao/BRMA1/fn_resumo.json`)
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Maranhense
- RSSSF Brasil (só para ler o que a coleta leu): https://www.rsssfbrasil.com/tablesfq/ma1977.htm, ma1980.htm, ma1975.htm,
  ma1999.htm, ma2024.htm
- Scripts em `revisao/BRMA1/` (comuns ao Sergipano): `baixar.py`, `podio_fontes.py`, `fn_resumo.py`, `fn_jogos.py`,
  `bola.py`, `fn_comparar.py`, `tres_fontes.py`, `artilheiros.py`, `clubes_banco.py`, `varredura_pacote.py`,
  `ver_edicao.py`, `gera_csv.py`; cache em `data/cache/revisao/BRMA1/`.
