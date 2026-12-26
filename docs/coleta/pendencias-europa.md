# Pendências da coleta Europa

Levantamento de 24/12/2026, depois da fase 1 (a 1ª divisão das 55 federações e as competições à parte). Junta o que os
agentes de coleta devolveram em aberto (lotes 1 a 4 do multiagente), os achados da revisão ainda abertos para a coleta
Europa (`docs/revisao/achados.csv`) e as regras que ficaram sem padrão entre as ligas. A **fase 2 (copas) só começa com
a ordem do Guilherme**.

Ordem combinada com o Guilherme (24/12/2026):

1. Erros que não dependem de decisão (seção 1) e este arquivo.
2. Os achados abertos da revisão (seção 4).
3. As decisões (seções 2 e 3), num documento só, com a recomendação em cada uma.
4. As fontes que ficaram para depois (seção 5).
5. Os recados ao agente 1 e o pedido da 1ª revisão das ligas que não a tiveram (seções 6 e 7).

## 1. Erros consertados sem decisão (etapa 1, 24/12/2026)

- **"1 pontos a menos":** a regra de tradução do `notas_wiki.py` não fazia o singular (`_menos`); refeitos os pacotes
   que tinham o texto: alb-1, cyp-1, gre-1, isr-1, ita-1, mda-1, mne-1 e svn-1. No gre-1 e no ita-1 entraram também os
   nomes de jogadores consertados pelo `nomes_jogadores.py` em 16/12 (commit 887d7250), que ainda não estavam nesses
   pacotes.
- **Mesmo clube com duas chaves:** o `clubes_bul.py` usava "Vardar Skopje" (artigo FK Vardar) e "Makedonia Skopje"
   (artigo Gragjanski Skopje); agora usa as chaves do `clubes_yug.py` e do mkd-1, "Vardar" e "Gragjanski Skopje". O
   bul-1 foi refeito: os mesmos jogos, gols e clubes, com os ids dos jogos renumerados e a ordem de empatados do
   mata-mata de 1940/41 mudada (ela vai pelo nome).
- **Padrão do Trepča:** o `clubes_yug.py` tinha "trepca kos mitrovica" -> "Trepča" (č), e a chave é "Trepça" (ç).
   Corrigido; o yug-1, o kvx-1, o mkd-1 e o mne-1 refeitos, sem mudança nos pacotes.
- **Fichas com uma seção falsa:** em 27 importadores, `FORA_DE_CAMPO` é uma regex, e o `documentar.py` a listava como o
   dicionário "Rebaixamentos fora de campo". Agora ele pula as regex.
- Já feitos antes, no lote 4 e em 24/12: o `paises.csv` do kvx-1 (BIH -> KVX), a observação do mkd-1 (magyarfutball), os
   grupos mistos do lux-1 e o "St Joseph's (Gibraltar)" do gib-1.

## 2. Regras sem padrão entre as ligas (decisão do Guilherme)

**Respondidas em 24/12/2026: o Guilherme aprovou todas as recomendações das seções 2 e 3 ("aprovo").** Mudam o pacote:
PE-T1 (hora local, etapa própria), PE-T2 (mlt-1), PE-T3 (fin-1), PE-T5 (observação do Vardar no mkd-1), PE-09 (bih-1),
PE-24 (irl-1), PE-29 (ltu-1), PE-31 (lux-1) e PE-44 (observação no smr-1); o PE-23 foi feito em 25/12 (seção 3b). As outras ficam
como estão.

- **PE-T1, hora dos jogos:** o rus-1 converte a hora do ogol (horário de Brasília) para a de Moscou, com a ESPN na
   frente; as outras ligas guardam a hora do ogol como vem (o defeito conhecido THA1-012 / AUS1-013); o irl-1 usa a hora
   da ESPN convertida para o fuso local quando falta a do ogol, e mistura os dois. **Recomendação:** hora local do jogo
   em todas as ligas, como no rus-1 (a do ogol, que é a de Brasília, convertida para o fuso do país; a da ESPN na frente
   quando houver); o irl-1 passa a usar a mesma regra. Pede refazer os pacotes da Europa numa etapa própria.
- **PE-T2, mando de campo quando as fontes discordam:** mlt-1, a RSSSF decide sozinha; wal-1, só com o ogol e a RSSSF
   juntos; alb-1, só nos pares com os dois jogos trocados; geo-1 (1990 a 1993/94, 433 jogos), fica a Wikipédia.
   **Recomendação:** uma regra só: o mando da base fica, a não ser que duas fontes contra ela concordem (a regra do
   wal-1); com uma fonte só contra, fica a base, com a observação. Muda o mlt-1 (os 91 jogos voltam ao mando da matriz);
   o alb-1, o geo-1 e o wal-1 já seguem isso.
- **PE-T3, nome de exibição:** o fin-1 usa o título do artigo sem a sigla ("Helsingin Jalkapalloklubi", "Turun
   Palloseura"); a isl-1 usa os nomes curtos (HJK, TPS). **Recomendação:** nomes curtos e de uso comum na exibição, como
   na isl-1 (HJK, TPS, KuPS, MyPa); a chave do cadastro não muda.
- **PE-T4, desempates além do escopo aprovado:** entraram como fase "Desempate" pela regra dos jogos entre dois clubes
   da 1ª divisão: alb-1 (1957, 1961, 1965/66, 1977/78, 2002/03, 2005/06 e o da Intertoto de 1999/00), blr-1 (2002 e
   2004), mda-1 (2015/16), isl-1 (o "Finale" de 1916), nir-1 (o split de 2002/03), est-1 (o play-off do 5º lugar de
   2020). **Recomendação:** manter: um jogo entre dois clubes da 1ª divisão que decide uma posição é da liga (fase
   "Desempate" ou fase interna), em todas.
- **PE-T5, D-18 em casos novos:** perda de licença (mda-1 Dinamo-Auto 2022/23; and-1 UE Santa Coloma 2025/26),
   desistência na zona de queda (wal-1 Cardiff Grange Harlequins 2005/06), fusão (blr-1 Dnepr 2018, mkd-1 Vardar
   2010/11). **Recomendação:** perda de licença, fusão e exclusão não são queda em campo (D-18: não rebaixado, com o
   motivo); desistência de quem já estava na zona de queda é queda (rebaixado, com a observação). Os casos citados já
   estão assim; no mkd-1, o Vardar de 2010/11 fica sem a marca, com a observação de que caiu em campo e ficou com a vaga
   comprada.

## 3. Decisões por liga (o que os agentes deixaram para o Guilherme)

**Aplicadas em 24/12/2026** (um agente por par de ligas; pacotes refeitos, duas execuções iguais, carga OK): PE-T2 no
mlt-1 (89 dos 91 jogos voltaram ao mando da matriz; ficam trocados o Hibernians x Floriana de 2008/09, em que o ogol e a
RSSSF concordam, e o Valletta x Hibernians de 2009/10, em que a nota da própria matriz e a RSSSF concordam); PE-T3 no
fin-1 (32 nomes curtos na exibição); PE-T5 no mkd-1 (a observação do Vardar de 2010/11); PE-09 no bih-1 (os 7 de 1994/95
não caíram); PE-24 no irl-1 (31 jogos anulados como n/p: 17 do Dublin City em 2006, 14 do Monaghan em 2012); PE-29 no
ltu-1 (o Sakalas Šiauliai com chave própria; o Kareda de 2000 não caiu, D-18); PE-31 no lux-1 (21 jogos de 1909/10);
PE-44 no smr-1 (o vencedor do play-off do 2º lugar na observação de 2022/23 a 2025/26). A PE-T1 (hora local) foi
aplicada depois (seção 3a), e a PE-23 em 25/12 (seção 3b).

51 itens (os que já estão nas regras da seção 2 ficaram só lá); a etapa 3 os junta com a recomendação em cada um.

- **PE-01 (alb-1):** Confirmar os desempates que entraram além dos aprovados. Pelo mesmo critério do de 1937 (dois
   clubes da 1ª divisão), entraram também: os pelo título de 1957, 1961 e 1965/66; os pela queda de 1977/78, 2002/03 e
   2005/06; e o da Intertoto de 1999/00. **Recomendação:** manter como está (PE-T4).
- **PE-02 (alb-1):** Confirmar o mando de 1930 a 1949. Em 55 pares (110 jogos), ficou o mando da matriz da RSSSF, porque
   a Wikipédia, que a cita como fonte, troca de casa os dois jogos do par. **Recomendação:** manter como está: a base é
   a matriz da RSSSF, e a Wikipédia a copia.
- **PE-03 (alb-1):** Confirmar, pela D-18, os excluídos que não caíram: Bylis em 2013/14 e Kamza em 2018/19 (expulsos da
   liga), Dinamo Vlora em 1952 (substituída pela Dinamo Durrës) e a Vlora em 1948 (excluída depois de 2 rodadas em
   1949). **Recomendação:** manter como está (D-18).
- **PE-04 (and-1):** Decisão do Guilherme sobre o Veterans d'Andorra (1996/97 e 1997/98; o "FC Andorra" da RSSSF em
   1997/98). As tabelas da Wikipédia o ligam ao artigo FC Andorra (o clube da liga espanhola), com o rótulo "Veterans
   Andorra", mas o artigo não fala dele. Pela identidade 1 estrita, seria o FC Andorra; deixei com chave própria,
   seguindo o pedido de não juntar sem fonte. **Recomendação:** manter como está: chave própria, porque o artigo FC
   Andorra não fala dele.
- **PE-05 (and-1):** Decisão do Guilherme sobre o Spordany Juvenil. O pedido dava Spordany Juvenil = Sporting
   d'Escaldes, pela nota da RSSSF ("formerly Spordany Juvenil"). Mas os dois jogaram juntos em 1995/96 e 1996/97, a
   Wikipédia os liga a artigos diferentes, e o artigo do Sporting Club d'Escaldes diz que ele foi fundado como Sporting
   Club d'Engordany e renomeado em 1998. Por isso o Sporting Engordany ficou no Sporting d'Escaldes e o Spordany Juvenil
   ficou separado. **Recomendação:** manter como está: os dois jogaram juntos, e a Wikipédia os liga a artigos
   diferentes.
- **PE-06 (and-1):** O escopo dizia que 1996/97 ficaria sem datas, mas a RSSSF dá a data de parte das rodadas: 83 jogos
   de 1996/97 ficaram com a data da rodada. Confirmar se isso fica. **Recomendação:** manter como está: as datas das
   rodadas da RSSSF são boas.
