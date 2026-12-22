> **Aprovado pelo Guilherme em 22/12/2026, com as recomendações de cada decisão (seção "Decisões para o Guilherme").** Pesquisa feita em paralelo por um agente por estado; a RSSSF Brasil estava fora do ar, e as páginas vieram do Internet Archive (onde vieram). Escopo de `bra-ap-1`.

# Proposta de escopo: Campeonato Amapaense (`bra-ap-1`, 27º do RNF)

**Atenção:** a RSSSF Brasil ficou FORA DO AR durante toda a pesquisa (22/12; conexão recusada/tempo esgotado em
`rsssfbrasil.com`, mais de uma hora de tentativas; web.archive.org também inacessível daqui). Só deu para ver que a pasta
é `tablesae/` (link `tablesae/ap2026.htm` em `current.htm` e `tablesae/apcamp.htm` respondendo 200 no primeiro teste).
Este escopo está montado com Wikipédia, Futebol Nacional e ogol; a parte da RSSSF (campeões da lista, páginas por ano,
anos "unofficial"/"shared") fica para conferir quando o site voltar (`python -I rsssf.py` nesta pasta baixa tudo).

## 1. Edições

- **1944 a 2026, 81 edições** (era amadora 1944-1990: 46 edições; profissional 1991-2026: 35 edições).
- Ficam de fora: **1996** (não disputado: Wikipédia "Não disputado" e Futebol Nacional "Não realizado") e **2027**.
- **1949: decisão do Guilherme** (ver item 5). A Wikipédia dá "Não disputado" (site da FAF), com nota de que "algumas
  fontes confiáveis" (livro *Bola de Seringa*, Leonai Garcia) dão o Macapá campeão; o Futebol Nacional dá Macapá campeão e
  Amapá vice, com status "Desconhecido" e a nota "Algumas fontes informam que esta competição não foi realizada". O ogol
  não tem 1949 (o seletor pula de 1948 para 1950). Proposta: fica de fora (fica 81 edições, o número da Wikipédia/FAF).
- O que cada fonte conta: a Wikipédia (caixa) diz "81 desde 1944, 35 como profissional", com duas tabelas separadas
  (Fase amadora 1944-1990 e Fase profissional 1991-2026); o Futebol Nacional põe as duas eras num só "Campeonato
  Amapaense" (1944-2026, 83 linhas, com 1949 e 1996); o ogol também num só (1944-2027, sem 1949 e 1996). Nenhuma fonte
  separa as eras em competições diferentes: proposta de uma competição só, com a era como informação da edição.

## 2. Campeão

- Wikipédia e Futebol Nacional concordam em **todos os 81 anos** (mesmo clube com outro nome: Panair = Macapá em 1944,
  "Trem Beneficente" = Trem em 1952, "Juventus EC" = Juventus). RSSSF: não conferida (fora do ar).
- Casos com nota (sem divergência de campeão):
  - 1972: Santana. A Wikipédia e o Futebol Nacional contam que Santana e São José empataram na melhor de três e foram
    declarados campeões juntos num primeiro momento; depois um jogador irregular do São José levou a 3 jogos novos e o
    Santana foi declarado campeão (Novo Amapá, 02/06/1973). Proposta: Santana, vice São José, sem título dividido.
  - 1986: Amapá (a Wikipédia tem nota dizendo que reconhecer o Amapá "contraria o site da FAF"; o Futebol Nacional dá Amapá).
  - 1964: Juventus (o Futebol Nacional anota "há notícias que o Trem conquistou este título").
  - 2012: Oratório (decidido no STJD em dezembro; o Santos não compareceu à final do 2º turno).
  - 2021: Trem (o Futebol Nacional ainda anota "sub-judice"; a Wikipédia dá Trem nos pênaltis).

## 3. Vice

