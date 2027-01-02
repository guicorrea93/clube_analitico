"""Revisão AS27 (02/01/2027): grava os achados das 6 ligas do grupo (tls-1, sri-1, yem-1, pak-1, gum-1, nmi-1) em
SCRATCH/RC6/achados_<PREFIXO>.csv, com o cabeçalho do docs/revisao/achados.csv. Só escreve no scratchpad.
Uso (raiz): python -I revisao/SRI1/gera_csv_as27.py"""
import csv

S = 'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/'
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
C = 'coleta-asia'

A = {}

A['TLS1'] = [
    ('tls-1', 'F documentação', 'todas', '',
     'ficha coleta/comum-asia/documentacao/tls-1.md no ada501ca2: "último commit do pacote: 0162574f", "Rebaixados marcados na classificação: 0 em 0 edições", a pendência dos artilheiros de antes da D-75 ("Artilheiros só pela Wikipédia")',
     'o pacote do ada501ca2 tem 14 rebaixados (2016 a 2026) e 4 artilheiros; o commit não regerou a ficha (as outras 5 ligas do lote regeraram) | SUGESTÃO: rodar python coleta/comum-asia/documentar.py para a tls-1 e pôr a ficha no mesmo commit; mexer em: só rodar o gerador (a ficha é gerada)',
     'git show ada501ca2 --stat (a ficha não está); git show ada501ca2:coleta/comum-asia/documentacao/tls-1.md (seções 1, 6 e 9)',
     'baixa', C, 'aberto'),
    ('tls-1', 'D artilheiros', '2026', 'Benfica Laulara',
     'sem artilheiro em 2026 (D-75: "o artigo da temporada dá 7 gols ao Ítalo Pimentel e a tabela dá 8")',
     'Rafa FM (imprensa de Timor, 23/07/2026): "Italo Soares Pimental sai hanesan mellór markador ho golu ualu" (8 gols), com os 8 gols jogo a jogo (1 Porto Taibesse, 2 DIT, 2 Karketu, 1 Emmanuel, 1 Coração, 1 Aitana); a Wikipédia en (artigo da Primeira Divisão, "Top scorers") dá 8; a pt ("artilheiro = Ítalo Soares Pimentel (SL Benfica) (8 golos)") cita a Rafa FM | SUGESTÃO: artilheiro 2026 Ítalo Pimentel (Benfica Laulara) 8, com as duas fontes (D-75); mexer em: coleta/tls-1/explicacoes.py (artilheiros) e importar.py',
     'https://rafa.tl/italo-soares-pimental-sai-mellor-markador-ho-golu-ualu/ ; https://en.wikipedia.org/wiki/Liga_Futebol_Amadora_Primeira_Divis%C3%A3o (Top scorers)',
     'baixa', C, 'aberto'),
    ('tls-1', 'D artilheiros e grafias', '2021', 'Assalam',
     'gols.csv: "Hasan Costa" 4 gols (2021-0002, 2021-0013) e "Husen Costa" 1 (2021-0009, 72\'), os dois do Assalam; "Augusto da Costa" (2021-0016) e "Augustu da Costa" (2021-0020), Assalam; artilheiros de 2021: só Daniel Adade e Francyatma Kefi (5)',
     'a Wikipédia en (Top scorers de 2021) dá três com 5 gols: Daniel Adade, Hasan Costa e Francyatma Kefi; com o "Husen Costa" (mesmo clube, mesma temporada, uma letra) o Hasan Costa soma 5, e a soma dos autores da RSSSF (52 de 52) passa a conferir com a en nos três | SUGESTÃO: juntar "Husen Costa" -> "Hasan Costa" e "Augustu da Costa" -> "Augusto da Costa" (regra do mesmo clube e temporada); Hasan Costa (Assalam) 5 entra como artilheiro empatado de 2021; mexer em: coleta/tls-1/explicacoes.py (grafias dos autores) e importar.py',
     'https://www.rsssf.org/tableso/oosttim2022.html (rodadas 2, 4 e 6) ; https://en.wikipedia.org/wiki/Liga_Futebol_Amadora_Primeira_Divis%C3%A3o (Top scorers, 2021)',
     'baixa', C, 'aberto'),
    ('tls-1', 'B rebaixados', '2026', 'Coração; Assalam',
     '7º Coração e 8º Assalam sem a marca, com a nota "a RSSSF dá Relegated (o 7º ao 10º); a en e a fr dão só o 9º e o 10º; a temporada 2027 decide"; 9º AS Marca e 10º Aitana rebaixados',
     'terceira fonte, que a coleta não usou: a Wikipédia pt "Campeonato Timorense de Futebol de 2026" também marca só Marca FC e Aitana ("Rebaixados para 2ª Divisão de 2027") e diz "as duas piores equipes ... serão rebaixadas"; a RSSSF (atualizada) segue com o 7º ao 10º "Relegated"; a temporada 2027 ainda não começou | SUGESTÃO: fica como está (três Wikipédias contra a RSSSF), e a nota ganha a pt; reabrir quando sair a 2027; mexer em: coleta/tls-1/explicacoes.py (nota de 2026)',
     'https://pt.wikipedia.org/wiki/Campeonato_Timorense_de_Futebol_de_2026 ; https://www.rsssf.org/tableso/oosttim2026.html',
     'baixa', C, 'nao-e-erro'),
    ('tls-1', 'A/B campeões, vices e tabelas', 'todas', '',
     '8 campeões, 8 vices; 68 linhas de classificação',
     'Wikipédia pt (fonte que a coleta não usou): a lista "Campeões" (campeão, vice e 3º das 8 edições) bate em 8 de 8 nas três colunas; as tabelas dos 8 artigos das temporadas batem nas 68 linhas (V, E, D, GP, GC). A pt põe o Boavista (2021) e o Lalenok (2023), que desistiram antes de jogar, como últimos "(R)": no pacote ficam fora (regra da coleta), e isso está certo | SUGESTÃO: nada',
     'https://pt.wikipedia.org/wiki/Liga_Futebol_Timor-Leste ; revisao/TLS1/comparar_ptwiki.txt',
     'baixa', C, 'nao-e-erro'),
    ('tls-1', 'C jogos, datas e mando', '2025; 2026', '',
     '90 jogos de 2025 e 2026 (mando e datas da RSSSF)',
     'Wikipédia pt (footballbox dos 90 jogos): datas 90 de 90, placares 88 de 90 (2026-0025 e 2026-0043 vêm trocados na pt, e a tabela da própria pt confirma a RSSSF); transfermarkt TLE1 (só tem 2026): placares 45 de 45, datas 41 de 44 (2026-0004 é o D-259; 0011 e 0020 um dia ou três). Mando: a pt põe o outro clube na frente em 6 jogos de 2025 e 9 de 2026 (todos no Municipal de Díli); em 2025-0008 e 0010 ogol e pt contra RSSSF e matriz da en; Emmanuel x Aitana de 27/06/2026: RSSSF e pt dão o Emmanuel, ogol e transfermarkt o Aitana. Nenhum par tem prova que vire o mando | SUGESTÃO: fica (D-266 continua nos dois mandos da PENDENCIAS)',
     'revisao/TLS1/comparar_ptjogos.txt ; revisao/TLS1/comparar_tm.txt ; https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/TLE1/saison_id/2025',
     'baixa', C, 'nao-e-erro'),
    ('tls-1', 'C hora (fonte nova)', '2025; 2026', '',
     'hora vazia em todos os 371 jogos (cobertura 0%)',
     'a Wikipédia pt dá a hora dos 90 jogos de 2025 e 2026 (ex.: 21/05/2026 Karketu Dili 4-2 Marca, 17:00), com o link do relatório da LFTL no Facebook em cada jogo; o transfermarkt TLE1 também mostra a hora em 2026 | SUGESTÃO: fonte nova para a hora de 2025 e 2026 (só onde pt e transfermarkt dão a mesma hora, como a D-251); mexer em: coleta/tls-1/fontes.py (nova fonte) e importar.py',
     'https://pt.wikipedia.org/wiki/Campeonato_Timorense_de_Futebol_de_2025 ; https://pt.wikipedia.org/wiki/Campeonato_Timorense_de_Futebol_de_2026',
     'baixa', C, 'aberto'),
]

