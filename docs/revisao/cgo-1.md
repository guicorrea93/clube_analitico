# Revisão: Campeonato Congolês (`cgo-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo CGO1. Achados com prefixo `CGO1` (29: 4 altos, 11 médios, 13 baixos,
1 `nao-e-erro`). Coleta África, commit d85d18d2 (16/12, "Coleta Congo (cgo-1): 53 edições, 3.290 jogos"); o pacote de
hoje é o do commit (nenhuma mudança depois).

**Resumo.** Os 53 rótulos e os 49 campeões batem com o palmarès da Wikipédia fr (53/53) e com a lista da en (52/52; a en
não tem 2025); os vices batem em 39 de 39 edições com 2ª fonte (tabelas da fr e finais da en). Os placares de 2013 a 2025
batem 98,7% com o Soccerway (1.321 de 1.338, fonte nova). Os erros sérios: o vice de 2005 é um finalista desclassificado
(CGO1-001), o Ajax de Ouenzé some das tabelas de 2011 e 2012 (CGO1-002), faltam 16 rebaixados (CGO1-003, o LBY1-001) e a
repescagem de acesso de 2015 pôs dois clubes da 2ª divisão na tabela (CGO1-004, o LBY1-004). A `cgo-1` está no banco local
(= pacote) e **não está no site** (`/dados/cgo-1.js` devolve a página inicial): nada está no ar.

## Pacote, banco e site
- 53 edições, 3.290 jogos (3.205 com placar), 7.187 gols, 300 gols com autor (114 jogos), 93 clubes, 0 artilheiros, 598
  linhas de classificação, 335 linhas de tabelas publicadas: conferem com os CSVs e com a ficha. Banco local
  (`db/futebol.db`, 16/12 11:12) = pacote em edições, pódio, classificação e jogos (`revisao/CGO1/pacote_x_banco.py`: 0
  diferenças). `painel/dados/cgo-1.js` existe no local (16/12 11:28); no site, não.
- Varredura adaptada ao pacote (`revisao/CGO1/varredura_pacote.py`, cópia da LBY1; saída `varredura.txt`): nenhum clube
  contra ele mesmo, jogo repetido, data fora dos anos da edição, posição repetida, V+E+D ≠ J ou pontos que não fecham. Os
  avisos levaram aos achados: "pódio x final" em 2005 (CGO1-001); "jogou e não está na classificação" / "na classificação
  sem jogar" em 1989 (CGO1-018), 2002 (CGO1-008), 2003 (CGO1-009) e 2000 (só os 3 primeiros conhecidos, limite da fonte);
  "pontos fora de ordem" em 2007 (CGO1-005), 2010 a 2012 (CGO1-020); "mesmo mando repetido" (2009, da página: limite da
  fonte; 2008 Diables x Epéna, n/p e depois jogado; os abandonados com replay); "clube 2 jogos no mesmo dia" (2013 Inter
  Club em 25/03, como a página; sem 3ª fonte, o Soccerway só tem o fim de 2013).
- País novo CGO (Congo, CAF) no banco; **sem bandeira** (CGO1-028). Nenhum dos 93 nomes colide com clube de outro país do
  banco (D-35); o "Etoile du Congo de Brazzaville" fica separado do "Etoile du Congo" de Kinshasa (cod-1, 2008/09), certo.

## Pedidos da coleta (seção 7 do recado)
- **Trecho de cada página (`edicoes._TRECHO`):** conferido nas 28 páginas com jogos (fim de cada trecho e clubes com
  poucos jogos): certo, fora a 2015, que vai até a repescagem de acesso e o "CAF Playoff" (CGO1-004).
- **2008:** só a fase nacional, certo (de "Championnat National 2008" à final); mas os dois "Groupes" ficaram com as
  mesmas letras de grupo (CGO1-010) e o mata-mata herdou a rodada 3 (CGO1-023). O "Olympic" de 2008 é o de Mouyondzi (a
  Poule A do Groupe 2), certo.
- **AS Kondzo x FC Kondzo:** a RSSSF usa os dois nomes na mesma temporada (liga e copa de 2011 e 2012), a fr e o Soccerway
  têm um clube só: pergunta D-CGO1-2 (rec. juntar, CGO1-015). **Elecsport de Bouansa x de Nkayi:** a RSSSF dá Nkayi em
  2003 e 2005; nada junta os dois (D-CGO1-3 b, rec. separados, CGO1-017).
- **"Olympic" sozinho:** 2002 e 2003 = Nkayi (tabelas "(Nkayi)" e "[Nkayi]"), 2008 = Mouyondzi: certos.
- **Mando repetido de 2009:** 12 pares com o mesmo mandante nos dois turnos, como a página; sem 3ª fonte (o Soccerway
  começa em 2011, a fr não tem matriz). Limite da fonte.
