# Campeonato Cambojano (1ª divisão) — coleta de dados

Gerado por `python coleta/cam-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/cam-1/pacote/`.

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1982 a 2025/26, as 41 edições da
contagem de títulos da RSSSF; as antigas só com o campeão onde não há mais nada; fora 1965, que a RSSSF lista mas não
conta, e 2026/27, em andamento). Campeão e vice: a lista da RSSSF (`cambodchamp.html`). Títulos: Phnom Penh Crown 8, Preah Khan Reach Svay Rieng 5, Boeung Ket 4, Ministry of Commerce 3, Royal Cambodian Armed Forces 3, Nagaworld 3, Ministry of Transports 2, Department of Municipal Constructions 2, Civil Aviation 2, Body Guards Club 2, Royal Dolphins 2, Khemara Keila 2, Ministry of Health 1, Kampong Cham 1, MOI Kompong Dewa 1.

**Fora do pacote:** 1965; os anos sem liga (2001 "not held", 2003 e 2004 "not played"; a Wikipédia dá 2004 ao Naga
Corp, mas a página da RSSSF de 2004 diz que a liga foi cancelada e só houve a CFF Cup, um mata-mata de 40 clubes); a
Hun Sen Cup, a League Cup, a Super Cup, a Charity Cup, a Second League / League 2, a Division A1/A2 e a repescagem de
acesso.

**Formatos:**
- 1982 a 1999 e 2002: só o campeão (nenhuma fonte tem tabela ou jogos);
- 2000, 2005, 2006, 2009, 2010, 2012, 2013, 2015 e 2017: primeira fase em pontos corridos e playoff dos 4 primeiros
  (semifinais, 3º lugar e final; 2015 em ida e volta; 2017 em escada); o campeão é o da final;
- 2007, 2008, 2011, 2014, 2016, 2018 e 2019: tabela única;
- 2020, 2021, 2024/25 e 2025/26: fase regular e depois os grupos do título e do rebaixamento, com os pontos da fase
  regular; 2022 e 2023/24: fase regular em três turnos e um Top-4 com os pontos acumulados.

**Fontes:** RSSSF (`data/coleta/cam-1/rsssf/`, pasta `tablesc/`: uma página por temporada de 2000 em diante, menos
2001; tabela e jogos com a data; autores em 2005 e de 2007 a 2010); ogol (competição "liga-camboja", jogos de 2010 em
diante, `data/coleta/cam-1/ogol/` e `data/cache/ogol-cam-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela
e, de 2016 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/cam-1/wikipedia/`). Conferidos em
26/12/2026 (`coleta/cam-1/conferir_sw_gsa.py`): o Soccerway (desde 2010, os ~105 últimos jogos de cada temporada) e o
globalsportsarchive (os jogos de 2009 em diante; 2006 a 2008 sem jogos): não decidem o mando de 2009, 2011 e 2014 (o de
2009 copia a RSSSF; os de 2011 e 2014 dão o mando do ogol) e corrigem a data de Phnom Penh Crown 3-3 Nagaworld de 2011
(04/09, não 04/08).