A['SRI1'] = [
    ('sri-1', 'B rebaixados (D-269)', '2003', 'Matara City SC',
     '2003 14º Matara City SC sem a marca (a coleta tirou: "readmitido"; jogou 2004/05)',
     'RSSSF srilanka04, Final Table de 2003: "14.Matara SC 28 ... 21 Relegated", "15.Hyline SC ... Relegated"; a página não diz que o rebaixamento foi anulado (não há "annulled"/"revoked"); a liga foi de 15 (o Pettah United "withdrew for financial reasons") para 16 em 2004/05 (srilanka05) e o Matara ficou. É o caso da D-269 (caiu no campo e ficou pela desistência de outro), não o dos rebaixamentos anulados da BHR1-001 | SUGESTÃO: Matara City "rebaixado" em 2003, com a nota "ficou na 1ª divisão de 2004/05 (a liga foi a 16 e o Pettah United desistiu)"; mexer em: coleta/sri-1/explicacoes.py (dicionário de rebaixados: a linha (2003, Matara City SC) volta a True com a nota)',
     'https://www.rsssf.org/tabless/srilanka04.html (2003 Final Table) ; https://www.rsssf.org/tabless/srilanka05.html',
     'alta', C, 'aberto'),
    ('sri-1', 'A vice (pergunta SRI1-D1)', '1997', 'Renown SC (Colombo)',
     '1997 só o campeão (Saunders SC), sem vice; a observação já cita a página srilanka97 ("ainda não entram")',
     'RSSSF srilanka97 (Bristol League 1997): "Playoff Semifinals Saunders 2-1 Police, Renown 1-0 Ratnams; Final [Mar 1] Saunders SC bt Renown SC"; "Top of table: 1.Saunders 46, 2.Ratnams 45, 3.Renown 42, 4.Police 42"; "Relegated: Super Beach SC, Sunny Mount SC, Colpetty United SC, Pelicans SC". O campeão da final é o da lista | SUGESTÃO: vice Renown SC (Colombo) pelo perdedor da final (D-02), com a nota; mexer em: coleta/sri-1/explicacoes.py e campeoes.py (vice de 1997) — espera a resposta do Guilherme (SRI1-D1)',
     'https://www.rsssf.org/tabless/srilanka97.html',
     'media', C, 'aberto'),
    ('sri-1', 'B ordem (D-295, RC5-597)', '2007', "New Young's FC; Negombo Youth SC",
     "2007: 3º New Young's FC, 4º Negombo Youth SC (os dois perderam a semifinal; a ordem é a dos pontos da primeira fase: 23 x 22)",
     "sem isento, vale a campanha toda com os mata-matas (D-295): Negombo 10 jogos 22 pts 22-9 + semifinal 2-2 com o Saunders (4-5 nos pênaltis) = 11 jogos, 23 pts, 24-11 (+13); New Young's 23 pts 23-11 + semifinal 1-3 com o Ratnam = 11 jogos, 23 pts, 24-14 (+10): o Negombo fica em 3º pelo saldo. Não houve disputa do 3º. É o defeito do código comum já conhecido (RC5-597: _ordem_eliminados usa a D-268 sem isento); as outras edições em fases (1988, 1989, 1997/98, 1998/99, 2008, 2009, 2013) dão a mesma ordem pelas duas regras | SUGESTÃO: Negombo Youth 3º, New Young's 4º; mexer em: coleta/sri-1/parte2.py (_ordem_eliminados, bloco de regras comuns)",
     'https://www.rsssf.org/tabless/srilanka08.html (2007: grupos, semifinais de 03 e 04/11/2007)',
     'media', C, 'aberto'),
    ('sri-1', 'C awd sem placar', '1989; 2003', 'Saunders SC',
     '1989-0018 Saunders SC x Ratnam SC (semifinal) e 2003-0111 Jupiters SC x Saunders SC: resultado_especial "awd" com os gols vazios; o vencedor (Saunders) só na observação',
     'o plano de coleta (Jogos especiais): em "awd" os gols vazios são a "derrota para os dois"; aqui a página dá a vitória a um lado ("awarded to Saunders as Ratnam refused to (continue?) play"; "awarded to Saunders due to ineligible player") | SUGESTÃO: gravar o vencedor num campo que a carga leia (wo_m/wo_v, como a nmi-1 2011-0001, ou a convenção que o agente 1 escolher para "vitória dada sem placar"); o caso existe em outras ligas (ex.: ban-1, 241 "awd" com "vitória dada" na observação): vai ao código comum; mexer em: coleta/sri-1/importar.py (resultado_especial dos jogos dados sem placar)',
     'https://www.rsssf.org/tabless/srilanka89.html ; https://www.rsssf.org/tabless/srilanka04.html ; docs/coleta/plano-de-coleta.md (Jogos especiais)',
     'baixa', C, 'aberto'),
    ('sri-1', 'B rebaixados (conferidos)', 'todas', '',
     '42 rebaixados em 14 edições',
     'conferidos edição a edição com a página da RSSSF e a temporada seguinte: 2000/01 (os 8 de baixo, reforma de 22 para 16 clubes: a srilanka02 os põe na "Second Level 2001/02"; como a D-113 e a D-290), 2001/02 (Cooray, repescagem), 2003 (Hyline; Matara é a SRI1-001), 2004/05 (6, "bottom-6 relegated to Segment B"), 2005/06 (Jupiters e Java Lane, "Segment B 2006/07"), 2006/07 (nenhum: "Relegations not effective due to extension"), 2007, 2008, 2009, 2010/11, 2011/12 (2 cada, "Relegated"), 2014/15 (nenhum: "eventually no clubs were relegated"), 2015 (3), 2016/17 (2: "decided to relegate only two clubs instead of four"), 2017/18 (2), 2018/19 (Crystal Palace e Negombo no campo; Matara, Solid, Java Lane, Pelicans e Saunders pela reforma: "only the top-8, Air Force and New Young\'s remained"; os 10 da Super League de 2021 confirmam). Excluídos sem posição (Don Bosco 2015, Super Sun 2018/19) fora, certo | SUGESTÃO: nada',
     'https://www.rsssf.org/tabless/srilanka02.html ; srilanka05.html ; srilanka07.html ; srilanka2014.html ; srilanka2017.html ; srilanka2019.html ; srilanka2022.html',
     'baixa', C, 'nao-e-erro'),
    ('sri-1', 'A vice', '2013', 'Renown SC (Colombo)',
     '2013 vice Renown SC (Colombo)',
     'a lista de campeões da Wikipédia en ("2013–14: Air Force SC, Ratnam SC") dá o Ratnam como vice; a final da RSSSF é "Renown 0-1 SL Air Force" (22/12/2013, Kalutara) e o artigo da temporada na en diz "Air Force SC defeated Renown SC 1–0 in the final"; o Ratnam caiu nas quartas. O pacote está certo | SUGESTÃO: nada',
     'https://www.rsssf.org/tabless/srilanka2013.html (Final) ; https://en.wikipedia.org/wiki/2013_Sri_Lanka_Football_Premier_League',
     'baixa', C, 'nao-e-erro'),
]

