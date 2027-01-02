# Campeonato Bruneano (1ª divisão) — coleta de dados

Gerado por `python coleta/bru-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bru-1/pacote/`.

**Edições:** 24. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`bruneichamp.html`, atualizada em 1/10/2026), de 1984 a 2025/26: o playoff entre os campeões dos 4 distritos (1984 a
1993, só com o campeão), a B-League e a Premier League (2002 a 2011) e a Brunei Super League (2012/13 em diante).
Títulos: MS ABDB 5, QAF 3, Indera 3, Kota Ranger 2, DPMM 2, Kasuka 2, Brunei Muara 1, Kuala Belait (1988) 1, Muara Stars 1, Wijaya 1. Sem campeão: 2011, 2020 e 2021 (abandonadas).

Decisões do Guilherme (23/12/2026): (1) os rótulos dos anos antigos são os da RSSSF (1984, 1985/86), com o da
Wikipédia (1985, 1986) na observação; (2) a seletiva de 2011/12 ("DST National Football League 2011/12") fica fora,
citada na observação da 2012/13; (3) 2011 (da FFBD, a federação não reconhecida), 2020 (2 rodadas) e 2021 (7 rodadas)
entram sem campeão, com a tabela do abandono; a 2009/10, também da FFBD, conta normalmente (QAF campeão); (4) os
campeões de 1985/86 ("Brunei Muara") e de 1988 ("Kuala Belait") são clubes próprios (os representantes dos distritos),
sem ligar ao Kuala Belait FC atual. Ficam fora os anos sem campeonato (1990 a 1992, 1994 a 2001, 2006/07, 2008/09,
2022) e a 2026/27, em andamento.

O que há em cada período: só o campeão de 1984 a 1993 (6 edições); 2002 e 2003 em fases (1ª fase em dois grupos e 2ª
fase; 2002 só com os resultados conhecidos, e a classificação dos 8 primeiros pela tabela final da Pelita Brunei, no
artigo da Wikipédia); tabela e todos os jogos de 2004 a 2025/26 (16 edições, 3 delas abandonadas). Autores dos gols só
em 2007/08 e 2009/10 (a RSSSF).

**Fora do pacote:** a seletiva da B-League de 2003; a seletiva de 2011/12; as repescagens (2004, 2009/10); a 2ª
divisão (Premier League/Premier Two/Liga Perdana); as copas (FA Cup, League Cup, Super Cup, Sumbangsih Cup, Piala
Juara-Juara, Shaw Shield, as copas de 2002); a final da President's Cup de 1984 (o jogo do título de 1984, na
observação).

