# Revisão: 3º nível venezuelano (`ven-3`)

Revisor VEN3, 23/12/2026 (1ª revisão). Pacote `data/coleta/ven-3/pacote/` do commit ba650736 ("Coleta 3º nível
venezuelano (ven-3): 24 edições, 2.865 jogos"). A liga não está no banco local (`db/futebol.db`, só leitura: nenhuma
competição `ven-3`) nem no site (`https://clubeanalitico.pages.dev/dados/ven-3.js` devolve a página inicial) nem em
`painel/dados/`. Por isso não há telas (bloco F) e nenhum achado está no ar. Teste de carga: OK nos dois testes
(`ven-3: 24 edições, 2865 jogos, 146 clubes novos -> OK`; aviso: 43 clubes sem cidade). O banco de teste foi apagado.

**Resumo.** Os 19 campeões e os 19 vices batem com as listas da Wikipédia es (e os de 2016-2024 com a en), e 224 de 229
placares da RSSSF batem com as páginas es. Os erros sérios: o título de 2005/06 saiu de um torneio que ficou fora da
edição (o campeão não tem jogo), a final de 2018 é uma cópia da de 2017 (erro da página da RSSSF) e nenhum rebaixado
está marcado (`REBAIXADOS` vazio, o VEN2-004 de novo). Há também quatro identidades erradas e defeitos do leitor da RSSSF
(grupos, prorrogação, pênaltis). 20 achados: 3 altos, 10 médios, 4 baixos e 3 `nao-e-erro`. 2 decisões para o Guilherme.

## Fontes usadas (diferentes das da coleta)
- **Wikipédia en "Liga FUTVE 3"** (campeão e vice da Tercera; até 2011 ela lista o 4º nível):
  https://en.wikipedia.org/wiki/Liga_FUTVE_3
- **Wikipédia es, páginas de clube:** "Barquisimeto Sport Club", "Unión Deportiva Lara", "Atlético Zulia Fútbol Club",
  "Internacional de Barinas" (para onde vai "Madeira Club Lara"), "Lala Fútbol Club".
- **Wikipédia es, páginas de temporada** que a coleta baixou mas usou só para as tabelas (2009/10, 2010/11) ou não usou
  (a final de 2018 e a chave de 2023 e de 2024), e as seções "Ascensos y descensos" das temporadas seguintes.
- **Banco local:** ven-1, ven-2 e ven-copa.
- **Testados sem resultado:** transfermarkt (sem o 3º nível venezuelano); a Soccerway e o ogol, que a coleta já tinha
  descartado.

