# Campeonato Bruneano (`bru-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/bru-1/pacote/`, do código `coleta/bru-1/` e do relatório `docs/coleta/bru-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 24, de 1984 a 2025/26; 6 sem jogos.
- **Jogos:** 1398 (1396 com placar); **gols:** 6012; **gols com autor:** 1068 (18%); **cartões:** 181.
- **Clubes:** 43; **artilheiros:** 4 edições com artilheiro (4 linhas, com empates).
- **Classificação final:** 18 edições; **tabelas publicadas guardadas para conferência:** 244 linhas.
- **No banco:** sim; **último commit do pacote:** 47119da1.
- **Observação da competição:** o playoff entre os campeões dos 4 distritos (1984 a 1993, só o campeão), a B-League e a Premier League (2002 a 2011) e a Brunei Super League (2012/13 em diante); 2011, 2020 e 2021 abandonadas, sem campeão

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 24. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira (`bruneichamp.html`, atualizada em 1/10/2026), de 1984 a 2025/26: o playoff entre os campeões dos 4 distritos (1984 a 1993, só com o campeão), a B-League e a Premier League (2002 a 2011) e a Brunei Super League (2012/13 em diante). Títulos: MS ABDB 5, QAF 3, Indera 3, Kota Ranger 2, DPMM 2, Kasuka 2, Brunei Muara 1, Kuala Belait (1988) 1, Muara Stars 1, Wijaya 1. Sem campeão: 2011, 2020 e 2021 (abandonadas).