A['YEM1'] = [
    ('yem-1', 'E identidade', '1990/91 a 2019/20', 'Al-Zohra; 22 May',
     'dois clubes: Al-Zohra (Sanaa, de 1990/91 a 2000/01, rebaixado em 2000/01) e 22 May (Sanaa, de 2002/03 em diante)',
     'indícios de que são o mesmo clube, sem prova: a Wikipédia ar (lista de campeões do Norte, 1979/80) liga o "الزهراء اليمني" (Al-Zuhra) ao artigo "نادي 22 مايو"; o 22 May é "fundado em 2001" (artigos ar e en, pelo kooora team=1761), o ano depois da última temporada do Al-Zohra; o Muhammad al-Azazy, artilheiro de 1993/94 pelo Al-Zohra, marca pelo 22 May de 2002/03 em diante (explicacoes.NOME_JOGADOR). A coleta não registrou a dúvida (clubes_yem.py só diz "Al-Zohra = Al-Zuhra; 22 May = May 22") | SUGESTÃO: procurar a história do clube (kooora team=1761, imprensa iemenita); com prova de troca de nome, um clube só (D-29 a 1); com refundação, fica como está (D-29 a 2); sem prova, D-266; mexer em: coleta/yem-1/clubes_yem.py (docstring e regra)',
     'https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A_%D8%A7%D9%84%D9%8A%D9%85%D9%86%D9%8A (1979-80) ; https://ar.wikipedia.org/wiki/%D9%86%D8%A7%D8%AF%D9%8A_22_%D9%85%D8%A7%D9%8A%D9%88 ; https://www.kooora.com/?team=1761',
     'baixa', C, 'aberto'),
    ('yem-1', 'A vices e 3º', 'todas', '',
     '25 edições com vice; 3º de 24 edições',
     'Wikipédia ar (lista "أبطال الدوري اليمني", fonte que a coleta não usou): os 25 vices batem (22 pela ar, de 1990/91 a 2013/14, e 2019/20, 2021 e 2023/24 pela en); o 3º bate em 22 de 24 e difere em 1997/98 (ar Al-Shula, pacote Al-Sha\'ab de Ibb) e 2002 (ar Al-Hilal, pacote Al-Sha\'ab de Ibb): nas duas vale a tabela da RSSSF (1997/98: 3.Al-Sha\'ab 45, 5.Al-Shoala 41; 2002: Al-Sha\'ab 42 +10 e Al-Hilal 42 +8). A lista ar é a mesma da en linha a linha (inclusive nos dois 3º e nos artilheiros): não conta como segunda fonte (D-312 pede divergência em outras temporadas) | SUGESTÃO: nada',
     'https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A_%D8%A7%D9%84%D9%8A%D9%85%D9%86%D9%8A ; https://www.rsssf.org/tablesy/yemen98.html ; yemen02.html',
     'baixa', C, 'nao-e-erro'),
    ('yem-1', 'B rebaixados (conferidos)', 'todas', '',
     '86 rebaixados em 24 edições',
     'conferidos edição a edição com a RSSSF e a temporada seguinte: 1990/91 (os 16 de baixo dos grupos para a 2ª divisão de 1991/92, como a D-113), 1991/92, 1993/94 (4), 1994/95 a 1998/99 (2), 1999/00 (Sharara e Shamsan, repescagem), 2000/01 (4), 2002 (4), 2002/03 e 2003/04 (2; a nota de 2003/04 "revoked their decisions on ... annulment of relegations" confirma os de 2002/03), 2005 (Al-Wahda na repescagem + 3), 2006 a 2013/14 (4 cada; 2007 Al-Tilal na repescagem), 2010/11 (Al-Wahda de Sanaa; Al-Rasheed, Al-Saqr e Hassan "excluded", sem posição, fora), 2021 (Shabab Al-Jeel, repescagem), 2023/24 (Samoon e Al-Sha\'ab de Ibb; Al-Saqr e Al-Taliya "excluded after two no-shows", fora); 2014/15 (abandonada) e 2019/20 sem rebaixamento | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesy/yemen91.html ; yemen04.html ; yemen05.html ; yemen07.html ; yemen2011.html ; yemen2022.html ; yemen2024.html',
     'baixa', C, 'nao-e-erro'),
    ('yem-1', 'B ordem (D-295)', '1990/91; 1999/00; 2019/20; 2021; 2023/24', '',
     'ordem dos eliminados nas fases finais',
     'a disputa do 3º decide o 3º e o 4º em 1990/91, 1999/00 (Al-Wahda 3-2 no agregado), 2021 e 2023/24 (pênaltis), como a D-295 manda; 2019/20 (semifinalistas sem disputa do 3º): Al-Tilal 3º pela última fase de liga (7 x 5) e também pela campanha toda por jogo (19/7 x 14/6); não achei caso do RC5-597 nesta liga | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesy/yemen00.html ; yemen2020.html ; yemen2022.html ; yemen2024.html',
     'baixa', C, 'nao-e-erro'),
    ('yem-1', 'D grafias (D-313)', '2002/03; 2003/04; 2005', '',
     '33 grafias de autores juntadas (explicacoes.NOME_JOGADOR, chave clube + nome)',
     'todas no mesmo clube e nas três edições seguidas que têm autores (2002/03, 2003/04, 2005; não houve 2004): cabem na D-313 ("mesmo clube em temporadas seguidas") | SUGESTÃO: nada',
     'coleta/yem-1/explicacoes.py (NOME_JOGADOR)',
     'baixa', C, 'nao-e-erro'),
]

