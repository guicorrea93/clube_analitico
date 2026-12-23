# Revisão: Campeonato Sergipano (`bra-se-1`)

Primeira revisão, 23/12/2026 (RC6). Ids `BRSE1-001` a `BRSE1-018` em `achados_BRSE1.csv` (o agente principal junta no
`achados.csv`); pergunta em `decisoes_BRSE1.md`. Pacote revisado: `data/coleta/bra-se-1/pacote/`, commit atual `e5da83b3`
(`git log --oneline -1 -- data/coleta/bra-se-1/pacote`; antes `51da2c55`).

**Resumo.** Os 103 campeões estão certos e não há erro alto. Oito médios: o **Santa Cruz de Estância duplica o "Santa
Cruz-SE"** do banco; o jogo do Lagartense na 1ª rodada de 1998 está com o Lagarto EC; **1982 tem título dividido e
"vice"** (RC5-005/006 de novo); nenhuma punição de pontos; datas perdidas ou erradas em três formatos da página ("[Mar 04
and 11, 1951]", "Leg 1 [..]", rodada sem data); e placares e datas de 2005, 2009, 2015 e 2018 contra duas fontes. O
Olímpico de 1997 e o Lagartense de 1998 estão certos separados. As páginas novas de `e5da83b3` não tiraram jogo nem mudaram
placar ou pódio; pioraram 4 datas de 2010 e os nomes das fases de 2022.

## Onde está

- **Banco local e site:** não está (o `dados/bra-se-1.js` do site devolve a página inicial). Revisado só o pacote; nada está
  no ar.
- **Números:** 103 edições (78 com jogos, 25 só com pódio), 7.119 jogos, 55 clubes (40 novos), 18.767 gols (16% com autor),
  sem cartões. `testar_carga` OK (103 edições, 7.119 jogos, 40 clubes novos; aviso: 6 sem cidade), banco de teste no SCRATCH,
  apagado.

## Páginas novas de e5da83b3 (regressão contra 51da2c55)

`revisao/BRSE1/regressao.py` (saída `regressao.txt`) casa os jogos das duas versões por temporada, par de clubes e placar:

- **Nada sumiu:** nenhum jogo de outra temporada saiu ou mudou de placar; campeões, vices e classificações iguais, fora
  1990, 1991 e 1997 (novos: 72, 119 e 175 jogos; vice de 1991 e 1997 Confiança, Wikipédia + tabela) e 2022 (1 jogo a mais,
  W.O. Maruinense x Atlético Gloriense de 26/01, que leva o Gloriense de 7º a 6º).
- **2005 e 2007:** só os nomes das fases ("Fase única"; o quadrangular final de 2007 vira "Fase final", melhor). Rebaixados
  marcados em 2005, 2007 e 2010 (antes vazios), pelas marcas "Relegated" da página.
- **2010:** 22 datas trocadas; 18 melhoraram (batem com o Futebol Nacional) e 4 pioraram (FN e Bola n@ Área dão a do ogol):
  `BRSE1-009` (baixa). Autores entraram (275 gols com autor).
- **2022:** semifinal "2º Turno - Semifinal" e final "Terceira fase" (eram "Semifinal" e "Final"): `BRSE1-009`.
- **1997 (página nova):** a 5ª rodada herdou a data da 4ª (9 clubes com 2 jogos em 16/03): `BRSE1-007`.

## A. Edições e títulos

- **Campeões:** 103 de 103 certos. Futebol Nacional 100/103 e campeoesdofutebol 100/103: as diferenças são 1946 e 1947
  ("Olímpico", que é o cadastro "Pirambu" do pacote) e 2000 (sub judice; Sergipe com nota pela decisão do Guilherme de
  22/12). Wikipédia en 99/101. Tabela em `revisao/BRSE1/podio_fontes.txt`.
- **Vices:** FN 61 de 62 (1959: o "Pirambu" do pacote é o Olímpico do FN; certo). Wikipédia en e campeoesdofutebol divergem
  em 1945, 1948, 1949, 1955, 1969, 1999 e 2001, onde o pacote segue FN + Wikipédia pt ou FN + tabela: certo.