- **PE-07 (arm-1):** Decisão do Guilherme: o Kilikia de 1992 (um clube que se fundiu ao Malatia em 1993) fica no mesmo
   clube do Kilikia de 1999 a 2010, porque as temporadas ligam os dois ao mesmo artigo ("Kilikia FC", que diz "founded
   in 1992... revived in 1997"). Se ele quiser separar, é uma entrada em LINK_TEMPORADA. **Recomendação:** manter como
   está (identidade 1: o mesmo artigo).
- **PE-08 (arm-1):** Confirmar com o Guilherme: o Karabakh Stepanakert de 1999 ficou no Lernayin Artsakh (link da
   Wikipédia de 1999). Ele e o Yerazank têm país ARM, com a observação na coluna observacao do clubes.csv. Essa coluna é
   escrita pelo próprio importador (obs_clubes), porque o pacote.py comum não a grava; o carregador a lê.
   **Recomendação:** manter como está.
- **PE-09 (bih-1):** Decisão do Guilherme: em 1994/95 (torneio de grupos), os 7 clubes que não estão na liga de 1995/96
   (Bosna Visoko, Slaven Živinice, Rudar Zenica, Natron Maglaj, Budućnost Banovići, Vrbanjuša Sarajevo e Usora Žabljak)
   ficaram como rebaixados pela regra, sem fonte de queda. O Bosna Visoko foi 3º no grupo final. Manter, ou tratar como
   não rebaixados (D-18)? **Recomendação:** tratar como não rebaixados (D-18): o torneio de 1994/95 foi de guerra, e
   nenhuma fonte dá queda em campo.
- **PE-10 (bih-1):** Decisão do Guilherme: nos anos do play-off (1997/98 e 1999/00), a classificação traz o campeão e o
   vice da final, depois os outros clubes do play-off (pela posição no grupo) e depois o resto da liga, com os números
   da liga e do play-off somados. Os croatas só têm os jogos do play-off. Confirmar esse formato. **Recomendação:**
   manter como está (segue a D-02).
- **PE-11 (blr-1):** Decisão do Guilherme ou da revisão: os 6 pontos a menos do Belshina em 2013 vêm da RSSSF e da
   Wikipédia em russo; a Wikipédia em inglês não traz a punição. A classificação ficou com os 47 pontos da RSSSF, e o
   Belshina segue em 7º. **Recomendação:** manter como está: duas fontes dão a punição.
- **PE-12 (est-1):** Decisão: o Tartu Kalev (1992), o EsDAG (1992/93 e 1993/94) e o DAG (1994/95) estão juntos num clube
   só ('Tartu DAG'), pelo artigo da Wikipédia em estoniano 'Tartu FC DAG'. Os três são links vermelhos na Wikipédia em
   inglês; pela regra estrita dos links vermelhos, seriam três clubes. Confirmar. **Recomendação:** manter como está: o
   artigo em estoniano é um só para os três nomes.
- **PE-13 (fin-1):** Identidade: juntei o clube poliesportivo e o futebol de HIFK, Ilves e TPS, porque o mesmo time
   aparece ligado aos dois artigos na mesma temporada (a tabela num, a matriz noutro). Isso contraria o pedido literal
   de 'Ilves e Ilves (football) separados'. Preciso do ok do Guilherme. IKissat, Ilves e Tampere United ficaram
   separados. **Recomendação:** manter como está: o mesmo time aparece ligado aos dois artigos na mesma temporada.
- **PE-14 (fin-1):** Era de copa: em 5 das 72 semifinais e finais (1909, 1911, 1913, 1918 e 1929), fiquei com a
   Wikipédia em finlandês, que cita os jornais da época, e não com a RSSSF. Precisa do ok do Guilherme ou de uma 3ª
   fonte. **Recomendação:** manter como está: a Wikipédia em finlandês cita os jornais da época.
- **PE-15 (fro-1):** Nome de 2026, para o Guilherme decidir: usei Meistaradeildin, porque o artigo da liga na Wikipédia
   diz "since 2026 Meistaradeildin menn"; a far2026.html da RSSSF ainda escreve Betrideildin. **Recomendação:** manter
   como está: é o nome oficial desde 2026.
- **PE-16 (fro-1):** Chaves dos clubes, para o Guilherme confirmar: nos artigos de nome por extenso, usei a sigla com a
   cidade, como os artigos das temporadas mostram o clube (HB Tórshavn, KÍ Klaksvík, TB Tvøroyri, VB Vágur, GÍ Gøta, ÍF
   Fuglafjørður, SÍ Sørvágur, MB Miðvágur, EB Eiði, AB Argir). Nos outros, o título sem o FC ou o ÍF (Suðuroy, Skála,
   Hoyvík). Nos links vermelhos de 1942 e 1943, a sigla com a cidade (SVB Sandvík, TGB Trongisvágur, BF Sandur, FB
   Fámjin, ØB Øravík). **Recomendação:** manter como está.
- **PE-17 (fro-1):** 2018: o TB/FC Suðuroy/Royn ficou como não rebaixado (fim da fusão), porque em 2019 jogou o TB,
   segundo a Wikipédia e a RSSSF. As fontes não dizem que a fusão foi desfeita; vale confirmar. **Recomendação:** manter
   como está (D-18: o fim da fusão).
- **PE-18 (geo-1):** 2016 não tem classificação oficial completa. Do 1º ao 6º, a ordem sai dos play-offs; daí para
   baixo, da posição no grupo, depois pontos e saldo (ordem_playoffs). Vale confirmar com o Guilherme. **Recomendação:**
   manter como está.
- **PE-19 (geo-1):** Identidade, para o Guilherme confirmar: o "FC Merani Tbilisi (2015)" ficou com a chave "Merani
   Tbilisi (2015)", porque o nome colide com o FC Merani Tbilisi dissolvido em 2009. O TSU Tbilisi (link vermelho) ficou
   separado do Shevardeni-1906 Tbilisi, embora a RSSSF diga que é o mesmo clube renomeado em 1996/97, porque a Wikipédia
   liga o Shevardeni a outro artigo. **Recomendação:** manter como está (identidade 1).
- **PE-20 (gib-1):** Decisão do Guilherme: o Europa do artigo único (College Cosmos e College Europa incluídos, como
   aprovado) contradiz o artigo do College 1975, que diz que o College Cosmos era ele. Se o Guilherme preferir o College
   1975, a mudança é só no clubes_gib.py. **Recomendação:** manter como está (aprovado no escopo).
- **PE-21 (gib-1):** Decisão do Guilherme: o Pegasus FC de 2000/01 e 2001/02 ficou no Europa Pegasus porque o título
   "Pegasus F.C. (Gibraltar)" redireciona para ele. É uma inferência por redirecionamento, sem link nas temporadas.
   **Recomendação:** manter como está, com a nota de que é inferência pelo redirecionamento.
- **PE-22 (gib-1):** Decisão do Guilherme: em 2025/26, o Magpies e o Manchester 62 ficaram com os números das tabelas
   publicadas, pela regra PUBLICADOS_CONFIRMADOS do kvx-1. Os jogos mantêm o 2-2 do ogol e da matriz. A alternativa é
   contar esse jogo como W.O. 0-3, mas nenhuma fonte dá o motivo. **Recomendação:** manter como está (a regra
   PUBLICADOS_CONFIRMADOS do kvx-1).
- **PE-23 (irl-1):** 1950/51 ficou sem jogos, porque a matriz da Wikipédia é cópia da de 1949/50. Decidir se vale
   procurar outra fonte: o artigo cita o foot.dk, e a RSSSF não tem a página da temporada. **Recomendação:** procurar o
   foot.dk na etapa 4 (fontes). **Feito em 25/12/2026** (seção 3b): o foot.dk só tem a tabela; os 90 jogos vêm da
   Kreuztabelle da Wikipédia em alemão, que fecha com as 3 tabelas finais.
- **PE-24 (irl-1):** Os jogos anulados do Dublin City (2006) e do Monaghan United (2012) estão nas rodadas da RSSSF
   (ier06, ier2012). Decidir se entram como n/p, sem placar, com o resultado de campo na observação. **Recomendação:**
   entram como n/p, sem placar, com o resultado de campo na observação (como no yug-1 e no urs-1).
- **PE-25 (irl-1):** Nomes de exibição com "(Dublin)" para Dolphin, Olympia e St Patrick's Athletic, porque o carregador
   recusa um nome que já existe em outro país (NGA, SUR, NZL). Confirmar se é a forma desejada. A chave do Bohemians
   segue o artigo: "Bohemian". **Recomendação:** manter como está.
- **PE-26 (isl-1):** O desempate de 1912 ficou com o 3-1 da RSSSF, como o Guilherme decidiu, com a nota do 3-2 da
   Wikipédia. Falta uma 3ª fonte. **Recomendação:** manter como está (já decidido).
- **PE-27 (kaz-1):** Três escolhas em que fiquei com a RSSSF contra a Wikipédia: a punição de 3 pontos do Akzhayik em
   2012, a do Irtysh em 2013 (a Wikipédia a dá ao Ordabasy) e as linhas trocadas do Aktobe e do Shakhter em 2002. Vale o
   Guilherme confirmar. **Recomendação:** manter como está: a RSSSF dá o motivo nos três casos.
- **PE-28 (kvx-1):** Identidade, a confirmar pelo Guilherme: (1) o "Kitka" da tabela de 1996/97 foi posto no KF Kika
   (não há artigo "KF Kitka"; o nome de 1999/00 é Kika e o artigo dá ao Kika o vice de 1992/93); (2) o "Skenderaj" de
   1996/97 ficou separado do KF Drenica, que é da mesma cidade; nenhuma fonte liga os dois. **Recomendação:** manter
   como está.
- **PE-29 (ltu-1):** Decisão do Guilherme: o 'Sakalas Šiauliai' de 2001 a 2003, e o de antes da guerra, ficou com o FK
   Kareda, pela nota do topo do artigo FC Šiauliai, para onde o link redireciona. A RSSSF (lito01.html) diz que o de
   2001 é o Klevas Šiauliai renomeado. As opções são manter, separar como 'Sakalas Šiauliai' ou seguir o
   redirecionamento ao pé da letra (FC Šiauliai). **Recomendação:** separar: chave própria "Sakalas Šiauliai", porque as
   fontes discordam e juntar sem fonte é pior que separar.
- **PE-30 (ltu-1):** Decisão do Guilherme: as renomeações que a RSSSF dá como o mesmo clube ficaram separadas pela
   identidade 1 (Mažeikiai/ROMAR, Žalgiris-2/Žalgiris-Volmeta/Geležinis Vilkas, Lokomotyvas/Ardena-Polonia). Nessas
   trocas, os clubes não caem, e a regra D-18 está aplicada. **Recomendação:** manter como está (identidade 1).
- **PE-31 (lux-1):** Decisão do Guilherme: a 1909/10 entrou como aprovada, só com a tabela e o jogo final. Mas a RSSSF
   (lux1910.html, já baixada em data/coleta/lux-1/rsssf/) tem as rodadas conhecidas com as datas. Dá para incluir os
   jogos, se ele quiser. **Recomendação:** incluir os jogos de 1909/10 da página da RSSSF.
- **PE-32 (lux-1):** Decisão do Guilherme: em 1924/25, o Spora é o 1º da classificação como campeão pela federação, mas
   com os números dos jogos (21 pontos, como o Stade). O livro da federação dá 20 pontos ao Stade e 18 ao Jeunesse.
   Aplicar esses ajustes poria o Jeunesse à frente do Fola. **Recomendação:** manter como está: os números dos jogos na
   tabela e os pontos do livro da federação na observação.
- **PE-33 (lux-1):** Decisão do Guilherme: as datas de 1910/11 a 1915/16 vêm das rodadas das páginas da RSSSF (lux1911 a
   lux1916), onde o par e o placar casam. O escopo falava em datas só desde 1996/97, e a pesquisa não tinha visto essas
   páginas. **Recomendação:** manter como está.
- **PE-34 (lva-1):** Precisa de decisão ou de fonte: o Cēsu VB (final de 1924) e o Cēsu Sporta biedrība (1931) ficaram
   separados; o Kvadrāts (1995) e o Sarkanais Kvadrāts (1991) também. Já o Riga US (1935-36) e o Universitātes Sports
   (1937/38-1939/40) ficaram juntos, pelo US da RSSSF. Todos são links vermelhos. **Recomendação:** manter como está.
- **PE-35 (mda-1):** Decidir: 2002/03, o FC Hîncești (desistiu no inverno, resultados anulados) ficou fora do pacote
   pela mesma regra aprovada para 2007/08 e 2014/15. O escopo não citava este caso. **Recomendação:** manter como está
   (a mesma regra aprovada para 2007/08 e 2014/15).
- **PE-36 (mkd-1):** 2024/25: o escopo aprovado falava em deixar fora os jogos anulados do Gostivari e do Voska Sport,
   mas as fontes não anulam nada. Os jogos que faltavam valeram 3-0 W.O. para os adversários (a matriz, a RSSSF e a
   tabela oficial com 33 jogos), e assim ficaram, marcados "awd". Falta o Guilherme confirmar. **Recomendação:** manter
   como está: as fontes dão os W.O.
- **PE-37 (mkd-1):** 2009/10: o Makedonija G.P. e o Sloga Jugomagnat ficaram com 0 ponto, como na RSSSF ("forfeited all
   their points gained in rounds 1-11"), atrás do Milano (9º). A tabela da Wikipédia dá 19 e 11 pontos e os põe à
   frente. Falta confirmar. **Recomendação:** manter como está: a RSSSF dá o texto da punição.
- **PE-38 (mlt-1):** O -5 do Qormi em 2020/21 e os -2 de 1999/2000 (Ħamrun, por incidentes no jogo com o Marsa) que o
   escopo listava são da 2ª divisão (RSSSF, malt2021.html e malt00.html). Não foram aplicados: confirmar com o
   Guilherme. **Recomendação:** não aplicar (são da 2ª divisão).
- **PE-39 (mlt-1):** Chaves que valem decisão: "Hamrun Spartans" é o título do artigo, sem o Ħ. "Malta Police" ficou com
   chave própria, porque o link vai para o artigo da polícia; o escopo citava só o KOMR e a Malta University.
   **Recomendação:** manter como está.
- **PE-40 (mne-1):** Decisão para o Guilherme: a chave do campeão de 2015/16 ficou "OFK Titograd", com a sigla, como o
   OFK Beograd. "Titograd" sozinho é o nome antigo da cidade e confundiria com o "Budućnost Titograd" da Iugoslávia.
   Pela regra geral seria "Titograd". **Recomendação:** manter como está.
- **PE-41 (nir-1):** 1905/06: a pesquisa de escopo, já aprovada, dava os desempates como 0-0 e 3-3 (nilhist). Usei o 2-2
   do 2º jogo, que está na ficha da Wikipédia com a reportagem do Belfast News Letter de 31/05/1906 e os quatro autores.
   O Guilherme confirma ou manda voltar ao 3-3. **Recomendação:** manter como está: o 2-2 da ficha com o jornal da
   época, com o 3-3 da nilhist na observação.
- **PE-42 (nir-1):** 2007/08, na passagem de 16 para 12 clubes: Larne, Portadown e Donegal Celtic ficaram como não
   rebaixados (D-18: não se candidatou, perdeu o prazo, 13º na lista de entrada). Armagh City e Limavady United ficaram
   como rebaixados (últimos, sem a licença, com a marca R da Wikipédia). Confirmar. **Recomendação:** manter como está
   (D-18).
- **PE-43 (rus-1):** Decisão de identidade para o Guilherme: Torpedo-ZIL (2001 a 2003) e FC Moscow (2004 a 2009). A
   Wikipédia tem um artigo para cada um ("used it to form a new club"), e a identidade 1 os separa. A RSSSF fala em
   troca de nome ("The name change became official on May 28"). Se for para juntar, basta uma FAMILIAS no clubes_rus.py.
   **Recomendação:** manter como está: separados, pela identidade 1.
- **PE-44 (smr-1):** Guilherme: confirmar o vice de 2022/23 e 2023/24. O pacote usa o 2º da liga (Cosmos e La Fiorita);
   a lista de campeões da RSSSF dá o vencedor do play-off do 2º lugar (La Fiorita e Tre Penne), que ficou fora do
   escopo. **Recomendação:** manter como está: o 2º da liga como vice, e o vencedor do play-off do 2º lugar na
   observação.
- **PE-45 (smr-1):** Guilherme ou revisão: confirmar que os clubes da Serie A2 que jogaram o play-off do título (1987/88
   a 1995/96) ficam na classificação final, com uma observação. O vice de 1987/88 (Virtus) e o campeão de 1995/96
   (Libertas) eram clubes da A2. **Recomendação:** manter como está.
- **PE-46 (urs-1):** Confirmar com o Guilherme a identidade de 1938: o Stalinets Leningrad e o Zenit Leningrad jogaram a
   mesma temporada e os links dos dois levam ao artigo do Zenit. O Stalinets ficou como "Zenit Saint Petersburg", que é
   a linhagem pela nota da RSSSF de 1940, e o Zenit de 1938 ficou à parte, como "Zenit Leningrad" (o precedente do
   lux-1). **Recomendação:** manter como está.
- **PE-47 (urs-1):** Krylia Sovetov Moscow: os dois links vermelhos de grafias diferentes ("FC Krylia Sovetov Moscow" em
   1938 e 1940; "SC Krylia Sovetov Moscow" de 1945 a 1948) viraram um clube só, porque a RSSSF chama os dois de "Krylya
   Sovetov Moskva". O Guilherme deve confirmar. O MVO, sem link nem artigo, ficou como "MVO Moscow". **Recomendação:**
   manter como está.
- **PE-48 (wal-1):** País do The New Saints e do Oswestry Town: pus WAL, porque os dois são da federação galesa e jogam
   a liga galesa, com a cidade Oswestry, que fica na Inglaterra. O irl-1 deu ao Derry City o país da sede (NIR). Se o
   Guilherme preferir a sede, os dois passam para ENG, e o ENG tem de entrar no paises.csv. **Recomendação:** manter
   como está: o país da federação em que o clube joga.
- **PE-49 (yug-1):** Decisão do Guilherme: o escopo aprovado falava em 64 edições, mas pede 62 + 1945 + 1945/46 +
   1991/92 = 65. A RSSSF conta os 62 sem o 1945 (da Srbija), e a pesquisa de escopo errou na conta. O pacote tem 65
   edições. Se ele quiser 64, a saída é tirar o 1945 ou outra edição. **Recomendação:** manter como está: 65 edições.
- **PE-50 (yug-1):** Identidade a confirmar: o 'Prishtina' dos anos 1980 (artigo FC Prishtina, país KVX) ficou separado
   do 'Priština' do srb-1 (artigo FK Priština). São dois artigos na Wikipédia, mas podem ser o mesmo clube na história
   do banco. **Recomendação:** manter como está: separados, porque são dois artigos; a observação liga os dois.
- **PE-51 (yug-1):** Identidade a confirmar: o HAŠK ficou como um clube só, embora os links das temporadas alternem
   entre 'HAŠK' (a sociedade) e 'NK HAŠK' (o clube); o 'HAŠK Mladost' de 1933 também entra nele. **Recomendação:**
   manter como está.

## 3a. PE-T1, a hora local (aplicada em 24/12/2026)

Oito agentes, um por grupo de ligas, converteram a hora nas 58 ligas com o módulo novo `coleta/comum-europa/fuso.py`:
198228 horas mudaram, em 48 ligas. Ficaram iguais bel-1, eng-1, gdr-1, ger-1, gre-1, ita-1, rus-1, tch-1, tur-1, yug-1:
as que já convertiam a ESPN e o football-data e não usavam a hora do ogol, e as que não têm hora. Cada liga foi
conferida com outra fonte de hora local (ESPN convertida de UTC, football-data, transfermarkt ou as fichas da
Wikipédia), o importador rodou duas vezes com o mesmo resultado e o teste de carga passou. O número de jogos, gols,
clubes e linhas de classificação não mudou (só o swe-1 perdeu o jogo da PE-52).
Junto foram: as mudanças comuns da seção 4b (o `_consertar` do `nomes_jogadores.py` e o `calendario()` do
`transfermarkt.py`), as decisões PE-52 a PE-54, a grafia "Son Heung-min" no eng-1 e o conserto da ordem do relatório que
dependia de um conjunto (o laço da troca de mando) em 28 importadores. As regras que a conversão ensinou (hora
desconhecida do ogol, temporadas antigas na hora local, erros de 1 hora, fusos dentro do país) estão na docstring do
`fuso.py`.
**Decisões novas da hora local** (o Guilherme aprovou as três recomendações em 25/12/2026):

- **PE-55, encher a hora onde ela falta:** o ogol tem uma hora com cara de jogo em jogos que hoje estão sem hora (cerca
   de 4.600 no eng-1, 6.240 no ger-1, 2.909 no bel-1, 1.571 no tur-1 e 610 no gre-1, quase todos antes da ESPN). Os
   agentes não as puseram, porque onde dá para conferir o ogol erra 1 hora em parte das temporadas (gre-1 2008/09: 28%
   iguais à ESPN). **Recomendação:** pôr só nas temporadas em que o ogol bate com outra fonte em 95% ou mais dos jogos
   conferidos (etapa 4).
- **PE-56, fuso dentro do país:** o esp-1 guarda a hora das Canárias nos jogos do Las Palmas e do Tenerife, o por-1 a
   dos Açores nos do Santa Clara e o urs-1 a de cada cidade, em vez de um fuso só por liga. **Recomendação:** manter (é
   a hora local de verdade do jogo); a docstring do `fuso.py` já diz.
- **PE-57, ordem das fontes de hora:** cada liga tem a sua (rus-1: ESPN, depois ogol; isr-1: ogol, depois ESPN; fra-1,
   por-1, ned-1 e sco-1: football-data, a não ser que a ESPN e o ogol concordem contra ele). **Recomendação:** uma ordem
   só, como na PE-T2: duas fontes que concordam valem contra uma; sem isso, ESPN, depois football-data, depois ogol.
   Aplicar quando a liga for refeita por outro motivo.

**Achados da hora local para a revisão:**

- **Data dos jogos com a hora desconhecida:** em parte deles, a data do ogol está 1 dia antes (alb-1 2023/24, pelo
   transfermarkt; ltu-1 2005, 1ª rodada). São cerca de 3 mil jogos no 3º lote; conferir a data.
- **Horas isoladas a conferir:** fra-1 Olympique de Marseille x Metz (17/02/2002, 09:00 só pela ESPN); bul-1 três jogos
   de 30/09/2012 às 23:00 (o transfermarkt dá 17:00); mkd-1 quatro jogos de 15/03/2026 às 10:00; and-1 três jogos de
   2023/24 às 10:00 e 10:30; geo-1 2024 (14 jogos diferentes do transfermarkt); mda-1 julho de 2017 (14 jogos com 1 hora
   de diferença); aut-1 151 jogos de 1924 a 1964/65 às 09:00-09:30 (ou 13:00 se o ogol estiver em Brasília); sui-1
   1969/70 (temporada mista).
- **esp-1:** o Osasuna x Athletic Bilbao de 29/08/2004 está com o estádio "Estadio de la Cerámica, Villarreal", dado
   pela ESPN (o Osasuna joga no El Sadar).

## 3b. Ajustes da revisão e etapa 4 (25/12/2026)

Ordem do Guilherme e recado da revisão de 25/12/2026: campeonato novo parado; ajuste do que já existe liberado junto com
os consertos da revisão (os altos primeiro); ajuste em liga sem a 1ª revisão antes dela; as 9 ligas do lote 1 da Europa
(urs-1, rus-1, ukr-1, blr-1, kaz-1, geo-1, arm-1, aze-1, mda-1) congeladas, sem commit; só entra o que tem prova e fecha
com a fonte de referência; o que muda campeão, vice ou títulos volta ao Guilherme antes. Regra nova D-228: jogo com
intervalo de datas na página fica sem data, com a nota "data entre ...". A etapa 4 (fontes), que estava rodando, foi
parada; as partes prontas e testadas das ligas liberadas foram reaplicadas, e o resto refeito.

**O que foi feito:**

- **Altos da revisão:** CRO1-001, CRO1-002 e SWE1-001 já estavam corrigidos na etapa 2 (a1bdab5c, seção 4).
- **D-228 nas ligas revisadas:** aut-1 (159 jogos com o dia exato do ogol; 1 fora do intervalo), cyp-1 (522 jogos com a
   nota), hun-1 (16 com a nota), cze-1 (428 sem data, com a nota; `rsssf_cze.jogos(..., dois_dias=True)`), den-1 (60 sem
   data e 60 com o dia do ogol; 4 fora do intervalo), gre-1 (335 com o dia do football-data; 60 trocam o do ogol), sui-1
   e swe-1 (só o relatório), cro-1. Sem caso: eng, esp, ita, ger, fra, por, ned, sco, bel, tur, tch, pol, nor.
- **PE-55 (hora do ogol onde falta, temporadas com 95% de acerto):** eng-1, ger-1, bel-1, tur-1, esp-1 e gre-1 (8.375
   jogos ao todo; gre-1 312). **PE-57** (ordem única das fontes de hora): gre-1 (8 jogos), rou-1 (88), isr-1 (29), irl-1
   (110), nir-1 e wal-1 (com a ESPN casada por dia, par e placar).
- **Autores dos gols:** pol-1 (22.802 pelas fichas do 90minut.pl), lva-1 (4.276 pela RSSSF) e ltu-1 (1.799, com o leitor
   `coleta/lva-1/rsssf_autores.py`).
- **Artilheiros:** fin-1 (105 linhas, de 1930 a 2026, `coleta/fin-1/artilheiros_fontes.py`), and-1, smr-1, gib-1, mlt-1
   e lux-1.
- **PT-020 (por-1):** árbitro em 10.840 jogos (de 1989/90 em diante; 174 árbitros) e público de 4.542 para 10.292, pelas
   fichas do transfermarkt (`coleta/por-1/tm_arbitros.py`), conferido com o ogol em 721 jogos (719 iguais).
- **PT-010 (por-1), em parte:** o Belenenses x Sporting de 1938/39 fica em 26/02/1939, pelo Diário de Lisboa de
   27/02/1939, p. 2 (casacomum.org, cota 05764.028.07194), em `data/coleta/por-1/correcoes/datas.csv`. O de 1939/40
   (Académico do Porto com 2 jogos no mesmo dia) segue sem fonte.
- **CL4-036 (gdr-1), em parte:** o ogol tem a DDR-Oberliga só de 1984/85 a 1990/91
   (`/competicao/liga-da-rep-democratica-alema/1662`): 20 dos 52 clubes ganharam o "ogol:" em `nomes_fonte`. Os outros
   32 seguem sem escudo (o agente 1 roda `baixar_escudos.py --ogol`).
- **PE-23 (irl-1):** os 90 jogos de 1950/51 pela Kreuztabelle da Wikipédia em alemão (somam as 3 tabelas finais, que
   concordam); a mesma fonte consertou 6 placares de 4 temporadas (`CORRIGE_MATRIZ`). O irl-1 ainda não está pronto para
   a 1ª revisão: 8 temporadas da matriz não fecham.
- **yug-1 1936:** Građanski Niš x Građanski Skopje passa de 1-2 para 2-1 (duas fontes); muda a ordem do 5º ao 12º, não
   muda campeão nem vice. 4 placares divergentes ficam, com a nota.
- **Notas da D-228 nas ligas sem a 1ª revisão:** rou-1, srb-1 (151), svn-1 (328 sem data), bih-1, kvx-1 (383), alb-1 (87
   sem data), est-1, and-1, smr-1, gib-1, mlt-1, lux-1 (203), irl-1, nir-1, wal-1, isl-1 e fro-1.
- **Sem mudança:** bul-1, svk-1 e mne-1 (conferidas, nada a ajustar).
- **Não deu:** FR-017, o que falta (o letempsarchives.ch segue em 429; as edições estão anotadas em `fra-1/baixar.py`,
   seção 5); kazhe.lv no lva-1 (a cobertura não fecha); PT-010 de 1939/40.

**Decisões novas** (nenhuma muda campeão, vice ou títulos). **O Guilherme aprovou as sete recomendações em
26/12/2026:** PE-58, PE-59, PE-60 e PE-62 ficam como estão; PE-61, PE-63 e PE-64 foram aplicadas (ver o recado de
26/12 no fim do `pedidos-europa.md`).

- **PE-58, D-228 quando o ogol põe a rodada num dia só:** a página da RSSSF dá o intervalo ("Round 3 [Oct 2-4]") e o
   ogol põe todos os jogos da rodada no mesmo dia (o da rodada, não o do jogo). Os agentes não contaram o ogol como dia
   exato: os jogos ficaram sem data, com a nota "data entre ..." (cze-1 428, svn-1 328, alb-1 87, den-1 60, bih-1 20).
   Onde o ogol dá dias diferentes dentro do intervalo, ou o football-data dá o dia (gre-1 335), o dia ficou.
   **Recomendação:** manter (é a leitura da D-228: o dia da rodada não é o dia do jogo).
- **PE-59, o dia seguinte da RSSSF nos jogos com a hora desconhecida:** no mkd-1 (2005/06 e 2006/07, 348 jogos) e no
   ltu-1 (2005 a 2007, 387 jogos), o ogol dá o dia anterior em toda a temporada (a meia-noite da Europa vista de
   Brasília) e a RSSSF dá o dia seguinte. A data passou a ser a da RSSSF, com a observação, só nas temporadas em que a
   RSSSF confirma o dia seguinte em 95% ou mais (mínimo de 20 jogos), como na PE-55 (`DIA_SEGUINTE_RSSSF`).
   **Recomendação:** manter. A alternativa é deixar a data do ogol, com a observação.
- **PE-60, os outros jogos com a hora desconhecida e o dia em dúvida:** no lva-1 e no ltu-1 sobram 138 jogos em que o
   ogol tem a hora desconhecida e o dia está provavelmente 1 dia antes, mas sem a 2ª fonte que confirme.
   **Recomendação:** manter a data do ogol (a regra: só entra o que fecha com a fonte de referência), com a nota no
   relatório.
- **PE-61, and-1 "Round 12 [Mar 9 or 16]":** a página dá dois dias possíveis, não um intervalo. Hoje os jogos têm a data
   do ogol. **Recomendação:** ficar sem data, com a nota "data 09/03 ou 16/03 (a página dá as duas)", como na D-228,
   quando não houver outra fonte.
- **PE-62, smr-1, artilheiros de uma fonte só:** 1985/86 (Bernardini) e 1998/99 ("Renzi") vêm só da Wikipédia em
   italiano. **Recomendação:** manter, com a fonte na linha.
- **PE-63, a hora do ogol jogo a jogo nas temporadas abaixo de 95%:** cerca de 1.550 jogos em que o ogol e o
   transfermarkt dão a mesma hora, em 6 temporadas que não passaram na PE-55 (ger-1 1986/87, 1989/90 e 1991/92; bel-1
   2004/05; tur-1 2005/06; gre-1 2004/05). Pela PE-T2 (duas fontes que concordam), eles poderiam ter a hora.
   **Recomendação:** pôr, só nos jogos em que as duas concordam.
- **PE-64, pol-1, dois jogos com três horas diferentes:** a ESPN, o football-data e o ogol dão três horas. A PE-57 ao pé
   da letra troca a hora de hoje pela da ESPN. **Recomendação:** aplicar a PE-57 (fica a da ESPN).

**Mudanças comuns propostas** (não aplicadas; ficam para quando o Guilherme liberar mexer em várias ligas):

- um módulo comum de intervalos e datas da D-228 (hoje copiado em svn, bih, kvx, alb, and, smr, srb, swe, hun, cro);
- `escolher_hora` (PE-57) no `fuso.py` (hoje copiada em rou, isr, fra, irl, nir, wal);
- `rsssf_autores.py` e `artilheiros_fontes.py` para `coleta/comum-europa/` (hoje em lva-1, fin-1 e and-1; o
   `documentar.py` já limpa os módulos de mesmo nome entre uma liga e outra);
- no `clubes_gre`, o padrão "Ethnikos A/Astir"; no nor-1, o `FIM_LIGA`.

## 3c. Parecer da revisão de 26/12/2026: as 9 da ex-URSS e os itens comuns

Parecer da revisão de 26/12/2026: 1ª revisão das 9 da ex-URSS, 118 achados (15 altos), decisões D-230 a D-247. Feito
primeiro o código comum (`COMECE-AQUI.md`, seção 4a), depois os altos e as decisões das 9 e os itens comuns em todas as 58
ligas. O detalhe de cada liga está no relatório `docs/coleta/<slug>.md` e na ficha `documentacao/<slug>.md`.

**As 9 da ex-URSS (os 15 altos feitos):**

- **urs-1:** URS1-001 a 012 feitos.
  - URS1-003: 1980 pela RSSSF + ru.
  - D-230: "Volga Gorky" e "Spartak Tbilisi (1946)" com chave própria; D-236: o Dinamo Odessa segue à parte.
  - Artilheiros pelo leitor comum e pela D-75: 1938 Goncharenko 20; 1962 só Mustygin 17 (a RSSSF dá 4 com 16).
  - 41 nomes de época, entre eles Zenit Leningrad 1940-1989.
  - 9 anulados de 1952/53 como n/p.
  - URS1-013 a 015 não são erro.
- **rus-1:** RUS1-001 a 008 feitos.
  - Ordem de 2006, 1993 e 2001 pela RSSSF + ru.
  - 1992 pela D-74.
  - 501 datas pelo transfermarkt e pela RSSSF (334 mudaram).
  - D-231: "Rotor Volgograd (2016)"; D-237: Torpedo-ZIL e Torpedo-Metallurg no FC Moscow.
  - RUS1-009 não feito: o mando do Lokomotiv x Anzhi 2010 tem 3 fontes contra 3 (PE-80).
  - RUS1-010 e 011 não são erro.
- **ukr-1:** UKR1-001 a 006, 008, 009 e 011 feitos.
  - 6 clubes "não caiu".
  - Golden Match de 2006 na fase "Desempate".
  - Metalist x Karpaty 2007/08: derrota para os dois.
  - Zorya x Dnipro 2012/13 com "awd".
  - 211 datas pelo transfermarkt e pela RSSSF.
  - D-232: Karpaty (2020), Metalist (2019) e Obolon (2013) com chave própria.
  - Não feitos:
    - UKR1-007: mando de 8 jogos com 2 fontes contra 3; fica o do ogol, com nota (PE-80);
    - UKR1-010: falta a coluna `observacao` no `clubes.csv` comum (proposta abaixo);
    - UKR1-012: a recarga é do agente 1.
- **blr-1:** BLR1-001 a 005 feitos.
  - 74 datas por 2 fontes.
  - 1.315 datas novas do transfermarkt.
  - Artilheiros com 3 fontes.
  - 35 nomes de época.
  - D-238: um cadastro só em Mogilev.
  - BLR1-006 não feito: Partizan x Neman 2006 tem 2 fontes contra 2 (PE-80).
- **kaz-1:** KAZ1-001 a 021 feitos.
  - Ordem de 2021 e 2004 pela RSSSF + ru.
  - Taraz 2022 e Kyzylzhar 1992 "não caiu".
  - D-239: "Akmola (Stepnogorsk)" para 1997-1999; D-243 em 1996; D-233: "Elimai".
  - 11 placares do transfermarkt.
  - Cerca de 2.100 datas novas do transfermarkt (de 4.955 para 7.163 jogos com data).
  - KAZ1-022 a 024 não são erro.
- **geo-1:** GEO1-001 a 007 feitos.
  - Datas por 2 fontes.
  - 2016 pela D-02 + D-247.
  - Mando de 412 jogos de 1990 a 1993/94 pela RSSSF + ru (PE-81).
  - Nomes de época.
  - D-240 e D-241.
  - GEO1-008 a 011 não são erro.
- **arm-1:** ARM1-001 a 007 e 009 a 012 feitos.
  - D-235: o Pyunik um clube só, com nota; D-234: Kilikia (1992), Lori (2017), Impuls (2009), BKMA (2019) e Araks
    (2002) com chave própria; D-244.
  - 26 "Match awarded." e Shirak x Gandzasar 2011 com "awd".
  - Ara Hakobyan artilheiro de 1998, 2000 e 2003.
  - ARM1-008 espera o Guilherme (PE-79).
  - ARM1-013 a 015 não são erro.
- **aze-1:** AZE1-001 a 009 e 014 feitos.
  - "Não caiu" pela zona.
  - Ordem de 1996/97 e 2012/13 pela RSSSF + ru.
  - D-74 em 1992, 1995/96, 1998/99 e 2009/10.
  - 147 W.O. com "awd".
  - Desempate de 2001.
  - Datas e rodadas do par.
  - AZE1-010 (a recarga) é do agente 1.
  - AZE1-011 a 013 não são erro.
- **mda-1:** MDA1-001 a 004 feitos.
  - D-74 de 2022/23 a 2025/26.
  - D-242: o Steaua de 2004/05 no Rapid Ghidighici.
  - "ULIM" vira "Codru Călărași".
  - Nomes de época.
  - MDA1-005 e 006 não são erro.

As 9 fecham com `testar_carga.py --estrito` (a trava de ordem sem casos). Em cada uma, o importador rodou 2 vezes com o
mesmo md5 e a `carga_varre` deu a mesma saída antes e depois.

Depois, a nota de `datas.data_por_fontes` perdeu o "(a data da rodada)", que não era certo em muitos casos (1 dia de
diferença, par trocado, jogo remarcado). Isso mudou só essa nota em 969 jogos de arm, aze, blr, geo, gre, kaz, mda, rus
e ukr: md5 igual em 2 rodadas e `testar_carga` OK.

**Itens comuns nas outras 49 ligas:**

- **Item 1, rebaixado fora da zona:**
  - "não caiu: <motivo>" em ita, ger, fra, bel, tur, gre, pol, cze, tch, aut, hun, gdr, rou, bul, srb, yug, svn, svk,
    bih, fin, est, lva, ltu, wal e mlt;
  - os readmitidos com "rebaixado em campo, readmitido".
- **Item 2, trava de ordem:**
  - exceções legítimas declaradas: sco, gre, ita, ger, pol, sui, isr, bih, est, irl e smr;
  - erros corrigidos: o Standard 2010/11 (bel-1, o "24.5" lido como 0), Humenné 1999/00 (svk-1), Beitar 1955/56 (isr-1)
    e pol-1 1988/89 e 2001/02;
  - a alb-1 segue com AVISO (PE-73).
- **Item 3, D-74:** svk-1 2006/07, mkd-1 2001/02 e geo-1 (1999/00 a 2003/04 e 2011/12). As outras somas com a metade dos
  pontos esperam a PE-70.
- **Item 4, W.O. sem "awd":** bul-1 38, mkd-1 13, alb-1 7, isr-1 3, kvx-1 1, gdr-1 1, swe-1 1 e smr-1 1. Os "points
  awarded" do irl-1 e do mlt-1 esperam a PE-71.
- **D-245 (revê a PE-58):**
  - o dia de outra fonte dentro do intervalo, com a nota: cze-1 428, svn-1 328, alb-1 72, den-1 60, bih-1 20 (o dia
    volta), mais a nota em aut-1 158, irl-1 176, swe-1 109, isl-1 59, gre-1 335, rou-1 17, wal-1 9 e sui-1 7;
  - D-246 em srb, bih, kvx, est, ltu, wal, gib e lux.
- **D-247:** ita-1 1945/46, ger-1 1938/39 a 1940/41, sui-1 até 1932/33 (293 posições do 3º para baixo), smr-1, bih-1
  1994/95, alb-1 e yug-1 1934/35. Campeão, vice e rebaixados não mudam.
- **Item 6, nomes de época:** bul, yug, srb, bih, est, lva, gdr, tch e hun.

**Não feito (próxima etapa):**

- Nota D-245 que falta:
  - isr-1: 26 cabeçalhos;
  - svk-1: 102 intervalos e 5 "?";
  - bul-1: 65 intervalos;
  - mne-1: 25 intervalos e 4 "?";
  - mkd-1: 1 "?".
- Nomes de época no svk, alb, kvx e mkd.
- Itens 5 e 7 nos Bálcãs: datas do ogol contra 2 fontes, que pedem o calendário do transfermarkt, e o leitor de
  artilheiros.
- Item 5 em bel, tur, nor, pol, sco e por.
- gre-1 2010/11: AEL e Panserraikos ficaram? Conferir na RSSSF grk2011.

**Para o Guilherme (PE-65 a PE-81):**

- **PE-65 (isr-1, muda o campeão de 1985/86):**
  - O pacote dá o Maccabi Haifa campeão. A tabela "Grupo do título" é a de depois da 29ª rodada, copiada do artigo do
    jogo decisivo.
  - A Wikipédia en ("champions = Hapoel Tel Aviv") e a RSSSF (israchamp: "1985/86 Hapoel Tel-Aviv 30 17 8 5 52-26 59")
    dão o Hapoel Tel Aviv.
  - A) Tirar a fase falsa: liga única de 30 rodadas, Hapoel TA campeão com 59, Maccabi Haifa vice com 57.
  - B) Deixar como está.
  - **Recomendação: A.**
