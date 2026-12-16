# Revisão: Campeonato Guineense (`gui-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo GUI1. Achados com prefixo `GUI1` (22: 2 altos, 7 médios, 10 baixos,
3 `nao-e-erro`). Coleta África, commit 529901ab (16/12, "Coleta Guiné (gui-1): 55 edições, 3.271 jogos"). O pacote de
hoje é o do commit: nada mudou depois.

**Resumo.** Os 54 campeões são os da lista da RSSSF. 50 batem com a Wikipédia fr e com a en. Os 4 que divergem (1965,
1970, 1982 e 2004) são os que a coleta anotou. Os vices de 2008/09 a 2025/26 batem com as tabelas da fr (17 de 17), e
1.315 de 1.321 placares de 2013/14 a 2025/26 são iguais aos do Soccerway (fonte nova). Os erros sérios estão nos anos
de classificação incompleta. Faltam 7 rebaixados: 2004/05, 2008 e o perdedor da repescagem de 2015/16 (GUI1-001, o
LBY1-001). Em 2007, os dois rebaixados aparecem em 3º e 4º (GUI1-002). A `gui-1` está no banco local (`db/futebol.db`
de 16/12, 13:34; banco = pacote) e **não está no site**: `/dados/gui-1.js` devolve a página inicial. Nada está no ar.

## Pacote, banco e site
- 55 edições, 3.271 jogos (3.184 com placar), 6.544 gols, 23 gols com autor (5 deles são o "tba" do GUI1-007), 0
  cartões, 40 clubes, 5 artilheiros, 315 linhas de classificação e 297 de tabelas publicadas. Os números conferem com os
  CSVs e com o recado.
- Banco local = pacote em edições, pódio, classificação e jogos: 0 diferenças (`revisao/GUI1/pacote_x_banco.py`).
  `painel/dados/gui-1.js` não existe no local e a liga não está no site.
- Varredura adaptada ao pacote (`revisao/GUI1/varredura_pacote.py`, cópia da CGO1; saída `varredura.txt`):
  - nenhum clube contra ele mesmo, nenhuma data fora dos anos da edição, nenhuma posição repetida, nenhum V+E+D ≠ J;
  - "clube 2 jogos no mesmo dia" em 1999/00 (até 5 jogos em 28/11/1999) e 2002 (o Satellite com 17 em 21/04): são as
    datas herdadas do GUI1-006;
  - em 2022/23, o Wakriya AC em 27/04: GUI1-009;
  - em 2006 (02/04), 2008/09, 2009/10, 2010/11 e 2016/17: datas da própria página;
  - "jogo repetido" em 2002: GUI1-006;
  - "mando repetido": em 2012/13 a 2014/15 e em 2008 vem da página; nas outras edições são os abandonados com o resto
    jogado depois.
- País novo GUI (Guiné, CAF): está no banco (pais_id 99), mas **sem bandeira** (GUI1-018). Nenhum dos 40 nomes colide
  com clube de outro país do banco ou de outro pacote (D-35; `revisao/GUI1/clubes_colisao.py`).
- O "Satellite FC de Conakry" fica separado do "Satellite FC" da civ-1 (país 11). Está certo.

## Pedidos da coleta (seção 7 do recado)
- **2006:** a classificação abre com a tabela da fase final (6 clubes) e depois vêm os 14 eliminados da 1ª fase. Os
  números conferem com as tabelas da página (guinea06 l.18-43 e l.429-434), e os 4 rebaixados estão certos. Problema: os
  eliminados ficam intercalados pela posição no grupo, não pelos pontos (GUI1-010, o CIV1-019). Os jogos sem placar
  ("bt"/"lt") ficam gravados como W.O. (GUI1-011, o CIV1-014).
- **2008/09:** a classificação só com os pontos está certa (é a "Reported Final Table"; a fr dá a mesma, 14 de 14).
  Espoir de Labé por 1 gol: não há 3ª fonte (o Soccerway começa em 2013/14 e a fr copia a RSSSF). É limite da fonte.
