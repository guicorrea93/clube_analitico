# Revisão: Campeonato Zambiano (`zam-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo ZAM1. Achados com prefixo `ZAM1` (30: 5 altos, 15 médios, 8 baixos,
2 `nao-e-erro`). Coleta África, commit 882db7c4 (16/12, "Coleta Zâmbia (zam-1): 65 edições, 7.523 jogos"); o pacote de
hoje é o do commit (nenhuma mudança depois).

**Resumo.** Os 65 campeões batem com o zedsoccer (65/65) e com o zambianfootball.co.zm (61/61, 1962 a 2021/22); dos
anos com tabela, os vices de 2014 a 2025/26 batem com a Wikipédia en (12/12) e os placares de 2006 a 2025/26 batem 99,8%
com o Soccerway (2.250 de 2.254). Os erros sérios estão nos anos antigos e no leitor: 10 vices sem fonte (o vencedor do
único jogo conhecido, ZAM1-001), o vice de 1962 (ZAM1-005), as classificações de 1997 e 1999 desmontadas por uma linha da
tabela descartada (ZAM1-002/003), rebaixados de 1986 sem a marca (ZAM1-004), 8 identidades (ZAM1-013 a 020) e os
artilheiros contados, contra a D-75 (ZAM1-012). A `zam-1` está no banco local (= pacote) e **não está no site**
(`/dados/zam-1.js` devolve a página inicial): nada no ar.

## Pacote, banco e site
- 65 edições, 7.523 jogos (7.486 com placar), 15.418 gols, 12.745 gols com autor, 72 clubes, 29 artilheiros (20
  temporadas), 704 linhas de classificação, 619 linhas de tabelas publicadas: conferem com os CSVs e com a ficha. Banco
  local (`db/futebol.db`, 16/12 11:38) = pacote em edições, pódio, classificação e jogos (`revisao/ZAM1/pacote_x_banco.py`:
  0 diferenças). Site: não está (nem `painel/dados/zam-1.js`).
- Varredura adaptada ao pacote (`revisao/ZAM1/varredura_pacote.py`, cópia da LBY1; saída `varredura.txt`): nenhum clube
  contra ele mesmo, data fora dos anos da edição, posição repetida, V+E+D ≠ J ou pontos que não fecham, autor fora do
  jogo. Avisos: "jogo repetido" em 2000 (ZAM1-011); "clube 2 jogos no mesmo dia" em 1999 (43) e 2000 (23), as datas
  herdadas (ZAM1-010); "mesmo mando repetido" em 1972 (9), 1999 (12), 2000 (19) e 2002 (9), da própria página, e os
  abandonados + refeitos; "pontos fora de ordem" em 2004 (Forest Rangers -3, certo), 2013 (ZAM1-025) e 2019 (ZAM1-008);
  as edições parciais com clubes que jogaram fora da tabela (D-38).
- País novo ZAM (Zâmbia, CAF) no banco; não há `painel/bandeiras/zm.png` (ZAM1-027). Nenhum dos 72 nomes colide com
  clube de outro pacote ou do banco (sem acento e caixa, D-35; `revisao/ZAM1/clubes_colisao.py`).

## Pedidos da coleta (seção 7 do recado)
- **1999:** a "Last Table Known" é a classificação, como a coleta disse, mas o Lusaka Tigers (10º) ficou fora da tabela
  lida e entrou em 16º calculado (ZAM1-003). Rebaixados do texto: certos, fora o Nkwazi, que é outro clube em 2000
  (ZAM1-020). Datas: cerca de 41 jogos herdam a data de outra rodada (ZAM1-010).
- **2000 e 2001:** a "Final Table" existe nas duas páginas, mas a conferência as deu "sem tabela" (ZAM1-028); por isso
  passou o jogo repetido de 2000 (ZAM1-011). 2001 tem um 17º clube fantasma (ZAM1-013). Sem fonte para os placares que
  não fecham (o Soccerway começa em 2006).
- **2006, Nkwazi por um gol:** o Soccerway cobre o 2º turno (111 jogos, 111 placares iguais) e não tem o jogo que
  diverge. Limite da fonte.
