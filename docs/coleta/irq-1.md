# Campeonato Iraquiano (1ª divisão) — coleta de dados

Gerado por `python coleta/irq-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/irq-1/pacote/`.

**Edições:** 53. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: a liga nacional, de 1974/75 a 2025/26,
criada em 18/08/1974), em duas partes: a 1 com as temporadas de tabela única (e a de 2000/01, cuja liga é a fase final de
16 clubes), a 2 com as 11 em fases (`parte2.py`): 1988/89, 2003/04 a 2010/11, 2014/15 e 2015/16. Campeão: a lista da
RSSSF (`iraqchamp.html`); vice: o 2º da tabela ou o finalista. Sem campeão (abandonadas): 1984/85, 2002/03, 2003/04,
2013/14, 2019/20 e "2020" (a temporada curta de janeiro a junho de 2020), com a tabela no momento do abandono. Títulos:
Al-Zawraa 14, Al-Quwa Al-Jawiya 8, Al-Shorta 8, Al-Talaba 5, Erbil 4, Al-Rasheed 3, Al-Minaa 1, Salahaddin 1, Al-Jaish 1, Duhok 1, Naft Al-Wasat 1.

**Fora do pacote:** a liga de Bagdá (1948 a 1973) e a liga dos institutos de 1973/74, a copa, a supercopa, o Umm
Al-Maarik e os torneios, a 2ª divisão, as ligas do Curdistão, a repescagem, a fase de classificação de 2000/01 e a rodada
de acesso de dezembro de 2009.