**Clubes:** 53, todos do Camboja. Nome atual, sem o patrocinador ("Tiffy Army", "Metfone") e sem o "FC";
"Military Police de Phnom Penh" (o nome já é de um clube de Uganda) e "Royal Navy (Camboja)" (o "Royal Navy" é o do de
Auckland no banco). Identidade pela regra D-29 a, pelos artigos dos
clubes na Wikipédia e pelas notas da RSSSF (motivos no `coleta/cam-1/clubes_cam.py`): Phnom Penh Crown = Samart United
= Hello United = Phnom Penh United = Phnom Penh Empire; Nagaworld = Naga Corp; Royal Cambodian Armed Forces = Ministry
of Defense (campeão de 1985, 1986 e 1993; a RSSSF conta à parte) = Kang Yothipoi Khemara Phumin = National Defense
Ministry = Tiffy Army; Preah Khan Reach Svay Rieng = Preah Khan Reach = Royal Sword = Svay Rieng (mudou para Svay Rieng
em 2013); Boeung Ket = Boeung Ket Rubber Field = Boeung Ket Angkor; MOI Kompong Dewa = Nokorbal Cheat (National Police,
campeão de 2000) = National Police Commissary = Ministry of Interior FA; Angkor Tiger = TriAsia Phnom Penh = Cambodian
Tiger (mudou para Siem Reap em 2017); Khemara Keila = Khemara/Khemera; Wat Phnom = Spark; Post Tel = Intry Kraham Post;
Western Phnom Penh = Western University; Asia Euro United = Asia Euro University; Kampong Cham (2019) = Kampong Cham
Province (campeão de 1988; a confirmar). Separados: Prey Veng Province (2000) ≠ Prey Veng (2020); Khmer Empire ≠ Phnom
Penh Crown; Red Eagle ≠ Royal Cambodian Armed Forces; Military Police de Phnom Penh ≠ MOI Kompong Dewa; Wat Phnom ≠
Chhlam Samuth (confirmado em 26/12/2026). Os campeões de
1982 a 1999 com nome de ministério ou de órgão (Ministry of Commerce, Ministry of Health, Ministry of Transports,
Department of Municipal Constructions, Civil Aviation, Body Guards Club, Royal Dolphins) ficam com um cadastro cada.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora
(o jogo de novo entra); data em intervalo ("[Jul 9-12]", "Round 6 [Jul 16,17]") fica vazia, com "data entre ..." na
observação (D-228: 42 jogos, 2005 7, 2006 14, 2008 21). Jogos: a RSSSF; o ogol em 2011 e na primeira fase de
2012 (a RSSSF só tem a tabela), e para conferir. Correções com prova em `coleta/cam-1/explicacoes.py`. Classificação: a
tabela final da RSSSF, com o campeão em cima; nas de playoff, a final, o 3º lugar, os semifinalistas (pela posição na
primeira fase) e depois a primeira fase, com os números da primeira fase; nas acumuladas, as tabelas finais dos grupos
e o resto da fase regular. Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela e, com a nota da prova,
o que a tabela não marca (2011 pela Wikipédia en e a temporada seguinte; 2019 pela nota da RSSSF); quem caiu e ficou pela
desistência de outro fica rebaixado, com a nota (D-269; explicacoes.REBAIXADO_NOTA, 30/12/2026); o salvo pela ampliação
da liga fica sem a marca, com a nota (D-319: 2013 e 2016). Resultado sem placar ("bt", "lt", "drw", 2008: 11 jogos):
vit_m, vit_v ou emp, sem gols (código comum a). Os 4 jogos dados ao adversário do Moha Garuda, que desistiu em 2008
(a página não os lista, só a nota): "awd" 0-3, sem data, no mando contrário ao do outro jogo do par (RC5-652); com eles
a tabela final de 2008 fecha. Grafias do mesmo jogador no mesmo clube e temporada (só espaço e ponto): uma só (D-313;
explicacoes.GRAFIA). Artilheiro: o
publicado, só onde duas fontes dão o mesmo nome e os mesmos gols (D-75: RSSSF ou transfermarkt com a Wikipédia en; 2005,
2009, 2014, 2024/25 e 2025/26; explicacoes.ARTILHEIRO_FONTE); a soma dos gols com autor não chega a 95% em nenhuma.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol (o mesmo jogo com o mando trocado no ogol conta à parte) e contra a matriz da Wikipédia.

**Edições sem jogos:** 19 (1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2002).