**Fontes:** RSSSF (`data/coleta/bru-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas de temporada que ela liga; a temporada de cada página sai do título, em `rsssf/paginas.json`); ogol (competição "liga-brunei", id 2872; jogos em 2014, 2017/18, 2018/19, 2020, 2021, 2023, 2024/25 e 2025/26; as edições de 2002 a 2013, 2015 e 2016 estão vazias; a edição de cada temporada em `fontes.OGOL_EDICAO`; `data/coleta/bru-1/ogol/` e `data/cache/ogol-bru-1/`); Wikipédia em inglês (artigos "Brunei Premier League" e "Brunei Super League", as temporadas de 2002 a 2025/26, com a tabela, a matriz de resultados de 2025/26 e os artigos dos clubes em `data/coleta/bru-1/wikipedia/clubes/`).

**Clubes:** 43, todos do Brunei. Nome sem o "FC"/"SC"/"FT", com o nome mais novo do clube; o DPMM com o nome do banco (clube 8796, o mesmo do mas-1 e do sgp-1). Identidade pela regra D-29 a (motivos no `coleta/bru-1/clubes_bru.py`): MS ABDB = Brunei Armed Forces FC = Army = Armed Forces = ABDB (o time das Forças Armadas, campeão de 1984); MS PPDB = MS PDB = Police Forces (2002); Wijaya = Wijaya United; Kota Ranger = Kota Rangers (o campeão de 1987 e 1993, antigo Perkota); Indera = Indera FC = Indera SC; IKLS-MB5 = IKLS (fusão de 2017 com o Mulaut Ban 5, que ficou com a história do IKLS); BSRC = Brunei Shell FC; Kuala Belait FC = Kuala Belait FT (fundado em 2019); Majra United = Majra FC; Panchor Murai = Pancur Murai; Kasuka de 2002 a 2007/08 = o de 2016 em diante ("reformed in 2014"; a FABD conta uma história só). Clubes à parte: Najip I-Team (até 2016) e Bakes (2017/18 em diante: o BAKES FC comprou o Najip em 2017 e jogou duas temporadas com o nome dele, "Najip" e "Najip-Bakes"; a federação, decisão do Guilherme de 24/12/2026); Persatuan AKSE (2003) e AKSE Bersatu (2023 em diante, fusão de 2012 que fez um clube novo); DPMM e DPMM II (o segundo time: "DPMM FC B" em 2020, "DPMM FC II" em 2024/25); Kuala Belait (1988) e Kuala Belait FC; Brunei Muara (1985/86); Tabuan Muda (a seleção sub-21/sub-23, como clube do Brunei).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu fora da tabela e dos jogos (2005/06 o DPMM, 12 jogos e um jogo dado; 2007/08 o Kasuka, 18; 2014 o Majra, 8), na observação da edição; resultados sem placar ("bt", "-", "n/p", "abd") fora dos jogos, na observação; jogo abandonado e completado depois ("[remaining 33']", 2018/19, 2023 e 2024/25) é um jogo só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); jogo repetido ("[replay]") no lugar do abandonado. Jogos: a RSSSF (com a data; o dia com "?", como "[Jul 30?]", fica, com "data incerta (a página: 30/07?)" (D-246); o jogo com só o intervalo ("[Jun 21,22]", "[Jan 19 or 20]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o ano pela temporada, em `ler_rsssf.JANELA`). O mando: o da lista da RSSSF (a liga joga em poucos estádios, e a lista às vezes põe o mesmo clube na frente nos dois jogos do par; a observação da edição diz quais). Classificação: a tabela final da RSSSF (ou a do abandono), com o campeão em cima; em 2002 e 2003, a 2ª fase e depois os eliminados na 1ª, pelos pontos da 1ª fase (grupos do mesmo tamanho), saldo e gols pró (D-263). Pontos por vitória: 3. Artilheiro: o publicado, só com duas fontes que dão o mesmo jogador e o mesmo número (D-75, D-324: a RSSSF, a Wikipédia, o transfermarkt; a soma dos autores só quando cobre 95% dos gols): 2004, 2005/06, 2016 e 2025/26; 2007/08 e 2009/10 fora (o número só pela Wikipédia; a soma cobre 84% e 87%).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (6): 1984, 1985/86, 1987, 1988, 1989, 1993.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 6 | 563 | 96% | 0% | 94% | 0% | 0% | 0% | 30% | 0.0 |
| 2010s | 7 | 486 | 100% | 0% | 91% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 349 | 100% | 97% | 100% | 0% | 0% | 0% | 22% | 0.5 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1984 a 1993:  clubes
- 2002: 16 clubes
- 2003: 20 clubes
- 2004: 10 clubes
- 2005/06: 9 clubes
- 2007/08: 11 clubes
- 2009/10: 10 clubes
- 2011: 9 clubes
- 2012/13: 10 clubes
- 2014: 9 clubes
- 2015 a 2016: 10 clubes
- 2017/18: 11 clubes
- 2018/19: 10 clubes
- 2020: 16 clubes
- 2021: 15 clubes
- 2023: 16 clubes
- 2024/25: 14 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1984 a 1993: 
- 2002 a 2025/26: 3

**Nome oficial:**

- 1984 a 1993: Championship Playoff <ano>
- 2002 a 2005/06: B-League <ano>
- 2007/08 a 2011: Brunei Premier League <ano>
- 2012/13 a 2025/26: Brunei Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1984 a 1993: playoff dos campeões distritais (sem a tabela: só o campeão)
- 2002: primeira fase (2 grupos de 8, turno único), segunda fase (8 clubes, turno único)
- 2003: primeira fase (2 grupos de 10, turno único), segunda fase (10 clubes, turno único)
- 2004: pontos corridos, 10 clubes, turno e returno
- 2005/06: pontos corridos, 9 clubes, turno e returno
- 2007/08: pontos corridos, 11 clubes, turno e returno
- 2009/10: pontos corridos, 10 clubes, turno e returno
- 2011: pontos corridos, 9 clubes, turno único (abandonada: a tabela do abandono)
- 2012/13: pontos corridos, 10 clubes, turno único
- 2014: pontos corridos, 9 clubes, turno e returno
- 2015: pontos corridos, 10 clubes, turno e returno
- 2016: pontos corridos, 10 clubes, turno único (o returno foi cancelado)
- 2017/18: pontos corridos, 11 clubes, turno e returno
- 2018/19: pontos corridos, 10 clubes, turno e returno
- 2020: pontos corridos, 16 clubes, turno único (abandonada: a tabela do abandono)
- 2021: pontos corridos, 15 clubes, turno único (abandonada: a tabela do abandono)
- 2023: pontos corridos, 16 clubes, turno único (o returno não foi jogado)
- 2024/25: pontos corridos, 14 clubes, turno único
- 2025/26: pontos corridos, 12 clubes, turno único

**Fases e grupos de cada edição com mais de uma fase:**

- 2002: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 2003: Primeira fase (grupos, 2 grupos); Segunda fase (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 17 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1984: só o campeão (lista da RSSSF): o playoff entre os campeões dos 4 distritos (Brunei-Muara, Belait, Tutong e Temburong), disputado até 1993; a Wikipédia ("Brunei Premier League") rotula este título 1985 ("Angkatan Bersenjata"), e o rótulo é o da RSSSF (decisão do Guilherme de 23/12/2026); a RSSSF anota "ABDB defeated Belait District 1-0 in the President's Cup final on 2-Sep-84": o título saiu dessa final, que não entra como jogo (a Wikipédia não tem o ano)
- 1985/86: só o campeão (lista da RSSSF); a Wikipédia rotula este título 1986 ("Daerah Brunei"), e o rótulo é o da RSSSF (decisão do Guilherme de 23/12/2026); o Brunei Muara é o representante do distrito de Brunei-Muara, um clube à parte (decisão do Guilherme)
- 1987: só o campeão (lista da RSSSF e Wikipédia): o Kota Ranger, o antigo Perkota
- 1988: só o campeão (lista da RSSSF e Wikipédia): o "Kuala Belait", o representante do distrito de Belait; a Wikipédia o liga ao Kuala Belait FC, fundado em 2019: fica um clube à parte, "Kuala Belait (1988)" (decisão do Guilherme de 23/12/2026)
- 1989: só o campeão (lista da RSSSF e Wikipédia)
- 1993: só o campeão (lista da RSSSF e Wikipédia); o playoff não foi disputado de 1990 a 1992 nem de 1994 a 2001
- 2002: a Proton B-League, a primeira liga nacional: 1ª fase em dois grupos de 8 (turno único; os 4 primeiros para a 2ª fase) e 2ª fase com os 8 (turno único, sem os pontos da 1ª); a RSSSF só tem parte dos resultados ("based on known results"): faltam 9 dos 56 jogos da 1ª fase e 9 dos 28 da 2ª (um deles, a vitória do Army sobre o Kasuka, "by at least 4 goals", sem placar); a classificação dos 8 primeiros é a tabela final da 2ª fase da Pelita Brunei ("Kedudukan Akhir Proton B-League 2002", 6/11/2002, no artigo da Wikipédia), com a mesma ordem do topo que a RSSSF dá (DPMM, Army, Wijaya, "4?." AH United); originalmente o Kiudang Mungkom e o BSRC estavam anunciados, e o Kamudi e o Mengellela entraram no lugar (RSSSF); as tabelas da RSSSF dos grupos e da 2ª fase são "based on known results" e fecham com os jogos conhecidos, com o Army x Kasuka da 2ª fase, que a tabela conta sem os gols ("[*] w/o goals Army vs Kasuka"; desde 02/01/2027 um jogo sem placar, vitória do mandante, regra comum (a)); as tabelas dos grupos da Wikipédia são iguais às da RSSSF; a da 2ª fase (Pelita Brunei) tem os 7 jogos de cada clube, que a RSSSF não tem; sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Kasuka x Bandaran KB (2002-07-14); Pesaka x Mulaut (2002-07-14); MS PPDB x Kasuka (2002-07-30); Mulaut x AH United (2002-07-30); Wijaya x Bandaran KB (2002-07-30); AH United x Pesaka (2002-08-31); MS PPDB x Bandaran KB (2002-08-31); Wijaya x Mulaut (2002-08-31); MS ABDB x Indera (2002-08-28); Jerudong x Pesaka; classificação: os clubes da 2ª fase pela tabela dela, depois os eliminados na 1ª fase pelos pontos dela (grupos do mesmo tamanho), saldo e gols pró; os números de cada linha são os da fase que dá a posição; o artilheiro da lista da Wikipédia (Fadlin Galawat, AH United, 18) fica de fora: fonte única (D-75); 9 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246)
- 2003: 1ª fase em dois grupos de 10 (turno único; os 5 primeiros para a 2ª fase; o Police Forces desistiu antes de começar; Bandaran KB x Lun Bawang não foi jogado) e 2ª fase com os 10 (turno único, sem os pontos da 1ª); a seletiva de abril e maio ("B-League Qualifying Tournament", 8 clubes) fica fora; na 9ª rodada da 2ª fase, "Kota Ranger bt Jerudong" não tem placar ("[*9] w/o goals rd 9": a tabela conta a vitória sem os gols); Wijaya campeão com 25 pontos, 3 à frente do DPMM; a tabela da 2ª fase conta o "Kota Ranger bt Jerudong" da 9ª rodada sem os gols: desde 02/01/2027 o jogo entra sem placar, como vitória do mandante (regra comum (a)), e a tabela dos jogos fecha com a da RSSSF; as três tabelas da Wikipédia são iguais às da RSSSF; sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Indera x Kamudi (2003-07-02) [abd at 0-1 in 5' due to heavy rain]; Lun Bawang x AH United (2003-07-04) [abandoned due to heavy rain]; sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Bandaran KB x Lun Bawang; classificação: os clubes da 2ª fase pela tabela dela, depois os eliminados na 1ª fase pelos pontos dela (grupos do mesmo tamanho), saldo e gols pró; os números de cada linha são os da fase que dá a posição; o artilheiro da lista da Wikipédia (Ajayi Oluseye, DPMM, 28) fica de fora: fonte única (D-75) (a RSSSF só tem os da 1ª fase: 8 Rafael Patron Akakpo, Sabina, e Ajayi Olusey, DPMM); 6 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228); 7 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246)
- 2004: a Premier One, com 10 clubes, turno e returno; a RSSSF anota "[56-17?]" nos gols do AH United e "[35-47?]" nos do Kasuka; o Indera foi à repescagem com o IBM Bukok em abril de 2005 e ficou (fora do pacote); a tabela da RSSSF fecha com os jogos e é igual à da Wikipédia; a RSSSF anota "[56-17?]" no AH United e "[35-47?]" no Kasuka (os gols podem ser outros); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (Kota Ranger x Sengkurong; DPMM x Kota Ranger): o mando desses jogos não é conhecido (a liga joga em poucos estádios); 2 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228); 5 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246)
- 2005/06: a Premier One de maio de 2005 a fevereiro de 2006; o DPMM desistiu depois de 12 jogos para entrar na liga da Malásia ("withdrew due to entering the Malaysian Premier League") e os resultados dele foram anulados (campanha na desistência: 12 jogos, 11-0-1, 56-4, 33 pontos, contando o jogo dado DPMM x Wijaya, "awarded 3-0, later annulled"): os 12 jogos ficam fora da tabela e dos jogos, como no sgp-1 em 2009 e 2020; os outros 6 dele ("n/p") não foram jogados; o Indera ficou na 1ª divisão sem a repescagem (a liga passou a 12 clubes); a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe o DPMM na tabela sem os números; sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): DPMM x MS ABDB (2006-01-08); Jerudong x DPMM (2006-01-17); Kasuka x DPMM (2006-01-19); DPMM x Bandaran KB (2006-01-24); Wijaya x DPMM (2006-01-29); DPMM x Indera (2006-02-05); 12 jogos anulados na RSSSF, fora da tabela e dos jogos: DPMM 6-0 QAF (2005-05-13); AH United 2-0 DPMM (2005-05-18); NBT 0-5 DPMM (2005-06-01); DPMM 9-1 Kasuka (2005-08-14); MS ABDB 0-3 DPMM (2005-06-24); Bandaran KB 0-9 DPMM (2005-07-01); DPMM 3-0 Wijaya (2005-07-08); Indera 0-6 DPMM (2005-07-11); DPMM 5-0 Jerudong (2005-08-06); QAF 1-2 DPMM (2005-08-19); DPMM 7-0 NBT (2005-09-04); DPMM 1-0 AH United (2005-09-11); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 3 par(es) (AH United x Jerudong; Wijaya x Kasuka; MS ABDB x Indera): o mando desses jogos não é conhecido (a liga joga em poucos estádios); correção na página da RSSSF: 8ª rodada: a nota do jogo dado e anulado do DPMM com o Wijaya continua na coluna da direita das duas linhas de baixo (Jerudong 4-3 Bandaran e AH United 3-1 Kasuka); juntada à linha dela; 2 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228)
- 2007/08: a Premier League de novembro de 2007 a agosto de 2008; o Kasuka desistiu (aceito em 2/07/2008) e os 18 jogos dele foram anulados (campanha: 18 jogos, 1-2-15, 15-64, 5 pontos): ficam fora da tabela e dos jogos; a repescagem March United x LLRC foi cancelada (a liga passou a 10 clubes); a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 11 clubes; a Wikipédia põe o Kasuka na tabela sem os números; sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): MS ABDB x Kasuka (2008-07-06) [cancelled as Kasuka withdrew]; Kasuka x Majra United (2008-07-25); BSRC x Kasuka (2008-08-11); Kasuka x Indera (2008-08-18); 18 jogos anulados na RSSSF, fora da tabela e dos jogos: Indera 3-1 Kasuka (2007-11-28); Kasuka 0-3 MS ABDB (2007-12-05); Kasuka 0-2 Sengkurong (2007-12-09); Kasuka 0-0 Wijaya (2008-01-05); Kasuka 3-4 March United (2008-01-08); Majra United 2-0 Kasuka (2008-01-25); Kasuka 1-1 BSRC (2008-01-31); QAF 6-1 Kasuka (2008-02-15); AH United 4-0 Kasuka (2008-02-26); Kasuka 0-5 Jerudong (2008-03-08); Kasuka 2-1 NBT (2008-03-12); Kasuka 1-6 QAF (2008-03-25); Kasuka 0-6 NBT (2008-04-11); Wijaya 6-1 Kasuka (2008-04-22); Kasuka 2-4 AH United (2008-04-27); Sengkurong 4-3 Kasuka (2008-05-06); Jerudong 4-0 Kasuka (2008-05-19); March United 3-0 Kasuka (2008-05-23); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (QAF x Majra United; Wijaya x Jerudong): o mando desses jogos não é conhecido (a liga joga em poucos estádios); correção na página da RSSSF: 16ª rodada, Majra 2-1 Jerudong: o colchete dos autores não fecha antes da data do jogo seguinte ("[May 6]"), que se perderia; correção na página da RSSSF: 22ª rodada, MS ABDB 2-2 QAF: um "l" solto entre o nome e o minuto do autor; artilheiros fora (D-324: o número de uma fonte só): a Wikipédia (Brunei Premier League, "Top scorers") dá Viban Francis Bayong (QAF) e Budiman Jumat (MS ABDB), 18 cada; a RSSSF (brunei08) confirma os dois nomes ("Topscorers (joint): Viban Francis Bayong (QAF FC) and Budiman Jumat (MS ABDB)"), sem o número; a soma dos autores da RSSSF dá 17 e 15, com 384 dos 458 gols com autor (84%, menos de 95%); não há lista oficial; procurado em 02/01/2027 (busca na web: só cópias da Wikipédia)
- 2009/10: a Premier League de maio de 2009 a fevereiro de 2010, da FFBD, com o Brunei suspenso pela FIFA (desde 30/09/2009): conta normalmente, com o QAF campeão (decisão do Guilherme de 23/12/2026); o NBT perdeu a repescagem para o Penjara (fora do pacote); sem placar na RSSSF, fora dos jogos (abandonado, "abd"): NBT x BSRC (2010-02-17) [abandoned at 0-0 in 35' due to floodlight failure]; correção na página da RSSSF: 2ª rodada, QAF 7-1 Wijaya: o ";" que separa os lados está também depois do 3º gol do Viban Francis Bayong; os 7 autores do QAF (Bayong 3, Mardi Mirza, Adie Arsham, Hardyman, Kamarul Ariffin) vêm antes do ";" do gol do Wijaya (Khairul Fitri Abd Wahab 67); artilheiro fora (D-324: uma fonte só): a Wikipédia (Brunei Premier League, "Top scorers") dá Viban Francis Bayong (QAF), 19; a soma dos autores da RSSSF (brunei09, sem lista de artilheiros) também dá 19, o maior, mas cobre 317 dos 364 gols (87%, menos de 95%: não conta como fonte); o artigo da temporada da Wikipédia não tem a lista; procurado em 02/01/2027 (busca na web: nada além da Wikipédia)
- 2011: abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a NFABD, aceita como membro da FIFA, pediu à FFBD (a federação não reconhecida) que terminasse a liga até 27/07/2011, "a logistically impossible date" (RSSSF); a tabela é a do abandono, depois de 9 rodadas do turno único (9 clubes, um de folga por rodada); Wijaya x Indera, adiado, não foi jogado; a tabela da RSSSF fecha com os 35 jogos e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe também o AH United, com 0 jogos (a RSSSF não o cita); sem placar na RSSSF, fora dos jogos (abandonado, "abd"): KKSJ Penjara x QAF (2011-03-20) [abandoned at 1-2 in 62' due to waterlogged pitch]; AM Gunners x KKSJ Penjara (2011-03-16) [abandoned at 1-0 in 30' due to rain]; sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): Wijaya x Indera
- 2012/13: a 1ª Super League, da NFABD, de dezembro de 2012 a março de 2013, em turno único; a temporada 2011/12 foi só a seletiva da nova federação ("DST National Football League 2011/12": 32 clubes em 4 grupos, só com as tabelas na RSSSF) e fica fora (decisão do Guilherme de 23/12/2026); a tabela da Wikipédia dá ao MS PPDB 5-1-3, 24-17, e ao Jerudong 1-3-5, 17-17, como se o MS PPDB 1-2 Jerudong de 26/02/2013 tivesse sido 2-1; a tabela da RSSSF fecha com os jogos dela; fica a RSSSF; sem placar na RSSSF, fora dos jogos (abandonado, "abd"): QAF x Wijaya (2013-01-12) [abandoned at 0-0 in 15' due to floodlight failure]; o artilheiro da lista da Wikipédia (Azwan Ali Rahman, Indera, 17) fica de fora: fonte única (D-75)
- 2014: o Majra desistiu no fim de maio, depois do incidente de 13/05 (o jogo com o MS ABDB, abandonado com 1-3 aos 59' quando um jogador do Majra agrediu o árbitro), e os 8 jogos dele foram anulados (campanha: 8 jogos, 1-2-5, 8-15, 5 pontos): ficam fora da tabela e dos jogos; o ogol tem os 72 jogos, mas com as datas marcadas (54 diferentes, até 105 dias), os dois Indera x MS ABDB com o mando trocado (os mesmos placares) e os placares dos dois QAF x Najip I-Team trocados entre si (ogol: QAF 1-1 Najip na 6ª rodada e Najip 2-1 QAF na 15ª; RSSSF: QAF 1-2 Najip e Najip 1-1 QAF); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia (que põe o Majra com 0 jogos); fica a RSSSF; sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): Jerudong x Majra United (2014-05-02); sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Majra United x MS ABDB (2014-05-13) [abandoned at 1-3 in 59' after Majra player attacked referee]; 8 jogos anulados na RSSSF, fora da tabela e dos jogos: Majra United 3-5 Kilanas (2014-03-22); Wijaya 1-0 Majra United (2014-02-01); MS PPDB 2-0 Majra United (2014-02-08); QAF 1-2 Majra United (2014-03-04); Majra United 1-3 Najip I-Team (2014-03-11); MS ABDB 1-0 Majra United (2014-04-22); Indera 0-0 Majra United (2014-04-15); LLRC 2-2 Majra United (2014-03-31); o artilheiro da lista da Wikipédia (Zulkhairy Razali, Indera, 11) fica de fora: fonte única (D-75)
- 2015: o Tabuan Muda é a seleção sub-23 do Brunei ("Brunei U-23"); "unclear why LLRC FT and QAF FC did not enter" (RSSSF); sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Jerudong x IKLS-MB5 (2015-09-18) [abandoned at 1-0 in 31' due to floodlight failure]; Indera x Tabuan Muda (2015-10-25) [abandoned at 0-0 in 61'; referee incorrectly stopped match when Indera had 8 players left]; a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (Najip I-Team x Indera; Tabuan Muda x Lun Bawang): o mando desses jogos não é conhecido (a liga joga em poucos estádios); o artilheiro da lista da Wikipédia (Hardi Bujang, Jerudong, 18) fica de fora: fonte única (D-75)
- 2016: o returno foi cancelado ("second half of season cancelled due to time constraints"; a NFABD decidiu em setembro): vale a tabela do turno, de 9 jogos; ninguém caiu; o Tabuan Muda é a seleção sub-21; sem placar na RSSSF, fora dos jogos (abandonado, "abd"): MS ABDB x MS PPDB (2016-03-20); Indera x Kasuka (2016-03-27) [abandoned at 0-0 in 43' due to fighting]
- 2017/18: a Super League de abril de 2017 a fevereiro de 2018; o Tabuan Muda é a seleção sub-18; o Bakes jogou como "Najip" (comprou o clube antes da temporada); o ogol dá os 110 placares da RSSSF; o Jerudong 0-5 Tabuan Muda da 8ª rodada está no ogol com o ano errado (20/01/2017; a RSSSF 20/01/2018); o artilheiro da lista da Wikipédia (Abdul Azizi Ali Rahman, MS ABDB, 28) fica de fora: fonte única (D-75)
- 2018/19: a Super League de outubro de 2018 a abril de 2019; o Kota Ranger x MS ABDB de 30/04/2019 foi abandonado com 1-0 no intervalo, por causa dos raios, e não foi completado nem remarcado ("match not completed nor refixtured"): os dois ficam com 17 jogos; o Bakes jogou como "Najip-Bakes"; o ogol dá os 89 placares da RSSSF e, em 55 jogos, a data do primeiro jogo da rodada (1 ou 2 dias antes); ele tem também um Kota Ranger 0-0 MS ABDB em 24/03/2019, e a Wikipédia conta esse jogo como vitória do Kota Ranger (18 jogos para os dois: MS ABDB 15-1-2, 40-13; Kota Ranger 11-2-5, 50-30); a RSSSF diz que o jogo, de 30/04/2019, foi abandonado com 1-0 no intervalo e não foi completado nem remarcado, e a tabela dela (17 jogos para os dois) fecha com os jogos; fica a RSSSF; sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Kota Ranger x MS ABDB (2019-04-30) [abandoned at 1-0 at half-time due to lightning; match not completed nor refixtured]; a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 1 par(es) (Lun Bawang x Kota Ranger): o mando desses jogos não é conhecido (a liga joga em poucos estádios); o artilheiro da lista da Wikipédia (Hanif Aiman Adanan, Kasuka, 16) fica de fora: fonte única (D-75); a lista de campeões do artigo "Brunei Super League" da Wikipédia dá Indera em 2º e Wijaya em 3º; a tabela da RSSSF (e a do artigo da temporada) dá Kasuka e Wijaya: fica a tabela
- 2020: abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou depois de 2 rodadas pela pandemia de covid-19 e foi cancelada em 19/09/2020; a tabela é a do abandono; o Lun Bawang não se inscreveu; o DPMM II é o segundo time do DPMM ("DPMM FC B"); o ogol dá os 16 placares da RSSSF (8 com a data um dia antes) e os outros 224 jogos do calendário como "ANU" (não jogados)
- 2021: abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou em 7/08/2021 pela pandemia de covid-19, depois de 7 rodadas do turno único (15 clubes, um de folga por rodada), e foi abandonada; a tabela é a do abandono; sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Jerudong x Kuala Belait FC; Wijaya x IKLS-MB5; Jerudong x Rimba Star; BSRC x Panchor Murai; DPMM x Kota Ranger; Indera x Setia Perdana; Kasuka x MS ABDB; Bakes x MS PPDB; o artilheiro da lista da Wikipédia (Andrey Varankow, DPMM, 23) fica de fora: fonte única (D-75)
- 2023: a federação previa turno e returno com 16 clubes, mas suspendeu a liga em 14/09/2023 por falta de dinheiro ("lack of funds"), depois de 16 rodadas, e na volta, em 4/11, só completou os jogos adiados: vale a tabela de 16 jogos (turno único); a 17ª rodada foi cancelada; o Kasuka foi campeão invicto; o DPMM voltou à liga de Singapura; a RSSSF numera Wijaya "9." e IKLS-MB5 "8." (21 pontos; o saldo do Wijaya, -8, é melhor que o do IKLS-MB5, -11): a classificação fica na ordem das linhas; o ogol dá os 126 placares jogados da RSSSF; a tabela da Wikipédia não conta os gols dos três 0-3 dados de 17/11/2023 (Kasuka 88-7, IKLS-MB5 28-36, Panchor Murai 14-53) e tem outros gols no Kota Ranger (39-10) e no AKSE Bersatu (47-15); a tabela da RSSSF fecha com os jogos dela; fica a RSSSF; sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Bakes x Setia Perdana (2023-09-15); Kota Ranger x IKLS-MB5 (2023-09-15); Kasuka x BSRC (2023-09-16); Kuala Belait FC x Indera (2023-09-17); MS PPDB x MS ABDB (2023-09-17); Lun Bawang x Wijaya (2023-09-17); Panchor Murai x Jerudong (2023-09-17); Rimba Star x AKSE Bersatu (2023-09-17); o artilheiro da lista da Wikipédia (Leon Sullivan Taylor, Indera, 31) fica de fora: fonte única (D-75)
- 2024/25: a Super League de agosto de 2024 a fevereiro de 2025, em turno único com 14 clubes; o Bakes e o IKLS-MB5 desistiram antes, e o Setia Perdana também ("withdrew or were excluded"); o DPMM II é o segundo time do DPMM, que joga a liga de Singapura; o ogol dá Jerudong 2-3 Kuala Belait FC (20/10/2024; a RSSSF 1-4, que fecha a tabela e a Wikipédia confirma nos gols sofridos do Kuala Belait FC); a tabela da Wikipédia dá um gol a menos ao Kuala Belait FC e ao Wijaya sofrido (o Kuala Belait FC 1-2 Wijaya de 8/12/2024, que a RSSSF e o ogol dão igual); fica a RSSSF; o artilheiro da lista da Wikipédia (Willian dos Santos, Kasuka, 35) fica de fora: fonte única (D-75)
- 2025/26: a Super League de setembro de 2025 a abril de 2026, em turno único com 12 clubes; o AKSE Bersatu, o DPMM II e o Panchor Murai não se inscreveram; os 65 placares da matriz de resultados da Wikipédia batem com os da RSSSF (o MS ABDB 6-0 Wijaya de 18/04/2026 não está na matriz); o ogol tem 6 placares diferentes, todos errados pela matriz (0-0 em três jogos ainda sem o placar quando a página foi lida, MS PPDB 1-0 MS ABDB, Lun Bawang 6-0 Kota Ranger e Lun Bawang 3-6 Hawa, o placar de outro jogo); a tabela da Wikipédia dá 34-15 ao MS ABDB (a RSSSF 34-16, que fecha com os jogos); fica a RSSSF; autores dos gols de 66 jogo(s) (367 gols) e 181 cartões pelas súmulas do transfermarkt (BSL1 2025/26; o calendário dele casa com os 66 jogos da RSSSF, 0 com outro placar)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- MS ABDB: 5
- QAF: 3
- Indera: 3
- Kota Ranger: 2
- DPMM: 2
- Kasuka: 2
- Brunei Muara: 1
- Kuala Belait (1988): 1
- Muara Stars: 1
- Wijaya: 1
- Sem campeão: 2011, 2020, 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1984 | MS ABDB | — |
| 1985/86 | Brunei Muara | — |
| 1987 | Kota Ranger | — |
| 1988 | Kuala Belait (1988) | — |
| 1989 | Muara Stars | — |
| 1993 | Kota Ranger | — |
| 2002 | DPMM | MS ABDB |
| 2003 | Wijaya | DPMM |
| 2004 | DPMM | AH United |
| 2005/06 | QAF | MS ABDB |
| 2007/08 | QAF | MS ABDB |
| 2009/10 | QAF | MS ABDB |
| 2011 | — | — |
| 2012/13 | Indera | MS ABDB |
| 2014 | Indera | MS ABDB |
| 2015 | MS ABDB | Indera |
| 2016 | MS ABDB | Indera |
| 2017/18 | MS ABDB | Kota Ranger |
| 2018/19 | MS ABDB | Kasuka |
| 2020 | — | — |
| 2021 | — | — |
| 2023 | Kasuka | Indera |
| 2024/25 | Kasuka | DPMM II |
| 2025/26 | Indera | Kasuka |

**Rebaixados marcados na classificação:** 20 em 7 edições (só onde a tabela publicada marca a queda); quem mais caiu: Kilanas (2), Bandaran KB (2), Sengkurong (2), Sabina (1), Persatuan AKSE (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bru-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **2005/06 · 1:** «DPMM            awd     Wijaya               [awarded 3-0, later annulled; match
Jerudong        4-3     Bandaran              not played, Wijaya did not have 
AH United       3-1     Kasuka                enough players]» → «DPMM            awd     Wijaya               [awarded 3-0, later annulled; match not played, Wijaya did not have enough players]
Jerudong        4-3     Bandaran
AH United       3-1     Kasuka»: 8ª rodada: a nota do jogo dado e anulado do DPMM com o Wijaya continua na coluna da direita das duas linhas de baixo (Jerudong 4-3 Bandaran e AH United 3-1 Kasuka); juntada à linha dela
- **2007/08 · 1:** «Jasni Nasri 23
[May 6]» → «Jasni Nasri 23]
[May 6]»: 16ª rodada, Majra 2-1 Jerudong: o colchete dos autores não fecha antes da data do jogo seguinte ("[May 6]"), que se perderia
- **2007/08 · 2:** «Suhaime Hj Md Yussof l 87» → «Suhaime Hj Md Yussof 87»: 22ª rodada, MS ABDB 2-2 QAF: um "l" solto entre o nome e o minuto do autor
- **2009/10 · 1:** «Viban Francis Bayong 15, 51, 78; Md Mardi Mirza» → «Viban Francis Bayong 15, 51, 78, Md Mardi Mirza»: 2ª rodada, QAF 7-1 Wijaya: o ";" que separa os lados está também depois do 3º gol do Viban Francis Bayong; os 7 autores do QAF (Bayong 3, Mardi Mirza, Adie Arsham, Hardyman, Kamarul Ariffin) vêm antes do ";" do gol do Wijaya (Khairul Fitri Abd Wahab 67)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 14)

- **2002:** as tabelas da RSSSF dos grupos e da 2ª fase são "based on known results" e fecham com os jogos conhecidos, com o Army x Kasuka da 2ª fase, que a tabela conta sem os gols ("[*] w/o goals Army vs Kasuka"; desde 02/01/2027 um jogo sem placar, vitória do mandante, regra comum (a)); as tabelas dos grupos da Wikipédia são iguais às da RSSSF; a da 2ª fase (Pelita Brunei) tem os 7 jogos de cada clube, que a RSSSF não tem
- **2003:** a tabela da 2ª fase conta o "Kota Ranger bt Jerudong" da 9ª rodada sem os gols: desde 02/01/2027 o jogo entra sem placar, como vitória do mandante (regra comum (a)), e a tabela dos jogos fecha com a da RSSSF; as três tabelas da Wikipédia são iguais às da RSSSF
- **2004:** a tabela da RSSSF fecha com os jogos e é igual à da Wikipédia; a RSSSF anota "[56-17?]" no AH United e "[35-47?]" no Kasuka (os gols podem ser outros)
- **2005/06:** a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe o DPMM na tabela sem os números
- **2007/08:** a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 11 clubes; a Wikipédia põe o Kasuka na tabela sem os números
- **2011:** a tabela da RSSSF fecha com os 35 jogos e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe também o AH United, com 0 jogos (a RSSSF não o cita)
- **2012/13:** a tabela da Wikipédia dá ao MS PPDB 5-1-3, 24-17, e ao Jerudong 1-3-5, 17-17, como se o MS PPDB 1-2 Jerudong de 26/02/2013 tivesse sido 2-1; a tabela da RSSSF fecha com os jogos dela; fica a RSSSF
- **2014:** o ogol tem os 72 jogos, mas com as datas marcadas (54 diferentes, até 105 dias), os dois Indera x MS ABDB com o mando trocado (os mesmos placares) e os placares dos dois QAF x Najip I-Team trocados entre si (ogol: QAF 1-1 Najip na 6ª rodada e Najip 2-1 QAF na 15ª; RSSSF: QAF 1-2 Najip e Najip 1-1 QAF); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia (que põe o Majra com 0 jogos); fica a RSSSF
- **2017/18:** o ogol dá os 110 placares da RSSSF; o Jerudong 0-5 Tabuan Muda da 8ª rodada está no ogol com o ano errado (20/01/2017; a RSSSF 20/01/2018)
- **2018/19:** o ogol dá os 89 placares da RSSSF e, em 55 jogos, a data do primeiro jogo da rodada (1 ou 2 dias antes); ele tem também um Kota Ranger 0-0 MS ABDB em 24/03/2019, e a Wikipédia conta esse jogo como vitória do Kota Ranger (18 jogos para os dois: MS ABDB 15-1-2, 40-13; Kota Ranger 11-2-5, 50-30); a RSSSF diz que o jogo, de 30/04/2019, foi abandonado com 1-0 no intervalo e não foi completado nem remarcado, e a tabela dela (17 jogos para os dois) fecha com os jogos; fica a RSSSF
- **2020:** o ogol dá os 16 placares da RSSSF (8 com a data um dia antes) e os outros 224 jogos do calendário como "ANU" (não jogados)
- **2023:** o ogol dá os 126 placares jogados da RSSSF; a tabela da Wikipédia não conta os gols dos três 0-3 dados de 17/11/2023 (Kasuka 88-7, IKLS-MB5 28-36, Panchor Murai 14-53) e tem outros gols no Kota Ranger (39-10) e no AKSE Bersatu (47-15); a tabela da RSSSF fecha com os jogos dela; fica a RSSSF
- **2024/25:** o ogol dá Jerudong 2-3 Kuala Belait FC (20/10/2024; a RSSSF 1-4, que fecha a tabela e a Wikipédia confirma nos gols sofridos do Kuala Belait FC); a tabela da Wikipédia dá um gol a menos ao Kuala Belait FC e ao Wijaya sofrido (o Kuala Belait FC 1-2 Wijaya de 8/12/2024, que a RSSSF e o ogol dão igual); fica a RSSSF
- **2025/26:** os 65 placares da matriz de resultados da Wikipédia batem com os da RSSSF (o MS ABDB 6-0 Wijaya de 18/04/2026 não está na matriz); o ogol tem 6 placares diferentes, todos errados pela matriz (0-0 em três jogos ainda sem o placar quando a página foi lida, MS PPDB 1-0 MS ABDB, Lun Bawang 6-0 Kota Ranger e Lun Bawang 3-6 Hawa, o placar de outro jogo); a tabela da Wikipédia dá 34-15 ao MS ABDB (a RSSSF 34-16, que fecha com os jogos); fica a RSSSF

### Identidade dos clubes

Regras em `coleta/bru-1/clubes_bru.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga do Brunei: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas da
RSSSF ("[*1] MS PDB were renamed MS PPDB"), os artigos dos clubes na Wikipédia em inglês (data/coleta/bru-1/wikipedia/
clubes/) e o código do clube no ogol. As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela da
Wikipédia pelos números (importar.py).

Os casos:
- MS ABDB = Brunei Armed Forces FC (2002) = Army (jogos de 2002) = Armed Forces (2003) = ABDB (Tutong) (2004, 2005/06)
  = "MS ABDB (Angkata Bersenjata Diraja Brunei)", o campeão de 1984: "ABDB = Angkatan Bersenjata Diraja Brunei (aka
  Armed Forces)" (RSSSF); o artigo da Wikipédia "Royal Brunei Armed Forces Sports Council" é o do mesmo time, e a tabela
  de 2002 da Wikipédia liga "Brunei Armed Forces FC" a ele. É o time das Forças Armadas.