- `BRSE1-003` (média): 1982, título dividido Itabaiana/Sergipe com vice Confiança (3º); D-07 manda sem vice (FN e
  campeoesdofutebol não dão vice).
- `BRSE1-010` (baixa, pergunta D1): 1962-1967 e 1983 sem vice; o campeoesdofutebol dá os mesmos da Wikipédia pt.
- `BRSE1-011` (baixa): 1955 só com pódio; o FN tem os 3 jogos da final.
- `BRSE1-014` (baixa): `ano_fim` igual ao `ano_inicio` em 18 edições que acabam no ano seguinte (214 jogos).
- `BRSE1-015` (baixa): observação do Potiguar no `competicao.json`.

## B. Classificação

- Varredura do pacote em todas as edições (`revisao/BRMA1/varredura_pacote.py bra-se-1`; saída
  `revisao/BRSE1/varredura.txt`).
- `BRSE1-004` (média): nenhuma punição (1990, 2005, 2009, 2010, 2012, 2015 nas páginas).
- `BRSE1-008`: 2018 com o hexagonal dentro da "Primeira fase" (FN e Wikipédia: "Hexagonal").
- "Pontos fora de ordem" (32 casos): os que olhei (1997, 2000, 2012) são quem caiu antes (D-02). "Final com jogos
  demais" em 1947, 1949, 1952 e 1960: finais de 3 jogos + desempate, certo pela página.

## C. Jogos

- **Amostra contra o Futebol Nacional** (42 edições baixadas; 1966, 1984, 1989-1991, 1996 e 1997 vêm vazias no FN): 2.390
  jogos casados, placar 2.353, data 2.306. Por década: 1940s 9, 1950s 12, 1960s 173, 1970s 802, 1980s 166, 2000s 297, 2010s
  582, 2020s 378. As 35 diferenças de 1976 são erro do FN (troca nomes; `BRSE1-018`, não é erro). 1969 é fonte da coleta
  (D-60) e conta só como conferência.
- **Bola n@ Área** (15 edições, 2002-2015 e 2022): 1.366 jogos, placar 1.303, data 1.192. Onde o FN também cobre (2005,
  2009, 2010, 2013, 2015, 2022), 53 diferenças são só da Bola e 23 têm as duas fontes contra o pacote
  (`revisao/BRSE1/tres_fontes.txt`).
- `BRSE1-008` (média): 2005 (Riachuelo 1-1 Olímpico, não 2-2; uma data), 2009 (São Domingos 3-0 Guarany, não 2-0; 4 datas
  da 2ª fase e a da final), 2015 (11 jogos um dia depois) e 2018 (1º jogo da final em 07/04, não 06/05).
- `BRSE1-005` (média): 1950 e 1952, a data com o ano no fim ("[Mar 04 and 11, 1951]", "[Apr 12, 19 and 26, 1953]"): as
  finais ficam um ano antes (por isso a final de 1950 aparece antes da fase regional).
- `BRSE1-006` (média): 49 jogos sem data com a data na página ("Leg 1 [Mar 15, 1953]"; 1945-1958, 1982, 1991, 1992).
- `BRSE1-002` (média): 1998, Itabaiana 2-0 "Lagarto" (15/02) é do Lagartense.
- Sem data ainda: 1972 (83 jogos; o FN tem, a coleta já listou).

## D. Artilheiros

46 anos com artilheiro no pacote e no FN: 46 batem. `BRSE1-013` (baixa): faltam 2021-2024 e mais 6 anos que o FN tem (D-75:
falta a 2ª fonte). 2025 e 2026 pela contagem dos autores (o FN confirma 2025).

## E. Clubes

