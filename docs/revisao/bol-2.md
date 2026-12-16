# Revisão: 2ª divisão boliviana (`bol-2`)

Revisor BOL2, 16/12/2026 (1ª revisão). Pacote `data/coleta/bol-2/pacote/` do commit f6d78125 ("Coleta 2ª divisão
boliviana (bol-2): 38 edições, 2.485 jogos"). A liga está no banco local (`db/futebol.db`, competição 143) e o banco é
igual ao pacote; não está no site (`https://clubeanalitico.pages.dev/dados/bol-2.js` devolve a página inicial) nem em
`painel/dados/`, então não há telas (bloco F).

**Resumo.** Campeões e vices das 38 edições batem com duas fontes que a coleta não usou (Wikipédia es "Copa Simón Bolívar
(ascenso)" e en), e os acessos à bol-1 fecham; 1.122 dos 1.145 placares casados com o Soccerway (fonte nova, 2012/13 a
2026) são iguais. O erro sério está na classificação da Nacional B: em 2012/13, 2013/14 e 2014/15 o hexagonal final é somado
duas vezes (28 jogos em vez de 18). Também: desempates somados (RC5-137 herdado), punições ignoradas, a volta da promoção de
2024 que falta, o mando presumido de 2026 errado em 21 de 30 jogos, um homônimo juntado (San José, 2021). 25 achados: 1
alto, 13 médios, 9 baixos e 2 não-é-erro; 3 decisões para o Guilherme.

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 38 edições contra a Wikipédia es "Copa Simón Bolívar (ascenso)" (lista com placar da
  final e marca de quem subiu) e a Wikipédia en (Copa Simón Bolívar e Liga Nacional B): 38 de 38 campeões e 38 de 38 vices
  iguais. Os 3º lugares da Nacional B (2011/12 Jorge Wilstermann, 2012/13 Ciclón, 2013/14 García Agreda, 2014/15 Guabirá,
  2015/16 Universitario de Tarija e Empresa Minera Huanuni) batem com o pacote. Edições: 1989-2010 Copa Simón Bolívar,
  2011/12-2015/16 Nacional B, 2016/17-2026 Copa Simón Bolívar, como nas duas listas; 2026 já entra (D-30).
- **Ok:** 1989-1997 sem jogos, só campeão e vice; 2019 "Palmaflor" (a en diz "Municipal Vinto", o nome até 2019); 2023
  Gualberto Villarroel (= "GV San José"); 2024 Real Oruro (= "Totora Real Oruro"); 2026 San Juan campeão e Mineros Potosí
  vice (a promoção do Mineros, 16 e 20/12, ainda não foi jogada: entra depois, D-01).
- **Achados:** BOL2-020 (baixa; a lista es dá os placares das finais de 1989-1997 e o "renunció al ascenso" de 1989-1992).
- **Fontes:** https://es.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_(ascenso) ;
  https://en.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_(Bolivia) ; https://en.wikipedia.org/wiki/Liga_Nacional_B

## Bloco B — classificação final e acesso
- **Conferido:** as 29 classificações recalculadas dos jogos e das tabelas publicadas do pacote (`revisao/BOL2/checar.py`);
  as tabelas do hexagonal da RSSSF contra os jogos da Wikipédia; pontos publicados contra 3V+E; acesso bol-2 x bol-1
  (`revisao/BOL2/acesso.py`): o campeão de cada ano na bol-1 seguinte, o vencedor da promoção, clube nas duas divisões no
  mesmo ano.
- **Achados:**
  - BOL2-001 (alta): 2012/13, 2013/14 e 2014/15, as 6 linhas do hexagonal de cada ano com J=28 (o certo é 18): a tabela
    "Hexagonal Final" da RSSSF vira a fase "Fase final" (ler_rsssf.py) e os jogos da Wikipédia são "Hexagonal final"
    (wikipedia_jogos.py); com nomes diferentes, a tabela entra como "fase só com tabela" e soma de novo. Números certos no CSV.
  - BOL2-002 (média): RC5-137 herdado. 2011/12 o "Desempate do título" (Petrolero e Destroyers, 19 J em vez de 18); 2024 o
    "Desempate departamental" soma para 6 clubes (ABB 22 J em vez de 20...) e não para os outros 10; a fase fica depois da
    promoção na ordem.
  - BOL2-003 (média): ajuste 0 em todas as linhas; faltam 2012/13 Sport Boys +2 e Flamengo -3 (jogo de mesa, nota da RSSSF),
    2023 Huayna Potosí Palcoco -3 (o "-2" da tabela foi lido como 2) e 6 diferenças de +1/+2 sem nota.
- **Ok:** acesso: o campeão de 1993 a 2025 está na bol-1 seguinte (Enrique Happ 1989, 1991, 1992 e Universidad Cruceña 1990
  renunciaram, como dizem as duas listas); quem ganhou a promoção também (1995, 1999, 2003, 2011/12 Jorge Wilstermann,
  2012/13, 2013/14, 2019-2024 o vice); 2025 o San Juan perdeu a promoção para o ABB (pênaltis). Ordem pela D-02 (fase
  alcançada) nas 29 edições. Sem rebaixados: certo, a etapa nacional não rebaixa (BOL2-025, não é erro; os defeitos
  PAR2-002/003 não se aplicam). "Jogou e não está na classificação" (varredura) é sempre o clube da 1ª divisão na promoção;
  "na classificação sem jogar" são os clubes só da tabela departamental (regra da coleta).
- **Fontes:** https://www.rsssf.org/tablesb/bol2013.html ; https://www.rsssf.org/tablesb/bol2014.html ;
  https://www.rsssf.org/tablesb/bol2015.html ; https://www.rsssf.org/tablesb/bol2024.html ; https://www.rsssf.org/tablesb/bol2023.html

## Bloco C — jogos
- **Amostra por década:**
  - 1990s (1998-1999, 83 jogos): só as 4 partidas das finais contra a lista es (iguais). Nenhuma outra fonte independente.
  - 2000s (547): as 21 partidas das finais de 2000-2010 contra a lista es (iguais; os pênaltis de 2000 divergem, 4-2 x 6-5) e
    os 12 jogos do mata-mata de 2009 contra a Wikipédia en (12 placares iguais). As páginas en de 2008 e 2010 erram
    (descartadas: `fontes_BOL2.md`).
  - 2010s: 769 jogos de 2012/13 a 2019 contra o Soccerway: 752 placares iguais.
  - 2020s: 376 jogos de 2020 a 2026 contra o Soccerway: 359 placares iguais. Nas duas décadas, mais 11 iguais descontado o gol
    que o Soccerway soma ao vencedor dos pênaltis; 23 diferentes (BOL2-004, 005, 012).
  - Datas: 1.057 de 1.067 iguais ou a 1 dia; 78 jogos sem data no pacote que o Soccerway tem.
- **Itens do recado da coleta:** o mata-mata de 2026 está marcado como "mando presumido", mas o mando está invertido em 21 de
  30 (BOL2-008); a promoção de 2026 ainda não foi jogada (certo ficar fora).
- **Achados:** BOL2-004 (média; 2012/13 dois placares: Soccerway e a tabela da RSSSF confirmam a RSSSF, 1-2 e 2-2), BOL2-005
  (média; semifinal de 2020 Real Tomayapo 2-1 Fancesa, não 0-1), BOL2-006 (média; falta a volta da promoção de 2024,
  abandonada, que deu o acesso ao Real Oruro), BOL2-007 (média; falta Deportivo Fortaleza 2-1 Independiente Petrolero de
  18/08/2019, de mesa: explica a divergência da conferência), BOL2-008 (média; 2026), BOL2-009 (média; 14 datas de 2024
  perdidas pelo leitor "{{fecha|d|m|}}" e 30 de 2025 sem data), BOL2-010, BOL2-011, BOL2-012 (baixas; datas, mandos e
  pênaltis), BOL2-021 (baixa; tipo das fases de 1998-2000 e jogos sem grupo em 2006-2010), BOL2-022 (baixa; finais de 2000 e 2009).
- **Varredura** (`revisao/BOL2/varredura_pacote.py`, cópia da da par-2 para o pacote): nenhum clube contra ele mesmo, jogo
  repetido ou data fora do ano; 1 clube com 2 jogos no dia (PSJ La Palmera, 15/11/2013: datas trocadas, BOL2-010); "fase fora
  de ordem" em 2024 (BOL2-002); "Semifinal" como fase em inglês é falso positivo. Gols com autor nunca passam do placar.
- **Fontes:** https://int.soccerway.com/bolivia/copa-simon-bolivar-2026/results/ (e os outros anos; lista completa das
  diferenças em `revisao/BOL2/sw_saida.txt`) ; https://int.soccerway.com/bolivia/nacional-b-2012-2013/results/ ;
  https://www.rsssf.org/tablesb/bol2020.html ; https://es.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_2024_(Bolivia)