- **2009/10:** AS Baté Nafadji por 1 gol, limite da fonte pelo mesmo motivo. A tabela da fr é igual à do pacote.
- **2017/18 (Hafia FC x Fello Star):** o jogo da diferença é o de 03/12/2017. A tabela da RSSSF, a da en e a da fr contam
  o 3-2 do campo, e o pacote gravou o "possibly later awarded 2-0". O returno 0-2 bate com o Soccerway. Ver GUI1-008.
- **Mando repetido de 2012/13 a 2014/15:** vem da página. O Soccerway confirma o de 2013/14 (Ashanti GB x Horoya AC,
  31/01 e 08/06/2014, os dois em casa do Ashanti) e o 2º jogo do Gangan FC x Santoba FC de 2014/15. Para 2012/13 não há
  outra fonte.
- **2004/05 e 2008:** os rebaixados ficam fora da classificação e sem a marca. É o LBY1-001 (GUI1-001). Para 2004/05 há
  a ordem completa da 1ª fase (tabela da rodada 16), que serve para a D-74 A.
- **Identidade:** Conakry II = Hafia FC, Conakry I = AS Kaloum Star, Conakry 2e arrondissement à parte (a RSSSF o conta
  à parte), CO Coyah = Académie SOAR, Baraka SSG ≠ AS Baraka Djoma (fusão "born 2008": clube novo pela D-29 a (4)) e
  Atlético Coléah ≠ Eléphant Coléah (jogam juntos em 2017/18): todos certos (GUI1-021). Falta a cidade nova do Académie
  SOAR (GUI1-016). Resta a dúvida da "refundação" de 1983 do Hafia e do Horoya (GUI1-017, GUI1-D3).
- **2008, AS Kaloum Star excluído:** certo. Os jogos estão anulados (guinea08 l.41, 52, 71 e 217) e os 4 marcados
  "(?!)" também.
- **Os 6 consertos de texto (CONSERTA_TEXTO):** os 6 conferem com o texto cru das páginas: 2006 "abd ... [3-0 awarded]",
  2006 Kamsar x Soumba pela tabela, 2008 a nota partida, 2008/09 "result stood" e 2010/11 "[or 0-1?]" (GUI1-022).
- **"Decisão do Guilherme, 16/12"** (escopo, Wikipédia, 2004): não há registro em `decisoes-guilherme.md` nem em
  `pedidos-africa.md`, só no COMECE-AQUI da coleta.
  - A lista da RSSSF contra a Wikipédia é a D-44 A: `nao-e-erro` (GUI1-019).
  - 2004 e 2019/20 são títulos dados pela federação, e a fr diz que a LGFP anunciou "aucun titre" em 2019/20: pergunta
    GUI1-D1 (GUI1-020).

## A. Edições e títulos
- 55 edições: os 54 títulos e o 1997 cancelado da lista da RSSSF ("since independence"). Os rótulos 1987/88, 2004/05 e
  2012/13 estão certos pelas páginas.
- **Campeões:** os 54 contra a fr e a en (fr = en):
  - 50 iguais;
  - 1965, 1970 e 1982 divergem e têm nota;
  - 2004 está "not held"/"annulé" nas Wikipédias;
  - as Wikipédias dão ainda 1969 e 1973-1977, anos sem edição na RSSSF.

  A contagem bate com a da RSSSF: Horoya 22, Hafia 11 (com o Conakry II), Kaloum 11, Fello Star 5, Satellite 2, ASFAG,
  Milo e Conakry 2e arrondissement 1. O transfermarkt só tem os títulos por clube, com os rótulos deslocados, e não
  serve.
- **Vices:** 2008/09 a 2025/26 batem com as tabelas da fr (17 de 17) e 1992 também. 1968/69 (final), 2004/05, 2006, 2007
  e 2008 vêm só da RSSSF (as tabelas da página). **GUI1-003** (média): faltam os vices de 2001 (Satellite FC, que perdeu
  a final, "runners-up in 2001") e de 2002 (AS Kaloum Star, perdedor da final). As finais de 1980, 1982, 1983 (e 1965)
  da lista também têm o perdedor; ver GUI1-D2.
