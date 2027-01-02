# Campeonato Indiano (`ind-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/ind-1/pacote/`, do código `coleta/ind-1/` e do relatório `docs/coleta/ind-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 38, de 1996/97 a 2025/26; 0 sem jogos.
- **Jogos:** 4295 (4294 com placar); **gols:** 11105; **gols com autor:** 3083 (28%); **cartões:** 0.
- **Clubes:** 56; **artilheiros:** 11 edições com artilheiro (11 linhas, com empates).
- **Classificação final:** 38 edições; **tabelas publicadas guardadas para conferência:** 467 linhas.
- **No banco:** sim; **último commit do pacote:** 09fd3c0e.
- **Observação da competição:** a liga nacional desde 1996/97: a National Football League (1996/97 a 2006/07), a I-League (2007/08 a 2021/22) e a Indian Super League (desde 2014; não oficial de 2014 a 2016); de 2017/18 a 2021/22 as duas ligas dividiram o 1º nível e cada uma é uma edição da temporada ("2017/18 I-League" e "2017/18 ISL"); desde 2022/23 a ISL é a única 1ª divisão

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
As 38 edições da 1ª divisão da Índia no pacote ind-1 (escopo aprovado pelo Guilherme em 23/12/2026, opção A):
- NFL (National Football League), de 1996/97 a 2006/07 (11);
- I-League, de 2007/08 a 2021/22 (15; é a 2ª divisão desde 2022/23, fora do escopo);
- ISL (Indian Super League), de 2014 a 2025/26 (12). A de 2014, 2015 e 2016 (liga de exibição de ano civil, sem acesso
  e descenso nem reconhecimento da AFC) entra como edição não oficial (`oficial` = "não", como o jpn-1 2026).
Nos anos em que as duas ligas valeram como 1ª divisão (2017/18 a 2021/22), cada liga é uma edição própria da mesma
temporada, com o nome da liga no rótulo ("2017/18 I-League" e "2017/18 ISL"), como o bra-sp-1 fez com a LPF e a APEA de
1913 a 1916. Nos outros anos o rótulo é só a temporada ("1996/97", "2014/15") ou o ano (a ISL de "2014", "2015" e
"2016").

Cada edição: a página da RSSSF (arq), o artigo da temporada na Wikipédia (wiki), a edição do ogol (ogol, o id) e as
fases. Cada fase: nome, tipo ("liga", "grupos", "mata_mata"), formato da série, a âncora da página da RSSSF e, quando a
âncora tem mais de uma fase, o cabeçalho de começo (ini) e o de fim (fim). Nas fases de grupos, o grupo sai do
cabeçalho ("Group A") ou da tabela do grupo; "grupo" fixa o nome (a segunda fase de 2020/21 e 2021/22, com os pontos
acumulados da primeira: "acumulada").