## Bloco D — gols e artilheiros
- **Conferido:** os 3 artilheiros do pacote contra a coluna "Goleador" da lista es: 2010 (Derlis Paredes 8) e 2015/16
  (Francescoly Bejarano 12) batem; 2006 diverge (pacote Aldo Peña e Juan Maraude 8, pela contagem; lista: Maraude 15).
- **Achado:** BOL2-019 (média): pela D-75, 2006 sem artilheiro até a 2ª fonte; a lista es tem goleador de mais 17 edições
  (1996, 2003, 2009, 2011/12 a 2014/15, 2016/17 a 2024), que entram com uma 2ª fonte.

## Bloco E — clubes
- **Conferido:** os 220 clubes contra o banco (nenhum homônimo de outro país juntado; os 4 renomeados pela coleta estão certos);
  o departamento de cada clube contra o grupo departamental da RSSSF em que ele joga (`revisao/BOL2/departamentos.py`: fora
  os casos abaixo, todos certos, inclusive os nomes genéricos do CONTEXTO: Universitario, Municipal, Libertad, Primero de
  Mayo, Stormers); os casos do recado da coleta.
- **Achados:** BOL2-013 (média; 2021 "San José (Oruro)" é o amador "San José es Oruro" de Caracollo, não o Club San José da
  1ª divisão), BOL2-014 (média; ABB é de La Paz, Atlético Pompeya de Trinidad e Gualberto Villarroel de Oruro: dados da bol-1,
  que já está no site), BOL2-015 (média; o 31 de Octubre de 2010 é o de Huanuni/Oruro, não o de La Paz: D-1), BOL2-016 (média;
  Universidad Cruceña = Universidad Santa Cruz da bol-1? D-2), BOL2-017 (baixa; "Francesa" da bol-1 = Fancesa? D-3), BOL2-018
  (baixa; o vice de 1992 sem cidade, La Paz pela lista es; 48 clubes só com o departamento).