**Resumo:** 2234 jogos, 682 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1982 |  | 0 | 0 | 0 | nenhuma | Ministry of Commerce | — |
| 1983 |  | 0 | 0 | 0 | nenhuma | Ministry of Commerce | — |
| 1984 |  | 0 | 0 | 0 | nenhuma | Ministry of Commerce | — |
| 1985 |  | 0 | 0 | 0 | nenhuma | Royal Cambodian Armed Forces | — |
| 1986 |  | 0 | 0 | 0 | nenhuma | Royal Cambodian Armed Forces | — |
| 1987 |  | 0 | 0 | 0 | nenhuma | Ministry of Health | — |
| 1988 |  | 0 | 0 | 0 | nenhuma | Kampong Cham | — |
| 1989 |  | 0 | 0 | 0 | nenhuma | Ministry of Transports | — |
| 1990 |  | 0 | 0 | 0 | nenhuma | Ministry of Transports | — |
| 1991 |  | 0 | 0 | 0 | nenhuma | Department of Municipal Constructions | — |
| 1992 |  | 0 | 0 | 0 | nenhuma | Department of Municipal Constructions | — |
| 1993 |  | 0 | 0 | 0 | nenhuma | Royal Cambodian Armed Forces | — |
| 1994 |  | 0 | 0 | 0 | nenhuma | Civil Aviation | — |
| 1995 |  | 0 | 0 | 0 | nenhuma | Civil Aviation | — |
| 1996 |  | 0 | 0 | 0 | nenhuma | Body Guards Club | — |
| 1997 |  | 0 | 0 | 0 | nenhuma | Body Guards Club | — |
| 1998 |  | 0 | 0 | 0 | nenhuma | Royal Dolphins | — |
| 1999 |  | 0 | 0 | 0 | nenhuma | Royal Dolphins | — |
| 2000 | 10 | 4 | 14 | 0 | RSSSF | MOI Kompong Dewa | Keila Rith |
| 2002 |  | 0 | 0 | 0 | nenhuma | Phnom Penh Crown | — |
| 2005 | 10 | 30 | 163 | 6 | RSSSF | Khemara Keila | Phnom Penh Crown |
| 2006 | 10 | 22 | 113 | 0 | RSSSF | Khemara Keila | Phnom Penh Crown |
| 2007 | 8 | 24 | 146 | 81 | RSSSF | Nagaworld | Khemara Keila |
| 2008 | 10 | 90 | 281 | 221 | RSSSF | Phnom Penh Crown | Royal Cambodian Armed Forces |
| 2009 | 10 | 94 | 321 | 296 | RSSSF | Nagaworld | Khemara Keila |
| 2010 | 10 | 94 | 419 | 78 | RSSSF | Phnom Penh Crown | Preah Khan Reach Svay Rieng |
| 2011 | 10 | 90 | 360 | 0 | ogol | Phnom Penh Crown | Nagaworld |
| 2012 | 10 | 94 | 354 | 0 | ogol (primeira fase) e RSSSF (playoff) | Boeung Ket | Nagaworld |
| 2013 | 10 | 94 | 337 | 0 | RSSSF | Preah Khan Reach Svay Rieng | Boeung Ket |
| 2014 | 12 | 132 | 426 | 0 | RSSSF | Phnom Penh Crown | Boeung Ket |
| 2015 | 12 | 140 | 574 | 0 | RSSSF | Phnom Penh Crown | Nagaworld |
| 2016 | 10 | 90 | 337 | 0 | RSSSF | Boeung Ket | Royal Cambodian Armed Forces |
| 2017 | 12 | 135 | 524 | 0 | RSSSF | Boeung Ket | Royal Cambodian Armed Forces |
| 2018 | 12 | 132 | 495 | 0 | RSSSF | Nagaworld | Boeung Ket |
| 2019 | 14 | 182 | 799 | 0 | RSSSF | Preah Khan Reach Svay Rieng | Visakha |
| 2020 | 13 | 114 | 436 | 0 | RSSSF | Boeung Ket | Preah Khan Reach Svay Rieng |
| 2021 | 13 | 116 | 425 | 0 | RSSSF | Phnom Penh Crown | Preah Khan Reach Svay Rieng |
| 2022 | 8 | 96 | 348 | 0 | RSSSF | Phnom Penh Crown | Visakha |
| 2023/24 | 10 | 141 | 512 | 0 | RSSSF | Preah Khan Reach Svay Rieng | Phnom Penh Crown |
| 2024/25 | 11 | 160 | 582 | 0 | RSSSF | Preah Khan Reach Svay Rieng | Phnom Penh Crown |
| 2025/26 | 11 | 160 | 509 | 0 | RSSSF | Preah Khan Reach Svay Rieng | Phnom Penh Crown |

## Conferência e observações, edição a edição