Uso como biblioteca: EDICOES (lista de dicts), por_temporada(tp).
```

**Edições:** 38. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): - a NFL (National Football League), de 1996/97 a 2006/07 (11); - a I-League, de 2007/08 a 2021/22 (15; é a 2ª divisão desde 2022/23); - a ISL (Indian Super League), de 2014 a 2025/26 (12). A de 2014, 2015 e 2016 é edição não oficial (`oficial` = "não", sem contar título, como o jpn-1 2026): liga de exibição de ano civil, por franquias, sem acesso e descenso e sem o reconhecimento da AFC.

**Fontes:** - RSSSF (`data/coleta/ind-1/rsssf/`, pasta `tablesi/`): uma página por temporada, com a NFL/I-League (âncora `nfl1`; em 2020/21 e 2021/22 `nflreg`, `nflch`/`champ` e `nflrel`/`releg`) e a ISL (`circreg` e `circpo`). Têm a tabela e os jogos com a data. Os autores vêm de 1997/98 a 2008/09, com o local de 2006/07 em diante. 2010/11, 2011/12 e a ISL de 2025/26 só têm a tabela. - ogol: as competições "i-league" (id 643) e "liga-indiana" (id 2732), em `data/coleta/ind-1/ogol/` e `data/cache/ogol-ind-1/`. São a base de 2010/11, 2011/12 e 2025/26 e conferem as outras edições. - Wikipédia em inglês: os artigos das temporadas, com as tabelas e, na maioria, a matriz de resultados; os artigos dos clubes (`wikipedia/clubes/`); a lista de campeões.

**Clubes:** 56, todos da Índia. A identidade segue a regra D-29 a; os motivos estão no `coleta/ind-1/clubes_ind.py`: - fusão (D-29 a 4, decisão do Guilherme): Mohun Bagan = Mohun Bagan AC = ATK Mohun Bagan = Mohun Bagan Super Giant; - clube à parte: o ATK (Atlético de Kolkata, 2014-2020), encerrado em 2020, com os 3 títulos dele; - troca de nome ou de dono (o mesmo clube): East Bengal (Quess, SC e Emami East Bengal); Punjab FC = Minerva Punjab; United SC = Chirag United = Prayag United; Viva Kerala = Chirag Kerala; JCT = JCT Mills; Mahindra United = Mahindra & Mahindra; - mudança de cidade (D-29 a 1, o mesmo clube, com o nome e a cidade de época na observação das linhas): Odisha FC = Delhi Dynamos (Nova Délhi, 2014 a 2018/19); Sporting Club Delhi = Hyderabad FC (Hyderabad, 2019/20 a 2024/25); Indian Arrows = AIFF XI = Pailan Arrows; - outro clube: FC Pune City ≠ Hyderabad FC; Pune FC ≠ FC Pune City; Mumbai FC ≠ Mumbai City; Chennai City FC ≠ Chennaiyin FC; - o Mohammedan leva a cidade ("Mohammedan de Calcutá"), porque o de Daca (Bangladesh) é outro clube.

**Regras:** - Placar oficial. O jogo dado (`awd`) fica com o placar dado. O abandonado com derrota aos dois (Salgaocar x Air India, 1996/97) fica sem placar, com `awd` e a derrota contada aos dois. - Pênaltis e prorrogação do playoff pelo colchete da RSSSF ("[aet, 2-4 pen]", na ordem mandante-visitante). - Classificação: a tabela final da RSSSF. - Nas edições de playoff, é a da fase de liga, com o campeão e o vice em cima. - NFL 1996/97 e 1998/99: a última fase em cima e os eliminados abaixo; os números somam as fases. - I-League 2020/21 e 2021/22: o grupo do título e o do rebaixamento, com os pontos acumulados, como a RSSSF. - Pontos: 3 por vitória. - Rebaixado: o marcado na tabela, conferido contra a temporada seguinte; o rebaixamento revogado pela AIFF (Aizawl 2015/16, Churchill Brothers 2017/18, NEROCA 2020/21) fica sem a marca, com a nota (D-319). - Artilheiro só com duas fontes (D-75): o que a RSSSF publica (`explicacoes.ARTILHEIRO_RSSSF`, e a lista de artilheiros da RSSSF, indiatops); nas outras edições, a soma dos gols com autor quando ao menos 95% dos gols têm autor; as duas conferidas com a caixa da temporada na Wikipédia en (`explicacoes.ARTILHEIRO_CONFERE`). - Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, espaço, apóstrofo, hífen). - Correções com prova: `coleta/ind-1/explicacoes.py`.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 38.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 4 | 398 | 93% | 0% | 100% | 0% | 0% | 0% | 72% | 0.0 |
| 2000s | 10 | 1235 | 100% | 0% | 100% | 0% | 25% | 0% | 81% | 0.0 |
| 2010s | 16 | 1728 | 100% | 0% | 80% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 8 | 934 | 100% | 10% | 66% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1996/97: 12 clubes
- 1997/98: 10 clubes
- 1998/99 a 2004/05: 12 clubes
- 2005/06 a 2007/08: 10 clubes
- 2008/09: 12 clubes
- 2009/10 a 2012/13: 14 clubes
- 2013/14: 13 clubes
- 2014: 8 clubes
- 2014/15: 11 clubes
- 2015: 8 clubes
- 2015/16: 9 clubes
- 2016: 8 clubes
- 2016/17 a 2017/18 ISL: 10 clubes
- 2018/19 I-League: 11 clubes
- 2018/19 ISL: 10 clubes
- 2019/20 I-League: 11 clubes
- 2019/20 ISL: 10 clubes
- 2020/21 I-League a 2020/21 ISL: 11 clubes
- 2021/22 I-League: 13 clubes
- 2021/22 ISL a 2022/23: 11 clubes
- 2023/24: 12 clubes
- 2024/25: 13 clubes
- 2025/26: 14 clubes

**Pontos por vitória:**

- 1996/97 a 2025/26: 3

**Nome oficial:**

- 1996/97 a 2006/07: National Football League <ano>
- 2007/08 a 2013/14: I-League <ano>
- 2014: Indian Super League <ano>
- 2014/15: I-League <ano>
- 2015: Indian Super League <ano>
- 2015/16: I-League <ano>
- 2016: Indian Super League <ano>
- 2016/17 a 2017/18 I-League: I-League <ano>
- 2017/18 ISL: Indian Super League <ano>
- 2018/19 I-League: I-League <ano>
- 2018/19 ISL: Indian Super League <ano>
- 2019/20 I-League: I-League <ano>
- 2019/20 ISL: Indian Super League <ano>
- 2020/21 I-League: I-League <ano>
- 2020/21 ISL: Indian Super League <ano>
- 2021/22 I-League: I-League <ano>
- 2021/22 ISL a 2025/26: Indian Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1996/97: duas fases: 2 grupos de 6 em turno único e a segunda fase com 8 em turno e returno
- 1997/98: pontos corridos, 10 clubes
- 1998/99: duas fases: 2 grupos de 6 em turno e returno e a Super League com 6 em turno e returno
- 1999/00 a 2004/05: pontos corridos, 12 clubes
- 2005/06 a 2007/08: pontos corridos, 10 clubes
- 2008/09: pontos corridos, 12 clubes
- 2009/10 a 2012/13: pontos corridos, 14 clubes
- 2013/14: pontos corridos, 13 clubes
- 2014: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final)
- 2014/15: pontos corridos, 11 clubes
- 2015: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final)
- 2015/16: pontos corridos, 9 clubes
- 2016: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final)
- 2016/17 a 2017/18 I-League: pontos corridos, 10 clubes
- 2017/18 ISL: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final)
- 2018/19 I-League: pontos corridos, 11 clubes
- 2018/19 ISL: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final)
- 2019/20 I-League: pontos corridos, 11 clubes (interrompida)
- 2019/20 ISL: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final)
- 2020/21 I-League: duas fases: turno único com 11 clubes e os grupos do título (6) e do rebaixamento (5) em turno único, com os pontos acumulados
- 2020/21 ISL: pontos corridos, 11 clubes, e playoff (semifinais em ida e volta e final)
- 2021/22 I-League: duas fases: turno único com 13 clubes e os grupos do título (7) e do rebaixamento (6) em turno único, com os pontos acumulados
- 2021/22 ISL: pontos corridos, 11 clubes, e playoff (semifinais em ida e volta e final)
- 2022/23: pontos corridos, 11 clubes, e playoff (eliminatória, semifinais em ida e volta e final)
- 2023/24: pontos corridos, 12 clubes, e playoff (eliminatória, semifinais em ida e volta e final)
- 2024/25: pontos corridos, 13 clubes, e playoff (eliminatória, semifinais em ida e volta e final)
- 2025/26: turno único, 14 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1996/97: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 1998/99: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 2014: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2015: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2016: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2017/18 ISL: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2018/19 ISL: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2019/20 ISL: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2020/21 I-League: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2020/21 ISL: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021/22 I-League: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2021/22 ISL: Liga (liga); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022/23: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2023/24: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024/25: Liga (liga); Eliminatória (mata_mata, jogo_unico); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 38 edições

**Observações das edições:**

- 1996/97: primeira liga nacional ("Philips National League"): dois grupos de 6 em turno único (de dezembro de 1996 a janeiro de 1997; a RSSSF dá só os dias de cada rodada) e a segunda fase com os 4 primeiros de cada grupo, em turno e returno, sem os pontos da primeira; Segunda fase: em 13 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Dempo x Salgaocar, JCT x Churchill Brothers, JCT x Indian Bank, JCT x Dempo...); o ogol também (13 deles); sem outra fonte do mando, fica a ordem da RSSSF
- 1997/98: Churchill Brothers x Mahindra United (1998-01-08): divergência: a RSSSF e o ogol dão 08/01/1998, o mesmo dia do FC Kochin x Mahindra United (4ª rodada); pela rodada (a 9ª, de 25 a 30/01) deve ser 28/01, mas fica a data das duas fontes; Liga: em 17 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (JCT x Churchill Brothers, Salgaocar x Mahindra United, Air India x Mohun Bagan, JCT x East Bengal...); o ogol também (17 deles); sem outra fonte do mando, fica a ordem da RSSSF; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 1998/99: dois grupos de 6 em turno e returno e a "Super League" com os 3 primeiros de cada, em turno e returno (o primeiro turno em Margao e o segundo em Calcutá), sem os pontos da primeira fase; Segunda fase: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Salgaocar x FC Kochin, JCT x FC Kochin); o ogol também (2 deles); sem outra fonte do mando, fica a ordem da RSSSF; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 1999/00: Liga: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (East Bengal x Tollygunge Agragami, FC Kochin x State Bank of Travancore); sem outra fonte do mando, fica a ordem da RSSSF; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2001/02: autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2002/03: Liga: em 1 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (East Bengal x Tollygunge Agragami); o ogol também (1 deles); sem outra fonte do mando, fica a ordem da RSSSF; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2003/04: autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2005/06: o Fransa-Pax abandonou o campeonato depois do primeiro turno (o dono acusou a federação de querer rebaixar o clube; o artigo do clube dá 30/01/2006): o jogo com o Air-India de 03/02/2006 foi dado 0-3 ("Fransa dns") e os 9 do returno não foram disputados (RSSSF: "n/p"); o Fransa-Pax fica na tabela com os 9 jogos; Liga: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Dempo x Mahindra United, Dempo x Air India); o ogol também (2 deles); sem outra fonte do mando, fica a ordem da RSSSF
- 2006/07: a última NFL (a RSSSF já conta como I-League, a Wikipédia ainda como NFL); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)
- 2007/08: primeira I-League (a RSSSF chama de "12th National Football League")
- 2008/09: Mahindra United x Dempo (2009-01-19): corrigido: a RSSSF dá "19-Jan-08", mas a temporada começou em 26/09/2008; o worldfootball.net (calendário do Mahindra United na I-League 2008/2009) dá 19/01/2009, Mahindra United 3-1 Dempo; Mumbai FC x Mohammedan de Calcutá (2009-01-20): corrigido: a RSSSF dá "20-Jan-08", mas a temporada começou em 26/09/2008 (e os dois clubes subiram para a I-League de 2008/09); o worldfootball.net dá 20/01/2009, Mumbai FC 3-0 Mohammedan
- 2010/11: jogos pelo ogol (a RSSSF só tem a tabela final)
- 2011/12: jogos pelo ogol (a RSSSF só tem a tabela final)
- 2012/13: o Mohun Bagan perdeu 12 pontos pelo jogo contra o East Bengal (9 de dezembro de 2012), abandonado com 1-0 para o East Bengal no intervalo, quando um jogador do Mohun Bagan foi atingido por um objeto atirado pela própria torcida e o time não voltou: o jogo foi dado ao East Bengal por 3-0 (o Mohun Bagan foi excluído e readmitido em 15/01/2013, com a perda dos pontos); Mohun Bagan: -12 ponto(s) na tabela (RSSSF; punição)
- 2014: edição não oficial: a ISL de 2014 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026; primeira ISL (Indian Super League), liga de franquias de outubro a dezembro, organizada pela IMG-Reliance e não reconhecida pela AFC como 1ª divisão; a I-League seguia como a 1ª divisão oficial; a matriz de resultados da Wikipédia dá ATK 0-1 Chennaiyin (14/11/2014); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia; campeão: o vencedor do playoff (a final)
- 2015: edição não oficial: a ISL de 2015 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026; FC Goa x ATK (2015-10-07): corrigido: mando trocado na lista da RSSSF ("Atlético de Kolkata 1-1 FC Goa"): o ogol dá FC Goa 1-1 Atlético de Kolkata e o returno foi em Calcutá (ATK 4-0 FC Goa, 22/11/2015, no Salt Lake Stadium, pela tabela de público da Wikipédia); campeão: o vencedor do playoff (a final)
- 2016: edição não oficial: a ISL de 2016 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026; a tabela da Wikipédia dá ao Kerala Blasters 12-14 em gols; a da RSSSF (13-15) fecha com os 56 jogos, que batem com a matriz de resultados da Wikipédia; campeão: o vencedor do playoff (a final)
- 2017/18 I-League: de 2017/18 a 2021/22 a ISL e a I-League dividiram o 1º nível (a AFC reconheceu as duas, e a lista de campeões da Wikipédia conta as duas como "joint top-tier")
- 2017/18 ISL: a ISL passa a ser reconhecida pela AFC como 1ª divisão, ao lado da I-League (de 2017/18 a 2021/22); primeira ISL em temporada de inverno (de novembro a março); campeão: o vencedor do playoff (a final)
- 2018/19 I-League: Real Kashmir: +1 ponto(s) fora de campo: o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos); Punjab FC: +1 ponto(s) fora de campo: o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos)
- 2018/19 ISL: campeão: o vencedor do playoff (a final)
- 2019/20 I-League: parada pela pandemia de covid-19 em março de 2020, com o Mohun Bagan já campeão matemático; a AIFF encerrou a temporada e declarou o Mohun Bagan campeão (a tabela e os jogos são os da parada); a tabela da Wikipédia não tem o NEROCA x Chennai City (2-2), que a RSSSF e a matriz de resultados da Wikipédia têm (a tabela da Wikipédia ficou com 15 e 16 jogos nos dois)
- 2019/20 ISL: o 1º da fase de liga (League Winners Shield) foi o FC Goa; campeão: o vencedor do playoff (a final)
- 2020/21 I-League: por causa da pandemia, jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois grupos (o do título, com os 6 primeiros, e o do rebaixamento, com os outros 5) em turno único, com os pontos da primeira fase; a tabela da Wikipédia dá um gol a mais contra o Real Kashmir (23-18) e um a favor do Aizawl (21-12) na segunda fase; as tabelas da RSSSF fecham com os jogos da RSSSF
- 2020/21 ISL: a matriz de resultados da Wikipédia dá Mumbai City 1-1 Hyderabad (16/01/2021); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia; campeão: o vencedor do playoff (a final)
- 2021/22 I-League: jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois grupos (o do título, com os 7 primeiros, e o do rebaixamento, com os outros 6) em turno único, com os pontos da primeira fase; a última I-League como 1ª divisão (é a 2ª desde 2022/23)
- 2021/22 ISL: o 1º da fase de liga (League Winners Shield) foi o Jamshedpur FC; campeão: o vencedor do playoff (a final)
- 2022/23: a ISL passa a ser a única 1ª divisão, com acesso da I-League; playoff de 6 (a eliminatória do 3º ao 6º, as semifinais em ida e volta e a final); o campeão é o ATK Mohun Bagan, vencedor do playoff, como a RSSSF, a ESPN e o anúncio da AIFF ("2022/23 é a última temporada em que o vencedor do playoff é o campeão"; decisão do Guilherme de 23/12/2026); a lista de campeões da Wikipédia dá o título ao Mumbai City, do Shield; o 1º da fase de liga (League Winners Shield) foi o Mumbai City; campeão: o vencedor do playoff (a final)
- 2023/24: a tabela da Wikipédia dá ao NorthEast United 28-32 em gols; a da RSSSF (30-34) fecha com os jogos, que batem com a matriz de resultados da Wikipédia; playoff: Mumbai City venceu a final contra o Mohun Bagan (o campeão é o do Shield, Mohun Bagan); campeão: o vencedor do League Winners Shield (1º da fase de liga), pela regra da AIFF para 2023/24 e 2024/25; a RSSSF dá o Mumbai City, que venceu o playoff
- 2024/25: playoff: Mohun Bagan venceu a final contra o Bengaluru FC (o campeão é o do Shield, Mohun Bagan); campeão: o vencedor do League Winners Shield (o 1º da fase de liga), pela regra da AIFF
- 2025/26: turno único de 13 rodadas, de fevereiro a maio de 2026, sem playoff (a temporada atrasou: o contrato comercial da liga, o "Master Rights Agreement" da FSDL com a AIFF, venceu em dezembro de 2025 e a concorrência de outubro de 2025 não teve propostas); o Hyderabad FC mudou para Nova Délhi como Sporting Club Delhi; 1 jogo(s) que o ogol não tem, pela matriz de resultados da Wikipédia (sem a data); jogos pelo ogol (a RSSSF só tem a tabela final); NorthEast United x Inter Kashi (2026-05-02): corrigido: mando trocado no ogol (Inter Kashi 2-3 NorthEast United): o site da ISL (indiansuperleague.com, "Parthib Gogoi's late strike helps NorthEast United edge Inter Kashi"), o ESPN e a Outlook India dão NorthEast United 3-2 Inter Kashi em 02/05/2026, no Indira Gandhi Athletic Stadium, em Guwahati, como a matriz de resultados da Wikipédia (30/12/2026); Odisha FC x Punjab FC (2026-05-16): corrigido: a data do ESPN (Odisha 2-3 Punjab FC, 16/05/2026, no Pandit Jawaharlal Nehru Stadium, em Fatorda) e da Outlook India (13ª rodada); o jogo fica no lugar de antes na ordem dos ids (30/12/2026); campeão: o 1º da tabela (sem playoff)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mohun Bagan: 8
- Dempo: 5
- East Bengal: 4
- Bengaluru FC: 3
- ATK: 3
- Salgaocar: 2
- Churchill Brothers: 2
- Chennaiyin FC: 2
- Gokulam Kerala FC: 2
- JCT: 1
- Mahindra United: 1
- Aizawl FC: 1
- Punjab FC: 1
- Chennai City FC: 1
- Mumbai City: 1
- Sporting Club Delhi: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1996/97 | JCT | Churchill Brothers |
| 1997/98 | Mohun Bagan | East Bengal |
| 1998/99 | Salgaocar | East Bengal |
| 1999/00 | Mohun Bagan | Churchill Brothers |
| 2000/01 | East Bengal | Mohun Bagan |
| 2001/02 | Mohun Bagan | Churchill Brothers |
| 2002/03 | East Bengal | Salgaocar |
| 2003/04 | East Bengal | Dempo |
| 2004/05 | Dempo | Sporting Clube de Goa |
| 2005/06 | Mahindra United | East Bengal |
| 2006/07 | Dempo | JCT |
| 2007/08 | Dempo | Churchill Brothers |
| 2008/09 | Churchill Brothers | Mohun Bagan |
| 2009/10 | Dempo | Churchill Brothers |
| 2010/11 | Salgaocar | East Bengal |
| 2011/12 | Dempo | East Bengal |
| 2012/13 | Churchill Brothers | Pune FC |
| 2013/14 | Bengaluru FC | East Bengal |
| 2014 | ATK | Kerala Blasters |
| 2014/15 | Mohun Bagan | Bengaluru FC |
| 2015 | Chennaiyin FC | FC Goa |
| 2015/16 | Bengaluru FC | Mohun Bagan |
| 2016 | ATK | Kerala Blasters |
| 2016/17 | Aizawl FC | Mohun Bagan |
| 2017/18 I-League | Punjab FC | NEROCA |
| 2017/18 ISL | Chennaiyin FC | Bengaluru FC |
| 2018/19 I-League | Chennai City FC | East Bengal |
| 2018/19 ISL | Bengaluru FC | FC Goa |
| 2019/20 I-League | Mohun Bagan | East Bengal |
| 2019/20 ISL | ATK | Chennaiyin FC |
| 2020/21 I-League | Gokulam Kerala FC | Churchill Brothers |
| 2020/21 ISL | Mumbai City | Mohun Bagan |
| 2021/22 I-League | Gokulam Kerala FC | Mohammedan de Calcutá |
| 2021/22 ISL | Sporting Club Delhi | Kerala Blasters |
| 2022/23 | Mohun Bagan | Bengaluru FC |
| 2023/24 | Mohun Bagan | Mumbai City |
| 2024/25 | Mohun Bagan | FC Goa |
| 2025/26 | East Bengal | Mohun Bagan |

**Rebaixados marcados na classificação:** 38 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Mohammedan de Calcutá (5), Air India (3), Hindustan Aeronautics (3), Indian Bank (2), Dempo (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2012/13: Mohun Bagan -12
- 2018/19 I-League: Real Kashmir +1
- 2018/19 I-League: Punjab FC +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ind-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **india98.html · nfl1 · 1:** «1.Mohun Bagan        18  9  6  2 20-10 34» → «1.Mohun Bagan        18  9  7  2 20-10 34»: a tabela da RSSSF dá 9-6-2 (17 jogos) com 18 jogos e 34 pontos: são 7 empates (9 x 3 + 7 = 34; os 18 jogos da página dão 9-7-2, como a tabela da Wikipédia)
- **india09.html · nfl1 · 1:** «12.Vasco Sports Club             22  2  4 16 14-49 19  Relegated» → «12.Vasco Sports Club             22  2  4 16 14-49 10  Relegated»: a tabela da RSSSF dá ao Vasco 19 pontos com 2 vitórias e 4 empates: erro de digitação (2-4-16 são 10 pontos, como a tabela da Wikipédia, 2008–09 I-League; não houve punição nem bônus)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 6)

- **2014:** a matriz de resultados da Wikipédia dá ATK 0-1 Chennaiyin (14/11/2014); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia
- **2016:** a tabela da Wikipédia dá ao Kerala Blasters 12-14 em gols; a da RSSSF (13-15) fecha com os 56 jogos, que batem com a matriz de resultados da Wikipédia
- **2019/20 I-League:** a tabela da Wikipédia não tem o NEROCA x Chennai City (2-2), que a RSSSF e a matriz de resultados da Wikipédia têm (a tabela da Wikipédia ficou com 15 e 16 jogos nos dois)
- **2020/21 I-League:** a tabela da Wikipédia dá um gol a mais contra o Real Kashmir (23-18) e um a favor do Aizawl (21-12) na segunda fase; as tabelas da RSSSF fecham com os jogos da RSSSF
- **2020/21 ISL:** a matriz de resultados da Wikipédia dá Mumbai City 1-1 Hyderabad (16/01/2021); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia
- **2023/24:** a tabela da Wikipédia dá ao NorthEast United 28-32 em gols; a da RSSSF (30-34) fecha com os jogos, que batem com a matriz de resultados da Wikipédia

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 6)

- **2015 · ATK · FC Goa · 2015-10-07:** [mandante = FC Goa, visitante = ATK] mando trocado na lista da RSSSF ("Atlético de Kolkata 1-1 FC Goa"): o ogol dá FC Goa 1-1 Atlético de Kolkata e o returno foi em Calcutá (ATK 4-0 FC Goa, 22/11/2015, no Salt Lake Stadium, pela tabela de público da Wikipédia)
- **1997/98 · Churchill Brothers · Mahindra United · 1998-01-08:** a RSSSF e o ogol dão 08/01/1998, o mesmo dia do FC Kochin x Mahindra United (4ª rodada); pela rodada (a 9ª, de 25 a 30/01) deve ser 28/01, mas fica a data das duas fontes
- **2008/09 · Mahindra United · Dempo · 2008-01-19:** [data = 2009-01-19, data_ordem = 2008-01-19] a RSSSF dá "19-Jan-08", mas a temporada começou em 26/09/2008; o worldfootball.net (calendário do Mahindra United na I-League 2008/2009) dá 19/01/2009, Mahindra United 3-1 Dempo
- **2008/09 · Mumbai FC · Mohammedan de Calcutá · 2008-01-20:** [data = 2009-01-20, data_ordem = 2008-01-20] a RSSSF dá "20-Jan-08", mas a temporada começou em 26/09/2008 (e os dois clubes subiram para a I-League de 2008/09); o worldfootball.net dá 20/01/2009, Mumbai FC 3-0 Mohammedan
- **2025/26 · Inter Kashi · NorthEast United · 2026-05-02:** [mandante = NorthEast United, visitante = Inter Kashi, gm = 3, gv = 2] mando trocado no ogol (Inter Kashi 2-3 NorthEast United): o site da ISL (indiansuperleague.com, "Parthib Gogoi's late strike helps NorthEast United edge Inter Kashi"), o ESPN e a Outlook India dão NorthEast United 3-2 Inter Kashi em 02/05/2026, no Indira Gandhi Athletic Stadium, em Guwahati, como a matriz de resultados da Wikipédia (30/12/2026)
- **2025/26 · Odisha FC · Punjab FC · None:** [data = 2026-05-16, data_ordem = None] a data do ESPN (Odisha 2-3 Punjab FC, 16/05/2026, no Pandit Jawaharlal Nehru Stadium, em Fatorda) e da Outlook India (13ª rodada); o jogo fica no lugar de antes na ordem dos ids (30/12/2026)

### Identidade dos clubes

Regras em `coleta/ind-1/clubes_ind.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da Índia (NFL, I-League e ISL): cada grafia de cada fonte (RSSSF, ogol, Wikipédia,
lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na Wikipédia em inglês, sem o patrocinador ("McDowell Mohun Bagan", "Kingfisher East
Bengal", "Quess East Bengal", "Emami East Bengal", "Roundglass Punjab" ficam sem a marca) e sem o "FC"/"SC" quando o nome
continua claro ("Mohun Bagan", "East Bengal", "Dempo", "Salgaocar", "Kerala Blasters", "Mumbai City"); com o "FC" quando
o nome sozinho é só o lugar ("Bengaluru FC", "Odisha FC", "Jamshedpur FC", "Punjab FC", "Pune FC", "Mumbai FC", "Aizawl
FC", "FC Goa", "FC Kochin"). O Mohammedan de Calcutá leva a cidade: o Mohammedan de Daca (Bangladesh) é outro clube
(a coleta do ban-1 corre em paralelo). Calcutta virou Kolkata em 2001 e Bangalore virou Bengaluru em 2014: a cidade fica
com o nome de hoje.

Identidade (regra D-29 a: 1. mudança de cidade do mesmo clube = o mesmo clube; 2. compra de vaga ou franquia que cria
um time novo, e refundação = outro clube; 3. troca só de nome ou de sociedade na mesma cidade = o mesmo clube; 4. fusão
= continuação quando o resultante assume a história de um dos dois). Pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/ind-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pelas tabelas das temporadas:
- Mohun Bagan = Mohun Bagan AC = ATK Mohun Bagan (2020-2023) = Mohun Bagan Super Giant (desde 2023): decisão do
  Guilherme de 23/12/2026 (D-29 a 4). Em 2020 o dono do ATK (RPSG) comprou 80% do futebol do Mohun Bagan AC e criou o
  ATK Mohun Bagan; o artigo "Mohun Bagan Super Giant" conta a história desde 1889 ("Founded on 15 August 1889") e o
  clube voltou ao nome Mohun Bagan em 2023: o resultante fica com a história do Mohun Bagan;
- ATK = Atlético de Kolkata (2014-2017; ATK de 2017 a 2020): clube separado, encerrado em 2020 (o artigo "ATK (football
  club)": "was an Indian professional football club", com os 3 títulos da ISL de 2014, 2016 e 2019/20);
- troca de nome ou de dono, o mesmo clube: East Bengal = East Bengal Club = Quess East Bengal = SC East Bengal = East
  Bengal FC (os investidores mudaram, o clube de 1920 é o mesmo); JCT = JCT Mills; Mahindra United = Mahindra &
  Mahindra; Punjab FC = Minerva Punjab (comprado pela Roundglass em 2020, "Roundglass Punjab FC", Punjab FC em 2023; o
  artigo: "completed the acquisition of the I-League club Minerva Punjab, rebranding it"); United SC = Chirag United =
  Prayag United (Kolkata; o artigo "United Sports Club", fundado em 1927); Viva Kerala = Chirag Kerala (o artigo "Viva
  Kerala Football Club (also known as Chirag United Club Kerala)"); Fransa-Pax = Fransa FC; Air India = Air-India FC;
  Gokulam Kerala = Gokulam FC (2017/18); ITI = Indian Telephone Industries; Hindustan Aeronautics = HAL;
- mudança de cidade do mesmo clube (D-29 a 1): Odisha FC = Delhi Dynamos (de Nova Délhi para Bhubaneswar em 2019, a
  mesma empresa; o artigo: "since being founded as Delhi Dynamos in 2014"); Sporting Club Delhi = Hyderabad FC (de
  Hyderabad para Nova Délhi em 2025, "the club rebranded as Sporting Club Delhi, and relocated"; o artigo conta a
  história desde 2019, com o título da ISL de 2021/22); Indian Arrows = AIFF XI = Pailan Arrows (o time de formação da
  federação: Nova Délhi, Calcutá em 2011/12 e 2012/13, depois Goa e Bhubaneswar; o artigo: "formerly known as Pailan
  Arrows", fundado em 2010 como AIFF XI);
- outro clube: FC Pune City (2014-2019, encerrado) ≠ Sporting Club Delhi (o Hyderabad FC foi uma franquia nova de 2019,
  "founded on 27 August 2019"); Pune FC (2007-2015) ≠ FC Pune City; Mumbai FC ≠ Mumbai City; Chennai City FC ≠
  Chennaiyin FC; Viva Kerala ≠ United SC (dois "Chirag United" no ogol, ids 29089 e 27202).
Os nomes ambíguos dependem da liga e da temporada (_pela_temporada): no ogol, o ATK da ISL de 2014 a 2019/20 aparece
como "Mohun Bagan Super Giant" (o ogol junta os dois).
```

## 8. O que não deu para coletar

- **Fora do pacote:** antes de 1996/97 (não havia liga nacional); a I-League de 2022/23 em diante (2ª divisão); as copas (Federation Cup, Super Cup, Durand, IFA Shield); o Santosh Trophy (seleções estaduais); as ligas estaduais; a ISL e a I-League de 2026/27 (em andamento).
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Autores de 2009/10 em diante (I-League e ISL) e cartões de todas as edições: a RSSSF não tem. Resolveriam as páginas de jogo do ogol (não baixadas) ou o site oficial da ISL e da AIFF.
- 26 jogos de 1997/98 a 2008/09 têm os autores só no gols_texto (marca de clube ambígua, "2x" sem minuto, minuto com "?"). Resolveria a revisão à mão contra o ogol ou o Sportstar.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ind-1.md`):

- IND1-001 (media) B ajuste de pontos sem base — 2008/09: RSSSF india09: "12.Vasco Sports Club 22 2 4 16 14-49 19 Relegated" (2 vitórias e 4 empates são 10 pontos: erro de digitação da página); a Wikipédia en (2008–09 I-League, tabela do módulo): win 2, draw 4, loss 16, gf 14, 
- IND1-002 (baixa) B rebaixamento revogado e isento, sem nota — 2015/16: RSSSF india2016: "NB: as direct entry club DSK Shivajians are given immunity from relegation for three seasons, Aizawl are relegated; however, the AIFF reinstated Aizawl on Sep 27" (o Aizawl foi campeão em 2016/17). Reba
- IND1-003 (baixa) D artilheiros: a 2ª fonte não está escrita (D-75) — 1996/97 a 2007/08: Wikipédia en (infobox das temporadas, "top_goalscorer", com a referência "From the History Book" do the-aiff.com): confere nome e número nos 9 da NFL (1996/97 Bhaichung Bhutia 14, 1998/99 Philip Mensah 11, 1999/00 Igor S
- IND1-004 (baixa) E nome e cidade de época (D-29 a 1) — 2014 a 2024/25: D-29 a (1): mudança de cidade do mesmo clube = mesmo clube, "com a cidade de cada época na observação"; o clubes.csv já tem os nomes da RSSSF (Delhi Dynamos FC 2014-2018; Hyderabad FC 2019-2024); a tjk-1 faz isso com o C
- IND1-005 (baixa) D grafias do mesmo jogador — 1997/98 a 2008/09: a regra de juntar grafias no mesmo clube e temporada | SUGESTÃO: juntar os 11 pares; os 17 só com prova; lista em revisao/IND1/grafias.txt; mexer em: a junção de grafias do código comum

## 10. Arquivos e comandos

Código em `coleta/ind-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Ogol da Índia, para data/coleta/ind-1/ogol/. Duas competições: |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga da Índia para data/coleta/ind-1/rsssf/: a lista de campeões (indiachamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/ind-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da 1ª divisão da Índia pela lista da RSSSF (data/coleta/ind-1/rsssf/indiachamp.html, "India - |
| `clubes_ind.py` | Identidade dos clubes da 1ª divisão da Índia (NFL, I-League e ISL): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, |
| `edicoes.py` | As 38 edições da 1ª divisão da Índia no pacote ind-1 (escopo aprovado pelo Guilherme em 23/12/2026, opção A): |
| `explicacoes.py` | Correções com prova e explicações da 1ª divisão da Índia (ind-1). |
| `fontes.py` | Jogos e tabelas de cada fonte da 1ª divisão da Índia, já com o nome de exibição dos clubes (clubes_ind.py), fase a |
| `importar.py` | Monta o pacote da 1ª divisão da Índia (ind-1) em data/coleta/ind-1/pacote/. Escrito a partir do coleta/idn-1/importar.py |
| `ler_rsssf.py` | Lê as páginas da RSSSF da Índia (data/coleta/ind-1/rsssf/, pasta tablesi/ da RSSSF; uma página por temporada, |
| `parte2.py` | As temporadas em fases da 1ª divisão da Índia (o "parte2" dos modelos; aqui as fases saem de edicoes.EDICOES e este |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/ind-1.md) a partir do pacote e de data/coleta/ind-1/conferencia_detalhe.json. |
| `wiki.py` | Tabelas e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/ind-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-ind-1/`.
- Pacote: `data/coleta/ind-1/pacote/`; relatório: `docs/coleta/ind-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ind-1/baixar_ogol.py
python coleta/ind-1/baixar_rsssf.py
python coleta/ind-1/baixar_wikipedia.py
python coleta/ind-1/importar.py
python coleta/ind-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py ind-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

