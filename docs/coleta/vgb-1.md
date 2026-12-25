# Campeonato das Ilhas Virgens Britânicas (liga nacional) — coleta de dados

Gerado por `python coleta/vgb-1/importar.py`. Pacote em `data/coleta/vgb-1/pacote/`.

**Edições:** 16, uma por título da seção "BVI Championship" da lista de campeões da RSSSF (`brmaagdchamp.html`), de 2009/10 (a 1ª liga com clubes de Tortola e de Virgin Gorda em pé de igualdade) a 2025/26. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): entram os torneios de 9 por lado de 2014/15 e 2015/16 ("Marlon A. Penn Nine a Side Tournament"), que a lista põe na liga nacional com a nota "(9-a-side)" (a contagem de títulos da RSSSF, 14, os deixa de fora); "2018" e "2021" são os rótulos da lista (a Wikipédia: 2017-18 e 2020-21); 2018/19 não foi disputado. Ficam de fora a liga de Tortola (1968 a 2005), a de Virgin Gorda (1996 a 2008), as copas (Terry Evans Cup, Wendol Williams Cup, Heineken Challenge Cup, Virgin Gorda Cup, Soccerama, President's Cup, FA Cup, SuperCup, Emmet Caines), a First Division de 2014 e a 2026/27, em andamento.

**Edições sem jogos (0) e com parte dos jogos (5):** 2009/10, 2011/12, 2013/14 e os dois torneios de 9 por lado (2014/15 e 2015/16).

**Fonte:** RSSSF (`data/coleta/vgb-1/rsssf/`). A ESPN não cobre a liga; o ogol (2009/10 a 2025/26) só entra nos escudos.

**Clubes:** nomes e identidades no começo de `coleta/vgb-1/clubes_vgb.py` (Sugar Boys = Sugar Boyz; St Lucian Stars = Lucian Stars; VG Ballstars = Ball Stars = Ballstarz; Virgin Gorda United = VG United; Panthers FC = HBA Panthers = Police Panthers; One Love United = One Love; Wolues FC, assim mesmo; Lion Heart (Ilhas Virgens Britânicas), homônimo do Lion Heart de Samoa Americana).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 2009/10 | 8 | 25 (25) | 123 | 63 | 0 / 0 | Islanders FC | RSSSF (brmaagd09) |
| 2010/11 | 9 | 72 (71) | 300 | 87 | 1 / 0 | Islanders FC | RSSSF (brmaagd2011) |
| 2011/12 | 10 | 32 (32) | 124 | 0 | 0 / 0 | Islanders FC | RSSSF (brmaagd2012) |
| 2012/13 | 12 | 63 (63) | 205 | 12 | 2 / 0 | Islanders FC | RSSSF (brmaagd2013 + jogos da fase final) |
| 2013/14 | 6 | 23 (23) | 72 | 0 | 0 / 0 | Islanders FC | RSSSF (brmaagd2014) |
| 2014/15 | 8 | 11 (11) | 32 | 0 | 0 / 0 | Islanders FC | RSSSF (brmaagd2015) |
| 2015/16 | 8 | 17 (17) | 57 | 0 | 0 / 0 | Sugar Boys FC | RSSSF (brmaagd2016) |
| 2016/17 | 8 | 57 (56) | 209 | 28 | 1 / 0 | Islanders FC | RSSSF (brmaagd2017) |
| 2018 | 9 | 72 (71) | 299 | 23 | 1 / 0 | One Love United | RSSSF (brmaagd2018) |
| 2019/20 | 11 | 100 (100) | 394 | 172 | 1 / 0 | Islanders FC | RSSSF (brmaagd2020) |
| 2021 | 10 | 62 (62) | 200 | 29 | 2 / 0 | Sugar Boys FC | RSSSF (brmaagd2021 + jogos da fase final) |
| 2021/22 | 10 | 90 (90) | 413 | 135 | 1 / 0 | Sugar Boys FC | RSSSF (brmaagd2022) |
| 2022/23 | 11 | 101 (101) | 561 | 59 | 1 / 0 | One Love United | RSSSF (brmaagd2023) |
| 2023/24 | 10 | 90 (90) | 518 | 10 | 1 / 0 | Wolues FC | RSSSF (brmaagd2024) |
| 2024/25 | 11 | 110 (110) | 551 | 0 | 1 / 0 | Virgin Gorda United | RSSSF (brmaagd2025) |
| 2025/26 | 11 | 110 (110) | 487 | 0 | 1 / 0 | Lion Heart (Ilhas Virgens Britânicas) | RSSSF (brmaagd2026) |

## Conferência e correções, edição a edição

### 2009/10

- a 1ª liga com 3 clubes de Tortola e 5 de Virgin Gorda (a fase regular toda em Virgin Gorda, as semifinais e a final no A.O. Shirley Ground, em Road Town, Tortola); a página tem parte dos jogos da fase regular (6 sem placar, "-") e a tabela "based on known results", que fecha com eles
- três jogos "n/p" (em dois deles um clube não tinha time, "could not field a team") ficam como não jogados, como na tabela da página
- as duas semifinais foram W.O. (Hairoun Stars e Sugar Boys não compareceram); a classificação é pela fase alcançada (campeão, finalista, semifinalistas) e, dentro dela, a ordem da tabela; a "Top Final Table" da página (Islanders, Sugar Boys, St Lucian Stars, Hairoun Stars) dá só os nomes dos quatro primeiros
- corrigido — Islanders FC x Hairoun Stars (2010-02-28): W.O. para o Islanders ("Hairoun Stars dns")
- não jogado — Virgin Gorda United Panthers FC (2009-11-22): VG United could not field a team
- não jogado — Sugar Boys FC Wolues FC (2009-11-29): Wolues could not field a team
- não jogado — Virgin Gorda United Hairoun Stars (2009-12-13)
- W.O./pontos para o mandante — Islanders FC Hairoun Stars (2010-02-28): Hairoun Stars dns
- W.O./pontos para o visitante — Sugar Boys FC St Lucian Stars (2010-02-28): Sugar Boys dns

### 2010/11

- VG United x VG Ballstars, abandonado com 2-5, foi anulado ("apparently declared void"): os dois ficam com 15 jogos, como na tabela
- One Love United x Islanders (08/01/2011), abandonado aos 85' com 0-3 por briga generalizada, foi dado ao Islanders por 3-0; os outros W.O. da página vêm com o placar dado ("awarded 3-0")
- decidido fora de campo — Sugar Boys FC Old Madrid (2010-10-17): awarded 3-0
- decidido fora de campo — Virgin Gorda United Wolues FC (2010-10-24): awarded 3-0
- decidido fora de campo — Virgin Gorda United Islanders FC (2010-11-07): awarded 0-3
- abandonado/suspenso, sem valer — Virgin Gorda United VG Ballstars (2010-11-28): abandoned at 2-5; match apparently annulled
- decidido fora de campo — Old Madrid Virgin Gorda United (2010-12-04): awarded 0-3
- decidido fora de campo — Virgin Gorda United One Love United (2010-12-12): awarded 0-3
- decidido fora de campo — One Love United Islanders FC (2011-01-08): awarded 0-3; abandoned at 0-3 in 85' due to mass brawl
- decidido fora de campo — St Lucian Stars Old Madrid (2011-01-17): awarded 3-0, forfeit Old Madrid
- decidido fora de campo — St Lucian Stars Virgin Gorda United (2011-01-30): awarded 3-0, forfeit VG United
- decidido fora de campo — Virgin Gorda United Old Madrid (2011-03-06): awarded 0-3, forfeit VG United

### 2011/12

- a página começa na 8ª rodada; dos jogos de depois, 5 vêm sem placar ("-") e vários sem data certa ("[Mar ?]", "[Apr ?]", "[May ?]"): ficam sem data; a tabela final (19/05/2012) não tem os gols e é a classificação (4 jogos dados por W.O., contados nas derrotas, diz a página)
- a Heineken Challenge Cup, logo depois na página (os 4 primeiros da liga), é uma copa e fica de fora: o título é o da tabela ("Champions: Islanders")
- corrigido — Islanders FC x Haitian Stars (Ilhas Virgens Britânicas) (None): W.O. para o Islanders ("Stars did not field a squad in time")
- decidido fora de campo — VG Ballstars Haitian Stars (Ilhas Virgens Britânicas) (2012-02-05): Haitian Stars dns, awarded 3-0
- abandonado/suspenso, sem valer — Virgin Gorda United Sugar Boys FC (2012-02-12): abandoned at 0-3 in 50' due to light failure
- W.O./pontos para o mandante — Islanders FC Haitian Stars (Ilhas Virgens Britânicas) (s/d): Stars did not field a squad in time

### 2012/13

- dois grupos de 6 e mata-mata (semifinais, disputa do 3º lugar e final); a classificação é pela fase alcançada e, depois, pelos pontos; os três últimos de cada grupo foram rebaixados (a página)
- o St Lucian Stars desistiu depois de 5 jogos ("pulled out of the league due to lack of players") e os jogos que faltavam foram anulados ("n/p"); Haitian Stars x VG United ("unk", "possibly not played due to irrelevance") fica de fora: a tabela dá 9 jogos aos dois
- o Sugar Boys perdeu 6 pontos por abandonar a final da Terry Evans Cup (a tabela: "[-6]")
- a semifinal Ball Stars 3-2 One Love foi dada ao One Love por 3-0: o Ball Stars usou quatro jogadores das Ilhas Virgens Americanas
- decidido fora de campo — VG Ballstars St Lucian Stars (2012-12-08): awarded 3-0, Lucian Stars dns
- decidido fora de campo — St Lucian Stars East End Eagles (s/d): awarded 0-3, Lucian Stars dns; data entre 15/12/2012 e 16/12/2012 (a página dá só o intervalo)
- decidido fora de campo — St Lucian Stars Islanders FC (2013-01-13): awarded 0-3, Lucian Stars dns
- não jogado — Islanders FC St Lucian Stars (2013-01-23)
- não jogado — Old Madrid St Lucian Stars (2013-01-27)
- não jogado — St Lucian Stars VG Ballstars (2013-02-02)
- não jogado — East End Eagles St Lucian Stars (2013-02-10)
- não jogado — St Lucian Stars Sugar Boys FC (2013-02-17)
- decidido fora de campo — One Love United VG Ballstars (2013-03-03): awarded 3-0; originally 2-3, Ball Stars fielded ineligible players

### 2013/14

- a "Premier League 2014" (6 clubes); a tabela da página é "based on known results", com o placar de 1 jogo da 5ª rodada faltando; 4 jogos vêm sem placar ("-") e 2 só com o vencedor (One Love "lt" Islanders, Sugar Boyz "bt" Wolues: vitória sem placar); a classificação é a tabela da página (o Rebels rebaixado)
- ficam de fora a First Division 2014 e o "Marlon A. Penn Tournament 2014" (9 por lado, fevereiro de 2014), que estão na mesma página e não são o título da lista
- decidido fora de campo — Sugar Boys FC Rebels FC (2014-02-09): awarded 3-0, Rebels dns
- vitória do visitante sem placar conhecido — One Love United Islanders FC (2014-03-30)
- vitória do mandante sem placar conhecido — Sugar Boys FC Wolues FC (2014-04-06)
- decidido fora de campo — Rebels FC VG Ballstars (2014-06-15): awarded 3-0, Ball Stars dns
- decidido fora de campo — Islanders FC One Love United (2014-06-18): awarded 3-0, One Love dns

### 2014/15

- torneio de 9 por lado ("Honourable Marlon A. Penn Nine a Side Tournament"), que a lista põe no BVI Championship: a página tem 8 jogos dos grupos, as tabelas depois de 2 rodadas, 2 jogos sem placar, 2 W.O. e a final (Ballstars 0-1 Islanders); a classificação é pela fase alcançada e a ordem das tabelas dos grupos
- torneio de 9 jogadores por lado ("Nine a Side Tournament"), que a lista da RSSSF põe no BVI Championship com a nota "(9-a-side)"; a contagem de títulos da RSSSF (14) o deixa de fora
- decidido fora de campo — Panthers FC One Love United (2015-01-11): awarded 3-0
- decidido fora de campo — Rebels FC Islanders FC (2015-01-11): awarded 0-3

### 2015/16

- torneio de 9 por lado ("Nine a Side Tournament"), que a lista põe no BVI Championship: as tabelas dos grupos da página são da metade da fase; dos jogos de depois, 2 vêm sem placar e Ballstarz "drw" Sugar Boys (empate sem placar) entra como empate sem gols conhecidos; as semifinais, a disputa do 3º lugar e a final estão completas; a classificação é pela fase alcançada
- a Virgin Gorda Football League 2015, no fim da página, é a liga local e fica de fora
- torneio de 9 jogadores por lado ("Nine a Side Tournament"), que a lista da RSSSF põe no BVI Championship com a nota "(9-a-side)"; a contagem de títulos da RSSSF (14) o deixa de fora
- vitória do mandante sem placar conhecido — Wolues FC VG Ballstars (2015-10-25)
- empate sem placar conhecido — VG Ballstars Sugar Boys FC (2015-10-28)
- vitória do visitante sem placar conhecido — Rebels FC Islanders FC (2015-11-01)

### 2016/17

- Panthers x Sugar Boys de 19/11/2016 não foi jogado ("n/p") e foi remarcado para 22/01/2017: fica o jogo remarcado
- a President's Cup (os 4 primeiros depois da liga, "not for league title") fica de fora
- não jogado — Panthers FC Sugar Boys FC (2016-11-19)
- decidido fora de campo — Wolues FC Panthers FC (2016-12-10): awarded 0-3, Wolues forfeited
- decidido fora de campo — Virgin Gorda United Islanders FC (2016-12-11): awarded 0-3, VG United forfeited

### 2018

- a lista e a página chamam de "2018" (fevereiro a agosto de 2018; a Wikipédia: 2017-18)
- One Love United x Islanders ("reported 1-2 but apparently declared void") foi anulado e não foi jogado de novo: os dois ficam com 15 jogos, como na tabela
- a President's Cup (os 4 primeiros depois da liga, "not for league title") fica de fora
- decidido fora de campo — Old Madrid Rebels FC (2018-05-20): awarded 0-3; originally 2-1
- não jogado — One Love United Islanders FC (2018-05-20): reported 1-2 but apparently declared void

### 2019/20

- a liga parou de 19/03 a 25/07/2020 (covid-19) e acabou em 13/12/2020; o FC Sea Argo desistiu na parada, depois de 10 jogos (4 W.O. e 6 derrotas), e os resultados dele valem para os adversários (a página): ele fica em último na classificação, fora da tabela da página
- a Presidents Cup de janeiro de 2021 (os 4 primeiros de 2019/20, na página de 2021) fica de fora
- decidido fora de campo — Virgin Gorda United FC Sea Argo (2019-10-13): awarded 3-0, Sea Argo dns
- decidido fora de campo — FC Sea Argo Rebels FC (2019-11-10): awarded 0-3, Sea Argo forfeited
- decidido fora de campo — Sugar Boys FC FC Sea Argo (2020-02-16): awarded 3-0, Sea Argo forfeited
- decidido fora de campo — Lion Heart (Ilhas Virgens Britânicas) FC Sea Argo (2020-03-08): awarded 3-0, Sea Argo forfeited

### 2021

- a lista e a página chamam de "2021" (o "Super Six" de fevereiro a setembro de 2021; a Wikipédia: 2020-21): fase regular de 10 clubes, Super Six dos 6 primeiros (turno único) e final em melhor de três entre os 2 primeiros da Super Six (o 3º jogo não foi preciso)
- na Super Six o empate vai aos pênaltis: a tabela dá "vencidos/perdidos" nos pênaltis ("1 1/0 2"), que aqui entram como empates; o vencedor dos pênaltis leva 3 pontos e o perdedor nenhum (os pontos da tabela)
- VG United x Panthers da Super Six não foi jogado ("not refixtured due to irrelevance")
- não jogado — Virgin Gorda United Panthers FC (2021-06-27): not refixtured due to irrelevance

### 2021/22

- decidido fora de campo — Wolues FC One Caribbean (2022-03-20): awarded 3-0, One Caribbean forfeited

### 2022/23

- o One Caribbean foi excluído na metade ("excluded at halfway stage", 10 jogos); os resultados dele valem para os adversários (a tabela da página fecha com eles): fica em último na classificação
- Rebels x VG United, abandonado com 4-2, foi jogado de novo (2-4): fica o jogo novo
- decidido fora de campo — One Caribbean Virgin Gorda United (2023-01-08): awarded 0-3, One Caribbean forfeited
- decidido fora de campo — Positive FC Panthers FC (2023-01-07): awarded 0-3, Positive forfeited
- decidido fora de campo — Islanders FC Lion Heart (Ilhas Virgens Britânicas) (2022-11-19): awarded 0-3, Islanders forfeited
- decidido fora de campo — One Caribbean Wolues FC (2022-11-26): awarded 0-3, One Caribbean forfeited
- decidido fora de campo — Sugar Boys FC One Caribbean (2022-12-03): awarded 3-0, One Caribbean forfeited
- decidido fora de campo — Old Madrid One Caribbean (2022-12-17): awarded 3-0, One Caribbean forfeited
- decidido fora de campo — Wolues FC Islanders FC (2022-12-17): awarded 3-0, Islanders forfeited
- decidido fora de campo — One Caribbean Islanders FC (2022-12-18): awarded 0-3, One Caribbean forfeited
- decidido fora de campo — Lion Heart (Ilhas Virgens Britânicas) Wolues FC (2023-04-15): awarded 0-3, Lion Heart dns
- decidido fora de campo — Lion Heart (Ilhas Virgens Britânicas) One Love United (2023-03-12): awarded 0-3, originally 3-1
- decidido fora de campo — Virgin Gorda United Lion Heart (Ilhas Virgens Britânicas) (2023-04-23): awarded 3-0, Lion Heart dns
- decidido fora de campo — Old Madrid Lion Heart (Ilhas Virgens Britânicas) (2023-03-26): awarded 0-3, Old Madrid forfeited
- abandonado/suspenso, sem valer — Rebels FC Virgin Gorda United (2023-03-26): abandoned at 4-2 due to an incident
- decidido fora de campo — Rebels FC Lion Heart (Ilhas Virgens Britânicas) (2023-04-01): awarded 3-0, originally 1-2
- decidido fora de campo — Old Madrid Islanders FC (2023-04-02): awarded 0-3, Old Madrid forfeited

### 2023/24

- Sugar Boys e VG United perderam 3 pontos cada pela briga de 03/12/2023 (o jogo entre eles, abandonado aos 83' com 1-1, valeu); quatro jogos abandonados também valeram com o placar da hora ("result stood")
- decidido fora de campo — Positive FC One Love United (2024-01-28): awarded 0-3
- decidido fora de campo — Positive FC Rebels FC (2024-04-21): awarded 0-3

### 2024/25

- decidido fora de campo — Avengers FC Rebels FC (2025-01-12): awarded 0-3
- decidido fora de campo — Old Madrid Virgin Gorda United (2025-01-19): awarded 0-3
- decidido fora de campo — Old Madrid Sugar Boys FC (2025-03-09): awarded 0-3
- decidido fora de campo — Virgin Gorda United Rebels FC (2025-03-09): awarded 3-0
- decidido fora de campo — Rebels FC Avengers FC (2025-04-06): awarded 3-0

### 2025/26

- o Positive desistiu ou foi excluído depois da 15ª rodada, e todos os jogos que faltavam foram dados aos adversários por 3-0 (a página)
- a BVIFA SuperCup (os 4 primeiros depois da liga) e a Presidents Cup de 2026 ficam de fora
- decidido fora de campo — Positive FC One Love United (2025-10-12): awarded 0-3, Positive forfeited
- decidido fora de campo — Positive FC Avengers FC (2025-12-13): awarded 0-3, Positive forfeited
- decidido fora de campo — Virgin Gorda United Positive FC (2025-11-29): awarded 3-0, Positive forfeited
- decidido fora de campo — One Love United Sugar Boys FC (2025-12-07): awarded 0-3, One Love forfeited
- decidido fora de campo — Virgin Gorda United One Love United (2026-02-01): awarded 3-0
- decidido fora de campo — Islanders FC Avengers FC (2026-02-15): awarded 3-0
- decidido fora de campo — Lion Heart (Ilhas Virgens Britânicas) Positive FC (2026-03-01): awarded 3-0
- decidido fora de campo — Islanders FC Positive FC (2026-03-08): awarded 3-0
- decidido fora de campo — Avengers FC Sugar Boys FC (2026-05-10): awarded 0-3
- decidido fora de campo — Wolues FC Positive FC (2026-03-15): awarded 3-0
- decidido fora de campo — Rebels FC Positive FC (2026-03-22): awarded 3-0
- decidido fora de campo — Positive FC Virgin Gorda United (2026-03-29): awarded 0-3
- decidido fora de campo — Sugar Boys FC One Love United (2026-04-12): awarded 0-3
- decidido fora de campo — Positive FC Old Madrid (2026-04-12): awarded 0-3
- decidido fora de campo — One Love United Positive FC (2026-04-19): awarded 3-0
- decidido fora de campo — Avengers FC Lion Heart (Ilhas Virgens Britânicas) (2026-04-26): awarded 0-3

