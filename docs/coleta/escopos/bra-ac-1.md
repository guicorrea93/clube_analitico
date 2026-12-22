> **Aprovado pelo Guilherme em 22/12/2026, com as recomendações de cada decisão (seção "Decisões para o Guilherme").** Pesquisa feita em paralelo por um agente por estado; a RSSSF Brasil estava fora do ar, e as páginas vieram do Internet Archive (onde vieram). Escopo de `bra-ac-1`.

# Proposta de escopo: Campeonato Acreano (`bra-ac-1`, 23º do RNF)

Pesquisa de 22/12. Dados nesta pasta: `accamp.htm`, `rsssf/ac{ano}.htm` (50 páginas), `arquivo_capturas.json` (capturas do
Internet Archive por ano), `wiki_ac.txt`, `fn_resumo_ac.html`, `fn_codigos_ac.json`, `fn_podio_ac.json`, `fn_extra_ac.json`
(Torneio Início, artilheiro, status do FN), `fn_jogos_ac.json`, `campeoes_ac.json`, `cobertura_ac.json`, `ogol_comp.html` e
`ogol_{2000,2002,2004,2008}.html`.

**Acesso à RSSSF:** o rsssfbrasil.com caiu no meio da pesquisa (recusa conexão desde a tarde de 22/12) e, quando responde,
às vezes devolve uma página "Bot Verification" (reCAPTCHA). Baixei direto `accamp.htm`, `current.htm` e as páginas de
1921, 1930, 1946-1949 e 1951 (e confirmei 404 em 1919-1955, fora essas). O resto veio do **Internet Archive** (última
captura com 200; capturas de 2023-2026, salvo indicação): 1957, 1973, 1976, 1978, 1980, 1984, 1988-2024. A captura
mais recente de 1992 era a tela de robô; usei a de 07/12/2023. **Não deu para conferir:** a página de 2026 (ligada em
`current.htm`, sem captura no Archive) e a existência de páginas sem link em 1956, 1958-1972, 1974, 1982, 1983, 1985 e
1986 (sem captura; o Archive dá 404 antigo em 1975, 1977, 1979, 1981, 1987 e 2025).

## Era amadora x profissional (o que cada fonte conta)
- **Wikipédia:** "Fase Amadora" 1919-1988 (1919-1920 como "Campeonato Riobranquense", 1921-1946 Liga Acriana de Esportes
  Terrestres, 1947-1988 Federação Acriana de Desportos) e "Fase Profissional" desde 1989. Conta tudo junto: 99 edições
  (1919-2026, com 1929 e com 1962 em dobro).
- **RSSSF:** lista única 1919-2024, sem separar amador e profissional; só marca a entidade (LAET 1921, FAD 1947, FFEAC
  1989, FFAC 2000). 1919 e 1920 sem nota de "unofficial" (fonte: revista da FFAC de 2011).
- **Futebol Nacional:** lista única 1919-2026; 1919 e 1920 "Não é considerada uma competição oficial"; 1988 "Último
  campeonato amador". Marca 1922-1927, 1929 e 1931-1934 como "Não realizado".
- **ogol:** edições 1919-1921, 1928-1930 e 1935-2027 (tem 1929; 1962 numa só edição).

## 1. Edições
- **1919 a 2026, 98 edições** (96 anos; 1962 conta duas). Ficam de fora 1922-1927 e 1931-1934 (não disputados: as três
  fontes concordam), 1929 (decisão 2) e 2027.
- 1962 tem dois campeonatos (o último do Território e o primeiro do Estado): duas edições, temporadas "1962 Territorial"
  e "1962 Estadual" (regra "duas edições no mesmo ano" do plano de coleta).

## 2. Campeão
RSSSF (`tablesae/accamp.htm`, até 2024), Wikipédia e Futebol Nacional concordam em todos os anos, menos:
- **1929:** só a Wikipédia (Rio Branco, citando o jornal O Acre de 29/12/1929; sem vice). RSSSF: "not played"; FN: "Não
  realizado"; o ogol tem uma edição 1929.
- **1930:** RSSSF (lista e página: Militar 1º, Acreana 2º, empatados em pontos) e Wikipédia: A.A. Militar. FN: A.A.
  Acreana ("Pipiras") campeã e Militar vice, com a nota "confirmar se a ordem dos 2 primeiros está correta". Fica
  Militar (duas das três).