- Duas fontes (Wikipédia e Futebol Nacional) dão vice em 48 anos e concordam em todos.
- Só a Wikipédia dá vice (16 anos): 1945, 1947, 1948, 1952, 1953, 1960, 1964, 1965, 1969, 1970, 1974, 1979, 1981,
  1982, 1989, 1990. Pela regra "duas das três", ficam sem vice até a RSSSF (ou a tabela da página) confirmar.
- Nenhuma fonte dá vice (17 anos): 1946, 1950, 1951, 1954-1959, 1961, 1962, 1966, 1967, 1968, 1980, 1983, 1984.
- Vice indefinido, portanto, em até 33 anos da era amadora (todos antes de 1991).

## 4. Jogos

- **RSSSF**: lista de páginas por ano NÃO levantada (site fora do ar). Pasta `tablesae/ap{ano}.htm`; existe pelo menos 2026.
- **ogol** (5 páginas usadas): o seletor tem 1944-2027 (sem 1949 e 1996), mas as edições até 2011 têm IDs de cadastro em
  massa (110xxx-112xxx) e calendário vazio: 0 jogos em 2001, 2005 e 2010. **2012 tem 44 jogos** (ID 42968). 2011 não foi
  testado (ID 111436, da série vazia: quase certo sem jogos). Proposta: ogol de 2012 a 2026.
- **Futebol Nacional** (jogos com placar por ano):
  - 10 ou mais: 1962 (15), 1964 (17), 1965 (16), 1973 (31), 1974 (15), 1975 (39), 1976 (16), 1998 (21), 1999 (32),
    2000 (37), 2002 (42), 2005 (14), 2006-2026 (14 a 53 por ano).
  - Entre 3 e 9: 1944 (3; completude 55,5%), 1963 (6 de 19 registrados; 42,3%), 1972 (5; 43,4%), 1977 (4 de 8; 49,7%),
    1988 (4 de 5; 47,6%), 1989 (3 de 7; 43,7%).
  - Jogos sem placar: 1956 (15 registrados, 0 com placar), 1970 (36 registrados, 0 com placar).
  - 0 a 2: 1945-1961 (menos 1949), 1966-1971, 1978-1987, 1990-1995, 1997, **2001, 2003 e 2004** (anos profissionais
    sem nenhum jogo no Futebol Nacional).
- **Sem a RSSSF não dá para fechar a lista "só com pódio".** Pelo Futebol Nacional e pelo ogol apenas, seriam só pódio
  42 edições (1945-1948, 1950-1961, 1966-1971, 1978-1987, 1990-1995, 1997, 2001, 2003, 2004; 1956 e 1970 têm jogos sem
  placar) e 6 casos de 3-9 jogos (1944, 1963, 1972, 1977, 1988, 1989). É provável que a RSSSF tenha páginas da era
  profissional (1991-2011) e de parte da amadora, o que encolhe muito essa lista: refazer quando o site voltar.
- Regra D-60 (RSSSF abaixo de 90% do Futebol Nacional): não avaliada (sem RSSSF).

## 5. Decisões para o Guilherme

1. **1949**: fora (recomendado; a FAF e a Wikipédia dizem não disputado, o próprio Futebol Nacional marca "Desconhecido" e
   avisa que pode não ter havido; o ogol não tem) ou dentro com Macapá campeão e Amapá vice (Futebol Nacional e o livro
   *Bola de Seringa*). Conferir também o que a RSSSF diz quando voltar.
2. **Era amadora (1944-1990) e profissional (1991-2026) na mesma competição**: recomendado juntar (as três fontes
   disponíveis põem tudo sob "Campeonato Amapaense"; a FAF conta as 81).
3. **Anos de 3-9 jogos** (1944, 1963, 1972, 1977, 1988, 1989): decidir depois da RSSSF; se ela não tiver página, a
   recomendação é entrar com os poucos jogos do Futebol Nacional só se a final estiver entre eles (1944: semifinal e final
   completas, recomendo entrar; os outros, só pódio).
