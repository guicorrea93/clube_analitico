# Revisão — Campeonato Gaúcho (`bra-rs-1`)

Data: 03/12/2026 (4ª rodada, grupo BRA). Revisor: subagente BRA. Nada foi corrigido.

**Resumo.** Os 106 campeões de 1919-2026 estão certos, mas o de 1933 aparece no ar como "SÃ▯O PAULO-RS", um cadastro em
dobro do São Paulo de Rio Grande; 1986 e 1987 trazem a Segunda Divisão dentro da 1ª (43 e 52 clubes), e 4 vices estão
errados. 2.773 jogos não têm data (1962-1974 inteiros), e o Futebol Nacional tem todas. 13 achados: 4 altos (1 é a
decisão D-26), 7 médios, 2 baixos.

Fonte independente: Futebol Nacional (FN), todas as edições (`revisao/BRA/fn_jogos_bra-rs-1.json`,
`fn_comparar_bra-rs-1.txt`, `fn_diferencas_bra-rs-1.csv`); FGF e UOL para 1918. Site = arquivo local (md5 igual em 03/12).

## A. Edições e títulos
- 107 edições (1918 sem jogos; 1923-1924 não disputados): campeões certos (FN e Wikipédia pt). Títulos Internacional 46 e
  Grêmio 44, como a Wikipédia.
- **BRARS1-001** (alta, no ar): campeão de 1933 "SÃ▯O PAULO-RS" (nome quebrado, sem cidade), cadastro separado do
  São Paulo-RS (print: SCRATCH/BRA/rs_1933_resumo.png).
- **BRARS1-002** (alta): vices de 1921 (Riograndense de Santa Maria), 1986 e 1993 (Internacional) e 2013 (Lajeadense).
- **BRARS1-012** (alta, decisão D-26): 1918 conta como título; a FGF diz que o honorífico não é título oficial.
- Fontes: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=9E5624EA1B14399FB52320324E3882C9202A667AD0ACEFB8B962B5632FD2B97C&state=RS&country=BR ;
  https://pt.wikipedia.org/wiki/Campeonato_Ga%C3%BAcho_de_Futebol ; https://fgf.com.br/noticia/fgf-entrega-ao-14-de-julho-trofeu-do-titulo-honorifico-do-gauchao-de-1918

## B. Classificação final
- **BRARS1-003** (alta, no ar): 1986 e 1987 com o "Second Level" da página da RSSSF: Passo Fundo vice em 1986, Elite 3º em
  1987, Brasil de Pelotas com 57 jogos (print: SCRATCH/BRA/rs_1986_class.png).
- **BRARS1-004** (média): 1984 com a 1ª fase dos turnos (Copa ACEG) na tabela.
- 1993: o Internacional, 2º do octogonal final, aparece em 8º (dentro de BRARS1-002; regra D-02).

## C. Jogos
- Total: banco 13.393, FN 12.998 (o FN inclui os regionais antes de 1961, fora do escopo). Iguais 8.866; placar 73; data
  3.114 (quase toda por data que falta no banco); só no FN 945; só no banco 1.340 (sobretudo 1984, 1986, 1987). Por década
  (iguais/FN): 1920s 42/117, 1930s 27/171, 1940s 51/111, 1950s 86/119 (regionais), 1960s 280/1393, 1970s 1275/3173 (sem
  data), 1980s 1853/2010, 1990s 2172/2740, 2000s 1494/1520, 2010s 1116/1141, 2020s 469/502. Placares: 73 diferentes em
  ~13 mil (baixo).
- Achados: **BRARS1-005** 2.773 jogos sem data; **-006** datas impossíveis (0000-00-00 em 1997, 0978 em 1978, 1947 em
  1949); **-007** 1977 com 7 dias de diferença; **-008** jogos repetidos (1995...); **-009** jogos que faltam (1962-1978,
  1996).

## D. Gols e artilheiros
- 66 edições: 61 batem com o FN; **BRARS1-013** (grafias Babalo/Ghizzoni e gols).

## E. Clubes e escudos
- 136 clubes; folha completa (SCRATCH/BRA/escudos_bra-rs-1.png): 76 sem escudo, nenhum trocado visto. Os das Séries A-D
  (Grêmio, Internacional, Brasil de Pelotas, Juventude, Caxias, Ypiranga, São José...) usam o cadastro do banco, menos o
  São Paulo de 1927-1975 (BRARS1-001).
- **BRARS1-010** (média): cadastros prováveis em dobro (BRASfL/FAR, Lajeado, Rio-Grandense, 14 de Julho/L, Dínamo,
  Gen. Osório). **BRARS1-011** (baixa): nomes da página como nome de exibição.
- Identidades decididas pela coleta (Floriano = Novo Hamburgo, 9º RI = Farroupilha, Riograndense por época) batem com o FN
  e a Wikipédia (1937, 1938, 1946 e 1939 do Rio-Grandense de Rio Grande).

## F. Painel
- Prints: Resumo 1933 e Classificação 1986 (erros visíveis). Fases fora de ordem em 1975 e 1977 (baixa, sem id).

## Seção 7 da ficha (amostra)
- 1930 (FAGET, Pelotas campeão), Floriano/NH, 9º RI = Farroupilha, Riograndense por época (1937-1946), Título do Interior
  2009 fora: batem com o FN e a Wikipédia. 1921 (FC Riograndense vice) não bate: BRARS1-002.

## Perguntas ao Guilherme
- **D-26 Gaúcho 1918:** os três campeões honoríficos contam como título? Opções A (como está), B (edição não oficial, com
  aviso, sem título) e C (tirar 1918). Recomendação: B. Detalhes em SCRATCH/decisoes_BRA.md.