- MS PPDB = MS PDB = PDB = Police Forces (2002) = Police: "MS PDB were renamed MS PPDB" (RSSSF 2021); "The Police Force
  Football Team were a founding member of the 2002 B-League" (Wikipedia, MS PPDB). O time da polícia (Gadong).
- DPMM = DPMM FC = DPMM FC (Jerudong): o clube 8796 do banco (o mesmo nome do mas-1 e do sgp-1). Jogou a liga do Brunei
  de 2002 a 2005/06 (desistiu em 2005/06 ao entrar na liga da Malásia; os jogos foram anulados) e em 2021.
- DPMM II = DPMM FC B (2020) = DPMM B = DPMM FC II (2024/25): o segundo time do DPMM ("established as a junior feeder
  team named Mahkota United" em 2002, Wikipedia, DPMM FC II; o "Makhota FC [junior feeder side of DMPP FC]" da RSSSF
  de 2002). Clube à parte do DPMM, como os times B. O ogol chama os dois de "DPMM FC" (13959): pela temporada.
- Indera = Indera FC = Indera SC: "formerly Kilat FC and Indera Football Association" (Wikipedia), de Kilanas.
- Wijaya = Wijaya United (2002, 2003) = Wijaya FC; "Wiyaya" (2003) é erro de digitação da RSSSF.
- Kota Ranger = Kota Rangers (2002) = "Kota Ranger FC", campeão de 1987 e de 1993: "formerly Perkota" e "having won two
  national championship playoffs ... in 1987 and 1993" (Wikipedia).
