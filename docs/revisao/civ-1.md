# Revisão: Campeonato Marfinense (`civ-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo CIV1. Achados com prefixo `CIV1` (24: 2 altos, 8 médios, 13 baixos,
1 `nao-e-erro`). Coleta África, commit b92c5b59 (15/12); o pacote revisado é o de hoje (último commit dele: 1127f788,
"cabeçalho sem dia", que só mexeu em datas e observações).

**Resumo.** Os 67 campeões batem com a Wikipédia fr (67/67) e com a imprensa marfinense (abidjanshow, 59/59 de 1960 a
2018/19); os vices de 1981 a 2025/26 batem com a ordem das tabelas da fr (34/34), mas o vice de 2000 é o Africa Sports,
que ganhou o desempate do 2º lugar (CIV1-001). Os placares de 2007 a 2025/26 batem 99,4% com o Soccerway (1.872 de 1.883).
Os erros sérios: dois "rebaixados" de 2001 que ficaram com o aumento da liga (CIV1-002), um rebaixado de 1997 que pode ser
outro clube de Bassam (CIV1-003), mando trocado em 14 jogos de 1998-2001 e datas que estão na nota do jogo. Nada está no
ar: a `civ-1` está no banco local desde 16/12 (igual ao pacote: 67 edições, 5.007 jogos, 531 linhas de classificação) e
ainda não no site (`/dados/civ-1.js` devolve a página inicial).

## Pacote (números da ficha)
- 67 edições, 5.007 jogos, 10.372 gols (218 com autor), 58 clubes, 15 artilheiros, 504 linhas de tabelas publicadas:
  conferem com os CSVs. Banco local (`db/futebol.db`, carregado em 16/12 às 09:01) = pacote em edições, pódio,
  classificação e jogos (`revisao/CIV1/pacote_x_banco.py`).
- Varredura de tela adaptada ao pacote (`revisao/CIV1/varredura_pacote.py`, cópia da HUN1 com pontos 3-2-1; saída
  `revisao/CIV1/varredura.txt`): nenhum clube contra ele mesmo, jogo repetido, clube com 2 jogos no mesmo dia, data fora
  dos anos da edição, posição repetida, V+E+D ≠ J ou pontos que não fecham, autor fora do jogo ou mais autores que gols.
  Avisos: "mesmo mando repetido" (abandonado + replay, normal; a Super Division de 1998 em campo neutro; e os 14 jogos do
  CIV1-006), "pontos fora de ordem" em 1998, 2002, 2003 e 2020/21 (CIV1-019), "fase fora de ordem" em 2000 (CIV1-001) e
  os 15 clubes de 1987/88 fora da classificação (CIV1-020; o painel trata pela D-38).
- País novo CIV (Costa do Marfim, CAF) no banco; bandeira `painel/bandeiras/ci.png` existe. Nenhum dos 58 nomes colide
  com clube de outro pacote (comparação sem acento e caixa, D-35).

## A. Edições e títulos
- 67 edições (escopo aprovado em 15/12; fora 1956, 1958 e 2026/27). Campeões: 67/67 iguais ao palmarès da Wikipédia fr e
  59/59 ao do abidjanshow.com (1960-2018/19); as três temporadas de duas metades (1963/64 = "1964", 1986/87 = "1987",
  1987/88 = "1988") e 2012/13 = "2013" batem com os rótulos das listas.
- **CIV1-001** (alta) 2000: vice Sabé Sports; o certo é o Africa Sports (desempate do 2º lugar 2-2, 3-0 nos pênaltis;
  a fr põe o Africa na Copa CAF 2001).
- **CIV1-018** (baixa) 2019/20 sem a nota da interrupção pela Covid (20 de 26 rodadas). **CIV1-020** (baixa) 1993: a
  RSSSF dá os 16 participantes e os 8 da fase final; a edição só tem o campeão.
- Vices sem 2ª fonte (só a RSSSF): 1963/64 (Unisport, final), 1976 (Gonfreville Alliance), 1984 (Stade, final),
  1986/87 (ASEC, tabela de pontos).

## B. Classificação
- Amostra: as 35 temporadas com artigo na Wikipédia fr (1981, 1991, 1993-1995, 1997-2025/26), 513 linhas: 447 iguais
  (`revisao/CIV1/comparar_frwiki.txt`). As 66 diferentes são quase todas erro de digitação da fr (V+E+D ou pontos que não
  fecham: 1981 ASEC, 2000 Satellite, 2010 Issia, 2012/13 Indenié, 2013/14 SOA...) e os 0-5 de 2015/16 (a fr conta 0-3,
  já explicado pela coleta). A tabela fr de 2018/19 segue a matriz dela, que difere do pacote em 5 jogos; o Soccerway
  confirma o pacote nos 2 do 2º turno (CIV1-024).