4. **Esperar a RSSSF antes de aprovar**: recomendado, porque faltam a 3ª lista de campeões, os vices de 16 anos e a cobertura
   de jogos.

## 6. Notas técnicas para a construção

- RSSSF: pasta `tablesae/` (`apcamp.htm`, `ap{ano}.htm`); fora do ar em 22/12. `rsssf.py` nesta pasta baixa a lista, as
  páginas ligadas e testa 2024-2026.
- Wikipédia pt "Campeonato Amapaense de Futebol": DUAS tabelas na seção "Campeões". "Fase amadora": Ano | Campeão |
  Vice (sem coluna Edição). "Fase profissional": Ano | Campeão | **Placar (no meio)** | Vice | 2 semifinalistas | Refs.
  Clubes como `[[Artigo|Nome]]` precedidos de `[[Ficheiro:Bandeira ...]]<br />`, número de títulos em `<small>(n)</small>`;
  1944 tem `{{Tooltip|Cumaú|...}}`; vice desconhecido = `''desconhecido''`. Armadilhas: de 2022 a 2025 as linhas começam
  com `||` (dupla barra) no ano e no campeão; 1949 usa `||colspan=2|Não disputado` na mesma linha do ano e 1996
  `|colspan=6|` na linha seguinte; notas em `{{Nota de rodapé|...}}` e `{{Efn|...}}`. "Panair" (1944-1945) é o Macapá
  (`[[Esporte Clube Macapá|Panair]]`). O Cristal aparece com dois artigos: `Clube Atlético Cristal` (1990) e
  `Cristal Atlético Clube` (demais anos) — tratar como o mesmo clube, salvo prova em contrário.
- Futebol Nacional: resumo `name=98AD19710724A8DD708405E358A9D6B56F3D79FEB8AA88CF64651ABC4311A7A7&state=AP`; colunas
  Status | Temporada | Campeão | Vice | Torneio Início | Artilheiro (SEM 3º colocado: `fn_podio_ap.json` tem "-" no 3º).
  Existe também "Campeonato Amapaense - Não Profissional" (ex.: 2015, outro código) — não confundir. Em várias edições
  antigas o leitor `fn_jogos.ler` toma o cabeçalho de data vazia `__/__/____` como nome de fase (1962, 1965, 1966, 1972,
  1974, 1978, 1988, 1989).
- ogol: título "Campeonato Amapaense {ano}", `competicao/campeonato-amapaense`; IDs das edições em `ogol_comp.html`.
- Clubes do cadastro comum (`clubes_ogol.json`, uf "AP"): 15303 Macapá (Macapá), 3096 Amapá (Macapá), 3214 Cristal
  (Macapá), 3288 Independente-AP (Santana), 32993 Santana (Santana), 32994 Oratório (Macapá), 3454 Santos-AP (Macapá),
  3498 Trem (Macapá), 3539 Ypiranga-AP (Macapá), 4940 São José-AP (Macapá).
- Riscos de identidade: Panair (1944-1945) = Macapá; "Trem Beneficente" (Futebol Nacional, 1952) = Trem; São Paulo-AP
  ("São Paulo FC" no Futebol Nacional) não está no cadastro; fora do cadastro também Juventus, CEA Clube, Guarany,
  Aliança (Santana), Mazagão, Cumaú, América, Atlético Latitude Zero (anos 1950-60). O Santos-AP só aparece nas fontes a
  partir de 2000 (data de fundação não conferida). Os campeões "Santana" de 1960-1985 são o Santana EC (Santana).
- Arquivos: `fn_codigos_ap.json`, `fn_podio_ap.json`, `fn_jogos_ap.json`, `fn_status_ap.json`, `campeoes_ap.json`
  ("R" vazio por causa da RSSSF), `wiki_ap.txt`, `wiki_ap.json`, `fn_resumo_ap.html`, `ogol_*.html`. Falta `apcamp.htm`.
