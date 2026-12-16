# Revisão: Campeonato Senegalês (`sen-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo SEN1. Achados com prefixo `SEN1` (27: 2 altos, 10 médios, 13 baixos,
2 `nao-e-erro`). Coleta África, commit ecd6e9c8 (16/12, "Coleta Senegal (sen-1): 64 edições, 6.232 jogos"). O pacote de
hoje é o do commit: nada mudou depois.

**Resumo.** Os 62 campeões batem com o palmarès da Wikipédia fr e 59 com o transfermarkt (fonte nova). Os vices das
tabelas completas batem com as tabelas da fr (29 de 29). 1.669 de 1.677 placares de 2010/11 a 2025/26 são iguais aos do
Soccerway (fonte nova). Os erros sérios estão nos anos 1990: faltam 8 rebaixados em 1993/94 e 1996 (SEN1-001, o
LBY1-001). A classificação de 1993/94 é inventada a partir de 11 jogos (SEN1-002). Há também o escopo e 3 identidades de clube
para decidir (SEN1-D1 a D4; a D3, ASC Niayes = AS Pikine, tem prova nova). A `sen-1` está no banco local (`db/futebol.db` de
16/12, 15:35; banco = pacote) e **não está no site**: `/dados/sen-1.js` devolve a página inicial. Nada está no ar.

## Pacote, banco e site
- 64 edições, 6.232 jogos (5.971 com placar), 10.040 gols, 326 com autor, 0 cartões, 62 clubes, 5 artilheiros (4
  temporadas), 634 linhas de classificação (63 edições) e 557 de tabelas publicadas: conferem com os CSVs, a ficha e o
  recado.
- Banco local = pacote em edições, pódio, classificação e jogos: 0 diferenças (`revisao/SEN1/pacote_x_banco.py`; a
  competição é a 166, o país SEN é o 108). `painel/dados/sen-1.js` não existe no local e a liga não está no site.
- Varredura adaptada ao pacote (`revisao/SEN1/varredura_pacote.py`, cópia da BOT1; saída `varredura.txt`):
  - nenhum clube contra ele mesmo, nenhuma data fora dos anos, nenhuma posição repetida, nenhum V+E+D ≠ J, nenhum autor
    suspeito, nenhum gol a mais que o placar;
  - "clube 2 jogos no mesmo dia": 1993/94 (a final com a data da rodada 1, SEN1-007), 1999 (Ndiambour duas vezes na
    rodada 24, SEN1-006) e 2009 (Jeanne d'Arc, SEN1-008);
  - "pontos fora de ordem": os eliminados de grupo intercalados (SEN1-010). O 2008 4º HLM x 5º Mbour está certo: o HLM
    jogou o 3º lugar;
  - "mesmo mando repetido": quase todos são jogo suspenso ou adiado com o novo jogo (1991/92, 2003/04, 2005, 2006, 2008,
    2013, 2023/24) ou estão assim na página (1998, 1999, 2000/01, 2009, 2010/11, 2017/18). O de 2013 (Niary Tally x
    Jaraaf) o ogol e o Soccerway desmentem (SEN1-009);
  - edições "na classificação sem jogar": as 27 sem jogos, como a ficha.
- País novo SEN (Senegal, CAF): está no banco (pais_id 108), mas **sem bandeira** (SEN1-020). Nenhum dos 62 nomes colide
  com clube de outro país do banco ou de outro pacote (D-35; `revisao/SEN1/clubes_colisao.py`). "AS Douanes de Dakar" e
  "ASC Police de Dakar" levam a cidade, e os da Mauritânia ficam na `mtn-1`: certo.

## Pedidos da coleta (seção 7 do recado)
- **2006/07:** os 9 jogos "both 0-2 awarded" estão sem placar, com "awd" e a nota. A tabela da página conta os gols,
  como a coleta explicou. Os 8 clubes excluídos ficam na classificação dos grupos. Os 4 "relegated to D2 by the
  disciplinary committee" (Diaraf, Port, DUC, Yakaar) jogam a 2008 e ficam sem a marca: certo (a fr: "aucun" rebaixado,
  "passage de 18 à 20 clubs"). Falta a nota na edição (SEN1-018). A ordem do 7º ao 18º é o SEN1-010.
- **2011/12:** os 12 jogos da fase final do ogol (rodadas 1 a 6, depois de 20/05/2012) conferem com a tabela da fase
  final da RSSSF (sene2012 l.61). O Soccerway tem os mesmos placares (108 de 108 da temporada).