- **CIV1-002** (alta) 2001: Toumodi FC e Réveil Daloa "rebaixados", mas a liga passou a 16 clubes e os dois jogam a 2002.
- **CIV1-004** (média) 1997 e 1999: os eliminados na 1ª fase ficam na ordem e com os pontos calculados com jogos que a
  própria página diz incompletos; a ordem publicada dos grupos é outra (1999: Séwé 27 antes de Daoukro 26; Satellite antes
  de ASC Bouaké; ASI, Gagnoa e Daloa na ordem 8-9-10).
- **CIV1-008** (média) 2023/24: com o SOL 3-0 ASI (Soccerway e tabela fr), SOL 9º e Korhogo 10º.
- **CIV1-019** (baixa) eliminados de dois grupos intercalados pela posição no grupo, não pelos pontos (D-02 A).
- **CIV1-017** (baixa) 2004: o -6 do Africa Sports sem o motivo (FIFA, salário do técnico).
- Rebaixados (`revisao/CIV1/rebaixados.txt`): 28 edições com marca; contra a temporada seguinte e os "Relégués" da fr,
  25 certas; erradas 2001 (CIV1-002) e 1997 (CIV1-003, identidade). 1998 e 2021/22 sem rebaixados, certo (aumento da liga).
  Saída sem explicação: o ASC Bouaké, 5º do grupo A em 1997 e fora de 1998 (a fr o dá como promovido de novo em 1999).
- Temporadas com fases (D-02 e D-74): a tabela da fase final abre a classificação e os eliminados vêm pela 1ª fase, como
  a D-74; 2011 e 2012 com o grupo do rebaixamento no fim, certo.

## C. Jogos
- **Soccerway** (fonte nova, ~2º turno de 2007 a 2025/26): 1.883 jogos casados, 1.872 placares iguais, 1.844 datas
  iguais (`revisao/CIV1/sw_x_pacote.txt`). **Wikipédia fr**, matrizes de 1997-2003, 2014/15-2019/20 e 2025/26: 2.060 de
  2.139 células iguais (`revisao/CIV1/comparar_frmatriz.txt`; em 1997 a fr inventa placar para os "w-l" e "tie").
- Amostra por década (placar; datas só no Soccerway): 1990s 309 jogos (matrizes fr 1997-1999, sem data); 2000s 552 (fr
  2000-2003) + 318 (Soccerway 2007-2009); 2010s 1.038 (fr 2014/15-2019/20) + 943 (Soccerway 2010-2019/20); 2020s 240 (fr
  2025/26) + 622 (Soccerway). Diferenças da fr fora do CIV1-006/007: 1997 (placar inventado para "w-l"/"tie"), 2002,
  2015/16 e 2018/19 (erros dela, quando o Soccerway ou a tabela da RSSSF confirmam o pacote). Antes de 1997 o pacote só
  tem 24 jogos (finais de 1963/64 e 1984, três rodadas de 1986/87 e 1987/88): sem 2ª fonte.
- **CIV1-006** (média) 14 jogos com o mesmo mandante no turno e no returno (1998, 1999, 2000, 2001); a matriz fr dá o
  mando invertido. **CIV1-007** (média) 1999 Korhogo 4-1 Bassam → 1-4 (matriz fr + tabela, como a coleta suspeitava).
  **CIV1-009** (média) 1999 Korhogo 1-0 Stella "[abandoned]" contado como jogo normal. **CIV1-010** (média) 2020/21: os 42
  jogos do grupo A estão como grupo B, e a fase não é de grupos. **CIV1-011** (baixa) 2003, 4 jogos do grupo B como A.
- **CIV1-012** (média) datas que estão na nota do jogo ("played Mar 18", "played Apr 10", "played May 21", "Jun 3",
  "[Aug 19 *]") e "played later" que herdam a data do cabeçalho (11 jogos de 1997, 1999 e 2000), mais a rodada 6 de 2001
  em "[Mar 7-9]" entre 31/03 e 14/04. É do leitor comum: vale para as outras ligas.
- **CIV1-013** (baixa) 39 datas diferentes do Soccerway (9 de um mês: 2017/18, 2019/20, 2024/25) e 2008 Issia x Stella com
  o mando invertido nos dois jogos: manter a RSSSF até uma 3ª fonte. **CIV1-014** (baixa) 25 "w-l" de 1997, 2001 e 2002
  escritos como "W.O.". **CIV1-022** (baixa) local dos jogos da Super Division de 1998 cortado na observação.