A['PAK1'] = [
    ('pak-1', 'C jogo sem resultado', '2005', 'Afghan Chaman; Panther Club',
     '2005-0001 Afghan Chaman x Panther Club: gols vazios e resultado_especial vazio (o único jogo assim no pacote); a observação diz "vitória do Afghan Chaman (RSSSF: bt)"',
     'RSSSF paki05: "Afghan Club bt Panther Club" ("missing goals of 1 match"); a tabela da RSSSF conta a vitória (Afghan 22 jogos, 11 vitórias; Panther 22 jogos, 14 derrotas) e os jogos do pacote dão 21 jogos aos dois (Afghan 10 vitórias) | SUGESTÃO: resultado_especial "vit_m" (vitória sem placar conhecido, como a nmi-1 e o plano pedem para o "bt"); mexer em: coleta/pak-1/importar.py (leitura do "bt" na lista da RSSSF)',
     'https://www.rsssf.org/tablesp/paki05.html ; revisao/PAK1/fecha_tabela.py (2005)',
     'media', C, 'aberto'),
    ('pak-1', 'C awd sem placar', '2000', 'Habib Bank; Pakistan Navy',
     '2000-0037 Pakistan Navy x Habib Bank (semifinal): "awd" com os gols vazios; o vencedor (Habib Bank) só na observação',
     'RSSSF paki00: "abandoned at 0-0 in 53\' after Navy refused to continue following a red card; awarded to HBL"; pelo plano de coleta, "awd" com gols vazios é a "derrota para os dois" | SUGESTÃO: o mesmo da SRI1-004 (gravar o vencedor: wo_v ou a convenção do agente 1); mexer em: coleta/pak-1/importar.py',
     'https://www.rsssf.org/tablesp/paki00.html ; docs/coleta/plano-de-coleta.md (Jogos especiais)',
     'baixa', C, 'aberto'),
    ('pak-1', 'B ordem (D-295, RC5-597)', '2000', 'Karachi Port Trust; WAPDA',
     '2000: 6º Karachi Port Trust, 7º WAPDA (os dois caíram nas quartas; a ordem é a da fase de grupos: KPT 3 pts 3-2, WAPDA 3 pts 4-4)',
     'sem isento, a campanha toda com os mata-matas (D-295): KPT grupo 3-2 + oitavas 1-0 KRL + quartas 1-3 Habib Bank = 4 jogos, 6 pts, 5-5 (0); WAPDA grupo 4-4 + oitavas 2-0 PAF + quartas 1-2 Navy = 4 jogos, 6 pts, 7-6 (+1): o WAPDA fica à frente. Mesmo defeito do código comum (RC5-597); o 3º e o pódio não mudam | SUGESTÃO: WAPDA 6º, KPT 7º (e refazer as outras edições em fases pelo código novo: 1957, 1960, 1961/62, 1984, 1997-1, 1999, 2001, 2003); mexer em: coleta/pak-1/parte2.py (_ordem_eliminados)',
     'https://www.rsssf.org/tablesp/paki00.html',
     'media', C, 'aberto'),
    ('pak-1', 'E identidade (pergunta PAK1-D1)', '1948 a 1980', 'Karachi',
     'um clube "Karachi": vice em 1960, 1961/62, 1962, 1969, 1971 e campeão em 1963, 1964/65, 1966, 1973 ("Karachi Yellow"), 1979 e 1980 ("Karachi Red")',
     'a Wikipédia en tem dois artigos: "Karachi football team" (o time do Federal Capital Territory, 1950 a 1960, "effectively dissolved" em 1961) e "Karachi Division football team" ("founded 1961", os 6 títulos de 1963 a 1980); a RSSSF (pakichamp) chama os dois de "Karachi". Pela mesma cidade, a mesma associação de base e os mesmos jogadores (Turab Ali, Ismail Roshu e Mirdad nos Karachi Whites de 1960 e no Karachi Division de 1964/65), o pacote trata como troca de nome (D-29 a 1) | SUGESTÃO: a do Guilherme (PAK1-D1; a coleta e a revisão recomendam ficar um clube só, com a nota dos dois artigos); mexer em: coleta/pak-1/clubes_pak.py (docstring)',
     'https://en.wikipedia.org/wiki/Karachi_Division_football_team ; https://en.wikipedia.org/wiki/Karachi_football_team ; https://www.rsssf.org/tablesp/pakichamp.html',
     'media', C, 'aberto'),
    ('pak-1', 'B rebaixados (conferidos)', 'todas', '',
     '27 rebaixados em 10 edições',
     'conferidos edição a edição com a RSSSF e a temporada seguinte: 2004 (5: "6 teams to be relegated ...; Panther Club escaped relegation thanks to the withdrawal of ABL"), 2005 (2), 2006/07 (nenhum: o Habib Bank foi readmitido, "HBL and PIA readmitted", sem a marca como a BHR1-001), 2007/08, 2008, 2010, 2011 (2 cada; 2011 pela Wikipédia), 2009 (nenhum: "relegations of PMC and Baloch later revoked"), 2012/13 (2), 2013/14 (6, com o ZTBL, que desistiu com os 13 jogos dados 0-3), 2014/15 (2), 2018/19 (2; o Ashraf Sugar Mills, resultados anulados, e o PIA, que desistiu antes, ficam sem posição) | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesp/paki04.html ; paki06.html ; paki07.html ; paki09.html ; paki2013.html ; paki2018.html',
     'baixa', C, 'nao-e-erro'),
]