- **PE-66 (licença negada ou punição, fora da zona, quando a fonte oficial chama de rebaixamento):**
  - Casos de licença ou punição: sui-1 2001/02 Lugano, Sion e Lausanne; swe-1 2004 Örebro (SWE1-018); cze-1 2025/26
    Karviná; Hertha 1964/65; RWD Molenbeek 2001/02; Polonia 2012/13; ŁKS 2008/09; Iraklis, Kavala e Olympiacos Volos
    2010/11; Udinese e Catania 1954/55; PSG 1971/72; Turnhout 1963/64.
  - Casos de punição: rou-1 Argeș 2008/09, bul-1 Dunav e Chernomorets 1972/73, Spartak Pleven 1982/83, Metalurg 1998/99
    e srb-1 Kolubara 2022/23.
  - A) Rebaixado, com o motivo na observação (como hoje).
  - B) "Não caiu", como quem foi expulso ou desistiu.
  - **Recomendação: A.** O clube jogou a temporada seguinte na divisão de baixo, e a fonte oficial dá rebaixamento. O B
    fica para quem saiu da pirâmide (falência, expulsão, desistência), como já está.
- **PE-67 (D-245 com a fonte que põe a rodada toda num dia):**
  - O ogol põe todos os jogos do intervalo no mesmo dia, o da rodada. A CZE1-002 mostrou que ele fica de 1 a 3 dias fora.
  - Hoje há duas regras:
    - cze-1 428 e den-1 60 estão com o dia do ogol;
    - blr-1 15 (o transfermarkt) e cyp-1 522 estão sem data.
  - A) O dia da fonte, com a nota "...; o ogol põe os N jogos do intervalo nesse dia".
  - B) Sem data (a PE-58 e a RC5-129).
  - C) O dia de cada jogo pelo transfermarkt, onde ele tiver.
  - **Recomendação: C onde o transfermarkt tiver; no resto, B.**