- **CIV1-023** (baixa, decisão) 2011 e 2012 sem jogos: o Soccerway tem 105 e 106.
- Itens do recado da coleta (seção 7): 1999 Korhogo x Bassam resolvido (CIV1-007); 2000 SOA 4-4 Alliance, 2003 ASEC x SOA e
  2005 Stade/Stella sem 3ª fonte (as matrizes fr de 2000 e 2003 repetem a RSSSF; 2005 não tem matriz); 2006 os 5 gols do Africa e os W.O. com dois placares
  coerentes com as tabelas; a ordem calculada de 1997 e 1999 é o CIV1-004; o apóstrofo dos jogadores é o CIV1-015.

## D. Gols e artilheiros
- 15 artilheiros contra a Wikipédia fr (infobox; a en a coleta já usou): a fr tem 13 deles, 11 iguais; 1995 a fr dá 15
  gols (RSSSF e en 9: erro dela); 2008 a fr dá 22 (RSSSF e en 21: fica).
- **CIV1-015** (baixa) 4 jogos de 1999 sem autores ("(2/1 pen.)", "att: 50,000"), uma nota no `gols_texto` do jogo errado,
  apóstrofo virando espaço e o artilheiro de 2008 com 3 grafias. **CIV1-016** (baixa) 2001, 2016/17, 2017/18, 2018/19 e
  2022/23: en e fr dão o mesmo artilheiro (entrariam pela regra das duas fontes).

## E. Clubes
- Conferidos os 58 cadastros pelos `nomes_fonte`, pelas Wikipédias e pelo Soccerway: ASEC, Africa Sports, Stade d'Abidjan,
  Stella Club d'Adjamé, Séwé Sport (o "San Pedro" até 2014) x FC San-Pédro (2016/17 em diante, o "San Pedro" do Soccerway),
  ASC Bouaké x Bouaké FC (2014 em diante), Alliance Bouaké (o "Bouake" de 1998), AS Indenié (= ASI Abengourou), SOA
  (Abidjan nos anos 1990, Yamoussoukro hoje, D-29 a), SOL FC e OS Abobo (Abobo), "SC Adjamé" da fr 2025/26 = Stella: certos.
- **CIV1-003** (média, decisão D-CIV1-1) o "Bassam" rebaixado de 1997 é o JS Bassam pela fr; o USC Bassam estava na 2ª.
  **CIV1-021** (baixa, decisão D-CIV1-2) Gonfreville Alliance de Bouaké (vice de 1976) num cadastro à parte do Alliance
  Bouaké; o "Bouaké" de 1981 (fr: Alliance).
- Sem cidade: AS Dibo e Lazer (já na ficha). Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- Não há telas: a `civ-1` não está no site. Quando entrar: conferir o W.O. de 1997 (CIV1-014) e a lista de 1987/88 (D-38).

## Perguntas ao Guilherme
1. **D-CIV1-1** 1997: o "Bassam" rebaixado vira um clube próprio "JS Bassam" (rec.), e o USC Bassam sai da 1997?
2. **D-CIV1-2** Gonfreville Alliance de Bouaké (1976) = Alliance Bouaké (rec.)? O "Bouaké" de 1981 fica ASC Bouaké (rec.)?
3. **D-CIV1-3** importar 2011 e 2012 do Soccerway (105 e 106 jogos), conferidos com as tabelas da RSSSF (rec.)?

Detalhes, opções e provas: entregas do grupo CIV1 (achados, fontes, decisões e plano, no scratchpad da sessão em `RC6/`) e
`revisao/CIV1/`.

## Fontes
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football e as temporadas
  "Championnat de Côte d'Ivoire de football <ano>" (ex.: https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football_2000);
  clubes: https://fr.wikipedia.org/wiki/Union_sportive_des_clubs_de_Bassam , https://fr.wikipedia.org/wiki/Alliance_Bouak%C3%A9
- Soccerway: https://int.soccerway.com/ivory-coast/ligue-1-2023-2024/results/ (e 2007 a 2025-2026)
- abidjanshow.com: https://www.abidjanshow.com/news/actu/182775-football-le-palmares-complet-du-championnat-de-cote-divoire
- RSSSF (páginas já baixadas pela coleta, para ler as notas): https://www.rsssf.org/tablesi/ivo97.html , ivo99, ivo00,
  ivo01, ivo03, ivo04, ivo2021, ivo2024, ivochamp
- Testados sem uso: transfermarkt (não tem a liga), supersport.ci (lista montada no navegador).
