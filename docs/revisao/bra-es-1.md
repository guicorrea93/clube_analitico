# Revisão: Campeonato Capixaba (`bra-es-1`)

1ª revisão, 23/12/2026 (grupo RC6, prefixo `BRES1`). Pacote revisado: commit `bd6befd9` ("Coleta: decisões do Roraimense,
Piauiense e Capixaba pesquisadas em mais fontes"; o pacote veio em `80872043`). Ids `BRES1-001` a `BRES1-013` em
`SCRATCH/RC6/achados_BRES1.csv`; perguntas em `SCRATCH/RC6/decisoes_BRES1.md`.

**Resumo.** Campeões das 110 edições certos (Bola n@ Área, Wikipédia en, Futebol Nacional) e placares muito bons
(1.781 de 1.788 iguais ao Futebol Nacional nos anos que vieram da RSSSF; 1.154 de 1.170 iguais à Bola). O erro alto é o
**rebaixamento**: o pacote só lê a marca "Relegated" na linha da tabela e perde a regra escrita no texto da página
(faltam rebaixados em 1988, 2008, 2018, 2025 e 2026) e o cancelamento de 1996. Mais um clube de 1942 que o Futebol
Nacional dá como o Santos de Aribiri.

## O que foi conferido

- **Pacote:** 110 edições, 5.519 jogos, 91 clubes, 27 edições só com pódio (25 edições sem vice), como o recado e a ficha
  (o recado ainda fala em 92 clubes; o Comercial de 1951 virou o de Alegre em `bd6befd9`).
- **Banco e site:** não está no banco local (`db/futebol.db`, 0 edições) nem no site (`dados/bra-es-1.js` devolve a página
  inicial). Sem comparação banco/site x pacote.
- **testar_carga:** refeito numa pasta do SCRATCH (apagada depois): "110 edições, 5519 jogos, 65 clubes novos -> OK"
  (aviso: 1 clube sem cidade, o Vasco da Gama de 1940).
- **Varredura de tela no pacote** (`revisao/BRES1/varredura_pacote.py`, cópia da `revisao/HUN1/`): sem fase em inglês,
  clube contra ele mesmo, jogo repetido, campeão fora do 1º ou posição repetida. Os "mesmo mando repetido" de 1940-1960 são
  as páginas só com os jogos do campeão (pares "A - B 5-2, 2-2"); "data fora dos anos" são edições que acabaram no ano
  seguinte (1950-1964, 1978); "clube com 2 jogos no mesmo dia" só em 1982 e 1983 (`BRES1-006`).

## A. Edições e títulos

- **Campeões:** 110 de 110 certos contra a Bola n@ Área (lista ano a ano, 108 edições até 2024), a Wikipédia en (110) e o
  resumo do Futebol Nacional (110). A lista da Wikipédia pt (fonte da coleta) também bate.
- **Vices:** 85 edições com vice; todas batem com pelo menos duas listas. Diferenças só de nome (Santos = Santos de Aribiri
  em 1963, AA Colatina, Botafogo de Jaguaré = Conilon, Jaguaré EC) ou já decididas: 1951 Comercial de Alegre (decisão de
  22/12; as Wikipédias dão o Ordem e Progresso) e as 23 edições em que só a Wikipédia dá o vice (regra das duas fontes; a
  Bola não traz vice antes de 1969). 1984: a Bola dá o Rio Branco, mas o quadrangular final dá o Vitória (`BRES1-011`,
  não é erro).
- **Decisões conferidas:** 2014 pela RSSSF sem os 18 W.O. do Aracruz (78 jogos, os mesmos 78 da Bola); 1945 sem o Rio
  Branco 15-0 América; 1951 Comercial = o de Alegre (mesmo código do Futebol Nacional em 1951, 1994, 1995 e 2000)
  (`BRES1-012`). 1917-1929 (Taça Cidade de Vitória) com os campeões da lista da Bola, que também os conta.

## B. Classificação, rebaixados e acessos

- `BRES1-001` (alta): rebaixados que faltam. 1988 São Mateus ("*** São Mateus relegated ***"); 2008 CTE Colatina (a página
  marca os dois últimos, o pacote só o Pinheiros: o nome da linha é "CTE/Colatina"); 2018 Doze e São Mateus; 2025 Nova
  Venécia FC e Jaguaré; 2026 Capixaba e Rio Branco de Venda Nova ("bottom 2 are relegated" nas três páginas). A conferir:
  2005 (o regulamento da Bola diz que os dois piores caem), 2017, 2019 e 2020 (os dois últimos somem no ano seguinte).
- `BRES1-002` (alta): rebaixados a mais em 1996 (Mimosense e Vitória-ES): a página de 1997 diz "1996 Relegation was
  cancelled".
- Conferido contra o texto de todas as páginas (`revisao/BRES1/rebaixados_rsssf.py`) e o regulamento das edições da Bola
  (2002-2022). Os outros anos batem. Acessos: o pacote não marca (1ª divisão; é da 2ª).
- **D-02** (`revisao/BRES1/ordem_d02.py`): nenhum semifinalista ou quartas-finalista fora de ordem. Os casos de turnos
  (1942 Leopoldina Railway, 1957, 1982, 2000, 2006) são turnos com final própria, não fase alcançada.
- Pontos por vitória: 2 até 1994, 3 desde 1995; pontos = V x pv + E em todas as linhas.

## C. Jogos

- **Futebol Nacional** (só nos anos que vieram da RSSSF, para conferir a página; 32 edições): 1.788 jogos casados, placar
  1.781, data ~1.709. Por década: 1940s 74, 1950s 37, 1960s 3, 1970s 576 (todos iguais), 1980s 191, 1990s 146, 2000s 408,
  2010s 235, 2020s 118.
- **Bola n@ Área** (2002-2015, 2021, 2022): 1.170 casados, placar 1.154, data 983. Nos placares diferentes o FN dá razão ao
  pacote quase sempre (2008, 2009, 2013, 2021): a Bola erra mais que o pacote.
- `BRES1-004` (baixa): 2005, dois placares do Estrela do Norte em que FN e Bola concordam contra o pacote (a tabela da página
  fecha com o pacote): a conferir numa 3ª fonte.
- `BRES1-005` (baixa): 22 datas de 2005, 2009 e 2013 com 1-2 dias de diferença, em que FN e Bola concordam.
- `BRES1-006` (baixa): 1982 e 1983, clubes com 2 jogos no mesmo dia (datas da página, sem 2ª fonte; o FN não tem esses anos).
- `BRES1-008` (baixa): autores com lixo: 26 gols contra escritos "Nome/OG" com tipo normal; "?", "Aor?", "Marcelo Cabeção)".
- Sem amostra independente: 1917-1929, 1951, 1955-1957, 1964, 1969, 1971 e 1990 (os jogos são do próprio Futebol Nacional,
  D-60) e 1981-1989 e 1991-1998 (o FN tem esses anos "com pendências", sem jogos ou com 1-3). Defeitos antigos procurados
  (`revisao/BRES1/defeitos.py`): nenhuma série de ida e volta com um jogo só, nenhum jogo em duas temporadas; 9 jogos só do
  ogol (2015-2026), todos jogos reais (a Bola tem o de 2022).

## D. Artilheiros

62 linhas (51 temporadas) contra o resumo do Futebol Nacional: 58 batem (jogador e gols). `BRES1-007` (baixa): 2013 (14 x
9) e 2014 (Geraldo e Madison 10 x Geraldo 12): pela D-75 ficariam de fora ou com nota. O FN ainda tem artilheiro em 1953,
1990 e 2024-2026, que o pacote não tem (uma fonte só: certo pela D-75).

## E. Clubes

- 91 clubes, nenhum nome repetido no banco nem nos outros pacotes (`revisao/BRES1/clubes_banco.py`); os homônimos levam
  "-ES" (Caxias-ES, Bangu-ES, Tupy-ES...). Rio Branco-ES, Desportiva-ES, Vitória-ES, Serra, Estrela do Norte, Linhares
  EC/FC, Real Noroeste, Rio Branco de Venda Nova, Porto Vitória e os outros do banco têm o mesmo nome e cidade das Séries
  A-D e da Copa.
- **Espírito Santo FC:** Anchieta no pacote e na bra-serie-d (RC5-091), coerente; o artigo da Wikipédia pt hoje redireciona
  para o Rive AC (Alegre), mudança posterior. **Santo Antônio-ES:** Vitória no pacote, como a Wikipédia pt da Taça Brasil
  de 1961 (CL-029); no banco ainda sem cidade (a carga deve passá-la) (`BRES1-013`).
- **Cidades pelo Futebol Nacional (13):** conferidas no `clubes.csv` (Atlético e Santos de Aribiri em Vila Velha; Bangu,
  Barroso, Botafogo, Centenário, Moscoso, São Cristóvão e Tiradentes em Vitória; Mariano e Riachuelo em Aracruz; Santa
  Tereza em Santa Teresa; Vila Nova em Colatina). Só o Vasco da Gama de 1940 sem cidade.
- Os códigos de clube do FN confirmam as separações da coleta (Vilavelhense dos anos 1940 x o de hoje; Ferroviário x Vale
  do Rio Doce x Desportiva; o Santo Antônio de 1940 a 1989 um só) e contradizem duas:
  `BRES1-003` (média): o Santos de 1942 tem o código do Santos de Aribiri (pergunta D1); `BRES1-010` (baixa): os Comerciais
  de 1991 e 2000 trocados no FN em relação aos participantes da RSSSF (pergunta D2, recomendo manter a RSSSF).
- `BRES1-009` (baixa): o Sport Capixaba era o "Sport Clube Linharense" (Linhares) em 2016 (Wikipédia pt; FN "Sport
  Linharense").
- Escudos: a competição não está no painel; não conferidos.

## F. Painel

Não está no site nem no banco: nada a ver na tela. A varredura foi feita no pacote (acima).

## Recado da coleta (item 7)

- Tabelas divergentes de 2001, 1996, 1985, 1982, 1997, 1981 e o 1994 trocado: o FN não tem jogos desses anos e a Bola começa
  em 2002: sem 2ª fonte (limite da fonte).
- Páginas só com os jogos de um clube (1940, 1942, 1945, 1953, 1954, 1958, 1959): os 111 jogos de 1940-1959 que o FN
  também tem batem (placar 111 de 111; data 110).
- Fases dos anos de turnos: sem fase fora de ordem nem "Final" com jogos demais na varredura.

## Perguntas ao Guilherme

- **BRES1-D1:** o Santos de 1942 é o Santos de Aribiri (mesmo código no Futebol Nacional)? Recomendo juntar.
- **BRES1-D2:** Comercial de 1991 e de 2000: manter a RSSSF (1991 Alegre, 2000 Muqui) ou seguir o FN (trocados)? Recomendo
  manter a RSSSF.

## Fontes

- Bola n@ Área: https://www.bolanaarea.com/estaduais_es.htm (edições `estaduais_es_<ano>.htm`; lista
  `estaduais_es_ranking.htm`).
- Futebol Nacional, resumo do Espírito Santo:
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=75BA030D5A70BE4DC03DE787A458F0628B3CACD2690956C4712CABDE6B6608F4&state=ES&country=BR
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Capixaba; pt: https://pt.wikipedia.org/wiki/Campeonato_Capixaba_de_Futebol_Masculino
  (os artigos de cada edição da Wikipédia pt não existem mais: "missingtitle").
- RSSSF Brasil (páginas da coleta, só leitura): https://www.rsssfbrasil.com/tablesae/es1988.htm, es1997.htm, es2008.htm,
  es2018.htm, es2025.htm, es2026.htm.
- Federação (futebolcapixaba.com): só o calendário atual; sem histórico de campeões.
- Scripts (um só para os três estaduais, com o slug como argumento): `revisao/BRES1/` (`comum.py`, `baixar.py`, `podio.py`,
  `varredura_pacote.py`, `ordem_d02.py`, `bola_jogos.py`, `fn.py`, `comparar.py`, `terceira.py`, `artilheiros.py`,
  `rebaixados.py`, `rebaixados_rsssf.py`, `defeitos.py`, `clubes_banco.py`, `wiki_clubes.py`); cache em
  `data/cache/revisao/BRES1/`; saídas em `SCRATCH/RC6/BRES1/`.