- **1962:** RSSSF e Wikipédia: Territorial = Rio Branco, Estadual = Atlético Acreano. O FN dá os mesmos dois campeões com
  os rótulos trocados ("1962 (Estadual)" = Rio Branco). Fica o das duas.
- **1978:** as três listas dão o Juventus, mas a página de 1978 da RSSSF (atualizada em 2010) diz "Juventus lost title due
  to use of an irregular player. Rio Branco declared champions"; o FN anota "há fontes que dão o Rio Branco" (e conta caso
  igual em 1977: Rio Branco proclamado pelo TJD/STJD em 1978). Decisão 4.
- 2025 (Independência) e 2026 (Santa Cruz) pela Wikipédia e pelo FN.
- Notas (as três concordam): 1957 Rio Branco (RSSSF e FN: "às vezes atribuído ao Independência"; o FN segue a FFAC);
  1959 Independência (FN: "confirmar o campeão"); 1960 Rio Branco.

## 3. Vice (duas das três: Wikipédia, Futebol Nacional e a tabela da página da RSSSF)
- Wikipédia e FN concordam em todos os anos, menos: **1946** (Wikipédia América, FN Fortaleza; a página dá América em
  2º: fica América), **1951** (FN: vice dividido entre Boulevard e Independência, 2º turno cancelado; Wikipédia e página:
  Independência, que fica), **1930** (Acreana: Wikipédia e página) e **1962** (pares trocados; segue o campeão).
- Sem vice na Wikipédia nem no FN, e sem página: **1940, 1941, 1943, 1944, 1945** (vice indefinido).

## 4. Jogos
- **RSSSF** (`tablesae/ac{ano}.htm`), **50 edições**: 1921, 1930, 1946-1949, 1951, 1957, 1973, 1976, 1978, 1980, 1984 e
  1988-2024. Páginas não ligadas na lista, mas que existem: 1948, 1949, 1951 e 1988. Só a final ou 1 jogo: 1949, 1973,
  1978, 1980 e 1988 (o FN também tem 1-2). 1992 só traz a campanha do Rio Branco (9 jogos; FN 0).
- **D-60 (página com menos de 90% dos jogos do FN, vão pelo FN):** 1993 (14 x 33: página só com a campanha do
  Independência), 2009 (23 x 51), 2016 (6 x 45: página parada na 1ª rodada), 2022 (25 x 40) e 2024 (2 x 41: página só
  com o regulamento). 2009, 2016 e 2024 são capturas do Archive: rever na página viva quando o site voltar.
- **O FN é fraco nos anos profissionais:** 0 ou 1 jogo em 1989-1992, 1994-1996, 2001, 2003, 2004 e 2006 (aí a RSSSF tem
  11-47 jogos). Contagem completa em `cobertura_ac.json`.
- **ogol:** de 2002 a 2026 (2000 sem jogos; 2001 não testado por causa do limite de 5 páginas; 2002 tem 30, 2004 44 e
  2008 50 jogos).
- **Futebol Nacional (sem página, 10 ou mais jogos):** 1950 (23 com placar de 30), 2025 (31; a página dava 404 em
  dez/2025) e 2026 (33; a página está ligada em `current.htm`, mas não deu para ler: usar a RSSSF se abrir).
- **3 a 9 jogos, sem página (decisão 3):** 1919 (FN 4, completude 56,5%), 1920 (FN 6, 58,2%) e 1958 (FN 4, 58,8%).
- **Só pódio (sem página e 0-2 jogos em todas as fontes): 42 edições** — 1928, 1935-1945, 1952-1956, 1959-1972 (1962 em
  dobro), 1974, 1975, 1977, 1979, 1981-1983 e 1985-1987.
- Conta: 50 com página + 3 pelo FN + 3 de 3-9 jogos + 42 só pódio = 98.

## 5. Decisões para o Guilherme
1. **1919 e 1920 (Campeonato Riobranquense):** entram? O FN diz "não é considerada uma competição oficial"; a RSSSF e a
   Wikipédia contam (a Wikipédia como 1ª e 2ª edições; fonte de ambas: a revista da FFAC). **Recomendo entrar**, com nota:
   duas das três fontes e a publicação da federação contam.
2. **1929:** **recomendo ficar de fora** (RSSSF e FN dizem que não houve; só a Wikipédia, com um jornal, dá o Rio Branco,
   sem vice e sem jogos).
3. **1919, 1920 e 1958 com 4, 6 e 4 jogos no FN:** **recomendo entrar com os jogos do FN** (1919-1920 são torneios de 3-4
   clubes: 4-6 jogos é boa parte do campeonato).
