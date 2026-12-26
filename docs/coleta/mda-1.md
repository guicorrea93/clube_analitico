# Campeonato Moldavo — coleta de dados

Gerado por `python coleta/mda-1/importar.py`. Pacote em `data/coleta/mda-1/pacote/`.

**Edições:** 35, de 1992 a 2025/26: os 35 títulos da Moldávia independente na lista da RSSSF (moldchamp.html, "since independence"): a Divizia Națională de 1992 a 2021/22, a Super Liga de 2022/23 a 2024/25 e a Liga em 2025/26. 1992 foi uma primavera (a 1ª temporada do país independente); outono-primavera de 1992/93 a 2016/17; o outono de transição de 2017; ano civil em 2018 e 2019; outono-primavera desde 2020/21. Ficam de fora o campeonato da RSS da Moldávia (1940, 1945 a 1991/92), as barragens e os grupos de acesso com a Liga 1 e 2026/27 (escopo A, Guilherme, 23/12/2026).

**Total:** 5365 jogos (3918 com data, 4464 com rodada), 14174 gols (4260 com o autor, pelas rodadas da RSSSF), 51 clubes. Sem a ESPN e sem o football-data (não têm a liga moldava): sem cartões.

**Fontes:**
- ogol (zerozero, "liga-moldava"): base dos jogos desde 2007/08, com data, hora (convertida do horário de Brasília para a hora local) e rodada; as edições de 1992 a 2006/07 vêm vazias. Os rótulos são o ano do fim até 2014/15 e há dois "2017" (2016/17 e o outono de 2017): o baixador usa o id de cada edição (`OGOL_ID` em edicoes.py). Em 2008/09, 2010/11 e 2014/15 o calendário do ogol para em março: o resto vem da matriz da Wikipédia, com a data e a rodada das rodadas da RSSSF. Calendários em `data/cache/ogol-mda-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006/07 e, desde 2022/23, das duas fases, com a data e a hora do ogol pelo par e pelo placar; nas outras, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); os jogos de ouro de 2015/16 e 2016/17, das fichas;
- RSSSF: a página de cada temporada (tablesm/mold92.html a mold2026.html; 2017 = mold2017a, 2020/21 = mold2020): as tabelas e, desde 1995/96, os jogos rodada a rodada (a rodada, a data desde 1996/97, o 3º placar quando a matriz não fecha com as tabelas, `casar_rsssf`, e os autores dos gols quando a conta fecha com o placar: de 1997/98 a 2008/09 e desde 2022/23); desde 2007/08, voto na conferência do ogol; a lista de campeões (moldchamp.html) e a de artilheiros (moldtops.html). As páginas misturam UTF-8, entidades e bytes ISO-8859-2: `texto_rsssf` lê os três;
- transfermarkt (o calendário da "super-liga", MO1N, de 2017 a 2025/26; antes ele não tem a liga): as páginas que a revisão baixou em 25/12/2026, em `data/coleta/mda-1/transfermarkt/` (`TM_SAISON`): 2ª fonte das datas do ogol (`datas_por_fontes`).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução, exclusão e licença negada não são queda; `NAO_REBAIXADOS`, com a fonte: 2011/12, o Sfîntul Gheorghe sem a licença); o clube da zona de queda que ficou na liga não leva a marca e tem a nota "rebaixado em campo, readmitido" (D-18 d, `READMITIDOS`: 1993/94, 2011/12, 2012/13, 2013/14 e 2017), conferido com a linha de queda da RSSSF e a marca da Wikipédia (revisão de 26/12/2026). Datas da RSSSF pelas regras comuns (`intervalos.py`): intervalo sem outra fonte, sem data e a nota "data entre ... (a página dá só o intervalo)" (D-228); dia com "?", o dia e a nota "data incerta" (D-246). Desde 2017, a data do ogol contra o transfermarkt e a RSSSF (`datas_por_fontes`): os dois de acordo num dia diferente, fica o dia deles (6 jogos). Os resultados anulados (2002/03 FC Hîncești, 2007/08 Rapid Ghidighici, 2014/15 Costuleni e Veris) ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. Pontos: 2 por vitória em 1992, 1992/93 e 1993/94; 3 desde 1994/95.

**Formatos:** pontos corridos em dois, três ou quatro turnos (o formato de cada edição diz quantos). 1998/99: a 1ª fase e depois o grupo do título e o de rebaixamento (5 e 5), com os pontos levados. Desde 2022/23: Faza 1 (8 clubes) e Faza 2 dos 6 primeiros pelo título; em 2022/23, 2023/24 e 2024/25 a Faza 2 começa do zero, em 2025/26 com a metade dos pontos entre os 6 na Faza 1 (`BONUS`); os 2 últimos da Faza 1 vão ao grupo de acesso com a Liga 1, fora do pacote. A classificação final dessas 4 temporadas é a tabela publicada da Faza 2 para os 6 (10 jogos, D-74, `ULTIMA_FASE`, como a arm-1; MDA1-001) e a da Faza 1 para os 2 últimos. Jogos de ouro pelo título (fase "Desempate"): 2015/16, Dacia 0-1 Sheriff (29/05/2016), e 2016/17, Dacia 1-1 Sheriff, 0-3 nos pênaltis (30/05/2017). 1992: Zimbru e Tiligul empatados em pontos, título do Zimbru sem desempate (o Tiligul recusou). 2014/15: três clubes com 55 pontos, título do Milsami pelo confronto direto.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 8, número de vitórias em 3).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 12 | 132 | 363 | 0 | 2 / 0 | Zimbru Chișinău | — |
| 1992/93 | 16 | 240 | 646 | 0 | 1 / 1 | Zimbru Chișinău | — |
| 1993/94 | 16 | 240 | 657 | 0 | 2 / 0 | Zimbru Chișinău | — |
| 1994/95 | 14 | 182 | 523 | 0 | 0 / 2 | Zimbru Chișinău | — |
| 1995/96 | 16 | 240 | 851 | 0 | 2 / 0 | Zimbru Chișinău | — |
| 1996/97 | 16 | 240 | 814 | 0 | 2 / 0 | FC Tiraspol | — |
| 1997/98 | 14 | 182 | 481 | 381 | 2 / 0 | Zimbru Chișinău | Speranța Nisporeni -2 pontos |
| 1998/99 | 10 | 122 | 253 | 225 | 6 / 0 | Zimbru Chișinău | Nistru Otaci -1 pontos |
| 1999/00 | 10 | 180 | 454 | 435 | 2 / 0 | Zimbru Chișinău | — |
| 2000/01 | 8 | 112 | 283 | 268 | 2 / 0 | Sheriff Tiraspol | — |
| 2001/02 | 8 | 112 | 292 | 277 | 1 / 1 | Sheriff Tiraspol | — |
| 2002/03 | 7 | 84 | 216 | 192 | 1 / 1 | Sheriff Tiraspol | — |
| 2003/04 | 8 | 112 | 259 | 215 | 2 / 0 | Sheriff Tiraspol | — |
| 2004/05 | 8 | 112 | 269 | 239 | 2 / 0 | Sheriff Tiraspol | — |
| 2005/06 | 8 | 112 | 237 | 217 | 2 / 0 | Sheriff Tiraspol | — |
| 2006/07 | 10 | 180 | 386 | 345 | 2 / 0 | Sheriff Tiraspol | — |
| 2007/08 | 11 | 165 | 362 | 338 | 2 / 0 | Sheriff Tiraspol | — |
| 2008/09 | 11 | 165 | 389 | 103 | 2 / 0 | Sheriff Tiraspol | — |
| 2009/10 | 12 | 198 | 477 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2010/11 | 14 | 273 | 684 | 0 | 2 / 0 | Dacia Chișinău | — |
| 2011/12 | 12 | 198 | 453 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2012/13 | 12 | 198 | 520 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2013/14 | 12 | 198 | 589 | 0 | 2 / 0 | Sheriff Tiraspol | Rapid Ghidighici -2 pontos; Speranța Crihana Veche -3 pontos |
| 2014/15 | 9 | 108 | 297 | 0 | 2 / 0 | Milsami Orhei | — |
| 2015/16 | 10 | 136 | 312 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2016/17 | 11 | 166 | 421 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2017 | 10 | 90 | 230 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2018 | 8 | 112 | 268 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2019 | 8 | 112 | 255 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2020/21 | 10 | 180 | 562 | 0 | 2 / 0 | Sheriff Tiraspol | — |
| 2021/22 | 8 | 112 | 343 | 0 | 2 / 0 | Sheriff Tiraspol | FC Florești -6 pontos |
| 2022/23 | 8 | 86 | 183 | 183 | 4 / 0 | Sheriff Tiraspol | Dinamo-Auto Tiraspol -6 pontos |
| 2023/24 | 8 | 86 | 254 | 254 | 4 / 0 | Petrocub Hîncești | — |
| 2024/25 | 8 | 86 | 255 | 252 | 4 / 0 | Milsami Orhei | — |
| 2025/26 | 8 | 114 | 336 | 336 | 4 / 0 | Petrocub Hîncești | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- Zimbru e Tiligul-Tiras terminaram empatados em pontos (35); o título ficou com o Zimbru porque o Tiligul se recusou a jogar o desempate (RSSSF, mold92.html: "Zimbru were awarded the championship after Tiligul refused to participate in a playoff"); a ordem é a oficial, não a de um critério calculado
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Zimbru Chișinău', 'Tiligul-Tiras Tiraspol'])

### 1992/93

- tabela da RSSSF x jogos — FC Tighina tabela [30, 8, 8, 14, 32, 46, 22] jogos [30, 8, 8, 14, 32, 46, 24] (a tabela da Wikipédia fecha com os jogos)

### 1993/94

- o Progresul Briceni (Vilia Briceni) tem a marca de rebaixado na Wikipédia, mas jogou a 1ª divisão de 1994/95; a RSSSF (mold94.html) dá só três rebaixados: "Relegated: Sinteza, Moldova, Speranta"
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 2 posições (ex.: ['FC Tighina', 'Spicul Fălești'])
- rebaixados (Moldova Boroseni, Sinteza Căușeni, Speranța Nisporeni) diferentes da marca da Wikipédia (Moldova Boroseni, Progresul Briceni, Sinteza Căușeni, Speranța Nisporeni)

### 1994/95

- tabela da Wikipédia x jogos — FC Bălți tabela [26, 17, 6, 3, 53, 24, 57] jogos [26, 17, 6, 3, 54, 24, 57]
- tabela da Wikipédia x jogos — FC Tighina tabela [26, 18, 2, 6, 44, 18, 56] jogos [26, 18, 2, 6, 43, 18, 56]
- tabela da RSSSF x jogos — FC Bălți tabela [26, 17, 6, 3, 53, 24, 57] jogos [26, 17, 6, 3, 54, 24, 57]
- tabela da RSSSF x jogos — FC Tighina tabela [26, 18, 2, 6, 44, 18, 56] jogos [26, 18, 2, 6, 43, 18, 56]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- artilheiro por dois clubes na temporada (Nistru,Zimbru): fica o primeiro, Nistru

### 1995/96

- placar diferente na RSSSF — Zimbru Chișinău x FC Tiraspol (rodada 7): matriz 2-0, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — Agro-Goliador Chișinău x FC Tiraspol (rodada 15): matriz 0-2, RSSSF 0-4 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — FC Tiraspol x Zimbru Chișinău (rodada 22): matriz 1-2, RSSSF 0-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — FC Tiraspol x Agro-Goliador Chișinău (rodada 30): matriz 4-0, RSSSF 2-0 (fica a matriz, que fecha melhor com as tabelas)
- Bugeac Comrat x Unisport-Auto Chișinău (rodada 22): fica 0-3 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- RSSSF rodada a rodada: 238 de 240 jogos da matriz com a rodada (0 com a data); 2 jogos da RSSSF sem par na matriz (ex.: Olimpia 3-0 Progresul, rodada 18)

### 1996/97

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (93 com a data)
- Spumante Cricova não está na temporada seguinte, mas não caiu: expulso depois de faltar pela 2ª vez a um jogo, na 21ª rodada (RSSSF, mold97.html: "Spumante were expelled from the championship after their second failure to show up for a match")
- rebaixados (Attila Ungheni, Ciuhur Ocnița, Codru Călărași, MHM-93 Chișinău) diferentes da marca da Wikipédia (Attila Ungheni, Ciuhur Ocnița, Codru Călărași, MHM-93 Chișinău, Spumante Cricova)
- artilheiro por dois clubes na temporada (Constructorul,Olimpia): fica o primeiro, Constructorul

### 1997/98

- RSSSF rodada a rodada: 181 de 182 jogos da matriz com a rodada (41 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Zimbru 2-2 Constructorul, rodada 15)

### 1998/99

- Nistru Otaci x Unisport-Auto Chișinău (rodada 3): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 122 de 122 jogos da matriz com a rodada (114 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Agro-Goliador Chișinău', 'Moldova-Gaz Chișinău'])
- Unisport-Auto Chișinău não está na temporada seguinte, mas não caiu: fundiu-se com o Nistru Otaci, que ficou com a vaga como Nistru-Unisport Otaci (RSSSF, mold00.html: "Nistru Otaci and Unisport Chisinau merged into Nistru-Unisport Otaci")
- Moldova-Gaz Chișinău x Unisport-Auto Chișinău: sem data: a RSSSF (mold99.html) põe este jogo da 19ª rodada em "[May 19]", o dia da 24ª, em que os dois clubes também jogaram (Roma 0-0 Moldova-Gaz e Agro 1-1 Unisport); a 19ª rodada foi em 17/04 ("Apr 17]")

### 1999/00

- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (179 com a data)

### 2000/01

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- Politehnica UTM Chișinău não está na temporada seguinte, mas não caiu: o Haiduc-Sporting, que a Wikipédia liga ao Politehnica, desistiu antes da barragem (RSSSF, mold01.html: "Haiduc-Sporting-USM withdrew, Petrocub-Condor promoted")
- rebaixados (FC Bălți) diferentes da marca da Wikipédia (FC Bălți, Politehnica UTM Chișinău)
- artilheiro por dois clubes na temporada (Haiducul,Agro,Sheriff): fica o primeiro, Haiducul

### 2001/02

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)
- tabela da RSSSF x jogos — Zimbru Chișinău tabela [28, 13, 9, 6, 52, 20, 46] jogos [28, 12, 10, 6, 52, 20, 46] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — FC Tiraspol tabela [28, 10, 7, 11, 36, 42, 39] jogos [28, 11, 6, 11, 36, 42, 39] (a tabela da Wikipédia fecha com os jogos)

### 2002/03

- resultados anulados, fora do pacote: Petrocub Hîncești (o FC Hîncești desistiu nas férias de inverno e os resultados dele foram anulados (RSSSF, mold03.html: "FC Hîncesti withdrew during the winter break; their results were annulled; their record was: 14 0 0 14 4-36 0"; Wikipédia: "withdrew from the league in the winter break and their results were annulled"); os 14 jogos ficam fora, como na tabela oficial (a mesma regra aprovada para 2007/08 e 2014/15))
- RSSSF rodada a rodada: 83 de 84 jogos da matriz com a rodada (74 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Zimbru 2-2 Dacia, rodada 23)
- tabela da RSSSF x jogos — Agro-Goliador Chișinău tabela [24, 4, 8, 12, 13, 33, 22] jogos [24, 4, 8, 12, 13, 33, 20] (a tabela da Wikipédia fecha com os jogos)
- artilheiro por dois clubes na temporada (FC Tiraspol/Sheriff): fica o primeiro, FC Tiraspol

### 2003/04

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (108 com a data)

### 2004/05

- RSSSF rodada a rodada: 112 de 112 jogos da matriz com a rodada (112 com a data)

### 2005/06

- RSSSF rodada a rodada: 111 de 112 jogos da matriz com a rodada (111 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Politehnica 0-0 Dacia, rodada 15)

### 2006/07

- RSSSF rodada a rodada: 180 de 180 jogos da matriz com a rodada (180 com a data)

### 2007/08

- resultados anulados, fora do pacote: Rapid Ghidighici (2005–2008) (o Rapid Ghidighici desistiu por volta de 13/11/2007, depois da 16ª rodada, e todos os resultados dele foram anulados (RSSSF, mold08.html: "withdrew around Nov 13; all results annulled; record at withdrawal 16 6 4 6 19-15 22"; Wikipédia: "withdrew from the league in November after the conclusion of round 16"); os 16 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- artilheiro por dois clubes na temporada (FC Tiraspol/Sheriff): fica o primeiro, FC Tiraspol

### 2008/09

- 55 jogos que o ogol não tem (o calendário dele para em 2009-03-08): entram pela matriz da Wikipédia, 49 com a data e a rodada das rodadas da RSSSF (pelo par e pelo placar); 6 sem data (ex.: Academia Chișinău 0-0 Nistru Otaci)
- Tiligul-Tiras Tiraspol não está na temporada seguinte, mas não caiu: o clube acabou depois da temporada, por problemas financeiros (RSSSF, mold09.html: "after the season, Tiligul-Tiras folded due to financial problems")

### 2009/10

- FC Tighina x Nistru Otaci (2009-08-22): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-1, que fecha pior com as tabelas
- Milsami Orhei x Sfîntul Gheorghe (2010-05-02): fica 3-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-3, que fecha pior com as tabelas

### 2010/11

- 91 jogos que o ogol não tem (o calendário dele para em 2011-03-06): entram pela matriz da Wikipédia, 0 com a data e a rodada das rodadas da RSSSF (pelo par e pelo placar); 91 sem data (ex.: Academia Chișinău 1-0 FC Costuleni)

### 2011/12

- Iskra-Stal x Nistru Otaci: placar corrigido para 1-0 (o ogol (e a 1ª matriz da Wikipédia) dão Iskra-Stal 0-0 Nistru Otaci; a RSSSF (mold2012.html, 20ª rodada) dá 1-0, que fecha com as tabelas da Wikipédia e da RSSSF)
- Sfîntul Gheorghe x Iskra-Stal (2011-07-31): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Iskra-Stal x Nistru Otaci: ogol 1-0; Wikipédia 0-0
- Sfîntul Gheorghe não está na temporada seguinte, mas não caiu: 10º, fora da zona de queda: não obteve a licença da Divizia Națională para 2012/13, e o CSCA-Rapid e o Costuleni, os dois da zona, ficaram na liga (Wikipédia en, 2011–12 Moldovan National Division: "CSCA–Rapid Chișinău and FC Costuleni were originally relegated on competitive grounds, but were both spared later after Sfintul Gheorghe Suruceni did not obtain a National Division licence for 2012–13")
- rebaixados (—) diferentes da marca da Wikipédia (Sfîntul Gheorghe)

### 2012/13

- Iskra-Stal x Sheriff Tiraspol (2013-05-03): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dacia Chișinău x Iskra-Stal (2013-05-11): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Iskra-Stal x FC Tiraspol (2013-05-16): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Milsami Orhei x Iskra-Stal (2013-05-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Iskra-Stal x Rapid Ghidighici (2013-05-31): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sheriff Tiraspol x FC Tiraspol (2012-12-02): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- FC Bălți x Rapid Ghidighici (2013-03-03): fica 1-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- Iskra-Stal não está na temporada seguinte, mas não caiu: desistiu no fim da temporada, com os jogos restantes dados por 0-3 contra ele, e não entrou em 2013/14 (RSSSF, mold2013.html: "Iskra-Stal withdrew; all remaining matches awarded 0-3 against them"; "do not enter 2013/14")

### 2013/14

- depois da exclusão do Rapid Ghidighici (11/03/2014), os jogos restantes dele foram dados por 0-3; em 5 pares, o ogol ("DA") e a matriz da Wikipédia põem o W.O. em casas diferentes (fica o do ogol: o jogo não houve, e as tabelas fecham)
- Dinamo-Auto Tiraspol x Speranța Crihana Veche (2013-11-02): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x FC Tiraspol (2014-03-01): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zimbru Chișinău x Rapid Ghidighici (2014-03-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x Veris Chișinău (2014-03-15): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dacia Chișinău x Rapid Ghidighici (2014-03-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x FC Tiraspol (2014-03-30): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sheriff Tiraspol x Rapid Ghidighici (2014-04-04): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x Dinamo-Auto Tiraspol (2014-04-07): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Zimbru Chișinău x Rapid Ghidighici (2014-04-11): DA no ogol; fica 3-0 pela matriz da Wikipédia
- FC Bălți x Rapid Ghidighici (2014-04-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x Academia Chișinău (2014-04-25): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Speranța Crihana Veche x Rapid Ghidighici (2014-05-02): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x Milsami Orhei (2014-05-11): DA no ogol; fica 0-3 pela matriz da Wikipédia
- FC Costuleni x Rapid Ghidighici (2014-05-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Rapid Ghidighici x Veris Chișinău (2014-05-21): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dacia Chișinău x FC Bălți (2013-08-25): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- FC Costuleni x Milsami Orhei (2014-03-14): fica 0-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Academia Chișinău x Rapid Ghidighici: ogol 0-2; Wikipédia 0-2, 3-0
- placar diferente na matriz da Wikipédia — Dinamo-Auto Tiraspol x Rapid Ghidighici: ogol 2-1; Wikipédia 2-1, 3-0
- placar diferente na matriz da Wikipédia — Milsami Orhei x Rapid Ghidighici: ogol 3-1; Wikipédia 3-1, 3-0
- placar diferente na matriz da Wikipédia — FC Tiraspol x Rapid Ghidighici: ogol 1-1; Wikipédia 1-1, 3-0
- placar diferente na matriz da Wikipédia — Veris Chișinău x Rapid Ghidighici: ogol 3-1; Wikipédia 3-1, 3-0
- Rapid Ghidighici não está na temporada seguinte, mas não caiu: excluído da liga em 11/03/2014, com os jogos restantes dados por 0-3 contra ele (RSSSF, mold2014.html: "they were excluded from the league on Mar 11 and all remaining matches are awarded 0-3 losses against them")
- rebaixados (Speranța Crihana Veche) diferentes da marca da Wikipédia (Rapid Ghidighici, Speranța Crihana Veche)

### 2014/15

- resultados anulados, fora do pacote: FC Costuleni (o Costuleni foi expulso em 20/11/2014 e todos os resultados dele foram anulados (RSSSF, mold2015.html: "on Nov 20, Costuleni were expelled from the championship; all their results were annulled"); os jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- resultados anulados, fora do pacote: Veris Chișinău (o Veris foi expulso em 05/12/2014 e todos os resultados dele foram anulados (RSSSF, mold2015.html: "on Dec 5, Veris were expelled from the championship; all their results were annulled"); os jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- Zimbru Chișinău x FC Tiraspol: placar corrigido para 3-1 (o ogol dá Zimbru Chișinău 3-0 FC Tiraspol; a RSSSF (mold2015.html) e a matriz da Wikipédia dão 3-1, que fecha com as tabelas)
- 20 jogos do FC Costuleni no ogol ficam fora do pacote (resultados anulados: FORA_ANULADOS)
- 20 jogos do Veris Chișinău no ogol ficam fora do pacote (resultados anulados: FORA_ANULADOS)
- 36 jogos que o ogol não tem (o calendário dele para em 2015-03-15): entram pela matriz da Wikipédia, 34 com a data e a rodada das rodadas da RSSSF (pelo par e pelo placar); 2 sem data (ex.: Academia Chișinău 1-3 Milsami Orhei)
- FC Tiraspol não está na temporada seguinte, mas não caiu: dissolvido no fim da temporada (RSSSF, mold2015.html: "FC Tiraspol were dissolved at the end of the season")

### 2015/16

- Dacia Chișinău x Petrocub Hîncești (2016-04-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zimbru Chișinău x Dacia Chișinău (2015-08-02): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- Milsami Orhei x FC Bălți (2016-05-25): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas

### 2016/17

- Saksan x FC Bălți: data corrigida para 2016-11-04 (o ogol dá 09/11/2016, o dia do Saksan 2-2 Speranța (14ª rodada); a RSSSF (mold2017.html, 6ª rodada) dá Saxan 1-4 Zaria em 04/11)
- Academia Chișinău não está na temporada seguinte, mas não caiu: desistiu pouco antes do campeonato de transição de 2017 (RSSSF, mold2017.html: "FC Academia and FC Saxan ... withdrew just before the start of the (transitional) 2017 championship")
- Saksan não está na temporada seguinte, mas não caiu: desistiu pouco antes do campeonato de transição de 2017 (RSSSF, mold2017.html: "FC Academia and FC Saxan ... withdrew just before the start of the (transitional) 2017 championship")
- rebaixados (FC Ungheni) diferentes da marca da Wikipédia (FC Ungheni, Saksan)

### 2017

- Dacia Chișinău não está na temporada seguinte, mas não caiu: desistiu antes da temporada de 2018, o que manteve o Dinamo-Auto na liga (RSSSF, mold2017a.html: "as FC Dacia withdrew before the start of the 2018 season, FC Dinamo-Auto remained at the top level")
- Sfîntul Gheorghe x Sheriff Tiraspol 0-3: fica 2017-08-12 (data do transfermarkt e da RSSSF; o ogol dá 13/08/2017; sem a hora do ogol às 18:00)
- Sheriff Tiraspol x Spicul Chișcăreni 5-0: fica 2017-08-20 (data do transfermarkt e da RSSSF; o ogol dá 19/08/2017; sem a hora do ogol às 18:00)
- transfermarkt (tm_2016.html): 90 de 90 jogos com a data do ogol casados pelo par e pelo placar (todos); 2 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2018

- Zimbru Chișinău x FC Bălți (2018-06-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Petrocub Hîncești x Zimbru Chișinău (2018-07-01): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zimbru Chișinău x Speranța Nisporeni (2018-08-25): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dinamo-Auto Tiraspol x Zimbru Chișinău (2018-09-01): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Milsami Orhei x Sheriff Tiraspol 0-1: fica 2018-04-14 (data do transfermarkt e da RSSSF; o ogol dá 18/04/2018; sem a hora do ogol às 15:30)
- transfermarkt (tm_2017.html): 94 de 108 jogos com a data do ogol casados pelo par e pelo placar (ambíguo: 14); 1 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2019

- Speranța Nisporeni x Codru Lozova 1-0: fica 2019-08-17 (data do transfermarkt e da RSSSF; o ogol dá 18/08/2019)
- Codru Lozova x Speranța Nisporeni 0-0: fica 2019-10-20 (data do transfermarkt e da RSSSF; o ogol dá 19/10/2019)
- transfermarkt (tm_2018.html): 100 de 112 jogos com a data do ogol casados pelo par e pelo placar (ambíguo: 11; placar diferente: 1); 2 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2020/21

- Petrocub Hîncești x Codru Lozova: data corrigida para 2020-07-17 (o ogol dá 11/09/2020 (e a 13ª rodada), o dia do Dinamo-Auto 7-0 Codru; a RSSSF (mold2020.html, 4ª rodada) dá Petrocub 7-0 Codru em 17/07; o ogol troca este jogo com o Codru 1-4 Petrocub, da 13ª)
- Petrocub Hîncești x Codru Lozova (2020-07-17): rodada 4, não R13 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 4ª rodada nesta data)
- Codru Lozova x Petrocub Hîncești (2020-10-02): rodada 13, não R4 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF dá a 13ª rodada nesta data)
- Petrocub Hîncești x Speranța Nisporeni (2021-05-16): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Speranța Nisporeni x Dacia Buiucani (2021-05-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Speranța Nisporeni x Codru Lozova (2021-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Sfîntul Gheorghe x Speranța Nisporeni (2021-05-26): ANU no ogol; fica 3-0 pela matriz da Wikipédia
- Dacia Buiucani não está na temporada seguinte, mas não caiu: desistiu para a 2ª divisão em 2021/22 (RSSSF, mold2020.html: "Dacia Buiucani withdrew to the second level for the 2021/22 season")
- Speranța Nisporeni não está na temporada seguinte, mas não caiu: excluído em 21/05/2021, depois de faltar a dois jogos, com os dois restantes dados por 0-3 contra ele (RSSSF, mold2020.html: "Speranța were excluded from the league on May 21 after two no shows")
- rebaixados (Codru Lozova) diferentes da marca da Wikipédia (Dacia Buiucani)
- transfermarkt (tm_2020.html): 164 de 176 jogos com a data do ogol casados pelo par e pelo placar (ambíguo: 12); 0 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2021/22

- 10 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Milsami Orhei x Petrocub Hîncești (2021-07-24, 21:00 no ogol); FC Florești x Sfîntul Gheorghe (2022-03-13, 21:00 no ogol); FC Bălți x FC Florești (2022-03-19, 21:00 no ogol); Petrocub Hîncești x FC Florești (2022-04-03, 21:00 no ogol); FC Florești x Zimbru Chișinău (2022-04-09, 21:00 no ogol); e mais 5
- FC Florești x Sfîntul Gheorghe (2022-03-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- FC Bălți x FC Florești (2022-03-19): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Petrocub Hîncești x FC Florești (2022-04-03): DA no ogol; fica 3-0 pela matriz da Wikipédia
- FC Florești x Zimbru Chișinău (2022-04-09): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dinamo-Auto Tiraspol x FC Florești (2022-04-16): WO no ogol; fica 3-0 pela matriz da Wikipédia
- Sheriff Tiraspol x FC Florești (2022-04-21): WO no ogol; fica 3-0 pela matriz da Wikipédia
- FC Florești x Milsami Orhei (2022-04-29): WO no ogol; fica 0-3 pela matriz da Wikipédia
- Sfîntul Gheorghe x FC Florești (2022-05-07): DA no ogol; fica 3-0 pela matriz da Wikipédia
- FC Florești x FC Bălți (2022-05-14): DA no ogol; fica 0-3 pela matriz da Wikipédia
- FC Florești não está na temporada seguinte, mas não caiu: excluído nas férias de inverno, com 6 pontos a menos por manipulação de resultados, e os jogos restantes dados por 0-3 contra ele (RSSSF, mold2022.html: "Florești were excluded and relegated to Divizia A during the winter break; all remaining matches are awarded 0-3 against them")
- rebaixados (—) diferentes da marca da Wikipédia (FC Florești)
- Milsami Orhei x Petrocub Hîncești 2-1: fica 2021-07-25 (data do transfermarkt e da RSSSF; o ogol dá 24/07/2021)
- transfermarkt (tm_2021.html): 92 de 103 jogos com a data do ogol casados pelo par e pelo placar (ambíguo: 10; mando invertido: 1); 1 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2022/23

- 2 jogos da matriz sem um jogo do ogol com o mesmo par e placar: sem a data do ogol (fica a da RSSSF) (ex.: FC Bălți x Petrocub Hîncești 0-1)
- RSSSF rodada a rodada: 86 de 86 jogos da matriz com a rodada (85 com a data)
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos
- Sfîntul Gheorghe não está na temporada seguinte, mas não caiu: o clube acabou depois da temporada (RSSSF, mold2024.html: "Sfîntul Gheorghe (Suruceni) has ceased to be")
- Dinamo-Auto Tiraspol não está na temporada seguinte, mas não caiu: ficou na Super Liga pelo grupo de acesso (3º, "[SL]"), mas não obteve a licença (RSSSF, mold2024.html: "Dinamo-Auto (Tiraspol) has failed to obtain the Super Liga license")
- transfermarkt (tm_2022.html): 55 de 84 jogos com a data do ogol casados pelo par e pelo placar (mando invertido: 2; placar diferente: 27); 0 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2023/24

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Dacia Buiucani x Milsami Orhei (2024-04-13, 21:00 no ogol)
- RSSSF rodada a rodada: 86 de 86 jogos da matriz com a rodada (86 com a data)
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos
- transfermarkt (tm_2023.html): 56 de 86 jogos com a data do ogol casados pelo par e pelo placar (mando invertido: 1; placar diferente: 29); 0 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2024/25

- 1 jogos da matriz sem um jogo do ogol com o mesmo par e placar: sem a data do ogol (fica a da RSSSF) (ex.: Petrocub Hîncești x FC Florești 3-0)
- RSSSF rodada a rodada: 86 de 86 jogos da matriz com a rodada (86 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sheriff Tiraspol', 'Zimbru Chișinău'])
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos
- transfermarkt (tm_2024.html): 55 de 85 jogos com a data do ogol casados pelo par e pelo placar (mando invertido: 3; placar diferente: 27); 0 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

### 2025/26

- 2 jogos da matriz sem um jogo do ogol com o mesmo par e placar: sem a data do ogol (fica a da RSSSF) (ex.: FC Bălți x Spartanii Sportul 4-1)
- RSSSF rodada a rodada: 114 de 114 jogos da matriz com a rodada (114 com a data)
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos
- transfermarkt (tm_2025.html): 83 de 112 jogos com a data do ogol casados pelo par e pelo placar (mando invertido: 3; placar diferente: 26); 0 com a data do transfermarkt e da RSSSF (datas.data_por_fontes)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_mda.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o Constructorul Chișinău (campeão de 1996/97) com o FC Tiraspol; o Olimpia, o Zaria e o CSF Bălți com o FC Bălți; o Dinamo Bender com o FC Tighina; o Amocom e o Sportul com o Unisport-Auto; o Cristalul com o Spicul Fălești; o Viitorul com o Milsami; o FC Hîncești (2001 a 2003) com o Petrocub; o Haiduc-Sporting de 2000/01 (ligado a "FC Politehnica Chișinău") com o Politehnica UTM; o Victoria Cahul de 1996/97 e 1997/98 (ligado a "CSCA-Rapid Chișinău") e o CSCA-Steaua de 2007/08 com o FC Rapid Ghidighici; o Rapid Ghidighici de 2007/08 (jogos anulados, fora do pacote) com o "FC Rapid Ghidighici (2005–2008)", outro artigo; o Dacia Chișinău e o Dacia Buiucani, artigos diferentes.
- Revisão de 26/12/2026: o Steaua Chișinău de 2004/05 no FC Rapid Ghidighici, o clube de 1950, com as cidades de cada época na observação (D-242, MDA1-002: a Wikipédia ru dá "2003—2005 — «Стяуа» (Кишинёв)" ao clube de 1950, e o Rapid de 2005 só foi fundado em 2005; o link da en redirecionava para ele); o Codru Călărași (1992/93 a 1996/97, que a en redireciona para o ULIM Chișinău) com o nome e a cidade da época no cadastro (MDA1-003); os nomes de época (D-03, MDA1-004) pelo `epocas.py` comum, a partir do nome da tabela da Wikipédia de cada temporada (`NOME_TABELA`; a conferência à mão em `EPOCAS_IGNORAR` e `EPOCAS_GRAFIA`): Olimpia e Zaria Bălți, Constructorul Chișinău, Dinamo Bender, Amocom e Sportul, Victoria Cahul, Steaua, CSCA-Steaua e CSCA-Rapid, Viitorul Orhei e outros.
- Clubes da Transnístria (Sheriff, Tiligul-Tiras, FC Tiraspol, Dinamo-Auto, Iskra-Stal, FC Tighina, Happy End, Energhetic) com o país MDA, como o escopo aprovado, e a observação na coluna `observacao` do clubes.csv.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Dacia Bui", "Sf. Gheorghe", "S.Sportul") entre os clubes da temporada (`nome_rs_curto`), e os que só valem numa temporada em `RSSSF_APELIDOS_T` (o "Rapid" e o "CSCA-Steaua" de 2007/08).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas de 1992 a 1995/96:** o ogol não tem os jogos e a RSSSF só tem tabelas (1992 a 1994/95) ou rodadas sem a data (1995/96); de 1992 a 1994/95, nem as rodadas. Em 1996/97 e 1997/98, só parte das rodadas tem a data (as outras dão os dois dias da rodada, "[Aug 3,4]": sem data, com a nota da D-228).
- **Datas de 2010/11 depois de março de 2011:** o ogol para em 06/03/2011 e a página da RSSSF dessa temporada não tem as rodadas: 91 jogos sem data.
- **Autores dos gols:** a RSSSF não tem os autores de 1992 a 1996/97 nem de 2009/10 a 2021/22; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.