## Bloco A: edições e títulos
- **Conferido:** campeão e vice das 24 edições contra as listas da es ("Torneo Aspirantes", "Segunda División B de
  Venezuela", "Tercera División de Venezuela") e da en ("Liga FUTVE 3", 2012/13-2024).
- **Resultado:** 19 de 19 campeões e 19 de 19 vices iguais; as 5 edições sem campeão único (2004/05, 2012/13 a 2015),
  sem vice, como manda a D-31 (VEN3-018). 2025 fica fora e está certo.
- **Achados:**
  - VEN3-001 (alta) 2005/06: o campeão Zulia FC vem da final do "Torneo de Ascenso y Permanencia" de 2006 (Sport Zulia x
    Iberoamericano, 22 e 30/04/2006), que ficou fora da edição. O campeão não tem jogo, não está na classificação e o 1º
    é o Estrella Roja. Pergunta VEN3-D1.
  - VEN3-002 (alta) 2018: a "Final" Madeira Club Lara x Atlético Furrial é a de 2017 copiada (a página venez2018 da RSSSF
    repete a de 2017). A final certa é Alianza Monay 2-1 e 2-1 Ciudad Vinotinto (25/11 e 02/12/2018: lista da RSSSF e
    página es).
  - VEN3-007 (média) 2019: o campeão "Fundación Lara Deportiva" é o Barquisimeto SC (Academia Rey) do banco. A
    divergência com a lista es ("Academia Rey") não existe.

## Bloco B: classificação, acesso e queda
- **Conferido:** acesso contra a ven-2 do banco (`revisao/VEN3/sobe_desce.py`, saída `sobe_desce_saida.txt`); queda contra
  as notas da RSSSF e as seções "Descienden a la Tercera División" da es; a D-02 nas edições com fases; a varredura do
  pacote (`varredura_pacote.py`, cópia da da arg-3; `varredura_saida.txt`).
- **Acesso (VEN3-020):** o campeão está na ven-2 seguinte em 13 de 13 anos com campeão (até 2016). 2017: a vaga ficou com
  o Hermanos Colmenárez, dos mesmos donos do Madeira Club Lara (D-90), e está certo. 2019 entra com o VEN3-007. 2018, 2023
  e 2024: o campeão não está na ven-2 seguinte, e nenhuma fonte diz por quê.
- **Achados:**
  - VEN3-003 (alta): nenhum rebaixado marcado. Faltam 16 nomeados pelas fontes em 2007/08-2010/11 e a regra de 2006/07
    (`REBAIXADOS = {}` copiado da ven-2: o VEN2-004).
  - VEN3-012 (média) 2006/07: os clubes do Clausura (a fase do título) ficam misturados com os que só jogaram o Apertura
    (D-02).
  - VEN3-013 (média): 2016, 2017 e 2018 sem classificação, com jogos e tabelas de todos os grupos. Pergunta VEN3-D2.
  - VEN3-014 (baixa): fases fora de ordem em 2007/08-2010/11 (o VEN2-018).

## Bloco C: jogos e datas
- **Amostra:** os 229 jogos da RSSSF de 2009/10 e do Apertura de 2010/11 contra as páginas es da mesma temporada
  (`revisao/VEN3/wiki_x_rsssf.py`, saída `wiki_x_rsssf_saida.txt`): 224 placares iguais. As outras 4 diferenças são da
  matriz da es, e as tabelas fecham com o pacote. A es não tem datas nesses anos (VEN3-019). 2004/05 a 2008/09 e as fases
  finais de 2016-2024: só a RSSSF (as páginas es de 2006/07 a 2008/09 não têm os jogos); 2011/12 a 2018: só a Wikipédia
  es, sem 2ª fonte. A amostra por década não chega aos 20 jogos fora de 2009-2011.
- **Varredura:** nenhum clube contra ele mesmo, jogo repetido ou clube com 2 jogos no dia. Sem data: 2011/12 a 2015 todos,
  2017 quase todos (as matrizes da es não têm data), e as quartas e semifinais de 2023 e 2024.
- **Achados:**
  - VEN3-004 (média) 2009/10: a final Minasoro 4-4 Lotería del Táchira sem a prorrogação ("[0-3 et]"); o placar é 4-7.
  - VEN3-005 (média) 2024: "Catia x Minet FC" nas quartas é Catia x Parcell FC (erro da RSSSF; a chave da es mostra).
  - VEN3-006 (média) 2023 e 2024: pênaltis não lidos ("[Catia on pen]", "[Tumetemo on pen]") e os de 2024 no jogo de ida.
  - VEN3-011 (média): os grupos de 2004/05 (zonas fundidas: "1" e "2") e de 2006/07-2009/10 (sem grupo) se perdem no
    leitor da RSSSF (o VEN2-022 e o PAR2-007).

## Bloco D: gols e artilheiros
- Sem gols com autor no pacote.
- **Achado:** VEN3-015 (baixa) 2006/07: Ricardo Ettari 16 (es) contra 10 + 15 na RSSSF (D-75). O de 2008/09 bate nas
  duas fontes.

## Bloco E: clubes
- **Conferido:** os 242 clubes contra o banco (`revisao/VEN3/clubes_x_banco.py`, saída `clubes_x_banco_saida.txt`): 96 já
  no banco, 146 novos; os casos do item 7 do recado.
- **Ok (VEN3-020):** os dois Hermandad Gallega (Valencia e Caracas) e os dois Orinoco separados; o "San Cristóbal" de
  2004/05 = FA San Cristóbal; Madeira Club Lara x Hermanos Colmenárez separados (jogam um contra o outro em 2017).
- **Achados:**
  - VEN3-008 (média): o UD Lara da Tercera (2012-2018) é uma refundação (a es: "renace"). O original mudou para San
    Cristóbal em 1996 e virou o Nacional Táchira: é outro clube pela D-29 a (2).
  - VEN3-009 (média): o "Atl. Zulia" de Lagunillas (2005) foi juntado ao Atlético Zulia de 1996-1998 (ex-Unicol), que
    acabou em 1998/99. Sem prova de continuidade: separado.
  - VEN3-010 (média): o "Deportivo Valera" de 2005-2007 foi juntado à Unión Deportiva Valera de 1980. Sem prova: separado.
  - VEN3-016 (baixa): o time B "Lara FC (reservas)" (2009/10) e o "Deportivo Lara (reservas)" (2010/11) podem ser o mesmo.
  - VEN3-017 (baixa): o nome "Valencia FC (Venezuela)" ao lado do "Valencia FC" venezuelano.
- Times B escritos sem o "B" (2005/06, 2013/14, 2016-2018): conferidos contra a ven-1 e a ven-2 do banco; certos.
- **Escudos:** fora (o pacote não traz escudos).

## Bloco F: painel e documentação
- Sem telas (fora do banco e do site). A ficha diz que as tabelas dos grupos de 2016-2018 entram na classificação, que
  não existe (VEN3-013).

## Defeitos conhecidos da coleta América do Sul
- `REBAIXADOS` vazio (VEN2-004, ARG3-002): **herdado** (VEN3-003).
- Prorrogação fora do placar e pênaltis entre colchetes não lidos: **herdados** (VEN3-004, VEN3-006).
- Grupos com nome por extenso ou numerados por zona não lidos (`_GRUPO` só aceita uma letra): **herdado** (VEN3-011).
- Ordem das fases (VEN2-018): herdado (VEN3-014). `NIVEL_FASE` com Apertura e Clausura no 0 quando o Clausura decide:
  novo (VEN3-012).
- Classificação somando duas vezes (VEN2-001) e desempates somados (RC5-137): não herdados.
- O defeito novo desta liga: a fonte única errada (a final de 2018 e o "Minet" de 2024 na RSSSF). A coleta tinha as
  páginas es que corrigem os dois e não as cruzou.

## O que não deu para conferir
- Os jogos de 2004/05 a 2008/09 (só a RSSSF) e de 2011/12 a 2018 (só a Wikipédia es) um a um, e as datas de quase todos.
- Por que os campeões de 2018, 2023 e 2024 não estão na ven-2 seguinte.

## Perguntas ao Guilherme
- **VEN3-D1:** 2005/06: somar o "Torneo de Ascenso y Permanencia" de 2006, que deu o título (com clubes da 2ª), como fase
  final da edição? Recomendação: A, somar.
- **VEN3-D2:** 2016-2018: classificação pela D-02 com as tabelas publicadas dos grupos, ou nenhuma? Recomendação: A,
  com a classificação.

Arquivos: achados e decisões no scratchpad da sessão (`RC6/achados_VEN3.csv`, `RC6/decisoes_VEN3.md`); scripts e saídas
em `revisao/VEN3/`; páginas baixadas em `data/cache/revisao/VEN3/`; teste de carga em `RC6/VEN3/carga.log`.