4. **1978:** **recomendo Juventus**, com nota (as três listas, inclusive a da própria RSSSF atualizada em 2025, contra uma
   página de 2010 que dá o Rio Branco por tapetão).
5. **1962 em duas edições** ("1962 Territorial" Rio Branco e "1962 Estadual" Atlético): **recomendo duas**, como as três
   fontes (o FN só troca os rótulos).

## 6. Notas técnicas para a construção
- **RSSSF:** pasta `tablesae/`. `accamp.htm` em UTF-8 com BOM; muitas páginas antigas em latin-1 (acentos viram "�" se
  lidas como UTF-8: 1949, 1973, 1978, 1988, 2009). Notas [a] 1957 e [b] 1962. Formatos variados: 1921 texto corrido com
  Torneio Início ("Torneio Initium") antes do campeonato (separar); 1951 com jogos "n/p" (não disputados); 1957 com
  jogo anulado ("points given to Independência"); 1978 e 1988 com travessão cp1252 no placar ("5–1", "2 – 0"); 1992 "RIO BRANCO 2-0 ADESG, em Senador
  Guiomard" (data dd.mm.aaaa antes). Conferir que nenhuma página é a tela "Bot Verification" (veio assim a 1992 e a 1946
  do Archive).
- **Wikipédia pt:** "Campeonato Acriano de Futebol" (com "Acreano" redireciona). Tabela da seção "Campeões": colunas
  Ed. | Ano | Campeão | Placar | Vice | Semifinalista | Semifinalista | Part. (o "Placar" fica entre campeão e vice).
  Clubes em links `[[Rio Branco Football Club|Rio Branco]]` depois de uma bandeira `[[Imagem:...]]`/`[[Ficheiro:...]]`;
  ano às vezes em link (`[[Campeonato Acriano de Futebol de 2012|2012]]`) ou com `<ref>`; 1962 como "1962<br>Território" e
  "1962<br>Estado"; vice "desconhecido" em 1940-1945 (em 1940 a célula vem na coluna do placar). Linhas "colspan=8" nos
  anos sem certame. Leitor em `wiki_ler.py`.
- **Futebol Nacional:** resumo `name=FCEF919AE5CF58E35915306F065D0FC86C85CC2B8D9E538C9FBDD03E59D8FF77&state=AC`; colunas
  Status | Temporada | Campeão | Vice | Torneio Início | Artilheiro (não há 3º: em `fn_podio_ac.json` o 3º é "-").
  "Atlético" = Atlético Acreano; "Associação Athletica" (1930) = A.A. Acreana; 1951 com vice "Boulevard / Independência
  (*) Dividido".
- **ogol:** `campeonato-acreano`, título "Campeonato Acreano"; ids das edições no `<select>` de `ogol_comp.html` (1962 =
  135767; 2026 = 209769).
- **Clubes no cadastro comum (uf AC):** 3425 Rio Branco-AC, 3121 Atlético-AC, 3287 Independência, 3320 Juventus-AC,
  3524 Vasco da Gama-AC, 3109 Andirá-AC, 3460 São Francisco FC-AC, 61587 Galvez EC (todos de Rio Branco), 3085 ADESG
  (Senador Guiomard), 102079 SC Humaitá (Porto Acre), 15290 Náuas (Cruzeiro do Sul), 15291 Plácido de Castro. **Falta o
  Santa Cruz (campeão de 2026).**
- **Riscos de identidade:** vários "Militar" nos anos 1919-1938 (Militar F.C. de 1919, A.A. Militar campeã de 1930 e
  "Militar FBC" vice de 1938; no FN têm códigos diferentes); "Acreano Sporting Club" (1921) x "Associação Athletica
  Acreana" (Pipiras, 1930) x Atlético Acreano (campeão desde 1952): não confundir; "América", "Fortaleza", "Comercial",
  "Boulevard", "Imperial", "Vila Ivonete", "Botafogo", "Floresta", "Internacional" e "Amapá" (1930-1988) são clubes de Rio
  Branco, não os de outros estados; "Grêmio Sampaio" (1967) x "Grêmio Acreano" (anos 1990). O "Atlético Clube Juventus"
  tem "Atlético" no nome: cuidado ao casar por substring com o Atlético Acreano.
- Ficam para a etapa 4: a 2ª divisão (há no FN, na Wikipédia e na RSSSF: `ac2camp.htm`), o Torneio Início (páginas
  `ac{ano}in.htm`) e as taças/turnos.
