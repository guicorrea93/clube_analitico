# Revisão: Campeonato Roraimense (`bra-rr-1`)

1ª revisão, 23/12/2026. Pacote do commit `e5da83b3` (`git log --oneline -1 -- data/coleta/bra-rr-1/pacote`; antes,
`fd03943f` e `bd6befd9`). Ids `BRRR1-001` a `BRRR1-009` em `achados_BRRR1.csv`. Sem decisões novas.

**Resumo.** Campeões das 73 edições certos e vices certos (2003 Baré, confirmado por três listas). Nenhum erro alto.
Médios: o título de 2005 decidido nos pênaltis aparece como empate (pênaltis entre parênteses perdidos), artilheiros
calculados com só a final (1970, 1977) e um placar de 2005. As decisões de 23/12 (vice de 2003, cidade de GAS e Náutico,
mandante de 2023) estão no pacote.

## O que foi conferido

- **Banco e site:** não está no `db/futebol.db` nem no site. Revisão só do pacote: 73 edições, 1.000 jogos, 15 clubes, 1.792
  gols com autor.
- **testar_carga:** OK (73 edições, 1.000 jogos, 6 clubes novos; aviso: São Paulo-RR sem cidade). Banco de teste apagado.
- **Varredura:** nada de fase em inglês, jogo repetido ou campeão fora do 1º; um clube com 2 jogos no mesmo dia (São
  Raimundo, 22/04/2023: `BRRR1-004`); 1961 com os pares 3 vezes (turno triplo da página, ok).

## A. Edições e títulos

- **Fontes novas:** Bola n@ Área (almanaque) e Campeões do Futebol (lista de RR). Campeão: 65 de 73 sem divergência; as 8
  são: 1967 e 1968 (decisões da coleta, com nota); 1979, 1980 e 1990, em que a Bola e o CdF trocam o River e o Atlético
  Roraima contra RSSSF, Wikipédia e FN (`BRRR1-008`, não é erro); 1985, 1993 e 1994 só o CdF. Vice: 66 sem divergência
  (1975, 1985, 1988, 1989, 1992 sem vice no pacote: só uma fonte dá).
- **2003:** vice Baré (decisão de 23/12); Bola, CdF e FN dão Baré. Ok (`BRRR1-009`).
- `BRRR1-006` (baixa): `ano_fim` de 1970 e 1978.

## B. Classificação

- Sem rebaixamentos no pacote (as páginas não marcam). Pontos por vitória 2 até 1994, 3 desde 1995. Ordem pela D-02 ok nas
  edições calculadas (1983-1986 só com parte dos jogos: limite da fonte).
- `BRRR1-007` (baixa): tabelas publicadas repetidas em 6 temporadas.

## C. Jogos

- **Amostra:** Bola n@ Área 425 jogos (2002-2015, 2021, 2022): placar 418 (as diferenças são W.O. e o `BRRR1-003`), data
  380 (diferenças de 1 a 7 dias, sem padrão). Futebol Nacional 264 jogos (1961, 1974, 1978, 1981, 1983, 1986, 1998, 1999,
  2000, 2005, 2008, 2010, 2012, 2016, 2020) e mais 81 de 2023 e 2026: placar 263 + 81, data 251 + 76. Por década: 1960s 18,
  1970s 20, 1980s 15, 1990s 49, 2000s ~330, 2010s ~190, 2020s ~100.
- `BRRR1-001` (média): pênaltis de 2005 (a final: São Raimundo 1-1 Atlético Roraima, "pk 4-3"; a final do 2º turno) e de
  2008 perdidos.
- `BRRR1-003` (média): 2005 Rio Negro 6-1 GAS (a página diz "also reported 6-1"; FN e Bola 6-1).
- `BRRR1-004` (baixa): 2023, 5 datas diferentes do FN; a rodada 4 do 2º turno, sem data na página, herdou a da rodada 3.
- **RR 2023 e 2026** (páginas novas): os 42 e 39 jogos batem com o FN nos placares; 2023 Real 3-0 Atlético Roraima com o Real
  de mandante (FN e ogol), ok; vice de 2023 GAS (FN, Bola e CdF). 1999: a final de volta na data da página (27/06; FN
  09/07): pendência da coleta, sem 3ª fonte.

## D. Artilheiros

38 edições: 28 conferem com o FN ou a Bola. `BRRR1-002` (média): artilheiros por contagem dos gols com autor onde a página
só traz a final ou parte dos jogos (1970, 1977: 1 gol) e sem 2ª fonte (1953, 1954, 1978); 2022 com um 3º nome. 1995, 2007 e
2010 de uma fonte só (o FN dá 8 e 4 gols com "?"), deixei no texto. `BRRR1-005` (baixa): autores "??", "Toinho;unknown dates"
e nomes com o caractere de substituição (2005, 2006).

## E. Clubes

- 15 clubes. Atlético Roraima, Baré, GAS, Náutico-RR, Rio Negro-RR, São Raimundo-RR, Real-RR, Monte Roraima e Progresso-RR
  com o cadastro das Séries C/D e da Copa; nenhum casado com o Náutico (PE), o Rio Negro (AM) ou o São Raimundo (AM/PA).
- **GAS e Náutico-RR:** cidade Boa Vista no pacote (decisão de 23/12); o banco ainda tem Caracaraí: falta a recarga pedida
  ao agente 1 (não é achado novo).
- Clubes só da RSSSF (Flamengo-RR, Operário-RR, Rio Branco-RR, São Francisco-RR, São Paulo-RR): nomes com "-RR", nenhum
  junto de homônimo de outro estado. Ok.

## F. Painel

Não está no banco nem no site.

## Recado da coleta (item 7)

- Tabelas que não batem (16): 2005 é o `BRRR1-003` e os pênaltis; 1986 a página diz que faltam resultados; 2006 e 2012 são
  W.O. (a tabela conta 3-0); 2004 sem 3ª fonte (FN sem jogos).
- Fases dos anos de turnos (2000, 2005-2022): conferidas por amostra (2005, 2008, 2010, 2016), ok fora dos pênaltis.

## Fontes

- RSSSF Brasil: https://www.rsssfbrasil.com/tablesr/rr2005.htm, rr2008.htm, rr2023.htm, rr199597.htm
- Futebol Nacional, resumo de RR: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=92A5DF3EA2263BA5B9604F2680360DB0550C90006FBC2CD33522FD84C35D380B&state=RR&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_rr.htm e estaduais_rr_ranking.htm
- Campeões do Futebol: https://www.campeoesdofutebol.com.br/roraima.html
- Scripts: `revisao/BRDF1/` (comuns, com o slug como argumento); saídas em `revisao/BRRR1/`.