A['GUM1'] = [
    ('gum-1', 'B rebaixados (conferidos)', '2004; 2012/13; 2015/16; 2024', '',
     '10 rebaixados em 3 edições',
     'conferidos com a RSSSF e a temporada seguinte: 2012/13 Doosan ("Relegated"); 2015/16 Sidekick e Southern Cobras (Wikipédia "Team changes"; a Division One de 2016/17 tem 5 clubes); 2024 os 7 de baixo (a liga de 2025 dividida em Håya e Lagu, "the top-8 were placed in the Håya Division": como a D-113). 2004 "Crushers, Carpet Master and GKTV do not enter fall league (presumably relegated)" é dentro da mesma edição (Spring -> Fall) e sem prova: sem marca, certo. 2025 e 2026 sem rebaixamento (o Guam Shipyard desistiu antes de 2026, fora) | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesg/guam2013.html ; guam2024.html ; guam2025.html ; guam2026.html ; guam04.html',
     'baixa', C, 'nao-e-erro'),
    ('gum-1', 'A campeões e vices', 'todas', '',
     '34 campeões (35 edições; 2019/20 abandonada) e 20 vices',
     'os 34 campeões batem com a lista da RSSSF (guamchamp) e com a da Wikipédia en; 1994 "Tumon Taivon" = Tumon Soccer Club (a RSSSF soma: "2 Tumon Taivon (includes Tumon SC)"); os vices de 1998 e 1999 são os perdedores da final geral entre os campeões da Spring e da Fall (D-02); 2019/20 abandonada sem campeão (D-31) | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesg/guamchamp.html ; https://en.wikipedia.org/wiki/Guam_Soccer_League',
     'baixa', C, 'nao-e-erro'),
    ('gum-1', 'E identidade', '2017/18', 'Guam Shipyard; Haya United',
     '2017/18 "Guam Shipyard" (12º); Haya United (2016/17) à parte',
     'RSSSF guam2018: "Guam Shipyard and Haya United apparently merged into Shipyard Haya"; o clube volta como Guam Shipyard em 2018/19 e fica com a história (D-29 a 3, a fusão continua o Shipyard); a coleta explica em clubes_gum.py | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesg/guam2018.html',
     'baixa', C, 'nao-e-erro'),
]