- **GUI1-014** (baixa): num_clubes = 1 nas edições só com o campeão e menos clubes do que a página dá em 2004/05, 2007 e
  2008 (é o ZAM1-023). Também 3 pontos por vitória de 1993 a 1997, sem fonte.
- **GUI1-019** (`nao-e-erro`, D-44) e **GUI1-020** (pergunta GUI1-D1): o escopo e os títulos da federação.

## B. Classificação
- **Amostra independente:** as tabelas "Foot classement" da Wikipédia fr, 249 linhas em 19 temporadas (1992, 2008/09 a
  2025/26): 226 iguais em posição, clube e números (`revisao/GUI1/comparar_frwiki.txt`). As 23 diferentes:
  - 10 são incoerentes na própria fr (V+E+D ≠ J ou pontos que não fecham: 2010/11 Hafia, 2017/18 Atlético Coléah,
    2020/21 seis linhas, 2021/22 Satellite, 2024/25 Académie SOAR);
  - 12 diferem de 1 a 3 gols (2011/12, 2015/16 quatro, 2017/18 duas, que batem com o "also reported 1-2" de CI Kamsar x
    Atlético Coléah, 2018/19 Horoya "24" no lugar de 49, 2020/21, 2021/22);
  - 1 difere em pontos: 2021/22 Flamme Olympique (fr 24 pts, 6-6-14; RSSSF 21, 5-6-15). Os jogos da RSSSF fecham com 21
    e não há 3ª fonte.

  Nas temporadas em que há artigo, a Wikipédia en é a 3ª fonte que a coleta usou.
- **GUI1-001** (alta), 7 rebaixados sem a marca:
  - 2004/05: ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée ("Relegated: ...", fora da classificação de 6);
  - 2008: CO Kakandé e AS Kaloum Star;
  - 2015/16: Flamme Olympique, que perdeu a repescagem ("NB: Flamme Olympique relegated"); o jogo da repescagem também
    não está nos jogos.

  É o LBY1-001 (`revisao/GUI1/rebaixados.txt`). As outras 43 marcas de 2006 a 2025/26 estão certas: conferem com a
  edição seguinte e com o "Relegated" da página, e os rebaixados não jogam a edição seguinte. 2019/20 fica sem
  rebaixados ("no clubs relegated or promoted"), o que está certo. LBY1-002 ("reprieved" marcado): não herdado.
- **GUI1-002** (alta) 2007: Soumba FC e Sifo FC, 15º e 16º da "Final Table", gravados em 3º e 4º. O código renumera a
  classificação parcial, como no ZAM1-006.
- **GUI1-010** (baixa) 2006: os eliminados ficam intercalados pela posição no grupo (CIV1-019).
- Temporadas com fases:
  - 2004/05 e 2006: a fase final abre a tabela (D-74 A), certo, fora o GUI1-001 e o GUI1-010;
  - 1998 a 2003: só o campeão (SO_CAMPEAO). É aceitável, porque as tabelas da página são de meio de temporada ou só
    com pontos.
- LBY1-004 (clube da 2ª divisão na tabela): não herdado; em 2015/16 a repescagem ficou fora. CGO1-002 (linha sem
  ponto), ZAM1-002/003 (linha com V+E+D ≠ J descartada) e CGO1-005 (nome com número): não herdados, todas as tabelas
  completas têm 10, 12 ou 14 linhas.
- Punições: nenhuma na liga (a seção 6 da ficha não tem). 1992: Makona e Dinguiraye desistiram e estão fora da tabela,
  como a página.