### 1982

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1983

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1984

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1985

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1986

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1987

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1988

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1989

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1990

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1991

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1992

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1993

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1994

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1995

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1996

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1997

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1998

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1999

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 2000

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros (a primeira fase sem jogos: só a tabela).
- Jogos: RSSSF.
- 10 clubes, com os nomes em khmer na RSSSF (Nokorbal Cheat = National Police, Kang Yothipoi Khemara Phumin = Royal Cambodian Armed Forces, Sala Vekvoeun Yothes = Military Training School, Nokorbal Krung Phnom Penh = Phnom Penh Police, Kangtorp Choeung Tek = Navy); os 4 primeiros no playoff; a RSSSF não tem os jogos da primeira fase ("NB: total goal difference -3": a tabela não fecha no saldo).
- primeira fase: sem os jogos (a RSSSF só tem a tabela).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).

### 2002

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 2005

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem só o topo da tabela depois da 17ª rodada (sem os gols; do 3º ao 5º, só os pontos) e parte dos jogos; os 4 primeiros no playoff; Siem Reap Province e Kandal Province rebaixados.
- a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 5 pares (a página tem parte dos jogos e não diz o mando): fica como na RSSSF.
- primeira fase: 26 jogos na RSSSF (a página não tem os outros).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- 7 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228).
- Artilheiro: Hok Sochivorn (Phnom Penh Crown), 22.

### 2006

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros (jogos incompletos).
- Jogos: RSSSF.
- a liga parou em abril e voltou em 2 de setembro ("a power struggle within the CFA which led to a temporary suspension by the AFC") e foi encurtada para 9 rodadas, em vez de 18; a RSSSF tem os jogos e a tabela das 4 primeiras rodadas e a ordem dos 4 primeiros no fim ("Top Final Table"); semifinais e final.
- classificação: campeão e vice pela final, os eliminados do playoff pela posição na primeira fase, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff); sem os números (a tabela da RSSSF é a da 4ª rodada; a ordem do topo pela "Top Final Table" e a do resto pela tabela da 4ª rodada).
- 14 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228).

### 2007

- Formato: pontos corridos, 8 clubes (jogos incompletos).
- Jogos: RSSSF.
- tabela única em turno e returno (8 clubes, 14 rodadas); a RSSSF tem a tabela final só com os jogos, o saldo e os pontos e parte dos jogos ("Phnom Penh Emp. 13-0 Baksey Chamkrong", com os autores de 14 gols: "14-0?"; "Baksey Chamkrong 0-10 Army", com 11 autores: "0-11?").
- liga: 24 jogos na RSSSF, de 56 (a página não tem os outros).

### 2008

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a RSSSF tem 75 dos 90 jogos com placar e 11 só com o resultado ("bt", "lt", "drw"), que entram com o resultado e sem gols (código comum a, 02/01/2027: vit_m, vit_v, emp; alguns placares sem o hífen, "12" é 1-2) e a tabela final com os gols dos jogos conhecidos ("[*i] missing goals i matches"; o saldo real entre parênteses); o Moha Garuda desistiu e os 4 jogos que faltavam viraram derrotas por 0-3 (não estão na lista: entram como jogos dados, 0-3, sem data, no mando contrário ao do outro jogo do par; RC5-652); Build Bright University = Build Bright United, Royal Cambodian Armed Forces = National Defense Ministry, Intry Kraham Post = Post-Tel.
- a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 20 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2008 não têm): fica como na RSSSF, e o mando desses jogos não é confiável.
- 11 jogo(s) da RSSSF sem placar ("bt", "lt", "drw": a página diz só o resultado), com o resultado e sem gols.
- 4 jogo(s) que a página não lista, dados pela desistência (nota da RSSSF), sem data.
- 21 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228).

### 2009

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros.
- Jogos: RSSSF.
- a lista da RSSSF dá o mesmo clube como mandante nos dois turnos em 33 dos 45 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2009 não têm): fica como na RSSSF, e o mando não é confiável; o globalsportsarchive (conferido em 26/12/2026) dá os mesmos 90 jogos, com o mesmo mando e a mesma data (cópia da RSSSF: não decide).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- Artilheiro: Justine Uch Prince (Wat Phnom), 21.