- 55 clubes; 15 já no banco usam o nome e a cidade de lá (Confiança, Sergipe, Itabaiana, Lagarto EC, Lagarto, Lagartense,
  Pirambu, América-SE, Amadense, Estanciano, Falcon FC, Frei Paulistano, Maruinense, River Plate-SE, São Domingos-SE).
  `BRSE1-001` (média): o "Santa Cruz (Estância)" é o "Santa Cruz-SE" do banco (Taça Brasil 1960 e 1961), único clube de SE
  do banco que o pacote não usa. Nenhum outro nome repete clube do banco ou de outro pacote (`revisao/BRSE1/clubes_banco.txt`).
- **Olímpico de 1997 e Olímpico Lagartense de 1998** (`BRSE1-016`, não é erro): o Olímpico FC (Aracaju, 1931; 15728, hoje
  Olímpico Pirambu) foi para Itabi em 1996 e para Carmópolis e Lagarto em 1997, terminou em último, foi rebaixado e voltou
  em 2000 (Wikipédia pt do clube; cabeçalho de 2000 da RSSSF: "OLÍMPICO Futebol Clube (Aracaju)"). O campeão de 1998 é o
  Atlético Clube Lagartense (3323), fundado em 11/08/1992, que entrou na 1ª divisão de 1998 na vaga do Gararu (Wikipédia pt);
  os dois jogam o mesmo estadual em 2000 e 2006-2007. Pela D-29 a (mudança de cidade = mesmo clube) o 1997 fica no 15728; pelo
  caso Pas Hamedan (sem prova de continuidade = separado) o 1998 fica no 3323. Como está. Não precisa pergunta.
- `BRSE1-012` (baixa): o cadastro "Pirambu" leva só a cidade de hoje; a D-29 a pede as cidades de cada época na observação
  e o nome de época "Olímpico" (D-03) até 2000.
- Conferidos, certos: os três Olímpicos (FC de Aracaju, EC de Itabaianinha, os dois em 1996), Lagarto EC (até 1998) x
  Lagarto FC (2009), São Cristóvão de Carmópolis x São Cristóvão-SE, Itabaiana Coritiba = Coritiba-SE.
- Escudos: não se aplica (fora do banco).

## F. Painel

Não se aplica: a competição não está no site.

## Recado da coleta (item 7)

- Tabelas que não batem (123 contra 147): olhei 1982 (`-003`), 1997 (`-007`), 1998 (`-002`) e 2018 (`-008`).
- 18 casos de clube com 2 jogos no mesmo dia (agora 27 com 1997): 1997 é a data herdada (`-007`); 2006 (8 clubes em 09/04),
  1977 e 1996 não conferidos (o FN não tem 1996; a Bola de 2006 também tem 09/04).

## Perguntas ao Guilherme

- **BRSE1-D1:** vices de 1962-1967 e 1983 pelo campeoesdofutebol como 2ª fonte? Recomendo A (sim, com nota), junto com a
  BRMA1-D1.

## Fontes

- campeoesdofutebol: https://www.campeoesdofutebol.com.br/sergipe.html
- Bola n@ Área: https://www.bolanaarea.com/estaduais_se_<ano>.htm (2002-2015, 2022)
- Futebol Nacional, resumo:
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=ACD23E375E5EF923D85C183DDB89150ED8465DAC539BE5271BE0784626716A9C&state=SE&country=BR
  (códigos das edições em `revisao/BRSE1/fn_resumo.json`)
- Wikipédia pt: https://pt.wikipedia.org/wiki/Olímpico_Pirambu_Futebol_Clube,
  https://pt.wikipedia.org/wiki/Atlético_Clube_Lagartense, https://pt.wikipedia.org/wiki/Campeonato_Sergipano_de_Futebol_de_2018
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Sergipano
- RSSSF Brasil (para ler o que a coleta leu): https://www.rsssfbrasil.com/tablessz/se1950.htm, se1952.htm, se1982.htm,
  se1997.htm, se1998.htm, se2000.htm
- Scripts: `revisao/BRSE1/regressao.py`, `revisao/BRSE1/gera_csv.py` e os comuns de `revisao/BRMA1/` (com `bra-se-1` ou
  `BRSE1`); cache em `data/cache/revisao/BRSE1/`.