A['NMI1'] = [
    ('nmi-1', 'B rebaixados (conferidos)', '2012 Spring; 2012 Fall; 2013/14; 2016 Fall', '',
     '5 rebaixados em 4 edições',
     'batem com as marcas das páginas: 2012 Spring SKY FC e 2012 Fall Paire ("Relegated", nmarianas2012), 2013/14 Matansa ("8.Matansa FC 21 0 0 21 ... Relegated", nmarianas2013), 2016 Fall Matansa e KFAS (nmi2016); nenhuma outra página tem "Relegated" | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesn/nmarianas2012.html ; nmarianas2013.html ; https://www.rsssf.org/tablesn/nmi2016.html',
     'baixa', C, 'nao-e-erro'),
    ('nmi-1', 'C datas', '2024 Fall', '',
     'a disputa do 3º (20/11/2024) depois da final (17/11/2024); a varredura marca "fase fora de ordem"',
     'RSSSF nmi2024: "Third Place Match [Nov 20] Men\'s Development Team 0-3 MP United; Final [Nov 17] Matansa 3-2 Kanoa": a página dá assim | SUGESTÃO: nada',
     'https://www.rsssf.org/tablesn/nmi2024.html',
     'baixa', C, 'nao-e-erro'),
    ('nmi-1', 'A campeões', 'todas; 2011', "Inter Godfather's",
     "31 campeões; 2011 campeão Inter Godfather's pela Division A (a Cup de dezembro fora)",
     'os 31 campeões batem com a lista da RSSSF (nmarianaschamp), com os nomes de época da lista (Fiesta Inter Saipan, Tan Holdings, Marianas Pacific United, Eleven Tiger, CNMI U-18) ligados como no clubes_nmi.py; a pendência de 2011 (Division A ou Cup/Fall League, que o Marianas Variety de 19/12/2011 chama de "men\'s league title") não muda o campeão: os dois torneios são do Inter Godfather\'s; a lista de campeões da RSSSF marca a Division A | SUGESTÃO: fica como está (não é escolha que mude título)',
     'https://www.rsssf.org/tablesn/nmarianaschamp.html ; https://www.rsssf.org/tablesn/nmarianas2011.html',
     'baixa', C, 'nao-e-erro'),
]

for p, linhas in A.items():
    with open(S + f'achados_{p}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(CAB)
        for i, l in enumerate(linhas, 1):
            w.writerow([f'{p}-{i:03d}', *l])
    print(p, len(linhas))