- **Mando repetido de 1972 e 1999:** está na página; sem 3ª fonte. Não muda a tabela.
- **Identidades:** Nkana = Rhokana United = Nkana Red Devils, Green Buffaloes = Zambia Army, "Dynamos" de 1993 = Power
  Dynamos e City of Lusaka ≠ Lusaka City Council estão certos (ZAM1-030, `nao-e-erro`). Mas a RSSSF tem 6 trocas de nome
  que a coleta não leu e 2 clubes juntados por engano (E).
- **Artilheiros:** ver D (ZAM1-012).
- **Escopo "aprovado em 16/12":** não está em `decisoes-guilherme.md` nem em `pedidos-africa.md`; concordo com ele
  (ZAM1-029, `nao-e-erro`, falta só registrar).

## A. Edições e títulos
- 65 edições (1962 a 2025/26; fora a liga de 1961, os regionais, 2026 Transition League, copa e divisões de baixo).
- **Campeões:** 65/65 com o zedsoccer, 61/61 com o zambianfootball.co.zm (Zambia Army e Nkana Red Devils = os nomes de
  hoje), 12/12 com a infobox dos artigos de temporada da en (2014 a 2025/26; 2019 vazia). Contagem (Nkana 13, Mufulira
  Wanderers, Power Dynamos e Zesco 9, Zanaco 7, Green Buffaloes 6...) igual às duas listas.
- **Vices:** 2014 a 2025/26 com as tabelas da en: 12/12; 2019 Green Eagles (final 0-0, 3-1 nos pênaltis) com o
  zambianfootball: certo. Dos 1960-1980, o vice só pode vir do texto da página:
  - **ZAM1-001** (alta) 10 vices sem fonte: 1963 e 1964 (a página diz Roan United), 1982 (Mufulira Blackpool), 1965 e
    1980 (o 3º da página virou 2º), 1967, 1971, 1973, 1975 e 1976 (o vencedor do único jogo conhecido).
  - **ZAM1-005** (alta, decisão ZAM1-D2) 1962: Nchanga Sports; a lista de participantes da mesma página, o
    zambianfootball e a en dizem City of Lusaka.
  - Certos com o texto da página: 1966, 1968, 1970, 1974, 1981.
- **ZAM1-023** (baixa) num_clubes das edições parciais (1962 = 3, eram 13). **ZAM1-024** (baixa) 3 pontos desde 1988
  (zambianfootball), não 1991 (sem efeito: 1988-1990 só têm o campeão). **ZAM1-026** (baixa) 1998 sem as notas da página
  (Roan United fora da tabela; "other sources claimed Power Dynamos finished 2nd").

## B. Classificação
- Amostra independente: as 13 tabelas da en (2014 a 2025/26), 236 linhas: 210 iguais; as 25 diferentes são 2019 (a en
  dá as duas séries, o pacote soma), 2016 (Zesco e Nkana, 1 gol; o Soccerway confirma o 2-3 do returno e a tabela da
  RSSSF fecha), 2017 (Nkwazi, 1 gol), 2023/24 (5º e 6º empatados em pontos, trocados) e 2025/26 (erro de digitação da en)
  (`revisao/ZAM1/en_x_pacote.txt`). Tabelas da RSSSF x jogos: as da coleta conferem (24 edições fecham, 2006 por 1 gol).
- **ZAM1-002** (alta) 1997: vice City Snipers (o lanterna) e Nkana 4º; Lifebuoy Strikers e City Snipers sem rebaixamento.
  **ZAM1-003** (alta) 1999: Lusaka Tigers do 10º para o 16º. **ZAM1-007** (média) 1979 sem Kabwe United e Mufulira
  Blackpool. Causa comum: `rsssf_africa.linha_tabela` descarta a linha em que V+E+D ≠ J (erro de digitação da página).
- **ZAM1-006** (média) as parciais renumeram as posições (1965, 1966, 1968, 1980) e 1982 foi calculada com 4 jogos em vez
  da "Top Final Table".
- **ZAM1-004** (alta) 1986: Konkola Blades e Kabwe United sem a marca de rebaixado ("Relegated: ..."); 1981 Roan United
  sem nota. Herdado: é o LBY1-001. Rebaixados (`revisao/ZAM1/rebaixados.txt`): 51 edições com tabela, contra a seguinte e
  as notas; 2002 a 2025/26 todos certos (24 edições; a en confere 7); 2016 Nakambala Leopards sem a marca, certo (a liga
  passou a 20 e ele jogou 2017). LBY1-002 ("reprieved" marcado): não herdado.
