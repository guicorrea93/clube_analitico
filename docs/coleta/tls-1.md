# Campeonato Timorense (1ª divisão) — coleta de dados

Gerado por `python coleta/tls-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tls-1/pacote/`.

**Edições:** 8. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga nacional atual, a Primeira
Divisão da Liga Futebol Amadora, a LFA, que virou Liga Futebol Timor-Leste, a LFTL, em agosto de 2020; de 2016 a 2026,
as 8 edições da contagem "Number of Wins (8, since 2015)" da lista de campeões da RSSSF e da Wikipédia): 2016, 2017,
2018, 2019, 2021, 2023, 2025 e 2026. Campeão: a lista da RSSSF (`oosttimchamp.html`); vice: a tabela. Títulos:
Karketu Dili 4, Benfica Laulara 2, Boavista Timor-Leste 1, Lalenok United 1.

**Decisões do Guilherme:** a Faze Apuramentu (a qualificação de dezembro de 2015 a janeiro de 2016, com 21 clubes em 4
grupos, que separou a Primeira da Segunda Divisaun) fica de fora, citada na observação, e a edição se chama "2016" (a
RSSSF diz "2015/16"; a Primeira Divisaun foi de fevereiro a julho de 2016); a Copa FFTL de 2020 e de 2024, que
substituiu a liga nesses anos, fica de fora (é copa; a RSSSF diz "not held" e a Wikipédia não conta o título): 2020,
2022 e 2024 ficam sem edição; os campeonatos da colônia portuguesa (1973, abandonado, e 1974) ficam de fora.

**Fora do pacote:** também os nacionais sem campeão conhecido (2001, 2004 e a Superliga de 2005/06), a Taça Digicel
(2010 e 2011, seleções distritais), a 2ª e a 3ª divisão, as copas (Taça 12 de Novembro, Supertaça, Taça da Liga) e a
temporada seguinte.

**O que há:** as 8 edições com a tabela final e todos os jogos da RSSSF, com a data e a rodada; autores de gol em
2021 (todos os 52 gols); sem cartões.

**Fontes:** RSSSF (`data/coleta/tls-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oosttim2016.html` a
`oosttim2026.html`; a de 2021 é a `oosttim2022.html`, com o título "East Timor 2021"); ogol (competição
"liga-timor-leste", id 2734: as 8 temporadas completas; os rótulos 2006, 2010, 2011 e 2020 não são a liga;
`data/coleta/tls-1/ogol/` e `data/cache/ogol-tls-1/`); Wikipédia em inglês (o artigo da Primeira Divisão, com a lista
de campeões e os artilheiros; os artigos das temporadas, com a tabela e a matriz de resultados: os de 2017, 2018 e 2019
são "<ano> LFA Primeira"; o de 2023 não existe; os artigos dos clubes; `data/coleta/tls-1/wikipedia/`); Wikipédia
de e fr (os artigos das temporadas, `wikipedia/outras_linguas/`: a segunda fonte dos artilheiros e a conferência dos 36
jogos de 2023, todos iguais). A ESPN não tem
a liga.

**Clubes:** 16, todos novos no banco, com o país TLS (novo: Timor-Leste, AFC). Nome curto, sem o "FC"
(motivos no `coleta/tls-1/clubes_tls.py`); "Benfica Laulara", "Académica de Dili", "Boavista Timor-Leste" e "Santa Cruz
de Dili" porque "Benfica", "Académica", "Boavista" e "Santa Cruz" já são de clubes de outros países no banco.
Identidade pela regra D-29 a, pelas notas da RSSSF e pelos artigos dos clubes: Boavista Timor-Leste = Carsae FC
(trocou de nome em 2018); Coração = Atlético Ultramar (Manatuto) = Atlético Ultramar/Coração (trocas de nome em 2023 e
2025); Benfica Laulara (SLB Laulara) não é o Sport Dili e Benfica, da 2ª divisão; Porto Taibesse = "Porto Taibessi" =
"Porto Taibesi". Os nomes de cada época vão na observação do clube (`clubes.csv`).