- **PE-68 (o dia da fonte fora do intervalo da página):**
  - O módulo comum deixa sem data, com "...; o ogol dá DD/MM/AAAA, fora dele", como a CONCACAF.
  - Os 24 do alb-1 e 1 do rou-1 ficaram com o dia.
  - **Recomendação: sem data em todos.** A página contradiz a fonte.
- **PE-69 (textos novos para confirmar):**
  - "data 9 ou 16/03 (a página dá as duas)";
  - com o dia de uma fonte: "(a página dá as duas; dia do ogol)";
  - o intervalo com "?": "(a página dá só o intervalo, com "?")".
  - **Recomendação: aprovar.**
- **PE-70 (D-74 nas fases que levam a metade ou os pontos da 1ª fase):**
  - Ligas: mlt-1 1999/00 a 2007/08, est-1 1994/95 a 1997/98, lux-1 1987/88 a 1993/94, ltu-1 1995/96, and-1 2000/01 e
    srb-1 1993/94 a 1995/96. Hoje elas somam as duas fases, com os pontos oficiais (o bônus em `ajuste_pontos`), como o
    bel-1, o rou-1 e o sui-1, que a revisão aceitou.
  - O geo-1 (1999/00 a 2003/04 e 2011/12) passou à tabela da última fase.
  - A) A tabela da última fase em todas, com o bônus em `ajuste_pontos`.
  - B) A soma em todas, com o geo-1 voltando a ela.
  - Campeão e vice não mudam.
  - **Recomendação: B**, o padrão aceito, com menos mudança.