## C. Jogos
- **Soccerway** (fonte nova, https://www.soccerway.com/guinea/ligue-1-2013-2014/results/ , o fim de cada temporada de
  2013/14 a 2025/26; `revisao/GUI1/sw_x_pacote.txt`):
  - 1.321 jogos casados, 1.315 placares iguais e 1.236 datas iguais;
  - 2 jogos são abandonados (o Soccerway dá o placar do abandono) e 4 placares diferem sem 3ª fonte;
  - 35 mandos estão invertidos, 26 deles em 2018/19 (a tabela da RSSSF fecha com os da página);
  - 85 datas diferem de 1 a 4 dias;
  - tudo isso entra no GUI1-013 (baixa).

  Por década: 2010s 706 jogos, 2020s 615.
- **Antes de 2013/14 não há fonte independente dos jogos:** a fr não tem jogos, o transfermarkt não tem a liga e o
  Soccerway não tem as temporadas. O que se conferiu foi a coerência dos jogos com as tabelas da página: a conferência
  da coleta, refeita por amostra. 1960s: 1 jogo (final de 1968/69); 1990s: 3 (1998) e 25 (1999/00); 2000s: 707 jogos
  (2001 a 2009/10), todos só da RSSSF. É limite da fonte.
- **GUI1-004** (média) 2004/05: faltam 2 jogos da fase final ("1t" = "lt", rodada 9).
- **GUI1-005** (média) grupo errado: os 12 jogos do Satellite FC de 2002 (grupo A gravado como B) e 4 jogos da rodada 5
  de 2004/05 (B gravado como A).
- **GUI1-006** (média) cerca de 42 datas herdadas (1999/00 18, 2002 17, 2008 5, 2010/11 2): LBY1-017/RC5-083
  (`revisao/GUI1/datas_marcas.txt`).
- **GUI1-008** (média) 2017/18: Hafia FC 3-2 Fello Star gravado como 2-0 "awd" (a decisão é só "possibly").
- **GUI1-009** (média) 2022/23: a rodada 22 está em abril e é de maio (erro da página; o Soccerway e a sequência das
  rodadas mostram isso).
- **GUI1-011** (baixa) 45 "bt"/"lt" gravados como W.O. (CIV1-014).
- **GUI1-012** (baixa) rodada herdada (2002, 2003, 2008; CGO1-023) e a fase "Fase única" com grupos em 1999/00.
- Defeitos comuns de hoje:
  - CIV1-012 (data na nota): não herdado;
  - RC5-121 (ano errado): não, nenhuma data fora dos anos;
  - RC5-122 (nota em duas colunas): não achado, os poucos autores estão em linha própria;
  - LBY1-017/RC5-083: sim (GUI1-006).

## D. Gols e artilheiros
- 23 gols com autor em 14 jogos: a final de 2002, os 8 jogos de 2009/10 e os 5 "tba". Os da final de 2002 e os de
  2009/10 conferem com o texto da página (guinea02 l.71-72, guinea2010 l.47-87).
- **GUI1-007** (média): 5 gols com o jogador "tba" e 11 textos de gols que são a marca de data da linha seguinte
  ("[tba]", "[Apr ??]"). Os "tba" contariam como artilheiro do clube.
- **Artilheiros:** os 5 do pacote (2007, 2010/11, 2013/14, 2015/16, 2017/18) estão nas duas fontes (RSSSF e en) e
  conferem: é a D-75, e o ZAM1-012 não foi herdado. **GUI1-015** (baixa): há mais 3 com duas fontes que se conferem, en e
  infobox da fr (2014/15 Kilé Bangoura 13, 2016/17 Momo Yansané 14, 2020/21 Elhadj Bah 21). 2018/19 diverge.

## E. Clubes
- 40 cadastros conferidos pelos `nomes_fonte`, pelas listas de participantes da RSSSF (2007, 2008, 2008/09, 2017/18,
  com cidade), pelos artigos da en e da fr e pelo Soccerway: certos (GUI1-021).
