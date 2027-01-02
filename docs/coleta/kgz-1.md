# Campeonato Quirguiz (Top Liga / Premier League / Jogorku Liga, 1ª divisão) — coleta de dados

Gerado por `python coleta/kgz-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/kgz-1/pacote/`.

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da liga desde a
independência, da lista de campeões da RSSSF, `kyrgchamp.html`). Em fases, pelo `parte2.py`: 1995 (zonas A e B e segunda
fase), 1998 (zonas Norte e Sul e fase final), 2003 (zonas Norte e Sul e grupo final), 2006 (grupos A e B e fase final),
2009 (fase regular e grupo do título) e 2013 e 2014 (primeira fase e grupos do título e do rebaixamento, com os pontos
somados). Desempates do título numa fase própria: 1996, 2006, 2008 e 2009 (jogo de ouro) e 2005 (play-off). Campeão: a
lista da RSSSF; o vice, da tabela. Títulos: Dordoi Bishkek 13, Alga Bishkek 5, Alay Osh 4, Dinamo Bishkek 3, Abdysh-Ata Kant 3, Kant-Oil Kant 2, Bars Issyk-Kul 2, Metallurg Kadamjay 1, Zhashtyk-Ak-Altyn Kara-Suu 1, Neftchi Kochkor-Ata 1.