- **V.Club Mokanda = Victoria Club = Vita Club; CS La Mancha = Manchester; Tongo FC = FC Jambon:** certos ("[includes
  Victoria Club]" e "Vita Club Mokanda" na lista; "Cercle Sportif La Mancha (aka Manchester)" em kong02; "Tongo FC Jambon"
  em kong2011 e na fr). Mas o TP Zala = Arc-en-Ciel Morandzambé ("renamed", kong2010) ficou em dois cadastros (CGO1-014).
- **1994, 2014, 2015 e 2025 sem campeão:** certo (D-31; a fr dá "abandonné" e "saison annulée"); 2025 sem o aviso de
  torneio não reconhecido (CGO1-029).
- **1979 a 1991 só com posição e pontos:** certo (é o que a RSSSF e a fr têm); mas os pontos são de 2 por vitória
  (CGO1-007).

## A. Edições e títulos
- 53 edições (os anos sem campeonato não são edição): os mesmos 53 rótulos do palmarès da Wikipédia fr.
- **Campeões:** 53/53 com o palmarès da fr (49 campeões + 1994, 2014, 2015 "abandonné" e 2025 "saison annulée"); 52/52
  com a lista da en (2025 não está nela); 31/31 com a infobox dos artigos de temporada da fr. A contagem (Etoile 11,
  Diables Noirs 7, CARA e AS Otohô 6, AC Léopards 5...) é a da fr.
- **Vices:** 24 edições de liga com a tabela da fr (1979 a 1991, 2009, 2013, 2016 a 2023/24): 24 certas; 15 playoffs com
  o placar da final na en (1961, 1976, 1995, 1997, 1998, 2001 a 2004, 2006 a 2008, 2010 a 2012): 15 certas
  (`revisao/CGO1/vices.txt`). Sem 2ª fonte: 1967 a 1977/78 (7), 1996 e 2000 (o "2. Manchester" da própria página).
- **CGO1-001** (alta) 2005: vice Saint Michel de Ouenzé, mas os dois finalistas foram declarados perdedores e o título
  foi dado ao AS Police, que venceu o jogo do 3º lugar; a lista não dá vice (D-CGO1-1).
- **CGO1-029** (`nao-e-erro`) escopo sem registro em `decisoes-guilherme.md` (só no COMECE-AQUI da coleta). Concordo (é a
  lista da RSSSF = fr), mas 2025 é um torneio "not recognised by the national FA, CAF or FIFA" e precisa do aviso (D-10):
  D-CGO1-4.

## B. Classificação
- Amostra: as 34 temporadas com artigo na Wikipédia fr, 494 linhas: 453 iguais (`revisao/CGO1/comparar_frwiki.txt`). As
  41 diferentes: a tabela da Poule de Pointe-Noire de 2012 na fr repete a de 2011 (14 linhas), erros de digitação da fr
  (2013 FC Kondzo 19-16, 2017 Nico-Nicoyé, 2018/19 FC Kondzo, 2021 seis linhas), a punição de -1 do Etoile em 2018 que a fr
  não aplica, o "[p:]" de 2015 (CGO1-006), o Ajax de 2011 e 2012 (CGO1-002) e o grupo A de 2003 (CGO1-009).
- **CGO1-002** (alta) 2011 e 2012: o Ajax de Ouenzé fora da tabela ("3 Ajax" sem o ponto, a única linha assim nas 46
  páginas). **CGO1-004** (alta) 2015: Pigeon Vert e TP Mystère (2ª divisão) em 19º e 20º pela repescagem de acesso.
- **CGO1-003** (alta) 16 rebaixados sem a marca: 1984 US Comirail, 1986 Telesport, 1989 AS Kronembourg (as três perderam
  a repescagem), 2010 FC Bilombé, 2012 os 10 "Excluded", 2013 FC Cuvette e 2017 FC Nathaly's (repescagem). É o LBY1-001.
  Conta (`revisao/CGO1/rebaixados.txt`): as 35 marcas do pacote estão certas (contra a edição seguinte, as notas da
  página e os "relégués" da fr); o FC Nathaly's de 2023/24 caiu e jogou o torneio de 2025 "invited" (não oficial): não é
  erro.
- **CGO1-005** (média) 2007: Club 57 (3º do grupo 1, 9 pontos) em 14º: o "57" do nome é lido como número.
- **CGO1-006** (média) 2015: a tabela da metade da temporada (com "[p:NN]") não foi lida; a ordem calculada difere da
  publicada e da fr nas posições 2 a 4 e 7 a 15.
- **CGO1-012** (média) 2025: 5 clubes que não entraram ("declined to enter") em 22º a 26º com 0 jogos.
- **CGO1-013** (média) 2010: só os 8 da 2ª fase; faltam os eliminados da 1ª fase (D-74). **CGO1-027** (baixa) 1976 sem o
  3º da lista, 2004, 2005 e 2006 sem os participantes sem resultado.
