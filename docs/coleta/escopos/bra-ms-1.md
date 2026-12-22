> **Aprovado pelo Guilherme em 22/12/2026, com as recomendações de cada decisão (seção "Decisões para o Guilherme").** Pesquisa feita em paralelo por um agente por estado; a RSSSF Brasil estava fora do ar, e as páginas vieram do Internet Archive (onde vieram). Escopo de `bra-ms-1`.

# Proposta de escopo: Campeonato Sul-Mato-Grossense (`bra-ms-1`, 26º do RNF)

Pesquisa de 22/12. Fontes: RSSSF Brasil (`tablesfq/`), Wikipédia pt ("Campeonato Sul-Mato-Grossense de Futebol"),
Futebol Nacional e ogol ("campeonato-sul-mato-grossense").

**Problema de acesso:** a RSSSF Brasil saiu do ar logo no começo (o servidor não responde, nem em http nem em https).
Deu para baixar só a `mscamp.htm` e a `current.htm`. As páginas de cada ano vieram da cópia mais nova do Wayback Machine
(maio a setembro de 2026; lista em `cdx.txt`). As páginas de 2025 e 2026 não têm cópia (a de 2026 existe: está ligada
na `current.htm`). Na construção, baixar tudo de novo do site quando ele voltar.

## 1. Edições

- **1979 a 2026, 48 edições.** As três fontes e o ogol concordam: o campeonato começa em 1979, com a divisão do estado
  (1º/1/1979). Nenhuma fonte conta ano anterior: a RSSSF diz isso no topo da lista, a Wikipédia conta 48 edições de
  1979 a 2026, o Futebol Nacional e o ogol começam em 1979. Antes de 1979 os clubes jogavam o Mato-Grossense
  (`bra-mt-1`, já coletado; Operário, Comercial e Ubiratan já estão lá).
- Nenhum ano sem campeonato. Fica de fora só 2027 (no ogol, ainda não foi jogado).

## 2. Campeão

- RSSSF (`mscamp.htm`, até 2024), Wikipédia e Futebol Nacional **concordam nos 46 anos** de 1979 a 2024. 2025 e 2026
  (Operário nos dois) pela Wikipédia e pelo Futebol Nacional. Nenhum título dividido.
- 1984 (Corumbaense): a página conta que o CND anulou, em julho de 1985, as finais entre Operário e Corumbaense e mandou
  jogar de novo, contra o Douradense (o Corumbaense venceu as duas). Campeão igual nas três fontes; entra com nota.

## 3. Vice (duas das três: Wikipédia, Futebol Nacional e a tabela ou final da página da RSSSF)

- O Futebol Nacional só dá vice em 24 anos (1979, 1980, 1993, 1998, 1999, 2005, 2007 e 2009-2026). Ali bate com a
  Wikipédia em todos (2017: "Novo" no Futebol Nacional e "Novoperário" na Wikipédia, mesmo clube).
- Nos outros anos, a página da RSSSF bate com a Wikipédia: 1981-1985, 1988, 1992, 1994-1997, 2000-2004, 2006 e 2008.
- **Sem acordo:** 1987. A Wikipédia dá o Operário; a página da RSSSF traz a final Comercial x Corumbaense (três empates;
  o Comercial ganha pela campanha). Decisão do Guilherme (item 5).
- **Só a Wikipédia dá:** 1986 (Comercial), 1989 (Douradense), 1990 e 1991 (Esportiva Naviraiense). São anos sem página e
  sem jogos. Decisão do Guilherme (item 5).

## 4. Jogos

- **RSSSF** (`tablesfq/ms{ano}.htm`): páginas em 1979-1985, 1987, 1988 e 1992-2024 (41 páginas). Sem página: 1986 e
  1989-1991 (a lista não liga e o Wayback não tem cópia). As de 2025 e 2026 ficam para conferir quando o site voltar.
- **Páginas sem jogos:** 1992 e 1993 só trazem a classificação final. 1984 só traz a campanha do campeão (24 placares sem
  mando nem data) e as 2 finais jogadas de novo em 1985.
- **ogol:** tem jogos de 2008 em diante (2008: 68 jogos na 1ª página do calendário). 2000, 2002, 2004 e 2006 estão
  vazios. 2007 ficou sem teste (limite de 5 páginas); os ids de 1979-2007 (45908-45963) parecem edições criadas depois,
  sem jogos.
- **Futebol Nacional** (jogos com placar): 1979 (45), 1980 (67), 1998-2000 (165, 100, 93), 2005 (56), 2007 (116),
  2008 (5), 2009-2026 (de 18 a 208 por ano). Nada em 1981-1997, 2001-2004 e 2006.