### 2010

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros.
- Jogos: RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- ogol: 93 placares iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 10 clubes.
- Jogos: ogol.
- o ogol (a única fonte com os jogos) dá o mesmo clube como mandante nos dois turnos em 20 dos 45 pares; a Wikipédia de 2011 não tem a matriz de resultados: fica como no ogol, e o mando não é confiável; o Soccerway e o globalsportsarchive (conferidos em 26/12/2026) dão os mesmos 90 jogos com o mesmo mando (os mesmos 20 pares repetidos): não decidem.
- Phnom Penh Crown x Nagaworld (2011-08-04): corrigido: data 04/09/2011 (o ogol dá 04/08): é a 18ª rodada, a última, de 31/08 a 04/09, no próprio ogol; o Soccerway (rodada 17, 04/09 às 15h) e o globalsportsarchive (rodada 18, 04/09) dão 04/09, com o mesmo placar (3-3); em 04/08 o Phnom Penh Crown jogaria 2 dias antes do jogo de 06/08 (pendências de fonte, 26/12/2026).

### 2012

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros.
- Jogos: ogol (primeira fase) e RSSSF (playoff).
- o ogol dá Preah Khan Reach 4-3 Police Commissary na disputa do 3º lugar e a RSSSF e a Wikipédia, 4-2: fica o da RSSSF; a final no ogol vem com o mando trocado (Nagaworld 1-3 Boeung Ket, como na Wikipédia).
- jogos da primeira fase pelo ogol (a RSSSF só tem a tabela); o playoff pela RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- ogol: 2 placares iguais, 1 diferentes.
- ogol (mando trocado): 1 placares iguais, 0 diferentes.
- Diferenças: 2012-09-15 Boeung Ket 3-1 Nagaworld (mando trocado no ogol: Nagaworld 1-3 Boeung Ket); 2012-09-12 Preah Khan Reach Svay Rieng 4-2 MOI Kompong Dewa (ogol 4-3).

### 2013