- **1988/89 a 1998:** as classificações "só com os pontos" (1988/89, 1992/93, 1997, 1998) e as tabelas de 1991/92, 1995 e
  1996 conferem com a página e com a fr. Há quatro problemas:
  - 1993/94 não tem tabela e virou uma classificação calculada com 11 jogos (SEN1-002);
  - os rebaixados de 1993/94 e 1996 estão sem a marca (SEN1-001);
  - 1991/92 está com 3 pontos por vitória, mas eram 2 (SEN1-003);
  - em 1999, um jogo do Niayes ficou com o Ndiambour (SEN1-006).
- **2010/11:** os 240 jogos do ogol contra a tabela da RSSSF divergem em 1 gol em 9 clubes, como a coleta anotou. O
  Soccerway dá os mesmos placares do ogol (106 de 106), e a classificação do pacote é igual à da fr (16 de 16). É limite da
  fonte: a RSSSF tem erros de digitação nessa tabela.
- **SEIB e Sonacos; US Ouakam e ESO:**
  - US Ouakam = ESO está certo (SEN1-026);
  - SEIB x Sonacos é pergunta (SEN1-D2): a RSSSF e a fr contam os títulos do SEIB para o Sonacos, mas os dois jogaram
    1988/89.
- **"Decisão do Guilherme, 16/12"** (escopo, 1965 e 2019/20 sem campeão, 1966): não há registro em `decisoes-guilherme.md`.
  - 1966 com a Saint-Louisienne é a D-44 A: `nao-e-erro` (SEN1-025). A fr também dá a Saint-Louisienne; só a en dá o
    Olympique.
  - O escopo é a pergunta SEN1-D1 (SEN1-021), que inclui o título de 1962 do US Rail que a fr e o transfermarkt dão.

## A. Edições e títulos
- 64 edições: os 62 títulos da lista da RSSSF ("since independence"), mais 1965 ("not awarded") e 2019/20 (abandonado),
  sem campeão e sem vice (D-31 A).
- **Campeões:** os 62 batem com o palmarès da fr. A fr dá os títulos do SEIB ao Sonacos (SEN1-D2) e conta ainda 1962 para o
  US Rail. O transfermarkt (fonte nova) bate em 59; não tem 1964, 1966 e 1967. O Soccerway bate de 2010/11 a 2025/26, fora
  2014/15: o "winner" dele é o Niary Tally, empatado com o Douanes em 43 pontos, e a RSSSF dá o título ao Douanes pelo
  confronto direto ("[2 1 0 1 6-4 3]"). Os 35 campeões do "Tableau d'honneur" dos artigos de temporada da fr (e o "non décerné" de 2019/20) também
  conferem.
- **Vices:**
  - os 29 das tabelas completas batem com as tabelas da fr;
  - os das finais (1993/94, 1995, 1996, 2008, 2009, 2010) e da fase final (2006, 2006/07, 2011/12) conferem com os jogos;
  - 1971, 1979 e 1990 vêm só da lista da RSSSF (sem 2ª fonte).
- **SEN1-015** (baixa): falta o nome da época do campeão de 1968 ("Foyer France") e de 1979 ("ASF Police").
- **SEN1-016** (baixa): a edição "1990", entre duas temporadas de duas metades, deve ser a 1989/90.
- **SEN1-018** (baixa): faltam as notas de 2002/03, 2006, 2006/07, 2009, 2014/15, 2016/17 e 2017/18.
- **SEN1-021** (pergunta SEN1-D1) e **SEN1-025** (`nao-e-erro`).

## B. Classificação
- **Amostra independente:** as tabelas "Foot classement" de 38 artigos de temporada da fr (600 linhas;
  `revisao/SEN1/comparar_frwiki.txt`).
  - 335 são iguais em posição, clube e números.
  - Quase todas as diferentes são das temporadas com grupos, em que a fr dá a tabela de cada grupo e o pacote a final
    combinada (1995, 1996, 2006, 2006/07, 2008 a 2011/12), ou das tabelas só com os pontos.
  - Nas tabelas completas diferem 53 linhas:
    - 14 de 2001/02 (a fr dá 26 jogos a todos; a RSSSF, 25, e o pacote segue a RSSSF);
    - 8 de 2019/20 (SEN1-004);
    - trocas de posição entre empatados (2014/15, 2015/16, 2024/25: a fr não segue o desempate da página);
    - erros da própria fr, com pontos que não fecham com V/E/D (2013/14 e 2021 Jaraaf, 2022/23 Guédiawaye, 2024/25 Casa);
    - diferenças de 1 a 3 gols ou de V/E/D sem 3ª fonte (2000/01, 2013, 2014/15, 2016/17, 2017/18);
    - 2025/26: a fr não aplica o 2-0 do tribunal no Pikine x HLM nem o -2 do Stade de Mbour.