- **PE-71 ("points awarded" sem placar oficial):**
  - Casos: irl-1, 6 jogos; mlt-1 Floriana x Hamrun 1977/78.
  - A) O placar de campo, com os pontos passados em ajuste, como as tabelas (hoje).
  - B) "awd" com o placar de campo.
  - C) "awd" 3-0, que não fecha com nenhuma tabela.
  - **Recomendação: A.**
- **PE-72 (rebaixado sem prova da zona):**
  - Casos: gib-1 2001/02 Rock Wolves, ltu-1 1933 SpVgg Klaipėda e Makabi Kaunas, lux-1 1919/20 US Hollerich.
  - **Recomendação: deixar como está.** Sem a linha da zona, não há prova de que estavam fora dela.
- **PE-73 (alb-1 de 1936 a 1952, 13 casos de ordem):**
  - A) A Wikipédia en (hoje, com AVISO).
  - B) A RSSSF quando ela fecha com os jogos.
  - **Recomendação: B**, porque fecha com os jogos.
- **PE-74 (pontos que divergem, sem 3ª fonte):**
  - srb-1 2022/23 Kolubara: a Wikipédia dá -6 e a RSSSF -9. Com -9, a ordem dos 13º a 15º muda.
  - svk-1 2006/07 Dukla: 27 contra 25.
  - Ficou a Wikipédia. **Recomendação: deixar e buscar uma 3ª fonte.**
- **PE-75 (ita-1, D-247 nas eras antigas, 1898 a 1928/29):**
  - Sem classificação oficial além do campeão.
  - **Recomendação: não aplicar.**
- **PE-76 (troca de nome em dois cadastros):**
  - gdr-1: "Franz Mehring Marga" (1949/50) é o Aktivist Brieske-Senftenberg (Wikipédia de).
  - aut-1: "Nicholson Viena" (1931/32) é o FC Wien (RSSSF oost33).
  - **Recomendação: juntar cada par num cadastro**, com o nome antigo como nome de época (D-29 a, item 3). Nenhum tem
    título.
- **PE-77 (aze-1, D-230):**
  - O İmişli de 2025/26 é o "phoenix club" do MKT-Araz.
  - O Karvan de 2025/26 foi "founded 2022".
  - **Recomendação: chave nova** "İmişli (2022)" e "Karvan Yevlax (2022)". Pesquisar antes Xəzər Lənkəran, Araz-Naxçıvan,
    Göyəzən e Şahdağ.
- **PE-78 (aze-1 1997/98, Kür-Nur):**
  - A RSSSF dá rebaixado; a en diz que desistiu.
  - **Recomendação: como está**, pela RSSSF (a revisão aceitou).
- **PE-79 (artilheiros, D-75):**
  - arm-1 2025/26: Bruno Michel é o artilheiro nas três fontes, mas com 17 (RSSSF), 18 (transfermarkt) e 19 (ru).
    **Recomendação: 17, com nota das outras duas.**
  - aze-1 2000/01: Pasha Aliyev tem 12 na en e 13 na ru. **Recomendação: fica fora até uma 3ª fonte.**
- **PE-80 (mando com as fontes divididas):**
  - RUS1-009 Lokomotiv x Anzhi 2010 (3 contra 3), UKR1-007 (8 jogos) e BLR1-006 Partizan x Neman 2006.
  - Nenhum muda a tabela.
  - **Recomendação: como está, com nota**, até uma 4ª fonte (upl.ua, football.by).