- Kasuka: o de 2002 a 2007/08 e o de 2016 em diante são o mesmo clube ("founded in 1993", "Reformation (2014-present)":
  o artigo da Wikipédia conta uma história só, de Kampong Sungai Kedayan). O ogol dá outro código (227139) ao de agora,
  mas não tem os jogos de antes. Confirmado em 24/12/2026 pelo perfil do clube na federação (the-fabd.com/team/kasuka-fc,
  no Web Archive de 10/12/2022): "Kasuka FC was established in 1993 ... remained in Brunei's top flight until the
  2007-08 season. They reformed in 2014 and made their way back into the Brunei Super League in 2016"; a FABD conta uma
  história só (a volta à atividade, sem clube novo). A RSSSF põe "(Tutong)" de 2004 a 2007/08 e "(Brunei-Muara
  district)" em 2002.
- Najip I-Team = Najip FC = Najip (2012/13 a 2016). Bakes (2017/18 em diante; "Najip" em 2017/18 e "Najip-Bakes FC" em
  2018/19) é outro clube: o BAKES FC (fundado em 2005 como PSUT-KHEDN, do Ministério do Interior) comprou o Najip
  ("an offer to purchase Najip FC ... taking on 40% of the players. The acquisition made it possible for BAKES to join
  the Super League"; "the name change was not approved until 2020", Wikipedia, BAKES FC): compra da vaga = outro clube
  (D-29 a). A RSSSF diz só "Najip I-Team were renamed Najip-Bakes" e "Najip-Bakes were renamed Bakes"; o ogol dá outro
  código ao Bakes (258650 contra 98650). A compra foi em 2017, antes de 2017/18: a federação (the-fabd.com/team/
  bakes-fc/, no Web Archive de 07/07/2022) diz que o dono do BAKES "was offered to buy Najip FC ... they voted to buy it
  over", "it paved the way for BAKES FC to enter the Super League ... just before the start of the season. They
  continued to play under the banner of Najip FC for two seasons before BAKES FC was approved last year" (texto de 2021):
  2017/18 e 2018/19 são do Bakes, com o nome Najip (decisão do Guilherme de 24/12/2026).
- IKLS-MB5 = IKLS = IKLS FC: "IKLS were renamed IKLS-MB5" (RSSSF 2020), depois da fusão com o Mulaut Ban 5 FC em 2017 (o
  clube ficou com a história do IKLS, Wikipedia). O Mulaut FC de 2002 e 2003 é outro clube.
- Majra United = Majra FC = Majra (2007/08 a 2014).
- LLRC = LLRC FT = Liang Lumut Recreation Club (Lumut, Belait).
- BSRC = BSRC FT = Brunei Shell FC: "founded in 2004 and originally known as Brunei Shell FT ... renamed as BSRC FT in
  2011" (Wikipedia, BSRC FC), de Panaga, Seria.
- Kuala Belait FC = Kuala Belait FT (2020) = KB: "Kuala Belait FT were renamed Kuala Belait FC" (RSSSF 2021), fundado em
  2019 (Wikipedia). O "Kuala Belait" campeão de 1988 fica à parte, "Kuala Belait (1988)" (decisão do Guilherme de
  23/12/2026: o campeão do distrito de Belait no playoff dos campeões distritais, que a Wikipédia liga sem fonte ao
  Kuala Belait FC, fundado 31 anos depois).
- Brunei Muara, o campeão de 1985/86 ("Daerah Brunei" na Wikipédia): o representante do distrito de Brunei-Muara no
  playoff, clube à parte (decisão do Guilherme de 23/12/2026).
- Muara Stars, o campeão de 1989 ("Muara Stars FC").
- Persatuan AKSE (2003, "AKSE") e AKSE Bersatu (2023 em diante) são clubes diferentes: o AKSE Bersatu "was founded in
  2012 from the merging of two Brunei-Muara district clubs, namely Persatuan AKSE ... and Setia Bersatu" (Wikipedia): a
  fusão fez um clube novo (D-29 a).
- Panchor Murai = Pancur Murai FC ("under the name MPK Pancur Murai", Wikipedia).
- Bandaran KB = Bandaran (Kuala Belait); IBM Bukok = Ikatan Belia Mukim Bukok = Bukok = Bokok = IBM Bokok (Temburong);
  Mengellela = Mengelella; NBT = NBT FC (Berakas); Lun Bawang = "Kun Bawang" (erro de digitação da RSSSF de 2003);
  KKSJ Penjara = Penjara (o time do Departamento de Prisões).
- Tabuan Muda: a seleção sub-21/sub-23 do Brunei (2015 a 2017/18 e 2020), como clube do Brunei (o Harimau Muda da
  Malásia no sgp-1 fez o mesmo).
Nomes de exibição sem o "FC"/"SC"/"FT", com o nome mais novo do clube (o antigo fica no nomes_fonte); o "DPMM" como o
banco.

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (distrito), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a seletiva da B-League de 2003; a seletiva de 2011/12; as repescagens (2004, 2009/10); a 2ª divisão (Premier League/Premier Two/Liga Perdana); as copas (FA Cup, League Cup, Super Cup, Sumbangsih Cup, Piala Juara-Juara, Shaw Shield, as copas de 2002); a final da President's Cup de 1984 (o jogo do título de 1984, na observação).
- **Edições sem jogos:** 6 (1984, 1985/86, 1987, 1988, 1989, 1993).
- **Edições sem jogos** (6): 1984, 1985/86, 1987, 1988, 1989, 1993.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- As tabelas de 2002 são parciais: a fonte que falta é o PDF da Pelita Brunei do semestre (184 MB, no Web Archive), ainda não lido.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bru-1.md`):

- RC5-677 (baixa) D artilheiro x autores (nome) — 2025/26: é o mesmo jogador (o perfil do transfermarkt: "Full name: Pedro Conceição Alves"); com dois nomes, o painel mostra o artilheiro com um nome e os gols com outro | SUGESTÃO: um nome só nos dois arquivos ("Pedro Alves", o d

## 10. Arquivos e comandos

Código em `coleta/bru-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Pesquisa de escopo no ogol, para data/coleta/bru-1/ogol/: |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Brunei para data/coleta/bru-1/rsssf/: a lista de campeões (bruneichamp.html) |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/bru-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga do Brunei. |
| `clubes_bru.py` | Clubes da liga do Brunei: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga do Brunei, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Brunei, já com o nome de exibição dos clubes (clubes_bru.py). |
| `importar.py` | Monta o pacote do Campeonato Bruneano (bru-1) em data/coleta/bru-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Brunei (data/coleta/bru-1/rsssf/, pasta tablesb/ da RSSSF). |
| `parte2.py` | As edições em fases da liga do Brunei: 2002 e 2003 (a B-League, com a 1ª fase em dois grupos e a 2ª fase). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/bru-1.md) a partir do pacote e de data/coleta/bru-1/conferencia_detalhe.json. |
| `transfermarkt.py` | O transfermarkt da liga do Brunei (competição BSL1), para os autores dos gols de 2025/26 (revisão de 02/01/2027, |
| `wiki.py` | Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/bru-1/wikipedia/temporadas/): de 2002 a 2011 |

- Fontes baixadas: `data/coleta/bru-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-bru-1/`.
- Pacote: `data/coleta/bru-1/pacote/`; relatório: `docs/coleta/bru-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bru-1/baixar_ogol.py
python coleta/bru-1/baixar_rsssf.py
python coleta/bru-1/baixar_wikipedia.py
python coleta/bru-1/importar.py
python coleta/bru-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py bru-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

