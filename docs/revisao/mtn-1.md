# Revisão: Campeonato Mauritano (`mtn-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo MTN1. Achados com prefixo `MTN1`: 25 no total, sendo 3 altos, 6
médios, 13 baixos e 3 `nao-e-erro`. Coleta África, commit eed56045 (16/12, "Coleta Mauritânia (mtn-1): 47 edições, 3.794
jogos"). O pacote de hoje é o do commit.

**Resumo.** Os 47 campeões são os da lista da RSSSF. Batem com a Wikipédia fr e com a en, e 21 deles também com o clube
que representou o país na Copa ou na Liga dos Campeões da CAF (fonte independente). As classificações de 2006/07 a
2025/26 batem com as tabelas da Wikipédia fr (264 de 270 linhas, vices 20 de 20). Dos jogos, 1.947 de 1.956 placares
batem com o Soccerway (fonte nova, 2007/08 a 2025/26).

Os erros sérios são três:
- 2005: o ASC Mauritel, 7º na página, aparece em 14º, abaixo dos rebaixados (MTN1-001). A linha "(Nouakchott)19" tem o
  nome colado no número, o mesmo defeito que a coleta consertou só em 2005/06.
- Rebaixados sem a marca em 2004, 2020/21, 2001 e 2005/06 (MTN1-002, o LBY1-001).
- O ASC Gendrim marcado como rebaixado em 2003, mas joga a 2004 (MTN1-003, como o LBY1-002).

A `mtn-1` está no banco local (`db/futebol.db` de 16/12, 15:30; banco = pacote) e **não está no site**:
`/dados/mtn-1.js` devolve a página inicial. Nada está no ar.

## Pacote, banco e site
- **O que tem:** 47 edições, 3.794 jogos, 8.548 gols, 59 gols com autor, 0 cartões, 59 clubes (57 novos e os 2 da
  `sdn-1`) e 9 linhas de artilheiros. Os números conferem com a ficha e com o recado.
- **Banco:** igual ao pacote em edições, pódio, classificação e jogos (`revisao/MTN1/pacote_x_banco.py`, 0 diferenças).
  O país MTN (Mauritânia, CAF) está no banco (pais_id 102), sem bandeira (MTN1-020). `painel/dados/mtn-1.js` não existe
  no local.
- **Varredura** adaptada ao pacote (`revisao/MTN1/varredura_pacote.py`, cópia da GUI1; saída `varredura.txt`). Não há
  clube contra ele mesmo, data fora dos anos da edição, posição repetida ou V+E+D ≠ J. Os avisos que ela dá:
  - "jogo repetido" em 2004 (MTN1-006);
  - "clube 2 jogos no mesmo dia" em 2004: são as datas da própria página (Concorde em 07/05 e 04/09);
  - "mesmo mando repetido": 18 pares. Os abandonados e refeitos (2006/07, 2010, 2011/12, 2018/19, 2022/23) estão
    certos. Os outros 7 o Soccerway resolve ou aponta (MTN1-010; `mando_repetido.txt`);
  - "pontos fora de ordem": em 2003 (MTN1-012); em 2020/21 é a troca de grupo, o que está certo;
  - "campeão não é 1º" em 2024/25: são os convidados (MTN1-D1);
  - "na classificação sem jogar": as 20 edições só com o campeão ou com a tabela incompleta.
- **Tabela pelos jogos** (`jogos_x_tabela.py`, cópia da BOT1): fecha em todas as temporadas de 2006/07 a 2025/26. As
  diferenças de 2003, 2004, 2005/06, 2013/14 e 2020/21 são as fases (a classificação usa a tabela da última fase, D-74)
  e os jogos que faltam na página. Em 2005 e 2005/06 há 1 e 2 gols do ASAC Concorde, que a coleta explicou ("w/o some
  goals").
- **Linhas de tabela descartadas** (`linhas_tabela.py`): só a do Mauritel em 2005 (MTN1-001). Os defeitos ZAM1-002/003
  (V+E+D ≠ J), CGO1-002 (linha sem ponto) e CGO1-005 (nome com número) não foram herdados.

## Pedidos da coleta (seção 7 do recado)
- **2024/25 (convidados e campeão em 2º):** a tabela é a da RSSSF e a da Wikipédia fr (Al-Hilal 67, Nouadhibou 61,
  Chemal 51). A lista da RSSSF dá o título ao Nouadhibou ("champion d honneur" ao Al-Hilal). A "decisão do Guilherme,
  16/12, opção A" não tem registro: pergunta MTN1-D1 (MTN1-022), e as telas ficam com o agente 1 (MTN1-021). O FC Ksar
  3-0 Al-Hilal ("six foreign players") está certo. Nenhum placar dos convidados diverge do Soccerway.
- **2003 (tabelas de antes do fim da 1ª fase):** a fase final está certa (maur03 l.359-364). Há dois problemas:
  - o Gendrim, "Relegated" na página, joga a 2004, e o Kédia, que não foi marcado, não joga (MTN1-003);
  - os eliminados ficam intercalados pela posição no grupo (MTN1-012, o CIV1-019).
- **2004 (tabela "on Oct 5", sem o Gendrim e o Terrouzi):** a classificação de 12 linhas confere com a página. Os dois
  desistentes estão "[forfeit] Relegated" e ficaram sem linha e sem a marca (MTN1-002). O SNIM 0-0 Mauritel está gravado
  duas vezes (MTN1-006).
- **2005 e 2005/06 (ASAC Concorde por 1 e 2 gols):** é limite da fonte. O Soccerway e a fr não têm essas temporadas. O
  erro sério de 2005 é outro: o Mauritel em 14º (MTN1-001).
- **2020/21 (tabelas finais com os jogos da 1ª fase):** as 16 linhas são iguais às 4 tabelas da fr, fora o Kédia, que é
  incoerente na própria fr (4-6-3 em 14 jogos). Falta a marca do FC Sahel, que saiu e deixou o Garde Nationale na 1ª
  (MTN1-002).
- **Identidade dos Trarza:**
  - o FC Legwareb-Trarza e o FC Trarza Nadi Sporting são o mesmo clube: a fr 2013-2014 diz "change de nom durant
    l'intersaison", e o pacote os separa (MTN1-005);
  - o FC Trarza de 2006-2009, o Trarza AC Médine e o SDPA Trarza ficam separados (MTN1-D2).
- **Outras identidades:** o AS Gendarmerie de 2002 é o ASC Gendrim ("ASC Gendrim is Gendarmerie team"): é clube
  duplicado (MTN1-004). As junções da coleta estão certas (MTN1-024). AS Douanes e ASC Police não colidem com os do
  Senegal ("de Dakar") nem com os do Mali. Ficam em aberto ADK Moderne x Kaédi FC e Amicale Douanes x AS Douanes
  (MTN1-D2).
- **"Aprovado pelo Guilherme em 16/12" (escopo):** não há registro. É a D-44 A, lista da RSSSF: `nao-e-erro`
  (MTN1-023).

## A. Edições e títulos
- **47 edições**, de 1976 a 2025/26. Ficam fora a fase por regiões (1974-1975, "not known") e 1980, 1989, 1996 e 1997
  (sem campeonato nas três listas). Os rótulos ("2006" = 2005/06; 2009 e 2010 em ano civil) conferem com as páginas.
- **Campeões:** 47 de 47 iguais à Wikipédia fr (Palmarès) e à en (Super D1). As duas seguem a RSSSF; o 1999 é "SDPA
  Rosso", o mesmo clube. Fonte independente: o clube mauritano na Copa ou na Liga dos Campeões da CAF do ano seguinte
  (Wikipédia en, 1977-2017; `revisao/MTN1/caf.txt`):
  - é o campeão em 21 edições (1976-1979, 1981, 1982, 1984-1987, 1991-1993, 1995, 2002-2004, 2005/06, 2010, 2012/13);
  - em 2006 e 2008, o país mandou o vice (El Ahmedi = Chemal FC, vice de 2005; ASC SNIM, vice de 2006/07);
  - nenhum caso contradiz o pacote.
- **Vices:** de 2006/07 a 2025/26, 20 de 20 batem com a fr (`vices_frwiki.py`). Os de 1988, 1991-1993, 2000 e 2002-2005/06
  vêm só da RSSSF; 2005 e 2006/07 batem com a CAF.
- **MTN1-015** (baixa): num_clubes = 1 nas edições só com o campeão (1999 tem 11 clubes na página) e 3 pontos por vitória
  de 1994 a 1999, sem fonte (ZAM1-023 / GUI1-014).
- **MTN1-017** (baixa): faltam as notas de 2005/06 (desistências), 2010/11 (três excluídos) e 2015/16 (Guemeul).
- **MTN1-022** (pergunta MTN1-D1) e **MTN1-023** (`nao-e-erro`, D-44).

## B. Classificação
- **Amostra independente:** as tabelas "Foot classement" da Wikipédia fr, 270 linhas em 20 temporadas (2006/07 a
  2025/26): 264 iguais em pontos, J, V, E, D, GP e GC (`revisao/MTN1/comparar_frwiki.txt`). As 6 diferentes:
  - 2020/21 Kédia: a própria fr é incoerente;
  - 2021/22 Chemal: GC 31 x 21, e os jogos fecham com 21;
  - 2024/25 Pompiers e Nzidane: MTN1-008;
  - 2025/26 Kaédi e King's: MTN1-009.

  O leitor da coleta (`wiki_tabelas.py`) só lê "wikitable" e "Sports table". Por isso a "3ª fonte" fr do recado não foi
  usada.
- **MTN1-001** (alta) 2005, o Mauritel em 14º.
- **MTN1-002** (alta), rebaixados sem marca (LBY1-001):
  - 2004: Gendrim e Terrouzi;
  - 2020/21: FC Sahel;
  - 2001: SMCP e SNIM, "apparently relegated", numa edição só com o campeão (vai como nota);
  - 2005/06: Teyarett e Oasis d'Atar, play-down incompleto (vai como nota).

  As outras marcas, de 2005 a 2025/26, estão certas: conferem com o "Relegated" da página e com a edição seguinte
  (`revisao/MTN1/rebaixados.txt`). 2019/20 fica sem rebaixados ("no clubs to be relegated"), o que está certo.
- **MTN1-003** (alta) 2003, o Gendrim marcado e na 1ª de 2004 (LBY1-002 / BOT1-002).
- **MTN1-012** (baixa) 2003 e 2005/06: a ordem dos eliminados (CIV1-019).
- Fases: 2003, 2005/06, 2013/14 e 2020/21 abrem com a fase final (D-74 A) e seguem com o resto, o que está certo. O
  LBY1-004 (clube da 2ª divisão na tabela) não foi herdado: as fases de acesso estão fora.

## C. Jogos
- **Soccerway** (fonte nova; https://www.soccerway.com/mauritania/ligue-1-2018-2019/results/ ; o fim de cada temporada
  de 2007/08, 2009, 2010 e 2010/11 a 2025/26; `revisao/MTN1/sw_x_pacote.txt`):
  - 1.959 jogos, 1.956 casados;
  - 1.947 placares iguais;
  - 1.869 datas iguais.

  Por década: 2000s 209 jogos (2007/08 e 2009), 2010s 1.123, 2020s 627. O Soccerway chama o Zem Zem de 2011-2012 de "Teyarett": os 16
  jogos são os do Nouakchott King's, com os placares iguais. É erro do Soccerway.
- **MTN1-006** (média): jogo repetido em 2004.
- **MTN1-007** (média): ano errado em 2019/20 (dois jogos de setembro de 2020 gravados em 2019; família do RC5-121).
- **MTN1-008** (média): 2024/25 Nzidane x Pompiers, 2-2 em três fontes.
- **MTN1-009** (média): 2025/26 Kaédi x King's, 2 fontes contra 2.
- **MTN1-010** (baixa): 7 mandos repetidos.
- **MTN1-011** (baixa): o resto das diferenças sem 3ª fonte.
- **MTN1-014** (baixa): 19 "bt"/"lt" gravados como W.O. (CIV1-014).
- **Antes de 2007/08 não há fonte independente dos jogos:** o Soccerway começa em 2007-2008, a fr em 2006-2007 (só
  tabelas) e o transfermarkt não tem a liga. De 2000 a 2006/07 (cerca de 600 jogos), só se conferiu a coerência com as
  tabelas da página. É limite da fonte.
- **Defeitos comuns de hoje:**
  - não herdados: CIV1-012 (data na nota), RC5-122 (nota em duas colunas: os autores de 2007/08 conferem lado a lado) e
    LBY1-017/BOT1-006 (data herdada de cabeçalho com texto, `datas_cabecalho.txt`; "[later]" e "[date?]" ficam sem data);
  - os cabeçalhos de dois dias ("[Apr 25,26]") ficam com o 1º dia, o que é aceitável.

## D. Gols e artilheiros
- 59 gols com autor: 35 em 2007/08, 22 em 2010/11, 1 em 2001 e 1 em 2005/06. Conferem com a página (amostra dos 12
  primeiros jogos de 2007/08, maur08 l.49-102).
- **MTN1-013** (baixa): o "tba" de 2005/06 (GUI1-007).
- **Artilheiros:** os 9 do pacote estão nas duas fontes (RSSSF e en) e conferem (D-75). **MTN1-016** (baixa): o de 2003
  é só da 1ª fase.

## E. Clubes
- 59 cadastros conferidos pelos `nomes_fonte`, pelas listas de participantes da RSSSF (1999, 2006/07, 2013/14), pelos
  artigos da fr e pelos ids do Soccerway.
- **MTN1-004** (média): AS Gendarmerie = ASC Gendrim.
- **MTN1-005** (média): FC Legwareb-Trarza = FC Trarza Nadi Sporting.
- **MTN1-019** (pergunta MTN1-D2): quatro pares sem fonte.
- **MTN1-018** (baixa): faltam as cidades do FC Sahel e do AMSME.
- **MTN1-024** (`nao-e-erro`): as outras identidades.
- Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- Não há telas: a `mtn-1` não está no site e não há `painel/dados/mtn-1.js` local.
- **MTN1-020** (baixa, agente 1): falta a bandeira `mr.png`.
- **MTN1-021** (baixa, agente 1): 2024/25, com o campeão em 2º e os clubes do Sudão.
- Pela regra de 16/12, a liga só entra na LIBERADAS depois de consertados os 3 altos.

## ERRADO NO AR
- Nenhum (a `mtn-1` não está no site). Os 3 altos estão no pacote e no banco local.

## Perguntas ao Guilherme
1. **MTN1-D1** 2024/25: confirmar os convidados como estão (Al-Hilal 1º sem situação, Nouadhibou campeão em 2º, Chemal
   vice em 3º). Recomendação: A, confirmar.
2. **MTN1-D2** Juntar os pares abaixo? Recomendação: A, separados até haver fonte.
   - FC Trarza (2006-2009) e FC Legwareb-Trarza;
   - Trarza AC Médine e Nadi Sporting;
   - ADK Moderne e Kaédi FC;
   - Amicale Douanes e AS Douanes.

Detalhes, opções e provas: `RC6/achados_MTN1.csv` e `RC6/decisoes_MTN1.md` no scratchpad da sessão, e `revisao/MTN1/`.

## Para a coleta África
Pode seguir, mas a `mtn-1` herdou defeitos de código comum que já estão nos recados:
- rebaixados sem marca (LBY1-001 = MTN1-002);
- marcado e reintegrado (LBY1-002 = MTN1-003);
- ordem dos eliminados (CIV1-019 = MTN1-012);
- "[tba]" como autor (GUI1-007 = MTN1-013);
- bt/lt como W.O. (CIV1-014 = MTN1-014).

Novo, e vale para as próximas ligas:
- o nome colado no número da tabela, que a coleta consertou à mão numa página e não na outra (MTN1-001). Vale pôr no
  `rsssf_africa.py`;
- o ano das datas de jogo adiado depois de uma parada longa (MTN1-007).

Antes de publicar a `mtn-1`: os 3 altos.

## Fontes
- RSSSF (as páginas que a coleta baixou, para ler as notas): https://www.rsssf.org/tablesm/maurchamp.html ,
  https://www.rsssf.org/tablesm/maur99.html , maur01, maur02, maur03, maur04, maur05, maur06, maur07, maur08, maur2010,
  maur2011, maur2014, maur2016, maur2019, maur2020, maur2021, maur2025
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_de_Mauritanie_de_football e as temporadas
  "Championnat de Mauritanie de football <ano>" (2006-2007 a 2025-2026, o wikitexto do cache da coleta; ex.:
  https://fr.wikipedia.org/wiki/Championnat_de_Mauritanie_de_football_2013-2014 )
- Wikipédia en: https://en.wikipedia.org/wiki/Super_D1 ; as Copas e Ligas dos Campeões da CAF de 1977 a 2017 (ex.:
  https://en.wikipedia.org/wiki/1978_African_Cup_of_Champions_Clubs ); https://en.wikipedia.org/wiki/ASC_Trarza_Nadi_Sporting
- Soccerway: https://www.soccerway.com/mauritania/ligue-1-2007-2008/results/ a .../ligue-1-2025-2026/results/ (também
  ligue-1-2009 e ligue-1-2010; não há antes de 2007-2008)
- Testados sem uso: transfermarkt (só os clubes, sem a liga:
  https://www.transfermarkt.com/fc-nouadhibou/startseite/verein/18921 ). Não testados: footballdatabase.eu, ffrim.org.