**Regras:** placar oficial; o jogo dado de 2023 (Benfica Laulara x Karketu Dili, 0-5, W.O.) com o placar dado, e os 3
pontos a menos do Benfica Laulara no `ajuste_pontos`; o jogo abandonado e completado noutro dia (2019 e 2026) é um jogo
só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); os clubes que desistiram antes de jogar (Boavista em 2021,
Lalenok United em 2023) ficam fora da classificação; a hora de 28 jogos de 2026 onde a Wikipédia pt e o transfermarkt
dão a mesma (TLS1-007, como a D-251; 2025 sem hora: o transfermarkt não tem a temporada). Correções com prova em `coleta/tls-1/explicacoes.py` (só o texto da
página: uma nota partida em duas linhas e uma data com o mês trocado, "[Jan 21]" por "[Jun 21]"); 2025: o mando de um
jogo pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF (`importar.mando_ogol_wiki`, a regra do
phi-1). Classificação: a tabela final da RSSSF, com o campeão em cima; desempate pelo saldo até 2023 e pelo confronto
direto em 2025 e 2026 (as notas da RSSSF). Rebaixado: quem a tabela final da RSSSF marca "Relegated", conferido com a
temporada seguinte; em 2026 só o AS Marca e o Aitana (a Wikipédia en e a fr não rebaixam o Coração e o Assalam, que a
RSSSF dá; a 2027 decide). Pontos por vitória: 3. Artilheiro: só onde duas fontes se conferem (D-75): o da tabela "Top
scorers" do artigo da Primeira Divisão na Wikipédia com a RSSSF (2018), a Wikipédia de (2017) ou a soma dos autores da
RSSSF (2021), e em 2026 a Wikipédia com a Rafa FM (23/07/2026; TLS1-002); 2016, 2019, 2023 e 2025 ficam sem (só a
Wikipédia en).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha nas 8 edições); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol (todos iguais) e contra a matriz da Wikipédia.

**Resumo:** 371 jogos, 52 gols com autor; sem cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 2016 | 8 | 56 | 139 | 0 | RSSSF | Benfica Laulara | Karketu Dili |
| 2017 | 8 | 56 | 176 | 0 | RSSSF | Karketu Dili | Ponta Leste |
| 2018 | 8 | 56 | 214 | 0 | RSSSF | Boavista Timor-Leste | Karketu Dili |
| 2019 | 8 | 56 | 206 | 0 | RSSSF | Lalenok United | Boavista Timor-Leste |
| 2021 | 7 | 21 | 52 | 52 | RSSSF | Karketu Dili | Lalenok United |
| 2023 | 9 | 36 | 110 | 0 | RSSSF | Karketu Dili | Emmanuel |
| 2025 | 10 | 45 | 98 | 0 | RSSSF | Karketu Dili | Emmanuel |
| 2026 | 10 | 45 | 120 | 0 | RSSSF | Benfica Laulara | Santa Cruz de Dili |

## Conferência e observações, edição a edição

### 2016

- Formato: pontos corridos em turno e returno, 8 clubes.
- Jogos: RSSSF.
- a primeira Primeira Divisaun da Liga Futebol Amadora (LFA), em turno e returno com 8 clubes, de fevereiro a julho de 2016, todos os jogos no Estádio Municipal de Dili; a Faze Apuramentu (dezembro de 2015 a janeiro de 2016: 21 clubes em 4 grupos, os 2 primeiros de cada grupo para a Primeira Divisaun e os outros para a Segunda) fica de fora (é a qualificação, como a repescagem); a RSSSF chama a temporada de "2015/16"; o campeão ficou no saldo e nos gols pró (Benfica Laulara 21 pontos, +4, 22 gols; Karketu Dili 21 pontos, +4, 18 gols).
- a tabela da Wikipédia dá a Académica de Dili com 18-17 nos gols e o Ponta Leste com 16-18; os jogos da RSSSF, que o ogol dá iguais (56 de 56), somam 17-16 e 17-19, como a tabela da RSSSF; a matriz de resultados da Wikipédia tem só 24 dos 56 placares (os 24 iguais à RSSSF).
- 31 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF).
- ogol: 56 iguais, 0 diferentes.
- Wikipédia: 24 iguais, 0 diferentes.
- tabela da Wikipédia: 6 iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Académica de Dili: 14 5-5-4 17-16 x 14 5-5-4 18-17; tabela RSSSF x Wikipédia, Ponta Leste: 14 6-2-6 17-19 x 14 6-2-6 16-18.