- **GUI1-016** (baixa) Académie SOAR: falta a cidade nova (Ratoma, Conakry) desde 2019, pela D-29 a (1).
- **GUI1-017** (baixa, GUI1-D3) Hafia FC e Horoya AC "dissolved in 1980 and refounded in 1983".
- Sem cidade: Guinée Foot Elite e Loubha FC (a fr dá "Loubha FC de Télimélé"; sugestão para o `clubes_gui.py`, sem
  achado). Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- Não há telas: a `gui-1` não está no site e não há `painel/dados/gui-1.js` local. **GUI1-018** (baixa, agente 1): falta
  a bandeira `painel/bandeiras/gn.png`. Pela regra de 16/12, a liga só entra na LIBERADAS depois de consertados os 2
  altos.

## ERRADO NO AR
- Nenhum (a `gui-1` não está no site). Os 2 altos estão no pacote e no banco local.

## Perguntas ao Guilherme
1. **GUI1-D1** Confirmar o escopo (55 edições, lista da RSSSF, com aviso onde as Wikipédias divergem), 2004 com o Fello
   Star e 2019/20 com o Horoya, pela federação. Recomendação: A, confirmar.
2. **GUI1-D2** Vices das finais da lista (1980 Gbessia FC, 1982 Kakimbo FC, 1983 Horoya AC; 1965 "Kindia"). Recomendação:
   A, gravar os de 1980 a 1983 e deixar 1965 sem vice, com nota.
3. **GUI1-D3** Hafia FC e Horoya AC, "dissolvidos em 1980 e refundados em 1983": um clube só cada? Recomendação: A, sim,
   com a nota (exceção à D-29 a (2)).

Detalhes, opções e provas: entregas do grupo GUI1 no scratchpad da sessão (`RC6/achados_GUI1.csv`,
`RC6/decisoes_GUI1.md`, `RC6/fontes_GUI1.md`, `RC6/plano_GUI1.md`) e `revisao/GUI1/`.

## Para a coleta África
Pode seguir (`mtn-1`), mas a `gui-1` herdou os defeitos de código comum que já estão nos recados:
- os rebaixados fora da linha da tabela (LBY1-001 = GUI1-001);
- a posição renumerada das parciais (ZAM1-006 = GUI1-002);
- a data herdada (LBY1-017 = GUI1-006);
- a ordem dos eliminados (CIV1-019 = GUI1-010);
- o W.O. das vitórias sem placar (CIV1-014 = GUI1-011);
- a rodada herdada (CGO1-023 = GUI1-012).

Novo, e vale para as próximas ligas: o "[tba]" (cabeçalho de data sem dia) lido como autor de gol (GUI1-007).

Antes de publicar a `gui-1`: os 2 altos.

## Fontes
- RSSSF (páginas já baixadas pela coleta, para ler as notas): https://www.rsssf.org/tablesg/guineachamp.html ,
  https://www.rsssf.org/tablesg/guinea00.html , guinea01, guinea02, guinea03, guinea05, guinea06, guinea07, guinea08,
  guinea09, guinea2010, guinea2011, guinea2016, guinea2018, guinea2019, guinea2022, guinea2023, guinea2026
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_de_Guin%C3%A9e_de_football e as temporadas
  "Championnat de Guinée de football <ano>" (1992, 2008-2009 a 2025-2026; ex.:
  https://fr.wikipedia.org/wiki/Championnat_de_Guin%C3%A9e_de_football_2013-2014 ); clubes: Académie SOAR, Horoya
  Athletic Club, Atlético de Coléah, Éléphant de Coléah
- Wikipédia en: https://en.wikipedia.org/wiki/Guin%C3%A9e_Championnat_National ("Champions", "Top goalscorers");
  https://en.wikipedia.org/wiki/Acad%C3%A9mie_SOAR ; https://en.wikipedia.org/wiki/Hafia_FC
- Soccerway: https://www.soccerway.com/guinea/ligue-1-2013-2014/results/ (2013-2014 a 2025-2026; arquivo em
  https://www.soccerway.com/guinea/ligue-1/archive/ )
- Testados sem uso: transfermarkt (https://www.transfermarkt.com/horoya-ac/erfolge/verein/8474 , só títulos por clube;
  a liga não tem página). Não testados: guineefoot.info, footballdatabase.eu.