- **ZAM1-008** (média) 2019: o 3º é o Buildcon (jogo do 3º lugar) e os eliminados vão por pontos (herdado: CIV1-019).
- **ZAM1-009** (média) a rodada final virou a fase "Fase final" em 1981, 1997 e 2019/20 (regex `Final Round`).
- **ZAM1-025** (baixa) 2013: Red Arrows 47 acima do Zanaco 49 (ordem da página).
- LBY1-004 (clubes da 2ª divisão na tabela): não herdado (nenhum clube de playoff de acesso na classificação).
- Punições e bônus da ficha (seção 6): 1993 Ndola United -10, 2001 os "[-1?]"/"[-3?]"/"[+2?]" e 2019 Lusaka Dynamos -6
  conferidos na página: são os da tabela publicada.

## C. Jogos
- **Soccerway** (fonte nova; 2006 a 2025/26, o fim de cada temporada; `revisao/ZAM1/sw_x_pacote.txt`): 2.254 jogos
  casados, 2.250 placares iguais (os 4 diferentes: 2 decididos fora de campo, 1 abandonado e a final de 2019 com
  pênaltis: não são erro), 2.213 datas iguais. Por década (placar e data): 2000s 444, 2010s 1.066, 2020s 744. 11 jogos do
  Soccerway sem par são os do Prison Leopards de 2025/26 (ZAM1-015).
- Antes de 2006 não há fonte independente dos jogos (o Soccerway dá 404 de 1999 a 2005; a en não tem artigos antes de
  2014): 1962-1998 (fora 1972) são poucos jogos ("Known results"), 1972, 1999, 2000-2005 só a RSSSF. Limite da fonte.
- **ZAM1-010** (média) datas herdadas em 1999 (~41) e 2000 (7) (herdado: RC5-083/LBY1-017). **ZAM1-011** (média) 2000
  Green Buffaloes 1-0 Nchanga Rangers duas vezes. **ZAM1-021** (baixa) 2017 rodada 38 sem data (Soccerway: 02/12).
  **ZAM1-022** (baixa) 41 datas e 3 mandos diferentes do Soccerway.
- Defeitos comuns de hoje: CIV1-012 (data escrita na nota) não; RC5-121 (ano errado) não; RC5-122 (nota em duas colunas)
  não achado; CIV1-019 sim (ZAM1-008); RC5-083/LBY1-017 sim (ZAM1-010); LBY1-001 sim (ZAM1-004).

## D. Gols e artilheiros
- Gols com autor: 83% dos gols (quase todos de 2000 em diante); a varredura não acha autor suspeito; sem fonte em lote para conferir autores
  (o feed do Soccerway não traz). Não conferidos.
- **ZAM1-012** (média) os 29 artilheiros são contagem (fonte única, contra a D-75). A RSSSF tem a lista de artilheiros em
  17 temporadas e a en em 22; a contagem só bate com as duas em 2013, 2015, 2018 e 2020/21; em 2022/23 ela partiu o
  Andy Boyeli (19, por dois clubes) e deu o Andrew Phiri (13). Com duas fontes e fora do pacote: 1962, 1972, 1995 (liga),
  2002 e 2019/20. 2003-2008: as listas somam gols de copa (decisão ZAM1-D3).

## E. Clubes
- 72 cadastros conferidos pelos `nomes_fonte`, pelas notas da RSSSF ("renamed", "new name", "formerly"; varredura de todas as
  páginas), pela en (artigos de clubes) e pelo zambianfootball.
- Mesmo clube em dois cadastros (D-29 a; decisão ZAM1-D1): **ZAM1-013** Chibuluma = Kalulushi Modern Stars (2001, com o
  17º fantasma), **ZAM1-014** Profund Warriors = NAPSA Stars, **ZAM1-015** Prison Leopards = FC Leopards, **ZAM1-016**
  Broken Hill Warriors = Kabwe Warriors, **ZAM1-017** Bancroft North End = Konkola Blades, **ZAM1-018** Lusaka Celtic =
  Kafue Celtic.