### 2017

- Formato: pontos corridos em turno e returno, 8 clubes.
- Jogos: RSSSF.
- turno e returno com 8 clubes (fevereiro a setembro de 2017).
- a RSSSF e o ogol dão o Carsae (hoje Boavista Timor-Leste) em casa nos dois jogos contra o Cacusan (1-1 em 04/03 e 3-2 em 01/07), e a matriz da Wikipédia dá o segundo como Cacusan 2-3 Carsae; com o mando da Wikipédia, cada clube teria 7 jogos em casa (com o da RSSSF, o Carsae tem 8 e o Cacusan 6); sem prova, fica a RSSSF (a confirmar; os jogos eram em campo neutro: a Wikipédia de dá Maliana e Baucau); a Wikipédia de concorda com a en (Carsae 1:1 Cacusan em 04/03 e Cacusan 2:3 Carsae em 01/07), e a fr põe o mando ao contrário nos dois jogos (Cacusan 1-1 Carsae e Carsae 3-2 Cacusan) (procurado em 30/12/2026).
- 8 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF).
- ogol: 56 iguais, 0 diferentes.
- Wikipédia: 55 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- Artilheiro: Tingga (Karketu Dili), 13.

### 2018

- Formato: pontos corridos em turno e returno, 8 clubes.
- Jogos: RSSSF.
- turno e returno com 8 clubes (março a julho de 2018); o Carsae passou a se chamar Boavista FC Timor-Leste.
- a matriz da Wikipédia troca o mando dos dois jogos entre a Académica de Dili e o Ponta Leste (Académica 1-5 Ponta Leste e Ponta Leste 1-2 Académica); a RSSSF e o ogol dão Académica 2-1 Ponta Leste (07/06) e Ponta Leste 5-1 Académica (26/07), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz.
- ogol: 56 iguais, 0 diferentes.
- Wikipédia: 54 iguais, 2 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- Diferenças: 2018-06-07 Académica de Dili 2-1 Ponta Leste (Wikipédia 1-5); 2018-07-26 Ponta Leste 5-1 Académica de Dili (Wikipédia 1-2).
- Artilheiro: Fábio Christian (Coração), 17.

### 2019

- Formato: pontos corridos em turno e returno, 8 clubes.
- Jogos: RSSSF.
- turno e returno com 8 clubes (abril a setembro de 2019); o Boavista x Lalenok United de 11/08 foi abandonado aos 68' (1-1) e os 22' que faltavam foram jogados em 14/08 (2-1, o placar final); em 15/08/2020 a LFA passou a se chamar Liga Futebol Timor-Leste (LFTL).
- a matriz da Wikipédia dá Ponta Leste 3-1 Karketu Dili; a RSSSF e o ogol dão 1-2 (10/08), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz.
- 18 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF).
- ogol: 56 iguais, 0 diferentes.
- Wikipédia: 55 iguais, 1 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- Diferenças: 2019-08-10 Ponta Leste 1-2 Karketu Dili (Wikipédia 3-1).

### 2021

- Formato: pontos corridos em turno único, 7 clubes.
- Jogos: RSSSF.
- turno único com 7 clubes (novembro e dezembro de 2021), todos os jogos no Estádio Municipal de Dili; o Boavista Timor-Leste desistiu antes do começo (RSSSF: "withdrew"), e o clube de cada rodada sem jogo folgou; 2020 não teve liga (a Copa FFTL, uma copa, no lugar).
- Boavista Timor-Leste desistiu antes de jogar (RSSSF: "withdrew"): fora da classificação.
- ogol: 21 iguais, 0 diferentes.
- Wikipédia: 21 iguais, 0 diferentes.
- tabela da Wikipédia: 7 iguais, 0 diferentes.
- Artilheiro: Daniel Adade (Lalenok United), 5; Hasan Costa (Assalam), 5; Francyatma Kefi (Aitana), 5.

