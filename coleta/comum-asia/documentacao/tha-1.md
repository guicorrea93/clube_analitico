# Campeonato Tailandês (`tha-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tha-1/pacote/`, do código `coleta/tha-1/` e do relatório `docs/coleta/tha-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 29, de 1996/97 a 2025/26; 2 sem jogos.
- **Jogos:** 5866 (5866 com placar); **gols:** 15908; **gols com autor:** 167 (1%); **cartões:** 0.
- **Clubes:** 56; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 29 edições; **tabelas publicadas guardadas para conferência:** 441 linhas.
- **No banco:** sim; **último commit do pacote:** 68fa7a24.
- **Observação da competição:** Thailand Soccer League (1996/97-1997), Thai Premier League (1998-2000, 2009-2016), Thai League (2001/02-2004/05), Thailand Premier League (2006-2008) e Thai League 1 (2017 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 29, de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026: só a liga): 1996/97 e 1997; 1998 a 2000; 2001/02 a 2004/05; 2006 a 2019; 2020/21 a 2025/26 (sem 2005). A temporada é a escrita: 1996/97 e 1997 terminam no mesmo ano. Campeão, vice e 3º: a lista da Wikipédia em inglês ("List of Thai football champions"). 2016 interrompida pela morte do rei (tabela do dia 13/10 como final). Títulos: Buriram United 12, Muangthong United 4, Uthai Thani 2, Police Tero 2, Krung Thai Bank 2, Bangkok Bank 1, Sinthana 1, Thailand Tobacco Monopoly 1, Bangkok United 1, Chonburi 1, Chiangrai United 1, BG Pathum United 1.