- Clubes diferentes juntados: **ZAM1-019** Ndola FC (1962) no Ndola United; **ZAM1-020** Nkwiza (Kitwe, 2000) no Nkwazi.
- Certos (ZAM1-030): os pedidos da coleta; Choma Eagles ≠ Green Eagles (RSSSF: "sister club"; a en diz o contrário,
  fica a RSSSF); Chambishi Blackburn = Chambishi e Zamtel Social = Zamtel (renomeados na própria RSSSF), já juntos.
- Observação sem achado: a RSSSF diz "Ministry of Finance were renamed Red Arrows" na 2ª divisão de 1999, mas o Red
  Arrows é o clube da Força Aérea desde 1972 (en) e esteve na 1ª antes: sem fonte que ligue os dois, ficam separados.
- Escudos: o pacote não tem (agente 1, na carga).

## F. Painel (site)
- Não há telas: a `zam-1` não está no site. **ZAM1-027** (baixa, agente 1) falta a bandeira `zm.png`. Pela regra de
  16/12, só entra na LIBERADAS depois de consertados os 5 altos.

## Perguntas ao Guilherme
1. **ZAM1-D1** identidade (8 partes): juntar Broken Hill Warriors = Kabwe Warriors, Bancroft North End = Konkola Blades,
   Profund Warriors = NAPSA Stars, Prison Leopards = FC Leopards, Chibuluma = Kalulushi Modern Stars, Lusaka Celtic =
   Kafue Celtic; separar Ndola FC do Ndola United (1962) e Nkwiza (Kitwe) do Nkwazi (2000) (rec. A em todas).
2. **ZAM1-D2** vice de 1962: City of Lusaka (rec.) ou Nchanga Sports?
3. **ZAM1-D3** artilheiros de 2003 a 2008 pelas listas que somam gols de copa, com nota (rec.), ou sem artilheiro?

Detalhes, opções e provas: entregas do grupo ZAM1 no scratchpad da sessão (`RC6/achados_ZAM1.csv`,
`RC6/decisoes_ZAM1.md`, `RC6/fontes_ZAM1.md`, `RC6/plano_ZAM1.md`) e `revisao/ZAM1/`.

## Para a coleta África
Antes da `gui-1`, consertar o que se repete: `rsssf_africa.linha_tabela` descarta a linha com V+E+D ≠ J (ZAM1-002/003/007),
o vice tirado da classificação calculada e as posições renumeradas das parciais (ZAM1-001/006), a regex de "Final Round"
(ZAM1-009), a data herdada (ZAM1-010), as notas "renamed" da RSSSF (E) e a contagem de artilheiros (D-75, ZAM1-012).

## Fontes
- RSSSF (páginas já baixadas pela coleta, para o texto e as notas): https://www.rsssf.org/tablesz/zambchamp.html ,
  https://www.rsssf.org/tablesz/zamb62.html , zamb63, zamb64, zamb65, zamb66, zamb79, zamb80, zamb81, zamb82, zamb86,
  zamb97, zamb98, zamb99, zamb00, zamb01, zamb08, zamb2010, zamb2012, zamb2013, zamb2019, zamb2020, zamb2023, zamb2026
- Soccerway: https://int.soccerway.com/zambia/super-league-2017/results/ (2006 a 2019, 2019-2020 a 2025-2026)
- Wikipédia en: https://en.wikipedia.org/wiki/Zambia_Super_League ; temporadas
  https://en.wikipedia.org/wiki/2014_Zambia_Super_League a https://en.wikipedia.org/wiki/2025%E2%80%9326_Zambia_Super_League ;
  clubes (Kabwe_Warriors_F.C., NAPSA_Stars_F.C., Prison_Leopards_F.C., Green_Eagles_F.C., Nkana_F.C., Green_Buffaloes_F.C.)
- zedsoccer: https://zedsoccer.com/mtn-super-league-winners-complete-list-from-1962-to-2026/
- zambianfootball.co.zm: https://zambianfootball.co.zm/60-years-of-the-zambian-football-league-1962-2022/
- Testados sem uso: Soccerway /standings/ (montada no navegador); transfermarkt e faz.co.zm não tentados (tempo).