**Fora do pacote:** o campeonato da RSS Quirguiz (1934 a 1991: um torneio regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a 2ª divisão (First League / Uluttuk Liga) e a repescagem.

**Fontes:** RSSSF (`data/coleta/kgz-1/rsssf/`, pasta `tablesk/`: uma página por temporada; de 1992 a 1996 a tabela de
confrontos, sem datas; de 1997 em diante as rodadas, com a data de 1998 em diante quase sempre, e os autores de 1997 a
2009, em 2022 e em 2025 e 2026); ogol (competição "liga-quirguizistao", id 1528, jogos em 2010 a 2013 e de 2016 em diante;
`data/coleta/kgz-1/ogol/` e `data/cache/ogol-kgz-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em
2009, 2011 e de 2013 a 2025, a matriz de resultados; os artigos dos clubes, em `data/coleta/kgz-1/wikipedia/`).

**Clubes:** 72, todos do Quirguistão. Nome na grafia inglesa da Wikipédia (Dordoi, Alay, Abdysh-Ata), com a cidade
quando o nome sozinho é genérico ou já existe em outro país (Neftchi Kochkor-Ata, Energetik Kara-Kul, Lokomotiv
Jalal-Abad). Identidade pela regra D-29 a, pelos artigos dos clubes ("Name history"), pelas notas de troca de nome da
RSSSF e pela contagem de títulos da RSSSF (motivos no `coleta/kgz-1/clubes_kgz.py`): Alga Bishkek = Alga-RIIF (1993, o
time principal, campeão) = Alga-PVO = SKA-PVO = SKA-Shoro = Shoro-SKA, de 1992 a 2005; refundações, outro clube (decisão
do Guilherme de 24/12/2026, com a nota nos dois): Alga (2010), recriado em 2010, e Ala-Too (2012), revivido como time B do
Dordoi, ≠ Ala-Too Naryn (1992); o Alga (1993) é o segundo time do Alga em 1993; Dordoi Bishkek = Dordoy
Naryn = Dordoy-Dinamo Naryn; Dinamo Bishkek = Dinamo-Oil = CAG-Dinamo-MVD = CAG-Dinamo = Erkin Farm = Dinamo-Polyot =
Dinamo MVD (2012); Alay Osh = Alai Osh (1992 a 1995) ≠ Dinamo-UVD Osh (Dinamo Osh, Dinamo-Alay) ≠ SKA-Alay Osh (Alai
Gulcha); Kyrgyzaltyn = KVT Khimik = KVT Dinamo = Bakay = Jayil Baatyr = Khimik = Kara-Balta; FC Jalal-Abad = Kokart =
Dinamo Jalal-Abad = Dinamo KPK = Kambar-Ata; Shakhtyor Kyzyl-Kiya = Semetey; separados: Metallurg Kadamjay ≠ Semetey,
OshMU ≠ Aldiyer Kurshab, Zhashtyk Osh ≠
Zhashtyk-Ak-Altyn, Lokomotiv Jalal-Abad ≠ FC Jalal-Abad.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; os W.O. da tabela de confrontos ("+:-") como 3-0, como
as tabelas contam (menos na primeira fase de 1995, em que a tabela não conta os gols: o jogo fica sem placar, com o
vencedor, `wo_m`/`wo_v`); a vitória dada sem gols ("awarded 0-0 win", 2007, 2008, 2024 e 2026; "w/o"/"o/w", "awarded a
0-0 loss", 2007) fica sem placar, `wo_m`/`wo_v` (RC5-668); o resultado sem placar ("bt", 1998) fica `vit_m`; a derrota
dada aos dois (1994, 2004) fica `awd` sem placar.
Jogos: a RSSSF, com o ogol completando o que falta (2018 e 2026, um jogo cada) e o mando do ogol onde a lista da RSSSF
repete o mando do par (5 jogos, em 2012, 2024 e 2026). Correções com prova em `coleta/kgz-1/explicacoes.py`. Classificação: a tabela final da
RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada. Pontos por vitória tirados da tabela (2 até
1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte (quem caiu e ficou na 1ª
divisão fica com a marca e a nota, D-319). Artilheiro só com duas fontes que batem no nome e nos gols (D-75): a soma dos
gols com autor (ao menos 95% dos gols com autor) conferida com a Wikipédia ru ou o transfermarkt, ou as listas da RSSSF
e da Wikipédia ru, ou as Wikipédias en e ru (D-312). Grafias do mesmo autor no mesmo clube e temporada juntas (acento,
caixa, apóstrofo, hífen; o sobrenome sozinho com o nome do único com aquele sobrenome no clube).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 0 ().

**Resumo:** 4200 jogos, 5205 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1992 | 12 | 132 | 457 | 0 | RSSSF | Alga Bishkek | Orto-Nur Sokuluk |
| 1993 | 17 | 272 | 1009 | 0 | RSSSF | Alga Bishkek | Ak-Maral Tokmak |
| 1994 | 14 | 182 | 612 | 0 | RSSSF | Kant-Oil Kant | Shakhtyor Kyzyl-Kiya |
| 1995 | 16 | 168 | 480 | 0 | RSSSF | Kant-Oil Kant | RUOR-Guardia Bishkek |
| 1996 | 12 | 133 | 410 | 1 | RSSSF | Metallurg Kadamjay | RUOR-Guardia Bishkek |
| 1997 | 10 | 90 | 294 | 131 | RSSSF | Dinamo Bishkek | Alga Bishkek |
| 1998 | 20 | 244 | 842 | 711 | RSSSF | Dinamo Bishkek | Alga Bishkek |
| 1999 | 12 | 92 | 307 | 273 | RSSSF | Dinamo Bishkek | Alga Bishkek |
| 2000 | 12 | 70 | 234 | 233 | RSSSF | Alga Bishkek | Dinamo Bishkek |
| 2001 | 8 | 65 | 255 | 228 | RSSSF | Alga Bishkek | Zhashtyk-Ak-Altyn Kara-Suu |
| 2002 | 10 | 90 | 294 | 263 | RSSSF | Alga Bishkek | Zhashtyk-Ak-Altyn Kara-Suu |
| 2003 | 18 | 208 | 855 | 0 | RSSSF | Zhashtyk-Ak-Altyn Kara-Suu | Alga Bishkek |
| 2004 | 10 | 180 | 619 | 544 | RSSSF | Dordoi Bishkek | Alga Bishkek |
| 2005 | 8 | 87 | 298 | 263 | RSSSF | Dordoi Bishkek | Alga Bishkek |
| 2006 | 11 | 101 | 387 | 382 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2007 | 9 | 144 | 413 | 367 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2008 | 9 | 73 | 226 | 226 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2009 | 9 | 85 | 276 | 5 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2010 | 6 | 60 | 201 | 0 | RSSSF | Neftchi Kochkor-Ata | Dordoi Bishkek |
| 2011 | 6 | 50 | 155 | 0 | RSSSF | Dordoi Bishkek | Neftchi Kochkor-Ata |
| 2012 | 8 | 112 | 363 | 0 | RSSSF | Dordoi Bishkek | Alga (2010) |
| 2013 | 8 | 80 | 268 | 0 | RSSSF | Alay Osh | Dordoi Bishkek |
| 2014 | 8 | 80 | 271 | 0 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2015 | 6 | 60 | 196 | 0 | RSSSF | Alay Osh | Dordoi Bishkek |
| 2016 | 7 | 63 | 241 | 0 | RSSSF | Alay Osh | Dordoi Bishkek |
| 2017 | 6 | 60 | 177 | 0 | RSSSF | Alay Osh | Abdysh-Ata Kant |
| 2018 | 8 | 112 | 426 | 0 | RSSSF | Dordoi Bishkek | Alay Osh |
| 2019 | 8 | 112 | 368 | 0 | RSSSF | Dordoi Bishkek | Alay Osh |
| 2020 | 8 | 56 | 142 | 0 | RSSSF | Dordoi Bishkek | Alga (2010) |
| 2021 | 8 | 112 | 329 | 0 | RSSSF | Dordoi Bishkek | Abdysh-Ata Kant |
| 2022 | 10 | 135 | 360 | 360 | RSSSF | Abdysh-Ata Kant | Alay Osh |
| 2023 | 10 | 135 | 383 | 0 | RSSSF | Abdysh-Ata Kant | Alay Osh |
| 2024 | 10 | 135 | 358 | 0 | RSSSF | Abdysh-Ata Kant | Dordoi Bishkek |
| 2025 | 14 | 182 | 501 | 497 | RSSSF | Bars Issyk-Kul | Muras United |
| 2026 | 16 | 240 | 724 | 721 | RSSSF | Bars Issyk-Kul | FC Uzgen |

## Conferência e observações, edição a edição

### 1992

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- os jogos são os da tabela de confrontos da RSSSF (sem a data); os W.O. ("+:-") entram como 3-0, como a tabela final conta; o Semetei x Alai Osh (1-1) foi anulado (RSSSF: "Annuled results") e o W.O. ficou no lugar.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Igor Sergeev (Orto-Nur Sokuluk), 26.

### 1993

- Formato: pontos corridos, 17 clubes.
- Jogos: RSSSF.
- o Alga se dividiu em Alga e Alga-RIIF durante a temporada (RSSSF: "Alga Bishkek split in Alga and Alga-RIIF, only to be rejoint again in 1994"): os dois jogaram a liga; o Alga-RIIF, o time principal, foi o campeão e fica no Alga Bishkek, e o outro é o Alga (1993), 5º (decisão do Guilherme de 24/12/2026).
- 272 jogo(s) só na tabela de confrontos da RSSSF (sem a data).

### 1994

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- muitos jogos dados, sobretudo contra o Kokart e o Uchkun (RSSSF); a tabela final conta 3-0 nos W.O. (a RSSSF dá à parte os "real goals", sem eles, que são os da tabela da Wikipédia); o SKA Dostuk, o Ysyk-Kol e o Maksat desistiram antes do campeonato.
- a tabela da Wikipédia traz os "real goals" da RSSSF (sem os gols dos W.O.); fica a tabela principal da RSSSF, que conta 3-0 nos W.O. e fecha com os jogos.
- 182 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela RSSSF x Wikipédia, Kant-Oil Kant: 26 22-3-1 91-16 x 26 22-3-1 85-16; tabela RSSSF x Wikipédia, Shakhtyor Kyzyl-Kiya: 26 19-6-1 83-16 x 26 19-6-1 80-16; tabela RSSSF x Wikipédia, Ak-Maral Tokmak: 26 20-3-3 60-12 x 26 20-3-3 51-12; tabela RSSSF x Wikipédia, Alga Bishkek: 26 19-2-5 72-21 x 26 19-2-5 66-21; tabela RSSSF x Wikipédia, Dinamo-Manas-SKIF Bishkek: 26 16-3-7 50-19 x 26 16-3-7 44-19; tabela RSSSF x Wikipédia, Alay Osh: 26 12-7-7 49-28 x 26 12-7-7 46-28; tabela RSSSF x Wikipédia, SKA-Alay Osh: 26 10-4-12 36-43 x 26 10-4-12 30-43; tabela RSSSF x Wikipédia, Kyrgyzaltyn: 26 9-4-13 37-40 x 26 9-4-13 34-31; tabela RSSSF x Wikipédia, Rotor Bishkek: 26 7-6-13 29-41 x 26 7-6-13 23-41; tabela RSSSF x Wikipédia, Zhashtyk-Ak-Altyn Kara-Suu: 26 9-1-16 38-69 x 26 9-1-16 32-63; tabela RSSSF x Wikipédia, Neftchi Kochkor-Ata: 26 3-5-18 23-84 x 26 3-5-18 17-84; tabela RSSSF x Wikipédia, Uchkun Kara-Suu: 26 3-4-19 10-59 x 26 3-4-19 10-38; tabela RSSSF x Wikipédia, Shakhtyor Tash-Kumyr: 26 3-3-20 19-94 x 26 3-3-20 10-88; tabela RSSSF x Wikipédia, FC Jalal-Abad: 26 2-3-21 15-76 x 26 2-3-21 15-43.
- Artilheiro: Aleksandr Merzlikin (Kant-Oil Kant), 25.

### 1995

- Formato: primeira fase (2 grupos), segunda fase.
- Jogos: RSSSF.
- na primeira fase, as tabelas das zonas não contam os gols dos W.O. ("+:-"): esses jogos ficam sem placar, com o vencedor; na segunda fase contam 3-0; a segunda fase não leva os pontos da primeira.
- na Zona B, a tabela de confrontos dá uma vitória a mais ao Alai Gulcha (o SKA-Alay) e uma a menos ao Dinamo Osh (1 gol de diferença para cada um): um dos dois jogos do par (Alai Gulcha 3-2 Dinamo Osh, Dinamo Osh 0-1 Alai Gulcha) deve ter o placar invertido, sem dizer qual; ficam os confrontos.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases.
- Diferenças: tabela, Primeira fase (Zona B), SKA-Alay Osh: RSSSF {'jogos': 14, 'vitorias': 9, 'empates': 1, 'derrotas': 4, 'gols_pro': 17, 'gols_contra': 12}, jogos {'jogos': 14, 'vitorias': 10, 'empates': 1, 'derrotas': 3, 'gols_pro': 18, 'gols_contra': 11}; tabela, Primeira fase (Zona B), Dinamo-UVD Osh: RSSSF {'jogos': 14, 'vitorias': 8, 'empates': 3, 'derrotas': 3, 'gols_pro': 31, 'gols_contra': 14}, jogos {'jogos': 14, 'vitorias': 7, 'empates': 3, 'derrotas': 4, 'gols_pro': 30, 'gols_contra': 15}.
- Artilheiro: Aleksandr Merzlikin (Kant-Oil Kant), 27.

### 1996

- Formato: pontos corridos, 12 clubes, com desempate do título.
- Jogos: RSSSF.
- o título foi decidido no jogo de ouro (Metallurg 1-0 AiK), depois do empate em 56 pontos; o Metallurg Kadamjay era um clube novo, com 90% dos jogadores do Semetey (RSSSF); os W.O. entram como 3-0.
- a tabela de confrontos não fecha com a tabela final em 5 clubes (SKA-Alay, Rotor e Alga com uma vitória a mais, Neftchi com duas a menos e Dinamo-Manas-SKIF com uma a menos, e os gols de 2 a 5): casas trocadas, sem dizer quais; sem outra fonte (a Wikipédia só tem a tabela), ficam os confrontos.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela, SKA-Alay Osh: RSSSF {'jogos': 22, 'vitorias': 10, 'empates': 3, 'derrotas': 9, 'gols_pro': 35, 'gols_contra': 27}, jogos {'jogos': 22, 'vitorias': 11, 'empates': 3, 'derrotas': 8, 'gols_pro': 37, 'gols_contra': 25}; tabela, Rotor Bishkek: RSSSF {'jogos': 22, 'vitorias': 9, 'empates': 3, 'derrotas': 10, 'gols_pro': 31, 'gols_contra': 34}, jogos {'jogos': 22, 'vitorias': 10, 'empates': 3, 'derrotas': 9, 'gols_pro': 34, 'gols_contra': 31}; tabela, Alga Bishkek: RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 3, 'derrotas': 12, 'gols_pro': 34, 'gols_contra': 42}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 3, 'derrotas': 11, 'gols_pro': 36, 'gols_contra': 40}; tabela, Neftchi Kochkor-Ata: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 3, 'derrotas': 13, 'gols_pro': 22, 'gols_contra': 40}, jogos {'jogos': 22, 'vitorias': 4, 'empates': 3, 'derrotas': 15, 'gols_pro': 17, 'gols_contra': 45}; tabela, Dinamo-Manas-SKIF Bishkek: RSSSF {'jogos': 22, 'vitorias': 5, 'empates': 3, 'derrotas': 14, 'gols_pro': 17, 'gols_contra': 40}, jogos {'jogos': 22, 'vitorias': 4, 'empates': 3, 'derrotas': 15, 'gols_pro': 15, 'gols_contra': 42}.
- Artilheiro: Aleksandr Merzlikin (RUOR-Guardia Bishkek), 17.

### 1997

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- os jogos sem a data; os autores só da 10ª rodada em diante.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Farkhat Khaitbayev (Kyrgyzaltyn), 17.

### 1998

- Formato: primeira fase (2 grupos), fase final.
- Jogos: RSSSF.
- o Dordoy-Zhashtyk-SKIF desistiu na Zona Norte depois de 5 jogos, e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled").
- na Zona Sul, os jogos dão ao Energetik uma vitória a menos, ao Aldiyer uma a mais e ao Svetotekhnika um empate no lugar de uma vitória, com os mesmos gols: resultados de jogos dados que a página não diz; ficam os jogos.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 8 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 9 a uma letra, a letra trocada (fica a mais usada).
- Diferenças: tabela, Primeira fase (Zona Sul), Energetik Kara-Kul: RSSSF {'jogos': 22, 'vitorias': 9, 'empates': 6, 'derrotas': 7, 'gols_pro': 32, 'gols_contra': 35}, jogos {'jogos': 22, 'vitorias': 8, 'empates': 6, 'derrotas': 8, 'gols_pro': 32, 'gols_contra': 35}; tabela, Primeira fase (Zona Sul), Aldiyer Kurshab: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 3, 'derrotas': 13, 'gols_pro': 33, 'gols_contra': 45}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 3, 'derrotas': 12, 'gols_pro': 33, 'gols_contra': 45}; tabela, Primeira fase (Zona Sul), Svetotekhnika Mailuu-Suu: RSSSF {'jogos': 22, 'vitorias': 4, 'empates': 3, 'derrotas': 15, 'gols_pro': 30, 'gols_contra': 69}, jogos {'jogos': 22, 'vitorias': 3, 'empates': 4, 'derrotas': 15, 'gols_pro': 30, 'gols_contra': 69}.

### 1999

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem parte dos jogos (92 dos 132); o Energetik desistiu depois do 1º turno e perdeu por 0-3 os jogos restantes, e o Dinamo Jalal-Abad foi expulso ("awarded a 0-3 loss in their remaining matches"); o 3º lugar foi dividido entre o Zhashtyk e o Polyot ("sharing the 3rd place officially").
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 2 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Ismail Malikov (Zhashtyk-Ak-Altyn Kara-Suu), 16.

### 2000

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem parte dos jogos (70 dos 132), sem a data na maioria; o Polyot acabou depois da temporada.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 4 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Valery Berezovskiy (Alga Bishkek), 32.

### 2001

- Formato: pontos corridos, 8 clubes (jogos incompletos).
- Jogos: RSSSF.
- liga de 4 turnos; a RSSSF só tem parte dos jogos (65 dos 112); o Semetey desistiu depois do 1º jogo, e o registro dele foi anulado (fica fora da tabela).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 1 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Nurlan Razhabaliyev (Zhashtyk-Ak-Altyn Kara-Suu), 28.

### 2002

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Dinamo KPK Jalal-Abad desistiu antes do campeonato e voltou depois de 2 rodadas como FK Jalal-Abad; o Druzhba passou a se chamar Ak Bula Aravan durante a temporada.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 1 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Yevgeny Boldygin (Zhashtyk-Ak-Altyn Kara-Suu), 19.

### 2003

- Formato: primeira fase (2 grupos), fase final.
- Jogos: RSSSF.
- o Doma Ata Jalal-Abad desistiu na 3ª rodada da Zona Sul e fica fora da tabela.
- na Zona Sul, a tabela conta o Alay 0-0 Neftchi KPK como vitória do Alay por 3-0 (o Alay com 8 vitórias e 20-17, o Neftchi com 1 empate e 41 gols contra), provavelmente um jogo dado que a página não marca; na Zona Norte, 1 gol de diferença no Issyk-Kul (o Kol Tor), no Orto-Nur e no FC Talas (o Manas Ordo); ficam os jogos.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases.
- Diferenças: tabela, Primeira fase (Zona Norte), Issyk-Kul Karakol: RSSSF {'jogos': 20, 'vitorias': 10, 'empates': 2, 'derrotas': 8, 'gols_pro': 39, 'gols_contra': 40}, jogos {'jogos': 20, 'vitorias': 10, 'empates': 2, 'derrotas': 8, 'gols_pro': 39, 'gols_contra': 41}; tabela, Primeira fase (Zona Norte), Orto-Nur Sokuluk: RSSSF {'jogos': 20, 'vitorias': 5, 'empates': 3, 'derrotas': 12, 'gols_pro': 27, 'gols_contra': 53}, jogos {'jogos': 20, 'vitorias': 5, 'empates': 3, 'derrotas': 12, 'gols_pro': 27, 'gols_contra': 52}; tabela, Primeira fase (Zona Norte), FC Talas: RSSSF {'jogos': 20, 'vitorias': 2, 'empates': 1, 'derrotas': 17, 'gols_pro': 17, 'gols_contra': 79}, jogos {'jogos': 20, 'vitorias': 2, 'empates': 1, 'derrotas': 17, 'gols_pro': 16, 'gols_contra': 78}; tabela, Primeira fase (Zona Sul), Alay Osh: RSSSF {'jogos': 12, 'vitorias': 8, 'empates': 0, 'derrotas': 4, 'gols_pro': 20, 'gols_contra': 20}, jogos {'jogos': 12, 'vitorias': 7, 'empates': 1, 'derrotas': 4, 'gols_pro': 17, 'gols_contra': 20}; tabela, Primeira fase (Zona Sul), Neftchi Kochkor-Ata: RSSSF {'jogos': 12, 'vitorias': 3, 'empates': 1, 'derrotas': 8, 'gols_pro': 13, 'gols_contra': 41}, jogos {'jogos': 12, 'vitorias': 3, 'empates': 2, 'derrotas': 7, 'gols_pro': 13, 'gols_contra': 38}.

### 2004

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Shoro desistiu depois de 2 turnos e o Neftchi depois de 3; os jogos restantes deles foram dados 0-3, e o Neftchi x Shoro do 3º turno, como derrota dos dois ("Awarded 0-3 both").
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 1 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Zamirbek Jumagulov (Dordoi Bishkek), 28.

### 2005

- Formato: pontos corridos, 8 clubes, com desempate do título.
- Jogos: RSSSF.
- o Al Fagir desistiu depois de 4 jogos e o Guardia RUOR depois de 13; o título foi decidido no play-off (Dordoy-Dinamo 1-1 Shoro-SKA, 4-2 nos pênaltis), depois do empate em 60 pontos.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube.
- Artilheiro: Yevgeny Boldygin (Zhashtyk-Ak-Altyn Kara-Suu), 23.

### 2006

- Formato: primeira fase (2 grupos), fase final, com desempate do título.
- Jogos: RSSSF.
- o Shakhtyor Kyzyl-Kiya desistiu antes da fase final; o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 Abdish-Ata), depois do empate em 24 pontos.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases.
- Artilheiro: Vyacheslav Pryanishnikov (Abdysh-Ata Kant), 24.

### 2007

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o Aviator-AAL desistiu em agosto, e os jogos dele foram anulados ("having played fewer than half"); o Neftchi desistiu ou foi excluído em outubro, e os 5 jogos restantes dele foram dados como derrota sem gols ("awarded a 0-0 loss"): ficam sem placar, com o vencedor.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 14 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube; 15 a uma letra, a letra trocada (fica a mais usada).
- Artilheiro: Almazbek Mirzaliev (Abdysh-Ata Kant), 21.

### 2008

- Formato: pontos corridos, 9 clubes, com desempate do título.
- Jogos: RSSSF.
- o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 Abdish-Ata), depois do empate em 39 pontos.
- Artilheiro: Hurshid Lutfullayev (Abdysh-Ata Kant), 13; David Tetteh (Dordoi Bishkek), 13.

### 2009

- Formato: fase regular, grupo do título, com desempate do título.
- Jogos: RSSSF.
- o título foi decidido no jogo de ouro entre o Dordoy-Dinamo e o Abdish-Ata, empatados em 11 pontos no grupo do título.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases.
- 6 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 6 sem data.
- 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.

### 2010

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o Alay desistiu (fica fora da tabela), e o 3º turno previsto foi cancelado (RSSSF).
- o ogol troca os placares dos dois jogos entre o Abdysh-Ata e o Alga (5-0 em casa e 0-3 fora; a RSSSF dá 3-0 e 0-5, que fecham a tabela); a tabela da Wikipédia dá 43 gols pró ao Dordoy, e a da RSSSF 49 (que fecha).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 4 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 4 com o dia do ogol, dentro do intervalo (D-245).
- ogol: 46 placares iguais, 2 diferentes.
- Diferenças: 2010-09-12 Abdysh-Ata Kant 3-0 Alga (2010) (ogol 5-0); 2010-09-05 Alga (2010) 0-5 Abdysh-Ata Kant (ogol 0-3); tabela RSSSF x Wikipédia, Dordoi Bishkek: 20 13-3-4 49-18 x 20 13-3-4 43-18.
- Artilheiro: Talaybek Djumatayev (Neftchi Kochkor-Ata), 15.

### 2011

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o Isik-Köl desistiu depois do 1º turno, e os jogos dele continuaram valendo ("their record remained valid").
- a tabela da Wikipédia conta os 10 jogos restantes do Isik-Köl, que desistiu, como vitórias por 3-0 dos adversários (20 jogos por clube); a RSSSF só conta os jogos disputados ("their record remained valid"): fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 47 placares iguais, 3 diferentes.
- Diferenças: 2011-06-11 Alga (2010) 0-4 Dordoi Bishkek (ogol 2-4); 2011-09-08 Abdysh-Ata Kant 1-0 Neftchi Kochkor-Ata (ogol 1-2); 2011-10-11 Neftchi Kochkor-Ata 2-1 Abdysh-Ata Kant (ogol 0-1); tabela RSSSF x Wikipédia, Dordoi Bishkek: 18 13-3-2 48-12 x 20 15-3-2 54-12; tabela RSSSF x Wikipédia, Neftchi Kochkor-Ata: 18 10-5-3 26-14 x 20 12-5-3 32-14; tabela RSSSF x Wikipédia, Abdysh-Ata Kant: 18 8-4-6 31-24 x 20 10-4-6 37-24; tabela RSSSF x Wikipédia, Alga (2010): 18 5-5-8 23-36 x 20 7-5-8 29-36; tabela RSSSF x Wikipédia, Alay Osh: 18 3-3-12 19-36 x 20 5-3-12 25-36; tabela RSSSF x Wikipédia, Issyk-Kul Karakol: 10 1-0-9 8-33 x 20 1-0-19 8-63.
- Artilheiro: Vladimir Verevkin (Alga (2010)), 12.

### 2012

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o FC-95 era a seleção sub-17 (jogadores nascidos em 1995 ou depois).
- FC-95 x Dordoi Bishkek (2012-09-04): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- Ala-Too (2012) x Alga (2010) (2012-10-12): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Kyrgyzaltyn x Abdysh-Ata Kant: data do ogol (2012-09-16; a RSSSF dá 2012-10-30).
- 7 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- ogol: 91 placares iguais, 2 diferentes.
- Diferenças: 2012-09-17 Dinamo Bishkek 2-1 Alga (2010) (ogol 6-0); 2012-09-19 Abdysh-Ata Kant 6-0 FC-95 (ogol 1-2).
- Artilheiro: Kayumzhan Sharipov (Dordoi Bishkek), 17.

### 2013

- Formato: primeira fase, segunda fase (2 grupos) com os pontos da primeira.
- Jogos: RSSSF.
- o FC-95 e o FC-96, seleções de base, passaram a se chamar Issyk-Kol e Manas em 13 de maio.
- FC-95 x Alga (2010) (2013-05-18): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- Ala-Too (2012) x Dordoi Bishkek (2013-05-22): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- FC-95 x Ala-Too (2012) (2013-06-07): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- KG United x Abdysh-Ata Kant (2013-06-11): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números são os da tabela final do grupo (com a primeira fase).
- Artilheiro: Almazbek Mirzaliev (Abdysh-Ata Kant), 20.

### 2014

- Formato: primeira fase, segunda fase (2 grupos) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números são os da tabela final do grupo (com a primeira fase).
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Kaleemullah (Dordoi Bishkek), 18.

### 2015

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- Artilheiro: Alia Sylla (Alay Osh), 17.

### 2016

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 63 placares iguais, 0 diferentes.

### 2017

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o ogol inverte os placares dos dois Kyrgyzaltyn (Kara-Balta) x Alga (1-2 e 1-2; a RSSSF dá 2-1 e 2-1, que fecham a tabela); a tabela da Wikipédia dá 15 gols contra ao Dordoy, e a da RSSSF 18.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 58 placares iguais, 2 diferentes.
- Diferenças: 2017-05-20 Kyrgyzaltyn 2-1 Alga (2010) (ogol 1-2); 2017-10-14 Alga (2010) 2-1 Kyrgyzaltyn (ogol 1-2); tabela RSSSF x Wikipédia, Dordoi Bishkek: 20 10-5-5 34-18 x 20 10-5-5 34-15.

### 2018

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- seis jogos do Alay tiveram a vitória dada ao adversário e depois revogada (RSSSF: "award of 0-0 win to ... revoked"): fica o placar de campo.
- 1 jogo(s) que a RSSSF não tem, pelo ogol: Kyrgyzaltyn 0-1 Alay Osh (2018-10-31).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 111 placares iguais, 0 diferentes.
- Artilheiro: Joel Kojo (Alay Osh), 26.

### 2019

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 112 placares iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Lider-Chempion desistiu em 22 de junho, depois de 1 jogo (fica fora da tabela, e o jogo foi anulado); depois da pausa, todos os jogos foram em Kant.
- a matriz da Wikipédia dá Abdysh-Ata 1-5 Neftchi em 1/10 e a tabela dela os números desse placar; a RSSSF e o ogol dão 0-0, que fecha a tabela da RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 56 placares iguais, 0 diferentes.
- Wikipédia: 55 placares iguais, 1 diferentes.
- Diferenças: 2020-10-01 Abdysh-Ata Kant 0-0 Neftchi Kochkor-Ata (Wikipédia 1-5); tabela RSSSF x Wikipédia, Neftchi Kochkor-Ata: 14 8-2-4 22-14 x 14 9-1-4 27-15; tabela RSSSF x Wikipédia, Abdysh-Ata Kant: 14 6-6-2 20-12 x 14 6-5-3 21-17.
- Artilheiro: Mirlan Murzaev (Dordoi Bishkek), 10.

### 2021

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia tem outros números no Abdysh-Ata e no Alay; fica a da RSSSF, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 110 placares iguais, 1 diferentes.
- Diferenças: 2021-10-17 Alga (2010) 4-1 Kyrgyzaltyn (ogol 3-0); tabela RSSSF x Wikipédia, Abdysh-Ata Kant: 28 16-9-3 65-33 x 28 17-8-3 66-31; tabela RSSSF x Wikipédia, Alay Osh: 28 13-8-7 47-37 x 28 13-7-8 45-38.
- Artilheiro: Mirbek Akhmataliev (Abdysh-Ata Kant), 17.

### 2022

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 a uma letra, a letra trocada (fica a mais usada).
- ogol: 135 placares iguais, 0 diferentes.
- Artilheiro: Emmanuel Yaghr (Alay Osh), 14; Eldar Moldojunusov (Neftchi Kochkor-Ata), 14; Atay Djumaşev (Abdysh-Ata Kant), 14.

### 2023

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia tem 1 gol de diferença no Ilbirs e no OshMU; fica a da RSSSF, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 133 placares iguais, 1 diferentes.
- Diferenças: 2023-10-21 Alga (2010) 2-1 Dordoi Bishkek (ogol 1-2); tabela RSSSF x Wikipédia, Ilbirs: 27 7-5-15 32-53 x 27 7-5-15 31-53; tabela RSSSF x Wikipédia, OshMU: 27 6-5-16 29-53 x 27 6-5-16 29-52.
- Artilheiro: Danin Talovic (Dordoi Bishkek), 14.

### 2024

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia tem 1 gol a mais pró e contra no OshMU e no Kyrgyzaltyn; fica a da RSSSF, que fecha com os jogos.
- Talant x Dordoi Bishkek (2024-03-30): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- Neftchi Kochkor-Ata x Dordoi Bishkek (2024-05-19): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 134 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, OshMU: 27 6-7-14 27-43 x 27 6-7-14 28-44; tabela RSSSF x Wikipédia, Kyrgyzaltyn: 27 4-8-15 19-40 x 27 4-8-15 20-41.

### 2025

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a liga cresceu para 14 clubes, com 4 clubes novos (Bars, AsiaGoal, Bishkek City e FC Uzgen).
- a matriz de resultados da Wikipédia tem 24 casas com o placar invertido ou de outro jogo; a RSSSF e o ogol concordam em todos os 177 jogos casados.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 177 placares iguais, 0 diferentes.
- Wikipédia: 158 placares iguais, 24 diferentes.
- Diferenças: 2025-03-04 Dordoi Bishkek 0-0 OshMU (Wikipédia 2-1); 2025-03-04 Neftchi Kochkor-Ata 0-2 Alay Osh (Wikipédia 2-0); 2025-03-05 Talant 3-0 Bars Issyk-Kul (Wikipédia 0-3); 2025-03-06 Alga (2010) 0-4 Muras United (Wikipédia 2-0); 2025-03-11 Dordoi Bishkek 3-1 Alga (2010) (Wikipédia 1-1); 2025-03-12 Ilbirs 0-0 Talant (Wikipédia 1-2); 2025-03-26 OshMU 0-1 Alay Osh (Wikipédia 1-0); 2025-03-28 FC Uzgen 3-0 Kyrgyzaltyn (Wikipédia 0-3); 2025-04-03 Abdysh-Ata Kant 2-1 Neftchi Kochkor-Ata (Wikipédia 1-2); 2025-04-05 Ilbirs 3-2 Bishkek City (Wikipédia 2-3); 2025-04-11 Alga (2010) 1-2 Alay Osh (Wikipédia 2-1); 2025-04-13 Bishkek City 0-1 Muras United (Wikipédia 1-0); 2025-04-18 Ilbirs 0-2 Kyrgyzaltyn (Wikipédia 2-0); 2025-04-19 Muras United 2-1 FC Uzgen (Wikipédia 1-0); 2025-04-20 Alga (2010) 0-1 Abdysh-Ata Kant (Wikipédia 1-0); 2025-04-26 Talant 1-2 Alga (2010) (Wikipédia 2-1); 2025-05-01 Muras United 2-1 Bars Issyk-Kul (Wikipédia 1-2); 2025-05-02 OshMU 3-0 Bishkek City (Wikipédia 0-3); 2025-06-21 FC Uzgen 2-0 AsiaGoal (Wikipédia 1-2); 2025-09-23 Ilbirs 1-1 Alga (2010) (Wikipédia 2-0); 2025-07-31 FC Uzgen 2-0 Talant (Wikipédia 2-1); 2025-08-02 Bishkek City 2-3 AsiaGoal (Wikipédia 0-1); 2025-08-08 Neftchi Kochkor-Ata 2-0 Ilbirs (Wikipédia 2-2); 2025-08-23 OshMU 1-0 FC Uzgen (Wikipédia 2-0).
- Artilheiro: Richard Romário (OshMU), 19.

### 2026

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a liga passou a se chamar Jogorku Liga (Higher League); 16 clubes.
- o Abdış-Ata x Bars de 9/5 (2-1 em campo) foi dado ao Bars sem gols (RSSSF: "Awarded 0-0 win to Bars, Abdış-Ata fielded a suspended player"), e a tabela da RSSSF conta a vitória sem os gols; a da Wikipédia conta 3-0; o ogol dá os dois Talant x Asia Talas com o mando trocado (o mesmo resultado).
- Muras United x Dordoi Bishkek (2026-04-15): mando do ogol (a RSSSF repete o mando do outro jogo do par).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada).
- ogol: 236 placares iguais, 2 diferentes.
- Diferenças: 2026-03-07 Talant 4-1 Asia Talas (ogol 2-4); 2026-11-02 Asia Talas 4-2 Talant (ogol 1-4); tabela RSSSF x Wikipédia, Bars Issyk-Kul: 30 22-4-4 78-35 x 30 22-4-4 81-35; tabela RSSSF x Wikipédia, Abdysh-Ata Kant: 30 4-6-20 21-51 x 30 4-6-20 21-54.
- Artilheiro: Mykola Ahapov (Asia Talas), 20.
