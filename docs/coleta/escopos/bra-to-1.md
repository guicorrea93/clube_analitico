> **Aprovado pelo Guilherme em 22/12/2026, com as recomendações de cada decisão (seção "Decisões para o Guilherme").** Pesquisa feita em paralelo por um agente por estado; a RSSSF Brasil estava fora do ar, e as páginas vieram do Internet Archive (onde vieram). Escopo de `bra-to-1`.

# Proposta de escopo: Campeonato Tocantinense (`bra-to-1`, 22º do RNF)

Pesquisa de 22/12/2026. **Atenção:** a RSSSF Brasil saiu do ar no meio da pesquisa (conexão recusada das 08h50 às 09h20,
o Wayback também fora). Peguei só a lista de campeões (`tablessz/tocamp.htm`) e o `current.htm`; as páginas de ano NÃO
foram baixadas nem conferidas. Para completar quando o site voltar: `python -I scratchpad\to\rsssf_baixar.py` (espera o
site, baixa `to1988`-`to2026` em `scratchpad\to\rsssf\`). Como reserva, a RSSSF internacional tem as versões de 2006 de
1994-2000 (`rsssf.org/tablest/tocan94.html` ... `tocan00.html`, guardadas em `scratchpad\to\rsssf_org\`, com jogos).

## 1. Edições
- **1993 a 2026, 34 edições** (a conta da Federação Tocantinense, citada pela Wikipédia: "34 profissional (oficial)";
  a RSSSF chama de "Official Championships" de 1993 em diante). Nenhum ano sem campeonato no meio.
- Ficam de fora:
  - **1989-1992, as 4 edições amadoras** (Kaburé 1989 e 1991, Tocantinópolis 1990, Intercap 1992). As três fontes
    concordam que não são oficiais: RSSSF "amateur, not recognized by State FA as official"; Wikipédia "fase amadora...
    não é reconhecido oficialmente pela FTF"; Futebol Nacional "Competição amadora e não reconhecida pela Federação"
    (mas lista as 4 no resumo; o ogol também tem as edições 1989-1992). Decisão do Guilherme (item 5).
  - O "Torneio da Integração do Norte" (fim dos anos 1970, ainda Goiás): a Wikipédia diz que não é título estadual.
  - **2027**: o ogol já tem a edição, que começa em 16/01/2027.

## 2. Campeão
- RSSSF, Wikipédia e Futebol Nacional concordam em **todos** os anos de 1993 a 2024 (e nos amadores 1989-1992).
- 2025 (Araguaína) e 2026 (Tocantinópolis) pela Wikipédia e pelo Futebol Nacional: a lista da RSSSF parou em 07/04/2024
  (mas o `current.htm` liga `tablessz/to2026.htm`: conferir quando o site voltar).
- Nenhum título dividido, anulado ou sub judice.

## 3. Vice
- Wikipédia x Futebol Nacional concordam em todos os anos, menos **1993**: Wikipédia **Gurupi**, Futebol Nacional
  **Intercap**. Os 56 jogos do Futebol Nacional (turno e returno, 8 clubes, fase única) dão Tocantinópolis 22 pontos,
  Intercap 18, Alvorada 15, Kaburé 14, Gurupi 12 (5º). A Wikipédia em inglês também dá Intercap. Falta a página
  `to1993.htm` da RSSSF como terceira fonte; proposta: **Intercap** (o Gurupi da Wikipédia parece engano).
- Diferença só de nome (não é divergência): 1994 e 2016 "Tocantins EC" (Wikipédia) = "Tocantins(M)" (FN), o Tocantins
  de Miracema; 1992/1994 "União" = "União Araguainense".

## 4. Jogos
- **RSSSF**: a lista liga páginas de 1993 a 2024 (32, `tablessz/to{ano}.htm`), e o `current.htm` liga a de 2026. 2025
  sem link (testar). Existência (HTTP) e número de jogos de cada página: **não conferidos** (site fora do ar). Pelas
  versões de 2006 da RSSSF internacional, as páginas de 1994-2000 têm os jogos completos (41 a 119 placares).
- **ogol** ("Campeonato Tocantinense", `campeonato-tocantinense`): edições de 1989 a 2027 no seletor; 2000, 2003 e 2007
  sem jogos no calendário; 2008 com 51 jogos na 1ª página. **ogol de 2008 a 2026** (2010 a confirmar: o id 45609 é do
  mesmo lote "vazio" de 1993-2005).
- **Futebol Nacional** (jogos com placar): 1993 56; 1994-1997 0; 1998 44; 1999 36; 2000 37; 2001-2004 0; 2005 104;
  2006 0; 2007 82; 2008 0; 2009 84 (+18 W.O.); 2010 42; 2011 42; **2012 8** (só parte da 1ª fase); 2013-2016 62;
  2017 30; 2018 43 (+5 W.O.); 2019 44; 2020 34; 2021 33; 2022 51; 2023 27 (+7 W.O.); 2024 34; 2025 38; 2026 34.
- Se as 32 páginas da RSSSF existirem com jogos, **nenhuma edição fica só com pódio** e nenhum caso de 3-9 jogos.
  Os anos com 0 jogos no Futebol Nacional (1994-1997, 2001-2004, 2006, 2008) dependem só da RSSSF (2008 também do
  ogol): se alguma dessas páginas faltar, o ano fica só com pódio. 2025: sem link na RSSSF, entra pelo ogol e pelo
  Futebol Nacional (38 jogos, D-60).
- D-60 (RSSSF abaixo de 90% do FN): a conferir quando o site voltar; candidatos para olhar: 1993, 2005, 2007, 2009
  (anos em que o Futebol Nacional tem muitos jogos).

## 5. Decisões para o Guilherme
1. **Amadores de 1989-1992**: proposta **deixar de fora** (as três fontes dizem que não são oficiais; a Federação conta
   de 1993). Os jogos existem só aos pedaços no Futebol Nacional (1, 2, 11 e 32 com placar).
2. **Vice de 1993**: proposta **Intercap** (Futebol Nacional + tabela dos 56 jogos + Wikipédia em inglês), contra
   Gurupi da Wikipédia em português; confirmar com a página da RSSSF quando voltar.
3. **Intercap x Paraíso EC**: a Wikipédia conta o título de 1995 do Intercap para o Paraíso ("até 2006 seu nome era
   Intercap"), mas o artigo do Paraíso EC diz que ele foi **criado em 2006** com a extinção do Intercap e do Clube
   Atlético Paraíso. O Futebol Nacional usa "Intercap" em 1992-2005 e 2009 e "Paraíso" em 2007 e 2010-2018. O cadastro
   comum tem só "Paraíso" (3293). Proposta: Intercap (1992-2005) à parte do Paraíso do ogol (clube novo de 2006, regra do
   Baiano); o "Intercap" de 2009 do FN é o Paraíso EC.
4. **União Araguainense (1992-1996) = União (2022-2026)?** A Wikipédia diz que é o mesmo clube (fundado em 1992,
   licenciado em 1997, volta em 2009 na 2ª divisão, em Carmolândia em 2021-2023, de volta a Araguaína em 2024) e a
   RSSSF dá os títulos de 1994 e 2024 ao mesmo "União Atlética Araguainense". O Futebol Nacional tem três cadastros
   (União Araguainense, União Carmolandense, União). Proposta: mesmo clube (`276477`), conferindo na ficha do ogol se
   ela cobre os jogos de 1993-1996.

## 6. Notas técnicas para a construção
- **RSSSF**: pasta `tablessz/` (a mesma do Sergipano); lista `tocamp.htm` em UTF-8 com BOM (`utf-8-sig`); os nomes vêm
  completos com a cidade entre parênteses ("Palmas Futebol e Regatas (Palmas)").
- **Wikipédia**: o artigo "Campeonato Tocantinense de Futebol" NÃO tem a tabela: ela está na predefinição
  **"Predefinição:Campeões do Campeonato Tocantinense de Futebol"**. Colunas: Ano | Edição | Campeão | Vice-campeão (sem
  coluna Final), duas tabelas ("Fase amadora" 1989-1992 e "Fase profissional" 1993-2026, edição recomeça em 1.ª);
  clubes em links `[[Artigo|Nome]]`, campeão em negrito com `{{pequeno|(n)}}`; refs no meio das células. Armadilha: o
  vice de 1991 "Interlagos" aponta para o artigo do Paraíso EC (link errado; na tabela de títulos é outro clube).
- **Futebol Nacional**: resumo `name=7ACFB075A3BA8D48F73A218354F0B5D3D504FCC6EE421F18D169E588569E6AA1&state=TO`; a 3ª
  coluna é Torneio Início (vazia), não 3º colocado. Nomes do resumo em UTF-8 dentro de página Latin-1 (usar `conserta`).
  W.O. aparece como placar "0-WO"/"WO-0" (2009, 2018, 2023); 1999 tem um jogo com mandante/visitante em branco
  (Interporto 1-0 ""). 2023: observação "Tocantins suspenso por 450 dias por manipulação de resultado".
- **ogol**: título "Campeonato Tocantinense"; usei 5 páginas (competição, 2000, 2003, 2007, 2008).
- **Clubes do cadastro comum** (uf TO): 15737 Kaburé (Colinas do Tocantins); 15739 Tocantins-TO (Palmas, o Tocantins FC
  campeão de 2008); 276477 União Atlético (Araguaína); 3094 Alvorada-TO (Alvorada); 3112 Araguaína; 3198 Colinas
  (Colinas do Tocantins); 3282 Gurupi; 3293 Paraíso (Paraíso); 3296 Interporto (Porto Nacional); 3377 Palmas; 3494
  Tocantinópolis; 85267 Capital FC (Palmas); 88581 Sparta-TO (Araguaína); 94479 Tocantins Miracema (Miracema).
- **Riscos de identidade**: três "Tocantins" diferentes: Tocantins FC (Palmas, 15739), Tocantins EC de Miracema
  ("Tocantins(M)", 94479) e o Miracema EC (outro clube de Miracema, 1992-2005, fora do cadastro); Kaburé e Colinas são
  ambos de Colinas do Tocantins; Intercap/Paraíso e União (itens 5.3 e 5.4); "Juventude", "São José", "Atlético",
  "Ipiranga", "Independente" do Tocantins não são os homônimos de outros estados.
- Arquivos em `scratchpad\to\`: `tocamp.htm`, `campeoes_to.json` (R, R_amador, W), `fn_codigos_to.json`,
  `fn_podio_to.json`, `fn_jogos_to.json`, `fn\{ano}.html`, `fn_resumo_to.html`, `wiki_to.txt`, `wiki_to_predef.txt`,
  `ogol_*.html`, `rsssf_org\tocan94-00.html`.