### 2023

- Formato: pontos corridos em turno único, 9 clubes.
- Jogos: RSSSF.
- turno único com 9 clubes (fevereiro a abril de 2023); o Lalenok United desistiu antes do começo (RSSSF: "withdrew"); o Benfica Laulara não foi ao jogo da última rodada contra o Karketu Dili (dado 0-5), perdeu 3 pontos e foi rebaixado como punição a mais, mas o rebaixamento foi revogado depois (o ogol também dá o 0-5); 2022 não teve liga; o artigo da temporada na Wikipédia en não existe; o da Wikipédia de ("Liga Futebol Amadora Primeira Divisão 2023") dá os 36 jogos com a data e o placar iguais aos do pacote (o Benfica Laulara x Karketu Dili em nota: o não comparecimento), conferido em 30/12/2026.
- Benfica Laulara: -3 pontos (3 pontos a menos por não ir ao jogo da 9ª rodada contra o Karketu Dili (dado 0-5; RSSSF: "Benfica had 3 points deducted for their no show in round 9"); o rebaixamento, punição a mais, foi revogado depois).
- Lalenok United desistiu antes de jogar (RSSSF: "withdrew"): fora da classificação.
- ogol: 35 iguais, 0 diferentes.

### 2025

- Formato: pontos corridos em turno único, 10 clubes.
- Jogos: RSSSF.
- turno único com 10 clubes (maio a agosto de 2025); o desempate dos clubes com os mesmos pontos é o confronto direto (RSSSF: os números entre colchetes da tabela); a Atlético Ultramar/Coração passou a se chamar Coração FC; 2024 não teve liga (a Copa FFTL no lugar).
- a matriz da Wikipédia dá AS Marca 1-2 Porto Taibesse (o mando ao contrário); a RSSSF e o ogol dão Porto Taibesse 2-1 AS Marca (06/07); o ogol dá o mando ao contrário em dois jogos (Ponta Leste 0-2 Académica de Dili, 14/06, e Benfica Laulara 0-1 Assalam, 15/06), e a RSSSF e a matriz da Wikipédia concordam: fica a RSSSF; a matriz não tem o Porto Taibesse 2-1 Ponta Leste (12/07).
- 1 jogo(s) com o mando do ogol e da Wikipédia, que concordam contra a RSSSF: 2025-06-28 DIT 1-2 Ponta Leste.
- ogol: 43 iguais, 0 diferentes.
- ogol (mando trocado): 2 iguais, 0 diferentes.
- Wikipédia: 43 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- Diferenças: 2025-06-14 Académica de Dili 2-0 Ponta Leste (mando trocado no ogol: Ponta Leste 0-2 Académica de Dili); 2025-06-15 Assalam 1-0 Benfica Laulara (mando trocado no ogol: Benfica Laulara 0-1 Assalam).

### 2026

- Formato: pontos corridos em turno único, 10 clubes.
- Jogos: RSSSF.
- turno único com 10 clubes (maio a julho de 2026); o Aitana x Porto Taibesse de 23/05 foi interrompido no intervalo pela chuva (0-0) e o 2º tempo foi jogado em 24/05 (0-0, o placar final); o Porto Taibesse e o Coração empataram nos pontos (10) e no confronto direto (2-2; RSSSF: "[2-2]"), e o Porto Taibesse ficou à frente pelo saldo.
- 1 jogo(s) com a data do ogol diferente da RSSSF em mais de 1 dia: o ogol põe em geral os jogos da rodada no dia do primeiro jogo dela, e a RSSSF dá o dia de cada jogo (fica a da RSSSF).
- ogol: 44 iguais, 0 diferentes.
- ogol (mando trocado): 1 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- Diferenças: 2026-06-27 Emmanuel 1-1 Aitana (mando trocado no ogol: Aitana 1-1 Emmanuel).
- Artilheiro: Ítalo Pimentel (Benfica Laulara), 8.