- **SEN1-001** (alta), 8 rebaixados sem a marca:
  - 1993/94: US Ouakam e ASC Mbosse (grupo A), Dial Diop SC e Casa Sports (grupo B);
  - 1996: ASC Niayes e ASFA (grupo A), ETICS de Mboro e US Gorée (grupo B).

  A página dá a lista "Relegated:" por grupo, embaixo da tabela. É o LBY1-001. A fr confirma os de 1996 e bate com o
  pacote em outras 29 temporadas (`revisao/SEN1/fr_relegues.txt`). **SEN1-017** (baixa): a fr dá ainda CSS e Sonacos em
  1988/89, sem 2ª fonte. LBY1-002 (reintegrado marcado): não herdado. Em 2016/17 a La Linguère "reprieved" e o US Ouakam
  readmitido estão sem a marca, e em 2006/07 os 4 rebaixados pela comissão, que voltaram, também: certo.
- **SEN1-002** (alta): 1993/94 tem 20 linhas "calculadas" com a 1ª rodada e a final. As posições do 3º ao 20º saem de 1
  jogo: AS Douanes 3º, rebaixados em 8º e 10º.
- **SEN1-003** (média): 1991/92 tem 3 pontos por vitória e 16 "ajustes" falsos de -3 a -15. A tabela conta 2 pontos, e a
  fr diz "Victoire : 2 points".
- **SEN1-004** (média): em 2019/20, a página publica a tabela do abandono ("Halfway Table (and at abandonment)"), mas o
  pacote calcula a sua e troca 3 pares de posição (2º/3º, 10º/11º, 12º/13º).
- **SEN1-010** (baixa): os eliminados de grupo ficam intercalados em 1995, 2006, 2006/07, 2008, 2009 e 2010 (é o CIV1-019).
- **Defeitos de código comum:** LBY1-004 (2ª divisão na tabela), CGO1-002 (linha sem ponto), ZAM1-002/003 (V+E+D ≠ J
  descartada), ZAM1-006/GUI1-002 (parcial renumerada) e CGO1-005 (nome com número) não foram herdados. As tabelas de 1981,
  1984 e as "só com os pontos" têm todas as linhas da página, e o erro de 1996 (ETICS) a coleta consertou com motivo.
- **Punições:** 1981 Jeanne d'Arc e Mbosse +1 ("records inconsistent", a página), 2005 Jeanne d'Arc -2 (jogador
  irregular, "0 pts to JA") e 2025/26 Stade de Mbour -2 conferem com as páginas. Os de 1991/92 são o SEN1-003.

## C. Jogos
- **Soccerway** (fonte nova, https://www.soccerway.com/senegal/ligue-1-2013-2014/results/, o fim de cada temporada de
  2010/11 a 2025/26; `revisao/SEN1/sw_x_pacote.txt`):
  - 1.677 jogos casados, 1.669 placares iguais e 1.654 datas iguais;
  - dos 8 placares diferentes, 3 são decisões de tribunal e 5 diferem sem que o ogol concorde com o Soccerway;
  - 2 mandos estão invertidos: o de 2013 é o SEN1-009, e no de 2013/14 o ogol fica com a RSSSF;
  - as 23 datas diferem de 1 a 3 dias.

  Por década: 2010s 1.045 jogos, 2020s 632.
- **Antes de 2010/11 não há fonte independente dos jogos:**
  - a fr tem os artigos, mas a seção "Matchs" está vazia;
  - o transfermarkt só tem os jogos da temporada atual;
  - o Soccerway começa em 2010/11.

  O que se conferiu foi a coerência dos jogos com as tabelas da página, por amostra. Assim saíram o SEN1-006 (1999) e as
  decisões revogadas do SEN1-005. 1980s: 54 jogos; 1990s: 982; 2000s: 2.024, todos só da RSSSF. É limite da fonte.