**Fontes:** RSSSF (`data/coleta/tha-1/rsssf/`, pasta `tablest/` do site; o nome do arquivo não segue o ano, ver `ARQUIVO` no `ler_rsssf.py`; 1997 sem página; jogos de 1996/97 (43 conhecidos), 1999 (primeiras rodadas), 2000 a 2010 e 2013 em diante; autores dos gols em poucos jogos); ogol (competição "liga-tailandesa", jogos de 2009 a 2025/26, menos 2016: `data/coleta/tha-1/ogol/` e `data/cache/ogol-tha-1/`); Wikipédia em inglês (campeões, artigos das 29 temporadas, com a tabela final até 2016 e a matriz de resultados de 2007 a 2016 e de 2025/26, e os artigos dos clubes, em `data/coleta/tha-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi baixado.

**Clubes:** 56. Nome atual (ou o último), sem patrocinador. Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/tha-1/clubes_tha.py`): Uthai Thani = Royal Thai Air Force; Buriram United = PEA; Samut Prakan City = Pattaya United = Coke-Bangpra; Super Power Samut Prakan = Osotspa; Port = Port Authority; Navy = Royal Thai Navy; Police Tero = BEC Tero Sasana; Bangkok Metropolitan Administration = Stock Exchange of Thailand; Esan United = Sisaket FC; separados: Krung Thai Bank ≠ BG Pathum United e BMA ≠ Rattana Bundit (vaga tomada por outro clube), Sinthana ≠ BBCU e Police United ≠ Police Tero (fusões), Sisaket United ≠ Esan United.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo abandonado sem placar dado e jogo anulado (Esan United, 2013) ficam de fora. Jogos: da RSSSF até 2008 e em 2016, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Correções com prova em `coleta/tha-1/explicacoes.py`. Classificação: a tabela da RSSSF (a da Wikipédia em 1997), com o campeão e o vice em cima; 1996/97 com os semifinalistas da fase final em 3º e 4º. 3 pontos por vitória em todas. Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (5): 1996/97, 1997, 1998, 1999, 2001/02.
- **Edições com menos jogos que o esperado:** 1996/97 (44 de 306), 1999 (58 de 132), 2001/02 (131 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 4 | 102 | 100% | 0% | 57% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 1385 | 100% | 17% | 90% | 0% | 0% | 0% | 5% | 0.0 |
| 2010s | 10 | 2939 | 100% | 52% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1440 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1996/97: 18 clubes
- 1997 a 2001/02: 12 clubes
- 2002/03 a 2004/05: 10 clubes
- 2006: 12 clubes
- 2007 a 2010: 16 clubes
- 2011 a 2012: 18 clubes
- 2013: 17 clubes
- 2014: 20 clubes
- 2015 a 2018: 18 clubes
- 2019 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1996/97 a 2025/26: 3

**Nome oficial:**

- 1996/97 a 1997: Thailand Soccer League <ano>
- 1998 a 2000: Thai Premier League <ano>
- 2001/02 a 2004/05: Thai League <ano>
- 2006 a 2008: Thailand Premier League <ano>
- 2009 a 2015: Thai Premier League <ano>
- 2016 a 2017: Thai League T1 <ano>
- 2018 a 2025/26: Thai League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1996/97: pontos corridos, 18 clubes, e fase final dos 4 primeiros (semifinais e final) (jogos incompletos)
- 1997 a 1998: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1999: pontos corridos, 12 clubes (jogos incompletos)
- 2000: pontos corridos, 12 clubes
- 2001/02: pontos corridos, 12 clubes (jogos incompletos)
- 2002/03 a 2004/05: pontos corridos, 10 clubes
- 2006: pontos corridos, 12 clubes
- 2007 a 2010: pontos corridos, 16 clubes
- 2011 a 2012: pontos corridos, 18 clubes
- 2013: pontos corridos, 17 clubes
- 2014: pontos corridos, 20 clubes
- 2015: pontos corridos, 18 clubes
- 2016: pontos corridos, 18 clubes (interrompida; jogos até a parada)
- 2017 a 2018: pontos corridos, 18 clubes
- 2019 a 2025/26: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1996/97: Liga (liga); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 28 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1996/97: primeira edição da liga, 18 clubes em turno e returno; os 4 primeiros jogaram a fase final (semifinais e final em jogo único) e o Bangkok Bank foi campeão; a RSSSF só tem 43 jogos da fase de liga ("known results") e a tabela (os do bloco "23/25- 1-97" ficam com o dia 23; 2 abandonados, sem resultado, ficam de fora); A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en dá ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), mas também não fecha (836 a 832). Fica a da RSSSF.; classificação: campeão, vice e semifinalistas pela fase final, os demais pela tabela da fase de liga; os números são os da fase de liga
- 1997: temporada de 12 clubes, de abril a outubro de 1997; sem os jogos (a RSSSF não tem página e o ogol não tem os jogos): só a tabela da Wikipédia
- 1998: sem os jogos (a RSSSF só tem a tabela)
- 1999: a RSSSF só tem os jogos das primeiras rodadas
- 2001/02: A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana): 131 dos 132 jogos.
- 2008: Customs United: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2009: Navy x Thailand Tobacco Monopoly: placar da RSSSF (o ogol dá 3-0); BG Pathum United x Samut Prakan City: placar da RSSSF (o ogol dá 2-0); Thailand Tobacco Monopoly x Navy: placar da RSSSF (o ogol dá 0-1); Port x BG Pathum United: placar da RSSSF (o ogol dá 0-0); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010: Navy x Esan United: placar da RSSSF (o ogol dá 4-2); Chonburi x Esan United: placar da RSSSF (o ogol dá 3-0); Port x Army United: placar da RSSSF (o ogol dá 4-0); 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2011: Esan United x Navy: placar da Wikipédia (o ogol dá 1-1); TOT x Esan United: placar da Wikipédia (o ogol dá 2-0); Chiangrai United x Police Tero: placar da Wikipédia (o ogol dá 1-0); Thailand Tobacco Monopoly x Port: placar da Wikipédia (o ogol dá 7-0); Esan United x TOT: placar da Wikipédia (o ogol dá 0-0); Police United x BG Pathum United: placar da Wikipédia (o ogol dá 0-1); Army United x Buriram United: placar da Wikipédia (o ogol dá 0-3)
- 2013: o Esan United foi excluído no meio da temporada e os resultados dele foram anulados (RSSSF): ficam de fora da tabela e dos jogos
- 2014: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); Muangthong United: -9 ponto(s) na tabela (RSSSF; punição ou bônus); Port: -9 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2015: 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2016: temporada interrompida pela morte do rei Bhumibol (13/10/2016): a federação deu como final a tabela daquele dia, com o Muangthong United campeão (RSSSF); os jogos que faltavam não foram jogados
- 2018: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2020/21: temporada começada em fevereiro de 2020, parada pela covid de março a setembro e terminada em março de 2021; Suphanburi x Sukhothai (2020-02-15): corrigido: o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020; 1 jogo(s) sem placar no ogol entraram pela RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Buriram United: 12
- Muangthong United: 4
- Uthai Thani: 2
- Police Tero: 2
- Krung Thai Bank: 2
- Bangkok Bank: 1
- Sinthana: 1
- Thailand Tobacco Monopoly: 1
- Bangkok United: 1
- Chonburi: 1
- Chiangrai United: 1
- BG Pathum United: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1996/97 | Bangkok Bank | Bangkok Metropolitan Administration |
| 1997 | Uthai Thani | Sinthana |
| 1998 | Sinthana | Uthai Thani |
| 1999 | Uthai Thani | Port |
| 2000 | Police Tero | Uthai Thani |
| 2001/02 | Police Tero | Super Power Samut Prakan |
| 2002/03 | Krung Thai Bank | Police Tero |
| 2003/04 | Krung Thai Bank | Police Tero |
| 2004/05 | Thailand Tobacco Monopoly | Buriram United |
| 2006 | Bangkok United | Super Power Samut Prakan |
| 2007 | Chonburi | Krung Thai Bank |
| 2008 | Buriram United | Chonburi |
| 2009 | Muangthong United | Chonburi |
| 2010 | Muangthong United | Buriram United |
| 2011 | Buriram United | Chonburi |
| 2012 | Muangthong United | Chonburi |
| 2013 | Buriram United | Muangthong United |
| 2014 | Buriram United | Chonburi |
| 2015 | Buriram United | Muangthong United |
| 2016 | Muangthong United | Bangkok United |
| 2017 | Buriram United | Muangthong United |
| 2018 | Buriram United | Bangkok United |
| 2019 | Chiangrai United | Buriram United |
| 2020/21 | BG Pathum United | Buriram United |
| 2021/22 | Buriram United | BG Pathum United |
| 2022/23 | Buriram United | Bangkok United |
| 2023/24 | Buriram United | Bangkok United |
| 2024/25 | Buriram United | Bangkok United |
| 2025/26 | Buriram United | Port |