**Fontes:** RSSSF (`data/coleta/bru-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas de temporada que ela
liga; a temporada de cada página sai do título, em `rsssf/paginas.json`); ogol (competição "liga-brunei", id 2872;
jogos em 2014, 2017/18, 2018/19, 2020, 2021, 2023, 2024/25 e 2025/26; as edições de 2002 a 2013, 2015 e 2016 estão
vazias; a edição de cada temporada em `fontes.OGOL_EDICAO`; `data/coleta/bru-1/ogol/` e `data/cache/ogol-bru-1/`);
Wikipédia em inglês (artigos "Brunei Premier League" e "Brunei Super League", as temporadas de 2002 a 2025/26, com a
tabela, a matriz de resultados de 2025/26 e os artigos dos clubes em `data/coleta/bru-1/wikipedia/clubes/`).

**Clubes:** 43, todos do Brunei. Nome sem o "FC"/"SC"/"FT", com o nome mais novo do clube; o DPMM com o nome do
banco (clube 8796, o mesmo do mas-1 e do sgp-1). Identidade pela regra D-29 a (motivos no `coleta/bru-1/clubes_bru.py`):
MS ABDB = Brunei Armed Forces FC = Army = Armed Forces = ABDB (o time das Forças Armadas, campeão de 1984); MS PPDB = MS
PDB = Police Forces (2002); Wijaya = Wijaya United; Kota Ranger = Kota Rangers (o campeão de 1987 e 1993, antigo
Perkota); Indera = Indera FC = Indera SC; IKLS-MB5 = IKLS (fusão de 2017 com o Mulaut Ban 5, que ficou com a história
do IKLS); BSRC = Brunei Shell FC; Kuala Belait FC = Kuala Belait FT (fundado em 2019); Majra United = Majra FC;
Panchor Murai = Pancur Murai; Kasuka de 2002 a 2007/08 = o de 2016 em diante ("reformed in 2014"; a FABD conta uma história só). Clubes
à parte: Najip I-Team (até 2016) e Bakes (2017/18 em diante: o BAKES FC comprou o Najip em 2017 e jogou duas
temporadas com o nome dele, "Najip" e "Najip-Bakes"; a federação, decisão do Guilherme de 24/12/2026); Persatuan AKSE (2003) e AKSE Bersatu (2023 em diante, fusão de 2012 que fez um clube novo); DPMM e DPMM II
(o segundo time: "DPMM FC B" em 2020, "DPMM FC II" em 2024/25); Kuala Belait (1988) e Kuala Belait FC; Brunei Muara
(1985/86); Tabuan Muda (a seleção sub-21/sub-23, como clube do Brunei).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu fora da tabela e dos
jogos (2005/06 o DPMM, 12 jogos e um jogo dado; 2007/08 o Kasuka, 18; 2014 o Majra, 8), na observação da edição;
resultados sem placar ("bt", "-", "n/p", "abd") fora dos jogos, na observação; jogo abandonado e completado depois
("[remaining 33']", 2018/19, 2023 e 2024/25) é um jogo só, com o placar final, a data do início e "suspenso em ... e
completado em ..." (D-259); jogo repetido ("[replay]") no lugar do abandonado. Jogos: a RSSSF (com a data; o dia com
"?", como "[Jul 30?]", fica, com "data incerta (a página: 30/07?)" (D-246); o jogo com só o intervalo ("[Jun 21,22]",
"[Jan 19 or 20]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o ano pela temporada, em
`ler_rsssf.JANELA`). O mando: o da lista da RSSSF (a liga joga em poucos estádios, e a lista às vezes põe o mesmo clube
na frente nos dois jogos do par; a observação da edição diz quais). Classificação: a tabela final da RSSSF (ou a do
abandono), com o campeão em cima; em 2002 e 2003, a 2ª fase e depois os eliminados na 1ª, pelos pontos da 1ª fase
(grupos do mesmo tamanho), saldo e gols pró (D-263). Pontos por vitória: 3.
Artilheiro: o publicado, só com duas fontes que dão o mesmo jogador e o mesmo número (D-75, D-324: a RSSSF, a Wikipédia,
o transfermarkt; a soma dos autores só quando cobre 95% dos gols): 2004, 2005/06, 2016 e 2025/26; 2007/08 e 2009/10 fora
(o número só pela Wikipédia; a soma cobre 84% e 87%).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições de tabela única; nas de
fases, a diferença é só o jogo sem placar que a tabela conta); a tabela da RSSSF contra a da Wikipédia; os placares da
RSSSF contra os do ogol (com o mando trocado à parte) e, em 2025/26, contra a matriz da Wikipédia; o pódio contra a
lista do artigo "Brunei Super League".

**Edições sem jogos:** 6 (1984, 1985/86, 1987, 1988, 1989, 1993).

**Resumo:** 1398 jogos, 1068 gols com autor (2007/08: 384, 2009/10: 317, 2025/26: 367); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1984 |  | 0 | 0 | 0 | nenhuma | MS ABDB | — |
| 1985/86 |  | 0 | 0 | 0 | nenhuma | Brunei Muara | — |
| 1987 |  | 0 | 0 | 0 | nenhuma | Kota Ranger | — |
| 1988 |  | 0 | 0 | 0 | nenhuma | Kuala Belait (1988) | — |
| 1989 |  | 0 | 0 | 0 | nenhuma | Muara Stars | — |
| 1993 |  | 0 | 0 | 0 | nenhuma | Kota Ranger | — |
| 2002 | 16 | 67 | 260 | 0 | RSSSF | DPMM | MS ABDB |
| 2003 | 20 | 134 | 523 | 0 | RSSSF | Wijaya | DPMM |
| 2004 | 10 | 90 | 393 | 0 | RSSSF | DPMM | AH United |
| 2005/06 | 9 | 72 | 358 | 0 | RSSSF | QAF | MS ABDB |
| 2007/08 | 11 | 110 | 458 | 384 | RSSSF | QAF | MS ABDB |
| 2009/10 | 10 | 90 | 364 | 317 | RSSSF | QAF | MS ABDB |
| 2011 | 9 | 35 | 147 | 0 | RSSSF | — | — |
| 2012/13 | 10 | 45 | 232 | 0 | RSSSF | Indera | MS ABDB |
| 2014 | 9 | 72 | 296 | 0 | RSSSF | Indera | MS ABDB |
| 2015 | 10 | 90 | 378 | 0 | RSSSF | MS ABDB | Indera |
| 2016 | 10 | 45 | 154 | 0 | RSSSF | MS ABDB | Indera |
| 2017/18 | 11 | 110 | 431 | 0 | RSSSF | MS ABDB | Kota Ranger |
| 2018/19 | 10 | 89 | 356 | 0 | RSSSF | MS ABDB | Kasuka |
| 2020 | 16 | 16 | 65 | 0 | RSSSF | — | — |
| 2021 | 15 | 48 | 238 | 0 | RSSSF | — | — |
| 2023 | 16 | 128 | 521 | 0 | RSSSF | Kasuka | Indera |
| 2024/25 | 14 | 91 | 471 | 0 | RSSSF | Kasuka | DPMM II |
| 2025/26 | 12 | 66 | 367 | 367 | RSSSF | Indera | Kasuka |

## Conferência e observações, edição a edição

### 1984

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF): o playoff entre os campeões dos 4 distritos (Brunei-Muara, Belait, Tutong e Temburong), disputado até 1993; a Wikipédia ("Brunei Premier League") rotula este título 1985 ("Angkatan Bersenjata"), e o rótulo é o da RSSSF (decisão do Guilherme de 23/12/2026); a RSSSF anota "ABDB defeated Belait District 1-0 in the President's Cup final on 2-Sep-84": o título saiu dessa final, que não entra como jogo (a Wikipédia não tem o ano).

### 1985/86

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF); a Wikipédia rotula este título 1986 ("Daerah Brunei"), e o rótulo é o da RSSSF (decisão do Guilherme de 23/12/2026); o Brunei Muara é o representante do distrito de Brunei-Muara, um clube à parte (decisão do Guilherme).

### 1987

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia): o Kota Ranger, o antigo Perkota.

### 1988

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia): o "Kuala Belait", o representante do distrito de Belait; a Wikipédia o liga ao Kuala Belait FC, fundado em 2019: fica um clube à parte, "Kuala Belait (1988)" (decisão do Guilherme de 23/12/2026).

### 1989

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia).

### 1993

- Formato: playoff dos campeões distritais (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia); o playoff não foi disputado de 1990 a 1992 nem de 1994 a 2001.

### 2002

- Formato: primeira fase (2 grupos de 8, turno único), segunda fase (8 clubes, turno único).
- Jogos: RSSSF.
- a Proton B-League, a primeira liga nacional: 1ª fase em dois grupos de 8 (turno único; os 4 primeiros para a 2ª fase) e 2ª fase com os 8 (turno único, sem os pontos da 1ª); a RSSSF só tem parte dos resultados ("based on known results"): faltam 9 dos 56 jogos da 1ª fase e 9 dos 28 da 2ª (um deles, a vitória do Army sobre o Kasuka, "by at least 4 goals", sem placar); a classificação dos 8 primeiros é a tabela final da 2ª fase da Pelita Brunei ("Kedudukan Akhir Proton B-League 2002", 6/11/2002, no artigo da Wikipédia), com a mesma ordem do topo que a RSSSF dá (DPMM, Army, Wijaya, "4?." AH United); originalmente o Kiudang Mungkom e o BSRC estavam anunciados, e o Kamudi e o Mengellela entraram no lugar (RSSSF).
- as tabelas da RSSSF dos grupos e da 2ª fase são "based on known results" e fecham com os jogos conhecidos, com o Army x Kasuka da 2ª fase, que a tabela conta sem os gols ("[*] w/o goals Army vs Kasuka"; desde 02/01/2027 um jogo sem placar, vitória do mandante, regra comum (a)); as tabelas dos grupos da Wikipédia são iguais às da RSSSF; a da 2ª fase (Pelita Brunei) tem os 7 jogos de cada clube, que a RSSSF não tem.
- sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Kasuka x Bandaran KB (2002-07-14); Pesaka x Mulaut (2002-07-14); MS PPDB x Kasuka (2002-07-30); Mulaut x AH United (2002-07-30); Wijaya x Bandaran KB (2002-07-30); AH United x Pesaka (2002-08-31); MS PPDB x Bandaran KB (2002-08-31); Wijaya x Mulaut (2002-08-31); MS ABDB x Indera (2002-08-28); Jerudong x Pesaka.
- classificação: os clubes da 2ª fase pela tabela dela, depois os eliminados na 1ª fase pelos pontos dela (grupos do mesmo tamanho), saldo e gols pró; os números de cada linha são os da fase que dá a posição.
- o artilheiro da lista da Wikipédia (Fadlin Galawat, AH United, 18) fica de fora: fonte única (D-75).
- 9 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246).
- Wikipédia: 17 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Segunda fase, MS ABDB: (7, 5, 1, 1, 14, 7) x (7, 5, 1, 1, 22, 7); tabela RSSSF x Wikipédia, Segunda fase, Kasuka: (6, 3, 0, 3, 11, 9) x (7, 3, 0, 4, 13, 20); tabela RSSSF x Wikipédia, Segunda fase, AH United: (4, 2, 1, 1, 12, 3) x (7, 3, 2, 2, 18, 14); tabela RSSSF x Wikipédia, Segunda fase, Wijaya: (3, 1, 1, 1, 4, 6) x (7, 4, 2, 1, 16, 12); tabela RSSSF x Wikipédia, Segunda fase, Pesaka: (4, 1, 0, 3, 4, 8) x (7, 1, 1, 5, 10, 18); tabela RSSSF x Wikipédia, Segunda fase, Jerudong: (4, 0, 0, 4, 2, 11) x (7, 1, 2, 4, 9, 14); tabela RSSSF x Wikipédia, Segunda fase, Kota Ranger: (5, 0, 0, 5, 4, 21) x (7, 0, 1, 6, 7, 25).

### 2003

- Formato: primeira fase (2 grupos de 10, turno único), segunda fase (10 clubes, turno único).
- Jogos: RSSSF.
- 1ª fase em dois grupos de 10 (turno único; os 5 primeiros para a 2ª fase; o Police Forces desistiu antes de começar; Bandaran KB x Lun Bawang não foi jogado) e 2ª fase com os 10 (turno único, sem os pontos da 1ª); a seletiva de abril e maio ("B-League Qualifying Tournament", 8 clubes) fica fora; na 9ª rodada da 2ª fase, "Kota Ranger bt Jerudong" não tem placar ("[*9] w/o goals rd 9": a tabela conta a vitória sem os gols); Wijaya campeão com 25 pontos, 3 à frente do DPMM.
- a tabela da 2ª fase conta o "Kota Ranger bt Jerudong" da 9ª rodada sem os gols: desde 02/01/2027 o jogo entra sem placar, como vitória do mandante (regra comum (a)), e a tabela dos jogos fecha com a da RSSSF; as três tabelas da Wikipédia são iguais às da RSSSF.
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Indera x Kamudi (2003-07-02) [abd at 0-1 in 5' due to heavy rain]; Lun Bawang x AH United (2003-07-04) [abandoned due to heavy rain].
- sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Bandaran KB x Lun Bawang.
- classificação: os clubes da 2ª fase pela tabela dela, depois os eliminados na 1ª fase pelos pontos dela (grupos do mesmo tamanho), saldo e gols pró; os números de cada linha são os da fase que dá a posição.
- o artilheiro da lista da Wikipédia (Ajayi Oluseye, DPMM, 28) fica de fora: fonte única (D-75) (a RSSSF só tem os da 1ª fase: 8 Rafael Patron Akakpo, Sabina, e Ajayi Olusey, DPMM).
- 6 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228).
- 7 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246).
- Wikipédia: 30 linhas da tabela iguais às da RSSSF.

### 2004

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a Premier One, com 10 clubes, turno e returno; a RSSSF anota "[56-17?]" nos gols do AH United e "[35-47?]" nos do Kasuka; o Indera foi à repescagem com o IBM Bukok em abril de 2005 e ficou (fora do pacote).
- a tabela da RSSSF fecha com os jogos e é igual à da Wikipédia; a RSSSF anota "[56-17?]" no AH United e "[35-47?]" no Kasuka (os gols podem ser outros).
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (Kota Ranger x Sengkurong; DPMM x Kota Ranger): o mando desses jogos não é conhecido (a liga joga em poucos estádios).
- 2 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228).
- 5 jogo(s) com o dia marcado como incerto na RSSSF ("[Jul 30?]"): fica o dia, com a nota (D-246).
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Artilheiro: Ajayi Oluseye (DPMM), 30.

### 2005/06

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- a Premier One de maio de 2005 a fevereiro de 2006; o DPMM desistiu depois de 12 jogos para entrar na liga da Malásia ("withdrew due to entering the Malaysian Premier League") e os resultados dele foram anulados (campanha na desistência: 12 jogos, 11-0-1, 56-4, 33 pontos, contando o jogo dado DPMM x Wijaya, "awarded 3-0, later annulled"): os 12 jogos ficam fora da tabela e dos jogos, como no sgp-1 em 2009 e 2020; os outros 6 dele ("n/p") não foram jogados; o Indera ficou na 1ª divisão sem a repescagem (a liga passou a 12 clubes).
- a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe o DPMM na tabela sem os números.
- sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): DPMM x MS ABDB (2006-01-08); Jerudong x DPMM (2006-01-17); Kasuka x DPMM (2006-01-19); DPMM x Bandaran KB (2006-01-24); Wijaya x DPMM (2006-01-29); DPMM x Indera (2006-02-05).
- 12 jogos anulados na RSSSF, fora da tabela e dos jogos: DPMM 6-0 QAF (2005-05-13); AH United 2-0 DPMM (2005-05-18); NBT 0-5 DPMM (2005-06-01); DPMM 9-1 Kasuka (2005-08-14); MS ABDB 0-3 DPMM (2005-06-24); Bandaran KB 0-9 DPMM (2005-07-01); DPMM 3-0 Wijaya (2005-07-08); Indera 0-6 DPMM (2005-07-11); DPMM 5-0 Jerudong (2005-08-06); QAF 1-2 DPMM (2005-08-19); DPMM 7-0 NBT (2005-09-04); DPMM 1-0 AH United (2005-09-11).
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 3 par(es) (AH United x Jerudong; Wijaya x Kasuka; MS ABDB x Indera): o mando desses jogos não é conhecido (a liga joga em poucos estádios).
- correção na página da RSSSF: 8ª rodada: a nota do jogo dado e anulado do DPMM com o Wijaya continua na coluna da direita das duas linhas de baixo (Jerudong 4-3 Bandaran e AH United 3-1 Kasuka); juntada à linha dela.
- 2 jogo(s) com só o intervalo de datas na RSSSF ("[Jun 21,22]"): sem data, com a nota "data entre ..." (D-228).
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela da Wikipédia com DPMM (sem os números), fora da tabela da RSSSF.
- Artilheiro: Viban Francis Bayong (QAF), 33.

### 2007/08

- Formato: pontos corridos, 11 clubes, turno e returno.
- Jogos: RSSSF.
- a Premier League de novembro de 2007 a agosto de 2008; o Kasuka desistiu (aceito em 2/07/2008) e os 18 jogos dele foram anulados (campanha: 18 jogos, 1-2-15, 15-64, 5 pontos): ficam fora da tabela e dos jogos; a repescagem March United x LLRC foi cancelada (a liga passou a 10 clubes).
- a tabela da RSSSF fecha com os jogos (sem os anulados) e é igual à da Wikipédia nos 11 clubes; a Wikipédia põe o Kasuka na tabela sem os números.
- sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): MS ABDB x Kasuka (2008-07-06) [cancelled as Kasuka withdrew]; Kasuka x Majra United (2008-07-25); BSRC x Kasuka (2008-08-11); Kasuka x Indera (2008-08-18).
- 18 jogos anulados na RSSSF, fora da tabela e dos jogos: Indera 3-1 Kasuka (2007-11-28); Kasuka 0-3 MS ABDB (2007-12-05); Kasuka 0-2 Sengkurong (2007-12-09); Kasuka 0-0 Wijaya (2008-01-05); Kasuka 3-4 March United (2008-01-08); Majra United 2-0 Kasuka (2008-01-25); Kasuka 1-1 BSRC (2008-01-31); QAF 6-1 Kasuka (2008-02-15); AH United 4-0 Kasuka (2008-02-26); Kasuka 0-5 Jerudong (2008-03-08); Kasuka 2-1 NBT (2008-03-12); Kasuka 1-6 QAF (2008-03-25); Kasuka 0-6 NBT (2008-04-11); Wijaya 6-1 Kasuka (2008-04-22); Kasuka 2-4 AH United (2008-04-27); Sengkurong 4-3 Kasuka (2008-05-06); Jerudong 4-0 Kasuka (2008-05-19); March United 3-0 Kasuka (2008-05-23).
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (QAF x Majra United; Wijaya x Jerudong): o mando desses jogos não é conhecido (a liga joga em poucos estádios).
- correção na página da RSSSF: 16ª rodada, Majra 2-1 Jerudong: o colchete dos autores não fecha antes da data do jogo seguinte ("[May 6]"), que se perderia.
- correção na página da RSSSF: 22ª rodada, MS ABDB 2-2 QAF: um "l" solto entre o nome e o minuto do autor.
- artilheiros fora (D-324: o número de uma fonte só): a Wikipédia (Brunei Premier League, "Top scorers") dá Viban Francis Bayong (QAF) e Budiman Jumat (MS ABDB), 18 cada; a RSSSF (brunei08) confirma os dois nomes ("Topscorers (joint): Viban Francis Bayong (QAF FC) and Budiman Jumat (MS ABDB)"), sem o número; a soma dos autores da RSSSF dá 17 e 15, com 384 dos 458 gols com autor (84%, menos de 95%); não há lista oficial; procurado em 02/01/2027 (busca na web: só cópias da Wikipédia).
- Wikipédia: 11 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela da Wikipédia com Kasuka (sem os números), fora da tabela da RSSSF.

### 2009/10

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a Premier League de maio de 2009 a fevereiro de 2010, da FFBD, com o Brunei suspenso pela FIFA (desde 30/09/2009): conta normalmente, com o QAF campeão (decisão do Guilherme de 23/12/2026); o NBT perdeu a repescagem para o Penjara (fora do pacote).
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): NBT x BSRC (2010-02-17) [abandoned at 0-0 in 35' due to floodlight failure].
- correção na página da RSSSF: 2ª rodada, QAF 7-1 Wijaya: o ";" que separa os lados está também depois do 3º gol do Viban Francis Bayong; os 7 autores do QAF (Bayong 3, Mardi Mirza, Adie Arsham, Hardyman, Kamarul Ariffin) vêm antes do ";" do gol do Wijaya (Khairul Fitri Abd Wahab 67).
- artilheiro fora (D-324: uma fonte só): a Wikipédia (Brunei Premier League, "Top scorers") dá Viban Francis Bayong (QAF), 19; a soma dos autores da RSSSF (brunei09, sem lista de artilheiros) também dá 19, o maior, mas cobre 317 dos 364 gols (87%, menos de 95%: não conta como fonte); o artigo da temporada da Wikipédia não tem a lista; procurado em 02/01/2027 (busca na web: nada além da Wikipédia).
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2011

- Formato: pontos corridos, 9 clubes, turno único (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a NFABD, aceita como membro da FIFA, pediu à FFBD (a federação não reconhecida) que terminasse a liga até 27/07/2011, "a logistically impossible date" (RSSSF); a tabela é a do abandono, depois de 9 rodadas do turno único (9 clubes, um de folga por rodada); Wijaya x Indera, adiado, não foi jogado.
- a tabela da RSSSF fecha com os 35 jogos e é igual à da Wikipédia nos 9 clubes; a Wikipédia põe também o AH United, com 0 jogos (a RSSSF não o cita).
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): KKSJ Penjara x QAF (2011-03-20) [abandoned at 1-2 in 62' due to waterlogged pitch]; AM Gunners x KKSJ Penjara (2011-03-16) [abandoned at 1-0 in 30' due to rain].
- sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): Wijaya x Indera.
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela da Wikipédia com AH United (0 jogos), fora da tabela da RSSSF.

### 2012/13

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- a 1ª Super League, da NFABD, de dezembro de 2012 a março de 2013, em turno único; a temporada 2011/12 foi só a seletiva da nova federação ("DST National Football League 2011/12": 32 clubes em 4 grupos, só com as tabelas na RSSSF) e fica fora (decisão do Guilherme de 23/12/2026).
- a tabela da Wikipédia dá ao MS PPDB 5-1-3, 24-17, e ao Jerudong 1-3-5, 17-17, como se o MS PPDB 1-2 Jerudong de 26/02/2013 tivesse sido 2-1; a tabela da RSSSF fecha com os jogos dela; fica a RSSSF.
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): QAF x Wijaya (2013-01-12) [abandoned at 0-0 in 15' due to floodlight failure].
- o artilheiro da lista da Wikipédia (Azwan Ali Rahman, Indera, 17) fica de fora: fonte única (D-75).
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, MS PPDB: (9, 4, 1, 4, 23, 18) x (9, 5, 1, 3, 24, 17); tabela RSSSF x Wikipédia, Jerudong: (9, 2, 3, 4, 18, 16) x (9, 1, 3, 5, 17, 17).

### 2014

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- o Majra desistiu no fim de maio, depois do incidente de 13/05 (o jogo com o MS ABDB, abandonado com 1-3 aos 59' quando um jogador do Majra agrediu o árbitro), e os 8 jogos dele foram anulados (campanha: 8 jogos, 1-2-5, 8-15, 5 pontos): ficam fora da tabela e dos jogos.
- o ogol tem os 72 jogos, mas com as datas marcadas (54 diferentes, até 105 dias), os dois Indera x MS ABDB com o mando trocado (os mesmos placares) e os placares dos dois QAF x Najip I-Team trocados entre si (ogol: QAF 1-1 Najip na 6ª rodada e Najip 2-1 QAF na 15ª; RSSSF: QAF 1-2 Najip e Najip 1-1 QAF); a tabela da RSSSF fecha com os jogos dela e é igual à da Wikipédia (que põe o Majra com 0 jogos); fica a RSSSF.
- sem placar na RSSSF, fora dos jogos (não jogado, "n/p"): Jerudong x Majra United (2014-05-02).
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Majra United x MS ABDB (2014-05-13) [abandoned at 1-3 in 59' after Majra player attacked referee].
- 8 jogos anulados na RSSSF, fora da tabela e dos jogos: Majra United 3-5 Kilanas (2014-03-22); Wijaya 1-0 Majra United (2014-02-01); MS PPDB 2-0 Majra United (2014-02-08); QAF 1-2 Majra United (2014-03-04); Majra United 1-3 Najip I-Team (2014-03-11); MS ABDB 1-0 Majra United (2014-04-22); Indera 0-0 Majra United (2014-04-15); LLRC 2-2 Majra United (2014-03-31).
- o artilheiro da lista da Wikipédia (Zulkhairy Razali, Indera, 11) fica de fora: fonte única (D-75).
- ogol: 72 jogos com placar; 68 placares iguais, 2 diferentes, 2 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 54 datas diferentes.
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.
- Diferenças: 2014-05-10 QAF 1-2 Najip I-Team (ogol 1-1); 2014-05-06 Najip I-Team 1-1 QAF (ogol 2-1); tabela da Wikipédia com Majra United (0 jogos), fora da tabela da RSSSF.

### 2015

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o Tabuan Muda é a seleção sub-23 do Brunei ("Brunei U-23"); "unclear why LLRC FT and QAF FC did not enter" (RSSSF).
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Jerudong x IKLS-MB5 (2015-09-18) [abandoned at 1-0 in 31' due to floodlight failure]; Indera x Tabuan Muda (2015-10-25) [abandoned at 0-0 in 61'; referee incorrectly stopped match when Indera had 8 players left].
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 2 par(es) (Najip I-Team x Indera; Tabuan Muda x Lun Bawang): o mando desses jogos não é conhecido (a liga joga em poucos estádios).
- o artilheiro da lista da Wikipédia (Hardi Bujang, Jerudong, 18) fica de fora: fonte única (D-75).
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2016

- Formato: pontos corridos, 10 clubes, turno único (o returno foi cancelado).
- Jogos: RSSSF.
- o returno foi cancelado ("second half of season cancelled due to time constraints"; a NFABD decidiu em setembro): vale a tabela do turno, de 9 jogos; ninguém caiu; o Tabuan Muda é a seleção sub-21.
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): MS ABDB x MS PPDB (2016-03-20); Indera x Kasuka (2016-03-27) [abandoned at 0-0 in 43' due to fighting].
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Artilheiro: Abdul Azizi Ali Rahman (MS ABDB), 8.

### 2017/18

- Formato: pontos corridos, 11 clubes, turno e returno.
- Jogos: RSSSF.
- a Super League de abril de 2017 a fevereiro de 2018; o Tabuan Muda é a seleção sub-18; o Bakes jogou como "Najip" (comprou o clube antes da temporada).
- o ogol dá os 110 placares da RSSSF; o Jerudong 0-5 Tabuan Muda da 8ª rodada está no ogol com o ano errado (20/01/2017; a RSSSF 20/01/2018).
- o artilheiro da lista da Wikipédia (Abdul Azizi Ali Rahman, MS ABDB, 28) fica de fora: fonte única (D-75).
- ogol: 110 jogos com placar; 109 placares iguais, 0 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol, 1 só no ogol; 0 datas diferentes.
- Wikipédia: 11 linhas da tabela iguais às da RSSSF.
- Diferenças: só no ogol: 2017-01-20 Jerudong 0-5 Tabuan Muda.

### 2018/19

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a Super League de outubro de 2018 a abril de 2019; o Kota Ranger x MS ABDB de 30/04/2019 foi abandonado com 1-0 no intervalo, por causa dos raios, e não foi completado nem remarcado ("match not completed nor refixtured"): os dois ficam com 17 jogos; o Bakes jogou como "Najip-Bakes".
- o ogol dá os 89 placares da RSSSF e, em 55 jogos, a data do primeiro jogo da rodada (1 ou 2 dias antes); ele tem também um Kota Ranger 0-0 MS ABDB em 24/03/2019, e a Wikipédia conta esse jogo como vitória do Kota Ranger (18 jogos para os dois: MS ABDB 15-1-2, 40-13; Kota Ranger 11-2-5, 50-30); a RSSSF diz que o jogo, de 30/04/2019, foi abandonado com 1-0 no intervalo e não foi completado nem remarcado, e a tabela dela (17 jogos para os dois) fecha com os jogos; fica a RSSSF.
- sem placar na RSSSF, fora dos jogos (abandonado, "abd"): Kota Ranger x MS ABDB (2019-04-30) [abandoned at 1-0 at half-time due to lightning; match not completed nor refixtured].
- a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 1 par(es) (Lun Bawang x Kota Ranger): o mando desses jogos não é conhecido (a liga joga em poucos estádios).
- o artilheiro da lista da Wikipédia (Hanif Aiman Adanan, Kasuka, 16) fica de fora: fonte única (D-75).
- a lista de campeões do artigo "Brunei Super League" da Wikipédia dá Indera em 2º e Wijaya em 3º; a tabela da RSSSF (e a do artigo da temporada) dá Kasuka e Wijaya: fica a tabela.
- ogol: 90 jogos com placar; 89 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 1 só no ogol; 55 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Diferenças: só no ogol: 2019-03-24 Kota Ranger 0-0 MS ABDB; tabela RSSSF x Wikipédia, MS ABDB: (17, 15, 1, 1, 40, 12) x (18, 15, 1, 2, 40, 13); tabela RSSSF x Wikipédia, Kota Ranger: (17, 10, 2, 5, 49, 30) x (18, 11, 2, 5, 50, 30); pódio da lista da Wikipédia MS ABDB / Indera / Wijaya x tabela MS ABDB / Kasuka / Wijaya.

### 2020

- Formato: pontos corridos, 16 clubes, turno único (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou depois de 2 rodadas pela pandemia de covid-19 e foi cancelada em 19/09/2020; a tabela é a do abandono; o Lun Bawang não se inscreveu; o DPMM II é o segundo time do DPMM ("DPMM FC B").
- o ogol dá os 16 placares da RSSSF (8 com a data um dia antes) e os outros 224 jogos do calendário como "ANU" (não jogados).
- ogol: 16 jogos com placar; 16 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 8 datas diferentes.
- Wikipédia: 16 linhas da tabela iguais às da RSSSF.

### 2021

- Formato: pontos corridos, 15 clubes, turno único (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- abandonada, sem campeão (decisão do Guilherme de 23/12/2026): a liga parou em 7/08/2021 pela pandemia de covid-19, depois de 7 rodadas do turno único (15 clubes, um de folga por rodada), e foi abandonada; a tabela é a do abandono.
- sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Jerudong x Kuala Belait FC; Wijaya x IKLS-MB5; Jerudong x Rimba Star; BSRC x Panchor Murai; DPMM x Kota Ranger; Indera x Setia Perdana; Kasuka x MS ABDB; Bakes x MS PPDB.
- o artilheiro da lista da Wikipédia (Andrey Varankow, DPMM, 23) fica de fora: fonte única (D-75).
- ogol: 48 jogos com placar; 48 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 0 datas diferentes.
- Wikipédia: 15 linhas da tabela iguais às da RSSSF.

### 2023

- Formato: pontos corridos, 16 clubes, turno único (o returno não foi jogado).
- Jogos: RSSSF.
- a federação previa turno e returno com 16 clubes, mas suspendeu a liga em 14/09/2023 por falta de dinheiro ("lack of funds"), depois de 16 rodadas, e na volta, em 4/11, só completou os jogos adiados: vale a tabela de 16 jogos (turno único); a 17ª rodada foi cancelada; o Kasuka foi campeão invicto; o DPMM voltou à liga de Singapura; a RSSSF numera Wijaya "9." e IKLS-MB5 "8." (21 pontos; o saldo do Wijaya, -8, é melhor que o do IKLS-MB5, -11): a classificação fica na ordem das linhas.
- o ogol dá os 126 placares jogados da RSSSF; a tabela da Wikipédia não conta os gols dos três 0-3 dados de 17/11/2023 (Kasuka 88-7, IKLS-MB5 28-36, Panchor Murai 14-53) e tem outros gols no Kota Ranger (39-10) e no AKSE Bersatu (47-15); a tabela da RSSSF fecha com os jogos dela; fica a RSSSF.
- sem placar na RSSSF, fora dos jogos (sem resultado, "-"): Bakes x Setia Perdana (2023-09-15); Kota Ranger x IKLS-MB5 (2023-09-15); Kasuka x BSRC (2023-09-16); Kuala Belait FC x Indera (2023-09-17); MS PPDB x MS ABDB (2023-09-17); Lun Bawang x Wijaya (2023-09-17); Panchor Murai x Jerudong (2023-09-17); Rimba Star x AKSE Bersatu (2023-09-17).
- o artilheiro da lista da Wikipédia (Leon Sullivan Taylor, Indera, 31) fica de fora: fonte única (D-75).
- ogol: 128 jogos com placar; 126 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 3 datas diferentes.
- Wikipédia: 11 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Kasuka: (16, 16, 0, 0, 91, 7) x (16, 16, 0, 0, 88, 7); tabela RSSSF x Wikipédia, Kota Ranger: (16, 13, 2, 1, 44, 11) x (16, 13, 2, 1, 39, 10); tabela RSSSF x Wikipédia, AKSE Bersatu: (16, 10, 2, 4, 49, 18) x (16, 10, 2, 4, 47, 15); tabela RSSSF x Wikipédia, IKLS-MB5: (16, 6, 3, 7, 28, 39) x (16, 6, 3, 7, 28, 36); tabela RSSSF x Wikipédia, Panchor Murai: (16, 3, 1, 12, 14, 56) x (16, 3, 1, 12, 14, 53).

### 2024/25

- Formato: pontos corridos, 14 clubes, turno único.
- Jogos: RSSSF.
- a Super League de agosto de 2024 a fevereiro de 2025, em turno único com 14 clubes; o Bakes e o IKLS-MB5 desistiram antes, e o Setia Perdana também ("withdrew or were excluded"); o DPMM II é o segundo time do DPMM, que joga a liga de Singapura.
- o ogol dá Jerudong 2-3 Kuala Belait FC (20/10/2024; a RSSSF 1-4, que fecha a tabela e a Wikipédia confirma nos gols sofridos do Kuala Belait FC); a tabela da Wikipédia dá um gol a menos ao Kuala Belait FC e ao Wijaya sofrido (o Kuala Belait FC 1-2 Wijaya de 8/12/2024, que a RSSSF e o ogol dão igual); fica a RSSSF.
- o artilheiro da lista da Wikipédia (Willian dos Santos, Kasuka, 35) fica de fora: fonte única (D-75).
- ogol: 91 jogos com placar; 90 placares iguais, 1 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 3 datas diferentes.
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Diferenças: 2024-10-20 Jerudong 1-4 Kuala Belait FC (ogol 2-3); tabela RSSSF x Wikipédia, Wijaya: (13, 6, 1, 6, 32, 39) x (13, 6, 1, 6, 32, 38); tabela RSSSF x Wikipédia, Kuala Belait FC: (13, 3, 1, 9, 21, 36) x (13, 3, 1, 9, 20, 36).

### 2025/26

- Formato: pontos corridos, 12 clubes, turno único.
- Jogos: RSSSF.
- a Super League de setembro de 2025 a abril de 2026, em turno único com 12 clubes; o AKSE Bersatu, o DPMM II e o Panchor Murai não se inscreveram.
- os 65 placares da matriz de resultados da Wikipédia batem com os da RSSSF (o MS ABDB 6-0 Wijaya de 18/04/2026 não está na matriz); o ogol tem 6 placares diferentes, todos errados pela matriz (0-0 em três jogos ainda sem o placar quando a página foi lida, MS PPDB 1-0 MS ABDB, Lun Bawang 6-0 Kota Ranger e Lun Bawang 3-6 Hawa, o placar de outro jogo); a tabela da Wikipédia dá 34-15 ao MS ABDB (a RSSSF 34-16, que fecha com os jogos); fica a RSSSF.
- autores dos gols de 66 jogo(s) (367 gols) e 181 cartões pelas súmulas do transfermarkt (BSL1 2025/26; o calendário dele casa com os 66 jogos da RSSSF, 0 com outro placar).
- ogol: 66 jogos com placar; 60 placares iguais, 6 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol, 0 só no ogol; 17 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Matriz de resultados da Wikipédia: 65 placares iguais aos da RSSSF.
- Diferenças: 2025-12-10 Jerudong 1-6 Kasuka (ogol 0-0); 2026-01-23 MS PPDB 0-0 MS ABDB (ogol 1-0); 2026-01-25 Wijaya 1-5 Kota Ranger (ogol 0-0); 2026-01-25 Hawa 0-1 Jerudong (ogol 0-0); 2026-04-12 Lun Bawang 3-6 Kota Ranger (ogol 6-0); 2026-04-19 Lun Bawang 4-2 Hawa (ogol 3-6); tabela RSSSF x Wikipédia, MS ABDB: (11, 5, 3, 3, 34, 16) x (11, 5, 3, 3, 34, 15); 2026-04-18 MS ABDB 6-0 Wijaya fora da matriz da Wikipédia.
- Artilheiro: Pedro Alves (Kasuka), 22.