- **SEN1-005** (média): duas decisões de tribunal que caíram ficaram como placar.
  - 2023/24 Jaraaf x Mbour: "award revoked", vale o 2-2 do campo.
  - 2025/26 Guédiawaye x Sonacos: "original result stood", vale o 1-2.
  - Com isso as tabelas dos 4 clubes fecham.
- **SEN1-006** (média) 1999, rodada 24: "Ndiambour 0-2 Gorée" é Niayes 0-2 Gorée. As tabelas da RSSSF e da fr fecham com
  a troca.
- **SEN1-007** (média): três problemas de data e de nota (BOT1-006/LBY1-017).
  - A final de 1993/94 ficou com a data da rodada 1.
  - Em 2008, o GFC x CNEPS ficou com 31/07; a página diz "between Aug 12 and 22".
  - O texto desse cabeçalho foi para o gols_texto do jogo de cima (como o "[tba]" do GUI1-007).
- **SEN1-008** (média) 2009: "[Jun 13]" na rodada 10 é 13/07.
- **SEN1-009** (baixa): o mando de 2013 Jaraaf x Niary Tally.
- **SEN1-011** (baixa): 137 jogos "bt"/"lt" estão gravados como W.O. (CIV1-014).
- **SEN1-012** (baixa): os jogos de mata-mata ficaram com a rodada da 1ª fase (CGO1-023).
- **SEN1-013** (baixa): a nota em duas colunas de 2002/03 (RC5-122).
- **Defeitos comuns de hoje:**
  - CIV1-012 (data na nota): não herdado; os "[later]" ficam sem data;
  - GUI1-007 ("[tba]" como autor): nenhum gol com autor falso; só o texto de cabeçalho no gols_texto de 2008
    (SEN1-007);
  - RC5-121 (ano errado): não, nenhuma data fora dos anos;
  - BOT1-006/LBY1-017: sim (SEN1-007);
  - RC5-122: sim (SEN1-013).

## D. Gols e artilheiros
- 326 gols com autor (1995, 1996, 2000/01, 2006/07 a 2010), conferidos com o texto da página por amostra: as finais de
  1995, 1996 e 2010 e a rodada 1 de 2000/01 estão certas. Nenhum jogo tem mais autores que gols e nenhum autor é marca de
  data.
- **SEN1-027** (baixa): a final de 2008 (Douanes 2-1 Casa) ficou sem os 3 autores, porque o leitor juntou os gols com a
  escalação da linha de baixo. Nas finais de 2009, o gols_texto é a escalação. Faltam também os 2 autores do Guédiawaye no
  RS Yoff 1-2 Guédiawaye de 2010.
- **Artilheiros:** os 5 do pacote (1991/92 dois, 2000/01, 2002/03, 2003/04) estão na RSSSF e na en e conferem: é a D-75.
  **SEN1-014** (baixa): mais 7 temporadas têm duas fontes que se conferem (en e fr; 2021 RSSSF e fr): 2013/14, 2015/16 a
  2018/19, 2021 e 2022/23. 2023/24 diverge.

## E. Clubes
- 62 cadastros conferidos pelos `nomes_fonte`, pelas listas de participantes da RSSSF (1988/89, 1993/94), pelos artigos
  de 23 clubes da fr e pelo Soccerway.
- **SEN1-026** (`nao-e-erro`), identidades certas pela D-29 a:
  - juntos: Jaraaf = Foyer France, de quem é "héritier"; US Ouakam = ESO; CSS = Assur; Sonacos = Suneor; Guédiawaye FC =
    Grand Yoff FC;
  - separados: La Linguère (fusão de 1969 do Espoir de Saint-Louis com a Saint-Louisienne) e Thiès FC (fusão de 1980 do
    Club Olympique com o OTEC), clubes novos pela regra 4, embora o palmarès da fr dê os títulos antigos a eles;
  - separados também: Renaissance de Dakar x RS Yoff, e ETICS (o "Niayes FC" de 2023) x ASC Niayes de Pikine.
- **Perguntas:**
  - **SEN1-022** (SEN1-D2) SEIB = Sonacos;
  - **SEN1-023** (SEN1-D3) ASC Niayes = AS Pikine: a fr diz que o clube trocou de nome em 2006 e caiu em 1984, como no
    pacote;
  - **SEN1-024** (SEN1-D4) Touré Kunda = Mbour Petite Côte: a fr dá ao MPC a data de fundação do Touré Kunda, e o MPC
    herdou a vaga.