- **CGO1-020** (baixa) eliminados de grupos intercalados pela posição (2010, 2011, 2012, 2025): é o CIV1-019.
- Temporadas com fases (D-02/D-74): 2002, 2003, 2005, 2007 e 2008 com o mata-mata abrindo a tabela, o jogo do 3º lugar
  decidindo o 3º, e os eliminados pela fase: certo (fora os achados). 2011 e 2012: playoff + as duas poules, certo.
- Punições (seção 6 da ficha): 2009 (Diables -2 e outros), 2014 (Diables -1, kong2014 l.38), 2017 (os "[-1]" da tabela,
  kong2017 l.30-33) e 2019/20 (Etoile, "one point deducted"): conferem com as tabelas da página.

## C. Jogos
- **Soccerway** (fonte nova: https://www.soccerway.com/republic-of-the-congo/ligue-1-2013/results/ , ~105 jogos por
  temporada, o fim de cada uma, 2011 a 2024-2025; `revisao/CGO1/sw_x_pacote.txt`): 2013 a 2025, 1.338 jogos casados,
  1.321 placares iguais, 1.235 datas iguais. Das 17 diferenças de placar, 7 são o "also reported" da própria RSSSF, 4 são
  decididos fora de campo, abandonados ou não jogados (o Soccerway dá outro placar) e 6 ficam sem 3ª fonte (CGO1-024);
  13 mandos invertidos. Em 2014 o
  Soccerway chama o AS Ponténégrine de "AS Police". 2011 e 2012: 100 e 102 jogos das poules que o pacote não tem
  (CGO1-019, D-78/D-88).
- **Wikipédia en** (finais): as 11 finais com placar que o pacote tem (1998 a 2012), 11 iguais.
- Amostra por década (placar): 1970s 1 (final de 1976; a en só dá "bt"); 1980s 30 e 1990s 2 (só a RSSSF; a fr não tem
  jogos; a final de 1998 bate com a en); 2000s 7 finais com a en (2001 a 2004, 2006 a 2008) e nada mais independente (o Soccerway
  começa em 2011); 2010s 841 (Soccerway 2011 a 2019/20) + 3 finais;
  2020s 507 (Soccerway 2021 a 2025). Datas: só o
  Soccerway (2011 em diante) e as finais.
- **CGO1-007** (média) 1961 a 1991 com 3 pontos por vitória (era 2: a fr e a soma das tabelas); o painel mostra "3 pontos
  por vitória" em 1979.
- **CGO1-008** (média) 2002: os 3 jogos do Patronage d'Impfondo gravados como Patronage Sainte-Anne; ASJB = Jeunesse de
  Boko em dois cadastros. **CGO1-009** (média) 2003: o "Inter" do grupo A é o Inter Club de Ouesso, gravado como o de
  Brazzaville. **CGO1-010** (média) 2008: os grupos dos dois "Groupes" juntados. **CGO1-011** (média) 1991: o jogo decisivo
  da liga como "Final".
- **CGO1-021** (baixa) 16 "bt/lt" (vitória sem placar) gravados como W.O. (é o CIV1-014). **CGO1-023** (baixa) rodada da
  1ª fase herdada no mata-mata de 2001, 2003, 2007, 2008 e 2010 e 2 datas "unknown" de 2002 com 04/11 (LBY1-017,
  CIV1-012). **CGO1-024** (baixa) placares, mandos e datas diferentes do Soccerway sem 3ª fonte; datas vazias de 2014.
- Defeitos comuns de hoje: RC5-121 (ano errado) não: nenhuma data fora dos anos da edição; CIV1-012 (data na nota
  "played ...") não há "played" nas notas, mas há o cabeçalho "[datas unknown, before Nov 7]" (CGO1-023); CIV1-019 sim
  (CGO1-020); RC5-122 sim, na forma do texto dos gols com notas e escalação (CGO1-022); LBY1-001 sim (CGO1-003); LBY1-002
  não (nenhum "reprieved" marcado); LBY1-004 sim (CGO1-004).

## D. Gols e artilheiros
- 300 gols com autor em 114 jogos (2009: 274): nenhum jogo com mais autores que gols nem autor de clube fora do jogo.
- **CGO1-022** (baixa) a final de 2008 (CARA 2-1 FC Bilombé) com a escalação no texto e 0 autores; 2009 dois jogos com
  autores não lidos; notas e datas no texto dos gols.
- **CGO1-026** (baixa) o mesmo jogador com até 5 grafias (Éric/Eric Niemba, Rudy Guelord Bhebey Ndey...): divide os
  artilheiros por clube no painel.
- **CGO1-025** (baixa) 0 artilheiros, mas RSSSF e fr dão o mesmo artilheiro em 14 temporadas (D-75)
  (`revisao/CGO1/artilheiros.txt`).

