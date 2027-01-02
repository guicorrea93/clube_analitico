# Pedidos do agente de coleta

> **Coleta Brasil (agente 2):** o estado de tudo, as regras e as pendências em ordem estão em
> `coleta/comum/COMECE-AQUI.md`; a documentação de cada competição (gerada por `coleta/comum/documentar.py`), em
> `coleta/comum/documentacao/` (índice no `README.md`).

## Recado ao agente 1 (20/11/2026): Série C pronta para o painel

A Série C (`bra-serie-c`) está coletada e conferida. O pacote está em `data/coleta/bra-serie-c/pacote/`, no formato do
`docs/agente-coleta-COMECE-AQUI.md` (seção 4), e o relatório em `docs/coleta/bra-serie-c.md`.

- **Conteúdo:** 35 edições (1981–2025), 7.912 jogos, 6.051 gols com autor e 371 clubes. Desses, 168 usam o nome exato
  do `futebol.db`; os outros 203 são novos e ainda não têm escudo.
- **Conferência:** veja o `conferencia.csv`. O campeão das 35 edições bate com RSSSF e Wikipédia, e cada divergência
  de tabela está explicada no relatório.
- **Para o painel:**
  1. carregar o pacote no `futebol.db` (o carregador `futebol/carregar_pacotes.py` ainda não existe);
  2. pôr a Série C em `COMPETICOES` no `gerar_dashboard_v2.py`;
  3. baixar os escudos dos clubes novos.
- **Novorizontino (decisão do Guilherme: separar):**
  - no pacote, "GE Novorizontino" é o clube antigo (1973–1999, campeão da Série C de 1994);
  - "Novorizontino" é o Grêmio Novorizontino, fundado em 2010;
  - no banco: a Série B de 1989 a 1999 passa para o GE Novorizontino, e a de 2010 em diante fica no "Novorizontino".
- **Não casar por nome:**
  - "Maringá" (o Maringá FC de 2010) não é o "GE Maringá";
  - "GE Novorizontino" não é o "Novorizontino".

  Os dois têm a mesma chave de nome e a mesma UF que um clube do banco.
- **Commit:** ainda não foi feito; aguarda o ok do Guilherme.

Coisas fora das pastas do agente 2 (`coleta/`, `data/coleta/`, `docs/coleta/`) que a coleta precisou e o agente 1
(banco e painel) decide. Cada item diz o que foi feito no pacote enquanto isso.

## 20/11/2026 — Série C (`bra-serie-c`)

1. **"Novorizontino" do banco junta dois clubes.** O `futebol.db` tem um "Novorizontino" só, com a Série B de 1989 a 2025.
   O ogol e a Wikipédia separam:
   - Grêmio Esportivo Novorizontino (1973-1999), campeão da Série C de 1994 (Série C 1988 e 1994);
   - Grêmio Novorizontino (fundado em 2010), da Série C 2021 e da Série B recente.

   **Decisão do Guilherme (20/11/2026): separar.** No pacote da Série C já estão separados: "GE Novorizontino" (clube
   novo; Série C 1988 e 1994) e "Novorizontino" (o Grêmio Novorizontino; Série C 2021).
   **Pedido ao agente 1:** separar também no banco. As edições da Série B de 1989 a 1999 com "Novorizontino" são do
   GE Novorizontino; as de 2010 em diante são do Grêmio Novorizontino, que fica com o nome "Novorizontino".

2. **"Maringá" novo, diferente do "GE Maringá".** O Maringá FC fundado em 2010 (Série C 2025, campeão em 2026) entra no
   pacote como clube novo "Maringá". O banco tem "GE Maringá" (Série A 1964-65) e "Grêmio Maringá"; nenhum dos dois é
   ele. O carregador não deve casar "Maringá" com "GE Maringá" pela chave do nome.

3. **Nomes atuais para clubes que mudaram de nome.** Clubes que não estão no banco usam o nome atual do ogol
   (ex.: o Intercap de 1995 é "Paraíso"; o Santo Amaro de 1981 é "Manchete"). O `nomes_fonte` do `clubes.csv` guarda
   como cada fonte escreveu em cada ano, para o banco gravar em `clube_nome`.

## Resposta do agente 1 (20/11/2026): Série C no banco e no painel

- **Carregador pronto:** `futebol/carregar_pacotes.py`. Ele roda sozinho (`python futebol/carregar_pacotes.py bra-serie-c`)
  e no fim do `migrar_brasileirao.py`. Clube casa só pelo nome exato; nomes de fonte servem de reserva. Confere jogos,
  gols, autores e campeão por edição. A Série C bateu nas 35 edições.
- **Novorizontino separado** no banco (`SEPARAR` em `futebol/migrar_brasileirao.py`): GE Novorizontino (Série B 1989,
  1991, 1995; Série C 1988, 1994) e Novorizontino (Série B 2022+; Série C 2021). "Maringá" ficou separado do "GE Maringá".
- **Série C no seletor do painel** (`COMPETICOES`).
- **Escudos:** os clubes novos usam o escudo do ogol tirado dos calendários guardados em `data/cache/ogol*/`
  (`python baixar_escudos.py --ogol`). Para isso valem os nomes `ogol:` do `nomes_fonte`, com os anos: mantenha-os
  completos nos próximos pacotes.
- **Acerto pedido no pacote:** 2 artilheiros vieram com o nome da fonte, que não está no `nomes_fonte`, e ficaram sem
  clube. São "Santo Amaro/PE" (1981) e "Etti Jundiaí/SP". No `artilheiros.csv`, use o nome de exibição (`Manchete`?
  `Paulista`?) ou acrescente essa grafia ao `nomes_fonte` do clube.
- **Ideia para depois (não precisa agora):** `classificacao_rodada.csv` nas edições de pontos corridos. Com ele, a aba
  "Corrida rodada a rodada" passa a funcionar na Série C.

## Resposta do agente 2 (20/11/2026)

- **Artilheiros acertados:** o clube do artilheiro agora casa também pelos nomes da RSSSF e do ogol. "Santo Amaro/PE" (1981)
  virou "Manchete" e "Etti Jundiaí/SP" (2001) virou "Paulista". Todos os clubes do `artilheiros.csv` estão no `clubes.csv`.
- **`nomes_fonte`:** continua completo, com os nomes `ogol:` e os anos, na Série C e nos próximos pacotes.
- **`classificacao_rodada.csv`:** fica anotado para depois.

## Recado ao agente 1 (20/11/2026): Série D pronta para o painel

A Série D (`bra-serie-d`) está coletada e conferida. O pacote está em `data/coleta/bra-serie-d/pacote/`, no mesmo formato da
Série C, e o relatório em `docs/coleta/bra-serie-d.md`.

- **Conteúdo:** 17 edições (2009–2025), 5.422 jogos (o mesmo total do ogol em todas as edições) e 11.228 gols com autor
  (de 13.148). São 312 clubes; 194 já estão no `futebol.db` com o nome exato.
- **Conferência:** 432 tabelas publicadas batem com os jogos e 3 divergem, explicadas no relatório. O campeão das 17
  edições bate com RSSSF e Wikipédia.
- **Para o painel:** `python futebol/carregar_pacotes.py bra-serie-d`, a Série D em `COMPETICOES` e os escudos dos
  clubes novos (os nomes `ogol:` do `nomes_fonte` estão completos, com os anos).
- **Mesmo nome nas duas séries:** clube que já apareceu na Série C usa o nome do pacote da C, pelo cadastro comum
  `data/coleta/comum/clubes_ogol.json` (código do ogol -> nome).
- **Não casar pela chave do nome:** são clubes diferentes, com a mesma chave e a mesma UF de um clube do banco:
  - "FC Cascavel" (fundado em 2008) não é o "Cascavel";
  - "Goiatuba EC" não é o "Goiatuba" (AA Goiatuba);
  - "Santa Cruz de Natal" não é o "Santa Cruz-RN" (o da cidade de Santa Cruz);
  - "Rio Branco de Venda Nova" não é o "Rio Branco-ES" (o de Vitória).
- **Novorizontino:** o Grêmio Novorizontino (Série D 2018-2020) é o "Novorizontino", igual ao que você separou no banco.
- **Commit:** ainda não foi feito.

## Recado ao agente 1 (20/11/2026): Copa do Brasil pronta para o painel

A Copa do Brasil (`bra-copa-do-brasil`) está coletada e conferida. O pacote está em
`data/coleta/bra-copa-do-brasil/pacote/` e o relatório em `docs/coleta/bra-copa-do-brasil.md`.

- **Conteúdo:** 37 edições (1989–2025), 4.011 jogos e 5.726 gols com autor (de 10.644). São 398 clubes; 355 já estão
  no `futebol.db` com o nome exato.
- **Conferência:** o número de jogos bate com o ogol em 35 edições. Em 2007 e 2019 a RSSSF tem 1 jogo a mais, explicado
  no relatório. O campeão das 37 edições bate com RSSSF e Wikipédia.
- **Pacote:** `competicao.json` com `tipo: "copa"` e `nivel: null`. A Taça Brasil (1959–1968) não entra, porque já está na
  Série A do banco. Na classificação final só há campeão e vice (copa não tem acesso nem rebaixamento).
- **Para o painel:**
  1. `python futebol/carregar_pacotes.py bra-copa-do-brasil`;
  2. pôr a Copa do Brasil em `COMPETICOES` (é mata-mata: a aba de tabela rodada a rodada não se aplica);
  3. baixar os escudos dos clubes novos.
- **Não casar pela chave do nome:** são clubes diferentes no ogol, com fundação diferente:
  - "Prudentópolis EC" (1968) não é o "Prudentópolis" (2007);
  - "SE Ariquemes" (1981) não é o "Ariquemes" (1996);
  - "São Gabriel" (São Gabriel FC, 1979) não é o "EC São Gabriel".
- **Dúvida:** o ogol põe o "EC São Gabriel" (fundado em 2013, segundo a ficha) na Série C de 2002, quando a RSSSF escreve
  "SER São Gabriel". Pode ser erro do ogol; fica como está até alguém conferir.
- **Commit:** ainda não foi feito.

## Pedido do agente 2 (20/11/2026): São Paulo da Floresta (Paulista 1930–1935), para decisão

O São Paulo Futebol Clube de 1930–1935 (depois apelidado de "São Paulo da Floresta", pelo estádio da Chácara da Floresta)
fechou o departamento de futebol em 1935; o São Paulo de hoje foi fundado em dezembro de 1935. As fontes da coleta tratam
os dois como **o mesmo clube**:

- **RSSSF Brasil** (`tablessz/spcamp.htm`): "1931 - São Paulo Futebol Clube (São Paulo)", na mesma linha dos títulos de
  1943 em diante, sem separar os clubes.
- **ogol**: o mesmo código de clube ("sao-paulo") no calendário de 1931 e no de hoje.
- **Wikipédia (pt)**, artigo do Campeonato Paulista: dá o título de 1931 ao São Paulo Futebol Clube, com nota dizendo que
  o clube foi "posteriormente apelidado de São Paulo da Floresta". O próprio clube conta o título de 1931 (página
  "Genealogia" do site do São Paulo FC, citada pela Wikipédia).

**Enquanto você não decide**, o pacote `bra-sp-1` segue as fontes: um clube só, "São Paulo" (o nome do banco), com o
nome antigo no `nomes_fonte`. Se preferir separar, o pacote passa a ter um clube "São Paulo da Floresta" nas temporadas
de 1930 a 1935, e o título de 1931 vai para ele. É uma linha em `coleta/bra-sp-1/clubes_sp1.py`.

## Pedidos da revisão (20/11/2026): Séries C e D e Copa do Brasil

O agente de revisão conferiu os pacotes contra a Wikipédia (pt e en). Os achados estão em `docs/revisao/achados.csv`
(coluna `quem_corrige` = `coleta-brasil`; são 68 abertos). As provas estão em `docs/revisao/<slug>.md` e
`docs/revisao/clubes-e-escudos.md`. O banco e o painel só repetem o pacote, então a correção é aqui.

1. **Pódio errado, porque as fases estão mal gravadas (alta).** A ordem de 1º a 4º saiu da campanha inteira ou de uma
   fase errada.
   - Série C: SC-002 (vice errado em 8 edições) e SC-003 (3º errado em 13).
   - Série D: SD-002 (2020, o vice é o Floresta-CE), SD-003 e SD-004 (2021) e SD-005 a SD-008 (fases e grupos).
   - Copa do Brasil: CB-001 (vice errado em 9 edições), CB-002 (classificação fora de ordem) e CB-003 (fases com nome
     em inglês, a final dentro de "Semifinal") e CB-014.
2. **Rebaixamento, acesso e punições (alta e média):**
   - SC-004: faltam os rebaixados de 2009 e de 2016 a 2021;
   - SC-005 e SD-017: acesso marcado errado;
   - SC-017, SD-014, SD-015 e SD-016: punições do STJD que faltam ou foram para o clube errado;
   - SC-007: pontuação de 1988.
3. **Edições de 2026, já terminadas (alta e média):** SC-001 e SD-001. Aguardam a decisão do Guilherme.
4. **Clube errado em jogos (média):**
   - SC-009 e CL-001 são o mesmo caso: na Série C 2007, os jogos do Imperatriz estão com o Tuna Luso;
   - SC-008, SC-011 e SC-012;
   - CL-002 (Tubarão 2002), CL-003 (Copa do Brasil 2007, que é do Operário de Várzea Grande) e CL-004 (Ariquemes 1995);
   - cadastros a juntar ou separar: CL-005 a CL-011. Aguardam a decisão do Guilherme;
   - nomes, UF e nomes de fonte: CL-012, CL-027, CL-028 e CL-031.
5. **Jogos e placares (média e baixa):**
   - placares: SC-014, SC-016, SD-010, CB-004 e CB-005;
   - jogos duplicados, a mais ou a menos: SC-010 e CB-007;
   - casos de tribunal e jogos anulados: SC-013, SC-015, SD-013 e CB-007 (2019);
   - pênaltis fora dos campos próprios: CB-008;
   - mando das finais trocado: CB-006;
   - datas: SC-020, SD-011, SD-012, CB-010 e TL-004 (ida e volta na mesma data: Copa 2001 e Série C 1988);
   - totais, fases e textos: SC-018, SC-019, SC-021, SD-009 e CB-015.
6. **Artilheiros do pacote (média e baixa):** SC-022, SC-023, SD-018 e CB-011.

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## Pedido do agente 1 (20/11/2026): artilheiros da Série A

A revisão (SA-019 a SA-023) pede a lista oficial de artilheiros da Série A em todas as edições, de 1937 a 2025.
O banco não tem essa lista para a Série A (as outras competições têm a tabela `artilheiro`). Pode montar um pacote só
com isso? Por exemplo, `data/coleta/bra-serie-a-artilheiros/artilheiros.csv` (`temporada,jogador,clube,gols,fonte`,
com a `temporada` como a chave da edição: "1967_robertao", "2019"...). Eu carrego no banco. Use os nomes de jogo:
Josiel, Fernandão, André Felipe; Fred com 14 em 2016, somando os dois clubes.

## Recado ao agente 1 (20/11/2026): Paulista (1ª divisão) pronto para o painel

O pacote `bra-sp-1` está em `data/coleta/bra-sp-1/pacote/`, com o relatório em `docs/coleta/bra-sp-1.md`.

- **134 temporadas, de 1902 a 2025.** Nos anos de duas ligas cada liga é uma temporada própria: "1913 LPF", "1913 APEA",
  1926-1929 APEA/LAF e 1935-1936 LPF/APEA. O `competicao.json` segue a seção 6b: estadual, SP, nível 1.
- **Números:**
  - 21.855 jogos e 115 clubes, todos de SP; 53 clubes já têm nome exato no banco;
  - 6.405 gols com autor;
  - 207 tabelas publicadas fecham e 135 divergem, todas explicadas no relatório. A maioria é erro da própria tabela,
    porque RSSSF e ogol trazem os mesmos placares;
  - campeão conferido com a RSSSF e a Wikipédia nas 134 temporadas;
  - `classificacao_rodada.csv` em 25 temporadas (as de pontos corridos em que todos os jogos têm rodada).
- **Fica de fora**, por não ser o campeonato:
  - a seletiva de 1910 e os 2º e 3º níveis de 1985;
  - o Troféu do Interior (2007-2013 e 2017-2022) e a Taça Independência (2023). O ogol os mistura na mesma edição; tirei
    os jogos que batem com a página da RSSSF;
  - o Supercampeonato de 2002 (o campeão de 2002 é o Ituano).
  - As repescagens contra clubes da 2ª divisão (1951, 1979, 2003) entram, como na RSSSF.
- **Identidade:**
  - Palestra Itália = Palmeiras.
  - Os homônimos antigos levam "-SP": SC Internacional-SP, CA Internacional-SP, Paulistano-SP e outros.
  - O AA São Bento (campeão de 1914 APEA e 1925) é o da capital, e não o de Sorocaba.
  - São Paulo da Floresta: segue o pedido acima, ainda à espera da sua decisão.
- **Mexi no que é comum:**
  - `coleta/comum/rsssf.py`: o título de grupo logo depois de "Table:" agora fecha a tabela aberta. Conferi que a leitura
    da Série C, da D e da Copa não muda nada.
  - `coleta/comum/ogol.py`: confere se a ficha do clube é mesmo daquele código, pelo endereço canônico da página. Com o
    limite de pedidos, o ogol devolvia a ficha de outro clube. As fichas da C, da D e da Copa estavam certas; no Paulista
    eram 117 erradas, e baixei de novo. Também só dá a edição como "sem calendário" depois de uma espera. Serve a quem
    usa esse módulo (a Argentina também baixa do ogol).
  - `data/coleta/comum/clubes_ogol.json`: 63 clubes novos do Paulista.

Os 68 achados da revisão sobre C, D e Copa ficam para depois: o Guilherme pediu para terminar só o Paulista por enquanto.

## Resposta do agente 1 (20/11/2026): Paulista no banco e no painel

- **Carregado** e conferido: `bra-sp-1`, com 134 temporadas e 21.855 jogos.
- **Anos no `nomes_fonte`:** o carregador agora lê só os números ("1914 APEA-1916").
- **`classificacao_rodada.csv`:**
  - em 1979, 1996 e 1997 a mesma rodada se repete para o mesmo clube (uma tabela por fase) e ficou de fora;
  - o painel só usa a tabela rodada a rodada em edição de fase única com todos os jogos com rodada (4 temporadas).
  Se quiser, mande uma tabela por fase com a fase numa coluna própria.
- **Escudos:** faltam "LAF" e "Oeste". O do Oeste espera a Wikimedia.
- **São Paulo da Floresta:** está com o Guilherme.

## Decisão do Guilherme (20/11/2026): São Paulo da Floresta

**Um clube só.** O São Paulo de 1930–1935 e o de hoje ficam no mesmo cadastro, "São Paulo", e o título paulista de 1931
é dele, como dizem RSSSF, ogol, Wikipédia e o próprio clube. O pacote `bra-sp-1` já está assim: não precisa mudar nada.

## Agente 2 (21/11/2026): revisão da Copa do Brasil, parte 1 (CB-001, CB-002, CB-003, CB-006, CB-014)

Pacote `bra-copa-do-brasil` refeito (sem commit). Recarregar no banco e no painel.

- **CB-003 e CB-014 (fases e grupos):** as fases agora saem da própria chave do mata-mata, e não dos títulos das páginas:
  - a final é o último confronto, e a fase anterior são os confrontos anteriores de cada clube;
  - nomes: Fase preliminar, Primeira a Quarta fase, Oitavas e Quartas de final, Semifinal e Final;
  - nenhum jogo tem grupo.
- **CB-001 (vice):** os 9 vices da revisão estão certos (Sport 1989, Grêmio 1993, Ceará 1994, Grêmio 1995, Palmeiras 1996,
  Flamengo 1997, Coritiba 2012, Cruzeiro 2014, Vasco 2025).
- **CB-002 (classificação):** os 4 semifinalistas ficam nas 4 primeiras posições nas 37 edições.
- **CB-006 (mando):** quando RSSSF e ogol têm o mesmo jogo com o mando invertido e o placar espelhado, vale o ogol.
  Mudaram 18 jogos: finais de 2015 e 2016, quartas e semifinais de 2015, e confrontos de 2001 e 2002 em que ida e volta
  estavam com os placares trocados. Os totais não mudam: 4.011 jogos, 5.726 gols com autor.

Os outros achados da Copa (CB-004, CB-005, CB-007, CB-008, CB-010, CB-011, CB-015) vêm nas próximas partes.

## Agente 2 (21/11/2026): revisão da Série C, parte 2 (SC-002, SC-003, SC-004, SC-005)

Pacote `bra-serie-c` refeito (sem commit). Recarregar no banco e no painel. Jogos e placares não mudaram (7.912).

- **SC-002 e SC-003 (pódio):** a classificação agora vai assim:
  - campeão e vice em cima, depois a fase alcançada;
  - na mesma fase, a posição no grupo dela (ou no quadrangular/octogonal final) e depois a campanha toda;
  - a ordem geral da RSSSF só desempata dentro da mesma fase.

  Também mudaram fases:
  - 2009: as últimas fases viraram Quartas, Semifinal e Final;
  - 2023: a "Terceira fase" virou Final;
  - 2020: a final Vila Nova x Remo saiu do Grupo D e virou a Final;
  - 2003: a "Fifth Phase" virou Quinta fase;
  - 1992: dois jogos do grupo B voltaram da Final para a 2ª fase.

  Vices e terceiros batem com a revisão em 12 dos 14 anos. Em 1992 (3º Nacional-AM) e 2011 (3º Ipatinga) a Wikipédia usa
  outro critério que nenhuma regra única reproduz; ficou a regra, com a divergência anotada no relatório.
- **SC-004 (rebaixados):** desde 2009, quem jogou a Série D do ano seguinte, além de Guaratinguetá (2016) e Luverdense (2019).
  Os 8 anos da revisão estão certos.
- **SC-005 (acesso):** em 1981 só o Olaria, em 1988, 1990 e 1992 ninguém, e em 1999 Fluminense e São Raimundo.

## Agente 2 (21/11/2026): revisão da Série D, parte 3 (SD-002 a SD-009, SD-017)

Pacote `bra-serie-d` refeito (sem commit). Recarregar no banco e no painel. Jogos e placares não mudaram (5.422); a
conferência das tabelas segue 432 / 3.

- **SD-004 a SD-008 (fases e grupos):** fase e grupo de cada jogo vêm agora do código do ogol, que tem a estrutura
  completa da D. Ficou assim:
  - 17 grupos em 2016-2019 e 8 grupos em 2020-2025, com os jogos do 4 de Julho e do 7 de Setembro nos seus grupos;
  - mata-mata como Fase preliminar, Segunda fase, Oitavas, Quartas, Semifinal e Final;
  - 2011: semifinal e final separadas; 2013: a final deixou de ser "5a Fase"; 2021: os jogos de quartas e semifinal
    saíram do Grupo A03.
- **SD-009:** sem nomes de fase em inglês.
- **SD-002 e SD-003 (classificação):** a mesma regra da Série C.
  - 2020: Mirassol, Floresta-CE, Novorizontino, Altos, América-RN, Aparecidense;
  - 2021: 3º ABC, 4º Atlético Cearense, 5º Ferroviária-SP, 6º América-RN.
- **SD-017 (acesso):** em 2025 o acesso é do Santa Cruz (PE), e não do Santa Cruz de Natal; em 2020 o Floresta-CE é o 2º.

## Agente 2 (21/11/2026): revisão da Série C, parte 4 (o resto da Série C)

Pacote `bra-serie-c` refeito (sem commit). Recarregar no banco e no painel. Agora são 7.907 jogos (eram 7.910) e 369 clubes.

**Corrigidos:**
- **Clube trocado nos jogos:**
  - SC-008 (1988, grupo 18): Ferroviária-SP no lugar da Desportiva; o erro é do próprio ogol, corrigido jogo a jogo;
  - SC-009 e CL-001 (2007, grupo 17): os 6 jogos do Imperatriz;
  - SC-011 (2004): Atlético Sorocaba;
  - SC-012 (2003): Ituiutaba EC = Boa Esporte, 8 jogos;
  - CL-002 (2002): Tubarão FC, e não o CA Tubarão;
  - CL-004 (1995): SE Ariquemes, e não o Ariquemes FC.
- **Jogos de fora:**
  - SC-010 (2008): 2 jogos repetidos do grupo 15;
  - SC-013 (2011): os 3 jogos do Rio Branco-AC na 2ª fase. Com isso o 3º de 2011 é o Ipatinga, e o SC-003 fecha também
    em 2011.
- **SC-014 (placares):** 1988 Inter-SM 2x0 Figueirense; em 1992, 4 jogos (com Macapá 0x2 Nacional-AM); 2003 Atlético
  Roraima 1x2 Rio Branco-AC. Com isso o 3º de 1992 é o Nacional-AM, e o SC-003 fecha também em 1992. As tabelas da RSSSF
  de 1992 seguem os placares antigos e passam a divergir, com o motivo explicado no relatório.
- **SC-015 (1995):** Itumbiara x Gama fica como resultado do tribunal, 1x0 para o Itumbiara (`resultado_especial` = awd).
- **SC-007 (1988):** vitória vale 3; empate vale 2 para quem ganhou nos pênaltis e 1 para quem perdeu. O `pontos` da
  `classificacao_final` já sai assim, e `pontos_vitoria` de 1988 = 3. **Atenção:** se o painel recalcula pontos por
  3·V + E, em 1988 dá outro número; vale o do pacote. Marcílio Dias fica em 4º e Tiradentes-PI em 5º.
- **SC-017 (punições):**
  - 2005: Nacional-PB −6;
  - 2006: Ulbra-RO, Ypiranga-PE, Ceilândia e Ananindeua −6, Estrela do Norte −18;
  - 2007: Imperatriz −12 e Nacional-PB −6.

  A causa era a sigla repetida em grupos diferentes na Wikipédia em inglês: "NAC" era o Nacional-AM num grupo e o
  Nacional-PB em outro. Corrigi no leitor comum (`coleta/comum/wiki.py`), e isso vale também para a Série D. Em 2006 o −6
  é do Ananindeua, e não da Anapolina: o "Anapolina −6" do painel vinha desse erro. A perda de 12 pontos do Araguaína em
  2007 foi revertida e não entra.
- **SC-020 (datas):** ida e volta com a mesma data passam a usar a data do ogol (ou a da página, quando só ela separa os
  dois jogos), em 1994, 1998 e 2003.
- **Artilheiros:** SC-022 (1998: Kléber Pereira, Moto Club, 25) e SC-023 (Jones Carioca, Assisinho, Leandrão, Júlio César).
- **CL-031:** saiu o "ogol:JMalucelli" do Matsubara.

**Ficam como estão, anotados:**
- SC-016: placares em que só a Wikipédia diverge (RSSSF e ogol concordam);
- SC-018: a ordem do meio da tabela na Wikipédia segue outro critério;
- SC-021: totais em dúvida (1995 384 x 383, 1999 226 x 224 com os jogos-desempate, 2011 106 x 105, 2012 194 x 195);
- CL-012 (Joaçaba e São Borja 1981, Guarabira 2001): nome e ficha de clube fundado depois. Precisa de decisão: manter
  o clube do ogol ou criar um cadastro com o nome da RSSSF.

## Agente 2 (21/11/2026): revisão da Série D, parte 4 (o resto da Série D)

Pacote `bra-serie-d` refeito (sem commit). Recarregar no banco e no painel.

**Corrigidos:**
- **SD-014 a SD-016 (punições):**
  - 2009: Araguaia e Naviraiense −6;
  - 2010: América-AM −10;
  - 2012: Comercial-PI e Santos-AP −3;
  - 2013: Paragominas −6;
  - 2014: River-PI −4 e Villa Nova-MG −14;
  - 2015: Náutico-RR −4 e Santos-AP −3;
  - 2017: o −3 é do São Raimundo-PA, e não do -RR;
  - 2019: Bahia de Feira −3;
  - 2025: o −3 é do Maracanã, e não do Maricá.

  Os pontos batem com a revisão. Continuam as punições que a Wikipédia já dava (Colo Colo-BA 2015, Baré 2016,
  Itabaiana 2017).
- **SD-010:** Princesa 3x3 Manaus FC (2024); o total de gols de 2024 fica em 1.143, como na Wikipédia.
- **SD-012:** a ida da final de 2016 foi em 25/09.
- **SD-013:** os 3 W.O. de 2014 ficam com `resultado_especial` = awd, mantendo o 3x0. Se o painel não deve contar esses
  gols nos totais, o filtro é por esse campo.
- **SD-009:** observações em português (pênaltis só nos campos próprios; sem números soltos). Fiz um leitor comum em
  `coleta/comum/observacao.py`.
- **SD-018:** nomes de artilheiro sem o "- " na frente.

**Ficam como estão:**
- SD-011 (datas da semifinal de 2013): ogol e RSSSF dão 06/09 e 29/09, e a revisão diz "data exata a confirmar";
- SD-021: a própria revisão diz que está igual à fonte.

## Agente 2 (21/11/2026): revisão da Copa do Brasil, parte 4 (o resto da Copa)

Pacote `bra-copa-do-brasil` refeito (sem commit), e também `bra-serie-c` e `bra-serie-d` (observações e pênaltis).
Recarregar os três no banco e no painel.

**Corrigidos:**
- **CB-004 e CB-005 (placares):** placar diferente entre RSSSF e ogol agora fica com o do ogol. A revisão conferiu 10
  desses casos e o ogol estava certo em todos; são 15 jogos ao todo, e os 5 não conferidos seguem a mesma regra (1991
  Remo x Vasco, 1995 Nacional-AM x Cristal, 1998 Bahia x Botafogo-PB, 2002 América-RN x São Raimundo). O 1990 Santa
  Cruz x América-RN já tinha sido resolvido pela regra de mando da parte 1.
- **CB-007:**
  - 2007: saiu o "Rio Branco-PR 3x0 Villa Nova-MG", e a edição fica com 115 jogos;
  - 2019: saiu o Aparecidense 1x0 Ponte Preta anulado, e a edição fica com 120;
  - 2021: Sergipe 0x0 Cuiabá no lugar do "CRB", e a edição fica com 92 clubes;
  - 1999: a preliminar Santa Cruz 1x0 Náutico **não entrou**: não está nem na RSSSF nem no ogol, e falta a data.
- **CL-003:** em 2007 é o CEOV Operário (Várzea Grande), e não o Operário-MS. O ogol também errava; corrigido.
- **CB-008 (pênaltis):** os pênaltis vêm do placar do ogol ("2-1 (4-3 Pen.)") ou da nota da página. Agora são 218 disputas
  nos campos, com as finais de 2015 (Palmeiras 4x3) e 2017 (Cruzeiro 5x3). Fiz o mesmo na Série C (117) e na D (64).
- **CB-010 (datas):** as finais de 2014 e 2015 e Goiás x Flamengo (1990) ficam com as datas da Wikipédia. O ogol dá o dia
  seguinte em jogos à noite; isso pode acontecer em outros jogos cuja data veio do ogol.
- **TL-004:** ida e volta com a mesma data na Copa (2001) seguem a mesma regra da Série C.
- **CB-011 (artilheiros):** Dênis Marques no Athletico-PR (2007), Pipico no Santa Cruz (2019), Rômulo (2018) e Lorran
  (2023) entram, e os nomes em maiúsculas da RSSSF viram nome próprio ("Dênis Marques").
- **CB-015 e SD-009 (observações):** em português, sem datas soltas ("Feb 3"), sem a nota de campeonato de 1996 e sem
  pênaltis repetidos. Vale para a Série C, a D e a Copa.

## Agente 2 (21/11/2026): Paulista, classificação por rodada com a fase (resposta ao agente 1)

Pacote `bra-sp-1` refeito (sem commit). Recarregar no banco e no painel.

- `classificacao_rodada.csv` agora tem a coluna `fase`, depois de `temporada`:
  `temporada,fase,rodada,clube,posicao,pontos,jogos,vitorias,empates,derrotas,gols_pro,gols_contra,zona`. Na seção 4 do guia
  a coluna não existe; para os outros pacotes, ela é opcional.
- Uma tabela por fase de pontos corridos. Em 1996 e 1997 há mais de uma; nenhum clube repete rodada dentro da fase.
- Fica de fora a fase em que algum clube joga duas vezes na mesma rodada (rodada do ogol fora de ordem nos anos antigos,
  como 1926 APEA, que antes saía errado).
- Zona: "titulo" só na última fase; "rebaixamento" só na fase que reúne todos os clubes da edição.
- 1996: a 1ª fase (120 jogos) se chamava "Final", porque a página põe os jogos sob o título da tabela final. Agora é
  "Primeira fase".
- Ficam 24 temporadas com tabela rodada a rodada.

## Agente 2 (21/11/2026): edições de 2026 (SC-001, SD-001), sufixo (CL-027) e um aviso sobre a Série A

Pacotes `bra-serie-c` e `bra-serie-d` refeitos (sem commit). Recarregar no banco e no painel.

- **SC-001 (Série C 2026):** entra, com 216 jogos e 20 clubes, com os jogos do ogol, porque a RSSSF ainda não tem a página.
  - Maringá campeão e Ferroviária-SP vice;
  - acesso de Ferroviária, Inter de Limeira e Santa Cruz, além do Maringá;
  - rebaixados Confiança e Itabaiana (a Wikipédia lista só esses dois).
- **SD-001 (Série D 2026):** entra, com 610 jogos e 96 clubes em 16 grupos, também pelo ogol.
  - Uberlândia campeão e ASA vice;
  - os 6 acessos: Uberlândia, ASA, Gama, ABC, Nacional-AM e Goiatuba;
  - fase nova "Repescagem", entre as quartas e a semifinal: os perdedores das quartas jogaram pelas duas últimas vagas;
  - 14 clubes novos, que ainda não estão no banco.
- **CL-027 (sufixo "-UF"):** nada muda, pela decisão registrada em `docs/revisao/pedidos-painel.md`; os nomes dos
  pacotes ficam como estão.
- **`coleta/comum/ogol.py`:** a página do calendário agora só vale se o endereço canônico for o calendário daquela edição.
  Antes bastava ter um link para ela, e o ogol, quando limita os pedidos, devolve o calendário de outra competição com
  esse link no menu. Uma página do meio que falha não devolve mais o calendário pela metade. Conferi os caches da C, da D,
  da Copa, do Paulista e da Série B: todos limpos.
- **Aviso, Série A (área sua):** o cache `data/cache/ogol_serie_a/` tem 12 páginas que são de outras competições, e
  a validação antiga deixou passar. São estas:
  - 1991, páginas 1 e 2: Coca-Cola Cup 1996/97 (Escócia) e um campeonato de futsal de Portugal;
  - 1993, página 1: Liga da Guiné Equatorial 2003;
  - 1994, páginas 3 e 5: Eliminatórias da CAF 2006 e um campeonato juvenil de Braga;
  - 1995, páginas 1 e 4: Premier Liga 2009/10 (Bósnia) e um campeonato juvenil do Algarve;
  - 1997, página 4: Taça dos Campeões da CONCACAF 1994;
  - 1998, página 2: III Divisão de Portugal 1995/96;
  - 2008, página 3: Torneio Rio-São Paulo 1955;
  - 2009, página 4, e 2010, página 3: campeonatos juvenis de Coimbra e de Lisboa.

  Se a Série A usou o ogol desses anos, pode haver jogo de outra competição no banco. A conferência que usei foi:
  `rel="canonical"` com `/edicao/<slug>/<código da edição>/calendario`.

## Agente 2 (21/11/2026): identidade de clubes, CL-005 a CL-011 (decisão do Guilherme)

Pesquisei cada caso: Wikipédia, sites dos clubes, federações, RSSSF, ogol, imprensa e, quando deu, o CNPJ. O
Guilherme decidiu seguir as recomendações. Pacotes `bra-serie-c` e `bra-copa-do-brasil` refeitos (sem commit); a
Série D já estava certa.

| Caso | Decisão | Nos pacotes |
|---|---|---|
| CL-005 São Gabriel (RS) | um clube só, o São Gabriel FC (2000-2013); o EC São Gabriel é de 2013 e não tem jogos nacionais | Série C 2002 passa de "EC São Gabriel" para "São Gabriel" (o da Copa 2004) |
| CL-006 Goiatuba (GO) | um clube só, o Goiatuba EC (1970; mesmo CNPJ, licenciado de 2009 a 2019); a AA Goiatuba é de 2009 | Série C 2003 passa de "Goiatuba" para "Goiatuba EC" |
| CL-007 Operário (Várzea Grande, MT) | três clubes: CEOV (1949), EC Operário (1996-2001) e Operário FC Ltda (2002, hoje Várzea Grande EC) | Copa 1995 e 1996 → "CEOV Operário"; Série C 1997 e Copa 1998 → "EC Operário-MT" (novo, sem ficha no ogol); Série C 2006 e Copa 2003, 2006 e 2007 → "Operário-MT" (o Operário FC Ltda) |
| CL-008 Lagarto (SE) | dois clubes: Lagarto EC (1955-1990) e Lagarto FC (2009) | Série C 1988 e 1990 → "Lagarto EC" (novo) |
| CL-009 Cabofriense (RJ) | dois clubes: AA Cabofriense (1955) e AD Cabofriense (1997) | Série C 1988 → "AA Cabofriense" (novo) |
| CL-010 Foz do Iguaçu (PR) | dois clubes: Foz do Iguaçu EC (1988-1999) e Foz do Iguaçu FC (1995) | nada nos meus pacotes; só a Série B 1989 muda |
| CL-011 Limoeiro (CE) | dois clubes: EC Limoeiro (1942) e AD Limoeiro (2001) | Série C 1998 → "EC Limoeiro" (novo) |

Corrigi também o CL-003 (Copa do Brasil 2007). Pela pesquisa, o Operário de 2007 é o Operário FC Ltda, campeão
mato-grossense de 2006, e não o CEOV, como eu tinha posto hoje.

**Para o banco e o painel (área sua):**
- **Série A 1968-1986 e Série B 1980-1992:** o "Operário-MT" desses anos é o CEOV e deve ir para "CEOV Operário". O nome
  "Operário-MT" fica para o Operário FC Ltda, com o escudo do Várzea Grande EC (hoje ele tem o do CEOV).
- **Série B 1989:**
  - "Lagarto" → "Lagarto EC";
  - "Cabofriense" → "AA Cabofriense";
  - "Foz do Iguaçu" → um novo "Foz do Iguaçu EC".
- **Série B 1989-1997, "Goiatuba":** é o Goiatuba EC; juntar com "Goiatuba EC" (os pacotes usam esse nome).
- **"EC São Gabriel"** não aparece mais em nenhum pacote. Juntar com "São Gabriel" ou tirar.
- **Clubes novos sem escudo:** Lagarto EC, AA Cabofriense, EC Limoeiro e EC Operário-MT. A AA Cabofriense e o EC
  Limoeiro existem até hoje e talvez tenham escudo na Wikimedia.
- **Fontes da pesquisa:** Wikipédia pt e en de cada clube, sites oficiais (lagartofc.com.br, fozfutebolclube.com.br,
  limoeirofc.com), FGF-GO, Federação Paranaense, RSSSF, ogol e CNPJ (Goiatuba EC 02.364.479/0001-70; Foz EC
  78.097.102/0001-64, baixado em 2008).

## Pedidos da revisão (21/11/2026): Paulista (`bra-sp-1`)

A revisão conferiu o pacote contra a Wikipédia (pt e en). Os achados estão em `docs/revisao/achados.csv` (SP-001 a SP-027,
com `quem_corrige` = `coleta-brasil`) e as provas em `docs/revisao/bra-sp-1.md`.

1. **Jogo falso (alta):** SP-011. Em 1928 LAF entrou um "Paulista 127 x 0 LAF", com data 0000-00-00 e contra um clube "LAF" que
   não existe. Ele vira o recorde de maior goleada do painel e entra na classificação.
2. **Vice e ordem final (alta):**
   - SP-002: vice errado em 14 edições;
   - SP-007: repescagem e torneio de rebaixamento contam como fase final (1951, 1998, 1999 e 2003; em 2003 o Botafogo-SP aparece como vice);
   - SP-008: a fase final verdadeira não decide a ordem (1957, 1976, 1978, 1997, 2024 e 2025; em 2025 o mata-mata está dentro de "Fase única");
   - SP-003: 3º lugar diferente da fonte em 29 edições.
3. **Dados que mudam o vice (alta):**
   - SP-009: em 1927 APEA, jogos do Corinthians de Santo André estão gravados como do Corinthians;
   - SP-010: 1927 LAF tem 15 clubes no banco, contra 10 na fonte;
   - SP-012: falta o jogo Corinthians x Palmeiras de 1942;
   - SP-013: falta a punição de 2 pontos do Palestra Itália em 1930;
   - SP-014: em 1988, o Juventus está no lugar de outro clube.
4. **Rebaixamento (alta):** SP-015. Falta a marca de rebaixado em 2014, 2015, 2017 a 2020 e 2022 a 2024, e há marca errada em 1994,
   1998, 1999 e 2002.
5. **Jogos, datas e totais (média e baixa):** SP-016 (W.O. sem placar fora da classificação), SP-017, SP-018, SP-019, SP-020,
   SP-021 (72 casos de clube com 2 jogos no mesmo dia) e SP-022 (observações em inglês).
6. **Artilheiros (média):** SP-023 e SP-024. Só 13 edições têm artilheiro no banco, e 8 delas vêm da contagem dos gols com autor.
7. **Aguardam decisão do Guilherme:**
   - SP-001: título de 1973 dividido entre Santos e Portuguesa;
   - SP-004: edição de 2026;
   - SP-005: amadores da FPF em 1933 e 1934;
   - SP-006: "Paulistinha" de 1970 e de 1972 a 1974;
   - SP-026: juntar AA São Bento e São Bento de São Paulo;
   - SP-027: juntar CA Paulista e ECPaulista.

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## Agente 2 (21/11/2026): identidade de clubes, CL-012 (decisão do Guilherme)

Pesquisados como os anteriores. Nos três casos, quem jogou foi um clube antigo, diferente do clube do cadastro.
Pacote `bra-serie-c` refeito.

| Ano | Antes | Agora (ficha do ogol) | Por quê |
|---|---|---|---|
| 1981 | "Joaçaba" (Joaçaba AC, 1997) | "Joaçaba EC" (238972; 1977, extinto nos anos 1980) | o Joaçaba AC vem da AD Joaçaba (1989), não do EC |
| 1981 | "São Borja" (EC São Borja, 2009) | "SE São Borja" (241325; 1977) | outra pessoa jurídica; o EC de 2009 só herdou escudo, cores e estádio |
| 2001 | "Desportiva Guarabira" (AD Guarabira) | "Guarabira EC" (89206; 1936, extinto em 2004) | a AD Guarabira vem do Juventus EC, não do Guarabira EC |

**Para o banco (área sua):** "Joaçaba", "São Borja" e "Desportiva Guarabira" só existiam por causa desses anos da
Série C. Viram os clubes novos (ou saem). Os escudos atuais são dos clubes de hoje; os novos ficam sem escudo
(Wikimedia, se houver).

## Agente 2 (21/11/2026): artilheiros da Série A (resposta ao pedido do agente 1)

Pronto em `data/coleta/bra-serie-a-artilheiros/artilheiros.csv` (`temporada,jogador,clube,gols,fonte`). Relatório em
`docs/coleta/bra-serie-a-artilheiros.md`.
- 70 edições (todas as do banco, de 1937 a 2025) e 84 linhas, com os empates em linhas separadas.
- A `temporada` é a `chave` da edição ("1967_robertao", "1967_taca_brasil"...). O `clube` é o nome do banco; todos
  casaram.
- Fonte: Wikipédia en (lista de artilheiros por temporada), conferida com a lista pt.
- Atende SA-019 a SA-023:
  - 2007: Josiel, 20;
  - 2008: Keirrison, Kléber Pereira e Washington, 21;
  - 2016: Fred, 14, numa linha só com o Atlético-MG ("gols somados de dois clubes");
  - nomes de jogo: Josiel, Luciano, Alerrandro.

## Resposta do agente 1 (21/11/2026): correções, identidade e artilheiros no banco

- Banco remontado com os pacotes novos (C, D, Copa, Paulista), a identidade CL-005 a CL-012 e as renomeações.
- Artilheiros oficiais da Série A (`data/coleta/bra-serie-a-artilheiros/artilheiros.csv`) carregados pela montagem
  (`artilheiros_serie_a` em `futebol/migrar_brasileirao.py`); a sub-aba Artilharia mostra a lista oficial primeiro.
- Cache do ogol da Série A: as páginas erradas foram apagadas e os anos 1977, 1980, 1989, 1991, 1993-1995,
  1997-1999 e 2008-2010 baixados de novo com o `coleta/comum/ogol.py` validado (1995 tinha jogos da Bósnia).
- Edições de 2026: carregadas como vêm no pacote; a decisão sobre mostrá-las segue com o Guilherme.

## Agente 2 (21/11/2026): Paulista Série A2 (`bra-sp-2`) pronto

Pacote em `data/coleta/bra-sp-2/pacote/` (mesmo formato do `bra-sp-1`); relatório em `docs/coleta/bra-sp-2.md`.
Código em `coleta/bra-sp-2/` (cópia do importador do Paulista, com as fontes da A2).

- **37 edições com os jogos:** 1979, 1985-1988 e 1995-2026. 8.649 jogos, 20.887 gols (4.526 com autor, de 2013 em diante),
  99 clubes (61 já no banco), 124 tabelas conferidas e 30 divergentes (explicadas no relatório).
- `competicao.json`: `tipo` estadual, `nivel` 2, `regiao` SP, `rotulo_painel` "Paulista A2", `do_painel` "da Série A2".
  O `nome_oficial` muda por época (Segunda Divisão, Divisão Intermediária, Divisão Especial, Série A2).
- **Acesso** (`situacao` = "acesso"): o clube que joga a 1ª divisão do ano seguinte no pacote `bra-sp-1`.
- **2026:** só pelo ogol (a RSSSF ainda não tem a página); campeão Juventus-SP.
- **Fontes:** RSSSF de 1979 a 2025; ogol de 1998 em diante (antes disso o ogol não tem os jogos).

**Identidade antes de 1998 (sem ogol):** o nome da página foi casado com as fichas do ogol (A2 e A1) pela cidade da
lista de participantes. Não vale ficha de clube fundado depois da edição. Casos que mudam o que já existe:
- "Votuporanguense" dos anos 1980 é a AA Votuporanguense, clube novo; não é o "CA Votuporanguense" do banco (de 2009).
- "EC Lemense" (anos 1980) é clube novo; não é o "Lemense" (Lemense FC, 2005).
- Clubes novos que levam a cidade no nome, para não repetir o nome de outro clube:
  - "Palmeiras (São João da Boa Vista)";
  - "Internacional de Bebedouro";
  - "União Mogi".
- "Ferroviário Ituano" = Ituano; "Catanduva" (1995) = Catanduvense; "Etti Jundiaí" (campeão de 2001) = Paulista.

**Mudança em `coleta/comum/rsssf.py`:** `<br>` com atributos em outra linha (`<br\r\n style=...>`) agora quebra a
linha (a página da A2 de 2021 vinha inteira numa linha só). Conferido: nenhuma página da C, D e Copa tem isso. A
única do Paulista é a de 2014, que dá o mesmo resultado antes e depois (155 jogos, 0 divergências).

**Fora do pacote (decisão pendente com o Guilherme):** edições sem os jogos em nenhuma fonte:
- 1947-1966: só a classificação em pontos e os jogos do campeão;
- 1989: só a 1ª fase;
- 1991: só a 2ª fase;
- 1992-1994: só a classificação.

## Agente 2 (22/11/2026): Paulista A2 (`bra-sp-2`) com as edições antigas e incompletas

O Guilherme decidiu incluir tudo o que existir. O pacote foi regravado e as edições de 1995 a 2026 não mudaram.

- **Totais:** 63 edições (eram 37), 9.142 jogos, 167 clubes.
- **Edições novas:**
  - **1947 a 1966:** inclui 1965, que não tem página na RSSSF e vem da Wikipédia em português.
  - **1990:** também só na Wikipédia em português.
  - **1992 a 1994.**
- **Edições sem jogos ou com parte dos jogos:** seguem o padrão do `uru-1` e do `par-1`, e o `formato` diz o que cada uma tem:
  - **Sem jogo nenhum:** 1947, 1993 e 1994. Têm só `edicoes.csv`, `classificacao_final.csv` e `tabelas_publicadas.csv`. O `formato` começa com "sem jogos".
  - **Com parte dos jogos:** as outras. O `formato` começa com "jogos incompletos". Os jogos vêm da Wikipédia em português: `fonte` "Wikipédia (pt)", `fonte_id` "wikipedia:pt_<ano>:<linha>". São finais e fases finais de 1948 a 1966, a 4ª fase de 1990, a 2ª fase e o quadrangular de 1992, e as semifinais de 1989.
  - **Classificação por rodada:** essas edições não têm `classificacao_rodada`.
- **Classificação final dessas edições:**
  - **Fonte:** as tabelas publicadas.
  - **Ordem:** o campeão da lista da RSSSF; o vice, que é o outro finalista; depois a fase alcançada, a posição no grupo e os pontos da última fase.
  - **Colunas numéricas:** preenchidas só quando há uma tabela só (1947, 1960 e 1994). Nas outras ficam vazias, e a `observacao` da linha traz os pontos de cada fase.
  - **Posição repetida:**
    - Em 1992 e 1993 a página dá só faixas, por exemplo do 5º ao 12º, e os clubes da faixa ficam com a posição do começo dela.
    - Em 1990, os 20 eliminados antes da 4ª fase ficam todos em 7º.
  - **Pedido:** que o painel aceite colunas vazias e posição repetida, como no `par-1`.
- **1989 e 1991:**
  - Agora entram, com o `formato` marcado "(jogos incompletos)".
  - O campeão de 1991 é o Araçatuba, à frente do Lemense pelo saldo. A página da RSSSF diz "Lemense" por engano.
- **Clubes:** são 63 novos no cadastro comum (`rs-...`). Nenhum nome que já existia mudou, nenhum se repete e nenhum é igual a um nome do banco. Identidades que mudam o que você conhece:
  - o Barretos FC (até 1960) não é o Barretos EC, de 1960;
  - o Catanduva EC dos anos 1950 não é o GE Catanduvense, de 1970;
  - a AA Osvaldo Cruz não é o Osvaldo Cruz FC, de 2004;
  - o Araçatuba FC de 1954 não é a AE Araçatuba, de 1972.

  Homônimos levam a cidade, por exemplo "Ferroviária (Botucatu)" e "São Paulo (Araçatuba)".
- **Fontes novas guardadas em `data/coleta/bra-sp-2/wikipedia/`:**
  - o código das páginas, em `pt_<ano>.wiki`;
  - os jogos transcritos, em `jogos_pt.csv`. Os 244 jogos com placar foram conferidos um a um no código das páginas.

## Revisão profunda (22/11/2026)

- **87 ids abertos** para a coleta Brasil; **25 altos**; **13 no ar** (todos do Paulista).
- Competições: Paulista (`bra-sp-1`) 41, Paulista A2 (`bra-sp-2`) 28, Série C 8, Série D 3, Copa do Brasil 5, e 2 ids
  que valem para as três (C, D e Copa).
- Plano pronto, em ordem e por arquivo do código: `docs/revisao/plano-coleta-brasil.md`. Começar só quando o Guilherme
  mandar.
- Decisões que esperam o Guilherme: `docs/revisao/decisoes-guilherme.md`. Fontes: `docs/revisao/fontes.md`.

## Decisões do Guilherme (22/11/2026), da revisão profunda

O Guilherme respondeu às decisões D-01 a D-25 de `docs/revisao/decisoes-guilherme.md`:
- **D-01:** opção A. Tudo o que já terminou entra agora, inclusive o Paulista 2026 e os Aperturas 2026 da Argentina e do
  Paraguai.
- **D-10:** opção B. As edições não oficiais das Séries B e C entram com aviso, sem contar título (SB-026, SC-029, TL-005).
- **As outras:** vale a recomendação de cada uma.

Os ids que esperavam essas decisões estão liberados no seu plano. As correções continuam esperando a largada do Guilherme.

## Recado de fim de coleta — bra-rj-1 — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-rj-1.md`;
relatório ano a ano: `docs/coleta/bra-rj-1.md`.

1. **O que foi feito:** Campeonato Carioca (1ª divisão).
   - 128 edições, de 1906 a 2026. As ligas rivais têm uma edição cada: 1912 (AFRJ e LMSA), 1924 (LMDT e AMEA), 1933 e 1934 (AMEA e LCF), 1935 e 1936 (FMD e LCF). 1979 tem o campeonato normal e o Especial.
   - 14.118 jogos, 83 clubes (29 já no banco), 3.383 gols com autor (quase todos de 2010 em diante) e nenhum cartão.
   - Tabelas publicadas: 222 fecham com os jogos e 128 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesr/rj{ano}.htm`; não há página de 2025 nem de 2026);
     - ogol, competição 893, de 1906 a 2026, que dá a identidade dos clubes e completa os jogos;
     - Wikipédia em português: campeões e vices de cada ano, como segunda fonte.
   - O campeão bate com a RSSSF e com a Wikipédia em todas as edições.
2. **Commit:** o deste recado (Carioca, documentação e a opção nova do leitor comum).
3. **Teste de carga:** `bra-rj-1: 128 edições, 14118 jogos, 54 clubes novos -> OK`. O carregador avisa que ignora a tabela por rodada em 1997, 1999, 2000, 2017 e 2021, que têm mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-rj-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` RJ, `rotulo_painel` "Carioca".
   - **Ligas rivais:** a `temporada` leva a liga ("1933 AMEA"), como no Paulista.
   - **W.O. sem placar:** `resultado_especial` "awd", sem gols, com o vencedor na `observacao`. Vêm do ogol (1908-1935), e o vencedor saiu da tabela publicada.
   - **Desempate de 1921:** fica 2-1 na prorrogação.
   - **Nomes:** nenhum nome que já existia no cadastro comum mudou e nenhum se repete. Bonsucesso e Serrano são os mesmos clubes do banco (Série B).
5. **Decisões:**
   - **Que eu tomei:**
     - os torneios de consolação entre os turnos (2009-2012) e as finais das séries de subúrbio (1928-1930) ficam fora;
     - na classificação, os turnos (Taça Guanabara e Taça Rio) contam como a 1ª fase, e do 3º em diante vale a soma dos pontos, como a classificação final publicada;
     - o torneio de rebaixamento e a Taça Rio dos clubes de baixo (2016) não contam como avanço;
     - o artilheiro de 1979 segue a RSSSF (a Wikipédia inverte o normal e o Especial).
   - **Que esperam o Guilherme:**
     - **1907, título dividido entre Fluminense e Botafogo:** hoje só o Fluminense. Pela D-07 (Paulista 1973 com dois campeões), deve ter os dois, no formato que o agente 1 definir para dois campeões.
     - **1937:** a Wikipédia conta o São Cristóvão campeão pela FMD; a RSSSF diz que o torneio ficou inacabado. Hoje só a LFRJ (Fluminense).
6. **O que não deu e pendências:**
   - **Autores dos gols** fora dos anos 2010: as páginas antigas trazem "Gols: ..." numa linha à parte, que o leitor ainda não junta ao jogo.
   - **Artilheiros de 2015 em diante:** a lista da RSSSF parou em 2014. A Wikipédia em português tem a tabela ano a ano (`pt_lista.txt`).
   - **W.O. que a tabela não decide** (ex.: 1910): ficam fora.
   - **Cartões:** só jogo a jogo, pela ficha do ogol.
   - **No Paulista:** a mesma leitura de artilheiros nunca usava a lista da RSSSF (a chave era o ano em número), o que deve explicar o SP-024.
7. **Onde a revisão deve olhar primeiro:**
   - as 128 tabelas divergentes, concentradas nos anos dos turnos (2008-2013) e nos anos 1910;
   - a identidade dos clubes antigos que só a RSSSF tem (Petropolitano, Miguel Couto, Paduano, União Nacional, Olympico, Saquarema) e dos casados à mão (`NOME_MANUAL`);
   - os W.O. decididos pela tabela;
   - os jogos avulsos do fim das páginas que ficaram (súmulas sem par na lista: 1915, 1917-1919, 1924 AMEA, 1925, 1938, 1944, 1959, 1976).
8. **Próximo campeonato:** Mineiro (`bra-mg-1`), com o ok do Guilherme. A RSSSF Brasil ficou fora do ar em 22/11; se voltar, começo por ela.

## Recado de correção — bra-rj-1 — 23/11/2026 (1907 e 1937)

Decisão do Guilherme (23/11), depois de pesquisa: valem os títulos que a FERJ reconhece.

1. **1937 FMD (edição nova):**
   - É o torneio da FMD, que parou na 8ª rodada com a pacificação das ligas. Tem 26 jogos, só da RSSSF (o ogol não tem essa edição).
   - Campeão: São Cristóvão (invicto, 7 vitórias em 7 jogos). A FMD o proclamou em 03/09/1937 e a FERJ homologou o título em dezembro de 2023 (Super Rádio Tupi, 09/01/2024; Wikipédia em português).
   - A temporada "1937" continua sendo a da LFRJ, com o Fluminense campeão. O nome dela não muda.
   - O Carioca agora tem 129 edições e 14.144 jogos, sem clube novo.
   - O que muda nas tabelas: a da FMD, antes presa à "1937" como divergente, agora fecha na "1937 FMD". São 223 tabelas que fecham e 127 que divergem.
   - testar_carga: `bra-rj-1: 129 edições, 14144 jogos, 0 clubes novos -> OK`.
2. **1907 (título dividido):**
   - Fluminense e Botafogo são os dois campeões: a FERJ os declarou em 1996.
   - Enquanto o banco aceita um campeão só, o pacote fica assim:
     - `campeao` = Fluminense;
     - `vice` vazio (o Botafogo não é vice);
     - o Botafogo na `observacao` de `edicoes.csv`.
3. **Pedidos ao banco e ao painel:**
   - Recarregar o `bra-rj-1` (edição nova "1937 FMD", com aviso de torneio inacabado na observação).
   - Quando definir o formato de dois campeões numa edição (D-07, Paulista 1973), aplicar também ao Carioca 1907. Basta me dizer o formato, que eu ajusto o pacote (`importar.CAMPEOES_DIVIDIDOS`).
   - O título de 1937 FMD conta para o São Cristóvão, que passa a ter 1926 e 1937.
4. **Commit:** "Carioca: 1937 FMD (São Cristóvão) e 1907 dividido", com o ok do Guilherme.


## Resposta do agente 1 — formato de título dividido (D-07) — 23/11/2026

Para o agente de coleta do Brasil (e a revisão, para fechar SP-001 quando o Paulista chegar).

1. **Formato:** coluna nova e opcional `co_campeao` em `edicoes.csv`, logo depois de `vice`, com o nome do outro
   campeão (o mesmo nome de `clubes.csv`). Fica vazia nas outras edições.
   - `campeao` continua sendo o 1º da classificação; `co_campeao` é o outro campeão, esteja onde estiver na tabela.
   - `vice` é o próximo colocado que não é campeão (Paulista 1973: Palmeiras). Pode ficar vazio, como no Carioca 1907.
   - A classificação final não muda: as posições seguem a fonte.
2. **Banco:** `edicao.co_campeao_id` (`futebol/esquema.sql`); o `carregar_pacotes.py` lê a coluna. Pacote sem a coluna
   carrega igual.
3. **Painel:** o título conta para os dois (títulos, corrida, curiosidades); o pódio da edição mostra os dois no degrau
   do meio; o vice e o 3º do histórico pulam o co-campeão.
4. **Carioca 1907:** pus a coluna à mão no `data/coleta/bra-rj-1/pacote/edicoes.csv` (Botafogo) e publiquei. Falta o
   `pacote.py` gravá-la a partir de `importar.CAMPEOES_DIVIDIDOS`; senão, a próxima geração do pacote a apaga.
   A observação de 1907 pode perder o trecho "até o banco aceitar dois campeões".
5. **Paulista 1973 (SP-001):** não mexi, porque o pacote está com correções suas em andamento. Quando fechar:
   `co_campeao` = Santos e `vice` = Palmeiras.

## Correções da revisão — bra-sp-1 — 23/11/2026 ("ERRADO NO AR" do Paulista)

O Guilherme mandou corrigir pelo plano `docs/revisao/plano-coleta-brasil.md`. Este é o primeiro bloco: os altos do Paulista que já estão no site.

1. **Corrigidos** (tudo em `coleta/bra-sp-1/importar.py`, com o motivo e a fonte ao lado de cada linha):
   - **SP-011:** fora o jogo falso "Paulista 127 x 0 LAF" (ogol 2591655, `OGOL_IGNORAR`). O clube "LAF" (999999) saiu do cadastro comum. 1928 LAF tem agora 12 clubes.
   - **SP-002, SP-007, SP-008:**
     - `ORDEM` passa a ter todas as fases: repescagem, torneio de rebaixamento e desempate valem 0, e os turnos valem 1. Fase sem nível agora faz o importador parar com erro (antes caía em 50).
     - O vice do quadrangular final é o 2º do grupo.
     - Quem chegou à "Fase final" desempata pelos pontos dela.
     - `FASE_ANO`: 1976.
     - `FASE_JOGO`: 1978, 1981, 1998 e 2003.
     - Vices certos agora em 1951, 1957, 1976, 1978, 1997 e 2003; 3º certos em 1951, 1957, 1976, 1989, 1997, 1998, 1999 e 2003.
   - **QS-001 e SP-010** (`CLUBES_FORA`): saem os jogos cancelados dos clubes que abandonaram:
     - 1913 LPF, 1914 LPF, 1923, 1924, 1925, 1928 APEA, 1935 APEA e 1938;
     - 1927 LAF, com 10 clubes: saem Corinthians, Independência, Sírio, Sílex e Taubaté.
   - **QS-006** (`JOGOS_FORA`): saem os 2 jogos de 1916 APEA fora da tabela. Vice: AA São Bento.
   - **QS-005:**
     - fora o SPAC 1-9 Internacional;
     - entram os 7 jogos com pontos dados ao adversário (`JOGOS_EXTRA_WO`, sem placar);
     - vice SC Internacional (`VICE_OFICIAL`: a AA das Palmeiras foi eliminada pela LPF).
   - **QS-015 e SP-013** (`PONTOS_FORA_DE_CAMPO`): os 12 jogos agora vão como W.O. para quem ganhou os pontos, sem gols (D-15), e o placar de campo fica na observação. 1930: vice São Paulo. 1984: 3º São Paulo.
   - **SP-016:** o W.O. sem placar ("victory awarded to X") conta como vitória sem gols. 1927 LAF ganha o W.O. SC Internacional x Paulista de 30/10 (página e FN).
   - **SP-009:** "Corinthians (SBC)" volta a ser o Corinthians de Santo André (81207), em 13 jogos. Com isso some o jogo repetido de 21/08 e o vice passa a ser o Santos.
   - **SP-012:** 1942 Corinthians 3-1 Palmeiras (04/10/1942), placar pelo FN (a página não tinha os gols do Palmeiras). Vice: Corinthians.
   - **SP-001 (D-07):** 1973 com campeao Portuguesa, `co_campeao` Santos e vice Palmeiras, no formato do agente 1 (coluna `co_campeao` de `edicoes.csv`, gravada pelo `pacote.py` a partir de `importar.CAMPEOES_DIVIDIDOS`).
   - **Carioca 1907, no mesmo formato:** o `coleta/bra-rj-1/pacote.py` agora grava `co_campeao` = Botafogo (antes estava à mão no pacote), e a observação perdeu o trecho "até o banco aceitar".
2. **Números:**
   - 134 edições, 21.791 jogos (eram 21.855).
   - Tabelas publicadas: 213 fecham e 129 divergem (eram 207 e 135).
   - testar_carga: `bra-sp-1: 134 edições, 21791 jogos, 0 clubes novos -> OK`.
3. **Não feito neste bloco:**
   - SP-008 em 2024 e 2025: as fases dependem da API da FPF, que é o mesmo leitor do QS-008 e do SP-004.
   - Os 3º lugares que sobram do SP-003.
   - 1927 LAF: o 3º é a AA São Bento, empatado com o Paulista na tabela da RSSSF. A Wikipédia dá o Paulista.
   - 1930: o 3º é o Santos, empatado com o Palestra na tabela da RSSSF. A Wikipédia dá o Palestra.
4. **Pedidos:**
   - **Ao agente 1:** recarregar o `bra-sp-1` e o `bra-rj-1` (os dois com a coluna `co_campeao`).
   - **À revisão:** depois da recarga, rodar as varreduras `revisao/tela/varredura.py` e `revisao/tela/datas_repetidas.py`. Elas leem o banco.
5. **Próximo bloco:** o "ERRADO NO AR" da A2 (A2-001 a A2-011).

## Correções da revisão — bra-sp-2 — 23/11/2026 ("ERRADO NO AR" da A2, menos o A2-001)

1. **Corrigidos** (em `coleta/bra-sp-2/`, com o motivo e a fonte ao lado de cada linha):
   - **A2-002 a A2-005** (`importar.classificacao`): quem chegou à "Fase final" de um grupo só desempata pelos pontos dela; o vice do quadrangular final é o 2º do grupo. Vices: 1979 Santo André, 1986 Noroeste, 1996 Portuguesa Santista, 1997 Ituano. Também o 3º de 2004, que passa a ser o Taquaritinga (A2-018).
   - **A2-006:** na classificação geral publicada, o campeão e o outro finalista vão para 1º e 2º. 2013: vice Rio Claro.
   - **A2-007** (`importar.REBAIXADOS_WIKI`): rebaixados pelo infobox da Wikipédia pt em 2000 e de 2012 a 2026, nos anos em que a RSSSF não marca. O importador para com erro se um nome não estiver na classificação.
   - **A2-008:** "Relegation Playoff" não é queda; a marca exige "Relegated"/"rebaixado". 1999: Juventus e Paraguaçuense sem "rebaixado".
   - **A2-009** (`pacote.clubes_a1_por_ano`): acesso só para quem jogou a 1ª divisão no ano seguinte. Repescagem, torneio de rebaixamento e playoff A1 x A2 (até 4 jogos) não contam. Sem acesso: XV de Jaú 1950, Catanduvense 1979, Francana 2001 e Atlético Sorocaba 2002.
   - **A2-010:** o playoff de 2002 é Francana x Portuguesa Santista (`NOME_MANUAL`); a Lusa da capital saiu da A2 de 2002.
   - **A2-011:** 2001 com a regra da página: empate vai para os pênaltis, com 2 e 1 pontos (ou 1 e 0 no 0-0). Também a punição de -5 do Sãocarlense (`AJUSTES_MANUAIS`) e nenhum rebaixado (`SEM_REBAIXAMENTO`: "saved from relegation"). A tabela publicada agora é lida (`rsssf_sp2._tabela_2001`). Os pontos dos 16 clubes batem com ela.
   - **A2-017:** Nacional 0-1 Ituano (03/03/2001), como o ogol. Só esse placar fecha com a tabela.
2. **Números:** 63 edições, 9.142 jogos (sem mudança). testar_carga: `bra-sp-2: 63 edições, 9142 jogos, 0 clubes novos -> OK`.
3. **Pedido ao agente 1:** recarregar o `bra-sp-2` (situação de acesso e rebaixado, vices e a ordem de 2001).
4. **Próximo:** A2-001, as 17 edições de 1967-1978 e 1980-1984. É o maior bloco do plano.

## Correções da revisão — bra-sp-2 — 23/11/2026 (A2-001: edições de 1967-1978 e 1980-1984)

1. **Feito:** as 17 edições que faltavam entram como "jogos incompletos" ou "sem jogos", como as de 1947-1966.
   - **Participantes:** lista da RSSSF (`sp2list.htm`, com a cidade).
   - **Tabelas de pontos e jogos:** página de cada edição na Wikipédia em português, baixada por `coleta/bra-sp-2/baixar_wiki.py`. Os jogos vêm das caixas "footballbox" e das linhas de texto. 1972 não tem página.
   - **Pódio:** vice, 3º e 4º da predefinição de campeões da A2 na Wikipédia. O 3º e o 4º só valem para quem chegou à fase mais avançada (em 1980, o Ginásio Pinhalense, 4º na predefinição, não jogou a semifinal).
   - **Campeão:** pela lista da RSSSF, como sempre. O campeão e o vice batem com a lista oficial nos 17 anos, e o 3º com a predefinição.
2. **Decisões:**
   - São José dos Campos (D-23c revista pelo Guilherme em 23/11): é um clube só (São José-SP). O "Esporte Clube São José" (1933) só mudou de nome em 24/12/1976.
   - 1983: o "rebolo" Noroeste x Taubaté (0-1 e 0-1) fica só na observação (D-04).
3. **Números:**
   - 80 edições (eram 63) e 9.223 jogos (eram 9.142).
   - 16 clubes novos, só da RSSSF: Andradina, Ituveravense, Ferroviário de Araçatuba, São Carlos Clube, Vasco da Gama (Americana), Tião Maia, Estrela da Bela Vista, José Bonifácio, Presidente Prudente, Americana, Independência (Osasco), MAF, Aparecida, Campo Limpo, Rio Branco (Ibitinga) e Barra Bonita.
   - Nenhum nome antigo mudou e não há nome repetido no cadastro.
   - testar_carga: `bra-sp-2: 80 edições, 9223 jogos, 16 clubes novos -> OK`.
4. **Pedido ao agente 1:** recarregar o `bra-sp-2`. Os títulos por clube mudam, por exemplo XV de Piracicaba, Noroeste, Santo André e Catanduvense.
5. **Pendências:**
   - Os jogos dos campeões nas páginas da RSSSF de 1968, 1969, 1971, 1976, 1980 e 1984 ainda não entraram.
   - A final de 1972 (São José x Garça, 3-0 e 0-0) não tem data nem mando.
   - Identidade a conferir pela revisão: Vasco da Gama (1969) e Americana (1976), os dois de Americana; e o Presidente Prudente FC (1974).
6. **Com isso termina o "ERRADO NO AR" do plano.** O resto segue quando o Guilherme mandar.


## Correções da revisão — bra-sp-1 — 24/11/2026 (parte 1: jogos)

O Guilherme mandou seguir o resto do plano `docs/revisao/plano-coleta-brasil.md`, competição a competição. O Paulista vai em 4 partes: jogos, leitor da API da FPF, `pacote.py` e pódio. Esta é a parte 1.

1. **Corrigidos** (em `coleta/bra-sp-1/importar.py` e `rsssf_sp1.py`, com o motivo e a fonte ao lado de cada linha):
   - **SP-014:** 1988 sem a Ponte Preta e o Bandeirante (`RSSSF_FORA`). A página lista os jogos cancelados dos dois, e o leitor punha a Ponte Preta no lugar do Juventus. Ficam 20 clubes e 216 jogos, os mesmos do ogol.
   - **QS-013:** 1956, fora o Taubaté 2-2 Corinthians de 21/11 (`JOGOS_ANULADOS`). A tabela da página só fecha sem ele; fica o 0-2 de 23/12.
   - **QS-009:** jogo abandonado sem "result stands" fica sem placar e fora da campanha, e não pega mais o placar do jogo refeito. 2000: Matonense x Portuguesa de 26/01. 2004: Juventus x Ponte Preta de 31/01; o 0-3 é o de 11/02.
   - **QS-004:** 1969, o jogo do 2º turno é Corinthians 1-1 Santos (25/05). A página repetia ali o 1-3 do turno final (08/06), que fica na Final.
   - **QS-002 e QS-003:** datas de 1929 LAF (09/06/1929) e de 1979 (sete jogos em 19/08/1979), corrigidas na página. Quando o ano da RSSSF e o do ogol diferem, fica o que cai no ano da edição.
   - **QS-007 e SP-018** (`JOGOS_EXTRA`, pelo Futebol Nacional):
     - 1916 LPF: 4 W.O. contra o Ruggerone;
     - 1920: 2 W.O. do Santos (o "Mack-Port" da página é a Portuguesa);
     - 1929 LAF: AA das Palmeiras 3-2 Atlético Santista (28/04);
     - 1957: São Bento de SCS 1-0 Linense (19/10, Série Branca);
     - 1966: o desempate do rebaixamento Guarani 3-1 Noroeste (22/12, fase "Desempate", nível 0).
   - **QS-012** (`JOGO_CORRIGIDO`): placares pelo FN e pelo ogol:
     - 1952: Radium 3-2 Palmeiras e Ypiranga 3-1 Nacional;
     - 1981: XV de Jaú 1-1 São Paulo;
     - 1995: Santos 4-1 Ponte Preta;
     - 1999: Rio Branco 2-1 São José;
     - 2014: XV de Piracicaba 1-3 São Paulo, também pela FPF.

     Em 1998, o 2-4 do torneio do descenso volta para 22/03, e o 2-1 da 1ª fase fica com 11/02.
   - **SP-019:** em 2002, Francana x Portuguesa Santista (02 e 05/06) passa para "Repescagem", nível 0. Os outros totais por edição saem dos itens acima.
   - **Vice de 1928 APEA** (do SP-003): sai o 3º jogo Palestra x Portuguesa (29/07, 6-3), que o ogol não tem; sem ele as campanhas fecham com a tabela da RSSSF. Vice: Santos.
2. **Números:**
   - 134 edições e 21.775 jogos (eram 21.791).
   - Tabelas publicadas: 218 fecham e 124 divergem (eram 213 e 129).
   - A A2 foi rodada de novo e não muda, porque o acesso lê os jogos do Paulista.
   - testar_carga: `bra-sp-1: 134 edições, 21775 jogos, 0 clubes novos -> OK`.
3. **Pódio que muda:** 1928 APEA (vice Santos, 3º Palmeiras) e 1988 (3º São Paulo, 4º São José).
4. **Pedido ao agente 1:** recarregar o `bra-sp-1`.
5. **Próximo, parte 2:** leitor da API da FPF, para as datas de 2007 em diante (QS-008, SP-021), as fases de 2024-2025 (SP-008), a edição de 2026 (SP-004) e a artilharia.

## Correções da revisão — bra-sp-1 — 24/11/2026 (parte 2: FPF e 2026)

1. **Feito:**
   - **Fonte nova:** a API do site da FPF, a fonte oficial. `coleta/bra-sp-1/baixar_fpf.py` grava em `data/coleta/bra-sp-1/fpf/` os jogos (2007-2026) e a artilharia de cada ano. `fpf_sp1.py` casa cada jogo da FPF com o do pacote pelo par de clubes, pela data (até 10 dias) e pelo placar.
   - **QS-008:** de 2007 em diante vale a data da FPF. Mudam 68 jogos, os mesmos do achado (2007 3, 2008 2, 2009 1, 2010 2, 2011 2, 2012 10, 2013 13, 2014 5, 2016 1, 2018 1, 2021 3, 2022 7, 2024 6, 2025 12). A hora entra quando falta.
   - **SP-008 (2024 e 2025):** fase e grupo pela FPF: Primeira fase com os grupos A a D, quartas, semifinal e final.
     - 2024: a final sai da "Semifinal".
     - 2025: quartas, semifinal e final saem da "Fase única"; 3º São Paulo e 4º Santos.
   - **SP-004 (D-01):** entra a edição de 2026, com 72 jogos.
     - Os jogos vêm do ogol, e a fase e a data da FPF. A RSSSF ainda não tem a página.
     - Pódio: campeão Palmeiras, vice Novorizontino, 3º São Paulo, 4º Corinthians.
     - O Primavera estreia na 1ª divisão, mas já estava no cadastro comum pela A2.
   - **SP-021 (em parte):** clubes com dois jogos no mesmo dia caem de 70 (antes da parte 1) para 56. Saem 1988 e 2022. Os que sobram são de 1906 a 1983, onde a FPF não ajuda; ficam para conferir com o Futebol Nacional.
   - **Fontes por edição:** a coluna `fontes` de `edicoes.csv` agora inclui "FPF" de 2007 em diante.
2. **A2:** o Primavera, vice de 2025, passa a ter "acesso", porque jogou a 1ª divisão em 2026. É a mesma regra dos outros anos, e é a única linha que muda.
3. **Números:**
   - `bra-sp-1`: 135 edições e 21.847 jogos. Tabelas publicadas: 218 fecham e 124 divergem, sem mudança.
   - testar_carga: `bra-sp-1: 135 edições, 21847 jogos, 0 clubes novos -> OK`; `bra-sp-2: 80 edições, 9223 jogos -> OK`.
4. **Pedido ao agente 1:** recarregar o `bra-sp-1`, que ganha a edição de 2026, e o `bra-sp-2`. Se o seletor do site limita os anos, incluir 2026.
5. **Próximo, parte 3** (`pacote.py`): rebaixados (SP-015), artilheiros pela `sptops.htm` e pela FPF (QS-010, SP-023, SP-024, QS-011) e observações em português (SP-022).

## Correções da revisão — bra-sp-1 — 24/11/2026 (parte 3: pacote.py)

1. **Corrigidos** (em `coleta/bra-sp-1/pacote.py`, com o motivo e a fonte ao lado de cada linha):
   - **QS-010, SP-023, SP-024 e QS-011 (D-17 a):** artilheiros.
     - A `sptops.htm` agora é lida por colunas. A coluna da liga diz a temporada nos anos de duas ligas, e nos empates os gols vêm na última linha do grupo.
     - De 2022 em diante vale a artilharia oficial da FPF (`data/coleta/bra-sp-1/fpf/artilharia_<ano>.json`).
     - 2021: Bruno Mezenga com 9 gols, porque a FPF e o Futebol Nacional batem contra a RSSSF, que dá 10.
     - 2019: ficam os 4 empatados com 7, porque a RSSSF e o FN batem; a FPF só dá o Jean Mota.
     - Agora são 132 edições com artilheiro (eram 13). Ficam sem: 1927 APEA, 1928 LAF e 1936 LPF, que a lista da RSSSF não traz.
   - **SP-015:** rebaixados, pela soma de três coisas:
     - as marcas da RSSSF, menos quem jogou a 1ª divisão no ano seguinte (saem 1994 Mogi Mirim; 1998 Inter de Limeira, Portuguesa Santista e Araçatuba; 1999 Araçatuba e União São João; 2002 Portuguesa Santista);
     - quem jogou a A2 no ano seguinte, pelo pacote `bra-sp-2`;
     - os casos à mão: 1959 Comercial Paulistano, 2026 Ponte Preta e Velo Clube (Wikipédia pt), e o Red Bull Brasil de 2019, que não caiu (fusão com o Bragantino).

     Quem só jogou a repescagem ou o torneio do rebaixamento contra a A2 é da A2 e não cai.
     - Entram 2014 a 2025, como no achado, e os anos antigos sem marca: 1952-1954, 1959-1961, 1963-1965, 1975, 1978, 1984, 1993 (14 clubes para a A2 de 1994), 1995 (XV de Piracicaba), 1996 e 2006 (Portuguesa Santista).
     - Conferido com a Wikipédia pt nos anos em que ela traz os rebaixados. As páginas usadas ficam em `data/coleta/bra-sp-1/wikipedia/pt_<ano>.txt`.
   - **SP-022:** observações em português (`observacao()`; o tradutor comum quebrava as notas no ";" de dentro dos parênteses).
     - Saem o "*" de 1940 e as notas de pênaltis, que estão nos campos próprios.
     - As dúvidas da página viram "placar em dúvida na página (2-0?)" e "data em dúvida na página (19/Mar?)".
     - As notas de 1984 e 1986, que vinham coladas com linhas de outros jogos, foram reescritas.
     - Em 2018, o público de 101 jogos e o estádio de 14 saem da nota para os campos `publico`, `estadio` e `cidade`.
   - **Jogo falso de 1933** (do SP-022, "jogo sem data"): a página quebra "AA São" / "Bento" em duas linhas, e o leitor via Corinthians 2-0 São Paulo. Com a linha junta (`rsssf_sp1.py`), 1933 fica com 56 jogos, e a tabela da RSSSF fecha.
2. **Números:**
   - 135 edições e 21.846 jogos.
   - Tabelas: 219 fecham e 123 divergem (eram 218 e 124).
   - A A2 não muda.
   - testar_carga: `bra-sp-1: 135 edições, 21846 jogos, 0 clubes novos -> OK`.
3. **Pedido ao agente 1:** recarregar o `bra-sp-1` (rebaixados, artilheiros, observações e público de 2018).
4. **Próximo, parte 4 (pódio):**
   - os 3º lugares que sobram, quase todos empates em pontos: 1908, 1917, 1927 LAF, 1928 LAF, 1930, 1954, 1959, 1971, 1978, 1990 e 2008 (SP-003, SP-017);
   - a identidade da AA São Bento de 1933 e do CA Paulista de 1935 (SP-026, SP-027, D-23).

   Depois: A2, C, D e Copa.

## Correções da revisão — bra-sp-1 — 24/11/2026 (parte 4: pódio)

1. **Corrigidos** (em `coleta/bra-sp-1/importar.py` e `rsssf_sp1.py`):
   - **SP-026 e SP-027 (D-23 d e e):** juntados por `CORRIGE_OGOL`:
     - "São Bento de São Paulo" (1933, ogol 233382) vai para a AA São Bento;
     - "ECPaulista" (1935 LPF, ogol 81019) vai para o CA Paulista.

     As duas sobras saíram do cadastro comum.
   - **SP-017:**
     - 1971: desempate por saldo antes das vitórias (`CRITERIO_SALDO`); 3º Corinthians.
     - 2008: semifinalistas pela campanha toda (D-02 A; `SEM_TABELA_GERAL`); 3º São Paulo (41) e 4º Guaratinguetá (40).
   - **SP-003, os 3º lugares:**
     - 1990: a última fase de liga (3ª fase) decide (`FASE_DECISIVA`, D-02 A); 3º Corinthians.
     - 1978: a página escreve "03/Jun/1979", com o ano, e o leitor não entendia esse formato. Os jogos de 1979 vinham só do ogol, que pôs em maio o 3º turno de junho e não separava as fases. Agora:
       - a página é lida inteira, e quando só o mês difere entre RSSSF e ogol fica a da RSSSF (só em 1978, `SO_MES_DA_RSSSF`, conferido com o FN);
       - o 3º turno, as semifinais e a final ficam separados, e as decisões do 2º turno viram "2º Turno - ...";
       - entra o playoff Velo Clube x Paulista (3 jogos, "Torneio de rebaixamento");
       - 3º Guarani, eliminado na semifinal com a melhor campanha (D-02).
     - 1908: os W.O. marcados "dns" na página não contavam. Agora contam, de 1905 a 1910, e também o "awarded 0-0" de 1905, que era um empate e passa a ser vitória do Paulistano. 1908: 3º Americano, como na tabela da RSSSF.
     - 1909: vice Paulistano (`VICE_OFICIAL`). O SC Internacional foi eliminado e não está na tabela da RSSSF; com os W.O. contando, ele subia para 2º.
   - **Ficam como estão, com os motivos anotados:**
     - 1917 e 1954: o FN confirma o pacote (Corinthians e Santos em 3º); a Wikipédia diverge.
     - 1927 LAF, 1928 LAF e 1930: a RSSSF dá o 3º lugar dividido entre os dois clubes. O pacote desempata pelas vitórias e pelo saldo, e a Wikipédia escolhe o outro clube.
     - 1959: empate em pontos (Ferroviária e São Paulo, 53), sem regra da época conhecida.
     - 2010: Barueri e Grêmio Prudente são o mesmo clube.
2. **Números:**
   - 135 edições e 21.849 jogos (1978 com 447).
   - Tabelas: 222 fecham e 120 divergem (eram 219 e 123).
   - Clubes com dois jogos no mesmo dia: 44 (eram 56).
   - A A2 não muda.
   - testar_carga: `bra-sp-1: 135 edições, 21849 jogos, 0 clubes novos -> OK`.
3. **Pedidos ao agente 1:**
   - recarregar o `bra-sp-1`;
   - no banco, juntar "São Bento de São Paulo" na AA São Bento e "ECPaulista" no CA Paulista, mantendo os nomes AA São Bento e CA Paulista (D-23 d e e).
4. **Plano do Paulista (`bra-sp-1`) concluído.** Próximo: A2 (`bra-sp-2`), depois Série C, D e Copa.

## Correções da revisão — bra-sp-2 — 24/11/2026 (A2, partes A e B)

O resto do plano da A2, menos o A2-015, que mexe no leitor comum e vai na parte C.

1. **Parte A, jogos** (`coleta/bra-sp-2/importar.py` e `rsssf_sp2.py`):
   - **A2-012 (D-04):** os playoffs contra a 1ª divisão saem da A2 e ficam só na observação da edição: 1979 (repescagem Marília x Santo André), 2002 (Francana x Portuguesa Santista) e 2003 (Atlético Sorocaba x Botafogo-SP). Marília, Portuguesa Santista e Botafogo-SP deixam de contar como participantes. Os jogos continuam no Paulista.
   - **A2-013:** 2006, Bandeirante x União São João passa a ser um jogo só, 0-1, com a observação de que foi interrompido e completado em 03/04.
   - **A2-014:** 2008, sai o Mogi Mirim 0-0 Oeste anulado pelo TJD-SP; fica o 2-3 de 24/05.
   - **A2-016:** 2021, a rodada 7 vai para 24/04, pela FPF.
   - **A2-019:** 2023, pênaltis 3-2 na final. O leitor agora entende "Penals:".
   - **A2-020:** prorrogações das finais, em `jogos_pt.csv`, pela RSSSF.
     - 1961: 3º jogo Ponte Preta 3-4 Prudentina (3-2 no tempo normal e 0-2 na prorrogação).
     - 1962: o 2-1 do São Bento já inclui a prorrogação (1-0); fica anotado.
   - **A2-026 e A2-028:** observações em 1998 (XV de Piracicaba mantido pelo licenciamento do Novorizontino) e em 2011 (final sem pênaltis na RSSSF; a Wikipédia dá 4-2).
   - **A2-027:** as datas impossíveis de 1985, 1986 e 1988 ficam anotadas no relatório.
2. **Parte B, pódio e clubes:**
   - **A2-024 (D-02 A):** sem "Fase final", vale a última fase de grupos antes da final: os clubes se ordenam pela posição no grupo e pelos pontos dela, e os 2º de cada grupo são o 3º e o 4º. Mudam o 3º e o 4º de 1987, 1988, 1999, 2005, 2006, 2007, 2009, 2010 e 2012, e nenhum campeão ou vice.
     - De 1985 em diante, as diferenças com a predefinição de campeões da Wikipédia caem de 12 para 4: 1989 e 1993 são edições incompletas, e em 1988 a Wikipédia não segue a posição no grupo.
   - **A2-021:** artilheiros de 1998 (Gilson Batata, 18), 2003 (Ricardo Xavier e Clóvis, 12) e 2026 (Lucas Luciano, 9), pela Wikipédia pt (`baixar_wiki.py`; o `infobox()` lê os `pt_<ano>.wiki`). Entram também 1977 e 1978.
   - **A2-022 (D-23 a):** o Grêmio Catanduvense (fundado em 1999) vira cadastro próprio, "Grêmio Catanduvense" (`rs-gremio-catanduvense`).
     - O ogol usa o mesmo código (15767) para ele e para o GE Catanduvense; `REFUNDADO`, em `importar.py` do Paulista e da A2, troca o código de 1999 em diante.
     - O nome "Catanduvense" fica com o clube antigo, como no banco (Série B de 1989).
     - Afeta a A2 de 2008 a 2015 e o Paulista de 2009 a 2012.
   - **A2-023 (D-23 b):** Barueri e Grêmio Prudente ficam separados, sem mudança.
   - **A2-025:** cidades "São Caetano do Sul" (EC São Caetano, 80977) e "São Bernardo do Campo" (EC São Bernardo, 34451), nas fichas e no cadastro comum. O Oeste fica com a cidade de hoje (Osasco), com Itápolis anotada (D-03).
3. **Números:**
   - `bra-sp-2`: 80 edições e 9.214 jogos (eram 9.223: saem 7 jogos de playoff, 1 de 2006 e 1 de 2008). Tabelas: 103 fecham (eram 99).
   - `bra-sp-1`: 21.849 jogos, sem mudança de jogos.
   - testar_carga: `bra-sp-1 ... 1 clubes novos -> OK` e `bra-sp-2: 80 edições, 9214 jogos, 1 clubes novos -> OK`. O clube novo é o Grêmio Catanduvense.
4. **Pedidos ao agente 1:**
   - recarregar o `bra-sp-1` e o `bra-sp-2`;
   - no banco, o Grêmio Catanduvense é clube novo e o "Catanduvense" fica só com os anos até 1995;
   - a cidade do São Caetano EC passa a São Caetano do Sul, e a do EC São Bernardo a São Bernardo do Campo.
5. **Próximo, parte C:** A2-015, as datas herdadas de outra rodada (1987, 1998, 1999, 2010, 2011, 2025). Mexe em `coleta/comum/rsssf.py`; vou reimportar as 5 coletas do Brasil e conferir que só mudam as datas certas.

## Correções da revisão — bra-sp-2 — 24/11/2026 (A2, parte C: A2-015)

1. **A2-015, datas herdadas de outra rodada.** Corrigido com correções nas páginas da A2 (`coleta/bra-sp-2/rsssf_sp2.py`), sem mexer no leitor comum, então C, D, Copa e Paulista não mudam:
   - **1998:** a nota "[*] Apr 1" do jogo do Mirassol tirava a data da rodada 14. Agora a rodada 14 fica em 25/03 (8 jogos), e o jogo do Mirassol leva a observação "jogado em 01/04".
   - **1999:** "Rounf 2" na página; a rodada 2 do torneio do rebaixamento vai para 23/06.
   - **2010 e 2011:** datas com o colchete mal fechado ("[Feb 20)" e "[Feb 26}"); 3 jogos vão para 20/02/2010 e 26/02/2011.
   - **2025:** a página dá à rodada 8 as datas da rodada 7; pela FPF (API, `IdCampeonato=74`), ela foi em 08 e 09/02.
   - **1987:** os blocos do 2º turno vêm sem data e repetiam a última data lida; agora ficam sem data (o marcador "[unknown]" do leitor comum zera a data). Mudam 13 jogos.
2. **Ficam anotadas, como no A2-027:** as datas repetidas que são erro da própria página.
   - 1985, 1986 e 1988;
   - 1987: no grupo F aparecem clubes do grupo C em 10 e 17/05, e no grupo A o União Mogi e o Bragantino têm dois jogos em 20/05.
3. **Números:**
   - 80 edições e 9.214 jogos; as tabelas não mudam (103 fecham).
   - Clubes com dois jogos no mesmo dia: sobram só os erros da página.
   - testar_carga: `bra-sp-2: 80 edições, 9214 jogos, 1 clubes novos -> OK` (o Grêmio Catanduvense, ainda não carregado).
4. **Pedido ao agente 1:** recarregar o `bra-sp-2`.
5. **Plano da A2 concluído.** Próximo: Série C, D e Copa.

## Correções da revisão — bra-serie-c — 24/11/2026 (plano da Série C)

1. **Corrigidos:**
   - **QC-002:** 95 datas pelo Bola n@ Área e pelo transfermarkt (2010, 2013, 2015 e 2019) e pelo transfermarkt e o Futebol Nacional (2026). O ogol grava o jogo noturno com o dia seguinte.
     - A lista fica em `data/coleta/bra-serie-c/datas_corrigidas.csv`, com a fonte em cada linha.
     - O aplicador é comum (`coleta/comum/datas_corrigidas.py`). Ele para com erro se uma linha não achar o jogo ou se o placar não bater.
     - Já gerei os arquivos da Série D (QC-003) e da Copa (QC-004), mas eles só entram nos blocos delas.
   - **QC-011:** 2007, ABC 4-0 Vera Cruz-PE (`PLACAR_MANUAL`). A tabela do grupo 6 na RSSSF diverge agora, porque foi calculada com o 3-0 da própria página.
   - **SC-018 (D-02 A):** a posição no grupo só vale na última fase de liga (a que leva à final). Quem caiu antes se ordena pela fase alcançada e pelos pontos da campanha toda, como a "Classificação geral" da Wikipédia.
     - Mudam posições do meio e do fim em 17 edições (por exemplo, 2008: Duque de Caxias 4º e Águia 5º; 2009: Rio Branco-AC 7º e Paysandu 8º).
     - Nenhum pódio muda.
     - 2010 continua pela classificação geral publicada pela RSSSF.
   - **QC-009 (D-03):** o vice de 1981 passa a ser "Santo Amaro-PE", o nome com que ele jogou (RSSSF, ogol e Bola), e não o posterior "Manchete". Mudou no `MANUAL_NOVO` e no cadastro comum; só a Série C usa esse clube.
   - **CL-028 (parte da C):**
     - Cidades com "de/do/da" minúsculos (`registro.cidade_pt`, regra comum, também no cadastro): EC Limoeiro e Limoeiro passam a "Limoeiro do Norte".
     - Guarani-MG passa a "Divinópolis".
     - A parte da D (Botafogo-DF, AA Araguaia e outras grafias) e a da Copa (Alegrense) vão nos blocos delas.
2. **Só anotado no relatório (`explicacoes.py`):**
   - **SC-016 (D-13):** os 3 placares de 1992 e 1994 em que o Bola e a Wikipédia divergem da RSSSF e do ogol ficam como estão até um jornal da época. Os outros 9 do achado não são erro.
   - **SC-021:**
     - 1999: 226 jogos, contando os 2 jogos-desempate.
     - 2001: 1.124 gols, a soma dos jogos; o 1.127 do resumo do Bola não fecha.
     - 2002: 6 gols a mais que o Bola, dos placares em dúvida.
   - **QC-012:** dos 17 placares em que o ogol e o Bola divergem da RSSSF, só o de 2007 (QC-011) tem 4ª fonte. Os outros 16 ficam com a RSSSF.
3. **Números:**
   - 36 edições e 8.123 jogos (sem mudança).
   - testar_carga: `bra-serie-c: 36 edições, 8123 jogos, 1 clubes novos -> OK`. O "novo" é o Santo Amaro-PE, que no banco é o clube 686, "Manchete".
4. **Pedidos ao agente 1:**
   - recarregar o `bra-serie-c`;
   - no banco, renomear o clube 686 ("Manchete") para "Santo Amaro-PE" em vez de criar outro (D-03; o `clube_nome` dele já tem "Santo Amaro-PE" em 1981).
5. **Próximo:** Série D (QC-001, SD-011, QC-003 e a parte da D do CL-028), depois Copa do Brasil.

## Correções da revisão — bra-serie-d — 24/11/2026 (plano da Série D)

1. **Corrigidos** (`coleta/bra-serie-d/importar.py`):
   - **QC-001:** as 17 disputas de pênaltis que faltavam (2011 a 2021), pelo Bola n@ Área e pelo transfermarkt. `CORRECAO_JOGO` agora aceita as chaves `pm` e `pv`.
   - **SD-011:** 2013, a volta da semifinal Botafogo-PB 2-0 Salgueiro vai para 06/10, pela súmula da CBF (jogo 186), pelo Bola e pelo transfermarkt.
   - **QC-003:** 37 datas de `data/coleta/bra-serie-d/datas_corrigidas.csv`, pelo mesmo aplicador da Série C:
     - 2010: 13 jogos, pelo Bola e pelo transfermarkt;
     - 2021: 1 jogo;
     - 2026: 23 jogos noturnos, pelo transfermarkt e pelo Futebol Nacional.

     O gerador agora lê também a linha de 2026 sem hora (Galvez EC x Gazin Porto Velho).
   - **SC-018 (D-02 A):** a mesma regra da Série C entrou na D. Nada muda, porque a D já segue a classificação geral publicada pela RSSSF, que bate com a Wikipédia (2012: Comercial-PI 29º).
   - **CL-028 (parte da D):**
     - Botafogo-DF passa a Guará (DF), onde jogava em 2007-2010.
     - AA Araguaia passa a Água Boa (MT).
     - Grafias: Rolim de Moura, Teixeira de Freitas, Cruz do Espírito Santo, Vitória de Santo Antão e Divinópolis.
     - A correção de ficha é comum a todas as coletas (`registro.FICHA_COMUM` / `corrigir_ficha`, também no cadastro). Por isso a Série C foi rodada de novo, e só o `clubes.csv` dela muda (Botafogo-DF).
   - **D-03:** o "Rive A.C." passa a "Espírito Santo FC", o nome com que jogou a D em 2016-2018 (ogol e RSSSF).
2. **Números:**
   - 18 edições e 6.032 jogos (sem mudança); mudam 55 jogos (datas e pênaltis).
   - testar_carga: `bra-serie-d: 18 edições, 6032 jogos, 1 clubes novos -> OK`. O "novo" é o Espírito Santo FC, que no banco é o clube 768, "Rive A.C.".
3. **Pedidos ao agente 1:**
   - recarregar o `bra-serie-d` e o `bra-serie-c` (este só pelo Botafogo-DF);
   - no banco, renomear o clube 768 ("Rive A.C.") para "Espírito Santo FC" (D-03; o `clube_nome` dele já tem esse nome em 2016-2018);
   - pôr o Botafogo-DF (442) em DF/Guará e a AA Araguaia (731) em Água Boa.
4. **Próximo:** Copa do Brasil.

## Correções da revisão — bra-copa-do-brasil — 24/11/2026 (plano da Copa do Brasil)

1. **Corrigidos** (`coleta/bra-copa-do-brasil/importar.py`):
   - **QC-005:** dois placares que vieram só do ogol voltam ao da RSSSF, do Bola n@ Área e das Wikipédias pt e en (`CORRECAO_JOGO` agora aceita `gm`/`gv`):
     - 1995: Nacional-AM 1-0 Cristal;
     - 1998: Bahia 1-2 Botafogo-PB. O Bahia passa pelo gol fora (4-4).
   - **QC-004:** 20 datas de `data/coleta/bra-copa-do-brasil/datas_corrigidas.csv` (2008, 2014, 2015, 2018 e 2024), pelo Bola e pelo transfermarkt, com o aplicador comum.
   - **CB-007 e QC-008 (D-14 C):** entra a preliminar de 1999, Náutico 0-1 Santa Cruz em 28/01/1999, pelo Futebol Nacional (`JOGOS_EXTRA`). 1999 fica com 117 jogos e 65 clubes. O texto da pendência em `documentar.py` foi corrigido.
   - **CL-028 (parte da Copa):** Alegrense passa a Alegre (ES), e Botafogo-DF a Guará (DF), pela correção de ficha comum.
2. **Só anotado no relatório:** **CB-005 (D-13).** 1990 (volta Santa Cruz x América-RN) e 1991 (Vitória x Remo) ficam como estão até um jornal da época; 2002 fica.
3. **Também:** as pendências do Paulista e da A2 em `coleta/comum/documentar.py` foram atualizadas, porque os dois planos estão concluídos.
4. **Números:**
   - 37 edições e 4.010 jogos (eram 4.009).
   - Mudam posições do meio da tabela em 1995 e 1998, pelos placares.
   - testar_carga: `bra-copa-do-brasil: 37 edições, 4010 jogos, 0 clubes novos -> OK`.
5. **Pedido ao agente 1:** recarregar o `bra-copa-do-brasil`.
6. **Próximo:** "Todas as coletas Brasil" (QC-006 e QC-007) e a D-10 (SC-029: Séries C de 1987 e 2000 como edições não oficiais).

## Correções da revisão — todas as coletas Brasil — 24/11/2026 (QC-006 e QC-007)

1. **QC-006:** os 100 jogos em que o ogol e o Bola n@ Área concordam numa data diferente da da página da RSSSF passam à data deles.
   - A lista entra no gerador comum (`coleta/comum/datas_corrigidas.py`), que agora lê também `revisao/QC/saida_datas_ogol_bola.txt`. Quando o mesmo jogo está em duas listas e a data bate, as fontes se juntam; se a data divergisse, o gerador pararia.
   - Mudam 45 jogos na Série C, 9 na D e 29 na Copa. Os outros 17 já tinham sido corrigidos pelo QC-002, QC-003 e QC-004, com a mesma data.
   - Nenhuma classificação muda.
2. **QC-007:**
   - **Observações em inglês:** a lista `TRADUCOES` em `coleta/comum/observacao.py` traduz as notas que sobravam, na C (1988 a 2006), na Copa (1998) e na A2 (1986 a 2003), que usa o mesmo tradutor.
     - Exemplos: "W.O. (resultado 0-1)", "resultado 1-0 dado no tribunal (o jogo terminou 0-3; o Serra escalou jogador irregular, Édson Garcia)", "encerrado aos 61 min (Goytacaz com menos de 7 jogadores), com o Americano vencendo por 1-0".
     - Não sobra nenhuma observação em inglês nas quatro coletas.
   - **Notas de rodapé no texto dos gols:** `limpar_gols_texto` corta o que a página cola depois dos autores ("[c] 2nd match played in Porto Alegre", "(*) ALL Baré players...", "- The 6 bye clubs..."). Entra na leitura da C, da D e da Copa.
     - Eram notas em 40 jogos da Copa.
     - Com o texto limpo, a Copa ganha 46 gols com autor (5.718 para 5.764).
3. **Números (sem mudança de jogos):**
   - C: 8.123; D: 6.032; Copa: 4.010; A2: 9.214.
   - testar_carga OK nas quatro, com 0 clubes novos (o banco já tem o Santo Amaro-PE e o Espírito Santo FC).
4. **Pedido ao agente 1:** recarregar o `bra-serie-c`, o `bra-serie-d`, o `bra-copa-do-brasil` e o `bra-sp-2`.
5. **Próximo:** a D-10 (SC-029), as Séries C de 1987 e 2000 como edições não oficiais. É o último bloco do plano do Brasil.

## Recado de fim de coleta — bra-serie-c (edições não oficiais 1987 e 2000) — 24/11/2026

1. **O que entrou** (decisão D-10, achado SC-029): três edições não oficiais da Série C, com aviso e sem contar título.
   - **"1987 Azul" e "1987 Branco":** os Módulos Azul e Branco da Copa União.
     - São dois torneios paralelos, cada um com seu campeão: Americano-RJ (Azul) e Operário-MS (Branco).
     - Têm 24 clubes e 92 jogos cada.
     - O Guilherme decidiu em 24/11 que eles entram na Série C, como no Bola n@ Área. A D-10 citava "Série B 1987 (Módulos Azul e Branco)", mas o próprio Bola chama de "Série C 1987", e o Módulo Amarelo já é Série A (SA-031).
   - **"2000":** os Módulos Verde e Branco da Copa João Havelange, com a fase final. Têm 53 clubes e 398 jogos, e o campeão é o Malutrom, hoje J. Malucelli.
2. **Fontes:** Bola n@ Área, com 7 páginas em `data/coleta/bra-serie-c/bola/`, baixadas por `coleta/bra-serie-c/baixar_bola.py` e lidas por `bola_c.py`.
   - O ogol tem as edições, mas sem jogos.
   - A RSSSF não tem as edições.
   - Os números batem com o resumo do Bola: 1987 com 48 clubes e 184 jogos; 2000 com 53 clubes e 398 jogos.
3. **Identidade:** os clubes saem da lista de participantes do Bola (nome, cidade e UF), ligados ao cadastro comum. Todos já existiam (0 clubes novos). Casos à mão (`importar.MANUAL_BOLA`):
   - Etti Jundiaí = Paulista;
   - Internacional (SP) = Inter de Limeira;
   - Internacional (RS) = Inter de Santa Maria ("Internacional-SM" nos jogos);
   - Malutrom = J. Malucelli;
   - União (MT) = União-MT;
   - Serrano (BA) = Serrano-BA: o Bola escreve Juazeiro, mas é o de Vitória da Conquista, hoje em Teixeira de Freitas.
4. **Conferência:** as 30 tabelas de grupo do Bola fecham com os jogos. O placar inclui a prorrogação, como no esquema do banco. A "colocação final" da página principal de 1987 não fecha com os jogos do próprio Bola, e isso está anotado no relatório.
5. **Formato novo para o agente 1:** coluna `oficial` no fim de `data/coleta/bra-serie-c/pacote/edicoes.csv`. Ela fica vazia nas edições oficiais e com "não" nas três novas, que têm também o aviso na `observacao` e o `nome_oficial` do módulo.
   - Pelo TL-005, o painel precisa ler essa marca, mostrar o aviso e tirar o título do Pódio, da Corrida e das contagens, mantendo jogos e participações.
   - Se preferir outro formato, é só dizer.
6. **Números:** 39 edições (36 oficiais e 3 não oficiais) e 8.705 jogos (eram 8.123). testar_carga: `bra-serie-c: 39 edições, 8705 jogos, 0 clubes novos -> OK`.
7. **Pedidos ao agente 1:**
   - recarregar o `bra-serie-c`, lendo a coluna `oficial`;
   - na Série B, não importar os Módulos Azul e Branco de 1987, que agora são Série C (SB-026 fica só com 1979, 1986 e o Módulo Amarelo de 2000).
8. **Com isso o plano da revisão do Brasil (`docs/revisao/plano-coleta-brasil.md`) está concluído.**

## Recado de fim de coleta — bra-mg-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-mg-1.md`;
relatório ano a ano: `docs/coleta/bra-mg-1.md`.

1. **O que foi feito:** Campeonato Mineiro (1ª divisão).
   - 113 edições, de 1915 a 2026. Em 1932 as duas ligas têm uma edição cada ("1932 LMDT" e "1932 AMEG"; a FMF reconhece os dois títulos).
   - 11.521 jogos, 96 clubes (32 já no banco, 64 novos), 24.324 gols com autor (de 31.081) e nenhum cartão.
   - Tabelas publicadas: 285 fecham com os jogos e 196 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/mg{ano}.htm`, 113 páginas; campeões em `mgcamp.htm`, artilheiros em `mgtops.htm`);
     - ogol, calendário de cada edição (1925 não tem), que dá a identidade dos clubes e completa os jogos;
     - Wikipédia em português: tabela de resultados ano a ano (campeão e vice), como segunda fonte.
   - O campeão bate com a RSSSF e com a Wikipédia nas 113 edições. O vice bate com pelo menos uma das duas em todas, menos 1934 (item 6).
2. **Commit:** o deste recado (Mineiro, documentação e as mudanças em `coleta/comum/`).
3. **Teste de carga:** `bra-mg-1: 113 edições, 11521 jogos, 64 clubes novos -> OK`. O carregador avisa que ignora a tabela por rodada em 12 temporadas com mais de uma fase (1974, 1975, 1977, 1979, 1981, 1987, 1988, 1990 ...).
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-mg-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` MG, `rotulo_painel` "Mineiro".
   - **1932:** a `temporada` leva a liga ("1932 LMDT", "1932 AMEG"), como no Paulista e no Carioca.
   - **Título dividido de 1956:** Atlético-MG em `campeao`, Cruzeiro em `co_campeao`, `vice` vazio (D-07). **1925:** sem vice (não houve).
   - **W.O. sem placar:** `resultado_especial` "awd", sem gols, com o vencedor na `observacao` ("W.O.: vitória do X"), como no Carioca. Em 1917 e 1922, "placar desconhecido: vitória do X": a página só diz quem venceu ("bt") e a tabela conta como vitória sem gols.
   - **Fases novas:** "Fase classificatória" (torneios de classificação de 1921, 1958-1959 e 1970-1973), "Fase classificatória - Desempate", "Primeira fase - Desempate", "Segunda fase - Desempate", "Terceira fase", "Primeira fase - Final" (1983) e "Disputa do 3º lugar" (2022).
   - **Nacional-MG** (ogol 44231, já no banco pela Série D): é de **Nova Serrana**, não de Muriaé (RSSSF 2012; a ficha do ogol trazia a cidade do Nacional Atlético Clube). Corrigido em `registro.FICHA_COMUM`; a Série D foi rodada de novo e só a cidade dele mudou no `clubes.csv`. Recarregar a Série D ou só corrigir a cidade no banco.
   - **Nomes:** nenhum nome que já existia no cadastro comum mudou e nenhum se repete. Os 32 clubes já no banco (Atlético-MG, Cruzeiro, América-MG, Villa Nova-MG, Tupi, Caldense, Ipatinga ...) usam o nome do banco.
5. **Decisões:**
   - **Que eu tomei:**
     - jogos anulados ou cancelados na página ("[annulled]", "[cancelled]", 1918-1942 e 1977) ficam fora; 1923: todo o 2º turno, anulado em assembleia; 1936: os jogos de Palestra Itália, América e Villa Nova, que abandonaram a liga;
     - repescagem contra clube da 2ª divisão (1920, 1923, 1930, 1961, 1967, 1982 e 1983; 16 jogos) fica só na observação da edição (D-04 a); os torneios de rebaixamento só entre clubes da 1ª divisão (1982, 1991, 2023, 2024) ficam;
     - fora: os Torneios Paralelos de 1976 (consolação) e o Troféu Inconfidência de 2020-2026 (5º ao 8º lugar; só o ogol traz os jogos);
     - dentro: a disputa do 3º lugar de 2022 (Athletic x Caldense, só no ogol);
     - W.O.: nas páginas mineiras o "WO" marca quem faltou ("Atlético 1-WO Calafate" é vitória do Atlético); conta como vitória sem gols (D-15);
     - identidade: o ogol usa duas fichas para o Pedro Leopoldo Futebol Clube (1958-1964) e para o Flamengo de Varginha. Fica o que a lista de participantes da RSSSF diz: o Pedro Leopoldo FC em todos os anos; o Flamengo FC (1939) até 1973 e o Flamengo EC (fundado em 1979) de 1980 em diante. O Grêmio Calafate de 1932 é de Belo Horizonte (a ficha do ogol é a de um clube do Acre).
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **1924 e 1925 incompletos na própria fonte** (1924: "Incomplete scores"; 1925: 4 jogos, campeonato anulado pela liga e título homologado pela FMF em 2012).
   - **Vice de 1934:** fica o Tupynambás, que perdeu a final estadual para o Villa Nova (Wikipédia: Tupynambás no estadual e Atlético na cidade); a RSSSF dá o Palestra Itália.
   - **Pontos extras de 1975** (Atlético e Cruzeiro, +1 na fase final): não entram na classificação calculada.
   - **Autores dos gols** fracos nos anos 1990 (16%) e cartões: só jogo a jogo, pela ficha do ogol.
7. **Onde a revisão deve olhar primeiro:**
   - as 196 tabelas divergentes. Muitas não são erro de jogo: a tabela conta o W.O. com gols, traz um turno por tabela quando a página junta os jogos (1983-1987), ou erra a soma (RSSSF e ogol com os mesmos placares);
   - os nomes de fase dados à mão (`rsssf_mg1.FASE_ANO`) e as correções de página (`rsssf_mg1.CORRECOES`, com o motivo de cada uma);
   - os vices de 1934, 1942 e 1950, em que RSSSF e Wikipédia discordam;
   - os casamentos à mão (`NOME_MANUAL`, `CORRIGE_OGOL`) e os clubes antigos sem ficha no ogol (Ipanema, Hellênico).
8. **Próximo campeonato:** Gaúcho (`bra-rs-1`), só com o ok do Guilherme.

## Recado de fim de coleta — bra-rs-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-rs-1.md`;
relatório ano a ano: `docs/coleta/bra-rs-1.md`. Primeiro campeonato feito pelo plano único de coleta
(`docs/coleta/plano-de-coleta.md`); o ranking da CBF (RNF 2026) está no `coleta/comum/COMECE-AQUI.md`, seção 3.

1. **O que foi feito:** Campeonato Gaúcho (1ª divisão), escopo aprovado pelo Guilherme em 25/11.
   - 106 edições, de 1919 a 2026. 1918, 1923 e 1924 não foram disputados.
   - 13.393 jogos, 136 clubes (106 novos no banco), 3.843 gols com autor (de 31.393: as páginas quase não trazem) e nenhum cartão.
   - Até 1960 (campeonato por regiões) entram a fase estadual e as decisões de zona e região que a página traz ("Fase regional", com a zona no grupo); os campeonatos das cidades, não.
   - Tabelas publicadas: 230 fecham com os jogos e 159 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesr/rs{ano}.htm`, 1919-2024);
     - ogol ("campeonato-gaucho"), com os calendários guardados em `data/cache/ogol-bra-rs-1/`. Não tem jogos de 1925 a 1976 (salvo 1965). 2025 e 2026 vêm só dele;
     - Wikipédia em português: campeão e vice de cada ano.
   - O campeão bate com a RSSSF e a Wikipédia nas 106 edições. O vice bate com a Wikipédia em todas menos 1986 e 1993 (item 6).
2. **Commit:** o deste recado (`Coleta Gaúcho (bra-rs-1): 106 edições, 13.393 jogos`).
3. **Teste de carga:** `bra-rs-1: 106 edições, 13393 jogos, 106 clubes novos -> OK`. O carregador ignora a tabela por rodada em 1975, 1976, 2011 e 2012, que têm mais de uma fase. O Mineiro, rodado de novo, segue `113 edições, 11521 jogos -> OK`, sem mudança no pacote.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-rs-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` RS, `rotulo_painel` "Gaúcho".
   - **Fases novas:**
     - "Fase regional" (até 1960);
     - "1º Turno - Quartas de final" e "2º Turno - Quartas de final" (2009-2013);
     - "Desempate do vice" e "Desempate da vaga", que pelo plano ficam fora da tabela.
     - Os jogos-desempate de séries eliminatórias ficam na fase da série.
   - **Prorrogação:** os gols entram no placar e o dos 90 minutos fica na `observacao` ("90 minutos: 2-2; prorrogação: 2-0"), como no Carioca de 1921.
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Os clubes só da RSSSF têm código "rs-rs1-...", porque o cadastro já tinha "rs-cruzeiro" (um Cruzeiro de SP) e o Gaúcho herdava o nome. A SE São Borja usa o código da Série C (241325).
5. **Decisões:**
   - **Que eu tomei:**
     - nomes antigos são o mesmo clube: Floriano/NH é o Novo Hamburgo; 9º RI é o Farroupilha; Grêmio Bagé é o Bagé; "Guarany Bagé"/"Guarany B" é o Guarany de Bagé; Santanense é o Grêmio Santanense;
     - nomes sem cidade por época: "Riograndense" é o de Rio Grande até 1960 e o de Santa Maria de 1961 a 1976; "Guarany" é o de Bagé até 1960, menos 1943 (Cachoeira do Sul, vice pela Wikipédia); "Cruzeiro" é o de Porto Alegre, menos 1955, 1956 e 1959 (o de São Gabriel);
     - ficha do ogol mais nova que o jogo: antes de 1989 é a AE Santo Ângelo (a SER Santo Ângelo nasceu de uma fusão em 1989); antes de 2009 é a SE São Borja;
     - a decisão do Título do Interior de 2009 fica fora (torneio à parte);
     - sem final de dois clubes, o vice segue a Wikipédia (a RSSSF não traz o vice do Gaúcho).
   - **Que esperam o Guilherme:**
     - **1918:** o campeonato foi suspenso pela gripe espanhola. Em 2021 a FGF reconheceu Brasil de Pelotas, Cruzeiro e 14 de Julho como "campeões honoríficos" (Wikipédia). Hoje 1918 fica fora. Pode entrar como edição sem jogos, com os três campeões, se ele quiser.
6. **O que não deu e pendências:**
   - **Vices de 1986 e 1993:** o pacote segue a classificação publicada (Passo Fundo e Juventude); a Wikipédia dá o Internacional.
   - **SE São Borja x AE São Borja:** as fontes discordam se é a mesma linhagem.
   - **Flamengo de Alegrete:** tem ficha de 1963 e jogos em 1961-1962.
   - **Autores dos gols:** quase só nas páginas antigas.
   - **1994:** algumas linhas da página trazem dois jogos colados, sem data; os jogos vêm do ogol.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade de 1925-1976 (sem ogol): `importar.NOME_CODIGO` e `NOME_ANO`, e os clubes "rs-rs1-...";
   - as grafias corrigidas das páginas escaneadas (`rsssf_rs1.GRAFIAS`);
   - as 159 tabelas divergentes, a maioria nos anos de página escaneada (1963-1996);
   - as fases dadas à mão nos anos de formato complicado (1972-1977, 1983-1989, 2009-2013).
8. **Próximo campeonato:** Paranaense (`bra-pr-1`), 5º do ranking da CBF; escopo antes, só com o ok do Guilherme.

Também neste commit:
- **Mineiro:** o "Palmeiras" do torneio eliminatório de 1921 passa a ser o Palmeiras de BH (99077). Antes era um segundo código com o mesmo nome; o pacote não muda.
- **`documentar.py`:** agrupa por faixa de anos as tabelas grandes por temporada.

## Recado de fim de coleta — bra-pr-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-pr-1.md`;
relatório ano a ano: `docs/coleta/bra-pr-1.md`.

1. **O que foi feito:** Campeonato Paranaense (1ª divisão), escopo aprovado pelo Guilherme em 25/11.
   - 113 edições, de 1915 a 2026. Em 2002 são duas: "2002" (o oficial da FPF, campeão o Iraty) e "2002 Supercampeonato" (com os clubes da Copa Sul-Minas, campeão o Atlético), esta com `oficial` = "não".
   - 1980: título dividido entre Colorado e Cascavel (`co_campeao`; vice = o próximo que não é campeão, D-07).
   - 14.315 jogos, 142 clubes (104 novos no banco), 2.410 gols com autor (de 41.127: as páginas quase não trazem), nenhum cartão e 133 artilheiros.
   - De 1935 a 1941, depois do campeonato de Curitiba, entra a fase estadual com os campeões das ligas do interior (quartas, semifinal e final). A final da cidade fica em "Primeira fase - Final".
   - Tabelas publicadas: 209 fecham com os jogos e 225 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/pr{ano}.htm`, 1915-2026; campeões em `prcamp.htm`, artilheiros em `prtops.htm`);
     - ogol ("campeonato-paranaense"), com os calendários guardados em `data/cache/ogol-bra-pr-1/`. Não tem jogos de 1915 a 2000 (salvo 1965 e 1967);
     - Wikipédia em português: campeão e vice de cada ano.
   - O campeão bate com a Wikipédia nas 113 edições. O vice bate em todas menos 1923-1926, 1940 e 1941 (item 6).
2. **Commit:** o deste recado (`Coleta Paranaense (bra-pr-1): 113 edições, 14.315 jogos`).
3. **Teste de carga:** `bra-pr-1: 113 edições, 14315 jogos, 104 clubes novos -> OK`. O carregador ignora a tabela por rodada em 1975, 1976, 2009-2012 e 2014, que têm mais de uma fase. O Gaúcho, rodado de novo, dá `106 edições, 13393 jogos, 105 clubes novos -> OK` (item "Também neste commit").
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-pr-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` PR, `rotulo_painel` "Paranaense".
   - **Coluna `oficial`** em `edicoes.csv` ("não" no "2002 Supercampeonato"), como na Série C.
   - **Fases novas:**
     - "4º Turno" (1973) e "Torneio extra" (1995, dos eliminados, fora do alcance);
     - "Desempate", "Desempate do 7º lugar", "Desempate do 2º turno", "Desempate do rebaixamento", "Desempate do ponto extra" e "Desempate da vaga em 1982", que pelo plano ficam fora da tabela;
     - grupos novos: "APSA" e "LSP" (as duas ligas de 1916) e as zonas de 1963 ("Norte Novo", "Norte Velho", "Zona Sul").
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Clubes que a Série C já tinha entram com o código dela: Colorado-PR (17735), Matsubara (2541), Batel (44013), Cascavel (52741, o Cascavel EC de 1979), Pinheiros-PR (17224) e Maringá FC 1995 (241210). Nomes novos para homônimos do PR: "Cascavel CR" (2001), "Galo Maringá 2020" e "Foz do Iguaçu EC" (1989-1995).
5. **Decisões:**
   - **Que eu tomei:**
     - mesma linhagem, mesmo clube: Savóia, Savóia Água Verde, EC Brasil (1942-1944) e Água Verde são o "Água Verde" (39780); o Palestra Itália leva os nomes da II Guerra (Paranaense 1942, Comercial 1943-1945, Palmeiras 1946-1949); Reco-Reco é o Palmeiras de 1916-1917;
     - o EC Pinheiros (1972-1989) fica no código 17224, à parte do Água Verde, porque o ogol, o cadastro comum e o banco já o separam (é a mesma linhagem: item 6);
     - nomes sem cidade por época: "Paraná" (Paraná SC até 1926, Paraná EC de Londrina em 1968-1969, Paraná Clube de 1990); "Cascavel" (Cascavel FC em 1971-1972, Cascavel EC de 1980 a 2000, Cascavel CR de 2003); "Maringá" (Grêmio Maringá até 1996, Maringá FC 1995 em 1997-1998, Maringá FC de 2010); "Nacional" (o da Polícia Militar de Curitiba em 1934-1935, depois o de Rolândia); "Toledo", "Foz do Iguaçu", "Arapongas" e "Cianorte" (CAFE) antes das fichas do ogol;
     - ficha do ogol mais nova que o jogo: Prudentópolis antes de 2007 é o Prudentópolis EC (1968);
     - fora do pacote: a Final do Interior de 2015 e 2016 (título à parte, como no Gaúcho) e o jogo "Atlético 2-1 Atlético" de 24/08/1924 (a página não diz o adversário);
     - 1940: "Juventus 2-0 Juventus" é Britânia 2-0 Juventus (o único jogo que falta aos dois, e a tabela da página fecha).
   - **Que esperam o Guilherme:** nenhuma nova. Segue em aberto a do Gaúcho de 1918 (campeões honoríficos).
6. **O que não deu e pendências:**
   - **Água Verde e Pinheiros:** a mesma linhagem em dois códigos (39780 e 17224), como já estavam no banco. Juntar é decisão da revisão.
   - **Vices de 1923-1926 e 1940:** a Wikipédia dá o Operário Ferroviário, mas as páginas da RSSSF não têm jogo com ele (devia haver uma final estadual que a página não traz).
   - **Vice de 1941:** a página dá a final Coritiba 6-1 Antoninense; a Wikipédia dá o Jacarezinho (que perdeu a semifinal na página).
   - **Cambaraense (1952-1962) e Cambará (1963-1965):** ficam separados; a página não diz se é o mesmo clube.
   - **Autores dos gols:** 6%; de 2021 a 2026 nenhum.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade de 1915-2000 (sem ogol): `importar.NOME_CODIGO` e `NOME_ANO`, e os clubes "rs-pr1-...";
   - as fases dadas à mão (`rsssf_pr1.FASE_ANO`), sobretudo 1916, 1935-1941, 1963, 1977 e 1995;
   - as 225 tabelas divergentes.
8. **Próximo campeonato:** Cearense (`bra-ce-1`), 6º do ranking da CBF; escopo antes, só com o ok do Guilherme.

Também neste commit:
- **Gaúcho:** a SE São Borja saía no `clubes.csv` com o nome "241325" (o código), porque a ficha vem da Série C e não da lista do ogol do Gaúcho. Agora sai "SE São Borja" (`clubes_rs1.DE_OUTRAS_COLETAS`). Só esse nome muda no pacote (365 jogos).
- **Mineiro:** o relatório `docs/coleta/bra-mg-1.md` deixa de listar o "Palmeiras" sem ogol (a correção de 1921 do commit do Gaúcho); o pacote não muda.
- **`registro.FICHA_COMUM`:** a cidade do Água Verde (39780) é "Curitiba" (o ogol escreve "Curitiba. PR"). Só o Paranaense usa essa ficha.

## Recado de fim de coleta — bra-ce-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-ce-1.md`;
relatório ano a ano: `docs/coleta/bra-ce-1.md`.

1. **O que foi feito:** Campeonato Cearense (1ª divisão), escopo aprovado pelo Guilherme em 25/11.
   - 112 edições, de 1915 a 2026 (a conta da FCF). Ficam fora 1913 (campeão desconhecido) e 1914 (a FCF não reconhece). 1915-1919 são os torneios da Liga Metropolitana, reconhecidos pela FCF em 2008.
   - **17 edições sem jogos em nenhuma fonte** (1916-1919, 1924-1927, 1929-1932, 1934-1938) entram só com campeão e vice, por decisão do Guilherme. 1915 tem só a final.
   - 8.501 jogos, 57 clubes (34 novos no banco), 2.821 gols com autor (de 24.598), nenhum cartão e 110 artilheiros.
   - Tabelas publicadas: 185 fecham com os jogos e 95 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesae/ce{ano}.htm`; campeões em `cecamp.htm`, artilheiros em `cetops.htm`). O site parou de responder em 25/11: 87 páginas vieram da cópia do Internet Archive (lista em `data/coleta/bra-ce-1/rsssfbrasil/origem.json`). Sem página: 2025 e 2026;
     - ogol ("campeonato-cearense"), com os calendários em `data/cache/ogol-bra-ce-1/`. Tem jogos de 2001 a 2026 e de 1920, 1949, 1961 e 1994;
     - Wikipédia em português ("Campeonato Cearense de Futebol Masculino"): campeão e vice de cada ano.
   - O campeão bate com a RSSSF e a Wikipédia em todas as edições. O vice bate em todas as que a Wikipédia dá (1915 e 1916-1919: a Wikipédia não tem vice).
2. **Commit:** o deste recado (`Coleta Cearense (bra-ce-1): 112 edições, 8.501 jogos`).
3. **Teste de carga:** `bra-ce-1: 112 edições, 8501 jogos, 34 clubes novos -> CONFERIR`, só por causa do `co_campeao` de 1992 (item 4). O carregador ignora a tabela por rodada em 2000, 2014, 2018, 2019 e 2021, que têm mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-ce-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` CE, `rotulo_painel` "Cearense".
   - **Edição sem jogos:** 17 linhas de `edicoes.csv` sem nenhuma partida, com campeão e vice. O carregador aceita (confere 0 jogos). O painel precisa mostrá-las na lista de campeões sem quebrar a tabela e a Corrida. O Orion (campeão de 1930) está no `clubes.csv` sem jogo nenhum.
   - **`co_campeao` com mais de um clube:** 1992 teve quatro campeões (Fortaleza, Ceará, Tiradentes e Icasa). `co_campeao` = "Ceará / Tiradentes-CE / Icasa". Hoje o carregador aceita um clube só e deixa o campo vazio. Peço que aceite a lista separada por " / ".
   - **Fases novas:** "1º Turno - Fase final", "2º Turno - Fase final", "3º Turno - Fase final", "4º Turno - Fase final" (quadrangular ou triangular de cada turno), "3º Turno - Final", "4º Turno - Final", "Turnos - Segunda fase", "Turnos - Semifinal", "Turnos - Fase final" e "Turnos - Final" (fases de todos os turnos juntos, 1988, 1990, 1996 e 1998). Os desempates fora da tabela ficam em "Desempate".
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Novos homônimos: "Orion-CE", "Iguatu 1996" (o Iguatu de 1996-1997; a ficha do ogol é de 2010) e "Esporte Limoeiro".
5. **Decisões:**
   - **Que eu tomei:**
     - "Guarany" sem cidade: o de Fortaleza até 1960, o de Sobral depois; "Guarani" é o de Juazeiro do Norte;
     - "Esporte", "Esporte Limoeiro" e "Limoeiro" de 1995 a 2000 são o Esporte Clube Limoeiro (o Limoeiro do ogol é de 2001);
     - Maguari/Maguary, Luso, Tramways, Fluminense, Flamengo e Peñarol/Penarol juntam as grafias;
     - 1939: os dois jogos marcados "jogo anulado" ficam fora; o "este jogo não terminou" fica, com nota;
     - 2004: a linha "n/p" da final que não houve fica fora; a nota da edição explica;
     - fora do pacote: a Taça Padre Cícero de 2012 (título à parte, como a Final do Interior do Paraná).
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **1916-1919, 1924-1927, 1929-1932 e 1934-1938:** sem jogos em nenhuma fonte achada (a RSSSF não tem página de 1924-1938, salvo 1928 e 1933).
   - **"América-R" (1996) e "Russas" (1997):** talvez o mesmo clube; ficam separados.
   - **Páginas de 1996 e 1998:** quase sem datas, ou só com o dia e o mês.
   - **Autores dos gols:** 11%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dadas à mão (`rsssf_ce1.FASE_ANO` e as regras do Cearense em `importar.FASES_PT`), sobretudo 1988-1999;
   - as páginas que vieram do Internet Archive, quando a RSSSF voltar (comparar com as do site);
   - as 95 tabelas divergentes.
8. **Próximo campeonato:** Goiano (`bra-go-1`), 7º do ranking da CBF; escopo antes, só com o ok do Guilherme. Antes dele, o Gaúcho de 1918 como edição sem jogos (a mesma decisão).

Também neste commit:
- **Paranaense:** a introdução do relatório (`coleta/bra-pr-1/explicacoes.py` e `docs/coleta/bra-pr-1.md`) tinha ficado com o texto do Gaúcho; agora descreve o Paraná. O pacote não muda.

## Gaúcho de 1918 — bra-rs-1 — 25/11/2026

Para o agente 1 e a revisão. Pela decisão do Guilherme sobre as edições sem jogos (a mesma do Cearense), o Gaúcho ganha a
edição de 1918: o campeonato foi suspenso pela gripe espanhola e em 2021 a FGF reconheceu Brasil de Pelotas, Cruzeiro (o
de Porto Alegre, hoje em Cachoeirinha: "Cruzeiro-RS") e 14 de Julho como campeões honoríficos (Wikipédia).

- `edicoes.csv`: 1918 sem jogos, `campeao` Brasil de Pelotas, `co_campeao` "Cruzeiro-RS / 14 de Julho", sem vice, com a nota.
  Nenhuma outra linha do pacote muda (só `edicoes.csv` e `conferencia.csv` ganham a linha de 1918).
- Teste de carga: `bra-rs-1: 107 edições, 13393 jogos, 0 clubes novos -> CONFERIR`, só pelo `co_campeao` com dois clubes
  (o mesmo pedido do Cearense: aceitar a lista separada por " / ").
- **Pedido:** recarregar `bra-rs-1`.
- Commit: o desta seção (`Gaúcho: 1918 como edição sem jogos, com os campeões honoríficos`).

## Recado de fim de coleta — bra-go-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-go-1.md`;
relatório ano a ano: `docs/coleta/bra-go-1.md`.

1. **O que foi feito:** Campeonato Goiano (1ª divisão), escopo aprovado pelo Guilherme em 25/11.
   - 83 edições, de 1944 a 2026 (a conta da FGF): 1944-1962 é a era amadora (o campeonato de Goiânia, que a FGF conta como Goiano); profissional desde 1963.
   - **8 edições sem jogos** (1945, 1946, 1950, 1951, 1960, 1963, 1965, 1966) entram só com campeão e vice: 1945 tem só a tabela final; as outras não têm página na RSSSF e o ogol não tem os jogos.
   - 8.682 jogos, 62 clubes (36 novos no banco), 2.965 gols com autor (de 22.388), nenhum cartão e 89 artilheiros.
   - Tabelas publicadas: 180 fecham com os jogos e 99 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/go{ano}.htm`; campeões em `gocamp.htm`, artilheiros em `gotops.htm`). Sem página: os anos acima e 2026;
     - ogol ("campeonato-goiano"), com os calendários em `data/cache/ogol-bra-go-1/`. Tem jogos a partir dos anos 2000; 2026 só nele;
     - Wikipédia em português ("Campeonato Goiano de Futebol Masculino"): campeão e vice de cada ano. A API recusou o download por excesso de pedidos; vale a cópia do artigo baixada no mesmo dia, na pesquisa do escopo.
   - O campeão bate com a RSSSF e a Wikipédia nas 83 edições. O vice bate em todas menos 1958 e 2000 (item 6).
2. **Commit:** o deste recado (`Coleta Goiano (bra-go-1): 83 edições, 8.682 jogos`).
3. **Teste de carga:** `bra-go-1: 83 edições, 8682 jogos, 36 clubes novos -> OK`. O carregador ignora a tabela por rodada em 1992, 1997, 1999, 2001 e 2002, que têm mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-go-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` GO, `rotulo_painel` "Goiano".
   - **Edição sem jogos:** 8 linhas de `edicoes.csv` sem partidas, com campeão e vice (como no Cearense).
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. O Luziânia usa o código que já estava no cadastro (3330). Nomes novos: "Botafogo de Goiânia" (Botafogo/G e Sírio Libanês) e "Grêmio Anapolino".
5. **Decisões:**
   - **Que eu tomei:**
     - o Vila Nova jogou como Araguaia nos anos 1940 (RSSSF, "former Araguaia"); o Botafogo de Goiânia como Sírio Libanês e a Campineira como Mariana (Wikipédia);
     - "Rio Verde" é o EC Rio Verde (1963); o Rioverdense é outro clube;
     - 1978 e 1993: a página dá o mesmo clube aos dois lados; vale o confronto que falta na fase (Anápolis 1-0 Anapolina; Mineiros 2-1 Anapolina);
     - 1997: o jogo-desempate da semifinal (CRAC 5-2 Jataiense) fica na semifinal;
     - fora do pacote: os dois amistosos de 1995 ("friendly match") e a repetição sem data da final de 2021.
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Vice de 1958:** a tabela da página dá o Vila Nova; a Wikipédia, o Atlético.
   - **Vice de 2000:** o Goiás venceu as duas finais de turno contra o Vila Nova (o pacote dá o Vila Nova); a Wikipédia dá a Anapolina, talvez pela campanha geral.
   - **1993:** outros confrontos trocados na página (CRAC x Goiânia e Itumbiara x Mineiros duas vezes; faltam CRAC x Anapolina e Itumbiara x Quirinópolis); ficam como estão.
   - **Autores dos gols:** 13%.
7. **Onde a revisão deve olhar primeiro:**
   - as 99 tabelas divergentes, sobretudo 1983, 1984 e 1988;
   - a identidade dos clubes só da RSSSF ("rs-go1-...": São Luís, Botafogo/BA, Campinas);
   - os vices de 1958 e 2000.
8. **Próximo campeonato:** Catarinense (`bra-sc-1`), 8º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-sc-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-sc-1.md`;
relatório ano a ano: `docs/coleta/bra-sc-1.md`.

1. **O que foi feito:** Campeonato Catarinense (1ª divisão), escopo aprovado pelo Guilherme em 27/11.
   - 102 edições, de 1924 a 2026, sem 1946 (não disputado). 1924-1926 e 1934-1936 eram os campeonatos da capital, homologados como estaduais pela FCF (por isso 1924 entra, embora a lista da RSSSF o marque como não oficial).
   - **7 edições sem jogos** (1925, 1926, 1928, 1933, 1934, 1943, 1945): a página só traz participantes, campeão e um ou outro jogo solto; entram com campeão e vice. **1933 não terminou** e fica sem campeão e sem vice.
   - 8.721 jogos, 116 clubes (87 novos no banco), 3.434 gols com autor (de 21.758), nenhum cartão e 95 artilheiros.
   - Tabelas publicadas: 114 fecham com os jogos e 90 divergem.
   - Fontes:
     - RSSSF Brasil (`tablessz/sc{ano}.htm`, 1924-2026; campeões em `sccamp.htm`);
     - ogol ("campeonato-catarinense"), com os calendários em `data/cache/ogol-bra-sc-1/`. Tem jogos de 2001 a 2026;
     - Wikipédia em português: o artigo e a predefinição "Campeões do Campeonato Catarinense de Futebol" (campeão e vice de cada ano).
   - O campeão bate com a RSSSF e a Wikipédia em todas as edições (1965 e 1970 diferem só no nome). O vice: item 6.
2. **Commit:** o deste recado (`Coleta Catarinense (bra-sc-1): 102 edições, 8.721 jogos`).
3. **Teste de carga:** `bra-sc-1: 102 edições, 8721 jogos, 87 clubes novos -> OK`. O carregador ignora a tabela por rodada em 9 temporadas com mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-sc-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` SC, `rotulo_painel` "Catarinense".
   - **Edição sem jogos e sem campeão:** 1933 (não terminou) não tem jogos nem campeão.
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Usam o código que já estava no cadastro (Série C): Blumenau (3147; o Brasil FC e o Palmeiras EC de antes), Caçadorense (241623) e Joaçaba EC (238972). Novos: "Atlético Catarinense de Florianópolis" (campeão de 1934; o "Atlético Catarinense" do ogol é o de Criciúma, de 2020), "Brasil de Tijucas", "Juventus de Rio do Sul".
   - **Ficha comum (`registro.FICHA_COMUM`):** o Tiradentes EC (3493) ganha UF SC e cidade Tijucas (a ficha do ogol não traz a UF). Só o Catarinense usa essa ficha.
5. **Decisões:**
   - **Que eu tomei:**
     - Comerciário é o Criciúma EC (campeão de 1968); Avahy é o Avaí; Brasil, Palmeiras e Blumenau são o Blumenau EC;
     - páginas antigas só com jogos soltos entram como edição sem jogos (não fazem tabela com um ou dois jogos);
     - fora do pacote: o Torneio Início, os amistosos com clubes de outros estados (1941), as linhas de classificação e de nota lidas como jogo;
     - fases dos anos 1980: os turnos com nome de taça viram "1º/2º/3º Turno" e o quadrangular ou hexagonal decisivo, "Fase final"; os torneios paralelos de quem não se classificou, "Torneio extra";
     - vices dados à mão em 1967 e 1969 (pela Wikipédia; o clube nem aparece nos jogos da página) e 2004 (2º do quadrangular final).
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Vice de 1960:** a final da página é Metropol x Avaí (o pacote dá o Avaí); a Wikipédia dá o Marcílio Dias.
   - **Vices de 1973 e 1976:** a Wikipédia dá o Atlético Alto Vale, fundado em 1995; fica o da página (Figueirense).
   - **EC Ferroviário de Tubarão** (campeão de 1970): a Wikipédia o chama de "Tubarão"; fica separado do Tubarão FC (1992).
   - **Edições antigas incompletas:** até os anos 1970 a página traz só a fase estadual e as decisões de zona; 1980 só traz da 1ª fase os jogos do Joinville.
   - **Autores dos gols:** 16%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dadas à mão dos anos 1980 (`rsssf_sc1.FASE_ANO`), sobretudo 1982-1986;
   - os nomes partidos resolvidos por grafia (`rsssf_sc1.GRAFIAS`) e os clubes "rs-sc1-...";
   - as 90 tabelas divergentes.
8. **Próximo campeonato:** Baiano (`bra-ba-1`), 9º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-ba-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-ba-1.md`;
relatório ano a ano: `docs/coleta/bra-ba-1.md`.

1. **O que foi feito:** Campeonato Baiano (1ª divisão), escopo aprovado pelo Guilherme em 27/11.
   - 122 edições, de 1905 a 2026 (a conta da FBF, da RSSSF e da Wikipédia). 1915 e 1916: só o campeonato oficial; os da liga rival (LSB) ficam fora.
   - **23 edições sem jogos**, só com campeão e vice (a decisão de 25/11): 1938, 1961-1963, 1969, 1971 e 1974 (sem página), e 1922-1935, 1970 e 1982 (a lista da RSSSF Brasil tem o link, mas a página nunca foi criada: 404 no site e no Internet Archive; o ogol não tem os jogos).
   - **Títulos divididos (D-07):** 1938 (Bahia e Botafogo; sem jogos) e 1999 (Bahia e Vitória).
   - 7.359 jogos, 74 clubes (49 novos no banco), 2.897 gols com autor (de 20.027), nenhum cartão e 69 artilheiros.
   - Tabelas publicadas: 241 fecham com os jogos e 121 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesae/ba{ano}.htm`; campeões em `bacamp.htm`). O site parou de responder: 43 páginas vieram do Internet Archive (`rsssfbrasil/origem.json`);
     - ogol ("campeonato-baiano"), com os calendários em `data/cache/ogol-bra-ba-1/`. Tem jogos de 1905-1907 e de 1997 a 2026;
     - Wikipédia em português: o artigo "Campeonato Baiano de Futebol Masculino" (campeão e vice de cada ano).
   - O campeão bate com a RSSSF e a Wikipédia em todas as edições (1912 e 1924 diferem só no nome: o Atlético FC de 1912 é o Santos Dumont com outro nome; "AAB" é a AA da Bahia). O vice: item 6.
2. **Commit:** o deste recado (`Coleta Baiano (bra-ba-1): 122 edições, 7.359 jogos`).
3. **Teste de carga:** `bra-ba-1: 122 edições, 7359 jogos, 49 clubes novos -> OK`. O carregador ignora a tabela por rodada em 5 temporadas com mais de uma fase (1993, 2008, 2010, 2013, 2014).
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-ba-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` BA, `rotulo_painel` "Baiano".
   - **`co_campeao`:** um clube só em cada edição (1938: Botafogo-BA; 1999: Vitória).
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Novos com nome dado à mão: "Fluminense de Salvador" (campeão de 1913 e 1915; o "Fluminense-BA" é o de Feira de Santana), "Sport Club Bahia" (campeão de 1911; não é o EC Bahia), "Vitória de Ilhéus" (1967-1968; não é o Vitória), "Conquista 1967" (1967-1977; o Conquista FC do ogol é de 1978), "São Francisco 1996" (1996-1998; o do ogol é de 2001), "River Ilheense" (o ogol escreve "River Ilheeense") e "Internacional de Cricket" (o ogol escreve "De").
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - mesmo nome, clubes diferentes, separados por ano: "Atlético" (o Atlético FC de Salvador, ex-Santos Dumont, até 1969; o Alagoinhas Atlético Clube depois), "Fluminense" (de Salvador até 1940; o de Feira depois), "Conquista" e "São Francisco";
     - "Guarani" (1944 e 1964-1966, "Associação Desportiva Guarani") é o Guarany das outras páginas;
     - os anos sem página de jogos entram como edição sem jogos (a regra de 25/11);
     - 1946: campeão (Guarany) e vice (Ypiranga) à mão, como a página dá; 1991: vice o Vitória, pela final da RSSSF (o único jogo da página);
     - a classificação geral publicada só vale quando começa pelo campeão e pelo vice da final (2013: a "Final Standings" é a soma dos pontos, com o Juazeirense em 1º);
     - 1975-1996: o turno vai na frente das fases de dentro dele ("2º Turno - Semifinal", "1º Turno - Fase final", "3º Turno - Segunda fase");
     - fora do pacote: o Torneio Início e as preliminares.
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Vice de 1991:** a RSSSF só tem a final (Bahia 1x1 Vitória; o pacote dá o Vitória); a Wikipédia dá o Fluminense de Feira.
   - **Vice de 1999 (título dividido):** o pacote dá o Conquista, pela tabela (D-07); a Wikipédia dá o Poções.
   - **Identidade a revisar:** o Guarany SC de 1915 e o de 1942-1943 ficam juntos com a AD Guarany (1944-1966); o Internacional de Cricket (1905) fica junto com o SC Internacional (campeão de 1914). Os dois só pelo nome.
   - **Sem jogos da RSSSF:** 2022 (a página não tem placares); os jogos vêm do ogol.
   - **Autores dos gols:** 14%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dos turnos de 1975-1996 (`rsssf_ba1._turno_nos_titulos` e `importar.fase_turno`), sobretudo 1976-1977 e 1984-1988, onde ficam a maioria das tabelas divergentes;
   - os nomes separados por ano (`importar.NOME_ANO`) e os clubes "rs-ba1-...";
   - as 121 tabelas divergentes.
8. **Próximo campeonato:** Pernambucano (`bra-pe-1`), 10º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-pe-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-pe-1.md`;
relatório ano a ano: `docs/coleta/bra-pe-1.md`.

1. **O que foi feito:** Campeonato Pernambucano (1ª divisão), escopo aprovado pelo Guilherme em 27/11.
   - 112 edições, de 1915 a 2026 (a conta da FPF, da RSSSF e da Wikipédia; disputado sem interrupção). Nenhum título dividido.
   - A edição 2026/27 (novo calendário: Turno Forró em 2026, Turno Frevo em 2027) fica de fora até terminar.
   - **2 edições sem jogos** (1992 e 1993: a RSSSF nunca teve a página e o ogol não tem os jogos), só com campeão e vice. **1991** também não tem página, mas o ogol tem a final (Sport x Náutico): entra com ela.
   - 8.749 jogos, 71 clubes (46 novos no banco), 2.273 gols com autor (de 27.705), nenhum cartão e 95 artilheiros.
   - Tabelas publicadas: 241 fecham com os jogos e 132 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/pe{ano}.htm`; campeões em `pecamp.htm`; 1915-1970 do livro de Cordeiro e Cordeiro). Todas as páginas vieram do próprio site;
     - ogol ("campeonato-pernambucano"), com os calendários em `data/cache/ogol-bra-pe-1/`. Tem jogos de 1915-1919, 1976, a final de 1991 e de 1999 a 2026;
     - Wikipédia em português: o artigo "Campeonato Pernambucano de Futebol Masculino" (campeão, vice, 3º e 4º de cada ano).
   - O campeão e o vice batem com a RSSSF e a Wikipédia em todas as edições.
2. **Commit:** o deste recado (`Coleta Pernambucano (bra-pe-1): 112 edições, 8.749 jogos`).
3. **Teste de carga:** `bra-pe-1: 112 edições, 8749 jogos, 46 clubes novos -> OK`. O carregador ignora a tabela por rodada em 13 temporadas com mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-pe-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` PE, `rotulo_painel` "Pernambucano".
   - **Jogos "awd" sem placar:** 1915 tem cinco vitórias de placar desconhecido e há W.O.s nos anos 1920; vêm como "awd", gols vazios, vencedor na observação (como no Mineiro).
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Usam a ficha que já estava no cadastro (Séries C e D): América-PE (18913), Flamengo-PE (3243, Arcoverde), Porto-PE (3405), Ypiranga-PE (3540), Sete de Setembro-PE (15173), Paulistano-PE (66985), Vitória-PE (16927, até 1998) e Santo Amaro-PE (3422, o Manchete do banco). Novos com nome dado à mão: "Estudantes do Recife" (anos 1950; não é o Estudantes de Timbaúba), "Atlético Caruaru" (1979-1990) e "Comercial-PE" (Serra Talhada).
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - pelo ogol, a AA Santo Amaro, o "Recife" da RSSSF (1997-2004) e o Manchete são o mesmo clube (ficha 3422);
     - "Ferroviário" é o do Recife até 1998 e o de Serra Talhada depois; "Atlético" é o Atlético Caruaru até 1999 e o Atlético Pernambucano depois; "Vitória" é o Vitória-PE até 1998 e o Vitória das Tabocas depois;
     - 1991 entra com a final do ogol (o escopo previa só o pódio);
     - 1915: o empate América x Peres, sem placar na RSSSF, entra com o 0-0 do ogol, que fecha com a tabela publicada;
     - 1976: as datas vêm do ogol (a página traz o turno e o returno lado a lado, com as datas misturadas);
     - 1978-1997: o turno vai na frente das fases de dentro dele ("2º Turno - Segunda fase", "3º Turno - Final");
     - a prorrogação entra no placar (1979, 1980, 1982), com o placar dos 90 minutos na observação.
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Páginas da RSSSF incompletas:** 2023 para na 4ª rodada e 2025 não tem a final; o resto vem do ogol.
   - **Identidade a revisar:** o "Vitória" (16927) até 1998 e o Vitória das Tabocas depois (o ogol diz que este foi fundado em 2008, mas tem jogos dele desde 1999); o Varzeano FC (1919-1921) e o Varzeano SC (1933) ficam juntos.
   - **Autores dos gols:** 8%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dos turnos de 1978-1997 (`rsssf_pe1.ANOS_TURNOS`, `_turno_nos_titulos` e `importar.fase_turno`), onde fica a maioria das tabelas divergentes;
   - os nomes dados à mão (`importar.NOME_CODIGO` e `NOME_ANO`) e os clubes "rs-pe1-...";
   - as 132 tabelas divergentes.
8. **Próximo campeonato:** Alagoano (`bra-al-1`), 11º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-al-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-al-1.md`;
relatório ano a ano: `docs/coleta/bra-al-1.md`.

1. **O que foi feito:** Campeonato Alagoano (1ª divisão), escopo aprovado pelo Guilherme em 27/11.
   - 105 edições, de 1918 a 2026 (a conta da FAF e da Wikipédia). 1918-1926 são os campeonatos da Liga, títulos do CRB reconhecidos pela CBF em agosto de 2026 (Resolução da Diretoria nº 01/2026; nota oficial da FAF). A lista da RSSSF é de antes e começa em 1927.
   - Ficam de fora 1931, 1932 e 1934 (suspensos), 1943 (não terminou), o Torneio Centenário de 1922 (Santa Cruz de Penedo, que a FAF não reconhece) e a edição 2027 (começa em janeiro de 2027).
   - **Título dividido:** 1953, ASA e Ferroviário (lista oficial da FAF); a RSSSF dá só o ASA (final por W.O.).
   - **57 edições sem jogos**, só com campeão e vice: 1918-1926 (os jogos só no PDF escaneado da FAF), 30 anos de 1928 a 1989 sem página da RSSSF, 12 em que a página só traz a tabela final (1933, 1946, 1960-1962, 1964-1970), 1953 e 1990-1994 (só rodadas soltas; o ogol só tem jogos a partir de 1995).
   - 4.029 jogos, 52 clubes (37 novos no banco), 2.924 gols com autor (de 10.882), nenhum cartão e 97 artilheiros.
   - Tabelas publicadas: 113 fecham com os jogos e 69 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesae/al{ano}.htm`; campeões em `alcamp.htm`). Todas as páginas vieram do próprio site;
     - ogol ("campeonato-alagoano"), com os calendários em `data/cache/ogol-bra-al-1/`. Tem jogos de 1995 a 2026 (2026 a RSSSF também tem);
     - Wikipédia em português: o artigo "Campeonato Alagoano de Futebol Masculino" (campeão, placar, vice e semifinalistas de cada ano);
     - a lista de campeões da FAF (futeboldealagoas.net), para 1918-1926 e 1953.
   - O campeão e o vice batem com a Wikipédia em todas as edições. Sem vice: 1918, 1920, 1922 (desconhecido) e 1953 (título dividido).
2. **Commit:** o deste recado (`Coleta Alagoano (bra-al-1): 105 edições, 4.029 jogos`).
3. **Teste de carga:** `bra-al-1: 105 edições, 4029 jogos, 37 clubes novos -> OK`. O carregador ignora a tabela por rodada em 5 temporadas com mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-al-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` AL, `rotulo_painel` "Alagoano".
   - **`co_campeao`:** 1953, Ferroviário-AL (campeão ASA).
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Usam a ficha que já estava no cadastro: Comercial-AL (65956), Cruzeiro-AL (24523), São Domingos-AL (3459, também nos anos 1970-1980) e o "Sporting FC" (389393), que é o Sete de Setembro de 1995-2017 (o nome do banco fica). Novo com nome dado à mão: "Esporte Maceió" (1947).
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - edições em que a página da RSSSF só traz a tabela final ou umas rodadas soltas entram sem jogos, com o pódio (a tabela fica na nota, não no pacote);
     - 1988: as vitórias sem placar entram como "awd" (como no Mineiro); os seis empates sem placar ficam fora;
     - o artilheiro de 1954 (Catenga, do EC Alagoas) fica fora: de 1954 o pacote só tem a final, sem o EC Alagoas;
     - turnos com fases dentro (1977-2012): o turno vai na frente das fases ("2º Turno - Fase final", "3º Turno - Final").
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **1918-1926:** os jogos estão no documento da FAF "Campeonatos de Futebol das Ligas - 1918 a 1926" (PDF escaneado, 21 MB), que não li.
   - **Tabelas finais sem os jogos** (1933, 1946, 1960-1962, 1964-1970): podem entrar depois como classificação.
   - **Páginas da RSSSF incompletas:** 1985 (só a 2ª fase), 2014 e 2018 (o resto vem do ogol).
   - **Identidade a revisar:** Guarani (1972-1973) e Guarany (1977) ficam separados.
   - **Autores dos gols:** 27%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dos turnos (`rsssf_al1.ANOS_TURNOS`) e 1996-1997, onde ficam as tabelas divergentes que sobraram;
   - o pódio das edições sem jogos (`importar.PODIO_SEM_JOGOS`) e os clubes "rs-al1-...";
   - as 69 tabelas divergentes.
8. **Próximo campeonato:** Paraense (`bra-pa-1`), 12º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-pa-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-pa-1.md`;
relatório ano a ano: `docs/coleta/bra-pa-1.md`.

1. **O que foi feito:** Campeonato Paraense (1ª divisão), escopo aprovado pelo Guilherme em 02/12.
   - 114 edições, de 1908 a 2026 (a conta da RSSSF e da Wikipédia). Nenhum título dividido.
   - Ficam de fora 1906 (torneio não oficial, sem campeão), 1907, 1909, 1911, 1912, 1935 e 1946 (não disputados) e 2027 (começa em janeiro de 2027).
   - **37 edições sem jogos** (1910-1967, sem página da RSSSF: 404 no site), só com campeão e vice pela lista da RSSSF, que traz os dois.
   - 4.765 jogos, 66 clubes (47 novos no banco), 3.581 gols com autor (de 13.601), nenhum cartão e 84 artilheiros.
   - Tabelas publicadas: 239 fecham com os jogos e 149 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/pa{ano}.htm`; campeão e vice em `pacamp.htm`). Todas as páginas vieram do próprio site; 2025 e 2026 existem sem link na lista;
     - ogol ("campeonato-paraense"), com os calendários em `data/cache/ogol-bra-pa-1/`. Tem jogos de 2001 a 2026 (sem 2010);
     - Wikipédia em português: o artigo "Campeonato Paraense de Futebol Masculino" (campeão, vice, 3º e 4º de cada ano).
   - O campeão bate com a RSSSF e a Wikipédia em todas as edições. O vice: item 6.
2. **Commit:** o deste recado (`Coleta Paraense (bra-pa-1): 114 edições, 4.765 jogos`).
3. **Teste de carga:** `bra-pa-1: 114 edições, 4765 jogos, 47 clubes novos -> OK`. O carregador ignora a tabela por rodada em 6 temporadas com mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-pa-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` PA, `rotulo_painel` "Paraense".
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Usam a ficha que já estava no cadastro também nos anos sem jogos no ogol: Bragantino-PA (3155), São Raimundo-PA (3470), Tiradentes-PA (3491), São Francisco-PA (59724), Pedreira-PA (3389), Vênus-PA (3526) e Independente Tucuruí (3289). Novo com nome dado à mão: "Sport Club do Pará" (vice de 1908).
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - o "Grupo do Remo" (1913) é o Remo; o "Time Negra" (2009-2014) é o Carajás, como o ogol;
     - vices de 1908, 1924 e 1971 pela lista da RSSSF (a soma das fases dava outro clube); 1916 e 1933 pela Wikipédia (a lista da RSSSF não traz);
     - a página de 2025 só traz o calendário: os jogos vêm do ogol;
     - turnos com fases dentro (1974-1993, 2008, 2012): o turno vai na frente das fases ("2º Turno - Fase final", "3º Turno - Final").
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Vice de 1928:** a RSSSF dá o Remo e a Wikipédia o União Sportiva; fica o da RSSSF.
   - **Vice de 1916:** a tabela de campeões da Wikipédia dá o Brazil Sport (no pacote, "Brasil-PA") e a tabela de títulos do mesmo artigo, o Paysandu.
   - **Identidade a revisar:** "Brasil", "Brazil" e "Brasil Sport" (1914-1923) juntos como um clube só.
   - **Páginas que perderam as letras acentuadas** (2008 e outras): os nomes foram corrigidos à mão (`rsssf_pa1.GRAFIAS`); o placar dos pênaltis de Ananindeua x Águia (2008) se perdeu.
   - **Autores dos gols:** 26%.
7. **Onde a revisão deve olhar primeiro:**
   - as fases dos turnos (`rsssf_pa1.ANOS_TURNOS`) e 2005-2006 e 2015 (taças dentro das fases), onde ficam as tabelas divergentes;
   - as grafias corrigidas à mão (`rsssf_pa1.GRAFIAS`) e os clubes "rs-pa1-...";
   - as 149 tabelas divergentes.
8. **Próximo campeonato:** Mato-Grossense (`bra-mt-1`), 13º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-mt-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-mt-1.md`;
relatório ano a ano: `docs/coleta/bra-mt-1.md`.

1. **O que foi feito:** Campeonato Mato-Grossense (1ª divisão), escopo aprovado pelo Guilherme em 02/12.
   - 88 edições, de 1936 a 2026, a conta da RSSSF Brasil (que segue o livro "História do Campeonato Matogrossense
     1936-2018"). 1936-1942 entram como oficiais; a Wikipédia em português começa em 1943.
   - De 1936 a 1978 o estado ainda não estava dividido: os clubes de Campo Grande e de Dourados jogam aqui.
   - Ficam de fora 1929 (não oficial), 1939, 1940 e 1946 (não disputados pela RSSSF Brasil) e 2027.
   - **1944 entra com os jogos e sem campeão** (jogo decisivo abandonado; campeão e vice vazios).
   - **26 edições sem jogos**, só com campeão (lista da RSSSF) e vice (Wikipédia): 16 anos sem página da RSSSF (1955-1993)
     e 10 páginas com uns poucos jogos soltos.
   - 4.024 jogos, 71 clubes (47 novos no banco), 2.288 gols com autor (de 11.039), nenhum cartão e 81 linhas de artilheiro.
   - Tabelas publicadas: 183 fecham com os jogos e 78 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesfq/mt{ano}.htm`; campeão em `mtcamp.htm`). 2024 só traz o calendário e 2025 não tem página:
       os jogos vêm do ogol;
     - ogol ("campeonato-mato-grossense"), com os calendários em `data/cache/ogol-bra-mt-1/`. Tem jogos de 2003 a 2026
       (2002 com 8);
     - Wikipédia em português: o artigo "Campeonato Mato-Grossense de Futebol" (campeão, vice, 3º e 4º de 1943 em diante).
   - O campeão bate com a RSSSF em todas as edições; com a Wikipédia, fora os casos do item 5.
2. **Commit:** o deste recado (`Coleta Mato-Grossense (bra-mt-1): 88 edições, 4.024 jogos`).
3. **Teste de carga:** `bra-mt-1: 88 edições, 4024 jogos, 47 clubes novos -> OK`. O carregador ignora a tabela por rodada
   em 2004 e 2007 (mais de uma fase).
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-mt-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` MT, `rotulo_painel`
     "Mato-Grossense".
   - **Edição sem campeão:** 1944 (como o Catarinense de 1933). O painel já aceita.
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Fichas que já estavam no cadastro:
     - Operário-MS (3374), Comercial-MS (3200) e Ubiratan (20123) de 1974 a 1978;
     - os três Operários de Várzea Grande (CEOV Operário 36613, EC Operário-MT e Operário-MT 3373, hoje Várzea Grande),
       pela revisão CL-007.
   - **Clubes novos de Mato Grosso do Sul** (UF MS): SEI, Industriária, Operário de Dourados e XXI de Abril, de 1976-1978.
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - campeão de 1950 (Paulistano) e de 1960 (Atlético) pela RSSSF Brasil; a Wikipédia põe "ou". Vice de 1960: o Dom
       Bosco, o outro clube da disputa;
     - vice de 2001: o União (o Mixto não foi à 2ª partida da final; a RSSSF e a Wikipédia dizem o mesmo);
     - vice de 1945, 1949 e 1979 pela página da RSSSF; a Wikipédia dá outro clube (em 1945 e 1949, um clube que nem está
       na página);
     - campeão de 1973 pela lista da RSSSF e pela Wikipédia (CEOV); a página do ano dá o Operário de Campo Grande;
     - o Operário de Várzea Grande pela lista de participantes de cada página: CEOV até 1995 e em 2004, EC Operário de
       1996 a 2003, Operário FC Ltda de 2005 a 2013; de 2014 em diante as páginas e o ogol separam o CEOV do Operário FC;
     - o Palmeiras de Cuiabá é o Mato Grosso EC (página de 1979: "Current name is Mato Grosso Esporte Clube"; ficha 15428);
       o "Mato Grosso" de 1999 é outro clube (os dois jogam aquele ano);
     - Arsenal (2002) e Atlético Sorriso (2004) são clubes de Sorriso separados do Sorriso EC (o ogol os junta);
     - turnos (1984, 1986, 1988, 1999, 2006, 2008): o turno vai na frente das fases. As repescagens de 2004 e 2007 têm a
       fase "Repescagem".
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **Campeão de 2002:** a RSSSF dá o "Esporte Clube Operário", e a Wikipédia e o ogol, o CEOV. Ficou o EC Operário.
   - **EC Operário em 2002-2003:** a CL-007 dava 1996-2001; as páginas de 2002 e 2003 dizem "Esporte Clube Operário".
     O Operário FC Ltda é de agosto de 2002. 1995: a página já diz "EC Operário", mas ficou o CEOV, como na Série C 1995.
   - **Identidade a revisar:**
     - o Atlético Matogrossense de 1949-1953 junto com o de 1984-1987;
     - o Cáceres EC de 1977-2010 na ficha 22553 do ogol, que o ogol diz fundado em 2021.
   - **1988:** dois empates sem placar ("drew") saíram.
   - **Autores dos gols:** 21%.
7. **Onde a revisão deve olhar primeiro:**
   - o Operário de Várzea Grande ano a ano (`importar.NOME_ANO`);
   - as 78 tabelas divergentes: 2004 e 2007 (repescagem), 1994, 2006 e as dos anos 1930-1950;
   - as grafias corrigidas à mão (`rsssf_mt1.GRAFIAS`) e os clubes "rs-mt1-...".
8. **Próximo campeonato:** Amazonense (`bra-am-1`), 14º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Recado de fim de coleta — bra-am-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ficha completa: `coleta/comum/documentacao/bra-am-1.md`;
relatório ano a ano: `docs/coleta/bra-am-1.md`.

1. **O que foi feito:** Campeonato Amazonense (1ª divisão), escopo aprovado pelo Guilherme em 02/12.
   - 110 edições, de 1914 a 2026 (a conta da RSSSF Brasil e da Federação Amazonense, pela Wikipédia). Nenhum título
     dividido.
   - Ficam de fora 1924, 1925 e 1926 (não disputados; o torneio que o Rio Negro venceu em 1926 era secundário e não conta
     como título) e 2027.
   - **43 edições sem jogos** (1916-1962, fora 1958: sem página da RSSSF e sem jogos no ogol), só com campeão (lista da
     RSSSF) e vice (Wikipédia). 1930 e 1931 sem vice (nenhuma fonte traz).
   - 3.756 jogos, 47 clubes (32 novos no banco), 2.787 gols com autor (de 10.597), nenhum cartão e 86 linhas de artilheiro.
   - Tabelas publicadas: 175 fecham com os jogos e 68 divergem.
   - Fontes:
     - RSSSF Brasil (`tablesae/am{ano}.htm`; campeão em `amcamp.htm`). O site ficou fora do ar em 02/12 e voltou no mesmo
       dia: todas as páginas do pacote são do site. 2026 existe sem link na lista; 2025 não tem página;
     - ogol ("campeonato-amazonense"), com os calendários em `data/cache/ogol-bra-am-1/`. Tem jogos de 1914, 1915 e de
       1963 a 2026;
     - Wikipédia em português: o artigo "Campeonato Amazonense de Futebol" (campeão, vice, 3º e 4º de cada ano).
   - O campeão bate com a RSSSF e com a Wikipédia em todas as edições.
2. **Commit:** o deste recado (`Coleta Amazonense (bra-am-1): 110 edições, 3.756 jogos`).
3. **Teste de carga:** `bra-am-1: 110 edições, 3756 jogos, 32 clubes novos -> OK`. O carregador ignora a tabela por
   rodada em 9 temporadas com mais de uma fase.
4. **Pedidos ao banco e ao painel:**
   - **Carregar `bra-am-1`.** `competicao.json`: `tipo` estadual, `nivel` 1, `regiao` AM, `rotulo_painel` "Amazonense".
   - **Nomes:** nenhum nome que já existia mudou e nenhum se repete no cadastro comum. Usam a ficha do ogol também nos
     anos sem calendário no ogol (1915, 1958): Nacional-AM, América-AM, São Raimundo, Auto Esporte-AM e Vasco da Gama-AM.
     No pódio das edições sem jogos, as fichas do ogol de Manáos Sporting, Luzo (o Luso da Wikipédia), Olímpico e Auto
     Esporte.
   - **Ficha comum (`registro.FICHA_COMUM`):** nada novo.
5. **Decisões:**
   - **Que eu tomei:**
     - vice das edições sem jogos pela tabela ano a ano da Wikipédia; em 1921, 1928, 1929, 1937, 1940 e 1947 a tabela de
       títulos por clube do mesmo artigo dá outro vice (nota em cada edição);
     - o ogol é a base dos jogos em 1914 (a página da RSSSF só tem 2 jogos) e em 2018 (a página só tem o começo do
       campeonato, em todas as cópias); 2025 sai só do ogol;
     - 1999: a Copa Amazonas (pré-temporada), que está na mesma página, sai;
     - 2020 (pandemia): os jogos do 2º turno, cancelados em 30/09/2020, saem; o título é do "segundo campeonato" (grupos,
       semifinais, 3º lugar e final);
     - turnos com semifinal e final dentro (1984, 1990, 2000, 2005-2014, 2019, 2020, 2026): o turno vai na frente das fases;
     - o "Nacional Fast Club" da lista da RSSSF é o Fast Clube (Fast-AM); "JC" (2021-2022) é o Itacoatiara FC e o "CDC
       Manicoré" é o CDC da Amazônia, como o ogol.
   - **Que esperam o Guilherme:** nenhuma.
6. **O que não deu e pendências:**
   - **1930 e 1931 sem vice.**
   - **Jogos só do ogol:** 3 em 1976 e 1 em 1991 ficaram de fora (a página da RSSSF está completa).
   - **Identidade a revisar:** "JC" x Itacoatiara FC e "CDC Manicoré" x CDC da Amazônia (o ogol junta); o Luso de 1915 é
     a ficha "Luzo Football Club".
   - **Autores dos gols:** 26%.
7. **Onde a revisão deve olhar primeiro:**
   - os vices das edições sem jogos que a Wikipédia contradiz (1921, 1928, 1929, 1937, 1940, 1947);
   - as 68 tabelas divergentes, quase todas de 1976 a 1987;
   - as fases dos turnos (`rsssf_am1.FASE_ANO` e `ANOS_TURNOS`) e as grafias (`rsssf_am1.GRAFIAS`).
8. **Próximo campeonato:** Potiguar (`bra-rn-1`), 15º do ranking da CBF; escopo antes, só com o ok do Guilherme.

## Correções da revisão de 03/12 — coleta Brasil — 04/12/2026 ("Antes da próxima coleta" e "Errado no ar")

Para o agente 1 e o agente de revisão. Plano: `docs/revisao/plano-coleta-brasil.md`. As correções mexem no código comum dos
estaduais (as 13 cópias de `importar.py` e `pacote.py`) e no leitor comum `coleta/comum/rsssf.py`, que também lê o
Paulista, a A2, as Séries C e D e a Copa do Brasil: as 18 coletas foram reimportadas e passam no teste de carga.

1. **Corrigidos — "Antes da próxima coleta":**
   - **Regra do vice e da ordem final** (`classificacao()` dos 13 estaduais, uma versão só):
     - fase sem lugar em `ORDEM`, `TURNO_ALCANCE` ou `FORA_DO_ALCANCE` para a importação (antes ia para o alcance 50, logo
       abaixo do campeão); "Fase única" entrou na ordem, e as fases do Carioca ganharam nome (3º turno com a taça,
       "Prova Eliminatória", "Quadrangular de Descenso", "Second Place Playoff"...);
     - vice: o da final de dois clubes; `VICES_MANUAIS`; senão o 2º da tabela, conferido com a Wikipédia. Quando divergem, a
       importação para até a decisão entrar em `VICE_PELA_WIKI` ou `VICE_PELA_TABELA` (com o motivo). Das 149 divergências,
       o Futebol Nacional decidiu 107 (92 Wikipédia, 15 tabela); as outras 42 foram decididas uma a uma (páginas, achados);
     - na mesma fase alcançada, a ordem segue os pontos da última fase que o clube jogou (a fase final em triangular ou
       hexagonal, D-02); co-campeões logo abaixo do campeão.
     - Ids: BRARJ1-001, BRARJ1-002, BRARJ1-003, BRARS1-002, BRAPR1-001, BRMT1-001, BRAM1-001, BRASC1-002, BRASC1-003.
   - **Situação "vice" na classificação** (`pacote.py`): "vice" para o vice de verdade (o de `VICES_MANUAIS` incluído; fora
     dos jogos, ninguém), "campeao" para os co-campeões; o vice dado à mão chega ao `edicoes.csv` também no RJ, RS, MG, PR,
     GO e CE. Ids: BRASC1-001, BRACE1-007, BRABA1-006, BRPA1-004.
   - **Rebaixados:** só "Relegated"/"rebaixado"; "Relegation Stage/Group" não. Ids: BRACE1-002, BRAPE1-003 (o BRAGO1-002 não:
     o nome do Vila Nova na tabela de 2000 ainda não casa).
   - **Datas** (`coleta/comum/rsssf.py`): a virada de ano vale sempre que o mês volta de out-dez para jan-mar e volta atrás
     quando a página recomeça no fim do ano anterior; página que abre em out-dez sem ano e segue de abril em diante começa no
     ano anterior; ano de 2 dígitos pelo século mais perto da temporada; ano escrito longe da temporada (ou do ano seguinte
     de julho em diante, ou do anterior até junho) vira o da temporada; data que não existe fica vazia; "0000-00-00" e ano
     errado do ogol corrigidos na leitura do ogol; dia e mês de 1 algarismo (" 3. 9.1978") nos conversores. Ids: BRPA1-002,
     BRABA1-002, BRACE1-004, BRAPE1-004, BRAPR1-004, BRMT1-002.
   - **Travas no `coleta/comum/testar_carga.py`:** nome só de dígitos ou com caractere quebrado, ano "0000", data que não
     existe, data fora da temporada e jogo em dobro (mesmo confronto, data, placar e pênaltis) travam a carga; clube sem
     cidade e "dois jogos no mesmo dia com placares diferentes" são aviso. Teriam pego: BRAPE1-001, CL4-008, BRACE1-004,
     BRABA1-002, BRAPE1-004, BRARS1-006.
   - **Nomes:** "SÃO PAULO-RS" (o São Paulo de Rio Grande, ficha 3468) e "Osório de Dom Pedrito" no Gaúcho; "16927" e
     "66985" do Pernambucano (Vitória-PE e Paulistano-PE). Ids: BRARS1-001, BRAPE1-001, parte do CL4-009. Ficam para
     depois: CL4-022 (cidade do cabeçalho) e CL4-012/CL4-007.
   - **Jogos em dobro:** o leitor comum e o fim de cada edição tiram o mesmo jogo lido duas vezes (mesma data, placar e
     pênaltis). Ids: BRPA1-003, BRAL1-002, BRMT1-003, BRAPE1-005, BRARS1-008, BRARJ1-007, BRAMG1-001, BRAPR1-003.
   - **W.O.** (D-59: A): "0-WO" sem gols, "awd", vencedor na observação (antes 3-0); também no Carioca e nas Séries C e D.
     Ids: BRAL1-006, BRMT1-008, BRPA1-009.
   - **Jogos cancelados:** linha com "(cancelled)"/"(anulado ...)" sai (o "replay" fica). Ids: BRAL1-003, BRPA1-006,
     BRMT1-009.
2. **Corrigidos — "Errado no ar":** BRARJ1-001 a 003, BRARS1-001, BRARS1-002, BRARS1-003 (1986 e 1987 só com a 1ª divisão),
   BRAPR1-001, BRAPR1-003, BRAPR1-008 (2014: a final do Interior à parte), BRASC1-001 a 004 (1976: vice Juventus de Rio do
   Sul; a nova final ainda não entrou), BRAGO1-001 (vice Mineiros; os play-offs ainda não), BRABA1-001 (vice; os jogos de
   1991 ainda não), BRAL1-001 (D-58: A; 1984 só com o 1º turno), BRAL1-002, BRAL1-003, BRPA1-001 (1971 sem jogos), BRPA1-003,
   BRPA1-004, BRMT1-001, BRMT1-003, BRAM1-001, BRAPE1-001, RC4-001 (Copa do Brasil 2001: as voltas em 21/03). A2-009: a
   coleta já não marca os quatro acessos; falta o lado do site (RC4-014, agente 1).
3. **Números e conferência:**
   - Jogos (antes -> depois): Carioca 14.144 -> 14.125; Gaúcho 13.393 -> 12.636 (sem a 2ª divisão de 1986 e 1987);
     Paranaense 14.315 -> 14.229; Mineiro 11.521 -> 11.518; Catarinense 8.721 -> 8.719; Goiano 8.682 -> 8.678; Baiano
     7.359 -> 7.354; Pernambucano 8.749 -> 8.727; Cearense 8.501 -> 8.499; Alagoano 4.029 -> 3.930 (1984); Paraense
     4.765 -> 4.664 (1971 e os repetidos); Mato-Grossense 4.024 -> 4.022; Amazonense 3.756 -> 3.755. Paulista, A2, C, D e
     Copa: sem mudança no número de jogos.
   - testar_carga OK nas 18, sem trava; "1 clube novo" no Gaúcho (Osório de Dom Pedrito).
   - Varreduras (`revisao/tela/varredura.py` e `datas_repetidas.py`, num banco de teste com as 18 coletas novas, só as
     minhas competições): 2.602 -> 2.117 achados; "jogo repetido" 164 -> 57; "clube 2 jogos no mesmo dia" 1.478 -> 1.128;
     "fase em inglês" 5 -> 0; "campeão não é 1º" 1 -> 0; datas repetidas 236 -> 212. "Grupo Grupo" (454) e "na
     classificação sem jogar" (262) ficam para os blocos de cada competição.
4. **Pedidos ao agente 1:** recarregar as 18 coletas: `bra-rj-1`, `bra-rs-1`, `bra-pr-1`, `bra-mg-1`, `bra-sc-1`, `bra-go-1`,
   `bra-ba-1`, `bra-pe-1`, `bra-ce-1`, `bra-al-1`, `bra-pa-1`, `bra-mt-1`, `bra-am-1`, `bra-serie-c`, `bra-serie-d`,
   `bra-sp-1`, `bra-sp-2` e `bra-copa-do-brasil`. Nenhum nome que já existia mudou de clube; entra o clube "Osório de Dom
   Pedrito" (antes "Osório(???) - D. Pedrito").
5. **Próximo:** o resto do plano, de cima para baixo (Carioca, Gaúcho, Paranaense...); as decisões D-60 e D-63 no fim. O
   Potiguar (`bra-rn-1`) depois.

## Correções da revisão de 03/12 — coleta Brasil, estaduais (Carioca ao Mineiro) — 04 a 08/12/2026

Para o agente 1 e o agente de revisão. Plano: `docs/revisao/plano-coleta-brasil.md`, de cima para baixo, do Carioca ao
Mineiro. Decisões de 04/12 aplicadas: D-27 (Gaúcho 1918), D-56 (vices com nota) e D-58/D-59 (já no bloco anterior);
e as respostas do Guilherme de 04/12: Goiano 2000 com vice Anapolina e o Vila Nova no fim, rebaixado; nomes de exibição
com a cidade por extenso.

1. **Código comum novo ou mudado** (`coleta/comum`):
   - `placares_corrigidos.py` + `data/coleta/<slug>/placares_corrigidos.csv` (placar por jogo, com a fonte; para a
     importação se a linha não acha o jogo): PR 1966, GO 2007, PE 1976 e 2024, CE 2011 e 2022 (gols com
     autor só ficam se já batem com o placar certo; coluna opcional `gols_trocam_de_lado`, ver o Cearense);
   - `fases_corrigidas.py` + `data/coleta/bra-rj-1/fases_corrigidas.csv` (Carioca 2017-2020 pelo FN);
   - `datas_corrigidas.py`: jogo sem data casa pelo placar; linha repetida para a importação; o mesmo confronto
     duas vezes no mesmo dia casa pelo placar; a linha com placar só vale para o jogo de mesmo placar. Arquivos novos ou maiores:
     RJ (42 linhas), RS (2.306), PR (2.146), MG (211, novo), CE, BA, AL;
   - `registro.py`: `FICHA_COMUM` com a cidade dos clubes só da RSSSF que a revisão pediu (RS, PR, GO, PA), e a cidade do
     cadastro comum vale já na 1ª rodada em todas as coletas (`clubes_*.py`).
2. **Corrigidos, por competição:**
   - **Carioca:** BRARJ1-003, 004, 005, 006, 007, 008, 010, 011, 013, 014, 015, 016, 017, 019; CL4-010, CL4-011, CL4-027,
     PN4-012; a cidade do Carioca FC.
   - **Gaúcho:** BRARS1-012 (D-27: 1918 edição não oficial, coluna `oficial` = "não", sem título), BRARS1-005 e 007
     (datas pelo FN; jogos sem data de 2.773 para 614), BRARS1-008, BRARS1-010 ("BRASfL/FAR" = Brasil de Farroupilha;
     "14 de Julho/L" = 14 de Julho; "Rio-Grandense" de 1975 = FC Riograndense; Lajeado, Gen. Osório e General Osório
     ficam separados, com cidade), CL4-018 (o Botafogo-RS é só o de São Gabriel, 1936), BRARS1-004 (1984: a "Copa ACEG"
     dos 12 do interior é fase própria e conta para o campeonato: deu ao Novo Hamburgo ponto de bônus no hexagonal; os
     turnos dos 14 e a fase final como o FN), BRARS1-013 (Ghizzoni 1948, Jefferson 2010; Balalo fica, RSSSF e Wikipédia).
   - **Paranaense:** BRAPR1-004 e 005 (datas pelo FN: 249 com ano a mais ou dia e mês trocados, 1.895 sem data),
     BRAPR1-007 (1966: os placares da página não fecham a tabela da própria página; os 32 do FN fecham), BRAPR1-009
     (CAMA = Monte Alegre, de Telêmaco Borba; América-Paraná e Água Verde FBC ficam separados: fusões de 1917 e 1920,
     como a coleta já documentava), CL4-013 (um Campo Mourão), CL4-019 (Bela Vista de 1964 = "Bela Vista (Bela Vista do
     Paraíso)", clube novo; o de 1916 é o de Curitiba), BRAPR1-002 (nota do vice de 1924 e 1926), BRAPR1-010 (2015
     Raphael Lucas 12, 2021 Rodrigo Bassani 7, 2024 Robson 11).
   - **Catarinense:** BRASC1-004 (1976: 2ª fase com os 24 jogos, o 1-1 de 08/08 dado ao Juventus, a final cancelada fora e
     a nova final Juventus x Joinville), BRASC1-006 (ida e volta lado a lado em 1948, 1949, 1957, 1958 e 1966; datas do
     FN conferidas), BRASC1-007 (1982: Copa Governador = 1º turno, turno = 2º, segundo turno = 3º, como 1981 e 1983-1986;
     1991: as etapas com nome próprio), BRASC1-009 (nota: 1973 a Wikipédia confirma a RSSSF; 2001 sem 3ª fonte).
   - **Goiano:** BRAGO1-001 (1990: as séries de mata-mata e o grupo de rebaixamento; 158 jogos, como o FN), BRAGO1-002
     (Aparecida rebaixada em 2000), BRAGO1-003 e 004 (D-56 b e c: notas de 1958 e 1985), BRAGO1-005 (um São Luís, de São
     Luís de Montes Belos), BRAGO1-008 (2007 Goiânia 0-2 Rioverdense), BRAGO1-009 (notas: a Wikipédia confirma a RSSSF),
     CL4-021 (o Independente de 1948 é a ABG; o de 1974, da cidade de Goiás), cidades de Botafogo/BA (Buriti Alegre) e
     Botafogo de Goiânia; 2000: vice Anapolina (resposta do Guilherme) e o Vila Nova no fim da classificação, rebaixado,
     com nota da anulação (`NO_FIM`, novo nos 13 estaduais).
   - **Paraense:** BRPA1-005 (fases de 2004 a 2015: fase preliminar, dois turnos com semifinal e final, e a final),
     BRPA1-007 (D-56 d: vice de 1988 Paysandu), CL4-020 (o Internacional de 1977 é o de Alenquer, clube novo
     "Internacional (Alenquer)"; o de 1913, de Belém).
   - **Pernambucano:** BRAPE1-002 = CL4-007 (o 18915 usa o nome do banco, "Ferroviário do Recife"), BRAPE1-005 (2007: a
     rodada 6 repetida na página sai), BRAPE1-006 (1976 Central 0-1 Náutico; 2024 Sport 0-0 Santa Cruz).
   - **Cearense:** BRACE1-001 (D-56 a: vice Ceará em 1979, com a nota da pt; o W.O. de 19/09 entra como jogo "awd"),
     BRACE1-005 (2 placares: 2011 Guarany 3-1 Crato; 2022 Pacajus 0-5 Fortaleza, e os cinco autores da página, todos
     do Fortaleza, passam para o Fortaleza; o de 2021 fica, ver item 3), BRACE1-006 (3 datas pelo FN), BRACE1-009 (1982 "Grupo A"/"Grupo B").
   - **Baiano:** BRABA1-002 (1976: 66 datas pelo FN e 33 com o ano trocado para 1976), BRABA1-003 (6 datas pelo FN),
     BRABA1-005 (notas: a Wikipédia confirma a RSSSF).
   - **Alagoano:** BRAL1-004 (2022: pênaltis da semifinal, disputa do 3º lugar e a seletiva da Copa do Brasil como
     "Torneio extra"), BRAL1-005 (8 datas de 2015 pelo FN), BRAL1-007 (D-56 e: "vice em dúvida" em 1957 e 1944),
     BRAL1-008 (notas do FN em 6 artilheiros). BRAL1-009 não é erro: a página diz que o 3-1 de 28/03/1948 foi anulado.
   - **Mato-Grossense:** BRMT1-003 (jogos em dobro: 2011, a final do resumo com o mando das súmulas e as súmulas fora;
     2006, final em 24/05 e 28/05, não em março; 2004, o mando dos dois jogos da terceira fase como o ogol e o Bola n@
     Área; um jogo a menos em cada ano), BRMT1-007 (Tadeu Macrini 1974 e 1978 = Operário-MS, "CPE" = Campo Grande; nota
     do FN, 14), BRMT1-009 (o jogo anulado de 1976 já estava fora; agora com a observação da edição).
   - **Amazonense:** BRAM1-002 (2001: o jogo abandonado de 03/05 sai, fica o refeito de 09/05, com observação),
     BRAM1-003 (D-56: "vice em dúvida" em 1919 e 1960), BRAM1-004 (notas do FN em 1915 e 2013). BRAM1-005: a página de
     1979 confirma os seus três placares; o FN diverge; espera a 3ª fonte (D-13).
   - **Mineiro:** BRAMG1-001 (os 25 jogos repetidos no mesmo dia: 28 datas do FN e 11 da própria página, onde o ogol dava
     outra), BRAMG1-002 (169 datas de 1973-1985: em 168 a página da RSSSF e o FN concordam e só o ogol diverge; o
     importador ficava com a do ogol quando a diferença passava de 3 dias; 39 casos com três datas diferentes ficam),
     BRAMG1-005 (1942, 1956 e 1974 pela página do ano, que bate com o FN; 1922, 1926 e 1993 com a nota do FN),
     BRAMG1-006 (1931: os dois "n/p" de 11/10 de América e Sete de Setembro saem), BRAMG1-008 (desempate de 1958 em
     abril de 1959).
3. **Não feitos (esperam o Guilherme ou outra fonte):** BRARJ1-009 (3ª fonte, D-13); BRARJ1-012, BRARS1-009, BRAPR1-006,
   BRPA1-008, BRABA1-004, BRASC1-010, BRAGO1-010, BRACE1-008, BRAPE1-007 (jogos do FN, D-60); BRASC1-005 (D-BRB-05);
   BRABA1-007 (D-BRB-04); BRACE1-005 2021 (Icasa 2-3 Caucaia: os 5 autores da página fecham o 2-3; FN e ogol dão 3-2;
   3ª fonte, D-13); BRAM1-005 (D-13); BRAMG1-003 (D-13) e BRAMG1-007 (D-07); BRMT1-006 e 008 (D-BRC-02 e 03).
   Nos casos de D-13 o pacote fica como está, como a decisão de 22/11 manda (C, o jornal da época; até lá, A).
   Feitas com a resposta do Guilherme: trocas de nome de exibição (BRARJ1-018, BRARS1-011, BRAGO1-006, BRAPE1-008,
   CL4-038), ver item 5.
4. **Números e conferência (08/12):** as 18 coletas reimportadas e com o teste de carga OK. Carioca 129 edições e
   14.054 jogos; Gaúcho 107 e 12.626; Paranaense 113 e 14.228; Catarinense 102 e 8.728; Goiano 83 e 8.690; Paraense
   114 e 4.664; Pernambucano 112 e 8.726; Cearense 112 e 8.500; Baiano 122 e 7.354; Alagoano 105 e 3.929;
   Mato-Grossense 88 e 4.019 (3 jogos em dobro a menos); Amazonense 110 e 3.755 (o jogo abandonado de 2001 a menos);
   Mineiro 113 e 11.516; Série C 39 e 8.705; Série D 18 e 6.032; Copa do Brasil 37 e 4.010; Paulista 135 e 21.849; A2
   80 e 9.214. Varreduras: `revisao/tela/varredura.py` e `datas_repetidas.py` rodadas sobre o banco (ainda sem esta
   rodada); a mesma conta de datas repetidas sobre os pacotes: Mineiro de 323 jogos no mesmo dia para 84 (sobram
   1974-1981, os 39 jogos com três datas diferentes, e casos isolados), Mato-Grossense 2006 e 2011 zerados e 2004 de 6
   para 4.
5. **Pedidos ao agente 1:** recarregar as 18 coletas. Clubes novos: "Bela Vista (Bela Vista do Paraíso)" e
   "Internacional (Alenquer)". Somem (juntados a outro): "BRASfL/FAR", "14 de Julho/L", "Rio-Grandense", "CAMA",
   "SPORT CAMPO MOURÃO", "São Luís/SLMB" e "Ferroviário Recife" (vai para o "Ferroviário do Recife" do banco).
   Nomes de exibição trocados (mesmo código, só o nome): "15 de Novembro (Dom Pedrito)", "Armour", "Brasil (Júlio de
   Castilhos)", "Cruzeiro do Sul (Jaguarão)", "General Osório (Rio Grande)", "General Osório (Jaguarão)", "Grêmio 7º RI
   (Santa Maria)", "Juventude (Guaporé)", "Rio Branco (Santa Vitória do Palmar)", "Tabajara (Erechim)", "Italo-Brasileiro"
   (RS); "Botafogo de Buriti Alegre", "São Luís de Goiânia" (GO); "1º de Maio de Petrolina" (PE, código 3412);
   "Petropolitano" (RJ). A recarga precisa trocar o nome no banco (o código não muda). O cadastro comum
   (`clubes_ogol.json`) já tem os 15 nomes novos e o 18915 como "Ferroviário do Recife"; saíram dele as 7 entradas
   juntadas a outro clube e o "Barra-RJ" (o de 1995 é o Barra FC de Teresópolis, código 68504, CL4-011). Goiano 2000:
   a linha do Vila Nova mostra a campanha em campo (69 pontos), e a nota explica que a FGF a zerou. O
   edicoes.csv do Gaúcho ganhou a coluna `oficial` (1918 = "não"), como o do Paranaense.
6. **Próximo:** CL4-022 (cidade dos clubes sem cidade, pelo cabeçalho das páginas), Paulista, A2 e Série C; D-60 e
   D-63 no fim; depois o Potiguar.

## CL4-022 — cidade dos clubes sem cidade nos estaduais — 08/12/2026

Para o agente 1 e o agente de revisão. Plano `docs/revisao/plano-coleta-brasil.md`, item 6 e "Estaduais (todos)".

1. **Cidade pelo cabeçalho das páginas:** `data/coleta/comum/cidades_rsssf.csv` (262 clubes: código, clube, coleta, cidade,
   anos, fonte), lido pelo `coleta/comum/registro.py` junto com o `FICHA_COMUM`. Clubes sem cidade nos pacotes: de 434
   para 159 (os que sobram são de páginas antigas sem lista de participantes). Ficaram de fora de propósito: "Maceió?"
   (Nordeste, Santa Cruz-AL, Vasco da Gama-AL), Iguatu 1996 (a página dá "Iguaçu") e Nacional de Curitiba (a página dá
   "Equipe da Polícia Militar").
2. **Furo corrigido:** a cidade do `FICHA_COMUM` não chegava ao `clubes.csv` dos clubes novos (só dos que já estavam no
   cadastro): os 18 `clubes_*.py` agora a usam. Ex.: "15 de Novembro (Dom Pedrito)", "Botafogo de Buriti Alegre".
3. **Clubes de cidades diferentes que o nome curto juntava (separados):**
   - Catarinense: Juventus (o "Juventus-SC" some) = Juventus Jaraguá (4237) em 1979-1980 e 1991-1995, Juventus de Rio
     do Sul em 1957, 1970-1972, 1975 e 1985, e o clube novo "Juventus (Porto União)" em 1949; Atlético-SC (São
     Francisco do Sul) perde 1931 e 1935 para o "Atlético Catarinense de Florianópolis" e 1995-1999 para o Atlético Alto
     Vale (3122); Operário-SC (Mafra) perde 1954 e 1967 para o Atlético Operário e ganha os clubes novos "Operário
     (Joinville)" (1956, campeão) e "Operário (Criciúma)" (1969); União-SC (Ibirama) e o clube novo "União (Timbó)"
     (1966). 1976: a quebra de linha "Juventus \n(RSU)" tirava 9 jogos; voltaram (8.737 jogos).
   - Paranaense: o Guarany de 1938 é o clube novo "Guarany (Rebouças)"; o Guarani-PR fica com Ponta Grossa.
4. **Não feitos:** Guarani-PR 1961, 1963 e 1964 (dois ou três Guaranis no mesmo ano; o `NOME_ANO` separa por ano, não por
   jogo); Independente-PR (Mandaguari em 1961, Mandaguaçu em 1962: espera 3ª fonte); Atlético-SC 1969 (Joaçaba ou Rio do
   Sul); Catarinense 1976 com 13 a 22 jogos por clube no "1º Turno" (a rever).
5. **Pedidos ao agente 1:** recarregar o Paranaense, o Catarinense e as outras coletas Brasil (cidades). Clubes novos:
   "Guarany (Rebouças)", "Juventus (Porto União)", "Operário (Joinville)", "Operário (Criciúma)", "União (Timbó)". Some:
   "Juventus-SC" (os jogos vão para "Juventus Jaraguá", "Juventus de Rio do Sul" e "Juventus (Porto União)").
6. **Conferência:** as 18 coletas reimportadas e com o teste de carga OK; Catarinense 102 edições e 8.737 jogos.
7. **Próximo:** Paulista, A2 e Série C do plano; D-60 e D-63 no fim; o Potiguar depois.

## Paulista (`bra-sp-1`) — revisão de 03/12 — 09/12/2026

Para o agente 1 e o agente de revisão. Plano `docs/revisao/plano-coleta-brasil.md`, seção "Paulista".

1. **RC4-014:** clube da A2 que na edição só jogou a repescagem ou o torneio do rebaixamento contra a A1 sai da
   classificação final e do `num_clubes` (os jogos ficam): 1951 XV de Jaú, 1978 Velo Clube, 1979 Santo André, 1980
   Catanduvense, 2002 Francana, 2003 Atlético Sorocaba (`pacote.da_a2`; vale também para o conjunto de clubes da 1ª
   divisão usado nos rebaixados). Com isso o A2-009 sai do site na recarga (o pacote da A2 já não tem os quatro acessos).
2. **RC4-009:** repescagem, torneio do rebaixamento e desempate (nível 0 no `ORDEM`, que segue valendo para o pódio)
   entram em `fases.csv` na ordem da data (1924, 1990, 1998, 2002...).
3. **SP-003:** 3º lugar dividido na tabela publicada da RSSSF: vale a ordem em que a página lista (`EMPATE_PELA_TABELA`):
   1927 LAF Paulista, 1928 LAF Jabaquara, 1930 Palmeiras (= Wikipédia pt). Ficam: 1917 (a RSSSF dá o Corinthians, como o
   pacote), 1954 (Santos 34 x São Paulo 33; só a pt dá o São Paulo) e 1959 (sem tabela publicada).
4. **SP-018:** 1929 LAF: três "X 0 x WO Y" da página que o leitor lia como placar viram W.O. para X (FN: Y entregou os
   pontos): AA das Palmeiras x Ponte Preta, Independência x Paulista, AA São Bento x Portuguesa Santista; AA das Palmeiras
   1-3 Paulistano (FN; a tabela da página só fecha assim). 9 de 12 clubes fecham com a tabela; ficam o Paulista 1-0 SC
   Internacional de 14/07 (na página, fora da tabela dela) e 2 pontos a mais do Independência na tabela.
5. **SP-017:** 1984 e 2008 já estavam certos; 1971 fica pelo saldo (`CRITERIO_SALDO`): Corinthians 3º, Portuguesa 4º
   (+12), Santos 5º (+6); a ordem da pt (Santos 4º) só sai com "menos derrotas", sem o regulamento.
6. **SP-021:** 7 datas pelo FN onde o clube tinha 2 jogos no mesmo dia e o FN dá o outro dia com o mesmo placar (1930
   Juventus x Germânia e Portuguesa x Guarani, 1945 Ypiranga x Juventus, 1956 XV de Jaú x Noroeste, 1963 Botafogo x
   Ferroviária, 1974 São Paulo x São Bento, 1979 Ponte Preta x Guarani = semifinal em 27/01/1980); de 44 para 36 casos;
   nos 36 o FN tem o mesmo dia (sem 2ª fonte).
7. **SP-024:** artilheiros de 1927 APEA (Araken, 36), 1928 LAF (Friedenreich, 29) e 1936 LPF (Teleco, 28) pelo FN (a
   sptops.htm só traz a outra liga desses anos; a pt junta as ligas). Aberto: 1929 LAF (sptops: Friedenreich 29; FN: 29
   em 1928 e 16 em 1929, Friedenreich e Nabor).
8. **Conferência:** Paulista 135 edições, 21.849 jogos; A2 rodada de novo, sem mudança; teste de carga OK. **Pedido ao
   agente 1:** recarregar o Paulista. **Próximo:** A2 (A2-018, A2-024, RC4-013) e Série C.

## Paulista A2 (`bra-sp-2`) e Série C (`bra-serie-c`) — revisão de 03/12 — 09/12/2026

Para o agente 1 e o agente de revisão. Plano `docs/revisao/plano-coleta-brasil.md`, seções "Paulista A2" e "Série C".

1. **A2-018:** 2004 com a 2ª fase (a página não dá o nome das fases: `rsssf_sp2.CORRECOES` põe "First Phase" antes do
   Grupo 1 e "Second Phase" antes do Grupo 3): 1ª fase Grupos 1 e 2 (56 jogos cada), 2ª fase Grupos 3 e 4 (12 cada), fase
   final; 3º Taquaritinga, 4º Flamengo-SP.
2. **A2-024:** empate de posição e pontos na tabela da página: vale a ordem em que a página lista, não a alfabética (como
   no Paulista): 1954 Botafogo 4º e Araçatuba 5º, 1966 Ponte Preta 4º e Paulista 5º. Muda a ordem de clubes empatados
   em umas 25 edições antigas (1947-1993). 1987, 2004, 2006, 2007 e 2009 já batem com a pt. Ficam: 1993 (a página dá o
   3º dividido entre vários), 2010 e 2012 (o pacote ordena os semifinalistas eliminados pelos pontos; a pt põe primeiro o
   de menos pontos, sem critério dito).
3. **RC4-013:** `coleta/comum/observacao.py` (TRADUCOES): "interrupted at N minutes" e "victory awarded to X, originally
   N-N, Y used an ineligible player" (com o "orginally" e o "Round 3" colado da página): as 3 notas da A2 em português
   (e as duas outras de 1985 do mesmo formato).
4. **A2-009:** o pacote já não tem os quatro acessos; sai do site com a recarga do Paulista (RC4-014).
5. **RC4-012:** Série C 1987 Branco: o Operário de Várzea Grande é o CEOV Operário (36613; `MANUAL_BOLA`), não o
   "Operário-MT" de 2002.
6. **RC4-011:** Mixto 0x0 Sobradinho (25/10/1987), fora de ordem no Bola: fica a data, com observação no jogo
   (`OBS_BOLA`), até uma 2ª fonte.
7. **Ficam:** QC-012 (16 placares, só com 4ª fonte), SC-016 (D-13: o jornal), CL-028 (o banco sai na recarga).
8. **Conferência:** as 18 coletas reimportadas e com o teste de carga OK (o `observacao.py` é comum; só a A2 e a Série C
   mudaram). **Pedido ao agente 1:** recarregar a A2 e a Série C. **Próximo:** Copa do Brasil e todas as coletas
   (RC4-001, CB-005, QC-007); D-60 e D-63 no fim; o Potiguar depois.

## Copa do Brasil 2026 e o resto do plano (Copa e todas as coletas) — 09/12/2026

Para o agente 1 e o agente de revisão.

1. **Copa do Brasil 2026 incluída** (pedido do Guilherme: terminou em 06/12/2026): `edicoes.ANOS` até 2026,
   `baixar_ogol.EDICOES[2026] = 212381`. A página da RSSSF (`cbr2026.htm`, atualizada em 14/07) vai até a 5ª fase (126
   jogos); oitavas, quartas, semifinais e final vêm do ogol: 155 jogos, 126 clubes. Final em jogo único: Grêmio 1-2
   Palmeiras (06/12); campeão Palmeiras, vice Grêmio (a Wikipédia pt confirma; a lista da RSSSF ainda não tem 2026).
   Artilheiro: Renê (Vitória), 6 (infobox da pt). 16 tabelas conferidas, 0 divergentes. Clubes novos no pacote da Copa
   (só 2026): Barra-SC, FC Pantanal, Guaporé (RO), Laguna (RN), Monte Roraima, Porto Vitória, Primavera-SP (Indaiatuba),
   Santa Catarina (Rio do Sul), Serra Branca-PB, Velo Clube, e os que o banco já tem (Betim Futebol, Maguary-PE,
   Penedense, Porto-BA, Primavera AC, Sampaio Corrêa-RJ, Tirol). Quando a RSSSF completar a página: baixar de novo e
   reimportar.
2. **`baixar_ogol_clubes.py` da Copa** passou a manter as fichas dadas à mão (com "observacao"): ao rodar, ele tinha
   apagado a do "EC Operário-MT" (1998), que voltou.
3. **RC4-001:** já feito no bloco "Errado no ar" (3bf3d866); a volta da 1ª fase de 2001 está em 21/03.
4. **QC-007:** `observacao.limpar_gols_texto` (C, D e Copa): data no lugar dos autores ("[Sep 19]", "[Feb 04 and
   11]"), rodapé numerado ("[3] Played in ..."), coluna de nota colada depois de muitos espaços, colchete com frase em
   inglês, "(own goal)" -> "(contra)", título "GRUPO B4" colado. Série D: 28 gols com autor a mais (10 jogos de 2011,
   2013, 2015 e 2023, cujo texto agora é lido).
5. **Achado novo (Série C 1999):** os dois jogos da 2ª fase de 07/11 que a página diz anulados ("annulled after the
   ruling of ineligible players") estavam no pacote: Anapolina 2-0 São Raimundo e Brasil 0-1 Serra saem (`JOGOS_FORA`);
   os confrontos que valeram (21 a 27/11) ficam. Série C: 8.703 jogos.
6. **Fica:** CB-005 (1990 e 1991, D-13: o jornal).
7. **Conferência:** Copa 38 edições, 4.165 jogos; Séries C e D reimportadas; teste de carga OK. **Pedido ao agente 1:**
   recarregar a Copa (2026 nova), a Série C e a Série D.
8. **Próximo:** D-60 e D-63 (fim do plano); depois o Potiguar.

## D-60 e D-63 — fim do plano da revisão de 03/12 (coleta Brasil) — 09/12/2026

Para o agente 1 e o agente de revisão. O Guilherme aceitou as recomendações das duas (09/12).

1. **D-60 (completar os estaduais pelo Futebol Nacional):** leitor comum novo, `coleta/comum/futebol_nacional.py`. Ele
   copia a edição de `revisao/BRB/fn_jogos.json` para `data/coleta/<slug>/futebolnacional/` e a lê no formato da RSSSF.
   O importador usa as temporadas de `edicoes.FUTEBOL_NACIONAL`, no lugar da página da RSSSF. Critério: a RSSSF tem
   menos de 90% dos jogos do Futebol Nacional; onde tem quase todos, fica a RSSSF, que traz as tabelas.
   - **PE:** 1990-1993. Eram 39 jogos (37 de 1990 e a final de 1991), hoje são 424. Pernambucano com 9.111 jogos.
   - **BA:** 1922-1935, 1961-1963, 1969, 1970 e 1991. Baiano com 8.512 jogos.
   - **SC:** 1964-1970, 1974, 1976, 1979-1981, 1983, 1984, 1989, 1990 e 1993. Catarinense com 10.322 jogos.
   - **GO:** 1945 e 1995. Goiano com 8.745 jogos.
   - **CE:** 1974 e 1995. Cearense com 8.598 jogos.
   - **Gols com autor a mais:** SC +755, BA +265, CE +59.
2. **Pódios:** os campeões não mudaram. Mudaram só dois vices, os dois na Bahia:
   - **1922:** Bahiano de Tênis, pela tabela e pelo Futebol Nacional.
   - **1923:** Yankee, que perdeu a final para o Botafogo (4-1). Nos dois anos a Wikipédia dá a AA da Bahia, e a nota
     da edição diz isso.
   - **Ficam sem jogos:** BA 1938 (o Futebol Nacional tem os jogos de um só dos dois campeonatos do cisma; o título
     dividido da D-07 fica como está), BA 1971 e 1974 (sem jogos lá) e BA 1982 (6 jogos soltos).
3. **O que o leitor resolve sozinho:**
   - **Grupo:** sai dos clubes que jogam entre si, porque a página erra o rótulo.
   - **"__/__/____":** é rodada sem data; o jogo fica na fase de cima.
   - **"[Cancelado]":** o jogo sai e vai para o relatório (BA 1924, 1925, 1928, 1931; SC 1976).
   - **"0-WO":** W.O. do visitante.
   - **"X ganhou os pontos":** vitória sem gols, com o placar de campo na observação (PE 1990, Sport 2-1 Santa Cruz).
   - **Data que não existe:** fica sem data (SC 1993, "29/02").
   - **Fases do Catarinense** que a leitura geral não acerta: `edicoes.FASES_FN`.
   - **Ogol nesses anos:** só dá a identidade dos clubes. O calendário parcial dele casou a final do Pernambucano de
     1991 com outro jogo e mudou a data.
   - **`datas_corrigidas.csv` nesses anos:** não vale, porque as correções vieram do próprio Futebol Nacional.
4. **Grafias do Futebol Nacional casadas em `NOME_CODIGO`/`NOME_ANO`:**
   - **BA:** "Victoria" = Vitória, "CF Ypiranga" = Ypiranga, "Associação" = AA da Bahia, "Fluminense(S)" = Fluminense
     de Salvador, "AE Catuense" = Catuense, "Conquista EC" = Conquista 1967, "Cruzeiro(I)" = Vitória de Ilhéus (que
     mudou de nome, pela observação do Futebol Nacional).
   - **PE:** "AD Vitória" = Vitória-PE (16927).
   - **SC:** "Juventus(RS)" = Rio do Sul, "Juventus(PU)" = Porto União, "Juventus" = Jaraguá (a separação da CL4-022
     continua), "Peri Ferroviário", "Atlético Mineiro" (Barro Branco), "ECR Palmitos", "AD Joaçaba". A sigla da
     cidade separa clubes de mesmo nome, com a cidade pelo cabeçalho de participantes da RSSSF ou pela sigla:
     Guarani (Blumenau), Guarani (Lages) (o "Guarany(L)"), Guarany (Xaxim), Botafogo (Canoinhas), Tamandaré (Porto
     União), Guarani (São Miguel do Oeste). O "Atlético(C)" (1964-1966) fica à parte, sem cidade.
   - **GO:** "Goiaz" = Goiás.
   - **Clubes novos:**
     - BA: Auto Bahia, Democrata, Royal, São Cristóvão Auto, Antárctica-BA, Feira EC, Ilhéus FR, Monte Líbano.
     - SC: os das zonas de 1964 (14 de Julho, Alvorada, Estrella, Grêmio Caçadorense, Minerasil, Olinkraft, Torino,
       USATI, Videirense) e Mafra (1980).
     - GO: Itapuranga, Uruaçu.
5. **D-63:**
   - **a) Baiano:** Internacional de Cricket = SC Internacional e Guarany SC = AD Guarany ficam juntos (como estava).
   - **b) Catarinense:** Juventus de Rio do Sul e Atlético Alto Vale separados (já feito na CL4-022; os vices de 1973 e
     1976 são do Juventus de Rio do Sul).
   - **c) Mato-Grossense:** 1994, 1995 e 1997 como estão (CEOV, CEOV, EC Operário), com nota nas três edições.
6. **Fica (a conferir):**
   - **Datas do Futebol Nacional com clube jogando duas vezes no mesmo dia:** PE 1991 e 1993 (Náutico); SC 1964
     (Guarani), 1965 (Guarany) e 1981 (Chapecoense). Os W.O. dos clubes que desistiram (BA 1923, 1924, 1926) ficam no
     dia da desistência.
   - **Ilhéus FR (1970):** separado do Ilhéus de 1972-1973 até haver prova. O "Atlético(C)" de SC: Caçador ou
     Concórdia?
   - **Guarani-SC (Palhoça):** ainda junta o "Guarani" da RSSSF de 1962 a 2016. Nos anos do Futebol Nacional ele é
     três clubes diferentes (Blumenau, Lages, São Miguel do Oeste); os anos da RSSSF precisam da mesma separação.
   - **SC 1925, 1926 e 1934:** sem jogos no pacote; o Futebol Nacional tem 14, 19 e 20 jogos, fora da lista da D-60.
     Precisam do ok do Guilherme.
7. **Conferência:** os 5 estaduais e o Mato-Grossense reimportados. Teste de carga OK; as varreduras não acham nada
   além do item 6. **Pedido ao agente 1:** recarregar bra-pe-1, bra-ba-1, bra-sc-1, bra-go-1, bra-ce-1 e bra-mt-1.
8. **Plano da revisão de 03/12 da coleta Brasil concluído.** Próximo: o Potiguar (`bra-rn-1`), só com o ok do Guilherme.

**Ajuste de 10/12/2026 (aviso 9 do agente 1):** o clube "Torino" de SC (1964, Futebol Nacional) passou a se chamar "Torino-SC" (`MANUAL_NOVO` em `coleta/bra-sc-1/clubes_sc1.py` e no cadastro comum), porque o carregador não aceita o mesmo nome do Torino FC da Itália. Teste de carga do `bra-sc-1` OK. Falta o agente 1 recarregar o `bra-sc-1` e a `ita-1`.

## Parecer de 11/12 (itens 1 a 4) e aviso 10 do agente 1 — coleta Brasil — 15/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Ainda faltam os outros ids abertos do parecer, o RC5-100,
o RC5-091 e a D-67: vêm numa seção própria.

1. **Código comum (item 1 do parecer):**
   - **RC5-002, RC5-003, RC5-004 (volta apagada):** o `sem_repetidos` não junta mais o jogo com o mando trocado e o placar
     espelhado da mesma fonte: é a volta, não uma cópia. Voltaram: RJ 2000 +2; MG 1940 +1 (1º jogo da final), 1973 +1,
     1982 +1; RS 1980 +1 e 1995 +1. RS 1978: as datas certas vêm do Futebol Nacional (`datas_corrigidas.csv`), e o
     Inter 1-0 Esportivo de 04/10, só no ogol, era o mesmo jogo com o mando trocado e saiu.
   - **RC5-014 (D-02):** os eliminados ficam por pontos no total, depois vitórias e saldo, nas 13 `classificacao()`.
     Mudaram muitos 3º lugares (ex.: CE 2025 Maracanã 16 p > Ferroviário 14; BA 2004 Poções à frente da Catuense no saldo).
   - **RC5-005 e RC5-006 (título dividido):** o 3º não vira mais "vice" (RJ 1907, MG 1956). Onde a fonte dá o vice, ele
     fica (D-07: SP 1973, BA 1999).
   - **BRAL1-003 e RC5-019 (jogos cancelados):** o ogol não traz de volta o que a RSSSF cancela. AL 2008: 94 → 85 jogos,
     sem o Penedense, que foi expulso.
2. **Vices sem fonte (item 2):**
   - **RC5-012:** BA 1916, Fluminense de Salvador.
   - **RC5-013:** CE 1946, Ferroviário.
   - **RC5-008:** PR 1964, Seleto, com a fase final (+5 jogos).
   - **RC5-007:** SC 1964 Internacional-SC e 1966 Comercial-SC.
   - **RC5-001 = RC5-020:** RJ 1999, os 8 jogos da seletiva voltam para o Cabofriense (AD, de 1997).
3. **Clubes em dobro (item 3):**
   - **RC5-101 (RS 14 de Julho):** o de Passo Fundo fica em 1930, 1969, 1971, 1972 e 1977 a 1979. O de Livramento fica
     em 1927, 1934, 1949, 1952, 1958, 1960, 1996 e 1997, pelas páginas ("14 de Julho (Livramento)"). RS 1979: 474 → 437
     jogos (37 cópias saíram; o Futebol Nacional tem 499, e isso é a D-67).
   - **RC5-102 (PR, dois Guaranis):** clube novo "Guarani (Bandeirantes)" em 1961, 1963 e 1964. PR 1963: −1 (cópia).
4. **Altos (item 4):**
   - **BRARJ1-002:** os clubes da repescagem e da Série B saíram de baixo do campeão (1915, 1921 a 1923, 1998, 2017).
   - **BRASC1-004:** SC 1976, final nova Juventus de Rio do Sul x Joinville; a final cancelada saiu.
   - **BRAL1-003:** item 1.
   - **BRPA1-002 e BRPA1-003:** PA 2004 a 2007, as cópias do ogol com o ano errado saíram e as datas da RSSSF ficaram.
     PA 2006: o Re-Pa de 21/07 (0-0, 3-4 pên.), que só o ogol tem, ficou fora (`OGOL_IGNORAR`). Era três meses depois da
     final, e em julho os dois jogavam a Série B. Com isso a "Final" voltou a ter 2 jogos (Paysandu campeão, Ananindeua
     vice).
5. **Aviso 10 do agente 1:**
   - **RC5-089:** "Brasília EC" virou "Brasília" no cadastro comum (`data/coleta/comum/clubes_ogol.json`) e no
     `datas_corrigidas.csv` da Série D. Os três pacotes (Copa, Série C, Série D) agora gravam "Brasília", como as Séries A e B.
   - **RC-005 (D-59 A):** os 3 W.O. da Série D 2014 ficaram sem gols ("awd", `wo-m`/`wo-v`): Itaporã x Villa Nova-MG,
     Anapolina x Itaporã, Barueri x CEOV Operário. A tabela de 2014 perdeu esses gols; o Itaporã passou o Goianésia (28º).
   - **Série C, achado ao reimportar:**
     - **1994:** os pênaltis das voltas das oitavas estavam invertidos. O leitor tomava "[pen 2-4]" por data e não
       invertia; antes o bug do RC5-002 apagava a volta, e o ogol a repunha certa. Agora: Maruinense e Ituano passam.
     - **1999:** com o Módulo Amarelo de 2000 no banco como Série B (D-10), 11 convidados viravam "acesso". Fica só
       Fluminense e São Raimundo.
     - **2009 a 2021:** voltaram os 28 "rebaixado" que estão no pacote de 03/12. O commit da Copa 2026 (1d570c32) os
       perdeu, porque o banco estava incompleto na hora: o pacote da Série C tira a Série D seguinte do banco.
6. **Para reconferir:**
   - **RS 1979:** o Futebol Nacional põe dois jogos do 14 de Julho em 01/04. Para o Novo Hamburgo 1-0 14 de Julho fica a
     data do ogol (05/04).
   - **RS 1995:** o segundo Ypiranga 1-0 Internacional fica em 19/07 (ogol); o Futebol Nacional dá 21/07. O
     `datas_corrigidas.csv` não aceita duas linhas para o mesmo jogo.
   - **RS 1995 x 03/12:** o pacote de 03/12 tinha o Veranópolis 1-0 São Luiz de 12/04 duas vezes; agora é uma, como no
     Futebol Nacional.
   - **RS 1978:** as datas seguem o Futebol Nacional, mas os códigos do ogol dos dois Esportivo 0-1 Internacional estão
     trocados entre si.
   - **RJ 2006:** a súmula "BOTAFOGO 3 x 1 AM�RICA" (letra estragada) agora casa pelas consoantes; 75 → 74 jogos lidos
     das súmulas, sem jogo em dobro.
   - **PR 1964:** o 1º turno tem 40 jogos com data de 1965 (já estava assim; é o BRAPR1-004).
7. **Conferência:** os 13 estaduais, a Copa, a Série C e a Série D reimportados; teste de carga OK em todos; comparados
   com o pacote de 03/12 (`fd10782e`) e o HEAD, cada mudança explicada acima.
   **Pedido ao agente 1:** recarregar bra-al-1, bra-am-1, bra-ba-1, bra-ce-1, bra-go-1, bra-mg-1, bra-mt-1, bra-pa-1,
   bra-pe-1, bra-pr-1, bra-rj-1, bra-rs-1, bra-sc-1, bra-copa-do-brasil, bra-serie-c e bra-serie-d.
8. **Próximo:** os outros ids abertos do parecer (RJ, RS, MG, PR, CE, BA, PE, AL, PA, AM, SP, A2, CL4), o RC5-100, o
   RC5-091 e a D-67. O Potiguar só depois, com o ok do Guilherme.

## Parecer de 11/12 (outros ids abertos) — coleta Brasil — 16/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Continua a seção de 15/12 (itens 1 a 4 e aviso 10).
Ficam para uma seção própria o RC5-100, a D-67, o CL4-022 e o RC5-009.

1. **Datas pelo Futebol Nacional (código comum):**
   - **`futebol_nacional.datas_que_faltam`:** o jogo sem data na RSSSF e no ogol ganha a data do Futebol Nacional
     quando casam os clubes e o placar (com o mando trocado também). Ela roda depois do `datas_corrigidas.csv`, que tem
     a fonte de cada jogo. Os nomes da página casam de três jeitos:
     - pelos jogos com data (mesmo dia e placar);
     - pelo nome, entre os clubes ainda sem par;
     - pelos adversários e placares ("Floriano" = Novo Hamburgo, Gaúcho 1962).
   - **Travas:**
     - fora a data a mais de um ano da temporada (Paranaense 1993: dois jogos em 1997);
     - fora o mesmo jogo duas vezes na página (Catarinense 1959);
     - clube que já joga naquele dia não ganha outro jogo nele (Baiano 1973: o Futebol Nacional põe o Atlético e o
       Conquista duas vezes em 13/05; Gaúcho 1990).
   - **Jogos sem data, antes → agora:**
     - RJ 1991: 125 → 3 (BRARJ1-006);
     - RS: 610 → 121 (BRARS1-005);
     - PR: 529 → 76 (BRAPR1-005);
     - SC: 909 → 182 (RC5-010);
     - GO: 1996 e 1997 sem nenhum (RC5-011);
     - BA: 1972, 1973 e 1978 com quase todas as datas (RC5-016).
   - **O que sobra:** jogos cujo placar o Futebol Nacional dá diferente (D-13), ou de clube que o Futebol Nacional não
     tem.
2. **Carioca:**
   - **BRARJ1-006 (jogos sem data em dobro com o ogol):** o jogo sem data casa com o do ogol primeiro pelo mesmo placar
     e só depois pelo par. 1952: 100 de 110 batem com o Futebol Nacional; 1953: 145 de 147; 1984: 128 de 135; 1991:
     246 de 260. Os 3 sem data de 1991 são do Miguel Couto no 2º turno, que o Futebol Nacional dá como cancelados (o
     clube desistiu) e a RSSSF como jogados.
   - **BRARJ1-007 (jogos no mesmo dia):** saíram os anulados de 1913 (São Cristóvão 1-0 América, 23/11, refeito em
     30/11) e de 1919 (repescagem de 11/01/1920, anulada pela Metropolitana). A repescagem válida é a de 21/03/1920. O
     2000-03-19 Volta Redonda 0-1 Americano foi para 09/02 (Futebol Nacional).
   - **BRARJ1-010 (W.O., D-59 A):**
     - 29 jogos viraram W.O. sem gols (`placares_corrigidos.csv`, coluna nova `nao_houve_jogo`), de 1909 a 1928 e em
       1975, 1997, 1998 e 1999;
     - 1906 e 1907 já eram W.O. e perderam o placar do ogol (trava nova no `juntar_ogol` das 6 coletas);
     - 1997: o Flamengo x Vasco de 03/07 é W.O. do Vasco (o pacote dava 1-0 ao Flamengo);
     - 1975: o Vasco 3-1 Bangu de 20/02 saiu (súmula impugnada); o jogo refeito de 21/04 é W.O.
   - **BRARJ1-015 (fases):** 2002 e 2004 na ordem da data. Em 2004 as semifinais da Taça Guanabara e da Taça Rio são
     fases próprias. As duas finais saíram do falso "Torneio de rebaixamento".
   - **BRARJ1-009 (164 placares diferentes do Futebol Nacional):** continua aberto pela D-13; só mexi nos W.O.
   - **Achados ao reimportar:** 1911 e 1912 AFRJ passam a bater com o Futebol Nacional nos placares (Flu 4-0 América
     em 09/07/1911; Paulistano 1-3 SC Americano em 11/08/1912).
   - **Para reconferir:**
     - 1912 AFRJ: a fase dos jogos que só o ogol tem mudou (a escolha é por data, e quase não há jogos da RSSSF); o
       Futebol Nacional dá "Fase Única";
     - 1908 Fluminense 6-1 Paysandu: o Futebol Nacional dá W.O. (fica, D-13);
     - 1907: o Futebol Nacional tem "AA Internacional" onde o pacote tem o Football and Athletic;
     - 1998-05-13: o "W.O. duplo" (os dois clubes faltaram) ficou como está.
3. **Gaúcho, Mineiro, Paranaense:**
   - **BRARS1-007:** os 17 jogos de 1977 que o ogol dava uma semana depois foram para a data da RSSSF e do Futebol
     Nacional; 1977 agora tem 0 datas diferentes do Futebol Nacional.
   - **BRARS1-008:** 1995 Brasil de Farroupilha 2-2 Grêmio em 30/06 (1ª fase). O 1978 Esportivo 0-1 Inter (04/10) e o
     BR1-N03 já estavam certos no pacote.
   - **BRAMG1-001:** 1937, o Retiro 1-2 Atlético de 02/01/1938, só do ogol, saiu (`OGOL_IGNORAR`). O Retiro fica com 10
     jogos, como a tabela. 1959: o Curvelo 1-1 Guarani é de 09/08. O BR1-N04 já estava certo.
   - **BRAMG1-003:** continua aberto (D-13).
   - **BRAPR1-004 (ano errado):**
     - 1964 (40 jogos) e 1965 (42) voltam ao ano da edição: a página volta a maio depois de passar por janeiro-março do
       ano seguinte;
     - 1960: os 6 jogos da Portuguesa Londrinense ("Portuguesa de Desportos" no Futebol Nacional) pelo
       `datas_corrigidas.csv`;
     - 2005: J.Malucelli 2-0 Iraty em 27/02;
     - 1963 já estava certo.
4. **Nordeste e Norte:**
   - **BRACE1-003 = CL4-012:** o "Esporte Limoeiro" de 1995-1999 é o EC Limoeiro do cadastro comum (ogol 115862, Série
     C 1998). Saiu o cadastro "rs-ce1-esporte-limoeiro".
   - **BRACE1-005:** 2021 Icasa 3-2 Caucaia, pela 3ª fonte (O Povo, 15/05/2021), com os autores do lado certo.
   - **BRACE1-006:** 1961, os dois jogos que só o ogol tinha saíram (`OGOL_IGNORAR`): 88 jogos, como o Futebol Nacional.
   - **RC5-015:** o Cearense de 1991 começa em 1990 (`edicoes.csv`).
   - **BRABA1-003:** 1949, as 4 finais (27/11 a 18/12) com data e fase "Final"; o 4º jogo (Bahia 2-0 Ypiranga) voltou:
     46 jogos, como a página. O 11/12 fica 2-2, como na RSSSF (1-1 no tempo normal, como o Futebol Nacional).
   - **BRABA1-004 e RC5-016:** 1954, 1996, 1987 e 1990 vêm do Futebol Nacional (D-60, abaixo de 90%). 1917 fica: os 4
     jogos a mais do Futebol Nacional não têm placar.
   - **BRAPE1-005:** 2007, a rodada 5 da página trazia dois jogos da rodada 6; a cópia saiu (90 jogos, como o Futebol
     Nacional).
   - **BRAPE1-007 e RC5-017:** 1984, 1987, 1997 e 1998 vêm do Futebol Nacional. 1924, 1941 e 1946 ficam: os jogos a mais
     do Futebol Nacional não têm placar. Em 1998, o "Ferroviário" é o de Serra Talhada (o Futebol Nacional escreve
     "Ferroviário(ST)"); antes caía no do Recife. O "1º de Maio" de 1997-1998 é o de Petrolina.
   - **BRAL1-004:** 2022, a volta da seletiva é CSA 3-0 Cruzeiro (ogol e Futebol Nacional); a página escrevia "Murici".
   - **BRAL1-005:** das 184 datas diferentes do Bola n@ Área, 53 foram para a data do Bola, porque uma 2ª fonte (o
     Futebol Nacional ou o ogol) dá a mesma. As 131 que só o Bola dá ficam (D-13). Clube com 2 jogos no mesmo dia: 89 → 63.
   - **BRPA1-008 e BRAM1-005:** continuam abertos (D-13, sem 3ª fonte).
5. **Outros estados:**
   - **RC5-010 (SC 1988):** a página escreve a data com a rodada na mesma linha ("[Apr 3, 1988] - 2ª RODADA") e o leitor
     não lia: 30 jogos do 2º turno ficavam em 30/03. O 2º turno agora tem a 1ª e a 2ª fase, como o 1º.
   - **RC5-011 (GO 2018):** Vila Nova 1-3 Aparecidense em 04/03.
   - **RC5-018 (MT 2018):** CEOV 2-0 União em 28/02; Sinop 1-0 Luverdense em 11/03; União 0-4 Cuiabá em 28/03.
   - **RC5-091:** o Espírito Santo FC é de Anchieta (`registro.FICHA_COMUM`; cadastro comum e Série D).
   - **RC5-022:** Série C 2008 Luverdense x Fast-AM é W.O. sem os 3 gols (e a Série D 2009 Genus x Atlético Roraima
     também). A tabela publicada da Série D 2009 deixa de bater porque conta esses gols.
6. **Paulista e A2:**
   - **RC5-021:** `observacao.separar_notas` tira do colchete dos autores as notas, o jogo colado e a rodada seguinte.
     As notas vão para a observação, em português ("jogo em Bragança Paulista", "jogo interrompido pela chuva e
     concluído em 02/06"). Os pênaltis escritos com o nome dos clubes viraram os campos próprios (2018: Santos 3-1,
     Palmeiras 5-3, Corinthians 5-4; 2024: Novorizontino 5-4, Santos 4-2). Nenhum `gols_texto` em inglês ficou, e a
     A2 ganhou os autores dos jogos que tinham a nota na frente.
   - **SP-024:** 1929 LAF, Friedenreich e Nabor com 16 (Futebol Nacional e Wikipédia pt); a sptops.htm dava 29, o número de 1928.
   - **Continuam abertos:**
     - SP-003: o critério do 3º de 1959;
     - SP-018: o Paulista 1-0 SC Internacional de 14/07/1929 está na página e no Futebol Nacional, sem nota de
       anulação; quem não fecha é a tabela publicada;
     - SP-021: falta a 2ª fonte para as datas;
     - A2-024.
7. **Conferência:**
   - **Coletas reimportadas, com teste de carga OK em todas:** RJ, RS, MG, PR, CE, BA, PE, AL, GO, SC, MT, SP-1, SP-2,
     Série C, Série D e Copa.
   - **Comparação com o HEAD:** cada mudança está explicada acima. Clube com 2 jogos no mesmo dia, antes → agora:
     AL 89 → 63, SC 95 → 46, RJ 40 → 34, RS 70 → 64, MG 51 → 49, MT 32 → 28, GO 17 → 15, BA 43 → 41; PR, PE e CE
     iguais. Nenhum caso novo.
   - **Para reconferir:** Gaúcho 1990, o Caxias 1-0 Juventude da fase final em 29/07 parece ser o 1-0 de 20/05 (2º
     turno, que o pacote já tem pelo ogol). Fica para o RC5-100.
   - **Pedido ao agente 1:** recarregar bra-rj-1, bra-rs-1, bra-mg-1, bra-pr-1, bra-ce-1, bra-ba-1, bra-pe-1, bra-al-1,
     bra-go-1, bra-sc-1, bra-mt-1, bra-sp-1, bra-sp-2, bra-serie-c e bra-serie-d.
8. **Próximo:** o RC5-100, a D-67, o CL4-022 e o RC5-009 (dois Operários no Paranaense de 1961-1962). O Potiguar só
   depois, com o ok do Guilherme.

## RC5-100 (clube com 2 jogos no mesmo dia) — coleta Brasil — 16/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Continua a seção "Parecer de 11/12 (outros ids abertos)".

1. **O que mudou:** 278 linhas novas no `datas_corrigidas.csv` de 10 estaduais (BA 17, CE 20, GO 4, MG 28, PA 3, PE 8,
   PR 123, RJ 19, RS 33, SC 23), fonte "Futebol Nacional (clube com 2 jogos no mesmo dia; RC5-100)".
2. **Regra:** no dia em que um clube tem 2 jogos, o jogo cuja data o Futebol Nacional dá diferente (mesmos clubes e
   placar, um só candidato) vai para essa data, desde que nenhum dos dois clubes jogue nela. Os nomes do Futebol
   Nacional casam com os do pacote pelos jogos de mesma data e placar. Quando o Futebol Nacional dá ao jogo a mesma
   data do pacote, quem muda é o outro jogo.
3. **Exemplos:** PR 1973, a rodada de 11/02 herdada por 60 jogos de 17 a 21/02 (Athletico-PR tinha 7 jogos em 11/02);
   PR 1987, 37 jogos; RJ 1928, Flamengo 1-2 Vasco e Fluminense 1-3 Syrio e Libanez em 30/09; CE 1999, Ceará 4-1
   Uruburetama (03/04) e Fortaleza 8-1 Tiradentes (04/04).
4. **Clube com 2 jogos no mesmo dia (clube, dia), GitHub antes deste commit → agora:** PR 118 → 45, RS 64 → 21, MG 49 → 17,
   SC 46 → 10, BA 41 → 23, PE 31 → 17, RJ 34 → 8, CE 24 → 3, GO 15 → 10, PA 17 → 14. Nenhum caso novo; o número de
   jogos não mudou em nenhuma coleta.
5. **O que sobra (264 casos clube-dia nos 13 estaduais):**
   - 31 com W.O., jogo não realizado ou abandonado (a revisão já marcou como não é erro);
   - 39 em anos que o Futebol Nacional não tem (AL 1985, 1999 e 2013; MT 1977, 1995, 1996, 2003, 2009, 2012 e 2015; PA
     1970, 1975, 1976, 1981, 1982, 1986 e 2012);
   - 194 sem uma única outra data livre no Futebol Nacional (o Futebol Nacional também põe o clube 2 vezes no dia, ou
     dá outro placar ou outro nome). Ficam para a 2ª fonte (D-13).
6. **Fora dos estaduais:** Série C 1988 (Anápolis em 23/11 contra o Comercial-MS e o Tiradentes-PI) fica: a RSSSF e o
   ogol dão a mesma data. A2 1987: o Ituano e o Velo Clube aparecem nos grupos C e F ao mesmo tempo. Parece um problema
   de grupo da página, não de data; fica aberto (só a RSSSF tem a edição).
7. **Conferência:** os 10 estaduais reimportados, com teste de carga OK. **Pedido ao agente 1:** recarregar bra-ba-1,
   bra-ce-1, bra-go-1, bra-mg-1, bra-pa-1, bra-pe-1, bra-pr-1, bra-rj-1, bra-rs-1 e bra-sc-1.
8. **Próximo:** a D-67, o CL4-022 e o RC5-009. O Potiguar só depois, com o ok do Guilherme.

## Recado de fim de coleta — bra-rn-1 (Potiguar) — 16/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 16/12.

1. **O que foi feito:**
   - **Números:** 107 edições (1919 a 2026, sem 1918, 1942 e 2027), 95 com jogos e 12 só com campeão e vice; 5.725 jogos;
     51 clubes (37 novos no banco); gols com autor: 15% (2.443 de 16.757); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesr/rn{ano}.htm`, 91 páginas de 1919 a 2024); ogol (jogos de 2001 a 2026, base em
     2015, 2016, 2018 a 2023 e 2025); Futebol Nacional (1941 e 1945, D-60); Wikipédia pt (campeão e vice, 2ª fonte).
   - **Código:** `coleta/bra-rn-1/`, copiado do Baiano. Leitor novo para a data dia/mês sem ano na frente do jogo
     ("22/06 - América 3-0 ABC", "08-05 América 2-0 Potiguar-M"), e o ano de dois dígitos segue o século da temporada
     (1927: "28/08/27" era lido como 2027).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 107 edições, 5.725 jogos, 37 clubes novos, nenhuma trava.
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-rn-1` (competição nova: nome curto "Potiguar", região RN);
   - 1925 tem título dividido (`co_campeao` = ABC), como o Baiano de 1938;
   - 1921 e 1924 sem vice;
   - os W.O. vêm como "awd" sem gols (D-59 A), e 1929 tem dois jogos com os pontos dados fora de campo.
5. **Decisões:**
   - **Campeão:** pelas três listas, que concordam em todos os anos. Em 1921, 1924, 1928 e 1929 a Wikipédia diverge ou
     diz "não concluído"; fica a RSSSF com o Futebol Nacional.
   - **Vice:** por duas das três listas (VICE_PELA_WIKI, VICE_PELA_TABELA e VICES_MANUAIS: 1997 América, 1998 Baraúnas,
     2002 ABC).
   - **Identidade dos clubes:**
     - o Centro Esportivo Natalense é o Atlético Potiguar (a RSSSF diz que mudou de nome);
     - os três "Potiguar": Potiguar de Mossoró (3410), Potiguar de Parnamirim (15647, e o "Potiguar" sem cidade até
       1964) e Potyguar Seridoense, de Currais Novos (3411);
     - o "CAP" de 2000-2004 é o Clube Atlético Piranhas (83517), não o Atlético Potiguar.
   - **Mudou em relação ao escopo:** o Santa Cruz de Natal até 1966 e o Força e Luz de 1932 a 1941 ficam como clubes à
     parte ("Santa Cruz Esporte e Cultura" e "CS Força e Luz"). As fichas do ogol do Santa Cruz de Natal (71792) e do
     Força e Luz (62251) dão a fundação em 1965 e 1966. A pesquisa do escopo supunha o mesmo Santa Cruz, porque a
     Wikipédia liga os dois ao mesmo artigo. **Espera o Guilherme**, se ele preferir juntar.
6. **O que não deu e pendências:**
   - **Vice de 1921 e 1924:** a RSSSF dá o de 1921 dividido; para 1924 as três listas divergem (precisa de jornal).
   - **Natal Sport Club (1927) e Sport Club Natal (1928-1936):** ficam separados, porque não há fonte que os junte.
   - **Sem cidade:** Baependi, Baixa Verde, Monte Castelo e Racing.
   - **2ª divisão, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas que não batem (131, contra 229 que batem), mais em 1981, 1987, 1988 e 1994. A página de 1987 tinha os
     títulos dos turnos com a taça e o troféu, corrigidos à mão (`rsssf_rn1._POR_PAGINA`);
   - 45 casos de clube com 2 jogos no mesmo dia;
   - os anos de base ogol, contra as páginas parciais da RSSSF;
   - os jogos sem data (1999 13, 2000 6, e poucos em outros anos).
8. **Próximo campeonato:** o Paraibano (`bra-pb-1`, 16º do RNF), só com o ok do Guilherme. Antes dele, ainda faltam do
   parecer de 11/12 a D-67, o CL4-022 e o RC5-009.

## D-67 (Carioca, Gaúcho e Paranaense pelo Futebol Nacional) — coleta Brasil — 16/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Fecha os ids BRARJ1-012, BRARS1-009, BRAPR1-006 e
BRAMG1-004.

1. **Critério:** pela D-60, o ano com menos de 90% dos jogos do Futebol Nacional (sem os "Cancelado" e os sem placar)
   viria dele. Isso deu 24 anos. O Guilherme escolheu em 16/12 só os 8 em que faltam fases do próprio campeonato.
2. **Os 8 anos que vêm do Futebol Nacional** (`edicoes.FUTEBOL_NACIONAL`), jogos antes → agora:
   - **Carioca 1980:** 138 → 159 (o Turno de Classificação, como "Fase preliminar").
   - **Gaúcho 1970:** 190 → 234.
   - **Gaúcho 1978:** 245 → 417 (as etapas da 1ª fase).
   - **Gaúcho 1979:** 437 → 499 (o Torneio de Descenso, como "Torneio de rebaixamento").
   - **Paranaense 1924:** 24 → 34.
   - **Paranaense 1955:** 82 → 130 (o 3º turno, a decisão da vaga e a final).
   - **Paranaense 1980:** 258 → 390 (o Torneio Descenso).
   - **Paranaense 1996:** 110 → 192.
   - Campeão e vice não mudaram em nenhum. Paranaense 1980: o Futebol Nacional dá o título dividido entre Cascavel e
     Colorado; fica a lista da RSSSF e a Wikipédia (Colorado campeão, Londrina vice), com a nota em VICE_PELA_WIKI.
3. **Ficam como estão (16 anos):** Gaúcho 1920-1944 e 1960 (o Futebol Nacional conta os campeonatos regionais e das
   cidades; o escopo do Gaúcho só aceita as decisões de zona); Mineiro 1976 (o Torneio Paralelo) e 2026 (o Troféu
   Inconfidência), que são torneios à parte. O Mineiro não tem ano no critério dentro do escopo, e nada mudou nele.
4. **Código:** o caminho do Futebol Nacional do Baiano foi levado ao Carioca, ao Gaúcho e ao Paranaense. Os jogos vêm do
   `futebolnacional/<ano>.json`, sem o ogol. O `datas_corrigidas.csv` fica de fora nesses anos (as linhas são da página
   da RSSSF). A fonte da edição é "Futebol Nacional". `FASES_FN` traduz as fases.
5. **Clubes:** as grafias do Futebol Nacional foram casadas com os clubes que as páginas já têm. No Paranaense: Britannia,
   Campo Alegre EC, Universal SC, Caramuru EC, Apucarana AC, Umuarama FC, Coronel Vivida EC, Cascavel EC e Athletico (1924). No Gaúcho:
   Barroso-São José = São José-RS. Sem isso, o "Caramuru EC" de 1955 virava outro clube e levava junto o Caramuru dos
   anos seguintes (1961 parou no `datas_corrigidas.csv`). Nenhum clube novo.
6. **Conferência:** os três reimportados, teste de carga OK (RJ 14.074 jogos, RS 12.869, PR 14.504); só os 8 anos mudaram.
7. **Pedido ao agente 1:** recarregar bra-rj-1, bra-rs-1 e bra-pr-1.
8. **Próximo:** o CL4-022 e o RC5-009. O Paraibano só depois, com o ok do Guilherme.

## CL4-022, parte 1 (cidades) e amistosos do Catarinense — coleta Brasil — 16/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Plano `docs/revisao/plano-coleta-brasil.md`, item 6.

1. **Cidades:** 56 clubes ganharam cidade em `data/coleta/comum/cidades_rsssf.csv`, todas escritas na página da RSSSF
   (de 182 para 120 clubes sem cidade nos estaduais):
   - frase que dá a cidade de todos: Baiano ("all from Salvador", 7), Mineiro ("all from Belo Horizonte", 3),
     Mato-grossense ("Todos os times são de Cuiabá", 8), Paraense ("all from Belém", 13), Potiguar ("all from Natal", 3);
   - "Nome (Cidade)" ou "Nome -- Cidade" na página (22): por exemplo, Botafogo-SC = Xaxim, Concórdia/RSU = Rio do Sul,
     Fuganti = Londrina, Fanático = Campo Largo, Araucaria/SAP = Santo Antônio da Platina, Gabrielense = São Gabriel,
     Orlândia, e os clubes do Catarinense 1964 pelo cabeçalho (Alvorada = Videira, Olinkraft = Lages, USATI = São João
     Batista...).
   - Ficam sem cidade, por decisão do Guilherme em 16/12: os clubes com a cidade só no nome ("Videirense", "Comercial de
     Poconé"), sem a página dizer. Ficam também os ambíguos: "Atlético (C)" (4 cidades possíveis) e Independente-PR.
2. **Amistosos no Catarinense (achado no caminho):** o leitor não parava na seção de amistosos da página. Entraram
   22 amistosos como jogos do campeonato em 1924 (9 de 10), 1935 (7 de 9), 1939 (1), 1941 (1) e 1954 (4), como Avaí 3-0
   Palestra (de Curitiba) e Henrique Lage 6-1 Avaí. Em 1935, além disso, a "Final" era a do Torneio Início, e o
   "Atlético (Imbituba)" do amistoso virava o Atlético Catarinense de Florianópolis.
   - 1939 e 1941: a seção sai da leitura (`rsssf_sc1.AMISTOSOS`); ficam 5 e 6 jogos, os mesmos do Futebol Nacional.
   - 1924, 1935 e 1954 passam ao Futebol Nacional (critério da D-60): 10, 8 e 19 jogos (a página dava 2 de 10, 1 de 8
     e 10 de 19). 1924 fica com 5 clubes (o Figueirense abandonou, e os jogos dele estão como cancelados).
   - Saem do Catarinense: Palestra, Deodoro, Continental, Sport Catharinense, Combinado de Laguna e Henrique Lage (só
     tinham amistosos; tirados do cadastro comum). Clube novo: "Tiradentes (I)" (1954, eliminatória contra o Carlos
     Renaux), à parte do Tiradentes de Tijucas de 2002-2004, como o "Atlético (C)".
   - Campeões e vices não mudaram. Os vices de 1924, 1935, 1939 e 1954 agora saem da própria tabela (as notas de
     VICE_PELA_WIKI e VICES_MANUAIS desses anos saíram, porque diziam que o 2º da tabela era um clube dos amistosos).
3. **Para a revisão:** Catarinense 1939: a ordem dos eliminados (Atlético 4º, Marcílio Dias 5º, Hercílio Luz 6º) não é
   a homologada pela FCD na página (Hercílio Luz 4º, Atlético 5º, Marcílio Dias 6º). Catarinense 1996: a página diz que
   o "Jaraguá AC" é o novo nome do GE Juventus (Jaraguá do Sul); no pacote são clubes à parte (Jaraguá-SC e Juventus
   Jaraguá).
4. **Conferência:** bra-sc-1 (10.324 jogos), bra-ba-1, bra-mg-1, bra-mt-1, bra-pa-1, bra-rn-1, bra-pr-1, bra-rs-1 e
   bra-sp-2 reimportados, teste de carga OK. Nos outros 8, só a cidade mudou.
5. **Pedido ao agente 1:** recarregar os 9.
6. **Próximo:** a parte 2 do CL4-022 (as separações de 08/12: Guarani-PR 1961, 1963 e 1964, Atlético-SC 1969 e
   Catarinense 1976; o Independente-PR espera a 3ª fonte) e o RC5-009. O Paraibano só depois, com o ok do Guilherme.

## CL4-022, parte 2 (separações), e RC5-009 (dois Operários no Paranaense) — coleta Brasil — 16/12/2026

Para o agente de revisão (reconferir) e o agente 1 (recarregar). Fecha o CL4-022 (menos o Independente-PR) e o RC5-009.

1. **Separações que ficaram abertas em 08/12 (item 4 do registro "CL4-022"):** já estavam resolvidas por trabalhos
   posteriores; nada mudou nelas agora.
   - Guarani-PR 1961, 1963 e 1964: separados na RC5-102 (Guarani de Bandeirantes na Zona Norte Velho, Guarani de Ponta
     Grossa na Zona Sul). Para a revisão: em 1961 a página chama o do norte de "Guarani (Arapoti)" nos jogos e nas
     tabelas, mas a lista de participantes diz "Guarani Futebol Clube (Bandeirante)"; fica Bandeirantes.
   - Atlético-SC 1969 e Catarinense 1976: os dois anos vêm do Futebol Nacional desde a D-60. Em 1969 só há o Atlético
     Operário (Criciúma); em 1976 a Primeira fase é regular (14 clubes, 26 jogos cada).
   - Fica aberto: o Independente-PR (Mandaguari em 1961, Mandaguaçu em 1962), que espera a 3ª fonte.
2. **RC5-009:** o "Operario (Cambara)" da Zona Norte Velho de 1961 e 1962 é o CER Operário, de Cambará (lista de
   participantes das duas páginas), e o leitor o juntava ao Operário Ferroviário de Ponta Grossa. Clube novo "Operário
   (Cambará)" (Cambará), com 18 jogos em cada ano; o Operário-PR fica com os jogos da Zona Sul e do triangular final. As
   9 linhas do `datas_corrigidas.csv` dos jogos do norte passaram para o novo nome. Nenhum clube tem mais 2 jogos no
   mesmo dia em 1961-1962; as tabelas fecham com as da página (1962: 18 J e 24 pontos para o de Cambará, 28 J e 37 para
   o de Ponta Grossa; 1961: 18 J e 15 pontos para o de Cambará).
3. **Jogo que faltava (achado no caminho):** Paranaense 1961, 4º jogo da final da Zona Sul (17/12, Coritiba 1-1
   Operário, prorrogação 0-0): a prorrogação colada na linha fazia o leitor perder o jogo. Entrou com "aet 0-0"; o
   Operário fica com 36 jogos e 52 pontos, como a tabela da página (1961: de 433 para 434 jogos).
4. **Para a revisão:** Paranaense 1961: os jogos das zonas do norte e das finais estão todos no grupo "ZONA SUL -
   FINAL" (218 jogos); os grupos dessa edição precisam de revisão.
5. **Conferência:** bra-pr-1 reimportado, teste de carga OK (14.505 jogos); campeões e vices iguais.
6. **Pedido ao agente 1:** recarregar bra-pr-1. Clube novo: "Operário (Cambará)".
7. **Próximo:** os ids que esperam 3ª fonte (Independente-PR e os do registro "Parecer de 11/12"). O Paraibano só
   depois, com o ok do Guilherme.

## Recado de fim de coleta — bra-pb-1 (Paraibano) — 16/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 16/12.

1. **O que foi feito:**
   - **Números:** 104 edições (1919 a 2026, sem 1922, 1930, 1951, 1985 e 2027), 98 com jogos e 6 só com o campeão;
     7.779 jogos; 76 clubes (62 novos no banco); gols com autor: 11% (2.599 de 22.155); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesfq/pb{ano}.htm`, 1919 a 2026, sem página em 1920, 1921, 1924-1927 e 1929); ogol
     (jogos de 2001 a 2026); Futebol Nacional (1929, D-60; as datas que faltam em 23 anos; o resumo da competição como 3ª
     lista de campeão e vice); Wikipédia pt (campeão e vice, 2ª fonte). Pela D-60, nenhum outro ano fica abaixo de 90%
     dos jogos do Futebol Nacional.
   - **Código:** `coleta/bra-pb-1/`, copiado do Potiguar. A tabela de campeões da Wikipédia da Paraíba não tem a coluna
     da edição (leitura ajustada); os turnos de 2001, 2004 e 2006-2009 ("FIRST STAGE" / "Second Stage") entram em
     `rsssf_pb1.ANOS_TURNOS`; "Nacional (P)" e "Nacional (C)" de 1984 e 1991 deixam de perder a letra.
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 104 edições, 7.779 jogos, 62 clubes novos, nenhuma trava (avisos: 4 clubes sem cidade e 2
   confrontos com dois jogos no mesmo dia, item 7).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-pb-1` (competição nova: nome curto "Paraibano", região PB);
   - 1975 tem título dividido entre três clubes (`co_campeao` = "Campinense / Botafogo-PB"), sem vice;
   - 2001 sem vice; 1920, 1921 e 1925 sem vice (só a Wikipédia dá);
   - os W.O. vêm como "awd" sem gols (D-59 A), 97 jogos.
5. **Decisões:**
   - **Escopo (Guilherme, 16/12):** 1922 fica de fora (Torneio Centenário da Independência, vencido pelo Pytaguares: a
     RSSSF diz que não houve campeonato, e a Wikipédia diz que não há consenso); 1975 dividido entre os três (RSSSF e
     Futebol Nacional; a página da RSSSF conta a decisão do STJD).
   - **Campeão:** pelas três listas, que concordam em todos os anos; 2025 e 2026 à mão (a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes (Wikipédia, Futebol Nacional e a classificação publicada na página):
     VICE_PELA_WIKI (1935, 1936, 1949, 1989, 1994, 1995, 1996), VICE_PELA_TABELA (1943, 1944, 1950, 1953, 1990) e
     VICES_MANUAIS (1978 Nacional de Patos, 1981 Campinense, 1991 e 2005 Nacional de Patos, 2011 CSP).
   - **Identidade dos clubes:**
     - pela regra do Baiano (ficha do ogol mais nova que os jogos), o América, o Santa Cruz e o Internacional de João
       Pessoa (1923-1935) são outros clubes que os do ogol (América de Caaporã, 1944; Santa Cruz de Santa Rita, 1939;
       Internacional de Santa Rita, 1959);
     - dois Nacionais (Patos 9786 e Cabedelo 73025) e dois Atléticos (Cajazeirense 3130 e o Atlético de Sousa,
       1975-1977); o América de Esperança (1975-1979) e o Botafogo de Cajazeiras (1974) à parte;
     - mesmo clube com outra grafia: Pitaguares/Pytaguares, Tibiri/Tibiry, Vasco/Vasco da Gama, Sport/Sport-JP,
       Borborema/Desp. Borborema, Campinnese = Campinense, Souza = Sousa;
     - cidades de 35 clubes que só a RSSSF tem, pelo cabeçalho das páginas (`cidades_rsssf.csv`).
   - **Correções nas páginas:** o 1º jogo do desempate de 1923 (interrompido por briga, refeito em 1924) sai como
     cancelado; datas de 1973 (2º desempate e final) pelo Futebol Nacional; o clube do artilheiro de 1975-1976 (Atlético
     de Sousa, Futebol Nacional); 2018: o ogol repetia Desportiva Guarabira x Campinense (0-3 e 0-2), fica o 0-2.
6. **O que não deu e pendências:**
   - **1929 (Futebol Nacional):** Vasco x Palmeiras de 21/07 aparece com um 2-2 e dois W.O., um para cada lado; ficou
     como está (sem 2ª fonte).
   - **1986:** as datas da página se repetem entre os turnos (o 1º turno parece ter "Apr" no lugar de "Mar", e o 2º
     começa em 2 de março); sem Futebol Nacional nem ogol nesse ano.
   - **Sem cidade:** Comerciários, Grêmio-PB, Íbis-PB e Royal-PB.
   - **2ª divisão, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas que não batem (142, contra 278 que batem), mais em 1982, 1983, 1988 e 1994;
   - 33 casos de clube com 2 jogos no mesmo dia (1986: 10; 1933 e 1937: os W.O. depois do abandono de clubes, que a
     página e o Futebol Nacional põem num dia só);
   - 18 jogos sem data;
   - 2001: o Treze ganhou os dois turnos, sem vice.
8. **Próximo campeonato:** o Maranhense (`bra-ma-1`, 17º do RNF), só com o ok do Guilherme, com pesquisa e escopo antes.

## Recado de fim de coleta — bra-ma-1 (Maranhense) — 16/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 16/12.

1. **O que foi feito:**
   - **Números:** 105 edições (1918 a 2026, sem 1929, 1931, 1936, 1939 e 2027), 67 com jogos e 38 só com campeão e
     vice; 4.580 jogos; 70 clubes (51 novos no banco); gols com autor: 26% (3.238 de 12.254); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesfq/ma{ano}.htm`, 63 páginas de 1919 a 2026); ogol (jogos de 2000 a 2026; 2025 sem
     página da RSSSF); Futebol Nacional (1920, 1933, 1934, 1935, 1947 e 1967, D-60; as datas que faltam em 1972, 1998 e
     1999; o resumo da competição como 3ª lista de campeão e vice); Wikipédia pt (campeão e vice, 2ª fonte).
   - **Código:** `coleta/bra-ma-1/`, copiado do Paraibano. A tabela da Wikipédia volta a ter a coluna da edição (como no
     Potiguar) e os clubes em `{{Tooltip|...}}`; a página de 1993 quebra as palavras em linhas ("Moto" / "Club", "First" /
     "Stage") e as de 1996-2002 perderam os acentos (correções em `rsssf_ma1`).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 105 edições, 4.580 jogos, 51 clubes novos, nenhuma trava (aviso: 9 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-ma-1` (competição nova: nome curto "Maranhense", região MA);
   - 1935 e 1953 sem vice (o Futebol Nacional o dá dividido), e mais 11 edições sem jogos sem vice (as fontes divergem);
   - os W.O. vêm como "awd" sem gols (D-59 A), 19 jogos;
   - o Americano (3103) muda de cidade no cadastro comum: Bacabal, no lugar de São Luís.
5. **Decisões:**
   - **Escopo (Guilherme, 16/12):** 1933 entra com os 8 jogos do Futebol Nacional (completude de 55%).
   - **Mudou na coleta:** 1926 (a página só traz a tabela final) e 1976 (a lista de campeões liga a página, que não existe)
     ficam só com o pódio; 1934 (1 de 7 jogos) e 1947 (26 de 29) passam ao Futebol Nacional pela D-60.
   - **Campeão:** pelas três listas, que concordam em todos os anos; 2025 (Maranhão) e 2026 (IAPE) à mão.
   - **Vice:** por duas das três fontes: VICE_PELA_WIKI (1973, 1977, 1978, 1981, 1982, 1987, 1988, 1992, 1994, 2004),
     VICE_PELA_TABELA (2010: o "Santa Quitéria" das listas é o Luminense) e VICES_MANUAIS (1934, Tupan).
   - **Identidade dos clubes:**
     - o "Esporte Clube Boa Vontade" (1980-1999) é o Lago Verde do ogol (3149, fundado em 1957), que o ogol já casa com o
       Boa Vontade da RSSSF em 2000-2004;
     - o Americano é de Bacabal (todos os cabeçalhos de 1986 a 2017); a ficha do ogol dava São Luís (`registro.FICHA_COMUM`);
     - o São José de São Luís (1972-1985) e o Nacional de São Luís (1962-1964) à parte do São José de Ribamar (2007) e do
       Nacional de Santa Inês; o Caxias (1978) não é a Caxiense;
     - mesmo clube: Tupan / Tupan SC, Fênix / Fênix FC, e os nomes partidos da página de 1993;
     - cidades de 23 clubes que só a RSSSF tem, pelos cabeçalhos e pela lista de campeões (`cidades_rsssf.csv`).
   - **Datas corrigidas** (`datas_corrigidas.csv`): 1980 e 1998 (dois jogos do confronto no mesmo dia; Futebol Nacional),
     2002 (dois jogos da 1ª fase com a data dos jogos da fase final, pela junção com o ogol; a página dá 04/07 e 21/07) e
     2022 (Futebol Nacional).
6. **O que não deu e pendências:**
   - **287 jogos sem data:** 1973, 1989 e 1990 (o Futebol Nacional não tem esses anos).
   - **Vice sem acordo:** 1927, 1928, 1930, 1938, 1940, 1941, 1944, 1946, 1953, 1955 e 1959 (edições sem jogos), e 1935.
   - **Sem cidade:** Automóvel, Commercial, Itararé, Montevidéu, Nacional FC, Syrio Brasileiro e União (só no Futebol
     Nacional de 1920-1935), Codó e Porto Franco.
   - **Sírio (1930) e Syrio Brasileiro (1933-1935):** ficam separados, sem fonte que os junte.
   - **2ª divisão, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas que não batem (145, contra 226 que batem), mais em 1989, 1993, 1999 e 2009;
   - 13 casos de clube com 2 jogos no mesmo dia (2008: 5);
   - a página de 1993, que precisou de três correções para juntar títulos, grupos e nomes partidos.
8. **Próximo campeonato:** o Sergipano (`bra-se-1`, 18º do RNF), só com o ok do Guilherme, com pesquisa e escopo antes.

## Recado de fim de coleta — bra-se-1 (Sergipano) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 103 edições (1918 a 2026, sem 1919, 1925, 1926, 1930, 1931, 1938 e 2027), 75 com jogos e 28 só com
     campeão e vice; 6.752 jogos; 55 clubes (40 novos no banco); gols com autor: 14% (2.604 de 17.967); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablessz/se{ano}.htm`; o site estava fora do ar em 22/12 e as 73 páginas vieram do
     Internet Archive, `rsssfbrasil/origem.json`); ogol (jogos de 2001 a 2026); Futebol Nacional (1918 e 1968-1971, D-60;
     as datas que faltam em 23 anos; o resumo da competição como 3ª lista); Wikipédia pt (campeão e vice).
   - **Código:** `coleta/bra-se-1/`, copiado do Maranhense. A tabela da Wikipédia tem a coluna "Final" entre o campeão e
     o vice; os anos 1943-1958 têm a divisão da capital e a do interior à parte ("Fase regional") e as finais estaduais
     ("Final"), como no Gaúcho e no Catarinense.
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 103 edições, 6.752 jogos, 40 clubes novos, nenhuma trava (aviso: 6 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-se-1` (competição nova: nome curto "Sergipano", região SE);
   - 1982 tem título dividido (`co_campeao` = Sergipe); 2000: Sergipe campeão, com nota, e sem vice;
   - os W.O. vêm como "awd" sem gols (D-59 A), 66 jogos.
5. **Decisões:**
   - **Escopo (Guilherme, 22/12):** 2000 fica com o Sergipe, com nota (a Wikipédia dá o título "sub judice" e conta
     também o Confiança).
   - **Mudou na coleta:** 1918 passa ao Futebol Nacional (D-60: 6 de 8 jogos); 1990, 1991 e 1997 ficam só com o pódio
     porque as páginas não vieram (o site fora do ar e o Internet Archive sem cópia): **baixar de novo e reimportar
     quando a RSSSF voltar**; também faltam 2005, 2007, 2010 e 2022, que o ogol cobre.
   - **Campeão:** pelas três listas; 2019 à mão (o nome da lista, "Associação Desportiva Freipaulistano", casava com a
     Associação Desportiva Confiança); 2025 (Confiança) e 2026 (Sergipe) à mão.
   - **Vice:** por duas das três fontes: VICE_PELA_WIKI (14 anos), VICE_PELA_TABELA (1969, 1999, 2001); sem vice em
     1983 (sem acordo) e 2000.
   - **Identidade dos clubes:**
     - três Olímpicos: o FC de Aracaju (1943-1992 e 2000; hoje Olímpico Pirambu, 15728, fundado em 1931), o EC de
       Itabaianinha (3372, fundado em 1958; 1993-1995 e 2002 em diante) e os dois em 1996;
     - o "Olimpico Lagartense", campeão de 1998, é o Atlético Clube Lagartense (3323);
     - o Lagarto EC (241324) até 1998 não é o Lagarto FC do ogol (39060, de 2009);
     - o São Cristóvão de Carmópolis (até 2003) à parte do São Cristóvão do ogol (15725, de 2006);
     - o ogol tem o Riachuelo FC duas vezes (3424 = 39066: CORRIGE_OGOL);
     - mesmo clube: Itabaiana Coritiba = Coritiba-SE, Boca Junior = Boca Júnior-SE, Guarani (1998) = Guarany;
     - cidades de 12 clubes que só a RSSSF tem (`cidades_rsssf.csv`).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 15): as finais de 1949, jogadas em 1950; jogos de 2015, 2017 e 2018 com a
     data de outro jogo do confronto (Futebol Nacional).
6. **O que não deu e pendências:**
   - **RSSSF fora do ar:** reconferir todas as páginas com o site; baixar 1990, 1991, 1997, 2005, 2007, 2010 e 2022.
   - **136 jogos sem data** (1972: 83, que o Futebol Nacional tem mas não casou pelos nomes).
   - **Olímpico de 1994-1995:** o cabeçalho de 1995 não dá a cidade; ficou com o de Itabaianinha (o de 1993).
   - **1954:** a página junta a final estadual (Passagem x Confiança) à final do interior.
   - **Sem cidade:** 41º Batalhão, ADM, Arauá, Brasiliense, Cantagalo e Rio Branco.
   - **2ª divisão, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (123, contra 147), mais em 1978, 1989, 2004 e 2011;
   18 casos de clube com 2 jogos no mesmo dia (2006: 8).
8. **Próximos campeonatos:** os 9 estaduais que faltam (DF, PI, ES, TO, AC, RO, RR, MS, AP) têm propostas de escopo
   feitas em 22/12, esperando o Guilherme; a construção só com a RSSSF de volta.

## Recado de fim de coleta — bra-ms-1 (Sul-Mato-Grossense) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 48 edições (1979 a 2026), 41 com jogos e 7 só com campeão e vice; 3.515 jogos; 66 clubes (43 novos no
     banco); gols com autor: 25% (2.435 de 9.860); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesfq/ms{ano}.htm`; o site estava fora do ar em 22/12 e as 41 páginas vieram do Internet
     Archive, `rsssfbrasil/origem.json`; só a `mscamp.htm` veio do site); ogol (jogos de 2008 a 2026; as edições de
     1979-2007 do ogol estão vazias); Futebol Nacional (1998, 2020 e 2023, D-60; 2025 e 2026, sem página; as datas que
     faltam em 1980; o resumo da competição como 3ª lista); Wikipédia pt (campeão e vice).
   - **Código:** `coleta/bra-ms-1/`, copiado do Sergipano. A tabela da Wikipédia vem numa linha só ("|1979||1.ª||...") com
     a edição na 2ª coluna; as páginas de 1979-2003 perderam as letras acentuadas (o caractere de substituição gravado na
     página: 88 palavras em `rsssf_ms1._ACENTOS_PERDIDOS`); os turnos com fases dentro só em 1980-1988
     (`rsssf_ms1.ANOS_TURNOS`).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 48 edições, 3.515 jogos, 43 clubes novos, nenhuma trava (aviso: 6 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-ms-1` (competição nova: nome curto "Sul-Mato-Grossense", região MS);
   - nenhum título dividido; 1987 com vice pela decisão do Guilherme (Corumbaense);
   - os W.O. e as vitórias sem placar vêm como "awd" sem gols (D-59 A), 17 jogos; 7 jogos "n/p";
   - o Operário de Dourados (`rs-mt1-operario-de-dourados`, do Mato-Grossense) e o XXI de Abril (`rs-mt1-xxi-de-abril`)
     ganham jogos de 1979 em diante.
5. **Decisões:**
   - **Escopo (Guilherme, 22/12):** vice de 1987 o Corumbaense (a final da página da RSSSF; a Wikipédia dá o Operário);
     vices de 1986 (Comercial), 1989 (Douradense), 1990 e 1991 (Sociedade Esportiva Naviraiense) só pela Wikipédia, com
     nota; 1984 só com o pódio (Corumbaense e Douradense), com nota sobre as finais anuladas pelo CND e jogadas de novo em
     julho de 1985.
   - **Mudou na coleta:** 2013 — o mata-mata da página está embaralhado (confrontos trocados, linhas coladas) e sai; as
     quartas, as semifinais e a final vêm do ogol, que bate com o Futebol Nacional nos 14 jogos.
   - **Campeão:** pelas três listas, que concordam em todos os anos; 2025 e 2026 (Operário) à mão.
   - **Vice:** por duas das três fontes; VICES_MANUAIS (1987), VICE_PELA_TABELA (2004: o "Chapadão" da Wikipédia é o SERC).
   - **Identidade dos clubes:**
     - os Operários: o de Campo Grande (3374; "Operário" sozinho, "Operário/CG") e o Operário Atlético Clube de Dourados
       ("Operário/D", "Operário(D)", "Operário AC" no Futebol Nacional), o mesmo "Operário de Dourados" do Mato-Grossense;
       ele jogou 2023 em Caarapó ("Operário/CRP", Operário Caarapoense: o clube mudou-se para Caarapó em 2021 e volta a
       Dourados em 2025, campograndenews.com.br); o ogol o tem como 110995, que vai para o código do cadastro
       (`CORRIGE_OGOL`, 2018, 2019 e 2023). Em 1999, "Sena 0-2 Operário" é o de Dourados (Futebol Nacional);
     - os Comerciais: o de Campo Grande (3200), o Clube Comercial de Ponta Porã (1982-1988) e o EC Comercial MS de Jardim
       (1998, Futebol Nacional);
     - mesmo clube: Novo = Novoperário; Nova Esperança (Jardim, 2000-2001) = CENE; Ladário FC = Ladário Pantanal =
       Pantanal FC (15593); Clube Atlético Mundo Novo (2004-2010) = URSO (3354); União = União ABC (3510); CENA = Clube
       Esportivo Nova Andradina (23002); "21 de Abril" = XXI de Abril; "Aquidauanense" de 1980 = EC Aquidauana;
     - clubes antigos à parte dos de hoje (ficha do ogol mais nova que os jogos): EC Aquidauana (1979-1988; o
       Aquidauanense é de 2001), Dourados EC (1979-1994; o Dourados AC é de 2020), SE Nova Andradina (1992-2001; o CENA é de
       2008), Mundo Novo EC (2000-2003; o URSO é de 2004), Naviraiense 1994 (o Naviraiense é de 2005), Ivinhema FC 1994,
       Ivinhema EC (1998) e Ivinhema AC (2001-2003) (o Ivinhema é de 2006), Costa Rica 1998 (o Costa Rica EC é de 2004);
     - cidades de 24 clubes, pelos cabeçalhos das páginas (`cidades_rsssf.csv`; o Três Lagoas, cuja ficha do ogol não dá a
       cidade, também).
   - **Correções nas páginas** (`rsssf_ms1.py`): 1979 (o placar invertido Atlântico 0-2 Aquidauana, pela tabela e pelo
     Futebol Nacional; duas datas quebradas); 1987-1988 (vitórias sem placar "bt", "won", "lost" como "awd"; os empates sem
     placar e os resultados com dúvida da página saem); 1996 (os jogos do Ubiratan na 2ª fase, cancelados pelo abandono do
     torneio, saem); 1999 (as datas "April 3rd:"); 2003 (o grupo de rebaixamento como torneio de rebaixamento).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 3): 2018 (Novoperário x Comercial, 24/01) e 2022 (Operário x SERC e
     União ABC x Costa Rica, 16/02), pelo Futebol Nacional.
6. **O que não deu e pendências:**
   - **RSSSF fora do ar:** reconferir todas as páginas com o site; baixar as de 2025 e 2026 (a `current.htm` liga a de
     2026) e, se existirem, as de 1986 e 1989-1991.
   - **8 jogos sem data** (1988: 6; 1997: 2), sem Futebol Nacional nesses anos.
   - **1987:** Operário x Aquidauana (vitória do Operário sem placar) no mesmo dia de Aquidauana x Douradense (a página põe
     os dois em 03/05).
   - **1988:** os empates sem placar e os 2 resultados com dúvida da página ficaram fora (a tabela da página não serve de
     conferência: outro formato).
   - **Os Ivinhemas antigos** (FC de 1994, EC de 1998, AC de 2001-2003): separados pelo nome de cada fonte, sem fonte que os
     junte ou separe com certeza.
   - **Sem cidade:** Costa Rica 1998, EASA e Giannini (1988), Ivinhema EC, Rio Pardo-MS e SE Naviraiense.
   - **Série B, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas que não batem (28, contra 185 que batem), mais em 2001 e 2012 (4 cada) e 2007 (3);
   - 1983: a fase final do 1º turno (a tabela dá ao Operário 12-4 nos gols e os jogos, 14-2; ao Taveirópolis 3-14 e 1-16);
   - 1988 (vitórias sem placar) e a 1ª fase de 1999 (sem tabela; as datas por extenso);
   - 1 caso de clube com 2 jogos no mesmo dia (1987).
8. **Próximos campeonatos:** os outros estaduais que faltam (DF, PI, ES, TO, AC, RO, RR, AP), na construção em lotes do
   Guilherme; a reconferência das páginas do Internet Archive quando a RSSSF voltar.

## Recado de fim de coleta — bra-df-1 (Brasiliense) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 71 edições (1959 a 2026, 68 anos; em 1964, 1965 e 1966 o campeonato amador é a edição "<ano> Amador"),
     58 com jogos e 13 só com campeão e vice; 4.090 jogos; 75 clubes (50 novos no banco); gols com autor: 36% (3.879 de
     10.673); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesae/df{ano}.htm`, 57 páginas, mais `dfcamp.htm` e `dftops.htm`; o site voltou no
     meio da construção e todas as páginas vieram dele, iguais às cópias do Internet Archive da pesquisa, mais a de 2026);
     ogol (jogos de 2001 a 2026; antes disso o ogol lista as edições, sem jogos); Futebol Nacional (1959, 2013, 2016 e
     2022, D-60; datas de 1999 e 2007; o resumo como 3ª lista de campeão e vice); Wikipédia pt (campeão e vice).
   - **Código:** `coleta/bra-df-1/`, copiado do Sergipano. Novidades: as edições amadoras (`edicoes.AMADORES`, temporada
     "<ano> Amador"; a lista da RSSSF marca "[amateur]"/"[professional]" e a Wikipédia, `{{efn|Amador}}`); o formato das
     páginas de 1970-1981 ("Data: 20 de julho de 1974", "Local:", "Gols: A (2) e B - C" embaixo de cada jogo,
     `rsssf_df1._ficha_pt`, com a súmula do "JOGO QUE DECIDIU O CAMPEONATO" fora); os nomes em caixa alta dessas páginas
     em caixa normal (`_sem_caixa_alta`); o título do calendário do ogol muda ("Campeonato Candango" até 2007,
     `baixar_ogol.py`).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 71 edições, 4.090 jogos, 50 clubes novos, nenhuma trava (aviso: 6 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-df-1` (competição nova: nome curto "Brasiliense", região DF);
   - as edições "1964 Amador", "1965 Amador" e "1966 Amador" (nome oficial "Campeonato Brasiliense (Amador)"), só com
     campeão e vice, ao lado das profissionais do mesmo ano (como a "1937 FMD" do Carioca);
   - 1960 sem vice (vice dividido entre Guará e Planalto, na observação);
   - os W.O. vêm como "awd" sem gols (D-59 A), 6 jogos.
5. **Decisões:**
   - **Escopo (Guilherme, 22/12):** os amadores de 1964-1966 como edições à parte, só com o pódio; vice do amador de 1964:
     Dínamo, com nota (o Futebol Nacional divide com o Nacional); 1976: Grêmio Brasiliense (Futebol Nacional e a
     classificação final da página; a Wikipédia dá o Guará); 1960: vice dividido.
   - **Mudou na construção:** 2026 pela página da RSSSF (o site voltou; o escopo previa ogol e Futebol Nacional); 2012
     inclui a Taça João Saldanha e a Taça Doutor Sócrates (decisão do 5º lugar de cada turno), que a classificação final
     da página e o Futebol Nacional contam; o artilheiro de 1964 da lista (Lula, do Guanabara, e Zezito, do Nacional) fica
     fora (`pacote.ARTILHEIRO_FORA`: são clubes do amador, e a lista não diz de qual campeonato é).
   - **Campeão:** pelas três listas; à mão 1959 (Grêmio Brasiliense: o nome da lista casava com o Brasil), 1975 (o
     Campineira, hoje Sobradinho EC), 2002 (CFZ-DF) e 2025-2026 (a lista vai até 2024).
   - **Vice:** VICE_PELA_WIKI (1975, 1977, 1978, 1984 e 1988: Wikipédia e Futebol Nacional), VICE_PELA_TABELA (2007: o
     Esportivo é o Botafogo-DF do ogol), VICES_MANUAIS (1976) e SEM_VICE (1960).
   - **Identidade dos clubes:**
     - o Grêmio Esportivo Brasiliense (Núcleo Bandeirante, 1959-1977) à parte do Brasiliense FC (2617, de 2000);
     - o Pioneira FC (1974) é o Taguatinga EC (17769); o Campineira (1975) é o Sobradinho EC (3481, de 1975); o Sobradinho
       EC de 1961 e o "AE Taguatinga" do Futebol Nacional de 1959 são outros clubes;
     - a Associação Desportiva Bandeirante (3136, de 1975) é a "Desportiva Bandeirante" de 1977-1980, o "Comercial" (AD
       Comercial, Núcleo Bandeirante) de 1994-1997 e o "Bandeirante" de 2000-2005; o Comercial de Planaltina (1980) à
       parte;
     - o GE Tiradentes é o Tiradentes-DF do cadastro (20112, Séries B e C; `DE_OUTRAS_COLETAS`), com o "Flamengo" de 1996
       (Flamengo Esportivo Tiradentes);
     - 1976: o Humaitá virou Guará EC e o Flamengo (Cruzeiro) virou Cruzeiro no 3º turno (página); os dois à parte do CR
       Guará e do Cruzeiro FC (36589); o Flamengo de Taguatinga (1966-1967) também à parte;
     - o Botafogo Sobradinho (1996-1998) à parte do Botafogo-DF (3272, de 2004), que é o "Esportivo" de 2007-2008;
     - o ogol tem o Unaí EC duas vezes (3508 "Paracatu" = 64527, as duas fichas de 05/06/1966; `CORRIGE_OGOL`): Unaí EC,
       Paracatu FC (2015-2019) e Unaí de novo são um clube só, como dizem as páginas de 2014 e 2020;
     - o CFZ de Brasília é o "Candango EC" do cadastro comum (3191: a ficha do ogol já tem o nome novo);
     - 1995: a página dá o mesmo clube dos dois lados em dois jogos; o adversário é o Guará nos dois (`rsssf_df1._POR_PAGINA`);
     - cidades de 27 clubes que só a RSSSF (ou o Futebol Nacional) tem, pelos cabeçalhos das páginas (`cidades_rsssf.csv`).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 9): 1999 (duas rodadas com a mesma data na página; Futebol Nacional) e
     2007 (o ogol dá a data da rodada anterior; a página e o Futebol Nacional dão 21/04).
6. **O que não deu e pendências:**
   - **2001:** o ogol tem o "AD Guará" (73490, ficha sem fundação) no lugar do CR Guará; a página não traz a lista de
     participantes. Ficou o do ogol; a conferir.
   - **Ceilandense:** o ogol junta o "Atlético Ceilandense" (Sociedade Atlético Ceilandense, 2012-2015) e o Ceilandense
     (SE Ceilandense, 1994-1999, 2020 e 2024) no mesmo código (3184); ficou junto, a conferir.
   - **Unaí:** o SE Unaí Itapuã (2003-2008) e o Unaí EC (2014-2022) ficaram no mesmo código do ogol (64527); o Itapuã de
     1998 à parte, sem fonte que o junte.
   - **2015:** Ceilândia 3-0 Unaí EC (25/01) só no ogol; o Futebol Nacional dá W.O. (o Paracatu ficou com menos jogadores
     aos 2 minutos). Ficou o 3-0 do ogol.
   - **12 jogos sem data:** 1959 (6, também sem data no Futebol Nacional) e 1997 (6; o Futebol Nacional não tem o ano).
   - **Sem cidade:** Brasil-DF, Brasília (T) e Brasília Palace (só no Futebol Nacional de 1959), Dínamo-DF e Vila Matias
     (só no pódio dos amadores) e Itapuã.
   - **2ª divisão, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (48, contra 139 que batem), mais em 1982, 1984, 1989 e
   2012; as fases das páginas de 1975-1981 (os turnos e a decisão do campeonato, `rsssf_df1.FIM_DOS_TURNOS`); 1974 e
   1976, em que a federação tirou pontos do CEUB (1976: o CEUB vai para o fim da classificação, `NO_FIM`).
8. **Próximos campeonatos:** o Piauiense (`bra-pi-1`, 20º do RNF) e os outros estaduais que faltam, com o escopo de cada
   um esperando o Guilherme.

## Recado de fim de coleta — bra-rr-1 (Roraimense) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 73 edições (1946, 1948-1956, 1960-1965, 1967-1970 e 1974-2026), 44 com jogos e 29 só com campeão e vice;
     1.000 jogos; 15 clubes (6 novos no banco); gols com autor: 49% (1.779 de 3.641); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesr/rr{ano}.htm` e `rr199597.htm`, 38 páginas, mais `rrcamp.htm` e `rrtops.htm`; o site
     não respondeu em 22/12 e todas vieram do Internet Archive, as mesmas cópias da pesquisa, `rsssfbrasil/origem.json`);
     ogol (jogos de 2008 a 2026; as edições de 1960-2007 do ogol estão vazias); Futebol Nacional (1983 e 1984, sem página;
     1954, 2021 e 2024, D-60; 2023, 2025 e 2026, sem página; o resumo da competição como 3ª lista); Wikipédia pt (campeão e
     vice, seção "O Estadual").
   - **Código:** `coleta/bra-rr-1/`, copiado do Sergipano. Novidades: a `rr199597.htm` traz 1995, 1996 e 1997 (cada
     temporada lê o seu pedaço, `rsssf_rr1._texto`; 1997 vem da `rr1997.htm`); os dois turnos ("FIRST STAGE" / "SECOND
     STAGE", com fases, semifinal e final dentro) em 2000 e de 2005 a 2022 (`rsssf_rr1.ANOS_TURNOS`, com a final do
     campeonato em `FIM_DOS_TURNOS` como regex: "LEAGUE FINALS:", "FINAL STAGE:", "FINAL PLAYOFF:", "Final"); 1997 por
     função própria (`_turnos_1997`); os acentos perdidos das páginas de 2000-2007 (`_ACENTOS_PERDIDOS`); a lista de
     artilheiros com o empate nas linhas de baixo, sem os gols (`pacote.artilheiros`).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 73 edições, 1.000 jogos, 6 clubes novos, nenhuma trava (aviso: 1 clube sem cidade, o São
   Paulo-RR, só no pódio de 1955).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-rr-1` (competição nova: nome curto "Roraimense", região RR);
   - nenhum título dividido; 29 edições só com campeão e vice (21 delas sem vice);
   - os W.O. vêm como "awd" sem gols (D-59 A), 6 jogos;
   - o River-RR (15722, ogol) entra no cadastro comum por esta coleta.
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** 1946 entra com nota; 1957, 1958, 1972 e o amador de 1995 ficam de
     fora; 1989 e 1994 só com o pódio; 1976 Atlético Roraima, com nota (a Wikipédia dá o Baré).
   - **Mudou na construção:** 2023, 2025 e 2026 pelo Futebol Nacional (o escopo previa a página da RSSSF ou o ogol; as
     páginas não vieram e o calendário do ogol de 2023 não separa os dois turnos); o 1999 da página tem o 3-3 da final já
     com a prorrogação (o 1-1 não se soma, pela Wikipédia e pelo Futebol Nacional); o jogo GAS 2-1 Rio Negro de 2020
     (interrompido em 14/03 e concluído em 05/11) fica uma vez só, em 14/03 (`OGOL_IGNORAR`).
   - **Campeão:** pelas três listas; à mão 1954 e 1967 (Baré, Wikipédia e Futebol Nacional) e 2025-2026 (GAS; a lista da
     RSSSF vai até 2024); o 1995 "doubtful" da lista (River, amador) sai.
   - **Vice:** por duas das três fontes; VICE_PELA_WIKI (1986: Náutico, sem final), VICES_MANUAIS (2003: Baré, Wikipédia e
     Futebol Nacional, contra a final da página), SEM_VICE (1954, 1974 e 1985).
   - **Decisão nova, pela recomendação mais conservadora:** 2003 — a Wikipédia (final 4-1 contra o Baré) e o Futebol
     Nacional dão o Baré de vice, mas a página da RSSSF põe o São Raimundo na final (4-1) e o Baré em 3º na 2ª fase.
     Ficou a regra das duas das três (o Baré), com nota; **o Guilherme pode preferir o São Raimundo (o finalista da
     página) ou deixar sem vice**.
   - **Identidade dos clubes:**
     - "Roraima" é o Atlético Roraima (3440); "Sampaio", "Grêmio", "Gremio (GAS)" e "Grêmio Sampaio" são o GAS (15721);
     - o River Esporte Clube (15722, fundado em 1973) desde 1974 ("RÍVER Esporte Clube" no cabeçalho);
     - só pela RSSSF, com código `rs-rr1-`: Flamengo (1961), Operário (1953-1954), Rio Branco (1952-1961, campeão de 1952),
       São Francisco (1974-1978, campeão de 1974) e São Paulo (vice de 1955); nenhum casado com os homônimos de outros
       estados (Flamengo-RJ, Rio Branco-AC, São Paulo FC...);
     - cidades de 4 deles pelas páginas (`cidades_rsssf.csv`: todos de Boa Vista).
   - **Datas corrigidas:** nenhuma (`datas_corrigidas.csv` não foi preciso); 1961: "[unknown dates]" vira "[unknown]" (os 17
     jogos sem data ficavam com a de 04/06, do 1º jogo).
6. **O que não deu e pendências:**
   - **RSSSF fora do ar:** reconferir todas as páginas com o site; baixar a de 2026 (a `current.htm` a liga), a de 2025 (a
     página de 2024 a liga) e, se existir, a de 2023 (a lista a liga; o Internet Archive só tem um 404, de 2023).
   - **Cidade do GAS e do Náutico:** o cadastro comum (e o ogol) dá Caracaraí aos dois, mas eles são de Boa Vista; só
     fizeram parcerias com Caracaraí (Náutico 2012-2016, GAS 2018-2023, pela Wikipédia; a RSSSF diz que o Náutico "se
     mudou"). A cidade única fica errada para os jogos antigos: **a decidir pelo Guilherme** (não mexi no cadastro).
   - **2003:** o vice (ver o item 5).
   - **1999:** a final de volta é de 27/06 na página e de 09/07 no Futebol Nacional (ficou a da página).
   - **30 jogos sem data:** 1961 (17), 1974 (7, a página só traz os jogos do campeão), 1984 (3), 1978, 1981 e 1983 (1 cada).
   - **Sem cidade:** São Paulo-RR (só no pódio de 1955).
   - **2ª divisão, Torneio Início, turnos e a seletiva da Série D:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (16, contra 75 que batem): 1986 (a página diz que faltam
   resultados), 1999, 2000, 2006 e 2012 (W.O. sem gols), 2004 e 2005 (gols e vitórias da tabela diferentes dos jogos); as fases dos anos
   de turnos (2000 e 2005-2022) e de 1978, 1981 e 1997; o 1974 (jogos do campeão sem data e sem fase).
8. **Próximos campeonatos:** os outros estaduais que faltam (PI, ES, TO, AC, RO, AP), na construção em lotes do Guilherme;
   a reconferência das páginas do Internet Archive quando a RSSSF voltar.

## Recado de fim de coleta — bra-ro-1 (Rondoniense) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 82 edições (1945 a 2026; 1945-1990 é a era amadora), 49 com jogos e 33 só com campeão e vice; 2.097
     jogos; 67 clubes (49 novos no banco); gols com autor: 34% (1.997 de 5.820); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesr/ro{ano}.htm`, 44 páginas, mais `rocamp.htm` e `rotops.htm`; o site parou de
     responder no começo da construção e voltou depois: as páginas vieram dele, menos a `ro1998.htm` e a `ro1999.htm`, que
     no site são o "Rondônia - Feminino" (atualizado em 15/09/2024) e ficam com as cópias antigas do masculino, do Internet
     Archive, `rsssfbrasil/origem.json`); ogol (jogos de 1991 e de 2007 a 2026; 2002-2004 só as finais; as edições
     amadoras do ogol estão vazias); Futebol Nacional (1982-1984 e 1987, sem página; 2023, D-60; 2025, sem página; as
     datas que faltam em 1999 e 2000; o resumo como 3ª lista); Wikipédia pt (campeão e vice).
   - **Código:** `coleta/bra-ro-1/`, copiado do Sul-Mato-Grossense. A tabela da Wikipédia tem duas partes (a "Fase amadora",
     com a liga de cada linha: em 1982, 1984 e 1985 vale a do estadual, "T.E.R."/"C.E.R.", e não a do Campeonato Municipal
     de Porto Velho; a "Fase profissional", com a coluna "Final" entre o campeão e o vice: `importar.campeoes`); as
     vitórias sem placar ("bt", "[Ferroviário won]") como "awd" com o vencedor na nota; as observações da era amadora em
     todas as edições de 1945 a 1990 (`importar.OBS_EDICAO`).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 82 edições, 2.097 jogos, 49 clubes novos, nenhuma trava (aviso: 10 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-ro-1` (competição nova: nome curto "Rondoniense", região RO);
   - 1945-1990: era amadora (observação da competição e de cada edição); 33 edições só com o campeão, sem vice (nenhuma
     com duas fontes que concordem); 1946 e 1955 também sem vice;
   - 1987 só com o Ferroviário (decisão do Guilherme; nota sobre o São Paulo de Ji-Paraná); 1988 e 1990 com o campeão
     pela Wikipédia e pelo Futebol Nacional (a RSSSF diz "not disputed");
   - os W.O. e as vitórias sem placar vêm como "awd" sem gols (D-59 A), 48 jogos; 2 jogos "n/p";
   - 1998 com 2 pontos por vitória (a página: "2 points for win").
5. **Decisões:**
   - **Escopo (Guilherme, 22/12):** 1945-2026 com a liga de Porto Velho e 1988/1990; o Torneio Territorial fora; 1987 só
     o Ferroviário; 1987 com os 9 jogos do Futebol Nacional.
   - **Mudou na construção:** 2024 e 2026 pelas páginas da RSSSF (o site voltou; o escopo previa o Futebol Nacional);
     2023 continua pelo Futebol Nacional (a página do site, de 13/03/2023, tem 12 dos 36 jogos); 1985: o Flamengo 1-1
     Vera Cruz que o Vera Cruz abandonou e a federação deu ao Flamengo entra como vitória sem gols (a tabela da página conta
     a vitória; o placar de campo vai na nota); 1954: o "Ferroviário x Ipiranga" que a própria página dá como dúvida
     ("Ipiranga most likely won") fica de fora; 1995: os jogos da SE Rondoniense, desclassificada e com todos os jogos
     anulados, ficam de fora (`importar.RSSSF_FORA`).
   - **Campeão:** pelas três listas; à mão 1987 (Ferroviário), 1988 (Paulistano), 1990 (Ferroviário), 2025 e 2026 (a
     lista vai até 2024).
   - **Vice:** por duas das três fontes; VICE_PELA_WIKI (1992 Grêmio e 1993 Porto Velho FC: Wikipédia e Futebol Nacional;
     1996 Cruzeiro: Wikipédia e a classificação final da página), VICES_MANUAIS (1985 Ferroviário: Futebol Nacional e a
     classificação final da página) e SEM_VICE (1946: Wikipédia Operário x tabela Nacional; 1955: só a tabela).
   - **Identidade dos clubes:**
     - os Ariquemes: a Sociedade Esportiva Ariquemes (214025, do cadastro comum, `DE_OUTRAS_COLETAS`) em 1992-1995, 2000
       e 2001 (campeã de 1993 e 1994); o Ariquemes Atlético Clube em 1996 (o "Ariquemes AC" do Futebol Nacional); o
       Ariquemes FC (11647, de 23/10/1996) de 2008 em diante;
     - 1991: o ogol põe o Vilhenense Esportivo Clube (223977, de 2017) e o Colorado-RO (102879, de Colorado do Oeste, de
       2013); a página dá o Clube Atlético Vilhenense e o Esporte Clube Colorado, de Pimenta Bueno (`CORRIGE_OGOL`);
     - o Porto Velho Futebol Clube (1993-2000, vice de 1993) à parte do Porto Velho EC (234449, de 2018; "Porto Velho" e
       "Gazin Porto Velho" no Futebol Nacional e na página de 2024, o mesmo clube);
     - o Jaru Futebol Clube (1993, 1995 e 1999) à parte da AD Jaruense (9780, de 07/09/1995);
     - os Grêmios: o Grêmio Recreativo de Pimenta Bueno (1985; o "Grêmio" do Futebol Nacional de 1984) e o Grêmio
       Recreativo e Esportivo de Espigão do Oeste (1992-2000);
     - o Ajax de Vilhena (2000-2001) à parte do "Ajax" do Futebol Nacional de 1982 (sem cidade);
     - mesmo clube: Real Desportivo Ariquemes = Real Ariquemes (62320); Ypiranga = Ipiranga; VEC = Vilhena (3535); Genus
       Rondoniense = Genus (3256); Ulbra = Ulbra-RO (13251); Shallon = Shallom (3479); Morumbi = Armazém Morumbi (76231);
       Barcelona de Vilhena = Barcelona-RO (209129); Palmares = Palmares-RO (20700, `DE_OUTRAS_COLETAS`);
     - os clubes de Porto Velho da era amadora (Ypiranga, Botafogo, Vasco da Gama, São Domingos, Nacional, União, Mixto,
       EC Rondônia, Bancrévea, Independência, Agronômico) entram só pela RSSSF, com "-RO" quando o nome já existe; o
       Ferroviário (213626), o Moto Clube (37912), o Flamengo (213774) e o Cruzeiro (3216) pelas fichas do ogol;
     - cidades de 28 clubes que só a RSSSF tem, pelos cabeçalhos e pela frase "all teams from Porto Velho" das páginas
       (`cidades_rsssf.csv`); a cidade de 3 fichas novas do ogol corrigida para o nome do município
       (`clubes_ro1.FICHA_CORRIGIDA`: Porto Velho, Colorado do Oeste, Guajará-Mirim).
   - **Correções nas páginas** (`rsssf_ro1.py`): 1951, 1976 e 1985 ("bt" sem placar); 1954 ("[X won]"); 1975 (o jogo
     anulado de 21/05 e o W.O. anulado depois, de 01/10, saem; "(rematch)" no nome); 1976 (os desempates de grupo dentro
     dos grupos; as finais de cada turno com o turno no título; o jogo anulado de 24/06; a 2ª final do 2º turno sem data);
     1998 (as datas "April 19th:"); 2000 (as rodadas com várias datas ficam sem data; o Futebol Nacional completa 21); as
     fases de 1955, 1975, 1976, 1992, 1993, 1998, 2004, 2022, 2024 e 2026 em `FASE_ANO`; 7 palavras sem acento.
   - **ogol ignorado** (`importar.OGOL_IGNORAR`): as finais de 2002 e 2004 (o calendário só tem as finais e elas casavam
     com jogos da fase anterior) e o Genus 2-2 Rondoniense com a data de 23/02/2016 (é o de 23/06).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 3): 1999 (a 2ª semifinal, 17/10) e 2018 (Rondoniense x Ji-Paraná, 14/04;
     Guajará x Vilhenense, 21/04), pelo Futebol Nacional.
6. **O que não deu e pendências:**
   - **2000:** 29 jogos sem data (a página dá várias datas por rodada; o Futebol Nacional não tem esses placares);
   - **outros 6 jogos sem data:** 1973 (a final), 1976 (a 2ª final do 2º turno), 1984 (3) e 1987 (1), sem data também no
     Futebol Nacional;
   - **1 caso de clube com 2 jogos no mesmo dia:** Genus em 17/05/2003 (sem Futebol Nacional nesse ano);
   - **RSSSF:** a `ro1998.htm` e a `ro1999.htm` do site são o feminino (o masculino só no Internet Archive); 2025 sem
     página (404);
   - **a revisar:** o Jaru FC x Jaruense (fundado em 07/09/1995, no meio do campeonato de 1995); os dois Grêmios (Pimenta
     Bueno e Espigão do Oeste) e o "Grêmio" de 1984; o "Ajax" de 1982; o Rio Branco (265780, sem fundação na ficha) de
     1982-1991; o Real Desportivo x Real Ariquemes (a Wikipédia liga dois artigos);
   - **sem cidade:** os clubes só do Futebol Nacional de 1982-1984 (Ajax, América (GM), Canarinho, Comercial (V), GESA,
     Municipal, Operário FC, Pérola do Mamoré, Ypiranga (JP)) e o Paulistano (só no pódio de 1988);
   - **2ª divisão, Torneio Territorial, Torneio Início e taças:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:**
   - as tabelas que não batem (42, contra 104 que batem), mais em 1985 (5), 1975 e 2012 (3 cada);
   - 1975 e 1976 (turnos, W.O., jogos anulados e clubes expulsos; tabelas da página que não fecham) e o jogo de 15/12/1976
     (Ferroviário 1-2 Ipiranga), que a tabela do 3º turno não conta;
   - 2020 (as tabelas contam os W.O. como 3-0);
   - 1991 (as fichas do ogol trocadas pelo CORRIGE_OGOL).
8. **Próximos campeonatos:** os outros estaduais que faltam (PI, ES, TO, AC, RR, AP), na construção em lotes do
   Guilherme.

## Recado de fim de coleta — bra-ac-1 (Acreano) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12.

1. **O que foi feito:**
   - **Números:** 98 edições (1919 a 2026, 96 anos; 1962 em duas edições, "1962 Territorial" e "1962 Estadual"; 1919-1988
     é a era amadora), 56 com jogos e 42 só com campeão e vice; 1.764 jogos; 38 clubes (26 novos no banco); gols com
     autor: 40% (2.395 de 6.043); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesae/ac{ano}.htm`, 51 páginas, mais `accamp.htm` e `actops.htm`; o site caiu e voltou
     várias vezes em 22/12: a lista, os artilheiros e as páginas de 1921, 1930, 1946-1949, 1951, 1957 e 2026 vieram dele,
     e as de 1973, 1976, 1978, 1980, 1984 e 1988-2024, 42, são as cópias do Internet Archive, `rsssfbrasil/origem.json`; a
     de 1992 é a captura de 07/12/2023, porque a mais nova é a tela "Bot Verification"); ogol (jogos de 2002 a 2026; o
     calendário de 2001 não é o do campeonato e fica de fora, `importar.OGOL_FORA`; antes disso as edições do ogol estão
     vazias); Futebol Nacional (1919, 1920, 1950, 1958 e 2025, sem página; 1978, 1993, 2009, 2016, 2022 e 2024, D-60; as
     datas que faltam em 1946, 1997 e 1999; o resumo como 3ª lista de campeão e vice); Wikipédia pt (campeão e vice,
     artigo "Campeonato Acriano de Futebol").
   - **Código:** `coleta/bra-ac-1/`, copiado do Rondoniense. Novidades: as duas edições de 1962 (`edicoes.DOIS_EM_1962`,
     só com o pódio; a lista da RSSSF dá o campeão do Estado na linha recuada de baixo e a Wikipédia escreve
     "1962<br>Território" e "1962<br>Estado"); a tabela da Wikipédia com o placar da final entre o campeão e o vice
     (`importar.campeoes`); o nome oficial "Campeonato Riobranquense" em 1919 e 1920; a data com a hora na frente do jogo
     ("07/07/2021  19h00", `rsssf_ac1._data_e_hora`); os turnos com final própria em 1984, 1994, 1995, 1996 e 2006
     (`rsssf_ac1.ANOS_TURNOS`); os pênaltis do ogol escritos "1-0 (4-2 Pen.)" (2021).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 98 edições, 1.764 jogos, 26 clubes novos, nenhuma trava (aviso: 3 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-ac-1` (competição nova: nome curto "Acreano", região AC);
   - as edições "1962 Territorial" e "1962 Estadual" (o mesmo ano, as duas só com campeão e vice), como as duas ligas do
     Paulista de 1913-1926;
   - 1919 e 1920 com o nome oficial "Campeonato Riobranquense" (observação: o Futebol Nacional não os considera
     oficiais);
   - 42 edições só com campeão e vice (5 delas sem vice: 1940, 1941 e 1943-1945); 1958 com o vice (Rio Branco) fora dos
     4 jogos;
   - os W.O. vêm como "awd" sem gols (D-59 A), 4 jogos; 14 jogos "n/p" (1951: o 2º turno cancelado);
   - 3 clubes novos pelo ogol (Santa Cruz-AC, campeão de 2026; Alto Acre; Amax) e 23 só pela RSSSF (`rs-ac1-`).
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** 1919 e 1920 entram, com nota; 1929 fica de fora; 1919, 1920 e
     1958 com os 4 a 6 jogos do Futebol Nacional; 1978 Juventus, com nota; 1962 em duas edições.
   - **Mudou na construção:** 2026 pela página da RSSSF (o site a deu às 10:47; o escopo previa o Futebol Nacional); 1978
     pelo Futebol Nacional (D-60: a página tem 1 jogo e ele 2; o escopo dava a página); o 3º lugar de 2026 (Galvez 3-1
     Humaitá, 21/03) só no ogol entra como "Disputa do 3º lugar"; o calendário do ogol de 2001 fica de fora (11 dos 33
     placares diferentes da página e do Futebol Nacional e 16 jogos que só ele tem).
   - **Campeão:** pelas três listas; à mão 2025 (Independência) e 2026 (Santa Cruz) (a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes; VICE_PELA_WIKI em 1919 (Ypiranga), 1946 (América: Wikipédia e a tabela da página),
     1957 (Independência), 1992 (Independência) e 2022 (São Francisco); VICES_MANUAIS em 1958 (Rio Branco); 1930 A.A.
     Acreana (Wikipédia e a página; o Futebol Nacional inverte campeão e vice); 1951 Independência (o Futebol Nacional
     divide o vice com o Boulevard).
   - **Placares** (`placares_corrigidos.csv`, 2): 1951 Rio Branco 6-0 Imperial (a página dá 2-0; com o 6-0 do Futebol
     Nacional a tabela fecha); 1957 Rio Branco 1-0 Independência de 21/07 anulado e os pontos dados ao Independência
     (vitória sem gols, como o W.O.).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 2): as 2ªs semifinais de 2010 (23/05, página e Futebol Nacional; o ogol
     dá 16/05).
   - **Correções nas páginas** (`rsssf_ac1.py`): 1921 (o Torneio Início e o amistoso saem); 1946 ("[Sep ?]"); 1949, 1978 e
     1988 (o único jogo, sem data, e o travessão perdido do placar); 1951 (os "n/p" sem data); 1957 (a decisão de 29/09
     sobre o jogo de 21/07 vira nota; o Independência 1-0 Atlético sem data); 1984 ("[Aug 12" sem o colchete); 1992 (", em
     Senador Guiomard" no fim do jogo); 1995 (os títulos dos turnos); 1997 (o W.O. do Vasco lido como 0-0); 2005 ("[Jub
     26]"); 2008 (a tabela do 2º turno antes dos jogos); 2010 (a 2ª final é contra o Náuas, não o Juventus); "Final Table"
     como título de tabela; as grafias "HUmaitá", "Andriá" e "Nauás" (2010 e 2023); os acentos perdidos das cópias do
     Internet Archive (nomes de clubes e os jogadores de grafia sem dúvida).
   - **ogol ignorado** (`importar.OGOL_IGNORAR`): o Rio Branco 1-1 Náuas de 2010 com a data da 1ª final (é o de 06/06).
   - **Identidade dos clubes:**
     - os clubes de Rio Branco da era amadora só pela RSSSF (`rs-ac1-`, com "-AC" quando o nome já existe): Ypiranga
       (1919-1950), Acreano SC (1919-1921), AA Acreana e AA Militar (1930), Militar FBC (vice de 1938, à parte da AA
       Militar: o Futebol Nacional usa outro nome), América, Comercial, Duque de Caxias (campeão de 1942), Fortaleza, Vila
       Ivonete, Satélite, Boulevard, Imperial, Botafogo, União, Veteranos, Floresta, Internacional, Alvorada, Amapá, Grêmio
       Sampaio (campeão de 1967) e Catuaba (1920, só no Futebol Nacional);
     - o Grêmio Esportivo Acreano, de Sena Madureira ("Grêmio" em 1994-1996);
     - "Atlético" é o Atlético Acreano (3121, de 1952); "S Guiomar", "Senador Guiomar" e "Adesg" são a ADESG (3085); "P. de
       Castro" é o Plácido de Castro; o Atlético Clube Juventus (3320) não se mistura com o Atlético Acreano;
     - as fichas do ogol têm fundação anterior aos primeiros jogos de cada clube (Independência 1946, Vasco 1952, Juventus
       1966, Andirá 1964, São Francisco 1967, ADESG 1982);
     - cidades de 20 clubes que só a RSSSF tem, pelas frases "all from Rio Branco" das páginas, pelo cabeçalho de 1994 e
       1996 e pela lista de campeões (`cidades_rsssf.csv`).
6. **O que não deu e pendências:**
   - **RSSSF fora do ar:** reconferir as 42 páginas do Internet Archive com o site (as de 2000-2009 perderam os acentos:
     ficam, com "?" no lugar da letra perdida, "Piti?", "Tat?", "Bab?", "Van?lson", "Valcl?cio", "M?ssimo", "W?nderson" e
     "Juscel?neo" nos autores dos gols); 2025 sem página (404).
   - **1957:** o jogo final de 24/11 (Independência 0-0 Rio Branco), que os jornais contam e a revista da federação não,
     entra; o título fica com o Rio Branco (as três listas).
   - **1976:** o Juventus 1-1 Rio Branco de 28/09 ("[awd 1-0?]" na página) a tabela conta como vitória do Juventus; ficou o
     empate.
   - **2021:** a 2ª final só pelo ogol (a página escreve "Ida" no lugar do placar), Rio Branco 1-0 Humaitá, 4-2 nos pênaltis.
   - **32 jogos sem data:** 1951 (os 13 "n/p"), 1994 (10; só a campanha do Rio Branco, sem datas), 1984 (4), 1949, 1957,
     1958, 1978 e 1988 (1 cada), sem data também no Futebol Nacional.
   - **Sem cidade:** Catuaba (só no Futebol Nacional de 1920), Comercial-AC e Militar FBC (só no pódio).
   - **2ª divisão, Torneio Início e taças/turnos:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (11, contra 102 que batem): 1976 (3), 2012 (3, erro da
   tabela), 2004 (2, erro da tabela), 1957, 1996 e 2001; as fases dos anos de turnos (1984, 1994-1996, 2006) e de 2001 (o
   desempate do 1º turno e a decisão em dois jogos, decidida pela campanha); 1992 e 1994 (só a campanha do Rio Branco).
8. **Próximos campeonatos:** os outros estaduais que faltam (PI, ES, TO, AP), na construção em lotes do Guilherme; a
   reconferência das páginas do Internet Archive quando a RSSSF voltar.

## Recado de fim de coleta — bra-pi-1 (Piauiense) — 22/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12 (com as recomendações).

1. **O que foi feito:**
   - **Números:** 128 edições (1916 a 2026: as 86 da Federação, 1941-2026, e as 42 das ligas de cidade de 1916-1940, uma
     por liga), 58 com jogos e 70 só com campeão e vice (as 42 ligas e 28 da Federação); 3.649 jogos; 39 clubes (25 novos
     no banco); gols com autor: 22% (2.198 de 9.995); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesfq/pi{ano}.htm`, 56 páginas, mais `picamp.htm` e `pitops.htm`; o site não respondeu
     em 22/12 e as páginas de ano são as cópias do Internet Archive que a pesquisa do escopo baixou; a `pitops.htm` veio do
     Internet Archive na construção; a `picamp.htm` é a do site, baixada pela pesquisa antes da queda;
     `rsssfbrasil/origem.json`); ogol (jogos de 2000 a 2026; 2025 e 2026 só nele); Futebol Nacional (1950, sem página;
     1978, 1980 e 2022, D-60; as datas que faltam; o resumo e as listas das ligas como 3ª lista); Wikipédia pt (campeão e
     vice).
   - **Código:** `coleta/bra-pi-1/`, copiado do Rondoniense. Novidades: as ligas de cidade (`edicoes.LIGAS`, temporada
     "<ano> <sigla>", nome oficial "Campeonato Piauiense (<sigla>)", com a liga e a cidade na observação); a lista de
     campeões em duas colunas até 1940, Parnaíba e Teresina, com a liga pela nota "[1]"-"[7]" (`importar.campeoes`); a
     tabela da Wikipédia com "rowspan" nos anos de duas ligas, cada linha ligada à liga pelo campeão (`_celulas_wiki`); o
     "4 de Julho" das páginas lido como "Quatro de Julho" (o nome que começa por número não era lido nas tabelas nem com a
     data na frente); "[unknown dates]" como data desconhecida; os turnos com fases dentro em 1964, 1965, 1975-2006, 2009 e
     2011 (`rsssf_pi1.ANOS_TURNOS`; "First Round" também abre turno; "Championship Finals" fecha).
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 128 edições, 3.649 jogos, 25 clubes novos, nenhuma trava (aviso: 2 clubes sem cidade, o
   Sírio-Brasileiro e o Teresinense, só no pódio de 1952 e no Futebol Nacional de 1950).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-pi-1` (competição nova: nome curto "Piauiense", região PI);
   - as 42 edições das ligas de 1916-1940 ("1916 LSP" ... "1940 LTET"; nome oficial "Campeonato Piauiense (LSP)" etc.),
     só com o campeão, duas no mesmo ano em 18 anos (como as ligas do Paulista de 1913-1926 e os amadores do Brasiliense);
   - 1975: título dividido (Tiradentes em `campeao`, River em `co_campeao`), sem vice;
   - 47 edições sem vice (as 42 ligas, 1943, 1945, 1947, 1969 e 1975);
   - os W.O. vêm como "awd" sem gols (D-59 A), 20 jogos (14 do Ferroviário em 2023, que desistiu antes do campeonato: o
     TJD mandou dar W.O. nos jogos dele); 3 jogos "abd" e 1 "n/p".
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** as ligas de 1916-1940 entram, uma edição por liga; 1936 de
     Parnaíba (Paysandu) fora; 1943 Flamengo, com nota, sem os jogos do torneio do Futebol Nacional; 1982, 1918 LSP e 1925
     LPST só com o pódio.
   - **Decisão nova, pela recomendação mais conservadora:** a sigla da liga vai em todas as 42 temporadas das ligas, também
     nos anos de uma liga só (1916, 1917, 1920, 1923, 1932-1934 e 1936): um "1920" sozinho pareceria o estadual da
     Federação. **O Guilherme pode preferir o ano sozinho nesses anos, como no Paulista.** As siglas são as da lista da
     RSSSF (1918 de Teresina: "DPET"; o Futebol Nacional escreve "DPST"); 1922 de Parnaíba, sem a nota na lista, é a LSP
     (Futebol Nacional).
   - **Mudou na construção:** 2025 e 2026 pelo ogol (o escopo previa baixar as páginas quando o site voltasse; ele não
     voltou, e o Internet Archive não tem cópia; o Futebol Nacional tem os mesmos 38 e 34 jogos); o Timon (2020) é de
     Teresina pela ficha do ogol (104536) e pelo cabeçalho da página (o escopo o supunha de Timon-MA); o Paysandu de
     Parnaíba tem ficha no ogol (62016, de 1928; o escopo o punha fora do cadastro).
   - **Campeão:** pelas três listas; à mão 2025 e 2026 (Piauí; a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes; VICE_PELA_WIKI (1960 Piauí, 1974 River e 1976 Parnahyba: Wikipédia e Futebol
     Nacional; o 2º da soma dos jogos era outro); SEM_VICE (1975); nas edições sem jogos, só onde a Wikipédia e o Futebol
     Nacional dão o mesmo.
   - **Identidade dos clubes:**
     - o Parnahyba SC (1913) é o Parnaíba do ogol (3384): "Parnaíba Sport Club" nas páginas de 1973-2002 e "Parnaíba
       Esporte Clube" nos cabeçalhos de 1974 e 1975; os títulos de 1916-1940 (LSP e LPET) são dele;
     - o EC Flamengo de Teresina (campeão de 1939 da LPST) é o Flamengo-PI (3244);
     - o Paysandu EC de Parnaíba é o 62016 do ogol, com o nome "Paysandu-PI" (`clubes_pi1.MANUAL_NOVO`: o ogol dava
       "Paysandu EC-PI");
     - o Ferroviário Atlético Clube de Parnaíba de 1964-1965 é o Ferroviário-PI do ogol (112470, de 1946), o de 2023;
     - só pela RSSSF (`rs-pi1-`): de Teresina, o Botafogo EC (o de 1934-1977, "Botafogo-PI"), o Artístico FC, o Auto
       Esporte (o "Auto Esporte-PI" do banco), o Militar, o Theresinense (FC em 1919 e AC em 1922: um clube só, como na
       contagem de títulos da RSSSF), o Tiradentes AC (1924-1928; não é a SE Tiradentes, de 1959), o Palmeiras
       ("Palmeiras-PI"), o Rio Negro, o Santa Cruz e o Cruzeiro; de Parnaíba, o Belga, o International, o Piauhy (não é o
       Piauí EC, de 1948) e o Artístico, o Fluminense e o Flamengo "(Parnaíba)", à parte dos de Teresina; o Sírio-Brasileiro
       (vice de 1952) e o Teresinense (vice de 1950; não é o Theresinense) só pelo pódio e pelo Futebol Nacional;
     - cidades de 11 clubes que só a RSSSF tem, pela lista de campeões (as colunas de Parnaíba e de Teresina e a contagem
       de títulos) e pelos cabeçalhos das páginas (`cidades_rsssf.csv`).
   - **Correções nas páginas** (`rsssf_pi1.py`): 1955 (os 10 jogos do Ríver sem título de fase); 1988 (vitórias sem placar
     "won"/"lost" como "awd"; o 2º jogo da final do 2º turno sem placar engolia os títulos do 3º turno); 1989 (dois jogos
     sem placar, interrompido e adiado, viram nota); 1995 ("Caiçra"); 1997 (a prorrogação da final do 1º turno); 1998 (as
     datas "February 1st:"; as duas fases são os dois turnos); 2000 (os títulos da 2ª fase com as datas, "[Jul 29" sem
     fecho, as datas da final); 2011 (as letras acentuadas perdidas na página); 2018 ("[Apr 07}"); as fases de 1970, 2000,
     2005 e 2018 em `FASE_ANO`.
   - **Datas corrigidas** (`datas_corrigidas.csv`, 6): 2010 (4 jogos da 4ª rodada: o ogol dava 10/03; a página e o Futebol
     Nacional, 17/03) e 2018 (2 jogos da 1ª fase que o ogol dava em 07/04, o dia da semifinal; página e Futebol Nacional).
6. **O que não deu e pendências:**
   - **RSSSF fora do ar:** reconferir todas as páginas com o site quando ele voltar; baixar a de 2026 (a `current.htm` a
     liga) e, se existir, a de 2025 (hoje esses anos vêm do ogol).
   - **24 jogos sem data:** 1962 (11, "[unknown dates]" na página; o Futebol Nacional também não tem a data), 1955 (10, a
     página e o Futebol Nacional sem datas), 1973, 1998 (o 1º jogo da final) e 2000 (1 cada).
   - **1 caso de clube com 2 jogos no mesmo dia:** Comercial em 21/03/1964 (edição de 1963; um deles é o Caiçara x
     Comercial não disputado, "n/p").
   - **Sem cidade:** Sírio-Brasileiro e Teresinense (só no pódio de 1952 e no Futebol Nacional de 1950).
   - **A revisar:** o "Belga" de 1917 (a RSSSF diz que pode ser apelido do Parnahyba; ficou à parte); 1943 (o torneio do
     Futebol Nacional); as fases dos anos de turnos.
   - **2ª divisão, Torneio Início, Copa Piauí e taças de turno:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (52, contra 208 que batem), mais em 1986 (6), 1963 e
   1990 (5 cada), 1988 e 2001 (4 cada); as fases de 1964, 1984, 1988, 1998, 1999, 2000 e 2009 (turnos com fases dentro);
   2011 (página sem acentos); 2023 (os W.O. do Ferroviário).
8. **Próximos campeonatos:** os outros estaduais que faltam (ES, TO, AC, AP), na construção em lotes do Guilherme; a
   reconferência das páginas do Internet Archive quando a RSSSF voltar.

## Recado de fim de coleta — bra-to-1 (Tocantinense) — 23/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12 (versão 2, refeita com
a RSSSF, com as recomendações).

1. **O que foi feito:**
   - **Números:** 34 edições (1993 a 2026, as profissionais), todas com jogos (nenhuma só com campeão e vice); 1.874 jogos
     (1.704 da RSSSF e 170 do Futebol Nacional); 31 clubes (17 novos no banco); gols com autor: 36% (1.818 de 5.091);
     cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablessz/to{ano}.htm`, 31 páginas de jogos, 1993-2008, 2010-2023 e 2026, mais
     `tocamp.htm` e `totops.htm`; as de ano e a lista de campeões vieram do site em 22/12, na pesquisa do escopo; a de 2024
     só tem a tabela sem placares; a lista de artilheiros é a cópia do Internet Archive de 04/08/2025, com o site fora do ar
     em 23/12, `rsssfbrasil/origem.json`; `to2025.htm` não existe, nem no Internet Archive); ogol (jogos de 2008 a 2026; o
     calendário de 2010 está vazio e antes de 2008 as edições do ogol não têm jogos); Futebol Nacional (2009 e 2024, D-60;
     2025, sem página; o resumo como 3ª lista de campeão e vice); Wikipédia pt (campeão e vice,
     "Predefinição:Campeões do Campeonato Tocantinense de Futebol": o artigo não tem a tabela).
   - **Código:** `coleta/bra-to-1/`, copiado do Acreano. Novidades: a lista da Wikipédia lida da predefinição, uma linha por
     ano (`importar.campeoes`); a data da rodada levada para baixo de cada grupo (1997, `rsssf_to1._data_depois_do_grupo`);
     os pênaltis entre parênteses no fim da linha ("(pen. 1-3)", "(Alvorada win 6-5 on penalties)"), que o leitor comum
     perdia; o ano entre parênteses no nome do clube não vira cidade (`clubes_to1.sem_ogol`, "Paraíso EC (1999)").
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 34 edições, 1.874 jogos, 17 clubes novos, nenhuma trava, nenhum aviso de cidade.
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-to-1` (competição nova: nome curto "Tocantinense", região TO);
   - os W.O. vêm como "awd" sem gols (D-59 A), 35 jogos (1999: 4, os resultados dados contra o Paraíso excluído; 2006: 1;
     2009: 18, o Ipiranga suspenso; 2018: 5, o Paraíso excluído; 2023: 7, o Palmas, que desistiu); 6 jogos "n/p";
   - 12 clubes novos pelo ogol (Araguacema, Arsenal-TO, Atlético Cerrado, Batalhão, Bela Vista-TO, Força Jovem-TO,
     Guaraí, Ipiranga-TO, Juventude-TO, Nova Conquista, São José-TO, Tubarão-TO) e 5 só pela RSSSF (`rs-to1-`: Intercap,
     Miracema, Clube dos XXX, Miranorte, Paraíso EC (1999)).
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** 1993-2026; amadores de 1989-1992 fora; Intercap à parte do
     Paraíso do ogol (decisão 3); União Araguainense = União (276477, decisão 4); Paraíso EC de 1999 clube próprio
     (decisão A); Atlético Tocantinense = Tocantins FC (15739, decisão B: a ficha do ogol dá fundação em 10/10/1999, antes
     do primeiro jogo de 2002, e não contradiz).
   - **Mudou na construção:** nada no escopo. Detalhe novo: os resultados dados fora de campo entram como W.O. sem gols
     (D-15), também os 4 de 1999 que a página escreve como 1-0 (rsssf_to1, página de 1999); o calendário do ogol de 2015
     dá o Tocantins FC no lugar do Tocantins EC de Miracema (a página e o Futebol Nacional dão o de Miracema:
     `importar.CORRIGE_OGOL`); a ficha do Ipiranga de Aliança fica com a cidade da página (Aliança do Tocantins; o ogol dá
     Palmas: `clubes_to1.FICHA_CORRIGIDA`).
   - **Campeão:** pelas três listas; à mão 2025 (Araguaína) e 2026 (Tocantinópolis) (a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes; VICE_PELA_TABELA em 1993 (Intercap: a tabela da página e o Futebol Nacional; a
     Wikipédia dá o Gurupi); nos outros anos as três concordam (2009, 2024 e 2025 só Wikipédia e Futebol Nacional).
   - **Placares:** nenhum corrigido.
   - **Datas corrigidas** (`datas_corrigidas.csv`, 6): 1998 Gurupi 0-1 Palmas (01/04, Futebol Nacional; a página o põe em
     29/03, o dia do Interporto 4-0 Gurupi); os 5 W.O. de 2018 (as datas da página e do Futebol Nacional; o ogol dá outras).
   - **Correções nas páginas** (`rsssf_to1.py`): 1997 (a "Tocantins Cup" sai; a data da rodada embaixo de cada grupo);
     1998 ("March 8th:"); 1997 e 1999 ("First Leg [Jun 22]"); 1999 (os 4 jogos dados contra o Paraíso viram W.O.;
     "[3-4 pen]"); 2001 ("Qualifiers" é a 2ª fase); 2021 e 2022 ("[B] " na frente das semifinais); linhas de tabela com J
     diferente de V+E+D (2002 Gurupi, 2004 Araguaína, 2006 Miracema, 2008 Tubarão); os pênaltis entre parênteses;
     `totops.htm` (as notas "[1]" e "MEC" = Miracema); fases: 1995 (os dois turnos e o quadrangular), 2000 (a final em
     três jogos), 2012 (turnos com fases dentro) e 2013 (os dois turnos com final própria).
   - **Identidade dos clubes:**
     - "Tocantins" é o Tocantins EC, de Miracema (94479), nos anos em que o cabeçalho só tem ele, e o Tocantins FC, de
       Palmas (15739), em 2008-2013; em 2006 e 2007 a página escreve "Tocantins/M" e "Tocantins/P"; "Atlético"
       (2002-2005) é o Tocantins FC; o Miracema EC é outro clube (`rs-to1-miracema`);
     - "Intercap" é o Intercap (1993-2006, `rs-to1-intercap`), menos nas linhas de 2010 e 2012 e no Futebol Nacional de
       2009, onde é o Paraíso EC (3293; a lista de participantes da página diz Paraíso); "Paraíso" de 1999 é o
       `rs-to1-paraiso-ec-1999`;
     - Ricanato (2016) = Capital FC (85267) e NC Paraíso (2021-2022, a parceria do Nova Conquista com o Paraíso FC) = Nova
       Conquista (104794), como no ogol; "Clube dos XXX" = "Clube dos Trinta" (Araguaína);
     - as fichas do ogol têm fundação anterior aos primeiros jogos de cada clube (Alvorada 27/01/1993, Tocantins EC
       10/03/1993, Araguaína e Palmas 1997, Colinas 08/03/2001, Capital FC 2012);
     - cidades dos 5 clubes que só a RSSSF tem, pelos cabeçalhos das páginas (`cidades_rsssf.csv`).
6. **O que não deu e pendências:**
   - **RSSSF:** trocar `totops.htm` pela do site quando ele voltar; 2025 sem página (404); 2024 sem placares e 2009 parada
     na 1ª fase (por isso o Futebol Nacional).
   - **Série C de 1995:** o Intercap está no código 3293 ("Paraíso"), que aqui é o Paraíso EC de 2007 em diante (decisão 3:
     o Intercap fica à parte); a revisão decide se a Série C passa para o `rs-to1-intercap`. A ficha do ogol 3293 dá
     fundação em 13/07/1992 (a do Intercap, provavelmente).
   - **Punições de pontos** (2008, 2010, 2023 e 2025): não entram na classificação calculada (como nos outros estaduais);
     ficam nas tabelas publicadas e na observação de 2023 e 2025.
   - **2025:** o mata-mata de março, anulado pelo STJD (4 jogos do União, "[Cancelado]" no Futebol Nacional), fica de fora.
   - **Autores dos gols:** as páginas de 1993-2003, 2006-2008, 2012 e 2015 não trazem (2010 e 2011 quase nada).
   - **2ª divisão, Torneio Início e taças de turno:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (11, contra 97 que batem): 1999, 2018 e 2023 (os W.O.
   sem gols, que as tabelas contam 1-0 ou 3-0), 2006 (3: o W.O. de 17/06 e a "Overall table" sem as finais), 2001 e 2005
   (erros da página nos gols sofridos); a identidade dos três Tocantins e dos três clubes de Paraíso do Tocantins; 2015 (o
   Tocantins do ogol trocado).
8. **Próximos campeonatos:** os outros estaduais que faltam (ES, AP), na construção em lotes do Guilherme.

## Recado de fim de coleta — bra-ap-1 (Amapaense) — 23/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12 (versão 2, com a RSSSF).

1. **O que foi feito:**
   - **Números:** 81 edições (1944 a 2026, sem 1949 e 1996; 1944-1990 é a era amadora), 44 com jogos e 37 só com campeão
     e vice; 1.371 jogos; 26 clubes (16 novos no banco); gols com autor: 37% (1.434 de 3.903); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesae/ap{ano}.htm`, 35 páginas com jogos, mais `apcamp.htm` e `aptops.htm`; todas do
     site: as 48 da pesquisa de 22/12 e a `aptops.htm` de 23/12; `rsssfbrasil/origem.json` vazio); ogol (jogos de 2012 a
     2026; antes o calendário dele é vazio); Futebol Nacional (1962, 1964 e 2025, sem página; 1965, 1974, 2010, 2012,
     2021 e 2024, D-60; o resumo como 3ª lista de campeão e vice); Wikipédia pt (campeão e vice, artigo "Campeonato
     Amapaense de Futebol", tabelas "Fase amadora" e "Fase profissional").
   - **Código:** `coleta/bra-ap-1/`, copiado do Acreano. Novidades: as duas tabelas da Wikipédia (a profissional com o
     placar entre o campeão e o vice e as linhas de 2022-2025 começando com "||", `importar.campeoes`); os turnos com
     final própria de 1997-2003, 2006, 2007 e 2011 (`rsssf_ap1.ANOS_TURNOS`, com "First Phase" lido como "First Stage" em
     1998 e 1999); as datas por extenso abreviadas ("Apr 24th:", 1998); os pênaltis entre parênteses ("(pen. 10-9)") e
     colados ao nome ("Independente(p. 9-8)", 2022) e o "pk 6-5" (2004); os artilheiros empatados sem os gols nas linhas de
     baixo (`pacote.artilheiros`); a observação das edições só com o pódio diz se o vice falta por só a Wikipédia dá-lo ou
     por nenhuma lista.
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 81 edições, 1.371 jogos, 16 clubes novos, nenhuma trava (aviso: 1 clube sem cidade, o Municipal).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-ap-1` (competição nova: nome curto "Amapaense", região AP);
   - 37 edições só com campeão e vice (29 delas sem vice); 1972 com nota (título dividido na RSSSF);
   - os W.O. vêm como "awd" sem gols (D-59 A), 3 jogos (2002 Santos x São Paulo, 2015 Ypiranga x Macapá, 2024 Trem x
     Santos);
   - 2 clubes novos pelo ogol (São Paulo-AP, Portuguesa-AP) e 14 só pela RSSSF ou pelo Futebol Nacional (`rs-ap1-`).
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** 1949 fica de fora; 1972 Santana campeão e São José vice, com nota;
     uma competição só para as eras amadora e profissional; os anos de 3 a 9 jogos (1963, 1972, 1977, 1988 e 1989) só com o
     pódio, salvo a final entre os jogos.
   - **A pendência da pesquisa:** as páginas de 1945, 1955, 1958, 1984 e 1986 (ligadas nas páginas vizinhas) dão 404 no
     site, que voltou em 23/12 (o Internet Archive não tem cópia de 1945, 1958 e 1986): não existem, e nada muda no "só
     pódio". 2025 também dá 404.
   - **Mudou na construção (recomendação mais conservadora):** 1972 só com o pódio (o Futebol Nacional tem 5 jogos, 2
     deles da decisão Santana x São José, 04/02 e 27/05/1973, mas não a série inteira); 1974 com os 2 jogos sem data nem
     título do alto da página do Futebol Nacional no 1º turno (`edicoes.FASES_FN`); 2008 sem o Macapá 1-1 Santos de 12/05
     (cancelado no Futebol Nacional, como o Ypiranga 0-0 Santos que a página dá como anulado; a 1ª fase é em turno único e
     a página traz outro Macapá x Santos), `importar.JOGOS_ANULADOS`; a lista de artilheiros (`aptops.htm`), que a pesquisa
     não tinha, entrou.
   - **Campeão:** pelas três listas; à mão 2025 (Trem) e 2026 (Santos) (a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes; os 48 vices concordam (nenhum VICE_PELA_WIKI nem VICES_MANUAIS); SEM_VICE em 1962
     (nenhuma lista) e 1964, 1965 e 1974 (só a Wikipédia), anos do Futebol Nacional.
   - **Correções nas páginas** (`rsssf_ap1.py`): 1975 ("[unknown date]"); 1997 (os títulos "Final First Stage" e "Final
     Second Stage"); 1998 (os turnos "First Phase"/"Second Phase", o desempate do grupo B e os pênaltis "(Ypiranga 4-3 on
     pen)"); 1999 (os turnos, as datas por extenso e os pênaltis da final do 1º turno); 2001 (a data na linha do título da
     final do turno); 2002 (o "Playoff" do turno é desempate); 2004 ("pk 6-5"); 2007 (a página mistura UTF-8 e latin-1:
     "S?o Jos?", "Amap?"); 2009, 2013, 2016-2020, 2022, 2023 e 2026 (os nomes das fases, `FASE_ANO`); as grafias "Amapa",
     "Sao Paulo", "Alianca" (1998) e "Ypíranga" (2006).
   - **Identidade dos clubes:**
     - o Panair (1944) é o Macapá (15303; "former/antigo Panair EC" na lista da RSSSF; a ficha do ogol dá a fundação em
       18/11/1944, a data do nome novo) e o Trem Beneficente (Futebol Nacional de 1952) é o Trem;
     - o "Guarani" dos jogos das páginas é o Guarany Atlético Clube ("GUARANY" nos participantes e na lista de campeões);
     - os clubes de Macapá só pela RSSSF ou pelo Futebol Nacional (`rs-ap1-`, com "-AP" quando o nome já existe):
       Construção e Cumaú (1944), Juventus (campeão de 1964, 1966 e 1967), CEA Clube (1963), América, Atlético Latitude Zero
       e Municipal (Futebol Nacional de 1962-1965), Guarany (campeão de 1977), Treze de Setembro, União e Londrina; o Aliança
       é de Santana (campeão de 1998), o Mazagão de Mazagão e o Ruy Barbosa de Ferreira Gomes;
     - o São Paulo (3467, de 1988) entra pelo ogol desde 1998 ("São Paulo FC" no Futebol Nacional); a página de 1991 põe o
       Independente em Macapá (é o de Santana, 3288, de 1962);
     - as fichas do ogol têm fundação anterior aos primeiros jogos de cada clube (Santana 1955, Ypiranga 1963, Cristal e
       Oratório 1969, Santos 1973);
     - cidades de 13 clubes que só a RSSSF ou o Futebol Nacional têm, pelos cabeçalhos das páginas ("All from Macapá",
       "Clube Atlético Londrina (Macapá)", o cabeçalho de 1956) e pela lista de campeões (`cidades_rsssf.csv`).
6. **O que não deu e pendências:**
   - **2005:** a página dá as finais em 10/07 e 17/07, dentro do 2º turno (10 a 30/07): o São José e o Amapá ficam com
     dois jogos em 10/07 (o Futebol Nacional só tem o 1º turno; o ogol não tem 2005). Ficou como na página.
   - **22 jogos sem data**, sem data também no Futebol Nacional: 1962 (12, só a campanha do Santana), 1974 (4), 1975 (3),
     1985 (as 2 finais) e 1965 (1).
   - **1962-1965:** só os jogos do Futebol Nacional (em 1962, a campanha do campeão).
   - **Sem cidade:** Municipal (só no Futebol Nacional de 1964 e 1965).
   - **2ª divisão, sub-20, Torneio Início e taças/turnos:** na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (14, contra 103 que batem): 2008 (3; o jogo tirado e
   uma diferença que sobra), 1975 (2; "several results missing"), 1993 (2), 2001 (2; os pênaltis em colunas), 1973, 1999,
   2005, 2013 e 2015 (o W.O. que a tabela conta 3-0); as fases dos anos de turnos (1997-2003, 2006, 2007, 2009, 2011, 2013,
   2014 e 2016); 1985 (só as duas finais, "Fase única").
8. **Próximos campeonatos:** os outros estaduais que faltam (TO, ES), na construção em lotes do Guilherme.

## Recado de fim de coleta — bra-es-1 (Capixaba) — 23/12/2026

Para o agente 1 (carregar) e o agente de revisão (revisar). Escopo aprovado pelo Guilherme em 22/12 (versão 2, refeita
com as páginas da RSSSF; com as recomendações).

1. **O que foi feito:**
   - **Números:** 110 edições (1917 a 2026; 1917-1929 é a Taça Cidade de Vitória, que a federação reconhece como
     estadual), 83 com jogos e 27 só com campeão e vice; 5.519 jogos; 92 clubes (66 novos no banco: 56 só pela RSSSF ou
     pelo Futebol Nacional, `rs-es1-`, e 12 fichas novas do ogol); gols com autor: 25% (3.335 de 13.334); cartões: nenhum.
   - **Fontes:** RSSSF Brasil (`tablesae/es{ano}.htm`, 74 páginas, mais `escamp.htm` e `estops.htm`; todas do site: as
     páginas e a lista vieram da pesquisa do escopo em 22/12, a `estops.htm` na construção; `rsssfbrasil/origem.json`
     vazio); ogol (jogos de 2006 a 2026; 2002-2005 sem calendário); Futebol Nacional (14 edições, `edicoes.FUTEBOL_NACIONAL`;
     2 jogos que a página não traz em 1958 e 1975, `importar.JOGOS_DO_FN`; as datas que faltam em 1973 e 2000); Wikipédia
     pt (artigo "Campeonato Capixaba de Futebol": campeão e vice).
   - **Código:** `coleta/bra-es-1/`, copiado do Acreano. Novidades: `importar.JOGOS_DO_FN` (jogo do Futebol Nacional que a
     página não traz, pelo código do jogo, com a fonte do Futebol Nacional); `importar.NOME_LISTA` (os nomes das listas de
     campeões e vices casados à mão: "Sociedade Desportiva Serra" ia para a Desportiva e "Rio Branco-VN" para o Rio Branco
     AC); a Wikipédia em três tabelas (1917-1929, 1930-1961, 1962-presente); nas páginas (`rsssf_es1.py`): a data
     "29/jul/1970", o W.O. "W0-0", os jogos do campeão de 1940 em pares ("A - B 5-2, 2-2"), a página de 1979 com as células
     da tabela HTML partidas, a data antes do grupo em 1992 e 1993 ("Chave Norte"), o estádio e a hora na linha do jogo e os
     pênaltis "2 (4) X 2 (3)" de 2018-2026, os acentos perdidos das páginas de 1947, 1996-2001 e 2004-2008 e a tabela
     repetida antes e depois dos jogos (fica uma); os turnos com fases dentro em 1981, 1982, 2000 e 2007.
2. **Commit:** no commit deste registro.
3. **testar_carga:** OK, 110 edições, 5.519 jogos, 66 clubes novos, nenhuma trava (aviso: 16 clubes sem cidade).
4. **Pedidos ao banco e ao painel:**
   - carregar `bra-es-1` (competição nova: nome curto "Capixaba", região ES);
   - 27 edições só com campeão e vice, 17 delas sem vice; 25 edições sem vice ao todo (só a Wikipédia dá o vice, ou
     nenhuma fonte: regra das duas fontes);
   - os W.O. vêm como "awd" sem gols (D-59 A), 25 jogos; 1 "n/p" (1986) e 1 "abd" (2001, Riachuelo x Estrela do Norte,
     encerrado aos 68 minutos);
   - 12 clubes novos pelo ogol (Capixaba, Castelo, Colatina SE, Colatinense, Conilon, Doze, Forte FC, GEL, Pinheiros-ES, Rio
     Bananal, Sport Capixaba e Tupy-ES) e 56 só pela RSSSF ou pelo Futebol Nacional (`rs-es1-`; o Santo Antônio é o
     "Santo Antônio-ES" e o Guarapari o "Guarapari" do banco).
5. **Decisões:**
   - **Escopo (Guilherme, 22/12, com as recomendações):** 1917-1929 entram; os anos de 3-9 jogos (1917, 1919, 1927, 1929,
     1951, 1956, 1969 e 1971) com os jogos do Futebol Nacional, sem os cancelados e anulados de 1917 e 1919; 1951 vice o
     Comercial; vice só da Wikipédia = indefinido; 2014 pela RSSSF, sem os 18 W.O. do Aracruz, com nota.
   - **Mudou na construção (decisões novas pela recomendação mais conservadora; o Guilherme pode rever):**
     - 1945: o Rio Branco 15-0 América (05/05/1945), que o Futebol Nacional traz e a página não, **fica de fora**, com
       nota: o América foi eliminado e os pontos dele cancelados, e as tabelas da página e do Futebol Nacional não contam o
       jogo (o escopo mandava completar 1945 pelo Futebol Nacional);
     - o "Capixaba" de 2025-2026 é o Capixaba Sport Club de Guaçuí (ficha do ogol 43253, de 1917), o mesmo "Sport Club
       Capixaba (Guaçuí)" de 1997 (o escopo o dava como clube novo);
     - o "Nova Venécia" de 2002 e 2003 é o SE Veneciano, como dizem as próprias páginas ("actually SE Veneciano are the
       participants, but using the entry in the FA as AA Nova Venécia"; em 2002 a página escreve "Venenciano" em três jogos
       do mesmo clube); o de 1992-1995 é a AA Nova Venécia;
     - o Comercial de 1951 (só no Futebol Nacional) fica à parte dos Comerciais de Castelo, Alegre e Muqui, sem cidade
       ("Comercial-ES"; o escopo diz "sem cidade clara");
     - o Atlético de 1958-1969 é o "Atlético de Vila Velha" ("Atlético(VV)" no Futebol Nacional), sem cidade no cadastro (a
       página de 1960 o põe em Vitória).
   - **Campeão:** pelas três listas; à mão 2025 (Rio Branco) e 2026 (Porto Vitória) (a lista da RSSSF vai até 2024).
   - **Vice:** por duas das três fontes; VICE_PELA_WIKI em 1945 (Caxias: Wikipédia, Futebol Nacional e a tabela da página;
     os jogos são só os do Vitória) e 2001 (Estrela do Norte: Wikipédia e a tabela do quadrangular final, com os pontos de
     bonificação); 1985 Desportiva (Wikipédia e Futebol Nacional; a tabela incompleta da página dá o Estrela do Norte);
     SEM_VICE em 1926, 1929, 1940, 1954, 1956, 1957, 1958 e 1959.
   - **Placares** (`placares_corrigidos.csv`, 2): 1981 Colatina 1-1 Estrela do Norte (o Colatina ganhou os pontos, nota da
     página) e 1984 Rio Branco 2-2 Colatina ("awarded to Rio Branco"): vitória sem gols; pelo ogol, porque fecha a tabela:
     2009 Colatinense 1-3 Serra, 2018 São Mateus 0-2 Serra e 2022 Serra 2-0 Rio Branco (o Futebol Nacional dá o mesmo nos
     dois últimos).
   - **Datas corrigidas** (`datas_corrigidas.csv`, 2, pelo ogol): a 2ª semifinal de 2013 (07/05) e o Vitória 3-1 Serra de
     2024 (23/01).
   - **Correções nas páginas** (`rsssf_es1.py`): 1994 (o Aracruz 1-2 de 24/04 é contra o São Mateus: a página dá o Aracruz
     x Colatina três vezes, e com o jogo trocado as linhas do São Mateus e do Colatina da tabela final fecham); 2003 (dois
     jogos escritos na coluna da nota de outro jogo, e no Alegrense x Vitória a vitória é do Vitória, não do "Estrela"); 2009
     (a 2ª final encerrada aos 2-2, resultado dado 2-0); 2020 (a volta das quartas é de 28/11, não 28/01); 2023 (a 2ª final
     é contra o Nova Venécia, não o Porto Vitória); 2025 ("Jaguaré 0  2 Desportiva", sem o "x"); 1944 e 1970 ("W0-0").
   - **ogol corrigido** (`importar.CORRIGE_OGOL`): o Linhares EC do calendário de 2014 é o Linhares FC.
   - **Identidade dos clubes:**
     - o Rio Branco Atlético Clube (3426: "Rio Branco FC" na página de 1932 e no Futebol Nacional até 1941, "(Cariacica)"
       em 1975, 1982 e 1985, "Rio Branco/C", "/VTA", "A.C") e o Rio Branco FC de Venda Nova do Imigrante (208784: "(VN)",
       "/VN", "VN", "VNI", "F.C"; em 2018, "Rio Branco" sozinho, pela lista de participantes);
     - o Linhares EC (20122, de 1991) em 1991-2002 e o Linhares FC (9783, de 2001, o antigo CF Linhares) de 2006 em diante;
     - a AA Colatina (18516, de 1978) em 1978-1996 e no Futebol Nacional de 1990; o Colatina SE (43251, de 2010) em
       2011-2014; o CTE Colatina (8451); o Clube Atlético Colatinense (15359, de 2005) à parte do AC Colatinense de 1950-1969;
     - o Vilavelhense dos anos 1940 ("Vilavelhense 1940") à parte do de hoje (3534, fundado em 2002);
     - o América de Vitória (até 1944 e no Futebol Nacional de 1917-1929) à parte do América de Linhares (1973-1982); o
       Santos de Vitória (1942), o Santos de Aribiri (1963-1964) e o Santos de Barra de São Francisco (1970-1993); os
       Comerciais de Castelo (1936), de Alegre (1991-1999) e de Muqui (1992 e 2000);
     - o Castelo FC (58752, de 1939) e o EC Tupy (3503, de 1938, "Tupy-ES") pelas fichas do ogol, também nos anos antigos;
       o Conilon (56557) é o "Botafogo" de Jaguaré de 2013 e 2014 ("former Conilon FC"); o Capixaba de Guaçuí (43253);
     - "Ceunes" (1976) e "Universitário" (1977) são o CEUNES; "UACEC" é a União Colatinense; "Ferroviária" (1969-1974) é a
       AA Ferroviária de João Neiva, à parte da Desportiva; "Ferroviário" (1957-1960) e "Vale do Rio Doce" são anteriores à
       Desportiva (1963) e ficam à parte;
     - as fichas do ogol têm fundação anterior aos primeiros jogos de cada clube (exceto o Vilavelhense, acima);
     - cidades de 41 clubes que só a RSSSF tem, pelos cabeçalhos de participantes e pela lista de campeões
       (`cidades_rsssf.csv`).
6. **O que não deu e pendências:**
   - **1983:** a página repete a 7ª rodada da 1ª fase no lugar da última rodada da 2ª fase: os 4 jogos repetidos saem, e a
     2ª fase fica com 51 jogos (sem 2ª fonte: o Futebol Nacional não tem 1983); 1982 e 1983 têm clubes com dois jogos no
     mesmo dia (datas da página, sem 2ª fonte).
   - **2020:** Estrela do Norte 0-1 Vitória (25/11, quartas): o ogol e o Futebol Nacional dão 1-0; ficou a página (mata-mata,
     sem tabela que decida).
   - **1988:** dois jogos "drew" sem placar e um "?-?" ficam de fora; **1998:** três jogos que a página dá como "apparently
     won by", sem placar certo, ficam de fora.
   - **38 jogos sem data:** 1940 (14) e 1944 (12), só os jogos do campeão, sem data também no Futebol Nacional; 1948 (3),
     2000 (4), 1973 (3) e 1951 (2).
   - **Sem cidade (16):** os clubes que só o Futebol Nacional tem (Barroso, Moscoso, Bangu, Botafogo de Vitória, São
     Cristóvão, Tiradentes, Vila Nova, Santos de Aribiri, Comercial de 1951, Atlético de Vila Velha), o Centenário e o Vasco
     da Gama de 1940, o Mariano ("São Silvano", distrito), a Santa Tereza, o Riachuelo (Barra de São Francisco em 2000 e
     Aracruz em 2001) e o Santo Antônio-ES do banco (cidade Vitória em `cidades_rsssf.csv`).
   - **2ª divisão, Torneio Início, Copa Espírito Santo, a Taça Cidade de Vitória depois de 1961 e os campeonatos do Sul:**
     na etapa 4.
7. **Onde a revisão deve olhar primeiro:** as tabelas que não batem (57, contra 119 que batem): 2001 (7), 1996 (5), 1985
   (5; a tabela do 1º turno conta 6 jogos para a Desportiva e o Ordem e Progresso, que têm 7), 1982 (4), 1997 (3) e 1981 (3); as tabelas
   sem jogos de 1960 (os turnos só com a tabela) e as páginas só com os jogos de um clube (1940, 1942, 1945, 1953, 1954,
   1958, 1959); as fases dos anos de turnos (1972-1988, 1995-2007); o 1994 trocado (acima).
8. **Próximos campeonatos:** os outros estaduais que faltam (TO e AP), na construção em lotes do Guilherme.

## Decisões pesquisadas em mais fontes — bra-rr-1, bra-pi-1, bra-es-1 — 23/12/2026

O Guilherme pediu pesquisa em mais fontes para as decisões que tinham ficado abertas nos recados do Roraimense, do Piauiense
e do Capixaba, e decidiu pelas recomendações (23/12/2026):

1. **Roraimense, vice de 2003: Baré** (fica). 8 fontes dão o Baré, entre elas a ficha da final do Bola na Área
   (bolanaarea.com/estaduais_rr_2003.htm, Atlético Roraima 4-1 Baré, 19/07/2003); só a página da RSSSF (e a Wikipédia en,
   que a copia) dá o São Raimundo, que ela põe à frente do Baré na 2ª fase por desempate nos gols sofridos (os dois com 10
   pontos; saldo +6 do Baré contra 0). Nota da edição reescrita.
2. **GAS (15721) e Náutico-RR (3362): cidade Boa Vista** (era Caracaraí, da ficha do ogol). Os dois foram fundados e têm sede
   em Boa Vista; só representaram Caracaraí (Náutico 2012-2015, GAS 2018-2022), sempre jogando em Boa Vista.
   `registro.FICHA_COMUM`, com a nota; o cadastro comum e os pacotes do Roraimense, da Série C, da Série D e da Copa do
   Brasil mudam só nessa cidade. **Agente 1:** recarregar essas quatro competições.
3. **Piauiense, ligas de cidade de 1916-1940: a sigla da liga fica em todas as 42 edições** (sem mudança). A federação conta
   esses títulos como estaduais (centenário do Campeonato Piauiense em 2016); o Campeões do Futebol, o Futebol Nacional e a
   Wikipédia usam a sigla; nos "anos de uma liga só" a liga de Parnaíba quase sempre existia. 1918 DPET (com nota).
4. **Capixaba:**
   - 1945: o Rio Branco 15-0 América continua fora, com a nota (o América foi eliminado; as duas tabelas não contam o jogo).
   - Cidades de 13 clubes pelo Futebol Nacional (participantes e fichas): Atlético e Santos de Aribiri em Vila Velha; Bangu,
     Barroso, Botafogo, Centenário, Moscoso, São Cristóvão e Tiradentes em Vitória; Mariano e Riachuelo em Aracruz (o
     Mariano com divergência: a página da RSSSF de 1994 escreve São Silvano, Colatina); Santa Tereza em Santa Teresa; Vila
     Nova em Colatina (`cidades_rsssf.csv`). O Santo Antônio (Vitória) também passou a ter cidade no pacote. Sem cidade, só
     o Vasco da Gama de 1940.
   - O Comercial de 1951 (vice) é o Comercial de Alegre (o mesmo código no Futebol Nacional em 1951, 1994, 1995 e 2000): o
     código rs-es1-comercial saiu do cadastro. Clubes novos do Capixaba: 65 (eram 66).
   - Para a revisão: o Comercial de 2000 (Futebol Nacional: o de Alegre; a RSSSF: Muqui, que o projeto seguiu) e o Vale do
     Rio Doce (Futebol Nacional: Cariacica; RSSSF: Vitória).

Teste de carga OK: bra-rr-1, bra-es-1, bra-serie-c, bra-serie-d e bra-copa-do-brasil.

## Páginas do Internet Archive conferidas com o site da RSSSF — 23/12/2026

Com a RSSSF Brasil de volta, as páginas que tinham vindo do Internet Archive foram baixadas de novo do site (numa pasta à
parte) e comparadas pelo texto: **as 258 são iguais** (Sergipano 75, Sul-Mato-Grossense 43, Roraimense 40, Piauiense 57,
Acreano 42 e a lista de artilheiros do Tocantinense). Nada a corrigir nelas. O Rondoniense fica como está (no site, as de
1998 e 1999 são o feminino). Páginas que não existiam e agora existem, e que passam a ser a fonte dos jogos (regra do
escopo: ano com página entra pela página):

1. **Sergipano:** 1990 (72 jogos), 1991 (119) e 1997 (175), antes só com o pódio; 2005, 2007, 2010 e 2022, antes do ogol
   (os mesmos jogos; 2022 com 1 a mais). Vice de 1991 e 1997: Confiança, agora com duas fontes. 1997: "Olímpico-Ita" é o
   Olímpico EC de Itabaianinha (3372); "Olímpico-Car" e "Olímpico-Lag" são o Olímpico FC que a página diz ter ido de
   Itabi para Carmópolis e depois para Lagarto, o mesmo de 1996 (15728) — **a revisar** se é o "Olímpico Lagartense"
   campeão de 1998 (3323); "Itabiana" = Itabaiana (GRAFIAS). Os 4 códigos provisórios saíram do cadastro. 7.119 jogos
   (eram 6.752); só pódio 25 edições (eram 28).
2. **Sul-Mato-Grossense 2026:** pela página (55 jogos, os mesmos do Futebol Nacional, agora com os autores); Operário x
   Corumbaense de 18/03 fica 2-1 (RSSSF e Futebol Nacional; o ogol dá 1-0). A de 2025 não existe (404).
3. **Roraimense 2023 e 2026:** pelas páginas (42 e 39 jogos). 2023: o São Raimundo venceu os dois turnos, sem final; vice
   GAS (Wikipédia e Futebol Nacional, VICE_PELA_WIKI; a tabela calculada dá o Real); a página traz "Baré 3-0 Atlético
   Roraima" no lugar de Real 3-0 (a tabela da página, o Futebol Nacional e o ogol dão o Real; corrigido em
   rsssf_rr1._POR_PAGINA). A de 2025 não existe.
4. **Piauiense 2026:** pela página (34 jogos, os mesmos do ogol, agora com os autores). A de 2025 não existe.
5. **Acreano:** a de 2025 não existe.

Teste de carga OK: bra-se-1, bra-ms-1, bra-rr-1 e bra-pi-1; nenhum clube novo. **Agente 1:** recarregar essas quatro.


## Parecer da revisão de 23/12 (13 estaduais), parte 1: código comum, itens 1 e 4 — 24/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), os itens 1 (linhas com placar que somem) e 4 (pênaltis e prorrogação
entre parênteses), nos 27 estaduais. Os itens 2, 3 e 5 a 9, os altos e as decisões D-176 a D-194 vêm nas próximas partes.
Regras novas no `coleta/comum/COMECE-AQUI.md`, seção 6, "Linhas que o leitor não lê".

1. **A coleta para em toda linha com cara de jogo que não lê** (`rsssf.NAO_LIDOS`, `rsssf.parar_se_perdeu`, nos 27
   `rsssf_<uf>1.ler`). Saídas possíveis:
   - a linha é lida, por uma regra comum ou por uma correção em `_POR_PAGINA`;
   - a linha fica marcada em `NAO_E_JOGO`, com o motivo;
   - a linha não precisa de nada: repete jogos lidos ou é frase do texto.
   Nos anos de `FUTEBOL_NACIONAL` a parada não vale. As 27 páginas passam.
2. **Resultado sem placar e W.O.** (BRPB1-002, BRPB1-011, BRRO1-001, BRDF1-001, RC5-147):
   - "[X won]" vira vitória de placar desconhecido (o modelo do Mineiro);
   - "[Tie]" e "X drew Y" viram `emp`, empate sem placar, como na África (RC5-084);
   - "bt" vira vitória de placar desconhecido;
   - "W0-0", "WO x 0" e "X WO Y" viram W.O.;
   - "1-WO" dá a vitória ao lado do 1 (corrigidos 11 W.O. do PB em 1936-1937, RN em 1943, 1951 e 1981, RS em 1926 e
     1928, e AL em 1940; o RS e o AL foram conferidos pelas páginas);
   - pontos dados fora de campo viram vitória sem gols de quem ganhou os pontos, com o placar de campo na observação
     (D-15).
   PB 1932: o vice agora é o Internacional, pela tabela da página (BRPB1-001, alto); 1931 tem o desempate do 2º lugar.
3. **Pênaltis e prorrogação** (BRRO1-002, BRDF1-006, BRRR1-001, BRAC1-005, BRPI1-003, BRPI1-004):
   - formas agora lidas: "(pen. 5-6)", "(pks 6-7)", "(4-2 pen)", "3-5 pen", "P.K.: 2-3", "P.K." na linha de baixo e
     "(3-2 on penalty shoots)";
   - a prorrogação, em "(aet 1-0)", "(1-0 aet)" e "[Pro 2-0]", entra no placar como gols da prorrogação;
   - PI 2005: o "[aet 2-4]" é o placar depois da prorrogação, e fica Ríver 4-2, como o ogol;
   - os nove placares do BRPI1-003 batem com os da revisão;
   - **conferir:** PI 2009 (Comercial 1-3 Oeiras) e SC 2009 (Avaí 6-1 Chapecoense na volta da final, "(aet 3-0)").
4. **Achados que a revisão não tinha visto** (a parada mostrou):
   - **Catarinense:**
     - 1936 tinha 3 jogos do campeonato da ACD, que não é oficial; cortado, como em 1935;
     - 1951-1953, 1937, 1938, 1942 e 1992 tinham jogos em colunas que o leitor não lia. Em 1952 só a final estava no
       pacote; em 1938, só 1 jogo da série CIP x Avaí;
     - 1999: faltava a volta da final (Figueirense 2-1 Avaí, o título).
   - **Paraense 2006:** faltava a final do 1º turno (Remo 0-0 Paysandu, Paysandu nos pênaltis). A data saiu errada pela
     junção com o ogol (item 6).
   - **Paranaense:**
     - 1960: faltavam os três jogos da final estadual (Coritiba x Mandaguari);
     - 1932: as datas de janeiro e fevereiro passam a 1933;
     - 1959: jogos da fase final;
     - 1963-1964: pontos dados fora de campo;
     - a liga de Ponta Grossa de 1929 fica fora, como estava.
   - **Carioca, W.O. no ar com o vencedor trocado:**
     - 1907: Fluminense x Internacional;
     - 1912: Flamengo x Bangu e Rio Cricket x Mangueira.
     Nesses anos o "WO" marca quem faltou ("O Bangu não compareceu").
   - **Carioca, outras correções:**
     - nove jogos com pontos dados fora de campo contavam com o placar de campo (1928, 1931, 1933, 1935, 1938, 1945,
       1946 e 1971);
     - entraram 13 jogos que faltavam (1906, 1909, 1910, 1912, 1915, 1923, 1931, 1933 e 1935);
     - a nota que continua na coluna da direita engolia jogos (`NOTA_EM_COLUNA`);
     - 1915 passa a sair pela página, com os turnos dela;
     - 1911: os que faltavam são do Seletivo e do Botafogo, que abandonou, e ficam fora.
   - **Sergipano 1956:** "Aracaju}" fazia a nota engolir o título, e a final saía como "Fase regional".
   - **Piauiense 1973:** a final tem o W.O. do Ríver e os pênaltis do 0-0.
   - **Baiano 2018:** o Ba-Vi de 18/02 faltava (pontos ao Bahia, D-15).
   - **Outros jogos que faltavam:** CE 1996 (2 jogos da 2ª fase, colados aos pênaltis), PE 1929, PE 1985 (desempate dado
     no tribunal), MA 1972-1973 (desempates), GO 1998 (a série Itumbiara x Goiás), MS 1988, RN 1950 (W.O. contra o
     Potiguar), RN 1987, RN 1990, BA 1964 e vários W.O. contra o Flamengo do Recife (PE).
   - **Clubes novos:** só dois, ambos no Catarinense, com cidade pela página: Barriga Verde (Laguna) e Dom Pedro II
     (Corupá). "Third" e "GREMIO FBPA" eram falsos e saíram do cadastro (o GREMIO FBPA é o Grêmio).
5. **Jogos por estado** (antes → agora):

| Estado | Jogos | Estado | Jogos |
|---|---|---|---|
| SP | 21.849 → 21.849 | PE | 9.314 → 9.330 |
| RJ | 14.074 → 14.087 | AL | 3.920 → 3.928 |
| MG | 11.518 → 11.518 | PA | 4.659 → 4.662 |
| RS | 12.869 → 12.887 | MT | 4.019 → 4.027 |
| PR | 14.505 → 14.560 | AM | 3.755 → 3.755 |
| CE | 8.596 → 8.605 | RN | 5.725 → 5.740 |
| GO | 8.745 → 8.752 | PB | 7.779 → 7.844 |
| SC | 10.324 → 10.376 | MA | 4.580 → 4.600 |
| BA | 8.610 → 8.637 | SE | 7.119 → 7.182 |
| DF | 4.090 → 4.102 | RR | 1.000 → 1.011 |
| MS | 3.515 → 3.520 | RO | 2.097 → 2.105 |
| PI | 3.649 → 3.658 | AC | 1.764 → 1.764 |
| ES | 5.519 → 5.527 | TO | 1.874 → 1.874 |
| AP | 1.371 → 1.376 | | |

   Série C, Série D, Copa do Brasil e A2 (o mesmo leitor) não mudam. Teste de carga OK nos 27.

**Agente 1:** recarregar os 27 estaduais. **Revisão:** os ids acima ficam para reconferir com as próximas partes.


## Parecer da revisão de 23/12 (13 estaduais), parte 2: rebaixamento (item 2) — 24/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 2 (rebaixamento), nos 26 estaduais que marcam rebaixados (o
Paulista tira os dele da A2). Regras novas no `coleta/comum/COMECE-AQUI.md`, seção 6, "Rebaixados pelo texto da página".

1. **O pacote lê o rebaixamento do texto da página** (`coleta/comum/rebaixamento.py`, chamado no `gravar` dos 26
   `pacote.py`; BRPI1-009, BRAC1-004, BRES1-001, BRES1-002, BRTO1-001 e BRAP1-001, altos). Antes, só a marca "Relegated"
   na linha da tabela. Agora, por edição:
   - **rebaixamento cancelado** na página, ou na do ano seguinte ("1996 Relegation was cancelled"): ninguém cai;
   - **nomes escritos no texto** ("Picos e Corisabbá rebaixados", "*** São Mateus relegated ***"): caem;
   - **regra escrita** ("bottom 2 are relegated", "os dois últimos são rebaixados", "a pior equipe"): caem os N últimos
     da classificação final, só quando as marcas e os nomes não chegam a N, e só os que não jogam a edição seguinte;
   - **regra por grupo** ("os dois piores de cada grupo"): os N últimos de cada grupo da 1ª fase.
   O log de cada estado (`docs/coleta/bra-<uf>-1.md`, no ano) diz de onde veio cada rebaixado.
2. **Os anos que a revisão listou:**
   - PI 2016, 2020, 2023, 2024 (Picos e Corisabbá) e 2026 (Parnaíba);
   - AC 2015, 2016, 2024 (Andirá, Atlético e Náuas) e 2026 (ADESG e São Francisco);
   - ES 1988 (São Mateus), 2008, 2018, 2025 e 2026; 1996 cancelado (saem Mimosense e Vitória);
   - TO 2009, 2016, 2018, 2020 e 2026;
   - AP 2024 e 2026 (Macapá e Cristal); 2007 cancelado (saem Santos e São Paulo).
3. **Ficaram para a revisão decidir** (o log diz "não marcado"). Nesses anos, o último pela regra joga a edição seguinte:
   ou caiu e voltou logo (2ª divisão no fim do mesmo ano, ou 1ª divisão aumentada), ou a classificação final não é a
   ordem do rebaixamento.
   - **Casos:** AC 2018 e 2019, TO 2016 e 2024, RJ 2015 e 2018, RS 1968 e 1989, PR 1981, 1992 e 1994, CE 2022, SC 2015
     e 2016, PE 1986, 2020 e 2023, PA 2008, MT 2009, AM 2015, RN 2020, PB 2024 e SE 2020.
   - **Se a revisão quiser marcar quem a página manda,** mesmo jogando o ano seguinte, é só dizer. A regra muda num lugar
     só.
4. **Achados novos:**
   - **MG 2026:** o Atlético-MG estava marcado como rebaixado. Uma linha da tabela tinha um erro de digitação
     (Itabirito "8 2 2 5" em 8 jogos), a tabela partia e o Athletic virava o Atlético. Corrigido em `rsssf_mg1.py`.
     Agora caem Democrata-GV e Athletic Club, e as tabelas divergentes do Mineiro vão de 196 para 194.
   - **MG 2013:** o América-TO ("Relegated/Withdrew spot") também cai.
   - **Falsos evitados:**
     - PR 1994: "Grêmio Maringá e Toledo foram rebaixados para o Grupo B" é troca de grupo da 1ª divisão;
     - RO 2013: o "relegation was cancelled" é só do Moto Clube, que desistiu; o Ji-Paraná cai.
5. **Números:** 107 edições mudam de rebaixados nos 26 estaduais (GO nenhuma). Jogos iguais nos 26. Teste de carga OK
   nos 26.

**Agente 1:** recarregar os 26 estaduais (só a classificação final muda; no MG, também as tabelas publicadas de 2026).
**Revisão:** os ids acima ficam para reconferir com as próximas partes; o item 3 pede a sua decisão.


## Parecer da revisão de 23/12 (13 estaduais), parte 3: punições e bônus (item 3) — 24/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 3 (punições), nos 27 estaduais. Regras novas no
`coleta/comum/COMECE-AQUI.md`, seção 6, "Punições e bônus pelas tabelas publicadas".

1. **Os ajustes de pontos saem das tabelas da página** (`coleta/comum/punicoes.py`, chamado nos 27 `importar.py`;
   BRMA1-003, BRSE1-004). Antes, `ajustes = {}` e `ajuste_pontos` 0 em todas as linhas. Agora:
   - vale a última tabela de cada fase e grupo, se ela conta os pontos do ano;
   - a linha dá ajuste quando J, V, E, D e os gols batem com os jogos lidos e só os pontos diferem. Se não batem, a linha
     só vale quando a página fala em pontos descontados ou em bônus;
   - a classificação geral dá o total do clube, sem somar de novo o da fase;
   - linha fora da ordem da tabela é erro de digitação e não entra (67 casos no log, como o "06. Galícia 25" do BA 1947);
   - o ajuste de cada fase entra nos pontos dessa fase e no total da classificação.
   O log de cada estado diz cada ajuste, com os pontos da página e a conta.
2. **O leitor de tabela lê a coluna de pontos perdidos** entre J e V ("6.Tuntum 14 -6 5 4 5 19- 23 13": ma2024, pi2023,
   rn2024, ro2022). Antes, a tabela inteira se perdia.
3. **Os casos da revisão:**
   - **MA:** 1988 Tocantins −10, 1996 Americano −5, 2012 (Cordino −6, Moto Club −6, São José −3, pela classificação geral
     da página) e 2024 Tuntum −6 (agora 6º, com 13).
     - 2010 Bacabal (W.O.) não é ajuste de tabela: fica com os W.O. do item 6 ou com os altos do MA.
   - **SE:**
     - 1990 Estanciano −5, 2005 Maruinense −3 e 2009 Olímpico −6;
     - 2010: Sergipe, Guarany, Sete de Junho e Riachuelo, −3 cada;
     - 2012 São Domingos −3 e 2015 Coritiba +3.
   - **DF 1974** (BRDF1-002, alto): não é punição. Os jogos do Unidos de Sobradinho tiveram os pontos revertidos para os
     adversários. Ele vai jogo a jogo, pela D-15, com os outros altos do DF (BRDF1-001 e BRDF1-003).
4. **Vices:** nenhum mudou. Três ficaram com a Wikipédia porque os ajustes mudariam o 2º da tabela:
   - GO 1958 (D-56 b);
   - PA 1980 (a página também dá o Remo, 2º do quadrangular, empatado com a Tuna, que tinha 2 de bônus);
   - BA 1985 (o −2 do Bahia no 1º turno não tem nota na página).
5. **Números:**
   - 442 ajustes em 282 temporadas dos 27 estaduais;
   - jogos iguais nos 27;
   - Série C, Série D, Copa do Brasil e A2 (o mesmo leitor de tabela) iguais;
   - teste de carga OK nos 27;
   - 103 linhas com pontos diferentes que não fecham com os jogos ficaram sem ajuste, no log.

**Agente 1:** recarregar os 27 estaduais (classificação final e tabelas publicadas). **Revisão:** os ids acima ficam para
reconferir; os 103 "sem ajuste" e os 67 "fora da ordem" estão no log de cada estado, se quiser conferir.


## Parecer da revisão de 23/12 (13 estaduais), parte 4: datas (item 5) — 24/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 5 (datas), no leitor comum: os 27 estaduais, Série C, Série D,
Copa do Brasil e A2. Regras novas no `coleta/comum/COMECE-AQUI.md`, seção 6, "Datas".

1. **O leitor comum (`rsssf.ler`):**
   - **a rodada sem data não herda a de cima** (DF, MS e SE 1997, RO 1999, RR 2023; BRSE1-007, BRRR1-004). Nenhuma
     página põe a data antes da linha da rodada; conferi nas páginas de todas as coletas do Brasil;
   - **a data na linha do título dos jogos** vale para os jogos de baixo: "First Leg [Jul 13]", "Leg 1 [Jan 24, 1954]",
     "First Legs [May 28]" (BRSE1-006, BRDF1-010, BRMS1-005). "Desempate [..]" continua título de fase;
   - **o ano no fim de várias datas vale para todas:** "[Mar 04 and 11, 1951]", "[Apr 12, 19 and 26, 1953]"
     (BRSE1-005; as finais de 1950 e 1952 do SE saem com o ano certo);
   - **o dia colado ao mês** ("[Apr13]", SE 2006) é lido.
2. **`datas_corrigidas.aplicar`:**
   - a linha que a página agora já resolve vai para o log ("podem sair do arquivo": 10 linhas, em ES, GO, RO, SC e SE;
     ficam no arquivo por enquanto);
   - a linha cujo jogo perdeu a data herdada vale para o único jogo do confronto, com o mesmo placar, sem data (RS 1995,
     SC 1963, PR 1998).
3. **Números:**
   - 176 confrontos mudam de data nos estaduais, 73 deles no SE;
   - jogos que entravam duas vezes (a versão da página sem data e a do ogol com data) agora se juntam: BA 1997, na
     semifinal Bahia x São Francisco (8.637 → 8.635 jogos), e RN 2006, com Alecrim x São Gonçalo (5.740 → 5.739);
   - Série C 1992: duas datas mudam um dia, pela página ("Leg 2 [Jun 14]", "Leg 1 [May 10]"; antes valia o ogol);
   - Série D, Copa do Brasil e A2 iguais;
   - teste de carga OK nas 31 competições.
4. **Para o item 6 (junção com o ogol), anotados aqui:**
   - **PB 1963:** a página escreve "1963" no bloco de janeiro inteiro, inclusive nas finais; o Futebol Nacional dá as
     finais em 1964. Ficou a página; é o caso "FN contra a página";
   - **AL 1997:** o CSA 1-2 CRB de 02/06 (2º turno) ganha a data do ogol de outro jogo (18/06);
   - **RN 2006:** o Alecrim 3-2 São Gonçalo fica sem data, porque o jogo do ogol (08/03, mando invertido) se junta, mas
     a data dele não entra.

**Agente 1:** recarregar os 27 estaduais e a Série C. **Revisão:** os ids acima ficam para reconferir.


## Parecer da revisão de 23/12 (13 estaduais), parte 5: junção com o ogol (item 6) — 24/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 6 (`juntar_ogol` e `sem_repetidos`), nos 27 estaduais. Regras
novas no `coleta/comum/COMECE-AQUI.md`, seção 6, "Junção com o ogol".

1. **A data do ogol não passa mais por cima da da página sem 3ª fonte** (BRRN1-004, BRRN1-006, BRPB1-004, BRDF1-004).
   - **Quando ainda vale a do ogol:** dia e mês trocados na página; o Futebol Nacional dá a do ogol (até 40 dias); a data
     da página não é a do jogo (um dos clubes tem outro jogo nela: a data do turno em todos os jogos, Gaúcho 1980).
   - **A 3ª fonte** é o Futebol Nacional: o arquivo da coleta ou, sem ele, o da revisão, só para consulta. Ela confere a
     data, o placar e o começo dos nomes. Não vale quando outro jogo da página, do mesmo confronto, já está naquela data.
   - **O ano errado é do ogol** quando a página está no ano da temporada (RN 2001: seis jogos que o ogol põe em 2002).
   - **Os casos da revisão:** RN 2006 (54 jogos), 2007, 2011, 2012 e 2013; PB 2007 (25/02) e os outros anos; DF 2006 (o
     Ceilândia 1-2 Luziânia da fase final volta). O BA 2007 confirma a regra: lá o Futebol Nacional dá as datas da página,
     e o ogol estava errado em 76 jogos.
2. **O casamento:**
   - **O jogo do ogol que é de outro jogo da página não casa.** Quando outro jogo do confronto, ainda sem par e com o
     placar dele, está mais perto e o tem como melhor candidato, o jogo da página tenta o próximo candidato livre (DF 2006,
     MG 1976, PR 2001).
   - **O placar do ogol só corrige o da página a até 7 dias** (13 casos no log ficam com o da página; AM 1980: o vice
     mudava por um placar tirado de outro jogo).
   - **Nomes por fase:** o jogo do ogol com o mando invertido também vota (RJ 2007: o "Flamengo" da final do 1º turno
     virava o Vasco, e a final saía em dobro).
3. **Números:**
   - 564 confrontos mudam de data nos 27 estaduais;
   - no log, 977 casos "sem 3ª fonte, fica a da página" e 47 em que o Futebol Nacional confirma o ogol;
   - jogos:
     - saem duplicatas do ogol: RN −2, MG −2, CE −2, PE −1, PA −1, MA −1, AL −1;
     - voltam jogos que sumiam: DF +1 (BRDF1-004) e SE +1 (Itabaiana x Boca Júnior de 2017, na 1ª fase e no hexagonal);
     - entra um jogo do ogol que a página não traz: RO +1, Guajará 0-0 Vilhenense de 28/04/2018 (provavelmente a volta).
   - Série C, Série D, Copa do Brasil e A2 iguais. Teste de carga OK nas 31 competições.
4. **Correções que mudaram com a regra:**
   - **Saíram, sem objeto:** SP 1979 (Ponte Preta 2-1 Guarani: a data errada era a do ogol; a página dá 27/01/1980) e SP
     1998 (Portuguesa Santista x Juventus: cada jogo já fica no seu dia).
   - **Mudou de chave:** SP 1995 (Santos 4-2 Ponte Preta de 09/03 na página vira 4-1 em 20/03).
   - **`datas_corrigidas` e `fases_corrigidas`:** a linha feita sobre a data antiga do ogol acha o jogo pelo confronto e o
     placar; a de um jogo com data não se aplica quando outro jogo do confronto já está na data certa (RJ 2000).
   - **Páginas:** PB 2002 (a data do jogo refeito vinha na linha da nota do abandonado) e RS 1989 (o Esportivo 1-1 Inter
     escrito duas vezes).
5. **Ficam para os lotes dos estados (partes 9 a 11):** os casos "Futebol Nacional e Bola contra a página" (BRAP1-002,
   BRMA1-005, BRSE1-008, BRDF1-005). São correções jogo a jogo, a conferir na Bola.
6. **Para a revisão conferir:**
   - **PB 1963:** a página diz 1963 em todo o bloco de janeiro; o Futebol Nacional dá as finais em 1964;
   - **Série C 1992:** duas datas da página;
   - **SP 1990:** a página dá a data de cada jogo, e o ogol, outra, um mês depois; ficou a página.

**Agente 1:** recarregar os 27 estaduais. **Revisão:** os ids acima ficam para reconferir.


## Parecer da revisão de 23/12 (13 estaduais), parte 6: fases e classificação (item 7) — 25/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 7, nos 27 estaduais. Regras novas no
`coleta/comum/COMECE-AQUI.md`, seção 6, "Fases e classificação".

1. **Eliminados no mata-mata pela campanha toda (D-02 A; RC5-014, BRMS1-002).** Os pontos "sem a fase classificatória"
   só desempatam quando há fase de liga da 1ª em diante. Sem ela, eram os pontos do próprio mata-mata.
   - **MS 2000:** 3º Corinthians (Bataguassu), 4º Paranaibense.
   - **MS 2011:** 3º Comercial, 4º Naviraiense, 5º Maracaju, 6º Águia Negra, 7º Ivinhema, como sugerido.
   - **Pela mesma regra:** SC 1953 (Cruzeiro 5º) e RS 1928 (Nacional 4º, Guarany 5º).
   - **O RC5-014 de fase final de liga** (CE 2004, 2009, 2011, 1994, 1948; pontos da última fase quando ela é de liga) não
     mudou nesta parte. Conferir se a "Final standings" da página deve vencer (ela já vence quando fecha com os jogos e
     começa pelo campeão e pelo vice).
2. **Título dividido sem vice (D-07; RC5-005/006 chegam ao código copiado; BRSE1-003).** Nos 26 `pacote.py`: `vice`
   vazio em `edicoes.csv` e ninguém "vice" na classificação, salvo `VICES_MANUAIS`.
   - **Mudam:** SE 1982 (sai o Confiança), CE 1992 (sai o Guarani de Juazeiro) e PR 1980 (sai o Londrina).
   - **Fica como está:** o Paulista 1973, com o vice da decisão (Palmeiras).
3. **Fase a mais que se fundia com a anterior:**
   - **MA 1980 (BRMA1-001):** a "FINAL STAGE" (triangular) separada do "3º Turno - Final". Vice Maranhão, 2º Maranhão e
     3º Moto Club (`VICE_PELA_TABELA`: página, Futebol Nacional, campeoesdofutebol e Bola; só a Wikipédia dá o Moto).
   - **MA 1977 (BRMA1-002):**
     - fases "5º Turno" (28 jogos), "Fase final" (15) e "2º Turno - Desempate";
     - classificação: 3º Maranhão, 4º Sampaio, 6º São José;
     - vice Bacabal, como antes.
   - **SE 2018 e 2016 (parte do BRSE1-008):** a página só tem a 1ª fase. Os jogos do hexagonal, que só o ogol tem (código
     "HXF"), iam para a 1ª fase e agora vão para a "Segunda fase". A data da 1ª final de 2018 fica para o lote do SE.
4. **Resumo do Futebol Nacional com duas linhas no ano (BRMA1-007):** MA 1927 vice Sampaio Corrêa e 1928 vice Luso
   Brasileiro, pela Wikipédia e pela linha "(AMEA)" do Futebol Nacional.
5. **Números:**
   - nenhum jogo entra ou sai nos 27;
   - mudam de fase 45 jogos do SE (2016 e 2018);
   - mudam de classificação 10 temporadas e de vice 6 edições.
   - Teste de carga OK nos 7 que mudaram (MA, MS, SE, CE, PR, RS, SC).

**Agente 1:** recarregar MA, MS, SE, CE, PR, RS e SC. **Revisão:** os ids acima ficam para reconferir.


## Parecer da revisão de 23/12 (13 estaduais), parte 7: vice (item 8) — 25/12/2026

Do parecer de 23/12 (`docs/revisao/bra-<uf>-1.md`), o item 8, nos 27 estaduais. Regras novas no
`coleta/comum/COMECE-AQUI.md`, seção 6, "Vice e linhas que o leitor engolia".

1. **Quando a página traz a final, ela vence as listas.**
   - **RN 2002 (BRRN1-001):** vice Coríntians-RN e 2º na classificação; o ABC fica em 4º (caiu na semifinal). Saiu a
     entrada de `VICES_MANUAIS` (lista da RSSSF e Futebol Nacional, que erram juntos).
   - A semifinal "Coríntians 2-1* 1-0 São Gonçalo" não era lida, por causa do "*". No lugar, o ogol punha o 1-1 de
     05/06 (agora São Gonçalo 0-1 Coríntians, como na página).
   - **PB 1932 (BRPB1-001):** o vice Internacional já vinha desde a parte 1 (`VICE_PELA_TABELA`, 25 jogos lidos).
   - **Conferência de todas as edições com final na página:** onde o vice não é o outro finalista, há motivo escrito.
     - GO 2000: o Vila Nova teve os jogos anulados;
     - MT 2001: o Mixto não foi à 2ª final;
     - PA 1924 e PB 2011: classificação final da página e listas;
     - RR 2003: decisão do Guilherme;
     - SC 1960: a "Final" é a da Zona Sul.
     - PB 2011: a fase "Final" é a do 2º turno. Ver se o nome da fase está certo.
2. **Linhas com placar que sumiam sem aviso (continuação do item 1):** o detector pega agora o placar com marca de nota
   ("2-1*") e a série de dois ou três jogos numa linha.
   - **GO 1998:** três séries das quartas, 7 jogos;
   - **PI 2006:** a final do 2º turno, River x Parnahyba, 03/11 e 06/11; o ogol dá as mesmas datas;
   - **SE 1951:** a final estadual, Confiança x Passagem, com o W.O. do 3º jogo, 3 jogos;
   - **RN 2002:** a semifinal.
3. **O leitor engolia títulos, rodadas, tabelas e jogos.** A continuação dos autores dos gols puxava as linhas de baixo
   sempre que o texto não terminava em "]", mesmo com o colchete fechado ("[*] nota ...", "[autor] - 2nd leg"). Agora só
   vale com o colchete aberto, e para na linha que abre bloco. Mudou:
   - **fases:**
     - PR 1992: a "Segunda fase" saía no 2º turno, 24 jogos;
     - RS 2008: semifinais saíam nas quartas;
     - MS 1988: semifinais saíam no 2º turno;
     - RN 1930: turnos e fase final;
     - RJ 1924 da LMDT: Séries A e B separadas;
     - GO 1998: semifinal;
   - **datas:** PB 1956 (W.O. Auto Esporte x Botafogo em 24/03/1957), PE 1986 (América 2-1 Íbis em 23/04), RJ 1925
     (Engenho de Dentro 5-0 Americano em 08/11, data da ficha);
   - **jogos:** RN 1928 (os dois não realizados de 06/02/1929, "n/p");
   - **punições lidas das notas:** MA 1988 (Imperatriz e Maranhão +1 de bônus), PR 1992 (Pato Branco −5);
   - **tabelas:** RJ 1940 vale a classificação geral publicada; RJ 1933 da AMEA tem uma tabela nova, que diverge em 7
     clubes e decide o W.O. Cocotá x Mavilis do ogol;
   - **RJ `wo_do_ogol`:** o vencedor do W.O. do ogol sai da tabela com os clubes dos W.O. (1924 LMDT: os 4 W.O. da Série C
     ficam).
4. **Números:**
   - jogos: GO +7, SE +3, RN +2, RJ +1 (W.O. de 1933 AMEA); os outros 23 estaduais sem jogo a mais ou a menos;
   - Série C, D, Copa e A2 iguais;
   - teste de carga OK nos 11 que mudaram (GO, MA, MS, PB, PE, PI, PR, RJ, RN, RS, SE).
5. **Para o lote do RN (parte 9 a 11):** RN 2002 tem dois jogos só do ogol (17/04 São Gonçalo 0-0 Coríntians e 21/04
   Coríntians 2-2 São Gonçalo, código "F"), provavelmente uma final da 1ª fase que a página não traz. Já estavam no pacote;
   o de 21/04 fica na "Fase final".

**Agente 1:** recarregar GO, MA, MS, PB, PE, PI, PR, RJ, RN, RS e SE. **Revisão:** os ids acima ficam para reconferir.


## Parecer da revisão de 23/12 (13 estaduais), parte 8: outros (item 9) e D-228 — 25/12/2026

Do parecer de 23/12, o item 9, nos 27 estaduais e nas Séries C e D, na Copa do Brasil e na A2. Regras no
`coleta/comum/COMECE-AQUI.md`, seção 6, "Outros (revisão de 23/12, item 9) e intervalo de datas (D-228)".

**Aviso:** o commit da parte 7 (`b1516f86`) levou o código e os pacotes da Série C, da Série D e da Copa, mas não os
pacotes dos estaduais: o filtro da lista de arquivos não aceitava o "1" de "bra-go-1". Os pacotes dos estaduais da parte 7
(GO 1998, PI 2006, RN 2002, SE 1951, PR 1992 e os outros do recado da parte 7) vão neste commit.

1. **Autores dos gols (`gols.py`):**
   - **"/OG":** "Acrinelson/OG" é gol contra; eram 157 gols gravados como normais, em 23 estaduais. Agora: 0.
   - **"?" do minuto desconhecido:** sai do nome ("Bararu ?p" = pênalti sem minuto, "Azevedo ?f" = falta, "Zé Rebite ??",
     "Ivan ?/"). O "?" sozinho é autor desconhecido (jogador vazio, como em outras coletas). Sobra só "Aor?" (ES 1980), um
     acento perdido no nome.
2. **Artilheiro por contagem (D-75):** só com o calendário inteiro do ogol ou com outra fonte que confere; o autor
   desconhecido não conta.
   - **Saem:** RR 1953, 1954, 1970 (Roberto, Augusto e Nelson, 1 gol), 1977 (Palhetinha, 1 gol) e 1978; AC 1973; DF
     1971-1973 e 1975; BA 1939.
   - **Fica:** RS 1948 (Wikipédia e Futebol Nacional).
   - **Para o lote do RR:** 2022 com Rian e Fininho só (BRRR1-002).
3. **Tabelas publicadas repetidas:** sai a tabela igual a outra da mesma fase e a que está toda dentro de outra. Com a
   mesma linha (todos os números) duas vezes na fase, as temporadas caem de 525 para 60. As 60 restantes são a mesma tabela
   com pequenas diferenças (BA 2007: o 3º e o 4º trocados; lista no fim do log de conferência de cada estadual).
4. **Observação do `competicao.json`:** PB, MA, SE, MS e RR tinham a do Potiguar. Agora cada um tem a sua; o PB, que já está
   no banco, muda na recarga.
5. **"(Cidade)" x "-UF" (BRSE1-001):** o Santa Cruz (Estância) passa a ser o Santa Cruz-SE do banco (o da Taça Brasil de 1960
   e 1961; 403 jogos de 1947-1990 mudam de nome). A busca em todos os estaduais só achou esse caso. A regra nova (nome sem
   a cidade, mesma cidade no banco) vale para clube novo; o cadastro comum fixa o nome já dado.
6. **D-228 (intervalo de datas):** "[Feb 5-7]", "[Mar 31-Apr 2]" e "[Feb 3-Mar 10]" deixam o jogo sem data, com "data entre
   05/02 e 07/02 (a página dá só o intervalo)". Na coleta Brasil são 9 linhas de rodada, em PE 2000 e 2001, SP 1998, A2 1999
   e Copa 1999.
   - Antes, "[Feb 5-7]" já deixava sem data, mas sem a nota, e "[Mar 31-Apr 2]" dava o 1º dia.
   - Nos jogos em que o ogol tem o dia, vale o dia do ogol, como em todo jogo sem data na página. Nenhum jogo mudou de data.
7. **Números:**
   - jogos iguais aos da parte 7 (os pacotes vão juntos) e o SE com o Santa Cruz-SE;
   - nas 31 competições mudam gols, artilheiros e tabelas publicadas.

**Agente 1:** recarregar os 27 estaduais, a Série C, a Série D, a Copa do Brasil e a A2. **Revisão:** os ids acima ficam
para reconferir.


## Parecer da revisão de 23/12 (13 estaduais): os 17 altos — 25/12/2026

Ordem do Guilherme de 25/12: primeiro os 17 altos dos estaduais novos (`docs/revisao/recado-rc6-2026-12-15.md`, seção
"Agente 2, coleta Brasil (23/12)"), com as decisões D-176 a D-194. Situação de cada um, conferida no pacote:

| id | feito em | como está no pacote |
|---|---|---|
| BRPB1-001 | parte 1 (`09984b23`) | PB 1932 vice Internacional (`VICE_PELA_TABELA`; tabela da página e Futebol Nacional) |
| BRPB1-011 | parte 1 | os 11 W.O. de 1936-1937 com o vencedor certo; 1937 Palmeiras 6º e Pitaguares 7º, como a página |
| BRRO1-001 | parte 1 | os 8 W.O. "W0-0" de 1992-1996 entram; RO 1996 Ariquemes 4º |
| BRDF1-001 | parte 1 | os 11 W.O. ("X WO x 0 Y", "won") entram: 1970 1, 1973 6, 1974 1, 1975 1, 1988 2 |
| BRPI1-009 | parte 2 (`7074a002`) | rebaixados 2016, 2020, 2023, 2024 e 2026 |
| BRAC1-004 | parte 2 + hoje | rebaixados 2015, 2016, 2024 e 2026; hoje 2018 (São Francisco) e 2019 (São Francisco e Náuas), pela regra da página, como a sugestão (eles jogam o ano seguinte; `mesmo_jogando`) |
| BRES1-001 | parte 2 | rebaixados 1988, 2008 (com o CTE Colatina), 2018, 2025 e 2026 |
| BRES1-002 | parte 2 | 1996 sem rebaixado (cancelado) |
| BRTO1-001 | parte 2 | rebaixados 2009 (os 4 últimos, a página), 2018, 2020 e 2026 |
| BRAP1-001 | parte 2 | rebaixados 2024 e 2026; 2007 sem (cancelado) |
| BRMA1-001 | parte 6 (`f416554f`) | MA 1980 vice Maranhão, 3º Moto Club; a fase final à parte |
| BRRN1-001 | parte 7 (`b1516f86` e `e9559478`) | RN 2002 vice Coríntians-RN |
| BRPI1-001 | hoje | D-176 A: a lista fica; a divergência do Bola n@ Área e do Campeões do Futebol na observação das 10 edições |
| BRAC1-001 | hoje | D-178 B: as 17 edições de 1919-1946 do pacote com `oficial` "não" e o aviso na observação (os títulos contam desde 1947) |
| BRRN1-002 | hoje | D-180 B: 1920 América/ABC, 1921 Centro (Atlético Potiguar)/ABC e 1926 América/ABC co-campeões, sem vice, com nota; 1924 como está |
| BRRN1-003 | hoje | D-181 B: vice 1998 América-RN e 2000 São Gonçalo-RN, com nota |
| BRDF1-002 | hoje | 1974 pela "CLASSIFICAÇÃO FINAL" publicada: 1º Pioneira 20, 2º Jaguar 16, 3º CEUB 9, 4º Humaitá 8, 5º Relações Exteriores 7, 6º Unidos 0, 7º Luziânia 0; os jogos com o placar de campo e nota da reversão |

**Também hoje:**
- **Edição só com pódio e título dividido:** o vice da lista não pode ser um co-campeão. O RN 1926 tinha o ABC campeão e vice.
  Os vices dados por decisão em título dividido ficam (BA 1938, BA 1999, SP 1973).
- **DF 1974:** a coluna do saldo (SG) da tabela era lida como os pontos.

**Mudam:** AC, DF, PI, RN; os outros 23 estaduais iguais. Teste de carga OK nos 4.

**Para o Guilherme (regra de 25/12, vice sem decisão):** antes desta regra, as partes 6 e 7 mudaram vices sem decisão D-
própria, pelos achados da revisão:
- **título dividido sem vice (D-07; RC5-005/006, BRSE1-003):** SE 1982 (o Confiança sai), CE 1992 (o Guarani de Juazeiro
  sai) e PR 1980 (o Londrina sai);
- **pela página:** MA 1980 Maranhão (BRMA1-001), MA 1927 Sampaio Corrêa e 1928 Luso Brasileiro (BRMA1-007), RN 2002
  Coríntians (BRRN1-001).

Se algum deve voltar, é só dizer.

**26/12: o Guilherme confirmou os 7 vices** (ficam como estão). O recado dos 17 altos já foi à revisão.

**Agente 1:** recarregar AC, DF, PI e RN (depois da reconferência). **Revisão:** os 17 ids acima ficam para reconferir.


## Parecer da revisão de 23/12 (13 estaduais): médios e baixos, lote 1 (RN, PB e MA) — 26/12/2026

Ordem do Guilherme de 25/12, 2º item: os médios e baixos do recado de 23/12, em lotes por estado. Lote 1: Potiguar,
Paraibano e Maranhense, com as decisões D-182 a D-185. Nenhuma mudança de campeão ou vice sem decisão D-.

**Potiguar (`bra-rn-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRRN1-001 a 003 | altos (`dfd9b513`) | |
| BRRN1-004 | feito (parte 4) | conferido: 2006 com as datas da RSSSF (rodadas 2 e 3 em 01 e 05/02); 2007 quartas de ida em 28/03 |
| BRRN1-005 | feito | 2012 sem a semifinal repetida, e com o mando e o placar do ogol e da Bola (ABC 1-2 América; a página troca os clubes); 2001 sem o jogo repetido; as finais de cada turno na fase delas ("1º Turno - Final") |
| BRRN1-006 | feito (parte 4) | 2001 sem datas de 2002 |
| BRRN1-007 | feito | 1993 e 1999 com as finais dos turnos ("Stage finals", "First Stage / Final") à parte da final do campeonato; o mesmo em 2001, 2003, 2008, 2010, 2011 e 2012 (os 2º turnos de 2010 e 2011 estavam dentro da final do 1º) e a final do campeonato à parte em 1991, 1994 e 1996 ("LEAGUE FINALS") |
| BRRN1-008 | feito | 1997: o jogo adiado é de 01/07 (leitor comum: a data no título "Postponed Match Round 2 [Jul 1]"; mudou também AL 1997, 3 jogos, e MT 1997, 1) |
| BRRN1-009 | em parte | duas fontes de fora contra a página, com nota: 2002 São Gonçalo 1-1 Coríntians (05/06), 2008 Potyguar Seridoense 2-1 Alecrim e 2012 (BRRN1-005). Ficam como a página: 2004 América 5-0 Coríntians e 2006 São Gonçalo 3-0 Macau e Baraúnas 4-1 Alecrim (a página traz os autores de todos os gols); 2005 ASSU 4-1 Potiguar e 2010 Potiguar 2-2 América (fontes empatadas: o Futebol Nacional dá 4-1 e o ogol 2-2, como a página); 2012 América 4-1 Alecrim (só a Bola contra; o ogol dá 4-1); 2014 ABC 4-1 Coríntians (só o ogol contra; Bola e Futebol Nacional dão 4-1); 1999 Pauferrense 6-2 América (só o Futebol Nacional contra); 2005 Coríntians 5-1 Pauferrense (ogol e Bola dão 5-1) |
| BRRN1-010 | feito | sem artilheiro em 1943, 1952, 1955, 1978, 1995 e 2013 (D-75), com o que a RSSSF e o Futebol Nacional dão na observação |
| BRRN1-011 | D-182 A | Santa Cruz e Força e Luz antigos separados dos de hoje (como estava) |
| BRRN1-012 | não é erro (a revisão) | 1956 com a nota do vice dividido no Futebol Nacional |
| BRRN1-013 | feito | as entradas de clubes de fora saíram de `clubes_<uf>1.py` nos 13 estaduais novos (no ES ficam os dois Linhares) |
| BRRN1-014 | feito (parte 1) | conferido: 1943 Atlético Potiguar, 1951 Riachuelo e 1981 Baraúnas vencem o W.O. |

Fica também: 2002, os dois jogos só do ogol (17/04 São Gonçalo 0-0 Coríntians e 21/04 Coríntians 2-2 São Gonçalo,
um na "Primeira fase", o outro na "Fase final"). A Bola também os traz (como "Classificação"), mas a página não, e a
tabela da 1ª fase da página não os conta; a fase deles fica para uma 3ª fonte.

**Paraibano (`bra-pb-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRPB1-001, 011 | altos | |
| BRPB1-002 | feito (parte 1) | os 61 jogos com resultado sem placar entram (1932: 37 jogos) |
| BRPB1-003 | D-183 C | vices 1976 Desportiva Borborema, 1989 Nacional de Patos e 2001 Atlético de Cajazeiras (`VICES_MANUAIS`; o 2001 saiu de `SEM_VICE` e o 1989 de `VICE_PELA_WIKI`); 1936, 1937, 1943, 1944, 1950, 1953 e 1958 mantidos, com a nota do que a Bola e o Campeões do Futebol dão |
| BRPB1-004 | feito (parte 4) | |
| BRPB1-005 | em parte | duas fontes contra a página, com nota: 2002 Vila Branca 2-1 Sousa, 2008 Esporte de Patos 3-2 Atlético e Atlético 1-3 Sousa. Fica: 2003 Atlético 1-1 Sousa (a página traz os dois autores); os outros cinco têm só uma fonte contra |
| BRPB1-006 | não é erro do leitor | 1929: o Futebol Nacional tem quatro registros de 21/07 (Vasco x Palmeiras 2-2, um W.O. para cada lado, e um W.O. contra o Cabo Branco), cada um com o seu código; sem a tabela, ficam como estão, com nota |
| BRPB1-007 | não feito | 1986: sem Futebol Nacional, ogol ou Bola nesse ano; fica para a Hemeroteca |
| BRPB1-008 | feito | sem artilheiro em 1938, 1965 e 2003 (D-75), com nota |
| BRPB1-009 | não é erro | o jogo 9017687 está no calendário do ogol de 2002, com o ano 2022 trocado (fase QF); a Bola dá o mesmo jogo, 01/05/2002 Vila Branca 2x1 Sousa, e o 05/05 Sousa 6x2 Vila Branca. O link fica (e o placar 2-1, BRPB1-005) |
| BRPB1-010 | não é erro (a revisão) | |
| BRPB1-012 | feito (parte 8) | |

**Maranhense (`bra-ma-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRMA1-001 | alto | |
| BRMA1-002 | feito (parte 6) | |
| BRMA1-003 | feito (parte 1) | |
| BRMA1-004 | feito | 1975: o triangular final (Sampaio 1-0 Ferroviário, Ferroviário 1-0 Moto, Sampaio 1-0 Moto) do Futebol Nacional, como no Capixaba (`JOGOS_DO_FN`; arquivo baixado pela revisão, copiado para `data/coleta/bra-ma-1/futebolnacional/1975.json`). Campeão e vice iguais |
| BRMA1-005 | em parte | 2005-05-08 Santa Inês 3-2 Moto Club (os dois gols do outro lado são de jogadores do Moto; ogol, Futebol Nacional e Bola dão o Moto); 1982 "[Nov 23, 1981]" vira 23/11/1982. Já estavam certos (partes 4 e 5): 2005 Imperatriz x Sampaio em 05/05, 2008 rodada 8 em 28/09, a fase final de 2008. Ficam: 2005 Maranhão x Moto em 15 e 18/04 e 2008 os jogos de 29/06 (a página e o ogol de um lado, Futebol Nacional e Bola do outro), 2008 Chapadinha x Nacional (o Futebol Nacional dá 06/09 e a Bola 04/09) |
| BRMA1-006 | feito | 1999 com as fases da página: 1º turno (grupos A a D, 2ª fase com o grupo E e a decisão, repescagem com os grupos F e G), 2º turno (1ª fase, 2ª fase, fase final) e a final. Pela D-02, o Pindaré (32 pontos) passa de 12º a 5º. As tabelas que fecham passam de 3 a 7 |
| BRMA1-007 | feito (parte 6) | |
| BRMA1-008 | D-184 A | vices 1941 Sampaio Corrêa, 1944 Sampaio Corrêa, 1946 Maranhão e 1955 Sampaio Corrêa, com a nota |
| BRMA1-009 | D-185 A | Sírio e Syrio Brasileiro num cadastro ("Sírio-MA", com os jogos de 1933-1935) |
| BRMA1-010 | feito | os três "awarded 1-0" ficam W.O. sem gols, com o placar dado na nota (D-59); a nota de 1996 sem o "Round 2" da outra coluna. Em 1996 as tabelas da página contam os gols do W.O. (duas passam a não fechar nos gols) |
| BRMA1-011 | em parte | 1953 não é erro: o Futebol Nacional dá Henrique Santos, 13, como a RSSSF (a nota "Quarentinha, 13; Juvenal, 16" era do Baiano, copiada por engano em oito `pacote.py`: saiu de todos). 1967, 2017 e 2020 com a nota do Futebol Nacional (o mesmo jogador, outra contagem). 1990, 2025 e 2026 ficam sem artilheiro (só o Futebol Nacional dá) |
| BRMA1-012 | feito | `ano_fim` pelo último jogo (até o ano seguinte), nos 27 estaduais: 335 edições mudam (MA 1935, 1947, 1962, 1978 e 1990) |
| BRMA1-013 | feito (parte 8) | |
| BRMA1-014 | não feito | só o Futebol Nacional (que diz "com pendências") contra a página; fica para o ogol ou a imprensa |
| BRMA1-015 | feito (parte 4) | conferido: a final de 1997 em 07, 10 e 14/12 |
| BRMA1-016 | para o agente 1 | o Moto Club de Cobija (9636, bol-2) tem "Moto Club" como nome de época: conferir no painel depois da carga do Maranhense |
| BRMA1-017 | não é erro (a revisão) | |

**Mudam:** os 27 estaduais (o `ano_fim`, em 335 edições), com mais mudanças no RN, PB e MA (acima) e as datas dos jogos
adiados de AL 1997 (3) e MT 1997 (1). Séries C e D, Copa do Brasil e A2 rodadas de novo, iguais. Teste de carga:
OK nas 27 (o `testar_carga.py` de cada uma, com a cópia do banco apagada depois).

**Agente 1:** recarregar os 27 estaduais (depois da reconferência); conferir o BRMA1-016 na tela.

## Parecer da revisão de 23/12 (13 estaduais): médios e baixos, lote 2 (SE, DF e MS) e os novos da reconferência — 26/12/2026

Ordem do Guilherme de 25/12, 2º item, lote 2: Sergipano, Brasiliense e Sul-Mato-Grossense, com as decisões D-186 a
D-188, e os 10 achados novos da reconferência de 26/12 (RC5-283 a RC5-292: SE, PB e RN). Nenhuma mudança de campeão ou
vice sem decisão D-.

**Sergipano (`bra-se-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRSE1-001, 003, 005, 015 | feitos antes (reconferência) | |
| BRSE1-002 | feito | 1998: Itabaiana 2-0 Lagartense em 15/02; o Lagarto EC sai de 1998 (8 clubes) |
| BRSE1-004 / RC5-288 | feito | 2015 Coritiba -3 (-3 pontos; a correção da página põe a punição na coluna entre J e V); 2009 Itabaiana sem ajuste (28 pontos; a tabela da 2ª fase dava 0 ponto com 1 empate) |
| BRSE1-006 / RC5-283 | feito | 1950 final do interior em 11, 18 e 25/02/1951; 1953 em 31/01 e 14/02/1954 e a final estadual em 14, 21 e 28/03/1954; 1954 em 20 e 27/02 e 06/03/1955 e a final estadual em 13 e 27/03/1955 (leitor comum: o ano volta ao da temporada depois de "Leg 1 [Jan 24, 1954]"). Também: em 1954 e 1957 a final estadual sai como "Final" (a chave "Aracaju}" no lugar do colchete engolia o título "STATE FINALS", como em 1956); campeões e vices iguais |
| BRSE1-007 | feito | 1997: o "Vasco n/p Itabaiana" (adiado) sem data (leitor comum: adiado sem data no título não herda a data de cima) |
| BRSE1-008 | em parte | duas fontes contra a página: 2005 Itabaiana x Riachuelo em 30/04; 2009 São Domingos 3-0 Guarany (a página dá três autores), a 2ª fase em 25 e 29/04 e a final em 03/05; 2015 doze jogos um dia antes; 2018 o 1º jogo da final em 07/04 (Futebol Nacional e Wikipédia; o ogol dá 06/05). Ficam: 2005 Riachuelo 2-2 Olímpico (a página traz os quatro autores); 2015 Estanciano x Confiança (o Futebol Nacional dá 23/04, a Bola 22/04) |
| BRSE1-009 | em parte | 2010: Olímpico x Sergipe em 28/01, Sergipe 5-4 América em 25/02 e Itabaiana x Olímpico em 06/05; 2022: "Semifinal" e "Final". Fica: Itabaiana x São Domingos em 06/03 (a Bola dá 06/03, como a página; fontes empatadas) |
| BRSE1-010 | D-186 A | vices 1962 Vasco-SE, 1963 Sergipe, 1964 Santa Cruz-SE, 1965 América-SE, 1966 e 1967 Confiança, 1983 Estanciano (com a nota de que a tabela da RSSSF põe o Itabaiana em 2º; o Estanciano vai a 2º na classificação) |
| BRSE1-011 | feito | 1955: os três jogos da final pelo Futebol Nacional (D-60; `futebolnacional/1955.json`); campeão Sergipe e vice Santa Cruz, iguais |
| BRSE1-012 | em parte | as cidades de cada época do Olímpico/Pirambu no relatório (`docs/coleta/bra-se-1.md`, "Identidade dos clubes"). O nome de época "Olímpico" até 2000 fica para o agente 1: o pacote tem um nome por clube |
| BRSE1-013 | não feito | falta a 2ª fonte dos artilheiros do Futebol Nacional (D-75) |
| BRSE1-014 | feito (lote 1) | `ano_fim` pelo último jogo |
| RC5-287 | em parte | vitória sem gols de quem ganhou os pontos, com o placar de campo na nota: 1945 Sergipe x Palestra, 1947 Sergipe x Olímpico, 1948 Vasco x Sergipe, 1949 os oito do Confiança, 1974 Lagarto x Olímpico; PB 1965 União x Guarabira. Ficam com o placar de campo: 1954 Cotinguiba 1-1 Confiança ("Confiança apparently won the points") e 1998 Sergipe 0-0 Estanciano ("apparently awarded to Sergipe"): a decidir |
| RC5-292 | feito | 1987: o Lagarto 1-0 Estanciano suspenso de 07/06 sai (o 0-0 de 10/06 fica; a tabela do 2º turno conta 14 jogos) |

**Brasiliense (`bra-df-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRDF1-003 | feito | 1976: cada jogo do CEUB com a nota "partida anulada pela federação, com os pontos para o adversário; o placar é o de campo". A classificação final da página lista os jogos como foram jogados (CEUB 7º com 13 J e 23 pontos); o pacote a segue, com o Canarinho, que a tabela da página não traz |
| BRDF1-005 | feito | 2012 Luziânia 3-1 Brasiliense (Futebol Nacional, ogol e Bola) |
| BRDF1-007 | em parte | 1989: +1 de bônus na fase final para os três campeões de turno (Guará, Taguatinga e Ceilândia) e a regra de pontos dos turnos na observação. As tabelas dos turnos (3, 2, 1 e 0 pontos, com pênaltis) seguem divergentes na conferência: o pacote não tem pontos por fase nem ponto de pênaltis |
| BRDF1-008 | feito | 1982: 1º, 2º e 3º Turno (cada um com a "Fase final", o quadrangular) e a "Final"; 1984: "Nº Turno - Final" (o desempate de cada turno) e a "Fase final" à parte; 1988: "Semifinal" e "Final" |
| BRDF1-009 | D-187 A: para o lote 5 | junto com a D-192: as duas mexem no cadastro comum e nas Séries C e D e na Copa do Brasil, que estão no site |
| BRDF1-011 | feito | 1967 sem artilheiro (D-75), com as duas versões na observação |
| BRDF1-012 | feito | "Paulinho" (1971), "Aderbal" (1976) e "Wander" (1981) sem o traço |
| BRDF1-013 | não feito | o rótulo de fase e grupo de cada tabela pela posição na página é mudança no leitor comum; fica para depois (4 temporadas) |
| BRDF1-014 | feito (lote 1) | |

Também, por duas fontes contra a página: 2011 Formosa 2-1 Gama (ogol e Bola), 2005 três jogos e 2010 um jogo um dia antes
(Futebol Nacional e Bola).

**Sul-Mato-Grossense (`bra-ms-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRMS1-001 | D-188 A | 1986 vice Comercial, com a nota de que a Bola e o Campeões do Futebol dão o Corumbaense e parecem deslocadas de um ano em 1985-1987 |
| BRMS1-003 | não feito | 1999: só o Futebol Nacional contra a página (a Bola começa em 2002) |
| BRMS1-004 | feito | 2005 Maracaju 1-2 Operário (Futebol Nacional e Bola; a tabela da própria página dá ao Operário 33-12, que fecha com o 1-2) |
| BRMS1-007 | não feito | como o BRDF1-013 |

Também: 2008 Corumbaense 0-2 Misto (ogol e Bola) e a 1ª final de 2010 em 05/06 (Futebol Nacional e Bola).

**Novos da reconferência no Potiguar e no Paraibano**

| id | situação | como está no pacote |
|---|---|---|
| RC5-284 (PB) | feito | 1956: o replay em 17/03/1957 e a final em 02 e 09/03/1958 (página e Futebol Nacional; `ano_fim` 1958); 1963: o 2º turno e as finais em jan-fev/1964 (a página escreve 1963; o Futebol Nacional dá 1964) |
| RC5-285 (RN) | feito | 2006: saem os três jogos só do ogol com o mando trocado (Baraúnas x Potiguar, América x Alecrim, Macau x ASSU); a 9ª rodada fica sem data (o ogol dá 10 e 12/03, a Bola 05/03, a página nada) |
| RC5-286 (RN) | em parte | vitória sem gols de quem ganhou os pontos em 1943 (10 jogos, com o "Baependi lost all points"), 1944, 1947, 1951, 1963 e 1973 (2). 1943 fica Santa Cruz 15, América 15, ABC 10, Atlético 8, Alecrim 6, Baependi 0 (a página: ABC 12; o pacote tem 9 jogos do ABC). Os dois "Both teams lost the points" ficam com o placar de campo: o -4 do Atlético, da tabela, já tira os pontos dele |
| RC5-289 (RN) | feito | 2021 Palmeira do Potengi -12 (1 ponto, 8º; `AJUSTE_MANUAL`); 2026 Potyguar Seridoense também rebaixado |
| RC5-290 (PB) | feito | 1934: o Sol Levante x Cabo Branco de 12/08 (interrompido) como vitória do Cabo Branco; o "Sol Levante probably won the points" sai, como na tabela da página |
| RC5-291 (RN) | feito | `competicao.json`: títulos divididos em 1920, 1921, 1925 e 1926 |

Pela regra nova dos pontos fora de campo mudam também CE 1923 (dois jogos: "Flamengo won the points" e "Humaytá won the
points") e PI 1973 (o Flamengo 1-0 Tiradentes, "Flamengo lost the points"; a data do Futebol Nacional fica).

**Mudam:** SE, DF, MS, RN, PB, CE e PI (acima). Os outros 20 estaduais, a A2, as Séries C e D e a Copa do Brasil rodados de
novo: iguais. Teste de carga: OK nas 27 (o `testar_carga.py` de cada uma, com a cópia do banco apagada depois); o Carioca rodado de novo depois da última mudança no `futebol_nacional.py`: igual.

**Agente 1:** recarregar SE, DF, MS, RN, PB, CE e PI (depois da reconferência).

## Parecer da revisão de 23/12 (13 estaduais): médios e baixos, lote 3 (RR, RO e PI) — 26/12/2026

Ordem do Guilherme de 25/12, 2º item, lote 3: Roraimense, Rondoniense e Piauiense, com as decisões D-177 e D-189, e os
três RC5 abertos desses estados (RC5-257, 258 e 267). Nenhuma mudança de campeão; os vices novos vêm de decisões D-.

**Piauiense (`bra-pi-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRPI1-001, 003, 004, 009 | feitos antes (reconferência) | |
| BRPI1-005 | feito | resultado fora de campo na nota entre parênteses (leitor comum: a nota sumia com o nome do visitante): 1961 Caiçara x Rio Negro e Ríver x Botafogo e 1963 Comercial x Flamengo ("points awarded to"), vitória sem gols, com o placar de campo na nota (o -2/+2 das tabelas de 1961 sai, os jogos agora fecham); 1983 Auto Esporte x Caiçara 1-0 e Caiçara x Flamengo 0-1, 1986 Piauí x Auto Esporte 0-1 e Parnahyba x Comercial 1-0 ("(awd 1-0)": o resultado do tribunal, com o de campo na nota); 1995 River x Paysandu "awd" 1-0 (era "abd"); 1973 já era W.O. desde o lote 2 |
| BRPI1-006 | feito | 1990: Auto Esporte x River e Piauí x Caiçara de 07-08/04 (suspensos no intervalo, refeitos em 10/04) ficam "abd", sem gols |
| BRPI1-007 | feito | 1964 "Desempate do rebaixamento" (e 1965, que a página chama igual); 1971 "Primeira fase - Desempate"; 1981 "1º Turno - Desempate"; 1991 a "Second Phase" de cada turno é mata-mata: "Semifinal" e "Final" (River x Flamengo e Flamengo x Picos, dois jogos); 1984: o "Second Phase Playoff" (vencedores dos dois grupos) é a "Semifinal" do turno, o "Playoff" (vencedor da 1ª fase x vencedor da 2ª: Auto Esporte x River em três jogos, Flamengo x Tiradentes) é a "Final" do turno, e a "Final Phase" do 2º turno é a "Fase final" do campeonato (o quadrangular com os bônus) |
| BRPI1-008 | feito | 1965 River +1 na final, 1988 Flamengo +1 na fase final e 1995 Corisabbá +2, Caiçara +1 e Parnaíba +1 na decisão do campeonato (que agora sai como "Fase final" e "Final", fora do 4º turno; `AJUSTE_MANUAL`). Os outros já estavam |
| BRPI1-010 | feito | 2000: a linha repetida "Paysandu 0-3 Cori-Sabbá" da 4ª rodada vira Parnaíba 0-3 Picos (22/05, Futebol Nacional e ogol) |
| BRPI1-011 | em parte | 2008 4 de Julho 2-0 Piauí e 2009 Parnaíba 1-0 Flamengo (ogol e Bola; `placares_corrigidos.csv`). Fica 2003 River 3-3 Flamengo: a página dá os autores dos seis gols (um "?") |
| BRPI1-012 | feito | 2026: "Primeira fase", "Semifinal" e "Final" |
| BRPI1-013 | feito | o n/p de 13/11/1988 (Flamengo x Parnaíba, o ônibus do Parnaíba) entra como jogo próprio (leitor comum: "[Nov 13] A n/p B" com a data na frente); "Esquerdinha [pen]" (2004) e os "/PEN" de 2002-2003 (11 gols) são pênaltis (leitor comum de autores) |
| BRPI1-014 | feito | as 79 temporadas da lista da RSSSF conferidas com a tabela de artilheiros da Wikipédia pt (a que a coleta já baixa, `wikipedia/pt_lista.txt`): 76 batem; ficam os que as duas dão (D-75), com a fonte das duas. Saem 1973 César e 1987 Gena e Sima (a Wikipédia só dá Batistinha, 9, e Catita); 1961 Écio fica com a nota de que a Wikipédia dá 14 gols (a RSSSF, 12). 2024 Felipe Pará 6 não é erro: a página de 2024 dá "Topscorer(s): Felipe Pará (River) 6 goals" e a Wikipédia também; a fonte agora diz as duas |
| BRPI1-015 | D-177 A | vice 1969 River, com a nota das três fontes; 1950, 2009, 2015 e 2016 ficam |
| BRPI1-016 | não é erro | o Campeões do Futebol também não tem as datas: a página de 1962 traz os 11 jogos sob "DATAS INDISPONÍVEIS"; o 25/11 do parecer é a data do jogo de cima, que a leitura da revisão herdou (`data/cache/revisao/BRPI1/www.campeoesdofutebol.com.br_piauiense_1962.html_993a615b.html`) |
| BRPI1-017 | feito | "era amadora (o profissionalismo começa em 1963)" nas edições até 1962 e na observação da competição |
| BRPI1-018 | não feito | é o RC5-014 (a ordem dos eliminados pela campanha toda, D-02), no código comum da classificação; fica para o lote 5 |
| RC5-267 | feito | 2009 Comercial 2-2 Oeiras (ogol e Bola: 2-1 nos 90 minutos e 0-1 na prorrogação) |

**Roraimense (`bra-rr-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRRR1-001, 004 | feitos antes (reconferência) | |
| BRRR1-002 | feito | 2022 só Rian e Randerson Fininho, 5 (a contagem e o Futebol Nacional); sai Branco. Também 1995 Souza, 7: só a lista da RSSSF (o Futebol Nacional, o Bola e o Campeões do Futebol não dão artilheiro), fica sem artilheiro com a nota (D-75; a revisão não o listou) |
| BRRR1-003 | não feito | fica 5-1: a página dá os autores dos seis gols do 5-1 (Alex, Joabe 2, Rob, Evandro; Tói). A nota "also reported 6-1" agora vai para a observação do jogo |
| BRRR1-005 | em parte | sai o "Toinho;unknown dates" (1986; leitor comum: "[unknown dates]" é data desconhecida, não autor); Macalé, Tomáz e Ronei como o Futebol Nacional; Tói e Marinélson, a única grafia com uma letra acentuada. Fica "Le�s" (2006: Leás, Leís ou Leôs, sem fonte) |
| BRRR1-006 | feito (lote 1) | `ano_fim` 1971 e 1979 desde af0111b3c |
| BRRR1-007 | não feito | como o BRDF1-013: rótulo das tabelas pela posição na página, no leitor comum (lote 5) |
| RC5-258 | feito | 2009 Atlético Roraima sem o -1 (23 pontos; a classificação geral da página dá 22 com 7 V e 2 E; o Bola dá 23) |

Também em 1986: os cinco jogos sob "[unknown dates]" do 2º turno ficam sem data (herdavam a data do jogo de cima).

**Rondoniense (`bra-ro-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRRO1-001, 002, 003 | feitos antes (reconferência) | |
| BRRO1-004 | feito | 2003 Genus 0-3 CFA em 20/04 (Bola; a tabela da página dá 8 jogos ao CFA); sai o Genus 0-3 Ji-Paraná |
| BRRO1-005 | feito | 2023 Léo Mineiro 4 (Futebol Nacional e Bola; saem os quatro com 3 da contagem); 2025 Ariel 10 com a nota de que o Futebol Nacional dá 11; 1986 sem artilheiro (só a lista da RSSSF; D-75) |
| BRRO1-006 | D-189 A | vice 1996 Cruzeiro, agora com a nota das três listas que dão o Ariquemes |
| BRRO1-007 | feito | 1967 sem vice, com a nota de que o Futebol Nacional e o Bola dão o Ypiranga, de outra liga |
| BRRO1-008 | feito | artilheiros 1992 Ademir e 1994 Fabinho (Futebol Nacional e Bola) |
| BRRO1-009 | feito (lote 1) | `ano_fim` 1976, 1984 e 1985 desde af0111b3c |
| BRRO1-010 | não feito | como o BRRR1-007 (lote 5) |
| RC5-257 | feito | 2008 União Cacoalense sem o +2 (9 pontos, como o Bola; a tabela da página dá 11 com 1 V e 6 E) e 1976 EC Rondônia sem o -1 (sem nota e sem 2ª fonte); 2018 Guajará fica com o -6 da tabela da 1ª fase, com a nota da página ("O Guajará perdeu 3 pontos neste partida"): não há 2ª fonte para os outros 3 |

**Achados novos (para o Guilherme e a revisão)**

- PI 2016, final do 2º turno, Altos 3-1 River: a nota da página (que agora aparece na observação) diz que o River ganhou no
  TJD-PI os pontos da partida (Vitor Bafana irregular no Altos) e que a FFP homologou o título do River por ter ganho os dois
  turnos. O jogo fica 3-1, sem W.O.: como W.O. (D-15), o vice de 2016 pode mudar. Pergunta ao Guilherme: A) W.O. do River
  (vitória sem gols, com o placar de campo na nota), mantendo o vice Altos pela regra das fontes; B) fica como está, com a
  nota.
- O rótulo "punição de pontos (Wikipédia)" da observação de `classificacao_final.csv` vem da tabela da página, não da
  Wikipédia, nos 27 estaduais e nas Séries C e D: troca no lote 5 (mexe no texto de todos os pacotes).

**Leitor comum (vale nos 27):** a nota entre parênteses no fim do jogo que dá o resultado fora de campo era jogada fora
com o nome do visitante. Agora "(awd 1-0)" é o resultado do tribunal e "(points awarded to X)" / "(awd to X)" a vitória
sem gols de X (D-15), com o placar de campo na nota; as outras notas que mexem no resultado vão para a observação sem mudar
o placar (a de prorrogação fica como era). Também: "A abd B [... awarded 1-0]" é "awd"; "A n/p B [points awarded to X]" é
W.O. de X; "[Nov 13] A n/p B", com a data na frente, é jogo (virava nota do jogo de cima); "[unknown date(s)]" é data
desconhecida (os jogos de baixo herdavam a data do jogo de cima); o pênalti escrito no nome do autor ("Nando/PEN",
"Esquerdinha [pen]") é pênalti. Efeito fora do lote, conferido jogo a jogo: W.O. em AL 1927, AM 2007, GO 1953 e 2000, MT
1994, PB 1980 e 1995, PR 1979, RJ 1999, SC 2000 e 2008, SE 2008, A2 1986 e PA 1988 (os três jogos do boicote do Paysandu na
fase final, "points awarded to", que nem entravam), PA 2006; o n/p de AL 1988; jogos que ficam sem data por "[unknown
date(s)]" em GO 1958 e 1964, MA 1975, MS 1983, PA 1970, 1981, 1982 e 1993, PB 1928, 1933, 1941 e 1958, SE 1947, 1953, 1960
e 1961. Nenhum campeão ou vice muda.

**Mudam:** PI, RR e RO (acima) e, pelo leitor comum, AL, AM, GO, MA, MS, MT, PA, PB, PR, RJ, SC, SE e a A2 (bra-sp-2). Os outros (AC, AP, BA, CE, DF, ES, MG, PE, RN, RS, SP, TO), as Séries C e D e a Copa do Brasil rodados de novo: iguais. Teste de carga: OK nas 27 (o `testar_carga.py` de cada uma, com a cópia do banco apagada depois).

**Agente 1:** recarregar PI, RR, RO, AL, AM, GO, MA, MS, MT, PA, PB, PR, RJ, SC, SE e bra-sp-2 (depois da reconferência).

## Parecer da revisão de 23/12 (13 estaduais): médios e baixos, lote 4 (AC, ES, TO e AP) — 26/12/2026

Ordem do Guilherme de 25/12, 2º item, lote 4: Acreano, Capixaba, Tocantinense e Amapaense, com as decisões D-179, D-190,
D-191, D-193 e D-194, e os RC5 abertos desses estados (RC5-261 a 266 e 268). Nenhuma mudança de campeão; os vices novos
vêm da D-194.

**Acreano (`bra-ac-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRAC1-001, 004, 005 | feitos antes (reconferência) | |
| BRAC1-003 | feito | 2004 Atlético -6 na 1ª fase (11 pontos; `AJUSTE_MANUAL`: a regra comum tomava a linha por erro da página, "fora da ordem da tabela") |
| BRAC1-006 | feito | 2003: Rio Branco 1-0 Vasco da Gama em "Primeira fase - Desempate" |
| BRAC1-007 | não feito | é o RC5-014 (a ordem dos eliminados pela campanha, D-02), no código comum: lote 5 |
| BRAC1-008 | feito | pelas duas listas (Bola n@ Área e Campeões do Futebol): 2010 Juliano César 14, 2011 Jô e Nílton Goiano 11, 2014 Gustavo 9, 2017 Marcelo Brás 11; 2020 Ciel e 2021 Digão com a fonte RSSSF e Bola; sem artilheiro (D-75, a RSSSF contra o Campeões do Futebol, com as duas versões na observação): 1989, 1990, 2000 e 2002 |
| BRAC1-009 | feito | 2008 Náuas 0-1 Plácido de Castro (ogol e Bola) |
| BRAC1-010 | D-179 A | vice 1951 Independência, agora com a nota do América (Campeões do Futebol e Na Marca da Cal) |
| BRAC1-012 | em parte | "Pitiú" como a Wikipédia; "Vanílson", "Mássimo" e "Juscelíneo", a única letra acentuada que cabe; "Gessé" e "João Paulo" (2022, o texto do Futebol Nacional com o acento quebrado: leitor do FN); sem o "(2)" no nome (RC5-265). Ficam "Bab�", "Tat�", "Valcl�cio" e "W�nderson": Babá ou Babu, Tatá ou Tatu, Valclécio ou Valclício, Wánderson ou Wênderson, sem fonte |
| BRAC1-013 | feito | 2022-2024: "Primeira fase" (os dois grupos) e "Fase final" (o hexagonal); o pacote não tem a fase "Hexagonal final" |
| RC5-265 | feito | "Josa(2) ?, 80" e "Andremedes (2) ?p, ?p": os gols do jogador, sem o "(2)" no nome (leitor comum de autores) |

**Capixaba (`bra-es-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRES1-001, 002 | feitos antes | |
| BRES1-003 | D-190 A | o "Santos" de 1942 é o Santos de Aribiri, com a nota (a lista da página diz "Santos Futebol Clube (Vitória)"); o "Santos de Vitória" sai do pacote |
| BRES1-004 | não feito | a tabela da própria página fecha com 3-1 e 3-0 (Estrela do Norte); o Futebol Nacional e o Bola dão 2-1 e 3-1; falta a 3ª fonte |
| BRES1-005 | feito | 8 jogos de 2005, 2009 e 2013 pelo Futebol Nacional e o Bola (o ogol também, nos de 2009 e 2013); a semifinal Aracruz 4-2 Real Noroeste de 2013 volta a 06/05 (a página, o FN e o Bola; só o ogol dá 07/05, que o lote de 25/12 tinha posto) |
| BRES1-006 | feito | nota de 1982 e 1983: datas da página, clubes com dois jogos no mesmo dia, sem 2ª fonte |
| BRES1-007 | feito | 2013 David Dener com a nota de que o Futebol Nacional dá 9 gols; 2014 só Geraldo (com a nota dos 12 do FN); sai Madison (só a RSSSF) |
| BRES1-008 | feito | "Marco Antônio og (2)" é gol contra (2); "Marcelo Cabeção)" sem o parêntese; "Willian pen" é pênalti (leitor comum de autores). Fica "Aor?" (1980, a letra perdida na página) |
| BRES1-009 | não feito | nome de época ("Sport Linharense" em 2016): o pacote tem um nome por clube; para o agente 1, como o BRSE1-012 |
| RC5-262 | feito | 1998: os 3 jogos de "Scores missing" sem data; os 4 jogos de "April 25th and 26th" sem data, com a nota "data entre 25/04 e 26/04" (D-228; o FN de 1998 não está baixado) |
| RC5-263 | feito | 1998: os 4 jogos da rodada 6 em 18/03 (a data vem antes do título "Round 6:") |
| RC5-264 | feito | 2024: as semifinais em 23/03 e 30/03 (a página escreve "Apr"; o ogol) e o RBVN 2-1 Vitória em 31/03 (ogol); a final volta à fase "Final" |
| RC5-268 | em parte | "Roniê" e "Yomísio" como o Futebol Nacional; "Élcio", a única letra que cabe. Ficam "G�", "F�", "Big�", "Ronni�", "Fai�li", "W�ldon", "Zar�" e "Mo�ses": a página perdeu a letra e não há fonte |
| D-191 | A | os "Comercial" de 1991 e 2000 como a RSSSF: nada muda |

**Tocantinense (`bra-to-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRTO1-001, 007 | feitos antes | |
| BRTO1-002 | D-192 A: lote 5 | junto com a D-187: mexe no cadastro comum e na Série C, que está no site |
| BRTO1-003 | não feito | a tabela da própria página fecha com o 0-2 (Intercap 18-33); o Futebol Nacional e o Bola dão 1-2; falta a 3ª fonte |
| BRTO1-004 | feito | 2003: Interporto 6º e Tocantins 7º (a classificação geral da página só vale quando segue a fase alcançada, D-02) |
| BRTO1-005 | feito | 2020 Thiago Accioli e Afonso, 5 (Futebol Nacional; o Bola dá Thiago); 2023 Everson Bilau e Tony Love, 5 (FN e Bola) |
| BRTO1-006 | não feito | a cidade "Paraíso do Tocantins" do 3293 é do cadastro comum e da Série C: lote 5 |
| D-193 | A | um União só: nada muda |

**Amapaense (`bra-ap-1`)**

| id | situação | como está no pacote |
|---|---|---|
| BRAP1-001, 004, 009 | feitos antes | |
| BRAP1-002 | feito | 2008 Independente 2-0 Macapá, Santos 3-1 São Paulo e São Paulo 1-1 Macapá (FN, Bola e a tabela da página) |
| BRAP1-003 | feito | 2005: as finais em 10/08 e 17/08 (Bola; a página dá 10/07 e 17/07, com dois jogos do Amapá e do São José em 10/07) |
| BRAP1-005 | feito | 12 jogos de 2005-2022 pelo FN e o Bola (`datas_corrigidas.csv`, novo). O Trem 0-0 Ypiranga de 2011 não casou pelo placar: fica |
| BRAP1-006 | D-194 A | vices 1945 Macapá (Panair), 1952 Macapá, 1960 Trem, 1964 e 1965 Independente, 1969 Ypiranga, 1974 Guarany, 1979 Trem, 1981 Independente, 1982 e 1989 Amapá, com a nota |
| BRAP1-007 | feito | nota de 2021: a semifinal refeita depois da final e as semifinais canceladas com o Independente |
| BRAP1-008 | feito | 1975 Antúsio 12, com a nota de que o Futebol Nacional dá 11 |
| BRAP1-011 | não feito | 1975 São José 1-1 Trem (26/10) só no Futebol Nacional: o Amapaense não tem o `JOGOS_DO_FN` do Capixaba; lote 5 |
| RC5-261 | feito | 1973: os 5 jogos de "JOGOS QUE FALTAM OS RESULTADOS" sem data |
| RC5-266 | feito | 1995 Amapá -5 e -4 pontos (a punição na coluna entre J e V; o leitor de tabela perdia o sinal) |

**Leitor comum (vale nos 27):** autores com "(n)" colado e minutos com "?" ("Josa(2) ?, 80", "Andremedes (2) ?p, ?p"),
com "og" ou "pen" solto depois do nome ("Marco Antônio og (2)", "Willian pen") e com o parêntese solto no fim; e o
texto com o acento quebrado nas notas e nos autores do Futebol Nacional ("GessÃ©", "devido Ã s chuvas"). Efeito fora do
lote: só nomes de autores e notas, sem mudar jogo, placar, campeão ou vice: AL 2005 e 2009, MA 2007, RN 1994, RO 1984 e
2023 (Léo Mineiro), RR 1986, SC 1970 e 1984 (notas do FN), SE 1971.

**Mudam:** AC, ES, TO e AP (acima) e, só nos autores e nas notas, AL, MA, RN, RO, RR, SC e SE. Os outros, a A2, as Séries C e D e a Copa do Brasil rodados de novo: iguais. Teste de carga: OK nas 27 (o `testar_carga.py` de cada uma, com a cópia do banco apagada depois).

**Agente 1:** recarregar AC, ES, TO, AP, AL, MA, RN, RO, RR, SC e SE (depois da reconferência).

## Recado da revisão de 26/12 (2º, D-254): os consertos que estão no ar — 29/12/2026

Ordem da D-254: RC5-269; D-183, D-184 e D-186 (vices); RC5-270 e RC5-273; RC5-241, num commit só.

| id | situação | como está no pacote |
|---|---|---|
| RC5-269 (SC 1931) | feito | vice Caxias-SC (`VICES_MANUAIS`: a página diz "o Atlético foi suspenso da competição, o 2º lugar ficou com o Caxias"; o FN e a Wikipédia também); classificação como a página: 1º Lauro Müller, 2º Caxias, 3º Brasil de Tijucas, 4º Atlético (`NO_FIM`, suspenso); a semifinal é Brasil de Tijucas 1-2 Atlético (era "Blumenau") |
| D-183, D-184, D-186 | feitos nos lotes 1 e 2 (af0111b3c, 4bb9cb44b) | PB 1976 Desportiva Borborema, 1989 Nacional, 2001 Atlético-PB; MA 1941 Sampaio Corrêa, 1944 Sampaio, 1946 Maranhão, 1955 Sampaio; SE 1962 Vasco, 1963 Sergipe, 1964 Santa Cruz, 1965 América, 1966 e 1967 Confiança, 1983 Estanciano |
| RC5-270 | feito | leitor comum (`punicoes.das_tabelas`): o ajuste da classificação geral só vale com desconto ou bônus escrito na página; sem o texto, ficam os ajustes das tabelas das fases. SP 2008 São Paulo sem o -3 (3º, Guaratinguetá 4º), RS 2008 Inter de Santa Maria, MG 2021 Atlético-MG e América-MG, GO 1971 Vila Nova. Também saem, pela mesma regra, os da lista da revisão (BA 1951 Guarany, BA 1965 Botafogo, PE 1986 Sete de Setembro, PR 1972 Coritiba, PR 1986 Cascavel, PR 1988 Pato Branco e Apucarana, GO 2007 Atlético-GO, AM 1977 Libermorro, AM 2009 Rio Negro, AM 2010 CDC e Sul América, AL 2004 Capela) e mais cinco ajustes sem texto: GO 1973 Novo Horizonte +2, MG 2008 Cruzeiro +2, RN 1950 ABC +1, RN 1990 ABC -1, RS 2021 Internacional +1. Nenhum campeão ou vice muda; mudam posições em SP 2008, PR 1988 (Iguaçu 6º, Apucarana 7º) |
| RC5-273 (PA 2012) | feito | os dois jogos do 3º turno como São Raimundo-PA (1-1 Remo em 04/03 e 2-2 Águia em 11/03; correção da página, como o ogol); 3º lugar Tuna Luso (São Francisco 5º) |
| RC5-241 (Série C 1992) | feito | a final de volta Tuna Luso 3-1 Fluminense-BA em 13/06 (ogol, Futebol Nacional e Bola; `datas_corrigidas.csv`) |

**Mudam:** SC, SP, PA, Série C e, pela regra das punições, AL, AM, BA, GO, MG, PE, PR, RN e RS (só `ajuste_pontos`, pontos e
posições acima). Os outros rodados de novo: iguais. Teste de carga: OK nas 27.

**Agente 1:** recarregar SC, SP, PA, Série C, AL, AM, BA, GO, MG, PE, PR, RN e RS (depois da reconferência). O RC5-269
muda o vice de SC 1931 (Caxias-SC, como estava antes de dfd9b513).

## Parecer da revisão de 26/12 (Brasil): datas (parte A do resto) — 29/12/2026

Resto do recado de 26/12, parte A: as datas (regressões e baixos) e as regras D-245 e D-246.

| id | situação | como está no pacote |
|---|---|---|
| D-245 | feito | leitor comum (`datas_corrigidas.nota_do_intervalo`, chamada pelo `aplicar` de cada estado; também na A2): o jogo do intervalo de datas com o dia do ogol fica com o dia e a nota "data entre ... (a página dá só o intervalo; dia do ogol)"; fora do intervalo, "dia do ogol, fora do intervalo que a página dá (...)". SP, PE, A2 e Copa |
| D-246 | feito | leitor comum: o dia marcado como incerto ("[Oct 28?]", "[Jun 23 or 25?]") fica com o 1º dia e a nota "data incerta (a página: ...)" |
| RC5-243 (Copa 1999) | feito | sem a nota de intervalo quando a linha do jogo traz o dia ("[Feb 18]", "[Feb 3; Feb 18]"): os 56 jogos |
| RC5-244 (Copa 1994) | feito | as quartas com a nota da D-245; os 3 fora do intervalo com "dia do ogol, fora do intervalo que a página dá (05/06 a 12/06)" |
| RC5-272 (AM 2020) | feito | o 2º campeonato (fase de grupos, semifinais, 3º lugar e final) em fev-mar de 2021, como o ogol ("a new short championship in 2021") |
| RC5-275 (SP) | feito | leitor comum: "[postponed to Mar 15]" ao lado do jogo dá a data dele (os 9 de 1995); os outros 7 (1969, 1988, 1994, 1998 dois, 2004, 2014) pelo ogol e o FN (`datas_corrigidas.csv`, novo no SP). O código do ogol do Portuguesa Santista 2-1 Juventus de 1998 segue no jogo do torneio de rebaixamento (a data está certa) |
| RC5-276 (RJ 1997-1998) | feito | a data entre colchetes no fim da linha ("Vasco 1-0 Bangu [Jan 18]") é o dia do jogo (21 jogos; o Botafogo 4-1 Fluminense que vinha só do ogol junta com o da página) |
| RC5-277 (RS 1995) | feito | Primeira fase Ypiranga 1-0 Inter em 15/04 (FN) e a Fase final em 19/07 (página) |
| RC5-278 (BA 1997, 1999) | feito | 1999 15 e 16/05; 1997 29/05, 01/06 e 02/06 (ogol e FN) |
| RC5-279 (AL) | feito | 2004 a ida da final sem data ("[May 59]"; o ogol dá 09/05, o dia que a página dá à volta), a volta em 09/05; 2008 as voltas das semifinais em 13/04 (página); 1927 os dois W.O. sem data |
| RC5-280 (MG 1933) | feito | América-MG 4-1 Retiro em 21/01/1934 (leitor comum: "[1934, Jan 21]") |
| RC5-293 (PB 2016) | feito | Serra Branca 2-2 Treze em 11/02 (ogol e FN) |
| RC5-296 (MA 1981) | feito | a nota "data incerta (a página: Jun 23 or 25?)" nos jogos dessas rodadas (D-246) |
| RC5-143 (RS 1979) | feito | os 9 jogos em 04 e 05/04 (página; o ogol também no 05/04), por cima do FN, que põe duas rodadas em 01/04 |
| RC5-360 (RN 1950, parecer de 29/12) | feito | ABC +1 no 2º turno (20 pontos, Santa Cruz 19, como a página), com a nota: o União não aceitou jogar de novo e o ABC ganhou os pontos do 2-2 de 30/11 |
| RC5-367 (RO 2003, parecer de 29/12) | feito | CFA sem o -3 (25 pontos; a linha da página, 7 V e 1 E, fecha com 22 no grupo, como o Bola) |
| RC5-144 (PR 1963) | feito | "[date unknowed]" é data desconhecida: o 2º Guarani 1-3 Cambará fica sem data; e "W-0" é W.O. (leitor comum): entram os dois Cambará W-0 Santa Mariana (a tabela do returno dá 10 jogos ao Cambará: os dois blocos são jogos) |

Pelo "W-0" do leitor comum entram também W.O. que sumiam: BA 1953 Ypiranga x Guarany, BA 1960 Bahia e Botafogo x
Fluminense de Feira, PR 1935 Nacional x Ferroviário e x Britânia (a classificação de 1935 muda do 7º ao 10º).

**Mudam:** RN, RO, SP, RJ, RS, BA, PR, AL, AM, MG, PB, MA, PE, A2 e Copa. Teste de carga: OK nas 27.

**Agente 1:** recarregar RN, RO, SP, RJ, RS, BA, PR, AL, AM, MG, PB, MA, PE, A2 e Copa (depois da reconferência).

## Parecer da revisão de 29/12 e resto do recado de 26/12 (Brasil): parte B — 29/12/2026

Os itens novos do parecer de 29/12 (RC5-355 a 371 e os reabertos) e o resto do recado de 26/12 que não é das datas
(parte A, a8310fbb2) nem do código e do cadastro comuns (parte C, a seguir). Nenhum campeão ou vice muda.

| id | situação | como está no pacote |
|---|---|---|
| RC5-356 (RS 1989) | feito | leitor comum (`punicoes._cita`): o desconto escrito na página só vale para o clube que a linha cita (o "*Inter/SM are punished" liberava o -1 do Passo Fundo). Passo Fundo sem o -1; `AJUSTE_MANUAL` Inter de Santa Maria -5, Aimoré +2 e Esportivo +1 (a nota "**Aimoré have 2 pts of bonification and Esportivo 1 pt"), com a nota na edição |
| RC5-363 (MA 2008, PB 2016) | feito | leitor comum: quando a classificação geral da página fecha sem ajuste, o desconto de uma fase que a página não explica sai (Sampaio Corrêa 48, Santa Cruz-PB 18). Pela mesma regra saem também CE 1994 América -1, GO 1976 Goiânia -1, GO 2002 Anapolina -3 e Santa Helena -1, MS 2003 Pantanal -3, PE 2004 Sport -3, PR 1972 Colorado -1, RJ 2004 Olaria -1, RS 1996 Veranópolis -1 e RS 2003 Palmeirense -2 (conferir) |
| RC5-365 (SE) | feito | sem ajuste em 1975 Confiança e 2000 Coritiba (`SEM_AJUSTE`) e 1997 Vasco (pela regra acima); `AJUSTE_MANUAL` 1997 fase final Confiança +5, Itabaiana +1 e Sergipe +1 e 1998 Lagartense +2, com a nota da página |
| RC5-355 (BA 1951) | feito | Guarany -2 no 2º turno (`AJUSTE_MANUAL`), com a nota (as duas tabelas da página) |
| RC5-255 (DF) | feito | sem ajuste em 2004 Sobradinho (8º; Unaí 6º, Luziânia 7º), 2007 Luziânia e 2002 Candango (`SEM_AJUSTE`) |
| RC5-256 (MS) | feito | sem ajuste em 2002 Ponta Porã, 2008 Misto e 2001 Moreninhas (`SEM_AJUSTE`) e 2021 Costa Rica (pela regra do RC5-270); o 2002 Moreninhas +1 fica (o Bola confirma) |
| RC5-259, 271, 294 | feito | a observação do ajuste diz "bônus de N pontos" ou "desconto de N pontos" "(tabela ou nota da página)", nos 27 estaduais (nas Séries C e D e na Copa o ajuste é da Wikipédia e fica "punição de pontos (Wikipédia)") |
| RC5-358, 361 (PR, PB, RN) | feito | leitor comum: o W.O. com o placar dado ("awarded 1-0", "(awd 1-0)", "(WO)") fica sem gols, vitória de quem ganhou, com o placar dado na nota (D-59), nos 25 estaduais que usam a leitura comum dos resultados |
| RC5-362 (PB 1944) | feito | Palmeiras-PB vence o W.O. ("awarded 1-0 to Palmeiras because Felipeia..."): o vencedor é o nome logo depois do "to" |
| RC5-360, 367 | feitos na parte A (a8310fbb2) | |
| RC5-368 (PI 1961) | feito | "pontos dados ao Rio Negro em 13/09; o Caiçara escalou cinco jogadores irregulares" (tradução no `observacao.py`) |
| RC5-369 (PI 2009) | feito | "90 minutos: 2-1 (a página dá 1-2); prorrogação: 0-1" (`placares_corrigidos` refaz a nota da prorrogação) |
| RC5-364 (MA 2001-2002) | feito | as letras perdidas com uma só leitura (Adão, Cláudio, Cícero, João, Júnior Negão, Luís, Fábio, André e outros); e um defeito antigo: "São Luãs" e "São Josã" (o grupo de 1996) viram "São Luís" e "São José" |
| RC5-295 (MA 2008) | feito | sai o Chapadinha 1-1 Imperatriz de 28/09, só do ogol (`OGOL_IGNORAR`) |
| RC5-357 (MT 1997) | não feito | sem 2ª fonte (o FN de 1997 não tem jogos no arquivo da revisão): nota na edição com as duas datas da página |
| RC5-370 (ES) | feito | o Santos de Aribiri volta a ter "rsssf:Santos de Aribiri:1963" (o nome do pódio entra sempre) |
| RC5-371 (AP) | feito | o pódio das 8 edições da D-194 diz "vice pela Wikipédia e pelo Bola n@ Área (D-194 A)" |
| RC5-366 (SE 1954) | feito | grupos "Divisão Principal - 1º turno", "- 1º turno - Desempate", "- 2º turno", "- 2º turno - Desempate" e "- Final" (a tabela do 2º turno sem a coluna de gols virava título de fase) |
| RC5-359 | feito | `ano_fim` pelo último jogo na A2 (17 edições) e na Série C (1987 Branco) |
| RC5-274 (PE 2000) | feito | Ferroviário 0-3 Vitória das Tabocas na rodada 5 (correção da página, como o ogol) |
| RC5-297 (PB 1983) | feito | os 3 jogos de dezembro na fase "Final" |
| RC5-282 (RJ 2015) | feito | o "Desempate - Descenso" é o torneio de rebaixamento: Nova Iguaçu e Boavista no fim da classificação |
| RC5-281 (SC 2016) | feito | leitor comum (`rebaixamento`): a regra "os 2 últimos no geral" vai pela soma dos pontos: Camboriú e Guarani-SC rebaixados |
| RC5-254 (DF) | feito | artilheiros 1971 Dinarte 8, 1972 Celino 8, 1973 Humberto 12, 1974 Nemias e Boy 6 e 1975 Lucas 11 (a seção da página e o FN) |
| RC5-286 (RN 1943) | feito | o Alecrim 2-8 ABC anulado e não refeito entra como vitória sem gols do ABC (a tabela da página a conta: ABC 10 J) |
| BRES1-005 | feito | mais 14 datas (2009 nove, 2013 três, 2005 duas) pelo FN, o Bola e o ogol |
| BRAP1-005 | feito | as 4 que faltavam (2007, 2008 e 2011 duas) pelo FN e o Bola |
| BRRN1-009 (RN 2004) | não feito | América 5-0 Coríntians fica: a página dá os autores dos 5 gols (a mesma regra dos outros: decide o Guilherme, se quiser) |
| D-256 (PI 2016) | como está | o 3-1 de campo, a nota do TJD-PI e o -3 do Altos |

Também da parte A: a D-246 pôs a nota "data incerta" em jogos do AC, GO, PA e da Série C (só a nota).

**Mudam:** os 27 estaduais (o rótulo do ajuste e o W.O. sem gols em quase todos; o resto acima), a A2 e a Série C. A Série D
e a Copa do Brasil rodadas de novo: iguais. Teste de carga: OK nas 27.

**Agente 1:** recarregar os 27 estaduais, a A2 e a Série C (depois da reconferência).

## Parecer da revisão de 29/12 e resto do recado de 26/12 (Brasil): parte C, código e cadastro comuns — 29/12/2026

O resto do lote 5 (código e cadastro comuns) e os três novos do agente 1 de 29/12 (RC5-380, BRAMG1-009, BRC-001).
Nenhum campeão ou vice muda (o vice do DF de 1999 e 2008 só muda de nome: Dom Pedro passa a "Real Brasília", D-187).

| id | situação | como está no pacote |
|---|---|---|
| RC5-014, D-247, RC5-260 | feito | nos 26 `classificacao()` (o SP tem outra): os pontos da última fase só ordenam quem chegou à fase final; quem caiu antes, na mesma fase, fica pela campanha em pontos por jogo, depois saldo e gols pró por jogo. MS 2000 Taveirópolis 9º e CENE 10º; MS 2008 Rio Verde 14º e Aquidauanense 15º; RO 2020 Barcelona 8º e Guaporé 11º; CE 2004 Limoeiro 3º. A fonte da linha diz "calculada (fase alcançada, pontos da fase final, pontos por jogo, saldo e gols pró por jogo)" |
| (vice) | fica como está | o vice calculado (o 2º da tabela) segue pela ordem de antes: com a ordem nova mudariam MT 1942 (Paulistano-MT → Mixto), PB 1943 (Felipeia → 19 de Março), PR 1926 (Coritiba → Athletico-PR) e SE 1999 (Coritiba-SE → Lagartense), e em 8 edições o vice deixaria de bater com o da Wikipédia (AM 1968 e 2005, BA 1980, CE 2003, GO 1967, RJ 2003, RN 1945, SC 2010). Pergunta ao Guilherme: a D-247 vale também para o vice? |
| D-187 | feito | um cadastro só (3228, "Real Brasília"): os jogos do 115301 vão para o 3228 no DF, na Série D e na Copa (`CORRIGE_OGOL`) |
| D-192 | feito | Série C 1995: o Intercap é o mesmo do Tocantinense (`rs-to1-intercap`) |
| BRTO1-006 | feito | o Paraíso (3293) em Paraíso do Tocantins |
| RC5-142 (PR) | feito | 1980 e 1996: os jogos do Toledo FC (33 e 9) com o Toledo FC, e os do Maringá FC de 1996 (24) com o Maringá FC (241210), não com os clubes de hoje |
| RC5-146 (SP) | feito | a ida e a volta na mesma linha, com dois colchetes: cada jogo com os seus autores (leitor comum; os lados da volta trocados); 0 voltas com dois colchetes. Também 2022, 2024 e 2025: "/" entre os lados e "e" entre os gols (`_barra`): 117 de 121 jogos com os gols lidos (2025 Portuguesa 2-2 Novorizontino com os 4); ficam 4 com o texto ("e (penâlti) 69'" do mesmo autor, "do 2º") |
| BRAP1-011 | feito | AP 1975: entra o São José 1-1 Trem de 26/10 (Futebol Nacional) |
| RC5-380 | feito | leitor comum (`observacao.obs_pt`): o ";" de dentro de um parêntese não corta a nota, e o ")" que se perde no parêntese aninhado da página ("(O Vasco cedeu os pontos ... (A Pacotinha, 22/10/1921, pg 2))") é fechado: as 311 observações com parêntese aberto (também na Copa, Série D e A2) viraram 0 |
| BRAMG1-009 | feito | "13 de Maio", "Atlético Três Corações" (também na Série C) e "Nacional de Muriaé"; Hellênico-MG e Ipanema em Belo Horizonte (o torneio eliminatório da Liga Mineira de 1921). **Agente 1:** o banco tem os nomes antigos (clube 1484, 1495 e 1532) |
| BRC-001 (AL 2025) | feito | o "W-O" da página sem vencedor vai pela tabela publicada (só com os jogos da 1ª fase): o Igaci perde os 7 jogos por W.O. (vitórias sem gols) e entra na classificação em 8º, rebaixado; a edição ganha a nota. A seletiva da Copa do Brasil (CSA x CSE, 02 e 06/04, só do ogol, sem fase) estava na 1ª fase e tirava do Igaci o W.O. do CSA: vira "Torneio extra", como a de 2022 |
| BRDF1-013, BRMS1-007, BRRR1-007, BRRO1-010, RC5-242 | não feito | rótulo das tabelas publicadas repetidas: só a conferência usa, cada página tem um formato; os jogos e a classificação não mudam |

**partida_id que mudam de jogo:** só AP 1975 (entra o São José 1-1 Trem; 6 jogos com outro id). Os outros ficam no mesmo id,
só com o nome trocado: DF 228 jogos (Real Brasília), MG 368, PR 66 (Toledo FC e Maringá FC), Série C 60, Copa 3.

**Mudam:** os 27 estaduais, a A2, a Série C, a Série D e a Copa do Brasil (as observações com parêntese em quase todas; o resto
acima). Teste de carga: OK nas 27.

**Agente 1:** recarregar os 27 estaduais, a A2, as Séries C e D e a Copa do Brasil (depois da reconferência); renomear os
clubes 1484, 1495 e 1532 e o Dom Pedro (Real Brasília).

## Vice e D-247; MT 1942 (decisão do Guilherme, 29/12) — 29/12/2026

Resposta do Guilherme à pergunta da parte C (29/12): **a D-247 não vale para o vice.** O vice vem das fontes; a ordem nova só
ordena os outros clubes. SE 1999 (Coritiba-SE, tabela e Futebol Nacional), PB 1943 (Felipeia, classificação da página, D-183 C)
e PR 1926 (Coritiba, "vice incerto", espera a 3ª fonte) ficam como estão.

| id | situação | como está no pacote |
|---|---|---|
| MT 1942 (achado da conferência do vice) | feito, com o ok do Guilherme | os 7 jogos do 3º Distrito (Várzea Grande) sumiam: a página escreve "3° Distrito" e o leitor comum recusa nome com número (a correção da página lê "Terceiro Distrito" e `ler()` devolve "3º Distrito", como o "9º RI"). 22 jogos, como a página; a tabela calculada fecha com a da página. **Vice muda: Paulistano-MT → Dom Bosco-MT** (Dom Bosco, Paulistano e Mixto com 8 pontos; vice pela ordem da tabela da página, saldo +7, +4 e +2; nota na edição). Clube novo "3º Distrito" (rs-mt1-3o-distrito), em Várzea Grande |

**partida_id que mudam de jogo:** MT 1942: 13 dos 15 ids antigos (entram 7 jogos no meio, pela data; 22 jogos agora).

**Mudam:** bra-mt-1 (só 1942). Teste de carga: OK (1 clube novo).

**Agente 1:** recarregar bra-mt-1 (junto com as outras, depois da reconferência); o vice de 1942 muda.

## Parecer da revisão de 29/12 (2º, Brasil): parte 1, D-263 e os altos — 30/12/2026

Reconferência das partes A, B e C (revisão fd9f1c794): a ordem da parte C mudava 131 terceiros. Esta parte refaz a ordem
pela D-263 e trata os 5 altos. Vices mudam só pelas decisões D-264 e D-265.

| id | situação | como está no pacote |
|---|---|---|
| D-263 (RC5-446 em parte) | feito | nos 26 `classificacao()`: volta a ordem de antes da parte C (fase alcançada, pontos da última fase, pontos da fase de nível, pontos, vitórias, saldo, gols pró) e os pontos por jogo só no caso da D-247: todos os que pararam no mesmo alcance jogaram a mesma fase de liga, em grupos com nome e de tamanhos diferentes, e o grupo só conta como liga quando o clube enfrentou dois ou mais nele (a chave do interior é mata-mata). Contra o site (6121ddd97; RN e RO contra dfd9b513): de 131 terceiros mudados para 8, todos explicados: DF 2009 (só o nome, Real Brasília, D-187), MT 1942 (os jogos do 3º Distrito), PE 1917 (D-247: Série A com 5 clubes e Série B com 4; Casa Forte 5 J 6 p à frente do Torre 8 J 8 p), PR 1926 (D-264), RN 1943 (RC5-286), RO 2003 (RC5-367), SE 1997 (os bônus do RC5-365), SE 1999 (D-265). MS 2000 e 2008 e RO 2020 seguem pela D-247 |
| RC5-445 (BA 2022) | feito | UNIRB 10º e rebaixado (a ordem voltou) e o Vitória da Conquista também rebaixado, pela Wikipédia pt e pelo Futebol Nacional (`REBAIXADOS_FONTES` no pacote do BA, com a nota) |
| RC5-447 (AM 2019) | feito | Rio Negro-AM 7º e rebaixado (a ordem voltou) |
| RC5-448 | feito | SE 1943, 1949, 1950, 1951 e 1956 (as chaves do interior não contam como grupo de liga), SC 1968 (Metropol 3º), BA 1966 (Ypiranga 3º), CE 1992 (Quixadá 7º, Guarany 8º), RR 2024 (Monte Roraima 3º): como o site |
| RC5-449, D-264 (PR 1926) | feito | os 7 jogos que faltavam (o "0Palestra Itália 2-1 Atlético" de 09/05 e os 6 W.O. "w-o", vitória do da esquerda), as datas "[Out" / "31]" em duas linhas e o Coritiba 13-1 Paraná anulado fora: 31 jogos, 128 gols, a tabela fecha com a da página. **Vice: Coritiba → Athletico-PR** (D-264), com a nota |
| RC5-450, D-265 (SE 1999) | feito | o Sergipe 1-0 Itabaiana Coritiba de 02/05 saiu repetido (final da 2ª fase e ida da final do 1º estágio): fica um, em 01/05 (data do Futebol Nacional); o da 2ª fase ganha a data da página (29/06). **Vice: Coritiba-SE → Lagartense** (D-265, `VICE_PELA_WIKI`) |

Rebaixados que mudam contra o site: BA 2022 (+Vitória da Conquista), AL 2025 (Igaci, BRC-001), RN 2026 (+Potyguar
Seridoense: a página "Potyguar(CN) e Globo foram rebaixados"), SC 2016 (+Guarani-SC, RC5-281); DF e MG só os nomes.

**partida_id que mudam de jogo (contra fa589a5a9/bcd2cd73c):** PR 1926 (22 ids; 6 novos), SE 1999 (6 ids; sai o 1999-0081).

**Mudam:** os 26 estaduais da ordem (a fonte da linha volta a "calculada (fase alcançada, pontos da última fase, pontos,
vitórias, saldo, gols pró)"). Teste de carga: OK nas 27.

**Agente 1:** ainda não recarregar (esperam os médios e os baixos e a reconferência); SP e TO já liberados pela revisão.

## Parecer da revisão de 29/12 (2º, Brasil): parte 2, os médios — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-014, BRPI1-018, BRAC1-007 (D-02 A) | feito | os pontos da última fase só ordenam quem chegou à fase final; quem caiu antes fica pela campanha toda (e pelos pontos por jogo só no caso da D-247). CE 2004 Limoeiro 3º; AC 2000, 2004 e os outros do BRAC1-007 pela campanha |
| RC5-014 (CE 2009, 2011), D-263 (4), D-74 | feito | a classificação final que a página publica ("Final standings", "Classificação final", "Overall table") vale mesmo quando os números não fecham com os jogos (com o campeão e o vice no topo, como antes): o leitor comum marca a tabela (`Tabela.classificacao_final`, também quando o título está no lugar da fase). CE 2009 Ferroviário 3º, CE 2011 Fortaleza 3º; também RN 1970 Alecrim 3º, RN 1972 América 3º, PR 1985 Coritiba 3º |
| RC5-014 (CE 1994, 1948), BRPI1-018 (PI 1961, 1963) | não feito | a página não publica a classificação final e, no CE 1994, as finais de turno seguem gravadas como "Semifinal" e "Fase final" (o leitor de turnos do CE existe, mas não está ligado: 12 páginas, 1973 a 2011, para a próxima parte, com a reconferência); PI 1961 e 1963 têm a fase final de liga (Auto Esporte com mais pontos nela) |
| RC5-435 | feito | RN 1989, PB 1934, 1953, 1959 e MA 2007 como a tabela final (a ordem da D-263); RN 1970: o desempate do 4º lugar do 1º turno é "Desempate da vaga" (não é fase alcançada): Alecrim 3º, Riachuelo 4º |
| RC5-437 | feito | SE 1945, 1956 e 1958: os finalistas da Divisão Principal à frente (as chaves do interior não contam como grupo de liga) |
| RC5-438, 439, 440, 441 | feito | DF 1973 Atlético 3º e Serviço Gráfico 7º; DF 2013 Ceilândia 3º; RO 1975 Ypiranga 3º e Ferroviário 6º; RO 1976 São Domingos 5º; RO 2023 Real Ariquemes 3º; PI 1990 4 de Julho 4º; PI 2006 4 de Julho 3º; AP 2009 São Paulo 4º; AP 2011 Oratório 3º |
| RC5-446 | feito | as vitórias voltam a desempatar antes do saldo (a ordem da D-263): MG 1934 Retiro 5º, BA 1960 Leônico 3º, BA 2025 Jequié 7º, CE 2006 Quixadá 5º e Atlético Cearense 7º |
| RC5-427 (RS 2003) | feito | Palmeirense -2 (19 pontos), `AJUSTE_MANUAL` com a nota: a tabela da página não fecha sem ele |
| RC5-432 | feito | a nota que continua à direita do jogo de baixo não engole o jogo (`NOTA_EM_COLUNA` ligado no RN e no PB; o leitor comum também abre a nota numa linha de W.O.): voltam RN 1972 Força e Luz 2-3 Alecrim, PB 1974 Treze 4-0 Botafogo (Cajazeiras) e PB 1996 Conceição 1-0 Auto Esporte |
| RC5-433 | feito | RN 1972 Força e Luz x ABC de 21/05, PB 1972 Botafogo x Campinense de 07/05 e Guarabira x Campinense de 28/05: "abd", sem gols (vale o jogo refeito), como o BRPI1-006 |
| RC5-365 (SE 1997) | feito | Vasco-SE sem o +3 (34 pontos; `SEM_AJUSTE`) |
| RC5-279 | feito | AL 1927: os dois W.O. contra o Flamengo-AL sem data (a correção da página aceita "W0-0" e o CRLF); AL 2008: as voltas das semifinais do 2º turno sem data (a página dá 13/04, o dia da rodada 10 em que o CSA joga com o CRB; o ogol, 20/04, o dia da 2ª final) |
| BRAC1-007 (AC 2003) | feito | a "Second Stage" é o 2º turno (alcance de turno): Independência 5º (13) e Andirá 7º (6) |
| RC5-371 (AP) | feito | o pódio das 8 edições da D-194 não repete a frase do vice (fica a nota da D-194) |

**Terceiros que mudam contra o site (6121ddd97; RN e RO contra dfd9b513), partes 1 e 2 (72):** AC 2000 Andirá-AC -> Atlético-AC; AC 2004 Independência -> Vasco da Gama-AC; AL 2016 Coruripe -> Murici; AM 2002 São Raimundo -> Fast-AM; AP 1976 Macapá -> Amapá; AP 1993 Independente-AP -> Ypiranga-AP; BA 1948 Ypiranga-BA -> Vitória; BA 1997 Juazeiro -> São Francisco 1996; BA 2000 Camaçari -> Juazeiro; CE 1948 Gentilândia -> Fortaleza; CE 1977 Icasa -> Ferroviário-CE; CE 2004 Atlético Cearense -> Limoeiro; CE 2009 Guarany -> Ferroviário-CE; CE 2010 Horizonte -> Guarany; CE 2011 Horizonte -> Fortaleza; DF 2009 Dom Pedro -> Real Brasília; GO 1974 Independente-GO -> Vila Nova-GO; GO 1992 Vila Nova-GO -> Atlético-GO; GO 1995 CRAC -> Rio Verde-GO; GO 1999 Atlético-GO -> Anapolina; MA 1974 Sampaio Corrêa -> Ferroviário-MA; MA 1985 Maranhão -> Imperatriz; MA 2022 IAPE -> Moto Club; MG 1941 América-MG -> Cruzeiro; MG 1985 Valeriodoce -> América-MG; MG 1988 Esportivo-MG -> Fabril; MG 1999 Cruzeiro -> Democrata-GV; MG 2000 América-MG -> Ipatinga; MS 1985 Ubiratan -> Douradense; MT 1942 Mixto -> Paulistano-MT; MT 1979 Dom Bosco-MT -> União-MT; PA 1981 Izabelense -> Tuna Luso; PA 1998 Tuna Luso -> Bragantino-PA; PA 2003 Paysandu -> Águia; PA 2016 Remo -> São Raimundo-PA; PB 1940 Felipeia -> Auto Esporte; PB 1997 Treze -> Atlético-PB; PB 1998 Atlético-PB -> Treze; PE 1917 Torre -> Casa Forte; PE 1994 Ypiranga-PE -> Santa Cruz; PE 2000 Santo Amaro-PE -> Náutico; PR 1921 Internacional-PR -> Água Verde; PR 1926 Athletico-PR -> Coritiba; PR 1940 Coritiba -> Britânia; PR 1965 Coritiba -> Londrina; PR 1981 Matsubara -> Athletico-PR; PR 1983 União Bandeirante -> Londrina; PR 1985 União Bandeirante -> Coritiba; PR 1998 Iraty -> Paraná; RJ 1997 Fluminense -> Flamengo; RJ 2006 Americano-RJ -> América-RJ; RN 1943 Atlético Potiguar -> ABC; RN 1966 Riachuelo-RN -> América-RN; RN 1970 Ferroviário-RN -> Alecrim; RN 1972 Força e Luz-RN -> América-RN; RN 2013 ABC -> ASSU; RN 2014 Alecrim -> ABC; RN 2017 Potiguar -> América-RN; RO 2003 Ji-Paraná -> Guajará; RS 1978 Caxias -> Esportivo-RS; RS 2000 Internacional -> 15 de Novembro; RS 2001 Caxias -> Pelotas; RS 2002 Juventude -> São Gabriel; SC 1977 Criciúma -> Joinville; SC 2007 Avaí -> Hermann Aichinger; SC 2013 Avaí -> Figueirense; SC 2016 Figueirense -> Criciúma; SC 2022 Figueirense -> Hercílio Luz; SE 1974 Cotinguiba -> Itabaiana; SE 1997 Olímpico-SE -> Sergipe; SE 1999 Lagartense -> Coritiba-SE; SE 2002 Sergipe -> Guarany-SE.

Rebaixados que mudam contra o site: AL 2025 (+Igaci), BA 2022 (+Vitória da Conquista), PE 2020 (+Decisão), RN 2026 (+Potyguar
Seridoense), SC 2015 (+Marcílio Dias), SC 2016 (+Guarani-SC); DF e MG só os nomes. PE 2020 e SC 2015 são do RC5-430 (parte 3).

**partida_id que mudam de jogo (contra d372daa31):** PB 1972 (2: os refeitos sem gols), 1974 (79) e 1996 (118) (os jogos que
voltaram); RN 1970 (13: a fase do desempate) e 1972 (9: o jogo que voltou e o refeito). Teste de carga: OK nas 27.

**Agente 1:** ainda não recarregar (falta a parte 3 e a reconferência).

## Parecer da revisão de 29/12 (2º, Brasil): parte 3, os baixos — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-428 | feito | os partida_id que mudam de jogo contra o site estão abaixo, liga a liga (a conta do recado de 29/12 era só contra o commit anterior) |
| RC5-429 | feito | leitor comum de autores (`gols._ACENTOS_AUTORES`): as letras perdidas com uma leitura só (Fábio, Romário, Túlio, César, Mário, Zé, Sérgio e outras): RJ 2003-2004, GO 2001 e BA 2003-2004 de 229 autores com o caractere quebrado para 20; ficam os de duas leituras (N?lson, Al?, Ed?lson, Ariv?lton, Or?quio, T?o, Cac?, N?bio, Cl?sio) |
| RC5-430 | feito em parte | PE 2020: Petrolina e Decisão rebaixados, os dois últimos do Quadrangular de Descenso da página (`REBAIXADOS_PAGINA` no pacote do PE, com a nota). SC 2015: **não feito**, o 2º rebaixado precisa de fonte (fica só o Marcílio Dias) |
| RC5-431 (RN 2004) | feito | volta da semifinal São Gonçalo 1-1 Potiguar: Allison no São Gonçalo e Canindezinho no Potiguar (o colchete da volta já vem na ordem do mandante dela; correção da página) |
| RC5-434 | feito | as frases inteiras traduzidas: "pontos dados ao Alecrim: o América escalou um jogador irregular" (RN 1944), o mesmo no PB 1934, e MA 1998 "jogo refeito em 29/06; o jogo terminou 3-2, mas o Imperatriz escalou um jogador irregular" |
| RC5-436 (RN 2018) | não feito | sem 2ª fonte: o 2018 vem só do ogol, e nem a coleta nem a revisão têm o Futebol Nacional ou o Bola n@ Área desse ano |
| RC5-442 (RR 2024, 1978) | feito | pela ordem da D-263 (parte 1): 2024 Monte Roraima 3º, 1978 Baré 3º, como o site |
| RC5-443 (PI 2004) | feito | leitor comum de autores: o "p" sem minuto no fim do nome ("Alcimar p", "Sílvio p") é pênalti |
| RC5-444 (AP 1975) | feito | o São José 1-1 Trem de 26/10 com a fonte "Futebol Nacional" |
| BRSE1-013 | feito | SE 2022 Renan Gorne (Confiança) 11 e 2023 Neto Oliveira (Falcon FC) 6, pelo Futebol Nacional e pela Wikipédia pt (D-75; `ARTILHEIRO_MANUAL` no pacote do SE) |

**partida_id que mudam de jogo contra o site (6121ddd97; RN e RO contra dfd9b513), todas as partes desde então:** al-1: 1927 2, 2004 2, 2008 2; am-1: 2020 13; ap-1: 1975 6, 2007 1, 2008 1, 2011 2;  novos 1; ba-1: 1953 23, 1960 38, 1997 4, 1999 4;  novos 3; es-1: 2005 3, 2009 22, 2013 12; ma-1: 2008 26;  sumidos 1; mg-1: 1933 1; mt-1: 1942 13;  novos 7; pb-1: 1974 76, 1996 114, 2016 18;  novos 2; pr-1: 1926 22, 1935 8, 1963 129;  novos 10; rj-1: 1997 99, 1998 64;  sumidos 1; rn-1: 1943 15, 1970 13, 1972 8, 1988 20, 1990 18, 1993 62, 1994 72, 1997 6, 1999 39, 2003 25, 2006 43, 2008 77, 2011 47, 2012 51;  novos 2;  sumidos 3; ro-1: 2003 10; rs-1: 1979 9, 1995 23; se-1: 1999 5;  sumidos 1; sp-1: 1969 27, 1988 12, 1994 112, 1995 108, 1998 11, 2004 6, 2014 61. Total: 1.585 ids.

**Mudam (parte 3):** os 27 estaduais pelos autores e pelas observações do leitor comum (poucas linhas fora do RJ, GO, BA, PI,
RN, PB, MA, SE, PE e AP). Nenhum partida_id muda de jogo nesta parte. Teste de carga: OK nas 27.

**Agente 1:** recarregar os 27 estaduais, a A2, as Séries C e D e a Copa do Brasil depois da reconferência; renomear os clubes
1484, 1495 e 1532 e o Dom Pedro (Real Brasília) (parte C); o clube novo 3º Distrito (MT 1942).

## Parecer da revisão de 30/12 (Brasil): parte 1, D-268, D-269, D-270 e os médios que impedem a recarga — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| D-268, RC5-487 | feito | nos 26 `classificacao()`: quando todos os que pararam no mesmo alcance caíram numa fase de liga, ficam pelos pontos da última fase de liga que todos jogaram (somando as fases da mesma ordem, como os dois turnos, para que o expulso não suba por ter jogado menos; sem o torneio de rebaixamento, fora do alcance); quem caiu no mata-mata (semifinal, disputa do 3º lugar) fica como antes, pela campanha (D-02 A; PE 2014: o Salgueiro venceu a disputa do 3º lugar). AM 2002 São Raimundo, MG 1999 Cruzeiro, MG 2000 América-MG, PA 2003 Paysandu, RN 2013 ABC, RS 1978 Caxias, RS 2000 Internacional, RS 2001 Caxias, RS 2002 Juventude, SE 2002 Sergipe: todos como o site |
| RC5-488 | feito | o ajuste de uma tabela de fase sem jogos vale em toda conta dos pontos (BA 1997: o -5 do São Francisco está na tabela "Fase final" e os jogos na "Segunda fase"): Juazeiro 3º, São Francisco 5º. PR 1993: a ordem do meio da tabela segue os pontos da Segunda fase (D-268); o -5 do Paranavaí é do torneio de rebaixamento (a tabela dá 4 pontos com 2 V e 5 E), fora do alcance |
| RC5-489 (SC 2022) | feito | colchetes de autores sem o "]" fechados na página (a continuação da nota engolia o título "SEMIFINAIS"): 4 jogos de semifinal, Concórdia 3º |
| RC5-480 (MA 1974) | feito | pela D-268 (o Third Stage é a última fase de liga comum): Sampaio 3º, Ferroviário 4º |
| D-269 (SC 2015) | feito | rebaixados Marcílio Dias e Guarani de Palhoça, com a nota (o Guarani ficou na 1ª divisão em 2016 pela desistência do Hermann Aichinger); `REBAIXADOS_DECISAO` no pacote do SC |
| D-270 (TO 2003) | feito | vale a classificação final da página: Tocantins 6º, Interporto 7º |

Terceiros que mudam contra o site depois desta parte: 47 (eram 72). Dos que saíram da lista, a maior parte voltou ao do site pela
D-268. Novos nesta parte: PE 1997 (Santa Cruz 3º, 33 pontos na última fase de liga comum, à frente do Santo Amaro) e RS 2013
(Juventude 3º à frente do São Luiz).

**partida_id que mudam de jogo (contra f0a64d701):** SC 2022 (2: as semifinais). Teste de carga: OK nas 27.

**Agente 1:** am, ba, ma, mg, pa, rn, rs, sc e se ainda esperam a reconferência desta parte.

## Parecer da revisão de 30/12 (Brasil): parte 2, a classificação final da página e os médios — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-490 (D-263 item 4, D-74) | feito | a classificação final que a página publica vale do 3º para baixo também quando o 2º dela não é o vice do pacote ou quando faltam clubes nela (com metade dos clubes ou mais): campeão, co-campeões e vice em cima, os que ela não traz depois, na ordem calculada (fonte "RSSSF (classificação final publicada, do 3º para baixo)"). O leitor comum marca também a tabela que vem logo depois de uma linha "Overall Table" / "Final standings" sozinha, e "Final division standings". Vale em 127 edições. Da lista da revisão: CE 1994 Guarany 3º, RO 1975 Cruzeiro 3º, PI 1961 Comercial 3º, GO 1959, MA 1986, MG 1952, PA 2008, AL 2007, AM 2006 e RJ 2012 como a página; CE 2004 Limoeiro 3º |
| RC5-490 (BA 1949, MG 1989, RS 1989, SE 1947, SE 1954) | não feito | a tabela final da página se parte na leitura (os pontos na frente, colunas a mais, linhas que não fecham): fica a ordem calculada; é a leitura de cada página, para a próxima parte |
| RC5-014 (CE 1994) | feito | a "Overall Table" dá ao Icasa 29 jogos com 9 V, 10 E e 11 D (são 30): corrigido na página, a tabela não se parte mais; Guarany 3º, Fortaleza 4º |
| BRPI1-018 (PI 1961), RC5-439 (RO 1975) | feito | pela "Final Standings" da página: Comercial 3º; Cruzeiro 3º |
| RC5-484 (MS 2003) | feito | a classificação final da página (Mundo Novo 9º) e os 4 rebaixados dela, com o Paranaibense (`REBAIXADOS_PAGINA` no pacote do MS, com a nota) |
| RC5-479 (PB 1996) | feito | o W.O. Conceição x Guarabira de 05/05 ("FA awarded a WO victory to Conceição") conta: Conceição 6º, 24 jogos, 40 pontos, como a página |
| RC5-482 (SE 1953) | feito | pela "Final division standings" da página: Sergipe 3º, Confiança 4º (o ADM, 4 jogos, sai do 4º) |
| RC5-482 (SE 1954), RC5-483 (SE 1989) | não feito | a tabela final da página sai vazia (1954) ou partida (1989: colunas de bônus) na leitura; o SE 1989 também precisa separar as finais do 2º turno |
| RC5-436 (RN 2018) | feito | o Santa Cruz 3-0 América da 1ª fase em 09/02/2018, pelo Futebol Nacional (`datas_corrigidas.csv`; o ogol dava 18/03, o dia do 1-2 da 2ª fase) |

**Terceiros que mudam por esta parte (a tabela final da página):** AC 1996 Independência -> Vasco da Gama-AC; AL 1987 ASA -> CSA; AL 1997 ASA -> Miguelense; AL 2007 CRB -> ASA; AM 1996 Rio Negro-AM -> São Raimundo; AM 2006 Rio Negro-AM -> Nacional-AM; BA 2006 Bahia -> Fluminense-BA; CE 1994 Fortaleza -> Guarany; CE 2004 Atlético Cearense -> Limoeiro; GO 1959 Campineira -> Goiás; GO 1996 Anápolis -> Vila Nova-GO; GO 1997 Jataiense -> Bom Jesus EC; GO 2000 Anápolis -> Goianésia; GO 2004 Goiás -> Jataiense; GO 2007 Vila Nova-GO -> Canedense; MA 1986 Tupan -> Imperatriz; MA 2002 Moto Club -> Maranhão; MG 1952 Villa Nova-MG -> Siderúrgica; MG 1954 América-MG -> Siderúrgica; MG 1987 Tupi -> Uberlândia; MS 1980 EC Aquidauana -> Corumbaense; MS 2009 Itaporã -> Aquidauanense; PA 2008 Castanhal -> Paysandu; PA 2010 Remo -> Cametá; PE 2003 Náutico -> AGA; PI 1961 Auto Esporte-PI -> Comercial-PI; PR 1938 Rio Branco-PR -> Coritiba; PR 1941 Jacarezinho -> Athletico-PR; PR 1992 Paraná -> Coritiba; RJ 1996 Botafogo -> Fluminense; RJ 2002 Bangu -> Vasco; RJ 2006 Americano-RJ -> América-RJ; RJ 2007 Madureira -> Vasco; RJ 2022 Botafogo -> Vasco; RN 1974 Força e Luz-RN -> Potiguar; RO 1975 Ypiranga-RO -> Cruzeiro-RO; RO 1992 Vilhena -> União Cacoalense; RS 1988 Pelotas -> Inter de Santa Maria; RS 1990 Internacional -> Guarany-RS; SC 1973 Figueirense -> Blumenau; SC 1997 Chapecoense -> Joinville; SE 1953 Confiança -> Sergipe; SE 1987 Confiança -> Sergipe; SE 2004 Riachuelo-SE -> Itabaiana.

**partida_id que mudam de jogo (contra 627db01fc):** RN 2018 (8: a data do jogo de 09/02). Teste de carga: OK nas 27.

**Agente 1:** as ligas mudam pela tabela final da página (127 edições); esperam a reconferência desta parte.

## Parecer da revisão de 30/12 (Brasil): parte 3, os baixos — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-478 | feito | PE 2020: as quartas e o Quadrangular de Descenso viraram "Quartas de final" e "Torneio de rebaixamento" (estavam juntos na "Segunda fase"); e, quando todos de um nível jogaram o mesmo torneio de rebaixamento, ele é a última fase de liga comum (D-268): Retrô e Central à frente, Sport 7º, Vitória das Tabocas 8º, Petrolina 9º e Decisão 10º rebaixados. RS 1996 e PR 1965: os rebaixados citados abaixo dos que se salvaram. AL 1996: segue a classificação geral da página (Zumbi 6º com 27 na página; D-74) |
| RC5-481 | feito | a lista dos partida_id contra o site abaixo conta mandante, visitante ou data (como a revisão): RN 2006 44, PB 1974 79, PB 1996 118, PE 2000 1 (o 2000-0070), SE 1999 6 |
| RC5-485 (SE 2017) | feito | "Second Phase - Hexagonal" = Segunda fase e "Quadrangular do Rebaixamento" = Torneio de rebaixamento: Frei Paulistano 6º; Dorense, Lagarto, Estanciano e Botafogo como o quadrangular |
| RC5-486 | feito | leitor comum: o colchete "[missing dates and results]" / "[other dates and results unknown]" é nota da página, não autores (AP 1975-0033, AC 1957-0029) |
| RC5-491 (ES 1977) | feito | no caso da D-247 o desempate depois dos pontos por jogo é pelo saldo e pelos gols pró por jogo da fase: Santo Antônio 7º e Vitória 8º; III de Maio 11º e Caxias 12º. **Pergunta ao Guilherme:** o "Grupo dos perdedores" do ES 1977 é a mesma fase que o dos vencedores (hoje sim) ou um nível abaixo? |
| RC5-492 (MG 1956) | feito | os dois "stages" são os turnos (1º e 2º Turno): Siderúrgica 3º, Democrata-SL 4º; título dividido como antes |
| RC5-432 (MA 1996-0004) | feito | a nota continuava à direita do título "Round 2": correção da página |
| RC5-429 | sem prova (D-266) | os 20 autores com a letra perdida de duas leituras (GO 2001 16, RJ 2003 3, BA 1): ficam como a página; tentei o ogol e o Futebol Nacional dos mesmos jogos, que não trazem os autores dessas edições; reabre com fonte nova |

Também desta parte: RJ 2018, Bonsucesso rebaixado (a página: "os 2 últimos do Grupo X são rebaixados"; na ordem do Grupo X os
últimos são Bonsucesso e América, e o América joga 2019).

**partida_id que mudam de jogo contra o site (6121ddd97; SP e TO fa589a5a9; RN e RO dfd9b513), todas as partes desde então:**
al-1: 1927 2, 2004 2, 2008 2; am-1: 2020 13; ap-1: 1975 6, 2007 1, 2008 1, 2011 2;  novos 1; ba-1: 1953 23, 1960 38, 1997 4, 1999 4;  novos 3; es-1: 2005 3, 2009 23, 2013 12; ma-1: 2008 26;  sumidos 1; mg-1: 1933 1; mt-1: 1942 13;  novos 7; pb-1: 1974 79, 1996 118, 2016 18;  novos 2; pe-1: 2000 1, 2020 8; pr-1: 1926 22, 1935 8, 1963 133, 1980 33, 1996 33;  novos 10; rj-1: 1997 103, 1998 65;  sumidos 1; rn-1: 1943 15, 1970 13, 1972 8, 1988 20, 1990 18, 1993 62, 1994 72, 1997 6, 1999 39, 2003 25, 2006 44, 2008 77, 2011 47, 2012 51, 2018 8;  novos 2;  sumidos 3; ro-1: 2003 10; rs-1: 1979 9, 1995 24; sc-1: 2022 2; se-1: 1999 6, 2017 40;  sumidos 1; serie-c: 1995 10. Total: 1.403 ids (mudança de mandante, visitante ou data; as trocas de nome da D-187 e do BRAMG1-009 não contam).

Teste de carga: OK nas 27.

**Agente 1:** recarregar as ligas depois da reconferência (am, ba, ma, mg, pa, rn, rs, sc e se esperavam a parte 1; todas
mudam nas partes 2 e 3).

## Parecer da revisão de 30/12 (2º, Brasil): parte 1, os altos e a D-295/D-296 — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-517, D-296, RC5-510 | feito | a tabela final da página só vale quando é a da EDIÇÃO: depois do último jogo da página (a tabela de uma fase, como o Octogonal da Morte do RS 1988 ou a "for relegation purposes" do RS 1990, vem antes de jogos de outra fase), com o campeão entre os dois primeiros (a "Final Table" de soma de pontos, com o campeão em 4º ou 5º, não; D-296: BA 2011 e 2013, CE 2013, MA 2013, PA 2010 e 2011, PE 2013 voltam ao site) e com todos os nomes ligados a clubes. RS 1988 Pelotas 3º, RS 1990 Internacional 3º, e as 21 edições do RC5-517 voltam ao site. O leitor também reconhece "Classificação Final" com letras quebradas |
| RC5-518 | feito | leitor comum: a tabela que uma linha de traços ou uma linha solta partiu continua quando a numeração segue e nenhum jogo entrou no meio; com a regra acima, as 8 edições voltam ao site (GO 2004 Goiás, MG 1984 América, RJ 2007 Madureira...) |
| RC5-519 | feito | a tabela com um nome que não liga a clube fica de fora, com aviso no log (MS 1980, MA 1986, MG 1980, 1987, 1993: a ordem calculada, como o site) |
| RC5-520 (MG 1987) | feito | a tabela final é ligada pelos nomes de todos os jogos da edição e pelo nome ligado numa fase, antes do nome solto: Atlético-MG vice; rebaixados Atlético Três Corações e Democrata-GV |
| RC5-521 (RS 1997) | feito | "Grêmio (Santana/Livr.)" é o Grêmio Santanense (correção da página): Grêmio vice; Grêmio Santanense rebaixado |
| D-295, RC5-514 | feito | a D-268 só com isento (alguém pulou uma fase, ou o grupo de uma fase, anterior à última que jogou; as fases de dentro de um turno não contam, e o expulso que parou antes não é isento): aí contam só as fases que todos jogaram (a última de liga, ou os jogos de mata-mata comuns, D-292). Sem isento, a campanha toda (D-02 A), com os mata-matas de turno; os pontos da última fase só para quem chegou à fase final e como desempate da campanha (MA 1974, RC5-480). Os 11 do RC5-514 voltam ao site |
| RC5-513 | feito | o isento eliminado no mata-mata vai pelas fases que todos jogaram: CE 2014 Guarany, CE 2022 Ferroviário, BA 2001 Vitória, PA 2002 Remo, PB 2018 Treze, PE 2024 Retrô, RS 1936 Riograndense |
| RC5-512 | feito | a disputa do 3º lugar decide o 3º e o 4º antes de qualquer conta; no PE, "Fourth Phase - Decisão/Disputa Third Lugar" vira "Disputa do 3º lugar" (antes "Quarta fase"): MT 2020 Luverdense, PE 2015 Sport, PE 2019 Afogados |
| RC5-511 (PR 1965) | feito | o "First Stage" é o 1º turno da Zona Norte (mesma fase da Zona Sul): Londrina 3º, como o site |

Também desta parte: SC 1951 Hercílio Luz 3º (no nível das quartas há isentos das fases anteriores, como Estivadores, Ipiranga e
Criciúma: contam só as quartas, D-295) e MA 2022 Moto Club 3º (sem isento: a campanha com os mata-matas de turno, 14 x 13).

**Terceiros que mudam contra o site de hoje (f0a64d701 nas ligas recarregadas; 6121ddd97 nas outras; RN dfd9b513):** AM 2006 Rio Negro-AM -> Nacional-AM; AP 1976 Amapá -> Macapá; BA 1948 Ypiranga-BA -> Vitória; BA 2000 Camaçari -> Juazeiro; BA 2001 Colo Colo-BA -> Vitória; BA 2006 Bahia -> Fluminense-BA; CE 1948 Fortaleza -> Ferroviário-CE; CE 1994 Fortaleza -> Guarany; CE 2014 Icasa -> Guarany; CE 2022 Iguatu -> Ferroviário-CE; CE 2024 Ferroviário-CE -> Maracanã; GO 1959 Campineira -> Goiás; MA 1985 Maranhão -> Imperatriz; MA 2022 IAPE -> Moto Club; MG 1941 América-MG -> Cruzeiro; MG 1952 Villa Nova-MG -> Siderúrgica; MG 1956 Democrata-SL -> Siderúrgica; MG 1985 Valeriodoce -> América-MG; MG 1987 Tupi -> Uberlândia; MG 1988 Esportivo-MG -> Fabril; MT 1979 União-MT -> Dom Bosco-MT; MT 2020 Dom Bosco-MT -> Luverdense; PA 1981 Izabelense -> Tuna Luso; PA 1998 Tuna Luso -> Bragantino-PA; PA 2002 Ananindeua -> Remo; PA 2008 Castanhal -> Paysandu; PA 2016 Remo -> São Raimundo-PA; PB 1999 Nacional-PB -> Sousa; PB 2018 Serrano-PB -> Treze; PE 2015 Central -> Sport; PE 2019 Salgueiro -> Afogados da Ingazeira; PE 2024 Santa Cruz -> Retrô FC; PR 1981 Athletico-PR -> Matsubara; RJ 2012 Vasco -> Flamengo; RJ 2022 Botafogo -> Vasco; RN 1943 Atlético Potiguar -> ABC; RN 1966 Riachuelo-RN -> América-RN; RN 1970 Ferroviário-RN -> Alecrim; RN 1972 Força e Luz-RN -> América-RN; RN 2017 Potiguar -> América-RN; RO 1997 Vilhena -> Vila Nova (Ji-Paraná); RS 1936 Novo Hamburgo -> FC Riograndense; RS 1974 Caxias -> Atlético-RS; RS 2001 Caxias -> Pelotas; SC 1951 Olímpico-SC -> Hercílio Luz; SC 1995 Joaçaba EC -> Imbituba; SC 2007 Avaí -> Hermann Aichinger; SC 2013 Avaí -> Figueirense; SC 2016 Figueirense -> Criciúma; SC 2022 Figueirense -> Concórdia; SE 1974 Cotinguiba -> Itabaiana; SE 1997 Olímpico-SE -> Sergipe; SE 1999 Lagartense -> Coritiba-SE; SE 2012 Socorrense-SE -> São Domingos-SE; SE 2014 Estanciano -> Sergipe.

**partida_id que mudam de jogo (contra 8e11eb4a8):** PE 2014, 2015, 2017, 2018 e 2019 (24: a disputa do 3º lugar com fase
própria). Teste de carga: OK nas 27.

## Parecer da revisão de 30/12 (2º, Brasil): parte 2, os médios de jogos, o RC5-429 e a D-294 — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-429 | feito | os 20 nomes pelo Futebol Nacional dos mesmos jogos (o "sem prova" saiu): GO 2001 Téo, Cacá, Núbio, Nélson Bertolazzi, Clésio; RJ 2003 Alê, Edílson, Éverton Oréquio; BA 2004 Arivélton (`gols._ACENTOS_AUTORES` e, para o "N?lson", o nome inteiro) |
| D-294, RC5-491 (ES 1977) | feito | o "Losers Group" é a Repescagem (um nível abaixo, fora do alcance): 5º a 9º os eliminados do grupo dos vencedores (Vitória, Guarapari, Santo Antônio, São Mateus, Veneciano), depois os do grupo dos perdedores que não subiram (Leão de São Marcos, Santos de Barra, Caxias, III de Maio) e o Universitário (CEUNES). Dentro de cada bloco a ordem é a da campanha (D-02 A, D-295: sem isento); a página dá a ordem das tabelas dos grupos (Guarapari, Santo Antônio, Vitória...; Santos, Leão, III de Maio, Caxias). **Pergunta:** vale a ordem da tabela de cada grupo? |
| RC5-505 (SE 2006) | feito | o placar com o travessão do Windows-1252 ("1\x960") e o colchete dos autores sem "]" (que engolia o Riachuelo 3-0 Guarany): 90 jogos, como a página; Sergipe 3º, Riachuelo e Boca Júnior rebaixados. A tabela da página dá ainda 38 pontos ao Pirambu (o pacote, 36) e 27 ao Lagartense (28) |
| RC5-506 (CE 1928) | feito | "--- ? --- Fortaleza 6-0 Fluminense": a data desconhecida na linha do jogo; o jogo entra, sem data |
| RC5-507 (RO 2005) | feito | o colchete dos autores do Cruzeiro 0-6 União fechado com ")": entra o Pimentense 1-1 Ji-Paraná de 04/06 |
| RC5-482 (SE 1954), RC5-483 (SE 1989), RC5-490 (BA 1949, MG 1989, RS 1989, SE 1947) | não feito | a tabela final dessas páginas se parte na leitura (os pontos na frente, colunas de bônus, linhas que não fecham): o conserto é página a página |

### Fechados por falta de prova (D-266)

A regra (D-266): a pendência sem como ser analisada, depois de procurar fontes novas, fecha "sem prova": o pacote fica, o motivo
e as fontes tentadas ficam escritos aqui, e reabre com fonte nova.

| id | situação | motivo e fontes tentadas |
|---|---|---|
| (nenhum aberto) | | o RC5-429, fechado assim na parte 3 do parecer de 30/12, reabriu com o Futebol Nacional e está feito acima |

**partida_id que mudam de jogo (contra b77996571):** ES 1977 (76: a Repescagem na ordem das fases), RO 2005 (6; 1 novo), SE 2006
(25; 40 novos), CE 1928 (1 novo). Teste de carga: OK nas 27.

## Parecer da revisão de 30/12 (2º, Brasil): parte 3, os baixos — 30/12/2026

Nenhum campeão ou vice muda nesta parte.

| id | situação | como está no pacote |
|---|---|---|
| RC5-508 (SE 2011) | feito | quando o placar da página está invertido e o ogol o corrige, os autores trocam de lado: o gol do Joabio fica com o Socorrense |
| RC5-509 | feito em parte | leitor comum (`rsssf.separar_notas_dos_autores`): no texto dos autores só os autores; a nota numerada ("[2] ...", "[*] ...") e a frase da página entre colchetes vão para a nota do jogo, e o texto de outro jogo colado sai. Dos 103 da lista da revisão (BR26/notas_gols2.txt), 91 saíram; **ficam os 12 com "cancelled" ou "annulled"** (GO 1985-0153, MG 1920-0031, 1933-0060, 1955-0039, 1958-0177, PB 1931-0026, 1932-0019, 0023, 0025, 0037, PE 1986-0071, RN 1986-0026): na nota do jogo, a regra dos jogos anulados os tiraria (7 sumiram no teste). **Pergunta:** esses jogos saem do pacote (anulados) ou ficam com a nota? |
| RC5-515 (SC 2015) | feito | o hexagonal e o quadrangular do rebaixamento separados: Metropolitano 5º e Criciúma 6º, depois Hermann Aichinger, Avaí, Guarani-SC e Marcílio Dias (rebaixados) |
| RC5-516 (RJ 2018) | feito | América também rebaixado com o Bonsucesso (a regra da página e a Wikipédia pt), com a nota de que joga o Carioca de 2019 (`REBAIXADOS_FONTES` no pacote do RJ) |

**partida_id que mudam de jogo (contra 26f48fa12):** SC 2015 (40: o quadrangular com fase própria). Teste de carga: OK nas 27.

**Agente 1:** recarregar as ligas depois da reconferência das três partes (b77996571, 26f48fa12 e o desta parte).

## Parecer da revisão de 02/01/2027 (Brasil): reconferência do 596e7d9d7 — 02/01/2027

Nenhum campeão ou vice muda. Tudo num commit só (os altos, as tabelas e o isento, os jogos e os baixos).

### Os altos

| id | situação | como está no pacote |
|---|---|---|
| RC5-570 | feito | o filtro do texto dos autores (`rsssf.separar_notas_dos_autores`) não mexe em colchete aninhado nem sem "]" e, sem nota a tirar, devolve o texto intacto: a Série C 2021 e 2022, o SP 2018 e 2025, a BA 2013 e o PI 2004 têm os gols do 8e11eb4a8. SP 2014 e A2 2014: "Gian (own goal]", "Mirita (own goal]" e "De Lazzari (own goal]" sem o ")" na página (correção da página): os 3 jogos e os 3 de baixo com os seus gols |
| RC5-580 (SC 1995) | feito | o "Group C" de cada turno é o torneio de rebaixamento (C1 e C2) e as semifinais e finais de cada turno são do turno ("1º/2º Turno - Semifinal/Final"): 3º Figueirense, 4º Joaçaba; Imbituba, Tupy e Sombrio rebaixados (18º a 20º) |
| RC5-585 | feito | no ramo da classificação geral, a tabela marcada que vem antes do último jogo só vale quando os jogos de cada clube são os da campanha (80% das linhas): RJ 2022 Botafogo 3º, Vasco 4º; RN 1997 Parnamirim 5º |
| RC5-587 (BA 2006) | feito | tabela da página só vale com o campeão em 1º: a "Classificação Geral" de soma de pontos (campeão em 2º) não vale (D-296); 3º Bahia |
| RC5-517 (PA 2021, RJ 2022) | feito | PA 2021 Castanhal 4º (a "FIRST STAGE" vem antes do último jogo e não tem os jogos da campanha); RJ 2022 pelo RC5-585 |

### O isento e as tabelas

| id | situação | como está no pacote |
|---|---|---|
| RC5-579 | feito | o isento se marca só pela fase, sem o rótulo de grupo, e os desempates (jogos extras de alguns) não contam como fase pulada: CE 2024 Ferroviário-CE 3º, RO 1997 Vilhena 3º, AP 1976 Amapá 3º (pela campanha, D-295). PB 1999: as quartas de cada turno ("First/Second Stage - Quarterfinals") eram a 1ª e a 2ª fase; agora "1º/2º Turno - Quartas de final" (o Sousa não se classificou, não foi isento): Nacional-PB 3º; do 7º para baixo vale a campanha (Vila Branca e Atlético-PB à frente de Sociedade e Serrano). Das 33 da lista grupo_misto, as que não estão citadas aqui ficam iguais ao 596e7d9d7: a diferença delas contra o site é a D-295 (sem isento, a campanha toda), já reconferida |
| RC5-578 (RS 2001) | feito | a 1ª fase da página (de que Grêmio, Internacional, Juventude e Caxias foram dispensados, "byes") é a "Fase classificatória" (FASE_ANO): Caxias 3º, Internacional 4º, Pelotas 5º, como o site. O mesmo no RS 2000 (o isento de verdade que o rótulo de grupo marcava): Internacional 3º, como o site |
| RC5-586 (BA 2011, MA 2013) e D-296 | feito | a tabela do modelo "PTS M W D L GP GA GD AVG" nunca vale (`rsssf.Tabela.soma`, pela linha do cabeçalho) e a tabela da página só vale com o campeão em 1º: BA 2011 e MA 2013 do 4º para baixo como o site. O mesmo modelo, fora da lista da D-296, em PA 2007, PB 2013, PE 2010 e SE 2013: fica a ordem calculada (PA 2007 Ananindeua 3º, isento da fase preliminar; PB 2013 Campinense e SE 2013 Confiança 3º, isentos da 1ª fase, D-295; PE 2010 Santa Cruz 3º, como o site) |
| RC5-588, RC5-439, BRPI1-018, RC5-482 | feito | a tabela final volta a valer: AL 2007 ("Overall Table" no alto da página, com os jogos da campanha) ASA 3º; PI 1961 (a linha do Ríver com 11 V, 3 E e 1 D em 14 jogos, corrigida pelos jogos: 10, 2 e 2) Comercial 3º; RO 1975 (a linha do Flamengo com 3 D, corrigida: 5) Cruzeiro 3º; SE 1953 (a tabela da Divisão Principal antes das finais estaduais) Sergipe 3º; MA 1986 ("Vitória Do Mar" liga pela grafia igual fora a maiúscula, `rsssf.casar`) Imperatriz 3º |
| RC5-490 | feito | a tabela final da página ordena os clubes que traz; o clube que ela não traz e foi mais longe que todos os dela fica acima deles (PR 1941: a tabela da liga de Curitiba vem antes das finais estaduais; Jacarezinho, semifinalista, fica 3º) |
| RC5-581 (SC 1951) | feito | "First Stage"/"Second Stage" eram a ida e a volta da fase preliminar e das semifinais: agora "Fase preliminar" e "Semifinal"; a "Final classification" da página, em texto, dá a ordem do 3º para baixo (`CLASSIFICACAO_PAGINA`): Olímpico 3º, Hercílio Luz 4º |
| RC5-582 (PR 1981) | feito | o quadrangular do fim de cada turno é "1º/2º Turno - Fase final": Athletico-PR 3º, como o site |
| D-307 | feito | os 4 anulados de fato saem da conta (MG 1920-0031, MG 1955-0039, MG 1933-0060, RN 1986-0026; `NOTAS_D307` + a regra dos anulados); os 8 ficam e contam, sem a nota no texto dos autores (GO 1985-0153, MG 1958-0177, PB 1931-0026, PB 1932-0019, 0023, 0025, 0037, PE 1986-0071) |
| D-306, RC5-584 (ES 1977) | feito | dentro do bloco do grupo dos perdedores vale a campanha toda, com a Repescagem como a última fase de quem a jogou: Santos de Barra 10º, Leão de São Marcos 11º |

### Os jogos

| id | situação | como está no pacote |
|---|---|---|
| RC5-509, RC5-571 | feito | o texto de outro jogo colado sai com tudo o que vem depois dele (a rodada, a data de outro jogo "[28-03]"/"[Jul 14]"/"24.10.1953", o placar entre dois nomes com maiúscula; "0-1 and 4-2 Ezio" não é outro jogo) e o colchete que a página deixou aberto fecha: CE 2002-0128, MG 2004-0007, PR 2005-0018 e 0094, RJ 1953-0090 só com os seus autores; BA 2009-0101 e MG 1957-0012 com os gols (as páginas corrigidas: "Ewerton(36p, 60p;" e "Aires (20,"); RJ 1991-0260 e PR 2024-0050/0062 com os autores de volta no texto; SP 2018 com os seus autores (como no 8e11eb4a8) |
| RC5-572 | feito | as notas de rodapé por letra ("[a] 1st leg played in ...", Copa do Brasil) saem do jogo de cima; a nota de rodapé "[2]"/"[*]" vai para o jogo marcado com o mesmo sinal (RS 2008 Grêmio 2-3 Juventude; PE 1979 Náutico 2-0 Central de 20/06; CE 2000 Itapipoca 1-1 Ceará); Copa 2002: a nota do Vasco x CSA na volta do Vasco x CSA; RJ 1971 e PI 1989: a nota do outro jogo saiu. Na Copa, as observações ficam iguais às do 8e11eb4a8, fora essa |
| RC5-574 | feito | PR 1941: a volta da final da cidade (Coritiba 1-0 Athletico-PR, 26/10, Neno) entra; RJ 1971 Bangu x América (27/06) e RJ 1973 Olaria x América (15/08) saem (OGOL_IGNORAR: a página os dá como não jogados, e a tabela da fase de 1971 dá 13 jogos aos dois) |

### Os baixos

| id | situação | como está no pacote |
|---|---|---|
| RC5-573 | feito | PB 1992-0211 e RJ 1997-0106 com a nota; MA 2007-0096 (a frase em português: o filtro reconhece "jogo", "encerrado", "decidir"...) com a nota; ES 2014: a nota "Botafogo ... lost 6 points" vai para a observação da edição (a do jogo não leva nota de pontos perdidos) |
| RC5-575 (RO 2005) | feito | Pimentense x Cruzeiro-RO de 26/05: W.O. do Cruzeiro, sem gols |
| RC5-576 (SE 2006) | feito | Lagartense x Pirambu de 12/03: vitória do Pirambu fora de campo, sem gols (em campo 1-1, na observação), como o Juazeiro x Guarany do CE 2001 |
| RC5-577 | feito em parte | as datas soltas e os W.O. de outro jogo saem do texto dos autores (pelo corte de outro jogo); MG 1928-0072: a nota dentro do colchete aberto dos autores vai para a observação. RJ 1924 LMDT: os três W.O. da página que não entravam (Confiança x Americano FC, Carioca x Villa Isabel, Progresso x São Paulo-Rio). **Não feito:** ES 1980 "Aor?" e RR 2006 "Le?s" (a própria página traz o "?"; não há outra fonte com os autores: o ogol do RR começa em 2008 e o Futebol Nacional do ES não tem 1980); MA 1988 Tocantins x Expressinho ("won ... [postponed to ??/07]") e MS 1988 EASA x Aquidauana ("drew ... [EASA won?]"): a própria página tem dúvida, ficam fora |
| RC5-583 (PA 2016) | não feito | os jogos do 2º turno vêm do ogol todos como "Semifinal" (8 jogos, quase todos 1-1) e "Primeira fase/Grupo A2"; separar os turnos pede conferir os placares do ogol em outra fonte. O 3º segue São Raimundo (o site, Remo) |

Fora dos ids: CE 2001 Juazeiro x Guarany segue W.O. do Juazeiro (a nota da página partida pela data de baixo foi juntada). PR 1992-0189
e outros 8 jogos (AM 2022, BA 1959, CE 2000, MG 1988, RJ 1924, 1925 e 1993, RN 1983) perdem "gols" que eram datas ou rodapés lidos
como autor ("Feb 3", "Dec 12", "a] O livro ..."). Textos "[cancelled]" que ficam como estavam (não são da D-307): GO 1982-0131,
PB 1932-0015 e 0017, PB 1933-0043, PB 1983-0199.

**Outras ordens que mudam (sem mudar o 3º):** MG 1954 (o desempate do Asas criava isento falso: Siderúrgica 4º), MG 1958 e ES 1995
(o rótulo de grupo: Democrata-SL 5º; Alfredo Chaves 11º), MS 2017 (igual ao site), PE 2010 (Central, semifinalista do título, 4º; o
torneio do campeão do interior fica fora do alcance), PR 1941 (do 6º para baixo a tabela da página), RJ 1924 LMDT (os W.O.:
Confiança 11º), RJ 1973 (sem o Olaria x América: Bonsucesso 6º).

**partida_id que mudam de jogo (contra 596e7d9d7):** MG 1920 (1), 1933 (12), 1955 (53), 1957 (2), 3 a menos (D-307); PB 1997 (136:
as quartas de cada turno); PE 2010 (144: o torneio do interior); PR 1941 (2; 1 novo), 1981 (79), 1996 (158: o quadrangular de cada
turno); RJ 1924 LMDT (98; 3 novos), 1971 (1), 1973 (14), 2 a menos; RN 1986 (48; 1 a menos, D-307); RS 2000 (112: a fase
classificatória); SC 1951 (14), 1995 (175); SP 2014 (4) e A2 2014 (2). Teste de carga: OK nas 27.

## Parecer da revisão de 02/01/2027 (2º, Brasil): reconferência do 518a58421 — 02/01/2027

Nenhum campeão ou vice muda.

| id | situação | como está no pacote |
|---|---|---|
| RC5-570 | feito | os pacotes de bra-serie-c e bra-pi-1 entram no commit (a lista do commit anterior saiu do `git status` contra o HEAD local, antigo, e deixou de fora os arquivos iguais a ele); o "[og] Nome" vira gol contra com o nome limpo (`gols.py`; nenhum "og]" na Série C) |
| RC5-638 (SE 2006), D-322 | feito | a classificação por rodada conta o W.O. e a vitória dada fora de campo como vitória sem gols e o empate de placar desconhecido como empate; o jogo sem resultado sai, sem zerar a fase: SE 2006 com as 180 linhas (Pirambu 38 pontos, como a página); de quebra, SE 1943, 1947, 1980, 2014 e 2022 ganham a classificação por rodada e a de 2008 fica completa |
| RC5-635 | feito | caso a caso (JOGOS_ANULADOS): saem da conta PR 1981 Colorado 1-0 Toledo de 19/09 (6º Cascavel, 7º Operário, 8º Colorado, como a página); RJ 1909 os 3 do Bangu, 1926 Flamengo x São Cristóvão, 1929 América x Botafogo, 1931 SC Brasil x Flamengo de 22/11 (vale o W.O. de 27/12), 1932 SC Brasil x Vasco, 1935 FMD os 2 jogados de novo, 1963 Bonsucesso x Fluminense e Madureira x Vasco de 18/08; PI 1963 os 3 do Auto Esporte ("anulled"). Com os anulados fora, as tabelas da página de RJ 1909, 1926, 1932 e 1963 passam a fechar. As 6 datas corrigidas desses jogos (data/coleta/bra-rj-1/datas_corrigidas.csv) saem. Ficam: RJ 1935 FMD-0085 ("result stood") e SP 1988-0181 (é o jogo novo de 02/06; o cancelado de 18/05 não está no pacote; a nota conta a história) |
| RC5-636, RC5-633 (RJ 1924 LMDT) | feito | os 3 jogos da Série B como vitória dada fora de campo aos adversários, sem gols, com o placar de campo e a nota na observação: São Paulo-Rio 19 pontos, 7º |
| RC5-630 (AM 2022) | feito | o colchete da linha do jogo é dos autores (" \| " separa mandante e visitante): 218 dos 227 gols no gols.csv; ficam no texto 2022-0027 ("erica," na página) e 2022-0052 (os autores invertidos no placar) |
| RC5-509 | feito | "[not played]" e "[date non available]" saem do texto dos autores (rótulo de baixo); "[cancelled]"/"[Cancelados]" caso a caso (NOTAS_D307 "fora"): GO 1982-0131, PB 1932-0015 e 0017, PB 1933-0043, PB 1983-0199, PR 1961-0208, PR 1962-0438; PE 1921-0028 com a nota na observação (o colchete sem "]" fecha) |
| D-321 | feito | com isento, o empate nos pontos das fases comuns sai pelas vitórias e o saldo nessas fases (`desempate_d321`): SE 2013 Itabaiana à frente do Boca Júnior; RS 2001 Esportivo à frente do São José. **Mudam 4 terceiros** (todos com isento de verdade e empate nas fases comuns): AL 2002 Murici (CRB e CSA entram na 2ª fase; Murici e Corinthians-AL 2 pontos na fase final); RR 1983 Baré; RS 1939 Novo Hamburgo (perdeu a semifinal por W.O., sem gols, e o Gaúcho em campo, 1-2: o saldo 0 do W.O. o põe à frente; a conferir); SE 1997 Olímpico (como o site) |
| RC5-631 | feito | a nota que continua à direita das linhas de baixo também quando a linha de baixo é uma data (`nota_em_coluna`, agora também no MT e no PR): RJ 2003-0060, MT 1977-0043, PR 2000-0038 inteiras (e o "[Apr 6]"/"[Mar 2]" volta a datar o jogo de baixo: PR 2000 Operário x Batel 06/04, MA 2021 IAPE x Moto Club 02/03); GO 1999-0003, MA 2021-0011 e PI 1989 (no Caiçara 1-0 4 de Julho de 07/06) pela página; MG 1958-0177 com a nota (depois da regra dos anulados); na observação da edição: GO 1985, PE 1986 e os 4 anulados da D-307 (MG 1920, 1933, 1955, RN 1986) |
| RC5-632 | feito | CE 2002, MG 2004, PR 2005 e RJ 1953: o colchete de cima fechado na página, e o jogo de baixo é lido com os seus autores (Ceará 4-2 Boa Viagem, Social 1-2 Caldense, Rio Branco 0-2 Paraná, Botafogo 6-0 Bangu); PR 1941 o Neno no gols.csv |
| RC5-634 | feito | CE 1923 sem o "Nov" (a data "[Nov ??]"); "Patric 'og", "Naldo og 7'" e "Arouca-og" como gol contra; Copa 2023 sem o "PK: x-y" no nome |
| RC5-639 (SE 1953) | feito | os clubes que a tabela da Divisão Principal não traz seguem, entre si, a tabela do Interior: Passagem 10º, Propriá 11º, América 12º, ADM 13º, Itabaiana 14º |
| RC5-640 | feito | PI 1961 e RO 1975: a correção da linha da tabela final na observação da edição |
| RC5-641 (RJ 2002) | feito | a "COLOCAÇÃO FINAL" em português (`CLASSIFICACAO_PAGINA`): 5º Botafogo, 6º Flamengo, 7º Vasco, 8º Volta Redonda |
| RC5-642 (PE 2002) | não feito | pede decisão: pela página e pelo saldo (D-263) o 4º é o Central; pela regra do RC5-480 (MA 1974: os pontos da última fase desempatam antes das vitórias) é o Intercontinental. Mudar a ordem da chave mexe em todas as edições |
| RC5-583, RC5-482, RC5-483, RC5-490 | não feito | como antes (PA 2016; SE 1954, SE 1989; BA 1949, MG 1989, RS 1989, SE 1947) |

Também: GO 1998, o "FIRST/SECOND STAGE" do quadrangular semifinal era a 1ª e a 2ª fase (o CRAC, eliminado nas quartas, virava isento e 3º pela D-321): agora "Semifinal"; Anápolis 3º, Atlético-GO 4º.

**partida_id que mudam de jogo (contra 518a58421):** CE 2002 (3), GO 1998 (21), MA 2021 (2), MG 2004 (3), PI 1963 (14; 3 a menos), PR 1981 (34), 2000 (1), 2005 (2), 2024 (2; 1 a menos no total do PR), RJ 1909 (28), 1926 (21), 1929 (40), 1931 (22), 1932 (117), 1935 FMD (55), 1953 (1), 1963 (138; 11 a menos no RJ). Teste de carga: OK nas 27.

## Parecer da revisão de 02/01/2027 (3º, Brasil): reconferência do dfaa0825b — 02/01/2027

Nenhum campeão ou vice muda.

| id | situação | como está no pacote |
|---|---|---|
| RC5-733 (SE 1997) | feito | o "Quadrangular" de maio é "Primeira fase - Final" (FASE_ANO); a "Fase final" fica só com o Triangular: 3º Sergipe, 4º Gararu, o Olímpico abaixo dos da 3ª fase |
| RC5-734 (RR 1983) | feito | `NAO_ISENTO` (o Atlético Roraima jogou a 1ª fase; o jogo, sem placar, está fora do pacote): River 3º, como o site |
| RC5-735, D-332 | feito | `desempate_d332` no nível com isento, logo depois dos pontos das fases comuns: quem perdeu por W.O. fica atrás de quem perdeu em campo. RS 1939 Gaúcho 3º; RO 1984 União Cacoalense 6º. Só no nível com isento: nas ligas, um W.O. entre muitos jogos não passa à frente das vitórias (RJ 1938 ficaria Vasco 3º) |
| RC5-736 (RS 1935) | feito | a "FINAL" de 06/10 é a final da Zona Fronteira (fase regional); o "RIOGRANDENSE" das quartas é o de Santa Maria e o "Brasil" da Zona Nordeste é o Brasil das Minas (NOME_ANO; as datas corrigidas desses dois jogos com o nome novo): 3º Novo Hamburgo, 4º Grêmio Santanense |
| RC5-729 (PR 2024) | feito | a nota em coluna no PR só antes de 2016 (depois, o texto à direita é a súmula): cada jogo de 2024 com o seu texto, como no 518a58421 |
| RC5-642, D-331 | feito | `estagio(c)`: quando a última fase é uma liga só, sem grupos, com os mesmos clubes da anterior, os pontos dela não desempatam: PE 2002 Central 4º, AGA 5º, Intercontinental 6º, e os pares da lista BR36 (do 4º para baixo). Também MS 2007 (Coxim) e PB 1974 (Nacional-PB), que a lista não traz e são o mesmo caso. SC 2001 Fraiburgo x Joaçaba não muda: o nível tem isento (a fase preliminar), e vale a D-321 |
| RC5-639 (SE 1953) | feito | `CLASSIFICACAO_PAGINA` (a tabela do Interior não é lida: não tem os gols): 10º Passagem, 11º ADM, 12º Propriá, 13º América, 14º Itabaiana |
| RC5-630 (AM 2022) | feito | o autor só pelo nome no jogo de um gol: Toró, Kelvin e Yuri no gols.csv |
| RC5-631 | feito | MT 1977-0043 com a nota inteira (a nota de três linhas, a do meio só com o recuo; e a regra do W.O. não corta mais a nota na vírgula); MA 2021: a nota no IAPE 0-2 Moto Club de 02/03 |
| RC5-730, RC5-737 | feito | os 15 anulados do RC5-635 na observação da edição (JOGOS_ANULADOS, com o motivo) |
| RC5-731 | feito em parte | "Lelé] -" e "Jones] -" limpos; "João Marcelo/PEN(2)" e "Sinval/PEN(2)" como pênalti; RN 2004 e PI 2004 com os autores da ida na ida (o público sai do texto) e a nota "1st match in Barras" na ida. **Não feito:** MG 2004 Mamoré 3-4 Uberaba: os importadores só guardam os autores que fecham com o placar, e a página não traz os do Uberaba |
| RC5-738 (SE) | feito | a classificação por rodada sai em 1943, 1947 (a liga da capital com as chaves do interior) e 2022 (os grupos sem rótulo nos jogos), como no 518a58421 |
| RC5-739 (SE 1947) | feito | o "Santa Cruz" dos primeiros jogos é o Atlântico (NOME_ANO): um clube só, 11 jogos |
| RC5-732 | não feito | o mando do ogol nas 110 edições em que a página escreve o vencedor primeiro troca o mandante de milhares de jogos (e esses partida_id): proposta de uma rodada própria, com o ok do Guilherme |
| RC5-583, RC5-482, RC5-483, RC5-490 | não feito | como antes |

**partida_id que mudam de jogo (contra dfaa0825b):** MT 1977 (2), PR 2024 (2), RS 1935 (18), SE 1947 (3), SE 1997 (24). Teste de carga: OK nas 27.