- Formato: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros.
- Jogos: RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- ogol: 92 placares iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o ogol dá 37 jogos com o mando trocado (o mesmo placar, invertido, no mesmo dia); a Wikipédia de 2014 não tem a matriz de resultados: fica o mando da RSSSF. O Soccerway (105 jogos, só o fim da temporada) e o globalsportsarchive (os 132) dão o mando do ogol (22 e 32 jogos trocados; conferidos em 26/12/2026); o Soccerway copia a base do ogol (em 2010 os dois chamam o Wat Phnom de "Chhlam Sakmut"), e os dois repetem o mandante em 7 e 9 pares; na RSSSF (com os 6 jogos do ogol) só 1 par repete: fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 6 jogo(s) com o mando do ogol (a RSSSF dá o mesmo mandante nos dois jogos do par).
- ogol: 101 placares iguais, 0 diferentes.
- ogol (mando trocado): 31 placares iguais, 0 diferentes.
- Diferenças: 2014-02-01 Angkor Tiger 2-1 Boeung Ket (mando trocado no ogol: Boeung Ket 1-2 Angkor Tiger); 2014-02-01 Kirivong Sok Sen Chey 0-0 Nagaworld (mando trocado no ogol: Nagaworld 0-0 Kirivong Sok Sen Chey); 2014-02-01 Albirex Niigata Phnom Penh 2-6 Preah Khan Reach Svay Rieng (mando trocado no ogol: Preah Khan Reach Svay Rieng 6-2 Albirex Niigata Phnom Penh); 2014-02-02 Royal Cambodian Armed Forces 1-1 Phnom Penh Crown (mando trocado no ogol: Phnom Penh Crown 1-1 Royal Cambodian Armed Forces); 2014-02-02 MOI Kompong Dewa 1-1 Build Bright United (mando trocado no ogol: Build Bright United 1-1 MOI Kompong Dewa); 2014-02-08 Nagaworld 5-0 Build Bright United (mando trocado no ogol: Build Bright United 0-5 Nagaworld); 2014-02-08 Angkor Tiger 8-1 Albirex Niigata Phnom Penh (mando trocado no ogol: Albirex Niigata Phnom Penh 1-8 Angkor Tiger); 2014-02-22 Kirivong Sok Sen Chey 1-1 Asia Euro United (mando trocado no ogol: Asia Euro United 1-1 Kirivong Sok Sen Chey); 2014-02-22 Phnom Penh Crown 1-3 Boeung Ket (mando trocado no ogol: Boeung Ket 3-1 Phnom Penh Crown); 2014-02-23 Nagaworld 2-0 Albirex Niigata Phnom Penh (mando trocado no ogol: Albirex Niigata Phnom Penh 0-2 Nagaworld); 2014-04-06 Royal Cambodian Armed Forces 1-7 Boeung Ket (mando trocado no ogol: Boeung Ket 7-1 Royal Cambodian Armed Forces); 2014-05-21 Preah Khan Reach Svay Rieng 3-3 Phnom Penh Crown (mando trocado no ogol: Phnom Penh Crown 3-3 Preah Khan Reach Svay Rieng); 2014-05-10 Albirex Niigata Phnom Penh 0-3 Build Bright United (mando trocado no ogol: Build Bright United 3-0 Albirex Niigata Phnom Penh); 2014-05-10 Angkor Tiger 1-0 Kirivong Sok Sen Chey (mando trocado no ogol: Kirivong Sok Sen Chey 0-1 Angkor Tiger); 2014-05-10 Royal Cambodian Armed Forces 2-0 MOI Kompong Dewa (mando trocado no ogol: MOI Kompong Dewa 0-2 Royal Cambodian Armed Forces); 2014-05-10 Western Phnom Penh 0-1 Phnom Penh Crown (mando trocado no ogol: Phnom Penh Crown 1-0 Western Phnom Penh); 2014-05-11 Asia Euro United 1-1 Nagaworld (mando trocado no ogol: Nagaworld 1-1 Asia Euro United); 2014-06-04 Boeung Ket 2-1 Preah Khan Reach Svay Rieng (mando trocado no ogol: Preah Khan Reach Svay Rieng 1-2 Boeung Ket); 2014-05-17 MOI Kompong Dewa 5-0 Kirivong Sok Sen Chey (mando trocado no ogol: Kirivong Sok Sen Chey 0-5 MOI Kompong Dewa); 2014-05-17 Angkor Tiger 0-1 Build Bright United (mando trocado no ogol: Build Bright United 1-0 Angkor Tiger); 2014-05-18 Royal Cambodian Armed Forces 2-1 Nagaworld (mando trocado no ogol: Nagaworld 1-2 Royal Cambodian Armed Forces); 2014-05-24 Boeung Ket 2-1 Angkor Tiger (mando trocado no ogol: Angkor Tiger 1-2 Boeung Ket); 2014-05-25 Phnom Penh Crown 2-1 Royal Cambodian Armed Forces (mando trocado no ogol: Royal Cambodian Armed Forces 1-2 Phnom Penh Crown); 2014-05-25 Build Bright United 0-1 MOI Kompong Dewa (mando trocado no ogol: MOI Kompong Dewa 1-0 Build Bright United); 2014-06-11 Preah Khan Reach Svay Rieng 3-0 Albirex Niigata Phnom Penh (mando trocado no ogol: Albirex Niigata Phnom Penh 0-3 Preah Khan Reach Svay Rieng); 2014-05-31 Albirex Niigata Phnom Penh 1-1 Angkor Tiger (mando trocado no ogol: Angkor Tiger 1-1 Albirex Niigata Phnom Penh); 2014-06-11 Build Bright United 1-1 Nagaworld (mando trocado no ogol: Nagaworld 1-1 Build Bright United); 2014-06-14 Kirivong Sok Sen Chey 1-4 Angkor Tiger (mando trocado no ogol: Angkor Tiger 4-1 Kirivong Sok Sen Chey); 2014-06-15 Preah Khan Reach Svay Rieng 2-1 Boeung Ket (mando trocado no ogol: Boeung Ket 1-2 Preah Khan Reach Svay Rieng); 2014-06-15 Nagaworld 3-1 Asia Euro United (mando trocado no ogol: Asia Euro United 1-3 Nagaworld); 2014-07-27 Boeung Ket 1-2 Phnom Penh Crown (mando trocado no ogol: Phnom Penh Crown 2-1 Boeung Ket).
- Artilheiro: Dzarma Bata (Preah Khan Reach Svay Rieng), 23.