- **SEN1-019** (baixa): Saltigue sem a cidade (Rufisque); Talba, Cassiop e Fatigue sem cidade; o "Le Luqator de Mbour" de
  1984 a fr chama de Stade de Mbour.
- Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- Não há telas: a `sen-1` não está no site e não há `painel/dados/sen-1.js` local. **SEN1-020** (baixa, agente 1): falta a
  bandeira `painel/bandeiras/sn.png`. Pela regra de 16/12, a liga só entra na LIBERADAS depois de consertados os 2 altos.

## ERRADO NO AR
- Nenhum (a `sen-1` não está no site). Os 2 altos estão no pacote e no banco local.

## Perguntas ao Guilherme
1. **SEN1-D1** Confirmar o escopo: antes da independência fora; 1961-63 sem edição, com a nota de que a fr e o
   transfermarkt dão 1962 ao US Rail; 1965 e 2019/20 sem campeão. Recomendação: A, confirmar.
2. **SEN1-D2** SEIB = Sonacos? Recomendação: C, o Sonacos de 1992/93 em diante continua o SEIB (4 títulos); o SONACOS
   de 1988/89 fica à parte.
3. **SEN1-D3** ASC Niayes (Pikine) = AS Pikine? Recomendação: A, juntar (troca de nome em 2006, D-29 a 3).
4. **SEN1-D4** Touré Kunda = Mbour Petite Côte? Recomendação: A, juntar (D-29 a 4).

Detalhes, opções e provas: entregas do grupo SEN1 no scratchpad da sessão (`RC6/achados_SEN1.csv`,
`RC6/decisoes_SEN1.md`, `RC6/fontes_SEN1.md`, `RC6/plano_SEN1.md`) e `revisao/SEN1/`.

## Para a coleta África
Pode seguir (`ken-1`), mas a `sen-1` herdou de novo os defeitos de código comum que já estão nos recados:
- os rebaixados da lista "Relegated:" (LBY1-001 = SEN1-001);
- a data de cabeçalho sem dia ou com texto (BOT1-006 = SEN1-007);
- a ordem dos eliminados (CIV1-019 = SEN1-010);
- "bt"/"lt" como W.O. (CIV1-014 = SEN1-011);
- a rodada herdada (CGO1-023 = SEN1-012);
- a nota em duas colunas (RC5-122 = SEN1-013).

Novo, e vale para as próximas ligas:
- a escalação ("[Clube: ...") lida junto com os gols (SEN1-027, em `coleta/sen-1/autores.py`);
- a decisão de tribunal revogada ("award revoked", "original result stood") lida como placar (SEN1-005, em
  `rsssf_africa.oficial()`);
- a classificação calculada com uma rodada só, quando não há tabela (SEN1-002).

Antes de publicar a `sen-1`: os 2 altos.

## Fontes
- RSSSF (páginas já baixadas pela coleta, para ler as notas): https://www.rsssf.org/tabless/senechamp.html ,
  https://www.rsssf.org/tabless/sene89.html , sene91, sene92, sene94, sene96, sene99, sene03, sene05, sene06, sene07,
  sene08, sene09, sene2010, sene2013, sene2015, sene2017, sene2018, sene2020, sene2021, sene2024, sene2026
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football (palmarès, meilleurs buteurs) e
  as temporadas "Championnat du Sénégal de football <ano>" (38; cópias da coleta em `data/coleta/sen-1/wikipedia/`);
  clubes: Association sportive de Pikine, ASC Sonacos, ASC Jaraaf, Union sportive de Ouakam, ASC La Linguère de
  Saint-Louis, Thiès Football Club, Mbour Petite-Côte Football Club, Niayes Football Club, AS de la Sucrière de
  Richard-Toll, Guédiawaye FC e outros (cache em `data/cache/revisao/SEN1/`)
- Wikipédia en: https://en.wikipedia.org/wiki/Senegal_Premier_League ("Top goalscorers"; cópia da coleta)
- Soccerway: https://www.soccerway.com/senegal/ligue-1-2013-2014/results/ (2010-2011 a 2025-2026; arquivo em
  https://www.soccerway.com/senegal/ligue-1/archive/ )
- transfermarkt: https://www.transfermarkt.com/senegal-premier-league/erfolge/wettbewerb/SEN1 (lista de campeões)
- ogol (fonte da coleta, só para o mando de 2013): https://www.ogol.com.br/jogo/2013-07-10-asc-jaraaf-ngb-niary-tally/10227243