**Rebaixados marcados na classificação:** 63 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: Navy (4), TOT (3), Uthai Thani (3), BBCU (3), Suphanburi (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2008: Customs United -3
- 2014: Muangthong United -9
- 2014: Port -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tha-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 2)

- **1996/97:** A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: "total GD -5 (mistake with RTAF?)"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a Wikipédia en dá ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), mas também não fecha (836 a 832). Fica a da RSSSF.
- **2001/02:** A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana): 131 dos 132 jogos.

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2020/21 · 2020-02-15 · Suphanburi · Sukhothai:** [mandante = Sukhothai, visitante = Suphanburi, gm = 1, gv = 0] o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá Sukhothai 1-0 Suphanburi em 15/02/2020

### Identidade dos clubes

Regras em `coleta/tha-1/clubes_tha.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga tailandesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem o nome
do patrocinador (Prachuap, e não PT Prachuap); as siglas e apelidos da RSSSF (PAT, KTB, BBL, "University") vão para o
nome do clube.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a mudança de cidade do mesmo clube também;
a compra da vaga e a refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história
dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/tha-1/wikipedia/clubes/, consulta de
16/12/2026):
- Uthai Thani = Royal Thai Air Force = Air Force Central = Air Force United ("founded 1937 as Royal Thai Air Force";
  renomeado e levado para Uthai Thani no fim de 2019);
- Buriram United = PEA (Provincial Electricity Authority, 1970) = Buriram PEA (levado de Ayutthaya para Buriram em 2010,
  renomeado em 2012);
- Samut Prakan City = Coke-Bangpra = Pattaya United (Pattaya em 2008, Samut Prakan em 2019);
- Super Power Samut Prakan = Osotspa = Osotspa M-150 Saraburi = Osotspa Samut Prakan (mudanças de cidade e de nome,
  1977-2017);
- Thailand Tobacco Monopoly = TTM Samut Sakhon = TTM Phichit = TTM Chiangmai (mudanças de cidade, 2009-2012);
- Port = Port Authority of Thailand = Thai Port = Singhtarua; Navy = Royal Thai Navy = Rajnavy Rayong = Siam Navy;
  TOT = Telephone Organization of Thailand = TOT-CAT; Army United = Royal Thai Army (até 2010); Police United = Royal
  Thai Police (o "Police" de 1996/97 a 2007); Bangkok Metropolitan Administration = Stock Exchange of Thailand (o
  artigo do RBAC: "SET F.C. played under the name Bangkok Metropolitan Administration F.C." de 1997 em diante);
  Bangkok United = Bangkok University (2009); BBCU = Chula-Sinthana = Chula United; Police Tero = BEC Tero Sasana = Tero Sasana = Singha Tero Sasana; Songkhla United = Wuachon United (2012);
  Chainat Hornbill = Chainat; Ratchaburi Mitr Phol = Ratchaburi; Customs United = Customs Department; Thai Honda =
  Thai Honda Ladkrabang; Nakhon Pathom United = Nakhon Pathom; PTT Rayong = PTT;
- Esan United = Sisaket FC (1999; levado para Ubon Ratchathani e renomeado em 2012) ≠ Sisaket United (o clube novo de
  Sisaket, 2014 em diante): "Si Sa Ket" é o primeiro até 2011 e o segundo depois (POR_ANO);
- separados: Krung Thai Bank ≠ BG Pathum United (o Bangkok Glass "took over the league position and assets of Krung
  Thai Bank" em 2009: compra da vaga); Bangkok Metropolitan Administration ≠ Rattana Bundit (o BMA "fell on hard times
  and were replaced by Rattana Bundit", "their newly formed club", em 2001; o artigo junta os dois e diz que o
  Rattana usa o mesmo escudo: a confirmar); Sinthana ≠ BBCU (na fusão de 2004 o Chula-Sinthana ficou com a
  história do Chula, fundado em 1976 como Bangtoey); Police United ≠ Police Tero (em 2017 o Police United foi desfeito e juntado ao BEC Tero, que
  continuou com a história dele); Khon Kaen (2005) ≠ Khon Kaen United (2014); Chiangmai FC (1999) ≠ Chiangmai United
  (2015); Rayong (2009) ≠ PTT Rayong; Saraburi (2015) é outro clube, não o Osotspa de Saraburi.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Yai Cup / Kor Royal Cup (1916-1995, copa em mata-mata; pode entrar na fase das copas), as copas (Thai FA Cup, League Cup, Queen's Cup, King's Trophy), a 2ª divisão (Division 1, Thai League 2), a Provincial League e a repescagem.
- **Edições sem jogos:** 2 (1997, 1998).
- **Edições sem jogos** (2): 1997, 1998.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos em 1997 (a RSSSF não tem a página e o ogol não tem os jogos; tabela da Wikipédia) e 1998 (só a tabela); jogos incompletos em 1996/97 (43 "known results" e a fase final), 1999 (primeiras rodadas) e 2001/02 (falta um BEC Tero Sasana x Bangkok Bank). Fonte que resolveria: o arquivo da federação (fathailand.org), o Siam Sport ou o thaileague.co.th.
- Tabelas que não fecham ou divergem: 1996/97 (a RSSSF repete na linha do Royal Thai Air Force os números do Royal Thai Army e avisa; a Wikipédia dá outros, que também não fecham); 1 gol de diferença entre a tabela da RSSSF e a da Wikipédia em 2004/05, 2008, 2011 e 2016; placares que diferem só da matriz da Wikipédia em 2007, 2011, 2014, 2015 e 2025/26 (listados em cada edição).
- Identidade a confirmar: Bangkok Metropolitan Administration ≠ Rattana Bundit (o artigo do RBAC junta os dois, mas diz que o Rattana Bundit, "newly formed club", substituiu o BMA em 2001); Sriracha (2009 e 2011) tem dois artigos na Wikipédia (Thawiwatthana-Sriracha e Nakhon Ratchasima United) com a mesma fundação.
- Autores dos gols só em poucos jogos da RSSSF; sem cartões, estádio e público; o transfermarkt não foi baixado (as datas do ogol só são conferidas com a RSSSF). Fonte que resolveria: o site da liga (thaileague.co.th) ou o FBref.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tha-1.md`):