### 2015

- Formato: primeira fase em pontos corridos (12 clubes) e playoff dos 4 primeiros em ida e volta.
- Jogos: RSSSF.
- a tabela da Wikipédia tem 1 ou 2 gols de diferença em 4 clubes; a da RSSSF fecha com os jogos dela, e o ogol dá os mesmos 140 placares: fica a RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- ogol: 140 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Phnom Penh Crown: 22 16-3-3 77-24 x 22 16-3-3 76-23; tabela RSSSF x Wikipédia, Preah Khan Reach Svay Rieng: 22 10-5-7 52-44 x 22 10-5-7 51-44; tabela RSSSF x Wikipédia, MOI Kompong Dewa: 22 10-5-7 32-27 x 22 10-5-7 31-26; tabela RSSSF x Wikipédia, CMAC United: 22 4-5-13 29-63 x 22 4-5-13 29-61.

### 2016

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 15 gols pró ao Asia Euro United, e a matriz de resultados dela, 16, como a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 89 placares iguais, 0 diferentes.
- ogol (mando trocado): 1 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- Diferenças: 2016-07-24 Royal Cambodian Armed Forces 6-2 Western Phnom Penh (mando trocado no ogol: Western Phnom Penh 2-6 Royal Cambodian Armed Forces); tabela RSSSF x Wikipédia, Asia Euro United: 18 1-3-14 16-51 x 18 1-3-14 15-51.

### 2017

- Formato: primeira fase em pontos corridos (12 clubes) e playoff dos 4 primeiros em escada (1ª rodada 3º x 4º, semifinal com o 2º, final com o 1º).
- Jogos: RSSSF.
- playoff em escada: na 1ª rodada o 3º (Nagaworld) e o 4º (National Defense Ministry); o vencedor contra o 2º na semifinal e depois contra o 1º na final.
- a matriz de resultados da Wikipédia diverge em 7 jogos (um deles com o placar invertido, Kirivong Sok Sen Chey 1-6 Angkor Tiger) e a tabela dela, em 5 clubes; a RSSSF e o ogol dão os mesmos 135 placares e a tabela da RSSSF fecha com eles: fica a RSSSF.
- classificação: campeão e vice pela final, os eliminados do playoff pela posição na primeira fase, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff).
- ogol: 135 placares iguais, 0 diferentes.
- Wikipédia: 125 placares iguais, 7 diferentes.
- Diferenças: 2017-03-19 Angkor Tiger 0-0 Nagaworld (Wikipédia 2-1); 2017-04-01 Royal Cambodian Armed Forces 6-1 CMAC United (Wikipédia 6-0); 2017-04-02 Angkor Tiger 2-2 Phnom Penh Crown (Wikipédia 1-1); 2017-04-23 Kirivong Sok Sen Chey 1-6 Angkor Tiger (Wikipédia 6-1); 2017-10-27 CMAC United 0-7 Royal Cambodian Armed Forces (Wikipédia 0-6); 2017-11-19 Royal Cambodian Armed Forces 5-3 Kirivong Sok Sen Chey (Wikipédia 2-1); 2017-12-03 Kirivong Sok Sen Chey 0-2 CMAC United (Wikipédia 3-0); tabela RSSSF x Wikipédia, Royal Cambodian Armed Forces: 22 13-3-6 55-28 x 22 13-3-6 51-25; tabela RSSSF x Wikipédia, Phnom Penh Crown: 22 12-6-4 64-31 x 22 12-6-4 63-30; tabela RSSSF x Wikipédia, Angkor Tiger: 22 9-8-5 42-31 x 22 8-8-6 36-35; tabela RSSSF x Wikipédia, CMAC United: 22 3-5-14 27-81 x 22 2-5-15 24-83; tabela RSSSF x Wikipédia, Kirivong Sok Sen Chey: 22 1-3-18 20-62 x 22 3-3-16 26-52.