**Fontes:** RSSSF (`data/coleta/irq-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela, as rodadas e,
em muitos anos, a tabela de confrontos, a matriz de resultados lida em `ler_rsssf._cruzada`, por coluna; autores dos gols
em parte); ogol (competição "liga-iraquiana", jogos de 2018/19 em diante, `data/coleta/irq-1/ogol/` e
`data/cache/ogol-irq-1/`); Wikipédia em inglês (artigos das temporadas, quase todos com a tabela e a matriz de
resultados, e os artigos dos clubes, em `data/coleta/irq-1/wikipedia/`); transfermarkt (rodadas da "Iraq Stars League",
IRQ1, de 2018/19 em diante, com os autores dos gols de 2023/24 em diante: `coleta/irq-1/baixar_tm_gols.py`,
`data/coleta/irq-1/transfermarkt/` e `data/cache/tm-irq-1/`; pendência de fonte de 25/12/2026). A Wikipédia em árabe
(`data/cache/wikiar-irq-1/`, as matrizes do arquivo de Ali Al-Sabti e do kooora) só confere. O kooora.com antigo não
existe mais (o endereço leva ao site novo, sem o arquivo) e o site da federação não responde.

**Clubes:** 80, todos do Iraque. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "SC"/"FC".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF (motivos no `coleta/irq-1/clubes_irq.py`):
Al-Quwa Al-Jawiya = Al-Tayaran; Al-Talaba = Al-Jami'a; Amanat Baghdad = Al-Amana = Al-Baladiyat = o "Nadi Baghdad" da
RSSSF; Al-Tijara = Al-Iktisad; Kirkuk = Wahid Huzairan; Al-Difaa Al-Jawi = Al-Estiqlal; Al-Etisalat = Al-Bareed; Pires =
Dasinia; Masafi Al-Wasat = Al-Masafi; 1988/89: Al-Nasr = Al-Ramadi e Al-Hurriya = Al-Amarah (links da Wikipédia);
separados: Al-Rasheed (1983-1990) ≠ Al-Karkh (ficou com a vaga), Al-Kahrabaa ≠ Al-Sina'at Al-Kahrabaiya, Naft Maysan ≠
Maysan, Babil ≠ Al-Hilla, Sirwan ≠ Sirwan Al-Jadid, Masafi Al-Janoob ≠ Masafi Al-Wasat. Homônimos com a cidade: Al-Shabab
de Baghdad e Al-Ittihad de Basra (há os da Arábia Saudita), Ararat de Erbil (há o de Teerã).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora (menos o
de resultado mantido, "result stood"). Jogos: a RSSSF quando tem todos (as rodadas, com a data, e a tabela de confrontos,
sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo jogo; o mando e o placar invertidos corrigem o mando da
lista; o resto da tabela de confrontos entra sem a data); em 1979/80 e 1989/90, a lista da RSSSF com os dois jogos do
par numa linha (as duas datas; lida desde 25/12/2026); o ogol em 2025/26; a matriz da Wikipédia em 2011/12 (sem jogos na
RSSSF nem no ogol), sem a data. Onde a lista da RSSSF não diz o mando (1974/75, 1975/76, 1981/82...) ou põe o mesmo
clube em casa nos dois jogos do par (nas temporadas em fases), o mando pela matriz da Wikipédia. A data do ogol quando a
da RSSSF põe um clube em dois jogos no dia. **D-228** (25/12/2026): o jogo sob um cabeçalho de vários dias da RSSSF
("Round 1 [Oct 3, 4]") fica sem data, com "data entre 3 e 4/10 (a página dá só o intervalo)" na observação: 396 jogos (1975/76 12, 1991/92 370, 2004/05 14).
Correções com prova em `coleta/irq-1/explicacoes.py`. Classificação: nas de tabela única, a tabela final da RSSSF, com o
campeão em cima e os excluídos no meio da temporada (1990/91) no fim; nas em fases, campeão e vice pela final, 3º e 4º pela
disputa do 3º lugar (ou os semifinalistas), depois cada fase, da última para a primeira, pela posição no grupo e pelos
pontos, com os números das fases de grupos somados (sem o mata-mata). Pontos por vitória tirados da tabela (2 até 1993/94,
menos 1984/85; 3 depois; 1994/95 com bônus; 1988/89, no grupo de Bagdá, 3, 2 e 1). Rebaixado: o marcado na tabela.
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2024/25 e 2025/26 pelo transfermarkt,
iguais aos da Wikipédia); abaixo disso, quando o líder da soma é o 1º da lista de artilheiros da RSSSF, com os mesmos gols
(2009/10 e 2010/11; desde 25/12/2026).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (nas em fases, grupo a grupo); a tabela da RSSSF contra a
da Wikipédia e os placares que ficam contra a matriz da Wikipédia (só nas de tabela única; fora 1986/87 e 1992/93, com
mais de dois jogos por par); os placares da RSSSF contra os do ogol.

**Edições sem jogos:** 0 ().

**Resumo:** 14255 jogos, 6757 gols com autor (1746 do transfermarkt); sem cartões e sem estádio (nenhuma fonte
acessível os tem; o transfermarkt só mostra o vermelho).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1974/75 | 10 | 90 | 242 | 0 | RSSSF | Al-Quwa Al-Jawiya | Al-Naqil |
| 1975/76 | 13 | 156 | 337 | 0 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1976/77 | 12 | 66 | 133 | 0 | RSSSF | Al-Zawraa | Al-Talaba |
| 1977/78 | 14 | 91 | 192 | 0 | RSSSF | Al-Minaa | Al-Zawraa |
| 1978/79 | 13 | 78 | 172 | 0 | RSSSF | Al-Zawraa | Al-Shorta |
| 1979/80 | 12 | 132 | 274 | 0 | RSSSF | Al-Shorta | Al-Zawraa |
| 1980/81 | 12 | 66 | 144 | 0 | RSSSF | Al-Talaba | Al-Shorta |
| 1981/82 | 12 | 132 | 297 | 4 | RSSSF | Al-Talaba | Al-Quwa Al-Jawiya |
| 1982/83 | 12 | 132 | 269 | 13 | RSSSF | Salahaddin | Al-Talaba |
| 1983/84 | 13 | 156 | 322 | 0 | RSSSF | Al-Jaish | Al-Talaba |
| 1984/85 | 14 | 120 | 262 | 0 | RSSSF | — | — |
| 1985/86 | 16 | 120 | 250 | 0 | RSSSF | Al-Talaba | Al-Rasheed |
| 1986/87 | 12 | 264 | 479 | 9 | RSSSF | Al-Rasheed | Al-Jaish |
| 1987/88 | 16 | 240 | 467 | 0 | RSSSF | Al-Rasheed | Al-Jaish |
| 1988/89 | 29 | 134 | 341 | 0 | RSSSF | Al-Rasheed | Al-Talaba |
| 1989/90 | 14 | 182 | 369 | 0 | RSSSF | Al-Quwa Al-Jawiya | Al-Rasheed |
| 1990/91 | 17 | 211 | 437 | 0 | RSSSF | Al-Zawraa | Al-Talaba |
| 1991/92 | 20 | 380 | 751 | 25 | RSSSF | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1992/93 | 24 | 828 | 1839 | 0 | RSSSF | Al-Talaba | Al-Zawraa |
| 1993/94 | 26 | 650 | 1559 | 0 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1994/95 | 24 | 552 | 1539 | 0 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1995/96 | 12 | 132 | 310 | 0 | RSSSF | Al-Zawraa | Al-Najaf |
| 1996/97 | 16 | 240 | 597 | 0 | RSSSF | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1997/98 | 16 | 240 | 647 | 0 | RSSSF | Al-Shorta | Al-Quwa Al-Jawiya |
| 1998/99 | 16 | 240 | 677 | 0 | RSSSF | Al-Zawraa | Al-Talaba |
| 1999/00 | 26 | 650 | 1620 | 0 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2000/01 | 16 | 240 | 596 | 195 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2001/02 | 20 | 378 | 971 | 862 | RSSSF | Al-Talaba | Al-Quwa Al-Jawiya |
| 2002/03 | 20 | 269 | 667 | 601 | RSSSF | — | — |
| 2003/04 | 25 | 93 | 229 | 123 | RSSSF | — | — |
| 2004/05 | 35 | 302 | 721 | 409 | RSSSF | Al-Quwa Al-Jawiya | Al-Minaa |
| 2005/06 | 28 | 197 | 423 | 403 | RSSSF | Al-Zawraa | Al-Najaf |
| 2006/07 | 23 | 150 | 319 | 273 | RSSSF | Erbil | Al-Quwa Al-Jawiya |
| 2007/08 | 29 | 320 | 678 | 88 | RSSSF | Erbil | Al-Zawraa |
| 2008/09 | 27 | 340 | 701 | 0 | RSSSF | Erbil | Al-Najaf |
| 2009/10 | 36 | 637 | 1376 | 1263 | RSSSF | Duhok | Al-Talaba |
| 2010/11 | 28 | 366 | 785 | 743 | RSSSF | Al-Zawraa | Erbil |
| 2011/12 | 20 | 366 | 808 | 0 | Wikipédia | Erbil | Duhok |
| 2012/13 | 18 | 305 | 775 | 0 | RSSSF | Al-Shorta | Erbil |
| 2013/14 | 16 | 177 | 400 | 0 | RSSSF | — | — |
| 2014/15 | 19 | 188 | 385 | 0 | RSSSF | Naft Al-Wasat | Al-Quwa Al-Jawiya |
| 2015/16 | 20 | 198 | 410 | 0 | RSSSF | Al-Zawraa | Naft Al-Wasat |
| 2016/17 | 19 | 342 | 725 | 0 | RSSSF | Al-Quwa Al-Jawiya | Al-Naft |
| 2017/18 | 20 | 380 | 858 | 0 | RSSSF | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2018/19 | 20 | 380 | 848 | 0 | RSSSF | Al-Shorta | Al-Quwa Al-Jawiya |
| 2019/20 | 20 | 32 | 79 | 0 | RSSSF | — | — |
| 2020 | 15 | 33 | 63 | 0 | RSSSF | — | — |
| 2020/21 | 20 | 380 | 773 | 0 | RSSSF | Al-Quwa Al-Jawiya | Al-Zawraa |
| 2021/22 | 20 | 380 | 766 | 0 | RSSSF | Al-Shorta | Al-Quwa Al-Jawiya |
| 2022/23 | 20 | 380 | 828 | 0 | RSSSF | Al-Shorta | Al-Quwa Al-Jawiya |
| 2023/24 | 20 | 380 | 872 | 20 | RSSSF | Al-Shorta | Al-Quwa Al-Jawiya |
| 2024/25 | 20 | 380 | 863 | 851 | RSSSF | Al-Shorta | Al-Zawraa |
| 2025/26 | 20 | 380 | 932 | 875 | ogol | Al-Quwa Al-Jawiya | Al-Shorta |

## Conferência e observações, edição a edição

### 1974/75

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- primeira temporada da liga nacional de clubes (criada em 18/08/1974); a RSSSF não dá as datas dos jogos.
- 37 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 86 placares iguais, 2 diferentes.
- Diferenças: None Al-Shorta 3-0 Al-Jaish (Wikipédia 3-1); None Al-Shorta 4-1 Al-Jaish (Wikipédia 3-1); tabela RSSSF x Wikipédia, Al-Shorta: 18 8-3-7 29-32 x 18 8-3-7 29-33; tabela RSSSF x Wikipédia, Al-Jaish: 18 3-4-11 12-30 x 18 3-4-11 13-30.

### 1975/76

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- 42 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 12 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação).
- Wikipédia: 140 placares iguais, 2 diferentes.
- Diferenças: None Al-Tijara 1-0 Babil (Wikipédia 0-1); 1976-02-23 Al-Tijara 2-0 Babil (Wikipédia 0-1); tabela RSSSF x Wikipédia, Al-Tijara: 24 9-7-8 25-27 x 24 8-7-9 24-28; tabela RSSSF x Wikipédia, Babil: 24 4-7-13 16-37 x 24 5-7-12 17-36.
- Artilheiro: Thamer Yousif (Al-Zawraa), 13.

### 1976/77

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Wikipédia: 55 placares iguais, 0 diferentes.
- Artilheiro: Zahrawi Jaber (Al-Shorta), 6.

### 1977/78

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- a lista de jogos da RSSSF tem "[Oct 289"; lido como 28/10, entram o Amanat Baghdad 0-1 Al-Sinaa (o jogo que faltava) e a 5ª rodada de 31/10 (antes na 4ª, em 25/10, com dois jogos do Salahaddin no dia); três jogos com o mando trocado pela matriz da Wikipédia (Al-Zawraa 5-0 Al-Thawra, Al-Quwa Al-Jawiya 2-0 Amanat Baghdad, Al-Talaba 1-0 Al-Tijara), que fecham a tabela da RSSSF (RC5-648).
- Wikipédia: 49 placares iguais, 2 diferentes.
- Diferenças: 1977-10-22 Al-Tijara 0-0 Al-Thawra (Wikipédia 1-0); 1978-02-09 Al-Tijara 2-1 Al-Hilla (Wikipédia 3-1); tabela RSSSF x Wikipédia, Al-Tijara: 13 3-4-6 11-17 x 13 4-3-6 13-17; tabela RSSSF x Wikipédia, Al-Thawra: 13 3-4-6 9-16 x 13 3-3-7 9-17; tabela RSSSF x Wikipédia, Al-Hilla: 13 1-2-10 4-29 x 13 1-2-10 4-30.
- Artilheiro: Jalil Hanoon (Al-Minaa), 11.

### 1978/79

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- Wikipédia: 70 placares iguais, 0 diferentes.
- Artilheiro: Falah Hassan (Al-Zawraa), 7.

### 1979/80

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o primeiro clube em casa no 1º jogo).
- em 22 dos 66 pares, a matriz de resultados da Wikipédia (en e ar, do arquivo de Ali Al-Sabti) dá os dois resultados com o mando trocado; fica o mando da RSSSF, que o diz ("first team mentioned home in first match") e dá as datas; Al-Bahri 0-0 Al-Talaba pela RSSSF (a matriz dá 1-1; a tabela da RSSSF fecha com 0-0).
- Wikipédia: 73 placares iguais, 45 diferentes.
- Diferenças: 1979-09-21 Al-Minaa 0-3 Al-Talaba (Wikipédia 0-2); 1979-12-22 Al-Talaba 2-0 Al-Minaa (Wikipédia 3-0); 1979-09-27 Al-Zawraa 0-1 Al-Tijara (Wikipédia 1-0); 1980-01-02 Al-Tijara 0-1 Al-Zawraa (Wikipédia 1-0); 1979-09-28 Amanat Baghdad 1-3 Al-Minaa (Wikipédia 4-0); 1980-01-03 Al-Minaa 0-4 Amanat Baghdad (Wikipédia 3-1); 1979-09-29 Al-Shabab de Baghdad 0-1 Al-Quwa Al-Jawiya (Wikipédia 1-0); 1980-01-04 Al-Quwa Al-Jawiya 0-1 Al-Shabab de Baghdad (Wikipédia 1-0); 1979-10-08 Amanat Baghdad 0-0 Al-Shorta (Wikipédia 1-1); 1980-01-16 Al-Shorta 1-1 Amanat Baghdad (Wikipédia 0-0); 1979-10-13 Al-Bahri 1-3 Al-Shabab de Baghdad (Wikipédia 1-4); 1980-01-18 Al-Shabab de Baghdad 4-1 Al-Bahri (Wikipédia 3-1); 1979-10-15 Salahaddin 0-1 Amanat Baghdad (Wikipédia 0-4); 1980-01-24 Amanat Baghdad 4-0 Salahaddin (Wikipédia 1-0); 1979-10-24 Amanat Baghdad 1-1 Al-Jaish (Wikipédia 1-4); 1980-02-03 Al-Jaish 4-1 Amanat Baghdad (Wikipédia 1-1); 1979-10-25 Al-Bahri 0-0 Al-Tijara (Wikipédia 0-1); 1980-02-04 Al-Tijara 1-0 Al-Bahri (Wikipédia 0-0); 1979-11-12 Al-Sinaa 0-4 Al-Shorta (Wikipédia 0-0); 1980-02-10 Al-Shorta 0-0 Al-Sinaa (Wikipédia 4-0); 1979-11-12 Salahaddin 1-1 Al-Jaish (Wikipédia 1-2); 1980-02-10 Al-Jaish 2-1 Salahaddin (Wikipédia 1-1); 1979-11-14 Amanat Baghdad 1-2 Al-Shabab de Baghdad (Wikipédia 0-1); 1980-02-11 Al-Shabab de Baghdad 1-0 Amanat Baghdad (Wikipédia 2-1); 1979-11-17 Al-Jaish 0-5 Al-Shorta (Wikipédia 2-3); 1980-04-18 Al-Shorta 3-2 Al-Jaish (Wikipédia 5-0); 1979-11-21 Amanat Baghdad 0-0 Al-Zawraa (Wikipédia 1-2); 1980-04-19 Al-Zawraa 2-1 Amanat Baghdad (Wikipédia 0-0); 1979-11-26 Al-Jaish 0-0 Al-Shabab de Baghdad (Wikipédia 1-1); 1980-04-22 Al-Shabab de Baghdad 1-1 Al-Jaish (Wikipédia 0-0); 1979-11-26 Al-Minaa 1-2 Al-Sinaa (Wikipédia 4-1); 1980-04-23 Al-Sinaa 1-4 Al-Minaa (Wikipédia 2-1); 1979-11-26 Salahaddin 0-0 Al-Zawraa (Wikipédia 0-3); 1980-04-24 Al-Zawraa 3-0 Salahaddin (Wikipédia 0-0); 1979-12-05 Al-Bahri 1-4 Al-Minaa (Wikipédia 0-1); 1980-04-27 Al-Minaa 1-0 Al-Bahri (Wikipédia 4-1); 1979-12-06 Al-Jaish 0-1 Al-Zawraa (Wikipédia 1-2); 1980-04-27 Al-Zawraa 2-1 Al-Jaish (Wikipédia 1-0); 1979-12-11 Al-Quwa Al-Jawiya 0-0 Amanat Baghdad (Wikipédia 2-0); 1980-04-28 Amanat Baghdad 0-2 Al-Quwa Al-Jawiya (Wikipédia 0-0); 1979-12-14 Al-Shabab de Baghdad 1-3 Al-Zawraa (Wikipédia 1-1); 1980-05-02 Al-Zawraa 1-1 Al-Shabab de Baghdad (Wikipédia 3-1); 1980-05-03 Al-Bahri 0-0 Al-Talaba (Wikipédia 1-1); 1979-12-18 Salahaddin 0-1 Al-Quwa Al-Jawiya (Wikipédia 1-2); 1980-05-04 Al-Quwa Al-Jawiya 2-1 Salahaddin (Wikipédia 1-0); tabela, Al-Sinaa: RSSSF {'jogos': 22, 'vitorias': 6, 'empates': 10, 'derrotas': 6, 'gols_pro': 16, 'gols_contra': 27}, jogos {'jogos': 22, 'vitorias': 7, 'empates': 8, 'derrotas': 7, 'gols_pro': 16, 'gols_contra': 27}; tabela RSSSF x Wikipédia, Al-Talaba: 22 11-5-6 27-13 x 22 11-5-6 28-14; tabela RSSSF x Wikipédia, Al-Sinaa: 22 6-10-6 16-27 x 22 7-8-7 16-27; tabela RSSSF x Wikipédia, Al-Bahri: 22 0-4-18 13-45 x 22 0-4-18 14-46.
- Artilheiro: Ali Hussein Mahmoud (Al-Shorta), 18.

### 1980/81

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 66 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 47 placares iguais, 0 diferentes.
- Artilheiro: Hussein Saeed (Al-Talaba), 11.

### 1981/82

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 52 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 113 placares iguais, 2 diferentes.
- Diferenças: None Al-Shabab de Baghdad 2-2 Al-Jaish (Wikipédia 1-0); None Al-Jaish 0-1 Al-Shabab de Baghdad (Wikipédia 1-0); tabela RSSSF x Wikipédia, Al-Jaish: 22 7-7-8 16-19 x 22 8-6-8 15-17; tabela RSSSF x Wikipédia, Al-Shabab de Baghdad: 22 3-10-9 18-26 x 22 3-9-10 16-25.
- Artilheiro: Thamer Yousif (Al-Zawraa), 14.

### 1982/83

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 119 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 112 placares iguais, 6 diferentes.
- Diferenças: 1983-02-23 Al-Mosul 0-0 Al-Shorta (Wikipédia 1-2); 1983-02-23 Al-Minaa 1-1 Al-Sinaa (Wikipédia 1-2); 1983-04-16 Amanat Baghdad 1-1 Al-Shorta (Wikipédia 2-0); None Al-Sinaa 2-1 Al-Minaa (Wikipédia 1-1); None Al-Shorta 2-1 Al-Mosul (Wikipédia 0-0); None Al-Shorta 0-2 Amanat Baghdad (Wikipédia 1-1).
- Artilheiro: Hussein Saeed (Al-Talaba), 17.

### 1983/84

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- 156 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 142 placares iguais, 0 diferentes.

### 1984/85

- Formato: pontos corridos, 14 clubes (abandonada).
- Jogos: RSSSF.
- 120 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- sem campeão: campeonato abandonado (RSSSF: "abandoned"; "no official champions were declared"); a classificação é a tabela no momento do abandono.
- Wikipédia: 111 placares iguais, 0 diferentes.

### 1985/86

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 46 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 83 placares iguais, 0 diferentes.
- Artilheiro: Hussein Saeed (Al-Talaba), 9; Ahmed Radhi (Al-Rasheed), 9; Rahim Hameed (Al-Jaish), 9.

### 1986/87

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 263 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Artilheiro: Rahim Hameed (Al-Jaish), 14.

### 1987/88

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 226 placares iguais, 0 diferentes.

### 1988/89

- Formato: fase regional (4 grupos), fase final (2 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- quatro grupos regionais (a RSSSF só tem os resultados do grupo de Bagdá; dos outros, os classificados e os participantes) e uma fase nacional em Bagdá (dois grupos de turno único, semifinais, 3º lugar e final); no grupo de Bagdá, empate ia para a prorrogação e os pênaltis, e a vitória por 2 gols ou mais valia 3 pontos, a por 1 gol ou na prorrogação 2 e a nos pênaltis 1 (a tabela da RSSSF separa as vitórias e os empates: aqui eles vêm somados e os pênaltis ficam no jogo).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Artilheiro: Karim Saddam (Al-Zawraa), 22.

### 1989/90

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- jogos da lista da RSSSF, com os dois jogos de cada par numa linha (as duas datas e os dois placares; o local na observação quando a RSSSF o dá); dois jogos sem a data ("date ?").
- Samarra 0-1 Al-Shorta (25/01/1990) pela RSSSF, que fecha a tabela dela (a matriz da Wikipédia dá 1-2).
- Wikipédia: 169 placares iguais, 1 diferentes.
- Diferenças: 1990-01-25 Samarra 0-1 Al-Shorta (Wikipédia 1-2); tabela RSSSF x Wikipédia, Al-Shorta: 26 15-6-5 31-13 x 26 15-6-5 32-14; tabela RSSSF x Wikipédia, Samarra: 26 4-6-16 16-38 x 26 4-6-16 17-39.
- Artilheiro: Karim Saddam (Al-Zawraa), 13; Majeed Abdul-Ridha (Al-Shabab de Baghdad), 13.

### 1990/91

- Formato: pontos corridos, 17 clubes.
- Jogos: RSSSF.
- no meio da temporada, os três clubes do Ministério da Defesa (Al-Tayaran, Al-Jaish e Al-Bahri) foram dissolvidos depois da Guerra do Golfo (o Al-Tayaran voltou como Al-Quwa Al-Jawiya) e o Erbil desistiu pelas revoltas de 1991 (os 4 jogos que faltavam do primeiro turno dados 0-3); a seleção sub-19 entrou no segundo turno; os excluídos ficam no fim da classificação (RSSSF: sem posição).
- 210 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 192 placares iguais, 0 diferentes.
- Artilheiro: Karim Saddam (Al-Zawraa), 20.

### 1991/92

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 1 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha).
- 370 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação).
- Wikipédia: 307 placares iguais, 29 diferentes.
- Diferenças: 1991-10-03 Al-Minaa 2-2 Al-Quwa Al-Jawiya (Wikipédia 0-1); 1992-02-20 Al-Quwa Al-Jawiya 1-1 Al-Minaa (Wikipédia 0-0); 1991-10-10 Al-Karkh 2-3 Al-Quwa Al-Jawiya (Wikipédia 1-0); 1992-02-27 Al-Quwa Al-Jawiya 0-1 Al-Karkh (Wikipédia 1-3); 1991-10-17 Al-Sulaikh 1-0 Al-Quwa Al-Jawiya (Wikipédia 0-0); 1992-03-05 Al-Quwa Al-Jawiya 0-1 Al-Sulaikh (Wikipédia 2-1); 1991-10-24 Al-Quwa Al-Jawiya 3-0 Samarra (Wikipédia 2-2); 1992-03-19 Al-Quwa Al-Jawiya 3-2 Al-Salam (Wikipédia 0-0); 1992-03-26 Al-Quwa Al-Jawiya 1-0 Al-Shorta (Wikipédia 0-0); 1992-04-02 Al-Shabab de Baghdad 0-2 Al-Kut (Wikipédia 2-0); 1991-11-14 Amanat Baghdad 1-2 Al-Quwa Al-Jawiya (Wikipédia 0-0); 1992-04-02 Al-Quwa Al-Jawiya 1-0 Amanat Baghdad (Wikipédia 0-0); 1991-11-21 Al-Quwa Al-Jawiya 1-0 Salahaddin (Wikipédia 2-1); 1992-04-09 Salahaddin 1-0 Al-Quwa Al-Jawiya (Wikipédia 0-0); 1991-11-28 Al-Quwa Al-Jawiya 3-1 Erbil (Wikipédia 5-1); 1992-04-16 Erbil 0-3 Al-Quwa Al-Jawiya (Wikipédia 2-1); 1991-12-05 Al-Quwa Al-Jawiya 2-0 Al-Talaba (Wikipédia 1-1); 1992-04-23 Al-Talaba 0-2 Al-Quwa Al-Jawiya (Wikipédia 1-0); 1991-12-12 Al-Quwa Al-Jawiya 2-0 Al-Sinaa (Wikipédia 1-2); 1992-04-30 Al-Sinaa 0-3 Al-Quwa Al-Jawiya (Wikipédia 1-2); 1992-05-14 Al-Talaba 1-0 Al-Karkh (Wikipédia 0-1); 1991-12-26 Al-Quwa Al-Jawiya 1-0 Al-Tijara (Wikipédia 0-0); 1992-05-14 Al-Tijara 1-1 Al-Quwa Al-Jawiya (Wikipédia 0-1); 1992-01-09 Al-Quwa Al-Jawiya 3-1 Al-Kut (Wikipédia 0-0); 1992-02-06 Al-Quwa Al-Jawiya 2-1 Al-Naft (Wikipédia 0-4); 1992-01-23 Al-Quwa Al-Jawiya 0-0 Al-Shabab de Baghdad (Wikipédia 1-1); 1992-06-11 Al-Shabab de Baghdad 0-1 Al-Quwa Al-Jawiya (Wikipédia 1-0); 1992-06-18 Al-Mosul 0-1 Al-Quwa Al-Jawiya (Wikipédia 1-1); 1992-06-25 Al-Zawraa 0-1 Al-Quwa Al-Jawiya (Wikipédia 3-1); tabela, Al-Quwa Al-Jawiya: RSSSF {'jogos': 38, 'vitorias': 27, 'empates': 9, 'derrotas': 2, 'gols_pro': 56, 'gols_contra': 17}, jogos {'jogos': 38, 'vitorias': 25, 'empates': 9, 'derrotas': 4, 'gols_pro': 54, 'gols_contra': 19}; tabela, Al-Karkh: RSSSF {'jogos': 38, 'vitorias': 26, 'empates': 8, 'derrotas': 4, 'gols_pro': 70, 'gols_contra': 29}, jogos {'jogos': 38, 'vitorias': 25, 'empates': 8, 'derrotas': 5, 'gols_pro': 69, 'gols_contra': 30}; tabela, Al-Talaba: RSSSF {'jogos': 38, 'vitorias': 24, 'empates': 7, 'derrotas': 7, 'gols_pro': 66, 'gols_contra': 29}, jogos {'jogos': 38, 'vitorias': 25, 'empates': 7, 'derrotas': 6, 'gols_pro': 67, 'gols_contra': 28}; tabela, Al-Shabab de Baghdad: RSSSF {'jogos': 38, 'vitorias': 6, 'empates': 21, 'derrotas': 11, 'gols_pro': 28, 'gols_contra': 39}, jogos {'jogos': 38, 'vitorias': 5, 'empates': 21, 'derrotas': 12, 'gols_pro': 26, 'gols_contra': 41}; tabela, Al-Kut: RSSSF {'jogos': 38, 'vitorias': 6, 'empates': 15, 'derrotas': 17, 'gols_pro': 22, 'gols_contra': 48}, jogos {'jogos': 38, 'vitorias': 7, 'empates': 15, 'derrotas': 16, 'gols_pro': 24, 'gols_contra': 46}; tabela, Al-Sulaikh: RSSSF {'jogos': 38, 'vitorias': 3, 'empates': 13, 'derrotas': 22, 'gols_pro': 12, 'gols_contra': 51}, jogos {'jogos': 38, 'vitorias': 5, 'empates': 13, 'derrotas': 20, 'gols_pro': 14, 'gols_contra': 49}; tabela RSSSF x Wikipédia, Al-Quwa Al-Jawiya: 38 27-9-2 56-17 x 38 11-18-9 32-31.
- Artilheiro: Ahmed Radhi (Al-Zawraa), 34.

### 1992/93

- Formato: pontos corridos, 24 clubes.
- Jogos: RSSSF.
- três turnos (69 rodadas); depois da rodada 46, Al-Tijara, Al-Amana, Al-Shabab, Al-Salam e Al-Dawr Al-Ahli deram a vaga a Al-Umal, Nasiriya, Diyala, Karbala e Sulaymaniya, que ficaram com a campanha deles (RSSSF: "includes record"); os cinco que saíram não têm linha na classificação.
- 828 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Diferenças: tabela, Al-Umal: RSSSF {'jogos': 69, 'vitorias': 16, 'empates': 27, 'derrotas': 26, 'gols_pro': 55, 'gols_contra': 83}, jogos {'jogos': 23, 'vitorias': 6, 'empates': 9, 'derrotas': 8, 'gols_pro': 16, 'gols_contra': 28}; tabela, Al-Nasiriya: RSSSF {'jogos': 69, 'vitorias': 17, 'empates': 25, 'derrotas': 27, 'gols_pro': 61, 'gols_contra': 94}, jogos {'jogos': 23, 'vitorias': 8, 'empates': 5, 'derrotas': 10, 'gols_pro': 24, 'gols_contra': 35}; tabela, Diyala: RSSSF {'jogos': 69, 'vitorias': 14, 'empates': 25, 'derrotas': 30, 'gols_pro': 63, 'gols_contra': 96}, jogos {'jogos': 23, 'vitorias': 10, 'empates': 9, 'derrotas': 4, 'gols_pro': 29, 'gols_contra': 21}; tabela, Karbalaa: RSSSF {'jogos': 69, 'vitorias': 11, 'empates': 24, 'derrotas': 34, 'gols_pro': 36, 'gols_contra': 88}, jogos {'jogos': 23, 'vitorias': 5, 'empates': 6, 'derrotas': 12, 'gols_pro': 16, 'gols_contra': 29}; tabela, Sulaymaniya: RSSSF {'jogos': 69, 'vitorias': 7, 'empates': 11, 'derrotas': 51, 'gols_pro': 45, 'gols_contra': 161}, jogos {'jogos': 23, 'vitorias': 1, 'empates': 2, 'derrotas': 20, 'gols_pro': 8, 'gols_contra': 64}.

### 1993/94

- Formato: pontos corridos, 26 clubes.
- Jogos: RSSSF.
- a seleção sub-19 do Iraque jogou no lugar do Babil numa parte da temporada (RSSSF: os jogos com "*").
- a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só ("Babil/Iraq U-19"); os jogos separam os dois.
- 650 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 609 placares iguais, 0 diferentes.
- Diferenças: tabela, Babil: RSSSF {'jogos': 50, 'vitorias': 9, 'empates': 10, 'derrotas': 31, 'gols_pro': 44, 'gols_contra': 85}, jogos {'jogos': 25, 'vitorias': 1, 'empates': 2, 'derrotas': 22, 'gols_pro': 11, 'gols_contra': 56}.
- Artilheiro: Younis Abid Ali (Al-Shorta), 36.

### 1994/95

- Formato: pontos corridos, 24 clubes.
- Jogos: RSSSF.
- bônus de pontos por vitória por 3 gols ou mais de diferença (RSSSF: entre colchetes; fica como ajuste de pontos); a liga reduzida a 12 clubes: os 12 de baixo rebaixados, sem promovidos.
- 552 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Al-Zawraa: +16 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Quwa Al-Jawiya: +12 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Najaf: +14 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Talaba: +8 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Naft: +11 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Shorta: +8 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Karkh: +6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Jaish: +8 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Sinaa: +9 ponto(s) na tabela (RSSSF; punição ou bônus).
- Samarra: +5 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Minaa: +3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Ramadi: +6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Diyala: +3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Kut: +4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Karbalaa: +5 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Mosul: +2 ponto(s) na tabela (RSSSF; punição ou bônus).
- Babil: +5 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Nasiriya: +3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Salahaddin: +1 ponto(s) na tabela (RSSSF; punição ou bônus).
- Al-Umal: +4 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wikipédia: 535 placares iguais, 0 diferentes.
- Artilheiro: Muayad Judi (Al-Karkh), 30.

### 1995/96

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 117 placares iguais, 1 diferentes.
- Diferenças: None Samarra 2-0 Al-Sinaa (Wikipédia 2-1); tabela RSSSF x Wikipédia, Samarra: 22 6-5-11 21-34 x 22 6-5-11 21-35; tabela RSSSF x Wikipédia, Al-Sinaa: 22 3-5-14 19-38 x 22 3-5-14 20-38.
- Artilheiro: Hussam Fawzi (Al-Zawraa), 11; Ali Hassan (Al-Karkh), 11.

### 1996/97

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 191 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- 2 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha).
- Wikipédia: 225 placares iguais, 0 diferentes.
- Artilheiro: Ali Hashim (Al-Najaf), 19.

### 1997/98

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 226 placares iguais, 0 diferentes.
- Artilheiro: Mahmoud Majeed (Al-Shorta), 22.

### 1998/99

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 226 placares iguais, 0 diferentes.
- Artilheiro: Ahmed Khudhair (Al-Quwa Al-Jawiya), 19; Hashim Ridha (Al-Shorta), 19.

### 1999/00

- Formato: pontos corridos, 26 clubes.
- Jogos: RSSSF.
- 447 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- 13 placar(es) da matriz de resultados da Wikipédia no lugar dos da RSSSF (com eles a tabela da RSSSF fecha).
- Wikipédia: 635 placares iguais, 0 diferentes.
- Artilheiro: Haidar Ayed (Al-Nasiriya), 28.

### 2000/01

- Formato: pontos corridos, 16 clubes.
- Jogos: RSSSF.
- a liga é a fase final ("Final Stage", 16 clubes); a fase de classificação antes dela ("Qualifying Stage", aberta a todos os clubes do país, de setembro a dezembro de 2000) fica fora, como a repescagem.
- 15 jogo(s) só na tabela de confrontos da RSSSF (sem a data).
- Wikipédia: 226 placares iguais, 0 diferentes.
- Artilheiro: Hussein Abdullah (Duhok), 21.

### 2001/02

- Formato: pontos corridos, 20 clubes (jogos incompletos).
- Jogos: RSSSF.
- 42 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- 3 gol(s) com a grafia do jogador unificada no clube (D-313: Hawar Mulla Mohamad -> Hawar Mulla-Mohamad; Hawar Mulla-Mohammed -> Hawar Mulla Mohammed).
- Wikipédia: 362 placares iguais, 2 diferentes.
- Diferenças: 2001-09-22 Al-Minaa 0-1 Al-Shorta (Wikipédia 1-2); 2002-02-13 Al-Minaa 2-1 Al-Shorta (Wikipédia 1-2); tabela RSSSF x Wikipédia, Al-Shorta: 38 24-8-6 87-37 x 38 24-8-6 86-36; tabela RSSSF x Wikipédia, Duhok: 38 19-12-7 60-38 x 38 19-13-6 61-38; tabela RSSSF x Wikipédia, Al-Minaa: 38 14-10-14 42-44 x 38 13-10-15 39-45; tabela RSSSF x Wikipédia, Kirkuk: 38 7-11-20 27-61 x 38 7-11-20 27-60; tabela RSSSF x Wikipédia, Al-Ramadi: 38 8-4-26 27-73 x 38 8-4-26 26-73; tabela RSSSF x Wikipédia, Al-Diwaniya: 38 7-7-24 30-80 x 38 6-8-24 31-80; tabela RSSSF x Wikipédia, Al-Kadhimiya: 38 5-12-21 28-65 x 38 6-12-20 29-64.
- Artilheiro: Hashim Ridha (Al-Shorta), 32.

### 2002/03

- Formato: pontos corridos, 20 clubes (abandonada) (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim.
- 17 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- sem campeão: campeonato abandonado pela guerra de 2003 (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono.
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Hawar Mulla-Mohammed -> Hawar Mulla Mohammed).
- Wikipédia: 252 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Zawraa: 29 18-9-2 63-17 x 27 17-8-2 59-16; tabela RSSSF x Wikipédia, Al-Najaf: 27 19-5-3 44-13 x 26 19-5-2 44-12; tabela RSSSF x Wikipédia, Al-Quwa Al-Jawiya: 28 18-4-6 50-30 x 27 17-4-6 49-30; tabela RSSSF x Wikipédia, Samarra: 27 7-7-13 26-41 x 26 7-7-12 26-38; tabela RSSSF x Wikipédia, Basra: 28 3-6-19 15-46 x 27 3-5-19 14-45.

### 2003/04

- Formato: primeira fase (4 grupos) (abandonada).
- Jogos: RSSSF.
- só a primeira fase (4 grupos) foi jogada: o campeonato foi abandonado em maio de 2004 (RSSSF: "presumably none of the missing matches was played").
- 1 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- classificação: cada fase, da última para a primeira, pela posição no grupo e pelos pontos.
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Faris Abdul Sattar -> Faris Abdul-Sattar).

### 2004/05

- Formato: primeira fase (4 grupos), segunda fase (4 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- primeira fase, grupo 2: os jogos dão ao Karbala 24-18 e ao Al-Sinaa 23-20 de gols, e a tabela da RSSSF, 24-19 e 23-19 (um gol sofrido que muda de clube; os dois jogos entre eles não explicam): ficam os jogos.
- primeira fase, grupo 2: a RSSSF dá a mesma data (03/03/2005) às rodadas 12 e 16, e o Al-Jaish e o Babil ficam com dois jogos no dia; sem outra fonte, fica assim.
- primeira fase, grupo 3: o Al-Ramadi aparece como mandante nos dois jogos contra Al-Karkh, Al-Naft e Al-Kahrabaa (jogos em campo neutro, em Bagdá: "[at Zawraa]", "[at Sinaa]"); o mando do 2º jogo, como nos outros pares com o mesmo clube em casa duas vezes, pela matriz de resultados da Wikipédia; Al-Kut x Al-Minaa (grupo 4, o Al-Kut em casa nos dois) fica como na RSSSF (a matriz não tem o par).
- 8 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 5 gol(s) com a grafia do jogador unificada no clube (D-313: Abdul Salam Aboud -> Abdul-Salam Aboud; Ali jawad -> Ali Jawad; Hawar Mulla-Mohammed -> Hawar Mulla Mohammed).
- 14 jogo(s) sem data: o cabeçalho da rodada na RSSSF dá vários dias (D-228; "data entre ..." na observação).
- Diferenças: tabela, Primeira fase Grupo 2 (Centro 1), Karbalaa: RSSSF {'jogos': 16, 'vitorias': 8, 'empates': 4, 'derrotas': 4, 'gols_pro': 24, 'gols_contra': 19}, jogos {'jogos': 16, 'vitorias': 8, 'empates': 4, 'derrotas': 4, 'gols_pro': 24, 'gols_contra': 18}; tabela, Primeira fase Grupo 2 (Centro 1), Al-Sinaa: RSSSF {'jogos': 16, 'vitorias': 7, 'empates': 3, 'derrotas': 6, 'gols_pro': 23, 'gols_contra': 19}, jogos {'jogos': 16, 'vitorias': 7, 'empates': 3, 'derrotas': 6, 'gols_pro': 23, 'gols_contra': 20}.
- Artilheiro: Mustafa Karim (Al-Kahrabaa), 16.

### 2005/06

- Formato: primeira fase (4 grupos), segunda fase (4 grupos), semifinais, final.
- Jogos: RSSSF.
- a disputa do 3º lugar (Erbil x Al-Quwa Al-Jawiya) foi cancelada (o Al-Quwa Al-Jawiya foi desclassificado).
- classificação: campeão e vice pela final, os semifinalistas, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 2 gol(s) com a grafia do jogador unificada no clube (D-313: Alaa Abdul-Zahra -> Alaa Abdul Zahra; Safwan Abdul-Ghani -> Safwan Abdul Ghani).
- Artilheiro: Sahib Abbas (Karbalaa), 17.

### 2006/07

- Formato: primeira fase (4 grupos), fase de elite (2 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- 2 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 3 gol(s) com a grafia do jogador unificada no clube (D-313: Naïf Falah -> Naif Falah; Rafid Badir al-Deen -> Rafid Badir Aldeen).

### 2007/08

- Formato: primeira fase (3 grupos), fase de elite (3 grupos), repescagem das semifinais, desempate da repescagem, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- o melhor 2º da fase de elite saiu de uma repescagem de três (Al-Quwa Al-Jawiya, Al-Najaf e Karbala), com um jogo de desempate (Al-Quwa Al-Jawiya 1-1 Al-Najaf, 8-7 nos pênaltis), jogado no mesmo dia, logo depois do jogo da 3ª rodada entre os dois (RSSSF: "extra time match round 3").
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2008/09

- Formato: primeira fase (2 grupos), disputa do 3º lugar, final.
- Jogos: RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2009/10

- Formato: primeira fase (2 grupos), fase de elite (3 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a rodada de acesso de dezembro de 2009 (seis clubes por duas vagas) fica fora, como a repescagem; na primeira fase, clubes que saíram nas rodadas 12 e 13 voltaram depois (RSSSF).
- 8 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- 1 gol(s) com a grafia do jogador unificada no clube (D-313: Mohammed Abid-Jadih -> Mohammed Abid Jadih).
- Artilheiro: Amjad Radhi (Al-Quwa Al-Jawiya), 31.

### 2010/11

- Formato: fase de grupos (2 grupos), disputa do 3º lugar, final.
- Jogos: RSSSF.
- grupo norte: a RSSSF põe o Erbil em casa nos dois jogos contra o Al-Jaish e não tem o returno Samarra x Zakho; grupo sul: o Al-Quwa Al-Jawiya em casa nos dois contra o Al-Zawraa e o Masafi nos dois contra o Naft Al-Basra; o mando e o Samarra 1-2 Zakho (sem a data) pela matriz de resultados da Wikipédia.
- grupo sul: Al-Diwaniya 3-0 Al-Hasanain (29/04/2011), como a tabela da RSSSF e a matriz da Wikipédia; a lista da RSSSF dá 3-2, com cinco autores (na observação do jogo).
- 3 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- Samarra 1-2 Zakho: o returno que falta na RSSSF, da matriz de resultados da Wikipédia (sem a data); com ele os 182 jogos do grupo fecham a tabela da RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).
- Artilheiro: Loay Salah (Erbil), 17.

### 2011/12

- Formato: pontos corridos, 20 clubes (jogos incompletos).
- Jogos: Wikipédia.
- jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data.
- Diferenças: tabela RSSSF x Wikipédia, Duhok: 38 21-13-4 56-21 x 38 21-13-4 57-21; tabela RSSSF x Wikipédia, Al-Sinaa: 38 10-17-11 29-32 x 38 10-17-11 29-33.

### 2012/13

- Formato: pontos corridos, 18 clubes.
- Jogos: RSSSF.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 282 placares iguais, 1 diferentes.
- Diferenças: 2013-09-04 Zakho 5-2 Al-Kahrabaa (Wikipédia 6-2); tabela RSSSF x Wikipédia, Zakho: 34 14-10-10 47-41 x 34 14-10-10 48-41; tabela RSSSF x Wikipédia, Al-Kahrabaa: 33 9-7-17 30-48 x 33 9-7-17 30-49.

### 2013/14

- Formato: pontos corridos, 16 clubes (abandonada).
- Jogos: RSSSF.
- sem campeão: campeonato abandonado (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono.
- Wikipédia: 164 placares iguais, 0 diferentes.

### 2014/15

- Formato: primeira fase (2 grupos), segunda fase (2 grupos), disputa do 3º lugar, final.
- Jogos: RSSSF.
- 1 jogo(s) com o mando pela matriz de resultados da Wikipédia (a RSSSF põe o mesmo clube em casa nos dois jogos do par).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2015/16

- Formato: primeira fase (2 grupos), fase final.
- Jogos: RSSSF.
- o Duhok desistiu no meio da primeira fase (os dois últimos jogos dele anulados; RSSSF: sem posição).
- classificação: cada fase, da última para a primeira, entre os eliminados na mesma fase, pela campanha toda (as fases de grupos e os mata-matas que todos jogaram; por jogo quando vêm de grupos de tamanhos diferentes), o saldo e os gols pró (a posição no grupo só desempata; quem saiu no meio da fase fica abaixo dos que a jogaram toda; a tabela da última fase, num grupo só, vale como está); os números somam as tabelas das fases de grupos (sem o mata-mata).

### 2016/17

- Formato: pontos corridos, 19 clubes.
- Jogos: RSSSF.
- 6 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Wikipédia: 325 placares iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- Zakho: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Wikipédia: 357 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Al-Najaf: 38 13-16-9 50-40 x 38 13-16-9 51-40; tabela RSSSF x Wikipédia, Naft Maysan: 38 13-10-15 45-36 x 38 13-10-15 45-37.

### 2018/19

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 364 placares iguais, 2 diferentes.
- Wikipédia: 364 placares iguais, 0 diferentes.
- transfermarkt: 380 placares iguais, 0 diferentes.
- Diferenças: 2019-02-01 Al-Talaba 4-1 Naft Al-Basra (ogol 4-0); 2019-06-15 Al-Zawraa 2-1 Naft Al-Basra (ogol 1-1).

### 2019/20

- Formato: pontos corridos, 20 clubes (abandonada).
- Jogos: RSSSF.
- sem campeão: campeonato abandonado depois de cinco semanas (RSSSF: "league abandoned after five weeks"); a classificação é a tabela no momento do abandono.
- Wikipédia: 30 placares iguais, 0 diferentes.
- transfermarkt: 0 placares iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 15 clubes (abandonada).
- Jogos: RSSSF.
- sem campeão: campeonato curto de 2020, suspenso pela covid e abandonado em 3 de junho (RSSSF: "season suspended due to Covid-19 pandemic and abandoned on Jun 3"); a classificação é a tabela no momento do abandono.

### 2020/21

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 357 placares iguais, 0 diferentes.
- Wikipédia: 362 placares iguais, 1 diferentes.
- transfermarkt: 379 placares iguais, 0 diferentes.
- Diferenças: 2020-12-12 Al-Naft 3-1 Al-Samawa (Wikipédia 3-3).

### 2021/22

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 373 placares iguais, 1 diferentes.
- Wikipédia: 358 placares iguais, 1 diferentes.
- transfermarkt: 373 placares iguais, 2 diferentes.
- Diferenças: 2022-01-01 Al-Qasim 3-2 Naft Al-Basra (ogol 3-1); 2022-01-10 Erbil 4-2 Newroz (Wikipédia 4-0); 2021-11-21 Zakho 1-0 Erbil (transfermarkt 3-1); 2022-04-30 Erbil 1-3 Zakho (transfermarkt 0-1).

### 2022/23

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 377 placares iguais, 1 diferentes.
- Wikipédia: 364 placares iguais, 2 diferentes.
- transfermarkt: 374 placares iguais, 0 diferentes.
- Diferenças: 2023-06-24 Naft Maysan 2-2 Al-Kahrabaa (ogol 1-1); 2023-06-24 Al-Qasim 0-0 Duhok (Wikipédia 0-3); 2023-07-21 Zakho 2-2 Naft Al-Basra (Wikipédia 3-0); tabela RSSSF x Wikipédia, Duhok: 38 11-17-10 34-39 x 38 12-16-10 37-39; tabela RSSSF x Wikipédia, Naft Al-Basra: 38 9-16-13 34-40 x 38 9-15-14 32-41; tabela RSSSF x Wikipédia, Zakho: 38 9-15-14 39-42 x 38 10-14-14 40-40; tabela RSSSF x Wikipédia, Al-Qasim: 38 9-13-16 31-40 x 38 9-12-17 31-43.

### 2023/24

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols do transfermarkt em 9 jogo(s) (só onde os gols somam o placar, lado a lado).
- Al-Qasim: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- ogol: 373 placares iguais, 4 diferentes.
- Wikipédia: 360 placares iguais, 1 diferentes.
- transfermarkt: 377 placares iguais, 0 diferentes.
- Diferenças: 2023-12-30 Naft Al-Basra 0-1 Al-Shorta (ogol 1-2); 2024-04-01 Naft Al-Basra 0-1 Al-Minaa (ogol 0-0); 2024-04-01 Al-Shorta 2-0 Al-Hudood (ogol 0-0); 2024-05-08 Naft Al-Basra 1-0 Naft Al-Wasat (ogol 0-2); 2024-07-04 Al-Naft 1-3 Al-Zawraa (Wikipédia 0-2).

### 2024/25

- Formato: pontos corridos, 20 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Al-Qasim x Al-Minaa (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Minaa em casa nos dois jogos).
- Al-Najaf x Naft Al-Basra (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Naft Al-Basra em casa nos dois jogos).
- Karbalaa x Al-Zawraa (2024-12-10): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Zawraa em casa nos dois jogos).
- Naft Maysan x Newroz (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Newroz em casa nos dois jogos).
- Al-Karkh x Al-Shorta (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Shorta em casa nos dois jogos).
- Erbil x Al-Kahrabaa (2024-12-11): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Kahrabaa em casa nos dois jogos).
- Naft Maysan x Al-Talaba (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Talaba em casa nos dois jogos).
- Al-Karkh x Diyala (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Diyala em casa nos dois jogos).
- Al-Minaa x Al-Karma (2025-02-08): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Karma em casa nos dois jogos).
- Naft Al-Basra x Al-Hudood (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Hudood em casa nos dois jogos).
- Duhok x Al-Naft (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Naft em casa nos dois jogos).
- Al-Kahrabaa x Al-Najaf (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Najaf em casa nos dois jogos).
- Zakho x Al-Qasim (2025-02-09): mando do ogol e da matriz da Wikipédia (a lista da RSSSF põe o Al-Qasim em casa nos dois jogos).
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- Al-Zawraa x Al-Minaa: data do ogol (2025-06-25; a RSSSF dá 2025-06-21).
- autores dos gols do transfermarkt em 331 jogo(s) (só onde os gols somam o placar, lado a lado).
- ogol: 374 placares iguais, 1 diferentes.
- Wikipédia: 358 placares iguais, 4 diferentes.
- transfermarkt: 373 placares iguais, 3 diferentes.
- Diferenças: 2025-05-01 Naft Al-Basra 0-1 Duhok (ogol 0-3); 2025-01-07 Karbalaa 1-2 Duhok (Wikipédia 0-3); 2025-04-16 Diyala 2-1 Al-Quwa Al-Jawiya (Wikipédia 1-0); 2025-06-14 Diyala 2-0 Al-Karkh (Wikipédia 2-1); 2025-06-19 Al-Qasim 0-1 Diyala (Wikipédia 1-0); 2025-01-07 Karbalaa 1-2 Duhok (transfermarkt 0-3); 2025-02-08 Al-Shorta 0-0 Al-Zawraa (transfermarkt 0-1); 2025-05-01 Naft Al-Basra 0-1 Duhok (transfermarkt 0-3).
- Artilheiro: Mohanad Ali (Al-Shorta), 27.

### 2025/26

- Formato: pontos corridos, 20 clubes.
- Jogos: ogol.
- Newroz x Naft Maysan (2025-09-20): corrigido: mando do transfermarkt (Naft Missan 2-1 Newroz, rodada 2) e da matriz de resultados da Wikipédia (o Naft Maysan em casa, 2-1; o Newroz recebe o Naft Maysan em 31/03/2026, 2-0); o ogol dá Newroz 1-2 Naft Maysan.
- Al-Shorta x Al-Naft (2026-03-21): divergência: fica 1-1, o placar do ogol e do transfermarkt (com os dois gols); a matriz de resultados da Wikipédia dá 1-0, o placar do outro jogo do Al-Shorta em casa contra o Al-Naft (01/05/2026; o transfermarkt também põe o Al-Shorta em casa nos dois); com 1-1 a tabela da RSSSF fecha.
- Al-Naft 3-0 Al-Talaba (2025-09-25): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (só um pênalti perdido nos lances) e pela matriz da Wikipédia.
- Al-Mosul 0-3 Diyala (2025-10-05): o ogol marca "DA" (decisão administrativa) e não dá o placar; 0-3 dado pelo transfermarkt (os gols dele chegam a 2-2) e pela matriz da Wikipédia.
- Amanat Baghdad 3-0 Erbil (2026-01-31): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia.
- Al-Najaf 3-0 Al-Qasim (2026-02-05): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia.
- Amanat Baghdad 3-0 Zakho (2026-04-03): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (os gols dele chegam a 1-2) e pela matriz da Wikipédia.
- Al-Kahrabaa 1-3 Naft Maysan (2026-04-17): o ogol marca "DA" (decisão administrativa) e não dá o placar; 1-3 do transfermarkt (com os quatro gols, até o placar final) e da matriz da Wikipédia.
- Al-Kahrabaa 3-0 Al-Najaf (2026-05-02): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia.
- Al-Mosul 3-0 Al-Qasim (2026-06-01): o ogol marca "DA" (decisão administrativa) e não dá o placar; 3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia.
- Al-Kahrabaa 0-3 Al-Karma (2026-06-02): o ogol marca "DA" (decisão administrativa) e não dá o placar; 0-3 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia.
- Diyala x Al-Minaa: placar da Wikipédia (o ogol dá 0-0).
- Al-Kahrabaa x Al-Qasim: placar da Wikipédia (o ogol dá 2-0).
- Al-Shorta x Diyala: placar da Wikipédia (o ogol dá 2-1).
- Al-Naft x Al-Qasim: placar da Wikipédia (o ogol dá 0-2).
- autores dos gols do transfermarkt em 333 jogo(s) (só onde os gols somam o placar, lado a lado).
- Wikipédia: 352 placares iguais, 5 diferentes.
- transfermarkt: 363 placares iguais, 0 diferentes.
- Diferenças: 2026-01-28 Al-Kahrabaa 0-2 Al-Quwa Al-Jawiya (Wikipédia 2-3); 2026-02-22 Al-Kahrabaa 5-0 Amanat Baghdad (Wikipédia 1-0); 2026-03-21 Al-Shorta 1-1 Al-Naft (Wikipédia 1-0); 2026-04-09 Al-Quwa Al-Jawiya 5-0 Al-Qasim (Wikipédia 2-0); 2026-05-15 Amanat Baghdad 0-1 Al-Kahrabaa (Wikipédia 0-5).
- Artilheiro: Sherzod Temirov (Erbil), 28.