- **Contagem da RSSSF contra o Futebol Nacional** (contagem aproximada, feita por mim; `rsssf_contagem_ms.json`):
  - Em 90% ou mais na maioria dos anos.
  - **Abaixo de 90% (vão para o Futebol Nacional, D-60):**
    - 1998: 144 de 165 (87%; dois jogos aparecem como "draw", sem placar);
    - 2020: 45 de 55 (82%; página atualizada em 15/3/2020, antes da parada pela pandemia);
    - 2023: 40 de 54 (74%; a página só tem a 1ª fase, atualizada em 20/3/2023).
  - 2008 e 2012: o Futebol Nacional tem poucos jogos (5 e 18), e a RSSSF tem 178 e 98. Ficam pela RSSSF.
- **Pelo Futebol Nacional, sem página da RSSSF:** 2025 e 2026 (55 jogos cada; o ogol também deve ter).
- **Só pódio (sem jogos), 7 edições:** 1984, 1986, 1989, 1990, 1991, 1992 e 1993. Nenhuma fonte tem jogos desses anos
  (o ogol não foi testado nos anos 1980-1990, mas as edições antigas dele parecem vazias).
- **Casos de 3 a 9 jogos:** nenhum. 1984 tem 2 jogos completos (as finais de 1985); ver item 5.

## 5. Decisões para o Guilherme

1. **Vice de 1987.** Recomendo o **Corumbaense**. A página da RSSSF traz a final contra o Comercial, com data, local e
   escalações. O Operário caiu na semifinal do 2º turno. A Wikipédia parece ter errado.
2. **Vice de 1986, 1989, 1990 e 1991, que só a Wikipédia dá.** Recomendo usar a Wikipédia com nota (fonte única, nada a
   contradiz), como no Amazonense e no Mato-Grossense. Pela regra "duas das três", esses quatro ficariam sem vice.
3. **1984, só pódio ou com as 2 finais.** Recomendo só pódio, com nota sobre a final jogada de novo em 1985 (como as
   páginas com poucos jogos soltos do Mato-Grossense). A campanha do campeão não tem mando nem data.

## 6. Notas técnicas para a construção

- **RSSSF:** pasta `tablesfq/` (a mesma do Mato-Grossense).
  - Lista: `mscamp.htm` (até 2024, atualizada em 21/4/2024).
  - Há também páginas da 2ª divisão (`ms{ano}l2.htm`), de juniores (`jr`), `ms2007ccg.htm`, `ms2008l3.htm` e
    `ms2008w.htm`, que ficam para a etapa 4.
  - Armadilhas:
    - **acentos perdidos**: o caractere "�" fica gravado na própria página (1979, 1980, 1984, 1985, 1987, 1988,
      1992-2003, centenas de vezes; ex.: "Oper�rio", "Taveir�polis");
    - as páginas mudam de codificação (algumas UTF-8, como 2017, outras cp1252);
    - o título da página de 1984 diz "1995";
    - os nomes vêm como "Operário/CG", "Operário/D", "Operario(CG)" e "Comercial/PP";
    - partidas de ida e volta aparecem na mesma linha ("A 1-1 0-1 B");
    - há resultados sem placar: "bt" (Operário x Aquidauana, 1987), "draw" (1998), "abd" e "n/p" (1996, jogos do
      Ubiratan, que abandonou o torneio), e W.O. como "dns ... [awd 1-0]";
    - algumas páginas trazem tabelas de estatísticas com "1,200" ou "0,300", que não são jogos.
- **Wikipédia:**
  - Colunas: Ano | Edição | Campeão | Vice-campeão.
  - O campeão vem em negrito `'''[[Link|Nome]]''' {{pequeno|(n)}}`.
  - O vice vem em `[[Link|Nome]]`, `{{tooltip|Cassilandense|...}}` (1995 e 2001) ou `{{Futebol Ivinhema}}` e
    `{{Futebol Bataguassu}}` (2025 e 2026).
  - De 2011 a 2025, o ano vem seguido de `<br/>''[[...|Detalhes]]''`.
  - Em 2022 o vice está na linha seguinte (`\n|`).
  - Há linhas em branco antes de `|-` em 2023 e 2024.
  - O infobox e o texto ainda dizem "edição 2024" e "quatorze conquistas", mas a tabela vai até 2026 (15 títulos do
    Operário).