- THA1-001 (alta) E clube (identidade) / A títulos — 1996/97 a 2018; 2023/24 a 2025/26: Wikipédia th do Air Force United (25/12/2019): "ขายสิทธิ์การทำทีมให้กับนายชาดา ไทยเศรษฐ์" (vendeu o direito de fazer o time ao deputado de Uthai Thani), "ปิดฉาก 73 ปี" (fim dos 73 anos); a en cita a Thai PBS "แอร์ฟอร์ซ ข
- THA1-002 (media) E clube (identidade) — 1996/97 a 2003/04; 2008 a 2016: o Bangtoey de 1976 é a origem do Sinthana, não do Chula: Wikipédia th do BBCU "ก่อตั้ง พ.ศ. 2519 ในชื่อ ทีมฟุตบอลบางเตย / พ.ศ. 2533 ในชื่อ สโมสรสินธนา", dono a "สมาคมสโมสรสินธนา", 1 título da liga como Sinthana, e "outro
- THA1-003 (media) E clube (identidade) — 1996/97 a 2001/02: Wikipédia th do RBAC: a BMA "เทคโอเวอร์ทีม ในปี 2540" e o time "ตกชั้นใน ฤดูกาล 2544/45 ซึ่งเป็นปีแรกที่รวมทีมเข้ากับทาง มหาวิทยาลัยรัตนบัณฑิต" (caiu em 2001/02, primeiro ano junto com a universidade); a lista de resulta
- THA1-004 (media) E clube (identidade) — 2014 a 2017: o Sisaket United (2012) nunca jogou a 1ª divisão (Regional League Division 2 / T3: https://en.wikipedia.org/wiki/Sisaket_United_F.C.); en do Sisaket F.C. (arquivo da coleta): "The club returned to the Thai Premier League
- THA1-006 (media) C jogos (mando invertido, RSSSF) — 2002/03; 2003/04; 2004/05; 2006: Soccerway dá o mando trocado na MESMA data e com o mesmo placar nos 11 (e o par fica com um jogo em cada casa); a RSSSF escreveu os dois jogos do par com o mesmo mandante | SUGESTÃO: inverter mandante e visitante (e o pl
- THA1-007 (media) C jogos (mando invertido, ogol) — 2011; 2012; 2014; 2018; 2019: transfermarkt (2014, 2018, 2019) e Soccerway (2011, 2012) dão o mando trocado na mesma data e com o mesmo placar; a RSSSF e a matriz da Wikipédia en dão o mesmo mando que eles em 2014; 10 dos 13 são pares com o mesmo man
- THA1-008 (media) C jogos (placar da Wikipédia, 2011) — 2011: Soccerway 10/12/2011: TOT 0-0 Esan United (TOT mandante); matriz en: Esan-TOT 2-0, TOT-Esan 0-0; o ogol tinha o mando trocado nos dois jogos, não o placar | SUGESTÃO: 28/05 Esan United 2-0 TOT e 10/12 TOT 0-0 Esan United
- THA1-009 (media) C datas (ogol x RSSSF + 2 fontes) — 2014; 2018; 2020/21: RSSSF, transfermarkt e Soccerway: 23/08/2014, 24/08/2014, 24/08/2014, 04/08/2018 e 10/02/2021; o importar.py só troca a data do ogol pela da RSSSF quando a diferença é de 1 dia ou a do ogol cai fora da janela | SUGESTÃO:
- THA1-011 (baixa) C rodadas — 2016; 2019; 2020/21; 2021/22; 2023/24; 2024/25: transfermarkt (mesma data e mando) dá a rodada pela ordem do calendário | SUGESTÃO: rodada do transfermarkt nesses 58 jogos (2016: rodada - 1 nas rodadas 2 a 4); fonte: https://www.transfermarkt.com/thai-league/gesamtspi
- THA1-012 (baixa) C hora — 2009 a 2025/26 (jogos do ogol): transfermarkt 11/08/2023 "2:00 PM" (hora da Europa Central, 19:00 em Bangkok); o ogol.com.br mostra a hora de Brasília | SUGESTÃO: somar 10 h (Tailândia, UTC+7) às horas do ogol, ou guardar sem hora; vale para o qat-1 (+
- THA1-013 (baixa) C 1996/97 jogos repetidos — 1996/97: é como a RSSSF escreve ("known results"); nenhuma outra fonte tem os jogos de 1996/97 (Soccerway começa em 2000; a th só tem a fase final) | SUGESTÃO: nota nos dois jogos de janeiro ("a RSSSF dá os dois; um pode ser de o
- THA1-015 (media) B rebaixados (sem marca) — 1996/97; 1997; 1999; 2001/02; 2010: RSSSF thai97 NB: "Another six teams, who failed to make it into the top 12 elite... will join... a new second tier"; tabelas da Wikipédia th (revisao/THA1/th_tabelas.txt): 1996/97 status R nos 13º-18º, 1997 R no 11º e 12
- THA1-016 (baixa) B saídas sem explicação — 2000; 2008; 2015; 2019: Wikipédia th do KTB: em 2009 a BGFC Sport "เทคโอเวอร์" o clube e jogou no lugar dele (a ficha já diz); en/th: Thai Farmers Bank desfeito depois de 2000, Saraburi saiu depois de 2015, PTT Rayong desfeito no fim de 2019 | 
- THA1-017 (baixa) B punições sem motivo — 2008; 2014: a tabela da RSSSF dá os pontos, não o motivo | SUGESTÃO: escrever o motivo quando a fonte der (2014: Muangthong e Port punidos depois do jogo de 2014 entre os dois; conferir no artigo en/th de 2014); fonte: https://en.wi
- THA1-018 (media) B classificação (números) — 1996/97: Wikipédia th 1996/97 (módulo da tabela, fonte: fat.or.th/web/tpl1996.php pelo archive.org): Air Force 48-35, Singha-Thamrongthai 26-101, Sinthana 45-53, Police 51-39; a en dá os dois primeiros iguais à th | SUGESTÃO: Air
- THA1-021 (baixa) D artilheiros — todas: a Wikipédia en dá o artilheiro das 29 temporadas (infobox) e a th dá a lista de cada temporada (seção "ผู้ทำประตูสูงสุด"); transfermarkt tem a lista de 2013 em diante | SUGESTÃO (D-75): importar o artilheiro onde duas fo

## 10. Arquivos e comandos

Código em `coleta/tha-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga tailandesa no ogol ("liga-tailandesa") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga tailandesa para data/coleta/tha-1/rsssf/: a lista de campeões (thaichamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tha-1/wikipedia/: |
| `campeoes.py` | Campeão, vice e 3º de cada temporada da liga tailandesa pela Wikipédia em inglês ("List of Thai football champions", |
| `clubes_tha.py` | Identidade dos clubes da liga tailandesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga tailandesa, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga tailandesa, já com o nome de exibição dos clubes (clubes_tha.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Tailandês (tha-1) em data/coleta/tha-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga tailandesa (data/coleta/tha-1/rsssf/thaiNN.html e thaiNNNN.html, uma por temporada). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tha-1.md) a partir do pacote e de data/coleta/tha-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tha-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tha-1/`.
- Pacote: `data/coleta/tha-1/pacote/`; relatório: `docs/coleta/tha-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tha-1/baixar_ogol.py
python coleta/tha-1/baixar_rsssf.py
python coleta/tha-1/baixar_wikipedia.py
python coleta/tha-1/importar.py
python coleta/tha-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tha-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