- **PE-81 (só para registro):**
  - UKR1-005: os 113 jogos de 1 dia também foram por 2 fontes contra 1.
  - GEO1-003: a ru pode copiar a RSSSF (a revisão recomendou manter).
  - D-239: o Okzhetpes de 2004 em diante pode ser a linha de Stepnogorsk.
  - Os nomes de chave "Akmola (Stepnogorsk)" e "Kilikia (1992)".
  - mda-1: Vilia e Progresul um clube só.
  - tur-1: 133 horas de 2002/03 a 2004/05 com ogol = transfermarkt, fora da PE-63.
  - **Recomendação: como está.** No tur-1, incluir as 133.

**Mudanças comuns propostas** (pelos agentes; não aplicadas):

- `pacote.py`: a coluna opcional `observacao` em `clubes` (UKR1-010, D-29 a 1).
- `transfermarkt.calendario()`: devolver a rodada.
- `casar()`: desempatar pela data ou pela rodada.
- `votar_nomes`: aceitar dois nomes na mesma temporada.
- `fora_de_campo.ler`:
  - "Originally ended with..." perde o placar de campo;
  - "awarded; abandoned..." sai como interrompido;
  - ler "was awarded to X 3-0" e "played with the result 4–1";
  - "with a score of" sai como placar oficial.
- `rebaixados.notas_rsssf`: a nota "[*]" sem número; "deducted" e "UEFA" não são saída.
- `intervalos`: o parâmetro `mes_inicio`; alinhar o `rodada_num_dia` com a PE-67.
- `wiki_ru`: matriz só com o triângulo; as colunas "ЗГ"/"ПГ"; `{{нп5}}`; "Детали чемпионата".
- `epocas`:
  - siglas de até 4 letras com esqueleto igual;
  - os prefixos BSG, RNK, ASK, PSFC, SFC, HŠK;
  - tirar a cidade do começo do nome.
- `ordem`:
  - `POSTO_NO_FIM` com "posto em Nº";
  - uma chave para "conflito sem 3ª fonte";
  - a posição absoluta na nota.
- `testar_carga`: no ano civil, a data só no próprio ano.
- `wiki_tabela._num`: aceitar decimal.
- `documentar.py`: nomes dos dicionários novos (EXCECOES_ORDEM, PONTO_PARTIDA, BONUS_GRUPO, ORDEM_90MINUT).
- `datas.NOME_FONTE`: football-data e engsoccerdata.

## 4. Achados da revisão abertos para a coleta Europa

Eram 48 abertos em 24/12/2026. **Etapa 2 (24/12/2026, 4 agentes):** 41 corrigidos, 2 não são erro, 2 precisam de decisão
e 3 ficaram para depois (seção 5). O texto completo de cada um está no recado "Pendências da Europa, etapa 2" do
`pedidos-europa.md`; a revisão reconfere e atualiza o `achados.csv`.

- **CRO1-001** (alta, cro-1, 1995/96; 1997/98; 1998/99): B classificação (temporadas com fases) — **corrigido**.
- **CRO1-002** (alta, cro-1, 2005/06; 2009/10; 2010/11; 2011/12): B classificação (desempate) — **corrigido**.
- **SWE1-001** (alta, swe-1, 1919): B classificação (copa) — **corrigido**.
- **CRO1-003** (media, cro-1, 1992/93): C jogos (placar) — **corrigido**.
- **CRO1-004** (media, cro-1, 1995/96): C jogos (mando) — **corrigido**.
- **CRO1-005** (media, cro-1, 2009/10): C jogos (mando e data trocados) — **corrigido**.
- **CRO1-006** (media, cro-1, 2005/06 a 2025/26): C jogos (datas) — **corrigido**.
- **CRO1-007** (media, cro-1, 1995/96): C jogos (datas, pendência da coleta) — **corrigido**.
- **CRO1-009** (media, cro-1, 2012/13): D artilheiros — **corrigido**.
- **CZE1-002** (media, cze-1, 1993/94-2005/06): C datas (ogol) — **corrigido**.
- **RC5-129** (media, cze-1, 1999/00): C datas (cabeçalho de 2 dias da RSSSF) — **corrigido**.
- **FR-009** (media, fra-1, 1948/49-1998/99 (lista)): C datas — **precisa de decisão**.
- **RC5-128** (media, hun-1, 1910/11; 1916/17; 1999/00; 2001/02): E nomes da fonte trocados (regressão do 908f4d62) —
   **corrigido**.
- **RC5-130** (media, ita-1, 1921/22 (CCI)): C jogos duplicados e placar (Giornata zero) — **corrigido**.
- **PT-010** (media, por-1, 1938/39; 1939/40; 1979/80; 1993/94; 1997/98): C datas impossíveis — **fonte para depois**.
- **SWE1-002** (media, swe-1, 1991; 1992): B classificação (D-74) — **corrigido**.
- **SWE1-003** (media, swe-1, 1991; 1992): B classificação rodada a rodada — **corrigido**.
- **SWE1-004** (media, swe-1, 1982; 1984; 1990): B classificação (D-02, play-off do título) — **corrigido**.
- **SWE1-005** (media, swe-1, 1984; 1989): C placar (play-off do título) — **corrigido**.
- **SWE1-006** (media, swe-1, 2004): C jogo decidido fora de campo — **corrigido**.
- **SWE1-007** (media, swe-1, 1943/44; 1953/54): B classificação (números publicados) — **corrigido**.
- **SWE1-008** (media, swe-1, 1998; 2000; 2003; 2004; 2005; 2007; 2008; 2016 a 2019): C datas (ogol) — **corrigido**.
- **SWE1-009** (media, swe-1, 1905): E identidade (copa) — **corrigido**.
- **SWE1-010** (media, swe-1, 1917): E identidade (copa, D-29 a) — **corrigido**.
- **SWE1-011** (media, swe-1, 1905): C jogo anulado (copa) — **corrigido**.
- **BEL1-005** (baixa, bel-1, 1976/77; 2014/15; 1946/47; 1951/52; 1962/63; 2015/16; 2021/22; 2022/23): D artilheiros —
   **corrigido**.
- **CRO1-008** (baixa, cro-1, 2016/17; 2023/24; 2024/25; 2025/26): C jogos (rodada) — **corrigido**.
- **CRO1-010** (baixa, cro-1, 1997/98): D artilheiros — **corrigido**.
- **CRO1-011** (baixa, cro-1, todas): D artilheiros (nomes) — **corrigido**.
- **CRO1-012** (baixa, cro-1, 2011/12): B classificação (clube excluído) — **corrigido**.
- **DEN1-003** (baixa, den-1, 1931/32-1935/36; 1940/41-1944/45; 1953/54; 1956/57; 1989; 2013/14): D artilheiros faltando
   e em dúvida — **não é erro**.
- **FR-017** (baixa, fra-1, 1935/36; 1937/38; 1945/46; 1950/51): C placares com fontes divididas — **corrigido**.
- **CL4-036** (baixa, gdr-1, 1948-1990/91): E escudos faltando — **fonte para depois**.
- **DE-010** (baixa, ger-1, 2001/02 a 2024/25 (36 jogos)): D gols sem autor — **corrigido**.
- **HUN1-020** (baixa, hun-1, 1945/46; 1970/71; 1988/89; 2000/01; 2001/02): F textos (punição, ficha) — **corrigido**.
- **RC5-126** (baixa, hun-1, 2001/02): C datas e W.O. (grupo de rebaixamento) — **corrigido**.
- **RC5-127** (baixa, hun-1, 2014/15; 2015/16; 2020/21; 2023/24; 2025/26): C rodada trocada (ogol) — **corrigido**.
- **RC4-007** (baixa, ita-1, 1906-1924/25 (14 edições)): C datas (eras antigas) — **corrigido**.
- **RC5-131** (baixa, nor-1; tur-1; gre-1; por-1, nor-1 2001; tur-1 2018/19-2023/24; gre-1 2020/21; por-1 2010/11): D
   nomes de jogador com caractere quebrado (fora do RC5-044) — **corrigido**.
- **POL1-004** (baixa, pol-1, 1927-1962): C limite de fonte reaberto (datas, público, autores 1927-1962) — **não é
   erro**.
- **PT-020** (baixa, por-1, todas): C cobertura (árbitro) — **fonte para depois**.
- **SUI1-004** (baixa, sui-1, 1952/53; 1953/54; 1954/55; 1958/59): C rodadas no mesmo dia — **corrigido**.
- **SWE1-012** (baixa, swe-1, 1915): C jogo a mais (copa) — **precisa de decisão**.
- **SWE1-013** (baixa, swe-1, 2026): D artilheiro — **corrigido**.
- **SWE1-014** (baixa, swe-1, 1933/34): B classificação (clube excluído) — **corrigido**.
- **SWE1-015** (baixa, swe-1, 1905): C observação (copa) — **corrigido**.
- **SWE1-016** (baixa, swe-1, 1905 a 1925): E cidade (copa) — **corrigido**.
- **RC5-132** (baixa, tur-1; ger-1; por-1, tur-1 1932-1949; ger-1 1971/72, 1975/76 e outras; por-1 2000/01): D texto da
   fonte no lugar do nome do jogador — **corrigido**.

**Decisões novas da etapa 2** (respondidas em 24/12/2026: o Guilherme aprovou as três recomendações):

- **PE-52 (swe-1, SWE1-012):** a copa de 1915 tem um "Sleipner 1-3 IFK Stockholm" na 1ª eliminatória cuja ficha copia a
   do jogo de 06/09/1914 (mesmo dia, placar e local), impossível em 1915. Opções: A) tirar o jogo; B) manter como IF
   Sleipner (Estocolmo) 1-3 IFK Stockholm, sem data e sem local. **Recomendação:** A.
- **PE-53 (fra-1, FR-009):** 99 datas de 1948/49 a 1998/99 diferem de 1 ou 2 dias entre a base e o transfermarkt/ogol, e
   a 3ª fonte (artigos dos clubes na Wikipédia francesa) se divide. Opções: A) manter a base, com a lista na ficha; B) a
   data do transfermarkt e do ogol (talvez da mesma linhagem); C) corrigir só onde uma 3ª fonte confirmar.
   **Recomendação:** A.
- **PE-54 (swe-1, SWE1-008):** 1998, Örgryte IS 0-1 AIK está com a data do ogol (05/04, a da 1ª rodada), que está
   errada; o transfermarkt dá 11/06 e a RSSSF 12/06, sem 3ª fonte. **Recomendação:** deixar sem data, com as duas datas
   na observação.

## 4a. Achados novos que a etapa 2 encontrou (fora dos 48)

- **swe-1:** o mando das finais do play-off de 1984 e de 1989 diverge entre o ogol e a RSSSF (a Wikipédia sueca não
   diz); e notas da copa que a coleta não trata (1909: IFK Falun x B 1909 decidido por jogador irregular; Mariebergs x
   Eriksdals interrompido por escuridão; 1910: um jogo a conferir).
- **ita-1:** "a tav." na célula da data não ganha a marca awd (1925/26 Verona 0-2 Modena e Udinese 0-2 Novara; 1922/23
   Libertas Palermo 0-2 Ideale Bari); o cabeçalho "Andata&nbsp;(1ª)" não é lido como rodada (1921/22 e talvez outras); a
   varredura ainda mostra clubes com 2 jogos no mesmo dia em 1919/20, 1920/21, 1921/22 e 1927/28.