- **Futebol Nacional:**
  - Resumo em `name=928DB36C5B0DB0A40FB03C1E349DC55B29E0FE6873E567001A089A12723CC367&state=MS`.
  - 48 códigos em `fn_codigos_ms.json`.
  - A coluna depois do vice é a do Torneio Início (sempre "-"), não a do 3º.
- **ogol:** "Campeonato Sul-Mato-Grossense" (`competicao/campeonato-sul-mato-grossense`). Ids de edição de 1979 a 2027
  estão em `ogol_comp.html`.
- **Clubes do cadastro comum (uf MS):**

  | Código | Clube | Cidade |
  |---|---|---|
  | 3374 | Operário-MS | Campo Grande |
  | 3200 | Comercial-MS | Campo Grande |
  | 3186 | CENE | Campo Grande |
  | 3487 | Taveirópolis | Campo Grande |
  | 36598 | FC Pantanal | Campo Grande |
  | rs-mt1-industriaria | Industriária | Campo Grande |
  | rs-mt1-sei | SEI | Campo Grande |
  | 3088 | Águia Negra | Rio Brilhante |
  | 3193 | SERC | Chapadão do Sul (o "Chapadão") |
  | 15591 | Corumbaense | Corumbá |
  | 15594 | Costa Rica EC | Costa Rica |
  | 3210 | Coxim | Coxim |
  | 3309 | Ivinhema | Ivinhema |
  | 15592 | Naviraiense | Naviraí |
  | 15589 | 7 de Setembro-MS | Dourados |
  | 20123 | Ubiratan | Dourados |
  | 30992 | Douradense | Dourados |
  | 259275 | Dourados AC | Dourados |
  | rs-mt1-operario-de-dourados | Operário de Dourados | Dourados |
  | 15590 | Aquidauanense | Aquidauana |
  | 15595 | Misto | Três Lagoas |
  | 68401 | Novoperário | Sidrolândia |
  | 20699 | Pontaporanense | Ponta Porã |
  | 23003 | Itaporã | Itaporã |
  | rs-mt1-xxi-de-abril | XXI de Abril | Fátima do Sul |

- **Riscos de identidade:**
  - **Operário:** o de Campo Grande ("Operário/CG"); o de Dourados ("Operário/D" ou "Operário EC(D)", de 1979-1983 e
    1996, talvez também o "Operário(D)" de 2018-2019); e o Operário Atlético Caarapoense ("Operário/CRP", Caarapó,
    2023). O Futebol Nacional chama de "Operário AC" o time de 1998-2023: ver qual é.
  - **Comercial:** o de Campo Grande e o de Ponta Porã ("Comercial/PP", 1982-1987); também o "Comercial(J)" de 1998 no
    Futebol Nacional.
  - **Aquidauana:** o EC Aquidauana (1979-1987, "Aquidauana" na RSSSF; o "Aquidauanense" da RSSSF em 1980), o
    "EF Aquidauanense" (2008), o Aquidauanense FC (2009-2025, o do cadastro) e o "Aquidauana" de 2026. São clubes
    diferentes ao longo do tempo: não juntar sem conferir a fundação.
  - **Naviraí:** a Wikipédia dá a "Sociedade Esportiva Naviraiense" como vice em 1990 e 1991. A RSSSF, em 1992, lista o
    "Clube Esportivo Naviraiense" (o do cadastro, campeão em 2009). Conferir se são o mesmo clube.
  - **Dourados:** Dourados EC (1979 e 1992), Dourados AC (2021-2026, do cadastro), Douradense, Ubiratan e 7 de
    Setembro, todos diferentes.
  - **Novo FC = Novoperário** (mudou de nome; Sidrolândia). O Sidrolândia EC de 1992 é outro.
  - **Ponta Porã:** "Ponta Porã" (1998-2000 e 2011) e Pontaporanense podem ser clubes diferentes.
  - **Nova Andradina:** "Sena" na página de 1998 é a SE Nova Andradina.
  - **Pantanal:** "Pantanal FC" (2005-2010), "Ladário Pantanal" (2003-2004) e "Pantanal" (2025-2026).
  - "CENA" (2009 e 2020) não é o CENE.
- **Dados em `scratchpad\ms\`:**
  - `mscamp.htm`, `rsssf\ms{ano}.htm` (cópias do Wayback);
  - `campeoes_ms.json`, `fn_codigos_ms.json`, `fn_podio_ms.json`, `fn_jogos_ms.json` (com "url"), `fn\{ano}.html`;
  - `rsssf_contagem_ms.json`, `wiki_ms.txt`, `ogol_*.html`.
- Ficam para a etapa 4: a Série B (2ª divisão), o Torneio Início e as taças.