## E. Clubes
- 93 cadastros conferidos pelos `nomes_fonte`, pelas tabelas da RSSSF (cidade ao lado do nome), pela fr e pelo
  Soccerway: Inter Club de Brazzaville / Dolisie / Nkayi / Pointe-Noire / Ouesso / Owando / Ewo, AS Cheminots de Pointe-
  Noire x de Dolisie, CARA x CARA de Djambala ("CARA Lékana (Djambala)" em 2002), AS Police de Brazzaville x o "AS Police
  de Pointe-Noire" de 2005 (= ASP, certo), Saint Michel de Ouenzé x de Loukoléla x de Madingou, Munisport = "Munisport
  Atlantic", AS Otohô = "AS Otohô d'Oyo": certos.
- **CGO1-014** (média) TP Zala = Arc-en-Ciel Morandzambé (renomeado; D-29 a). **CGO1-015** (média, D-CGO1-2) AS Kondzo =
  FC Kondzo. **CGO1-016** (baixa, D-CGO1-3 a) o "Abeilles [Lékana]" de 2003 no cadastro do de Pointe-Noire.
  **CGO1-017** (baixa, D-CGO1-3 b) Elecsport. **CGO1-018** (baixa, D-CGO1-3 c) 1989 Kotoko x Kahounga.
- Sem cidade: ASJB e CS Kahounga (vêm só das tabelas). Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- A `cgo-1` não está no site. Telas do painel **local** (Chrome sem janela, perfil próprio; prints em `SCRATCH/RC6/CGO1/`):
  Classificação 2005 (SMO em 2º com a cor de vice: CGO1-001), Classificação 1979 (cartão "3 pontos por vitória":
  CGO1-007; só posição e pontos, sem erro de tela). Sem erro de JavaScript visível.
- **CGO1-028** (baixa, agente 1) sem bandeira do Congo (`"band": ""`; não há `painel/bandeiras/cg.png`).

## ERRADO NO AR
- Nenhum (a `cgo-1` não está no site). Os 4 altos estão no banco local e no `painel/dados/cgo-1.js` local.

## Perguntas ao Guilherme
1. **D-CGO1-1** 2005: vice? (rec. A: sem vice, com a nota dos finalistas desclassificados).
2. **D-CGO1-2** AS Kondzo = FC Kondzo? (rec. A: juntar).
3. **D-CGO1-3** a) "Abeilles [Lékana]" de 2003 à parte (rec. A); b) Elecsport de Bouansa x de Nkayi separados (rec. A);
   c) 1989: o "Kotoko de Mfoa" dos jogos = CS Kahounga (rec. A).
4. **D-CGO1-4** confirmar o escopo (53 edições) e pôr em 2025 o aviso "não reconhecido pela FECOFOOT, CAF e FIFA"
   (rec. A).

Detalhes, opções e provas: entregas do grupo CGO1 (achados e decisões no scratchpad da sessão, em `RC6/`) e
`revisao/CGO1/`.

## Para a coleta África
Pode seguir (`zam-1` já está feita; depois `gui-1`), mas os defeitos de código comum se repetem e já estão nos recados:
os rebaixados (LBY1-001 = CGO1-003), a ordem dos eliminados (CIV1-019 = CGO1-020) e o W.O. das vitórias sem placar
(CIV1-014 = CGO1-021). Novos do leitor comum (`rsssf_africa._LINHA_TAB`), que valem para as próximas: a linha de tabela
sem o ponto depois da posição (CGO1-002), o nome de clube com número (CGO1-005) e a marca "[p:NN]" (CGO1-006). Antes de
publicar a `cgo-1`: os 4 altos.

## Fontes
- RSSSF (páginas já baixadas pela coleta, para ler as notas): https://www.rsssf.org/tablesk/kongchamp.html ,
  https://www.rsssf.org/tablesk/kong84.html , kong86, kong89, kong91, kong02, kong03, kong05, kong07, kong08, kong2010,
  kong2011, kong2012, kong2013, kong2015, kong2017, kong2025
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_du_Congo_de_football e as temporadas "Championnat du Congo de
  football <ano>" (1979 a 1991, 2002, 2003, 2007 a 2024-2025; ex.:
  https://fr.wikipedia.org/wiki/Championnat_du_Congo_de_football_2009)
- Wikipédia en: https://en.wikipedia.org/wiki/Congo_Ligue_1 ("Previous winners", com o placar das finais)
- Soccerway: https://www.soccerway.com/republic-of-the-congo/ligue-1-2013/results/ (e 2011 a 2024-2025; o
  int.soccerway.com redireciona; o slug é "republic-of-the-congo")
- Testados sem uso: transfermarkt (não tentado por tempo); footballdatabase.eu (não usado).