- **Ok:** Unión Central (1998) e Unión Tarija (2025-2026) separados: refundação em 2008 (BOL2-024, não é erro); Stormers
  (Sucre) x Stormers San Lorenzo (Potosí); Municipal Real Mamoré = Real Mamoré; Independiente Recreo = Independiente de Camargo
  (o Soccerway também chama de "Independiente Recreo" o mesmo clube).
- **Escudos:** não revisados (o pacote não traz escudos; ficam com o agente 1 na carga).

## Bloco F — painel e documentação
- Sem telas: a liga não está no site nem em `painel/dados/`. Banco = pacote (`revisao/BOL2/pacote_x_banco.py`: 38 edições,
  campeões, 2.485 jogos e a classificação iguais; o banco acrescenta o 1º e o 2º de 1989-1997).
- **Achado:** BOL2-023 (baixa; a ficha diz "No banco: ainda não; último commit: nenhum"; docstrings com "per-2").

## Defeitos conhecidos da coleta América do Sul
- RC5-137 (desempates na tabela): herdado (BOL2-002, 2011/12 e 2024).
- PAR2-002/003 (rebaixados e "Relegation Playoff"): não se aplicam (BOL2-025).
- PAR2-007 (acerta_grupos): parecido, em pequeno: jogos entre as metades do grupo sem grupo em 2006-2010 e as tabelas A1/A2
  de 2008 como "A" (BOL2-021).
- RC5-033 (datas com intervalo): não herdou ("[Oct 10 and 17]", "[Dec 15 or 16]" tratados). Mas o leitor de datas da
  Wikipédia perde "{{fecha|d|m|}}" sem o ano (BOL2-009); o arquivo é cópia do da ven-2: vale conferir lá.
- Novo, e pode se repetir na ven-2 (o mesmo bloco "fases que só têm a tabela publicada"): tabela da RSSSF e jogos da
  Wikipédia da mesma fase com nomes diferentes somam duas vezes (BOL2-001).

## O que não deu para conferir
- 1998-2008 fora das finais: só a RSSSF tem os jogos (as páginas en de 2008 são ruins; não há Soccerway antes de 2012/13).
- Artilheiros sem 2ª fonte; cidade dos 48 clubes só com o departamento.

## Perguntas ao Guilherme
- **BOL2-D1:** o "31 de Octubre" de 2010 (Huanuni, Oruro): A) o "31 de Octubre de Oruro" da bol-1 (1975), separado do
  Empresa Minera Huanuni (refundado em 2012) (recomendado); B) um clube só de 1975 ao Empresa Minera Huanuni.
- **BOL2-D2:** juntar Universidad Cruceña e "Universidad Santa Cruz" (bol-1, 1969-1972)? Recomendado: juntar.
- **BOL2-D3:** juntar o "Francesa" da bol-1 (1975) à Fancesa? Recomendado: juntar (erro de grafia da RSSSF).

Arquivos: achados, decisões, fontes e plano no scratchpad da sessão (`RC6/achados_BOL2.csv`, `RC6/decisoes_BOL2.md`,
`RC6/fontes_BOL2.md`, `RC6/plano_BOL2.md`); scripts em `revisao/BOL2/`; páginas baixadas em `data/cache/revisao/BOL2/`.