### 2018

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o ogol dá Nagaworld 0-1 Preah Khan Reach Svay Rieng (4/3); a RSSSF e a matriz da Wikipédia, 0-0.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 130 placares iguais, 1 diferentes.
- ogol (mando trocado): 1 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- Diferenças: 2018-03-04 Angkor Tiger 0-1 Royal Cambodian Armed Forces (mando trocado no ogol: Royal Cambodian Armed Forces 1-0 Angkor Tiger); 2018-03-04 Nagaworld 0-0 Preah Khan Reach Svay Rieng (ogol 0-1).

### 2019

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 182 placares iguais, 0 diferentes.
- Wikipédia: 154 placares iguais, 0 diferentes.

### 2020

- Formato: primeira fase em pontos corridos (13 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 7) com os pontos da primeira.
- Jogos: RSSSF.
- o National Defense Ministry voltou ao nome Royal Cambodian Armed Forces; Boeung Ket e Preah Khan Reach Svay Rieng empatados em 41 pontos no grupo do título, decidido pelo confronto direto.
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 13º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 113 placares iguais, 0 diferentes.
- ogol (mando trocado): 1 placares iguais, 0 diferentes.
- tabela da Wikipédia: 13 placares iguais, 0 diferentes.
- Diferenças: 2020-03-15 Phnom Penh Crown 1-0 Angkor Tiger (mando trocado no ogol: Angkor Tiger 0-1 Phnom Penh Crown).

### 2021

- Formato: primeira fase em pontos corridos (13 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 5) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 13º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 106 placares iguais, 0 diferentes.
- tabela da Wikipédia: 13 placares iguais, 0 diferentes.

### 2022

- Formato: primeira fase em pontos corridos (8 clubes), segunda fase com os 4 primeiros (Top-4) e os pontos da primeira.
- Jogos: RSSSF.
- fase regular em três turnos (8 clubes, 21 rodadas) e o Top-4 em turno único, com os pontos acumulados; Phnom Penh Crown e Visakha empatados em 52 pontos, decidido pelo confronto direto (RSSSF, entre colchetes).
- o ogol dá Phnom Penh Crown 4-2 Visakha no Top-4 (29/10); a RSSSF e a matriz do Top-4 na Wikipédia, 4-3.
- classificação: o grupo do título (1º ao 4º), pela tabela final da RSSSF (soma a fase regular e o Top-4), e o resto pela fase regular.
- ogol: 95 placares iguais, 1 diferentes.
- tabela da Wikipédia: 8 placares iguais, 0 diferentes.
- Diferenças: 2022-10-29 Phnom Penh Crown 4-3 Visakha (ogol 4-2).

### 2023/24

- Formato: primeira fase em pontos corridos (10 clubes), segunda fase com os 4 primeiros (Top-4) e os pontos da primeira.
- Jogos: RSSSF.
- fase regular em três turnos (10 clubes, 27 rodadas) e o Top-4 em turno único, com os pontos acumulados.
- o ogol dá Royal Cambodian Armed Forces 2-2 ISI Dangkor Senchey (21/4); a RSSSF dá 3-2, que fecha a tabela final dela.
- classificação: o grupo do título (1º ao 4º), pela tabela final da RSSSF (soma a fase regular e o Top-4), e o resto pela fase regular.
- ogol: 139 placares iguais, 1 diferentes.
- tabela da Wikipédia: 10 placares iguais, 0 diferentes.
- Diferenças: 2024-04-21 Royal Cambodian Armed Forces 3-2 ISI Dangkor Senchey (ogol 2-2).

### 2024/25

- Formato: primeira fase em pontos corridos (11 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 5) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 151 placares iguais, 0 diferentes.
- tabela da Wikipédia: 11 placares iguais, 0 diferentes.
- Artilheiro: Andrés Nieto (Phnom Penh Crown), 21; Ramon Tanque (Visakha), 21.

### 2025/26

- Formato: primeira fase em pontos corridos (11 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 5) com os pontos da primeira.
- Jogos: RSSSF.
- o Ministry of Interior FA passou a se chamar MOI Kompong Dewa (nova direção; a sede em Sihanoukville).
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 159 placares iguais, 0 diferentes.
- tabela da Wikipédia: 11 placares iguais, 0 diferentes.
- Artilheiro: Kwame Peprah (Preah Khan Reach Svay Rieng), 24.