- **Nomes de jogador com sobra de texto:** den-1 ("0 Peter Møller", "Razak Pimpong 1-", "Thomas Jørgensen '"), bel-1 e
   sui-1 ("Diniz -", "Unai .", "Demir .."), gre-1 (".. Argiriou"), por-1 ("Palatsi (Guimarães goalkeeper)", "....
   Gyano").
- **ger-1:** o conserto do ")" na RSSSF recuperou 683 gols de 1971/72 a 1998/99, e entraram as fichas do transfermarkt
   de 61 jogos de 1999/00 e 2000/01: vale a revisão olhar (mesma causa e mesma fonte do DE-010).

## 4b. Mudanças propostas em arquivos comuns (vão com a PE-T1, que refaz todas as ligas)

- **`coleta/comum-europa/transfermarkt.py`, `calendario()`:** a regex perde os jogos com o link "Match preview" (1/3 da
   Allsvenskan de 1998); a do `coleta/swe-1/tm_swe.py` resolve. Conferir as ligas que usam o leitor comum (por-1, ger-1,
   aut-1).
- **`coleta/comum-europa/nomes_jogadores.py`:** levar para o `_consertar` a decodificação das entidades HTML da ESPN e o
   UTF-8 lido como latin-1 (hoje copiados em tur-1, gre-1 e por-1); e, na regra "mais acentos vence", uma lista de
   grafias erradas do transfermarkt a desconsiderar (ex.: "Robson Ponté", hoje corrigido só no ger-1).
- **`coleta/cze-1/rsssf_cze.py`:** o `jogos(..., dois_dias=True)` novo lê os cabeçalhos de dois dias da RSSSF ("[Nov
   20,21]"); usado só no cze-1. Medir nas outras ligas que usam o leitor (aut, cro, cyp, den, hun, nor, sui, swe, tch).
- **Agente 1, `baixar_escudos.py`:** as páginas da Wikipédia dos 47 clubes do gdr-1 sem escudo, enquanto a DDR-Oberliga
   não tem os calendários do ogol (CL4-036).

## 5. Fontes que ficaram para depois

- **PE-55 (hora do ogol onde ela falta):** **Feito em 25/12** (seção 3b). eng-1, ger-1, bel-1, tur-1 e gre-1 (e as outras com jogos sem hora): pôr a
   hora do ogol só nas temporadas em que ele bate com outra fonte em 95% ou mais dos jogos conferidos.
- **por-1 (PT-010):** **Feito em parte em 25/12** (1938/39; seção 3b).  2 datas (1938/39 Belenenses x Sporting; 1939/40 Académico do Porto com 2 jogos no mesmo dia)
   esperam um jornal português (Diário de Lisboa ou Os Sports, umas 4 edições).
- **por-1 (PT-020):** **Feito em 25/12** (seção 3b). o árbitro de cada jogo, pelas fichas do transfermarkt: cerca de 11 mil fichas desde 1990/91 (9 a
   10 horas de download), em lotes de 2 ou 3 temporadas.
- **gdr-1 (CL4-036):** **Feito em parte em 25/12** (20 dos 52 clubes; seção 3b).  os escudos: achar a DDR-Oberliga no ogol e baixar os cerca de 43 calendários, ou pôr as páginas
   dos 47 clubes no `baixar_escudos.py` (seção 4b).
- **fra-1 (FR-017, o que falta):** 1945/46 Bordeaux x Sète e 1950/51 Lille x Toulouse: as edições do Journal de Genève
   estão achadas (JDG_1950_09_25 p. 6, JDG_1951_02_12 p. 5; provavelmente JDG_1945_09_03 p. 2), mas o letempsarchives.ch
   passou a responder 429. Basta pôr essas edições em JORNAIS no baixar.py.
- **pol-1:** **Feito em 25/12** (seção 3b). os autores dos gols nas fichas do 90minut.pl desde 1988/89 (cerca de 10 mil fichas); de 1927 a 1962 o site
   não tem os autores (POL1-004 não é erro).
- **and-1:** **Feito em 25/12** (seção 3b). Os artilheiros só existem desde 2011/12 (10 temporadas, 11 linhas) e em 6 delas falta o clube. As listas da
   RSSSF ("Topscorer" em algumas páginas) e as tabelas "Regular season top goalscorers" dos artigos ficaram como fonte
   possível para depois.
- **arm-1:** Fonte possível para depois: os autores dos gols na RSSSF (2000, 2002 a 2010 e desde 2022/23). Não foram
   lidos.
- **fin-1:** **Feito em 25/12** (seção 3b). Artilheiros vazios: a lista de artilheiros da RSSSF não foi baixada (fonte possível para depois).
- **kaz-1:** Possível para depois: os autores dos gols de 1997 a 1999 nas rodadas da RSSSF, em outro formato
   ("Antonov'54", "Sveshnikov(15)").
- **ltu-1:** **Feito em 25/12** (seção 3b). Os autores dos gols da RSSSF (em algumas temporadas desde 2004) não foram lidos, como na lva-1.
- **lva-1:** kazhe.lv para os jogos de antes da guerra (1922-1939/40): ficou para depois, como foi decidido. Pede um
   leitor novo e a conferência da cobertura.
- **lva-1:** **Feito em 25/12** (seção 3b). Autores dos gols: a RSSSF tem os de 2002-2006, 2022 e 2026 nas páginas das temporadas. É fonte possível
   para uma rodada futura.
- **rus-1:** Autores dos gols de 1992 a 2006: a RSSSF os traz em todas as rodadas. Fica como fonte possível para um
   leitor próprio depois.

## 6. Para a revisão (falta uma 3ª fonte ou é para conferir)

- **alb-1:** 1961: a RSSSF marca o Vllaznia e o Tomori como rebaixados, mas os dois jogaram a 1962/63 (a liga passou a
   12 clubes). Pela regra do projeto, não caíram.
- **alb-1:** Final Four (2023/24 e 2024/25): os jogos ficam com o mando do ogol (campo neutro, a Arena Kombëtare). A
   RSSSF, por exemplo, escreve Egnatia 1-0 Partizani, e o pacote dá Partizani 0-1 Egnatia.
- **and-1:** 1995/96: a RSSSF dá 25 pontos ao Aldosa (Montanbaldosa), 3 a menos que o V-E-D, sem dar o motivo; a
   Wikipédia dá 28. Ficou o número da RSSSF, com ajuste -3 e nota. A identificação do Montanbaldosa com o Aldosa se
   apoia só no código "ALD" da tabela da Wikipédia e na sequência das tabelas; é fraca.
- **and-1:** Divergências de tabelas publicadas, sem 3ª fonte; ficou a Wikipédia, que fecha com os jogos. 2014/15: a
   RSSSF tira 3 pontos do Encamp, sem o motivo. 2015/16: a Wikipédia tira 3 pontos da Penya Encarnada. 2025/26: a tabela
   da RSSSF dá ao UE Santa Coloma e ao Esperança números que equivalem a um 3-0 ao contrário num jogo entre os dois, e a
   RSSSF não tem as rodadas para conferir.
- **arm-1:** 2024/25: os W.O. do West Armenia e o Gandzasar x Ararat ("DA" no ogol, "Technical result" na RSSSF) ficaram
   com a data do ogol. Alguns tiveram placar de campo anulado; não deu para saber quais não foram jogados.
- **bih-1:** 1995/96: as tabelas da Wikipédia e da RSSSF, iguais entre si, diferem dos jogos (a matriz e a RSSSF, também
   iguais entre si) nos gols de 7 clubes, de 1 a 2 gols. Ficaram os números publicados; falta uma 3ª fonte.
- **bih-1:** 1994/95: Natron Maglaj x Sloboda Tuzla é 3-4 na Wikipédia e 1-3 na RSSSF (Sloboda - Natron 3-1). Ficou o da
   Wikipédia; falta uma 3ª fonte.
- **bih-1:** Artilheiros: Emir Obuća (2002/03) tem 24 gols na ficha do artigo e 23 na tabela do mesmo artigo (ficou 24).
   Faltam o clube de Muharemović (2000/01) e o de Huljev (2001/02), e os artilheiros de 1994/95, 1998/99 e 1999/00.
- **blr-1:** Conferir as chaves: "Rechitsa" é o artigo FC Rechitsa-2014, sem o ano porque o clube foi refundado.
   "SKA-1938 Minsk" fica com o número, porque ele é parte do nome atual do clube (o Energetik-BGU) e não marca uma
   refundação.
- **blr-1:** 2022: na derrota para os dois, a RSSSF conta 3 gols contra o Shakhtyor e contra o Belshina; o pacote grava
   sem gols, como manda o plano. Por isso os gols sofridos dos dois ficam 3 abaixo da RSSSF.
- **est-1:** Lelle SK: pela nota da RSSSF, o de 1996/97 ficou no Pärnu Tervis e o de 1997/98 a 1999 no FC Lelle. O
   artigo FC Lelle da Wikipédia em inglês diz que o Lelle SK é outro clube, renomeado depois JK Tervis Pärnu. Vale a
   revisão olhar.
- **est-1:** 1924: a fase segue a Wikipédia em estoniano (eliminação dupla em quatro rodadas e a final 1-1 e 2-0). A
   RSSSF conta quatro jogos Sport x Kalev como final em melhor de três. Os placares são os mesmos.
- **est-1:** Pela identidade 1, ficam separados o FC Valga (2000-2005) e o Warrior Valga (2006), e o Viljandi Tulevik e
   o FC Viljandi (2011-2012). A RSSSF dá os dois casos como troca de nome.
- **est-1:** 1939/40: os rebaixados seguem a marca da Wikipédia (o SS Kalev Pärnu), porque a temporada seguinte no
   escopo é 1992.
- **fin-1:** Nove temporadas de matriz (1951, 1953, 1958, 1963, 1971, 1973, 1987, 1989 e 1994) e a liga interna da SPL
   de 1946/47 ficam com os números publicados. A matriz da Wikipédia em finlandês é igual à inglesa e não resolve.
- **fin-1:** 1945: 'Visa' (adversário do Porvoon Veikot) e 'T. Yritys' vêm sem link e ficaram com o nome do artigo. A
   qualificação do TUL (Toukolan Teräs 5-1 Käpylän Kunto) só aparece no texto do artigo e entrou sem data.
- **fro-1:** 1994 sem 3ª fonte jogo a jogo: a classificação fica com os números publicados em 4 clubes (GÍ, B68, B36 e
   TB).
- **fro-1:** 1983 e 2004: a ordem oficial veio da RSSSF (POSICAO_OFICIAL), e não da Wikipédia, porque só a da RSSSF
   fecha com os jogos e com o critério de saldo.
- **fro-1:** As datas da RSSSF com um clube em dois jogos no mesmo dia (1960, 1966, 1970, 1971 e 1978) ficaram como
   estão, explicadas. Não há outra fonte com as datas desses anos.
- **geo-1:** 2005/06, Kakheti x Sioni (21ª rodada): o ogol e a matriz da Wikipédia dão 0-2, e ficou o 1-2 da RSSSF, que
   é o único placar que fecha as tabelas da Wikipédia e da RSSSF. É a única troca feita com uma fonte só contra duas; a
   revisão deve olhar.
- **gib-1:** Para a revisão: em 2001/02, 2009/10, 2010/11 e 1998/99, os rebaixados saíram só pela regra, sem motivo nas
   fontes. Em 2001/02 a liga caiu de 8 para 6 clubes, e o Rock Wolves, 6º, saiu enquanto o Lions, 7º, ficou.
- **irl-1:** 1992/93: os rótulos trocados do grupo de cima foram corrigidos por dedução, porque os cinco clubes fecham
   exatamente com as tabelas da RSSSF da 1ª e da 2ª fase e com a da Wikipédia. No grupo de baixo, falta um gol num
   Shamrock Rovers x Bray Wanderers, sem dar para saber qual dos dois jogos: ficam os números publicados.
- **isl-1:** Os desempates de 1966 e 1979: a página da temporada da RSSSF dá Valur 2-2 e 2-1 ÍBK em 1966 e Valur 0-0 ÍA
   e ÍA 2-1 Valur em 1979; a ijshist dá 1-1 e 2-1 em 1966 e 0-0 e 3-1 em 1979. Fica a página da temporada, que tem as
   datas. Falta uma 3ª fonte (a base histórica da KSÍ não foi verificada).
- **isl-1:** Datas e rodadas: o desempate de vaga europeia de 1972 ("[Mar 1973]" na RSSSF) e o de 1980 ficaram sem data,
   e 1 jogo de 1969 também ("[ ]" na RSSSF). Os 8 choques de data que sobraram têm as fontes de acordo.
- **isl-1:** Nome oficial por época (Íslandsmót até 1954, 1. deild de 1955 a 1996, Úrvalsdeild de 1997 a 2021, Besta
   deild karla desde 2022): saiu das páginas da RSSSF. O ano da troca para Úrvalsdeild (1997) não foi conferido numa 2ª
   fonte.
- **kaz-1:** 2011, Aktobe x Astana (10/09/2011): o ogol e a matriz da Wikipédia dão 1-0, mas as tabelas da Wikipédia e
   da RSSSF contam um empate. Ficou o 1-0, porque não há 3ª fonte jogo a jogo.
- **kaz-1:** 2022, Taraz: não está em 2023 e a Wikipédia o marca como rebaixado sem nota, mas a RSSSF não. Ficou
   rebaixado pela regra (não está na temporada seguinte); o motivo está em aberto.
- **kaz-1:** Identidade de 1992 e 1993: a RSSSF diz que o Kokshetau (o Okzhetpes) virou o Azhar em 1993. Os links da
   Wikipédia põem o Azhar no artigo do Zenit. Segui os links, e o Okzhetpes de 1992 aparece como não rebaixado, com
   nota.
- **kvx-1:** 2025/26: as duas tabelas, a da Wikipédia e a da RSSSF, contam o Prishtina e Re 0-0 Drenica (12ª rodada,
   02/11/2025) como 3-0. O ogol e a matriz dão 0-0, e nenhuma fonte diz o motivo. O jogo ficou 0-0 e a classificação
   desses dois clubes ficou com os números publicados (PUBLICADOS_CONFIRMADOS). Se aparecer a fonte do resultado de
   mesa, o jogo pode virar W.O.
- **kvx-1:** 2013/14: segui a nota da Wikipédia (Prishtina -6, por não ter jogado a 33ª rodada, citando o borozani.com;
   fica em 3º com 51 pontos). A RSSSF dá 57 pontos e o Prishtina em 2º. Precisa de uma 3ª fonte.
- **kvx-1:** 2010/11: a RSSSF (tabela e rodadas) e a Wikipédia (tabela e matriz) discordam em 3 placares: Ballkani x
   Ferizaj 5-1 ou 3-1, Liria x Drenica 2-1 ou 2-0, Ballkani x Trepça 6-0 ou 1-0. Ficou a Wikipédia; falta uma 3ª fonte.
- **ltu-1:** 1992/93: Neris 1-1 Kareda no grupo de rebaixamento da matriz da Wikipédia, mas as duas tabelas pedem 2-1.
   Falta uma 3ª fonte jogo a jogo (wildstat ou lfe.lt) para corrigir com fonte.
- **lva-1:** Interskonto 1994: ficou como não rebaixado (8º de 12, fora da zona de queda). Ele não está em 1995 e as
   fontes não dizem por quê. A suposição é que a vaga foi para o Skonto/Metāls, mas falta uma fonte.
- **lva-1:** 1992 e 1993: a matriz da Wikipédia não fecha com a tabela da RSSSF (1992) nem com as duas (1993), e não há
   3ª fonte jogo a jogo.
- **lva-1:** 2026: o Riga FC começa 2027 com −3 pontos (RSSSF). Isso não entra no pacote; fica como aviso para quando
   2027 entrar.
- **mda-1:** Conferir na revisão os links que a identidade 1 juntou: o Victoria Cahul de 1996/97 e 1997/98 liga a
   "CSCA-Rapid Chișinău" (fica no Rapid Ghidighici); o Haiduc-Sporting de 2000/01 liga a "FC Politehnica Chișinău" (fica
   no Politehnica UTM); o FC Hîncești de 2001 a 2003 redireciona para o Petrocub; o Steaua de 2004/05 liga ao "FC Rapid
   Ghidighici (2005–2008)", e o CSCA-Steaua de 2007/08, ao FC Rapid Ghidighici.
- **mda-1:** 1992/93: a RSSSF dá 22 pontos ao FC Tighina, e os jogos e a Wikipédia dão 24 (a punição está só comentada
   na Wikipédia). Ficou 24, sem mudar a ordem; falta uma 3ª fonte.
- **mlt-1:** 2009/10: a Wikipédia dá -10 ao Msida Saint-Joseph, com nota e fonte, e a RSSSF não dá a punição (11
   pontos). Fica a Wikipédia. O Msida caiu dos dois jeitos.
- **mlt-1:** 2011/12: Marsaxlokk 2-2 Tarxien Rainbows (12/02/2012) no ogol e na matriz, mas as duas tabelas contam
   vitória do Tarxien por 2-0. Fica a divergência, sem uma fonte que explique.
- **mlt-1:** 1939/40: o "Tigers" da RSSSF tem link na Wikipédia para o Xewkija Tigers F.C., um clube de Gozo. Segui o
   link (identidade 1), mas parece duvidoso.
- **mne-1:** Para a revisão: em 2008/09 as duas tabelas publicadas não concordam entre si em 4 jogos (Petrovac x Rudar,
   Dečić x Kom, Zeta x Lovćen e Jedinstvo x Lovćen). Ficaram os placares do ogol, cada um com outra fonte a favor; uma
   4ª fonte jogo a jogo resolveria.
- **mne-1:** Para a revisão: em 2023/24 a ficha da Wikipédia dá 16 gols ao Žarko Korać e a RSSSF dá 18; ficou a
   Wikipédia. Em 2024/25 a tabela "Top goalscorers" dá 8 gols a ele e a ficha dá 16 (a RSSSF também dá 16).
- **nir-1:** 1983/84 (Larne, 2 pontos) e 1993/94 (Omagh Town, 9 pontos): a Wikipédia desconta os pontos e a RSSSF não, e
   a classificação ficou com a Wikipédia. Para a revisão.
- **nir-1:** A ESPN de 2025/26 só tem 54 jogos, vários com placar 0-0 de reserva. Esses jogos só aparecem como 'placar
   diferente na ESPN' no relatório, sem mudar nada.
- **rus-1:** Regra nova de datas até 2006: fica a da RSSSF quando difere 2 dias ou mais da do ogol (179 jogos). As 314
   diferenças de um dia ficam com o ogol, sem 3ª fonte.
- **rus-1:** ESPN com erro em 3 jogos de 2011/12 (2 com o mando invertido e um CSKA 3-2 Dinamo que não houve) e no Anzhi
   x Lokomotiv de 2010: esses jogos ficaram sem a ESPN, e o placar é o do ogol com a RSSSF e a matriz.
- **smr-1:** 1985/86, 1986/87 e 1992/93: a matriz da Wikipédia é a única fonte dos jogos e não fecha com as tabelas, que
   concordam entre si; a classificação fica com os números publicados. Só uma fonte nova jogo a jogo resolveria. Em
   1985/86 seria preciso o resto das rodadas, que a RSSSF não tem.
- **smr-1:** Sem artilheiros no pacote: a RSSSF só os dá em 1990/91, 1997/98, 1998/99, 2003/04 e 2004/05, e a Wikipédia
   em poucos artigos. Ficou de fora por ser parcial.
- **smr-1:** Para a revisão: a ordem dos empatados segue a RSSSF (pelo confronto direto) e não a Wikipédia em 3 tabelas
   (2014/15 grupo A, 2018/19 grupo Q1, 2020/21).
- **urs-1:** Os jogos anulados do CDSA (1952, 3 jogos) e do MVO (1953, 6 jogos) não estão na RSSSF, na matriz da
   Wikipédia nem no ogol (vazio antes de 1970). Ficaram de fora, com a explicação no relatório. A tarefa pedia esses
   jogos como n/p, mas só os do Lokomotiv Tbilisi (1940) e o do Žalgiris (1990) existem nas fontes.
- **urs-1:** 1991: a tabela não marca rebaixados, porque a URSS acabou. Ficou sem rebaixados, com a explicação no
   relatório.
- **urs-1:** Para a revisão (erro de outra fonte, não de outra liga): a matriz da Wikipédia de 1980 está errada em 91
   placares, e o ogol confirma a RSSSF em todos. A tabela da RSSSF de 1960 conta o CSKA x Dinamo Kiev (vitória dada ao
   Dinamo, segundo a Wikipédia) como empate.
- **yug-1:** Identidade sem fonte: o Jedinstvo (Smederevo) de 1945/46 (o antigo Železničar Smederevo, segundo a RSSSF)
   ficou com chave própria, porque não há artigo do 1945/46 com o link.
- **yug-1:** 1987/88: a matriz da Wikipédia não fecha com as tabelas (que concordam entre si) no Partizan, no Sloboda
   Tuzla e no Vardar. Ficam os números publicados; falta uma 3ª fonte jogo a jogo.
- **yug-1:** 1990/91 e 1991/92: 3 empates sem o vencedor dos pênaltis. A classificação fica com os pontos oficiais da
   tabela, com a observação na linha.
- **yug-1:** O mata-mata (1923 a 1926, 1932, 1936 e 1945) não foi conferido com as chaves da Wikipédia: a única fonte
   jogo a jogo é a RSSSF.

## 7. Para o agente 1 e para a revisão

- **1ª revisão (25/12/2026):** prontas, com os ajustes feitos: rou-1, svn-1, svk-1, bul-1, srb-1, yug-1, isr-1, isl-1, lva-1, bih-1, kvx-1, fin-1, fro-1, alb-1, mkd-1, ltu-1, gib-1, and-1, mlt-1, est-1, nir-1, lux-1, mne-1, wal-1, smr-1. Ainda não: irl-1 (8 temporadas da matriz não fecham). Congeladas pela revisão: urs-1, rus-1, ukr-1, blr-1, kaz-1, geo-1, arm-1, aze-1, mda-1.
- **1ª revisão (antes):** 35 das 58 ligas da Europa ainda não a tiveram (rou-1, ukr-1, aze-1, isr-1, svn-1, svk-1, bul-1, srb-1,
   yug-1, rus-1 e as 25 do multiagente além delas: isl, irl, arm, lva, bih, kvx, fin, kaz, mda, fro, alb, mkd, blr, ltu,
   gib, and, mlt, est, geo, nir, lux, mne, wal, smr e urs). Pela regra do projeto, liga nova só vai ao site depois dela.
- **Carga:** as ligas da fase 1 ainda não carregadas; os pacotes refeitos em 24/12 (alb, bul, cyp, gre, isr, ita, lux,
   gib, mda, mne, svn) pedem recarga se já estiverem no banco.
- **Mesmo clube em dois pacotes:** Bohemian, Shelbourne e Derry City (irl-1 e nir-1), Vardar e Gragjanski Skopje (bul-1,
   yug-1, mkd-1) e os 40 clubes da URSS com as chaves das ex-repúblicas: conferir que o carregador os junta.
- **Meio ponto:** o lux-1 (1987/88 a 1993/94) tem 20 linhas com os pontos vazios, esperando o banco aceitar fração (como
   o chn-1).
- **Pamir (urs-1):** a chave "Pamir Dushanbe" do tjk-1, mas o link da Wikipédia do Pamir soviético vai para o artigo
   "CSKA Pamir Dushanbe": combinar com o agente da Ásia.

