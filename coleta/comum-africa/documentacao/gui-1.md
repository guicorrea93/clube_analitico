# Campeonato Guineense (`gui-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/gui-1/pacote/`, do código `coleta/gui-1/` e do relatório `docs/coleta/gui-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 55, de 1965 a 2025/26; 27 sem jogos.
- **Jogos:** 3274 (3185 com placar); **gols:** 6549; **gols com autor:** 18 (0%); **cartões:** 0.
- **Clubes:** 42; **artilheiros:** 8 edições com artilheiro (8 linhas, com empates).
- **Classificação final:** 54 edições; **tabelas publicadas guardadas para conferência:** 297 linhas.
- **No banco:** sim; **último commit do pacote:** 1eb8e3459.
- **Observação da competição:** Campeonato nacional da Guiné de 1965 a 2025/26, como a lista de campeões da RSSSF (Championnat National, Ligue 1): 54 campeões e 1997 cancelado. Sem o campeonato de antes da independência (1937 a 1957); 1973 a 1977 e 1999 não tiveram campeonato; 2004 não teve, e o Fello Star, vencedor da copa, é o campeão pela federação.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Guiné (gui-1): de 1965 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (guineachamp.html, "since independence"): 54 títulos e
1997 ("championship cancelled"), 55 edições. Os anos sem campeonato (1973-77, 1999) não são edição. Ficam de fora o
campeonato de antes da independência (1937 a 1957), a copa e as divisões de baixo. Decisões do Guilherme (16/12):
- onde a Wikipédia en diverge (1965, 1969, 1970, 1973 a 1977, 1982), vale a RSSSF, com a nota (como a D-44);
- 2004: não houve campeonato; o Fello Star, que ganhou a copa, é o campeão pela federação (a RSSSF o conta): edição sem
  jogos, com a nota.
2019/20: abandonado depois da metade; o Horoya AC, líder, é o campeão pela federação (as duas fontes).

Temporadas como as páginas da RSSSF (a lista às vezes usa o ano do fim: o "1988" é a página "1987/88", o "2005" a
"2004/05" e o "2013" a "2012/13").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Ligue 1",
  "Championnat National de Ligue 1"; as páginas de 2009/10 em diante repetem o título no índice do topo); linha final
  None: a copa ou outra divisão (FIM_PADRAO).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1992, 3-1-0 desde 1998.
```

**Edições:** 55, de 1965 a 2025/26, como a lista de campeões da RSSSF (`guineachamp.html`, "since independence"): 54 campeões e 1997 (cancelado, sem campeão). Temporadas como as páginas (o "1988" da lista é a 1987/88, o "2005" a 2004/05 e o "2013" a 2012/13). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; página de 1968/69, 1987/88, 1992 e de cada temporada de 1998 em diante: até 2008 poucos jogos e tabelas incompletas, a temporada inteira de 2008/09 em diante); Wikipédia em inglês (lista de campeões, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/gui-1/clubes_gui.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, com o resultado especial "vit_m"/"vit_v" (vitória sem placar, não W.O.); empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). "[tba]" e "[Apr ??]" sozinhos na linha são cabeçalho de data sem dia: os jogos de baixo ficam sem data (não são autores de gols, GUI1-007). Clubes que jogaram e estão fora de uma classificação incompleta ficam sem posição, na lista embaixo (D-38).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2008/09, 2009/10.
- **Edições sem tabela para conferir** (36): 1965, 1966, 1967/68, 1968/69, 1970, 1971, 1972, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1987/88, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999/00, 2001, 2002, 2003, 2004, 2004/05, 2007, 2008.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 28 | 29% | 0% | 21% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 709 | 82% | 0% | 91% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 10 | 1439 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1097 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1965 a 1967/68:  clubes
- 1968/69: 2 clubes
- 1970 a 1991:  clubes
- 1992: 10 clubes
- 1993 a 1997:  clubes
- 1998: 12 clubes
- 1999/00 a 2002: 14 clubes
- 2003: 16 clubes
- 2004:  clubes
- 2004/05: 18 clubes
- 2006: 20 clubes
- 2007: 16 clubes
- 2008 a 2009/10: 14 clubes
- 2010/11 a 2015/16: 12 clubes
- 2016/17 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1965 a 1992: 2
- 1993 a 1997: 
- 1998 a 2025/26: 3

**Nome oficial:**

- 1965 a 2008/09: Championnat National
- 2009/10 a 2025/26: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1965 a 1967/68: sem jogos (só o campeão)
- 1968/69: mata-mata
- 1970 a 1979: sem jogos (só o campeão)
- 1980: sem jogos (só o campeão e o vice)
- 1981: sem jogos (só o campeão)
- 1982 a 1983: sem jogos (só o campeão e o vice)
- 1984 a 1991: sem jogos (só o campeão)
- 1992: sem jogos (só a tabela final)
- 1993 a 1996: sem jogos (só o campeão)
- 1997: temporada não terminada
- 1998 a 2003: jogos incompletos (só os resultados que a página traz)
- 2004: sem jogos (só o campeão)
- 2004/05: jogos incompletos (só os resultados que a página traz)
- 2006: 2 grupos + fase final
- 2007 a 2008: jogos incompletos (só os resultados que a página traz)
- 2008/09 a 2014/15: pontos corridos
- 2015/16: pontos corridos + desempate
- 2016/17 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1998: Primeira fase (liga); Fase final (liga)
- 2001: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2002: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, ida_volta)
- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2004/05: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2006: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015/16: Fase única (liga); Desempate do rebaixamento (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 30 edições
- RSSSF: 23 edições
- calculada com os jogos que a página traz: 1 edições

**Observações das edições:**

- 1965: a RSSSF só traz a final (Conakry II 2-1 Kindia); a Wikipédia en dá o AS Kaloum Star campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44); sem vice: o "Kindia" da final é a seleção do distrito (a RSSSF: "between independence and 1970, teams were formed at district level"), não um clube
- 1966: a RSSSF só traz o campeão
- 1967/68: a RSSSF só traz o campeão
- 1968/69: a RSSSF só traz a final; a Wikipédia en dá ainda um título de 1969 ao AS Kaloum Star e os de 1973 a 1977 ao Hafia FC, anos em que a RSSSF não tem campeonato (vale a RSSSF; decisão do Guilherme, 16/12/2026, como a D-44)
- 1970: a RSSSF só traz o campeão; a Wikipédia en dá o AS Kaloum Star campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- 1971: a RSSSF só traz o campeão
- 1972: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz o campeão
- 1980: a RSSSF só traz o campeão e a final (AS Kaloum Star 1-0 Gbessia FC; vice pela D-115 A)
- 1981: a RSSSF só traz o campeão
- 1982: a RSSSF só traz o campeão e a final (vice pela D-115 A; AS Kaloum Star 2-1 Kakimbo FC); a Wikipédia en dá o Hafia FC campeão; aqui vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- 1983: a RSSSF só traz o campeão e a final (Hafia FC 1-1, 3-3 e 1-0 Horoya AC; vice pela D-115 A)
- 1984: a RSSSF só traz o campeão
- 1985: a RSSSF só traz o campeão
- 1986: a RSSSF só traz o campeão
- 1987: a RSSSF só traz o campeão
- 1987/88: a RSSSF só traz o campeão e uma tabela do fim de 1987, no meio da temporada (o AS Kaloum Star na frente, com 13 jogos)
- 1989: a RSSSF só traz o campeão
- 1990: a RSSSF só traz o campeão
- 1991: a RSSSF só traz o campeão
- 1992: a RSSSF só traz a tabela final (Makona e Dinguiraye desistiram; os jogos deles valeram derrota)
- 1993: a RSSSF só traz o campeão; sistema de pontos sem fonte (só o campeão, sem tabela)
- 1994: a RSSSF só traz o campeão; sistema de pontos sem fonte (só o campeão, sem tabela)
- 1995: a RSSSF só traz o campeão; sistema de pontos sem fonte (só o campeão, sem tabela)
- 1996: a RSSSF só traz o campeão; sistema de pontos sem fonte (só o campeão, sem tabela)
- 1997: campeonato cancelado, sem campeão; a RSSSF só traz o campeão; sistema de pontos sem fonte (só o campeão, sem tabela)
- 2004: não houve campeonato: o Fello Star ganhou a copa de 2004 e foi à Champions League da CAF de 2005, e a federação o considera campeão (a RSSSF o conta, nota [*1]); as Wikipédias en ("not held") e fr ("annulé") não contam esse título (decisão D-114 A)
- 2019/20: abandonado logo depois da metade; o líder, Horoya AC, foi à Champions League da CAF e é o campeão pela federação (a RSSSF, nota [*2]); a Wikipédia fr cita o presidente da LGFP ("aucun titre ne sera décerné", 30/04/2020), mas o palmarès da fr e a en contam o Horoya (decisão D-114 A)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Horoya AC: 22
- Hafia FC: 11
- AS Kaloum Star: 11
- Fello Star: 5
- Satellite FC de Conakry: 2
- Conakry 2e arrondissement: 1
- ASFAG: 1
- Milo FC de Kankan: 1
- Sem campeão: 1997

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1965 | Hafia FC | — |
| 1966 | Hafia FC | — |
| 1967/68 | Hafia FC | — |
| 1968/69 | Hafia FC | Milo FC de Kankan |
| 1970 | Conakry 2e arrondissement | — |
| 1971 | Hafia FC | — |
| 1972 | Hafia FC | — |
| 1978 | Hafia FC | — |
| 1979 | Hafia FC | — |
| 1980 | AS Kaloum Star | Gbessia FC |
| 1981 | AS Kaloum Star | — |
| 1982 | AS Kaloum Star | Kakimbo FC |
| 1983 | Hafia FC | Horoya AC |
| 1984 | AS Kaloum Star | — |
| 1985 | Hafia FC | — |
| 1986 | Horoya AC | — |
| 1987 | AS Kaloum Star | — |
| 1987/88 | Horoya AC | — |
| 1989 | Horoya AC | — |
| 1990 | Horoya AC | — |
| 1991 | Horoya AC | — |
| 1992 | Horoya AC | ASFAG |
| 1993 | AS Kaloum Star | — |
| 1994 | Horoya AC | — |
| 1995 | AS Kaloum Star | — |
| 1996 | AS Kaloum Star | — |
| 1997 | — | — |
| 1998 | AS Kaloum Star | — |
| 1999/00 | Horoya AC | — |
| 2001 | Horoya AC | Satellite FC de Conakry |
| 2002 | Satellite FC de Conakry | AS Kaloum Star |
| 2003 | ASFAG | — |
| 2004 | Fello Star | — |
| 2004/05 | Satellite FC de Conakry | Fello Star |
| 2006 | Fello Star | AS Kaloum Star |
| 2007 | AS Kaloum Star | Fello Star |
| 2008 | Fello Star | Horoya AC |
| 2008/09 | Fello Star | Horoya AC |
| 2009/10 | Fello Star | Atlético Coléah |
| 2010/11 | Horoya AC | Fello Star |
| 2011/12 | Horoya AC | Atlético Coléah |
| 2012/13 | Horoya AC | Satellite FC de Conakry |
| 2013/14 | AS Kaloum Star | Horoya AC |
| 2014/15 | Horoya AC | AS Kaloum Star |
| 2015/16 | Horoya AC | AS Kaloum Star |
| 2016/17 | Horoya AC | Wakriya AC |
| 2017/18 | Horoya AC | Hafia FC |
| 2018/19 | Horoya AC | Hafia FC |
| 2019/20 | Horoya AC | Wakriya AC |
| 2020/21 | Horoya AC | CI Kamsar |
| 2021/22 | Horoya AC | Académie SOAR |
| 2022/23 | Hafia FC | Horoya AC |
| 2023/24 | Milo FC de Kankan | Hafia FC |
| 2024/25 | Horoya AC | Hafia FC |
| 2025/26 | Horoya AC | Hafia FC |

**Rebaixados marcados na classificação:** 50 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Gangan FC (4), FC Séquence (4), Etoile de Guinée (3), ASM Sangarédi (2), CI Kamsar (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1992: ASFAG -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gui-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **guinea06 · 406:** «abd Athlético» → «awd Athlético»: AS Kaloum Star x Atlético Coléah, abandonado aos 85' (0-0), foi dado 3-0 ao Kaloum ("3-0 awarded"): vale o placar dado, que a tabela da fase final conta
- **guinea06 · 147:** «w-l  Soumba  [bt]» → «l-w  Soumba  [lt]»: CI Kamsar x Soumba FC (rodada 7): a página dá "bt" (vitória do Kamsar), mas a tabela da 1ª fase dos dois clubes conta vitória do Soumba (Kamsar 5 vitórias e 7 derrotas, Soumba 3 e 7); só o vencedor é conhecido, os gols não mudam
- **guinea08 · 41:** «Kaloum dns;» → «Kaloum dns; annulled; Kaloum excluded]»: a nota do COK x AS Kaloum Star continua na linha de baixo ("annulled; Kaloum excluded"): vai para a linha do jogo dela
- **guinea08 · 42:** «annulled; Kaloum excluded]» → «»: (continuação da nota da linha de cima; sem isso o Horoya AC x Atlético Coléah saía anulado)
- **guinea09 · 122:** «abd AS Baraka» → «0-1 AS Baraka»: Espoir de Labé x AS Baraka Djoma, abandonado aos 88' com 0-1: "result stood" (o placar valeu, e a tabela da página conta o jogo)
- **guinea2011 · 158:** «1-2 Ashanti GB» → «0-1 Ashanti GB»: ASFAG x Ashanti GB: a página dá 1-2 "[or 0-1?]"; o 0-1 fecha com a tabela final dos dois clubes (18-16 e 19-17)
- **guinea05 · 315:** «Horoya AC       1t  Fello Star» → «Horoya AC  l-w  Fello Star  [lt]»: Horoya AC x Fello Star (rodada 9 da fase final): "1t" é "lt" (vitória do visitante); o Fello Star vai de 12 para 15 pontos nas "Top table" de antes e de depois da rodada
- **guinea05 · 316:** «AS Kaloum       1t  Hafia FC» → «AS Kaloum  l-w  Hafia FC  [lt]»: AS Kaloum Star x Hafia FC (rodada 9 da fase final): "1t" é "lt" (vitória do visitante); o AS Kaloum fica com 11 pontos nas "Top table" de antes e de depois da rodada
- **guinea2023 · 332:** «[Apr 26]» → «[May 26]»: rodada 22: "Apr" é "May" (entre a rodada 21, até 20/05, e a 23, de 31/05; o Soccerway dá 26/05/2023)
- **guinea2023 · 334:** «[Apr 27]» → «[May 27]»: rodada 22: "Apr" é "May" (o Soccerway dá 27/05/2023)
- **guinea2023 · 338:** «[Apr 28]» → «[May 28]»: rodada 22: "Apr" é "May" (o Soccerway dá 28/05/2023)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2017/18 · guinea2018:134:** [oficial = None, nota = possibly later awarded 2-0 (a página não confirma; a tabela conta o 3-2 do campo)] Hafia FC 3-2 Fello Star: o "possibly later awarded 2-0" não é certo; a tabela da RSSSF e a da Wikipédia en contam o 3-2 do campo (GUI1-008)
- **2018/19 · guinea2019:304:** [data = 2019-05-02, nota = data do Soccerway (a página: "[dates?]")] Eléphant Coléah x AS Kaloum Star (rodada 20, "[dates?]"): data do Soccerway, 02/05/2019 (GUI1-013)
- **2018/19 · guinea2019:305:** [data = 2019-05-02, nota = data do Soccerway (a página: "[dates?]")] ASFAG x Satellite FC (rodada 20, "[dates?]"): data do Soccerway, 02/05/2019 (GUI1-013)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1998:** só 3 jogos e as tabelas dos grupos com os pontos (sem a ordem final): a classificação é só o campeão da lista (AS Kaloum Star)
- **1999/00:** jogos dos dois grupos incompletos e tabelas sem números (só a ordem): a classificação é só o campeão da lista (Horoya AC)
- **2001:** só os jogos do Satellite FC e a final (Horoya AC 3-1 Satellite FC): a classificação é só o campeão da lista e o vice, o perdedor da final (GUI1-003; a página de 2004/05: "runners-up in 2001")
- **2002:** só os jogos do Satellite FC, as duas primeiras rodadas e a final (abandonada; no jogo de novo, Satellite FC 3-2 AS Kaloum Star): a classificação é só o campeão da lista e o vice, o perdedor da final (GUI1-003)
- **2003:** só os jogos do Satellite FC e as tabelas da rodada 7 (só os pontos): a classificação é só o campeão da lista; a página: "ASFAG entered African Champions league 2004 so presumably won championship"
- **2004/05:** a classificação (D-74 A) é a tabela final da fase final em 1º a 6º (só os pontos; a 2ª volta foi boicotada pelos clubes) e, depois, os 12 eliminados da 1ª fase pela tabela da rodada 16 (guinea05, linhas 181 a 205): primeiro os que têm pontos na página, pelos pontos (D-02 A), depois os sem pontos, pela posição no grupo (o grupo A antes do B no empate); rebaixados pela lista da página ("Relegated: ...", linhas 241 a 244): ASM Sangarédi, Gangan FC, CI Kamsar e Etoile de Guinée (GUI1-001)
- **2007:** a página só traz o 1º e o 2º da tabela final (AS Kaloum Star 62, Fello Star 57) e os rebaixados, 15º e 16º (Soumba FC e Sifo FC): ficam nessas posições (GUI1-002) e os outros 12 clubes vão para a lista dos que jogaram fora da classificação final (D-38)
- **2008:** a página só traz os três primeiros da tabela final (Fello Star 49, Horoya AC 45, CI Kamsar 45); os outros 9 clubes vão para a lista dos que jogaram fora da classificação final (D-38); rebaixados pela página ("Relegated: Club Olympique de Kankande and AS du Kaloum Star"), no fim, com a marca e a nota "posição desconhecida": CO Kakandé em 13º (o último na tabela de 3 de junho; a de 17 de junho põe o ASM Sangarédi em 13º, sem o resto) e AS Kaloum Star em 14º (excluído na 1ª rodada; os jogos dele foram anulados) (GUI1-001)
- **2015/16:** rebaixado o Flamme Olympique, 12º, que perdeu a repescagem para o Ashanti GB, 11º (2-0 em 03/08/2016; a página: "NB: Flamme Olympique relegated"); o jogo fica fora da tabela final, na fase "Desempate do rebaixamento" (GUI1-001)
- **2006:** os eliminados da 1ª fase (7º a 20º) pelos pontos da campanha toda, depois o saldo e os gols pró (D-02 A; GUI1-010)
- **2008/09:** a classificação é a "Reported Final Table" (só os pontos e o saldo); a tabela com os números é a "based on known results", que a conferência usa: o Espoir de Labé fica com 1 gol sofrido a menos ("also reported" nos placares do clube; sem terceira fonte)
- **2009/10:** AS Baté Nafadji: 1 gol sofrido a mais nos jogos que na tabela (a página avisa: "missing goals of a number of matches"); sem terceira fonte
- **2017/18:** Hafia FC 3-2 Fello Star (03/12/2017) fica com o placar do campo: o "possibly later awarded 2-0" da página não é certo, e a tabela da RSSSF e a da Wikipédia en contam o 3-2 (Hafia 44-23, Fello Star 27-32); o Soccerway confirma o returno (Fello Star 0-2 Hafia FC, 14/04/2018). Com isso as duas linhas fecham (GUI1-008)
- **2012/13:** mando repetido em algum confronto (é o da página; a tabela fecha)
- **2013/14:** mando repetido em algum confronto (é o da página; a tabela fecha)
- **2014/15:** mando repetido em algum confronto (é o da página; a tabela fecha)

### Identidade dos clubes

Regras em `coleta/gui-1/clubes_gui.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Guiné: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente: "Horoya AC", "Hafia FC", "CI Kamsar"; "AS Kaloum Star" como
  na lista de campeões);
- as páginas abreviam e erram a grafia ("ASK", "CIK", "COK", "UCK", "Gayan", "Baroka", "Ashanti KB", "Fello-Star"): cada
  grafia na regra do clube; o nome da cidade sozinho é o clube dela ("Kamsar" = CI Kamsar, "Sangaredi" = ASM Sangarédi,
  "Faranah" = Sankaran FC, "Kissidougou" = Niandan FC; "Kankan", em 2008, = UC Kankan: a tabela da página o chama assim);
- o mesmo clube com outro nome é um só (decisão D-29 a): Conakry II = Hafia FC e Conakry I = AS Kaloum Star (a lista da
  RSSSF: "Hafia FC [includes Conakry II]", "AS Kaloum Star [includes Conakry I]"; decisão do Guilherme, 16/12/2026);
  Gbenko Milo = Milo FC; CO Coyah = Académie SOAR (a página de 2019/20: "CO Coyah were renamed Académie SOAR de Guinée");
  Renaissance FC (2016 a 2018) = FC Renaissance (2022 em diante);
- nomes que já existem no banco levam a cidade (como o "Etoile du Congo de Brazzaville"): "Satellite FC de Conakry" (o
  Satellite FC de Abidjan está na civ-1), "Milo FC de Kankan", "FC Renaissance de Conakry";
- ficaram separados (sem fonte que os junte): Conakry 2e arrondissement (campeão de 1970, saído da divisão do Conakry I);
  Baraka SSG (até 2007) e AS Baraka Djoma (2008 em diante; a página: "merge between Baraka and Djoma"); Atlético Coléah
  e Eléphant Coléah (os dois na 1ª divisão de 2017/18); Etoile de Guinée e Atlético Coléah ("Athlético Etoile de
  Coléah"); CI Kamsar e RCC Kamsar.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973 a 1977 e 1999), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (27): 1965, 1966, 1967/68, 1970, 1971, 1972, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1987/88, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 2004.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1965 a 1996 (fora 1968/69 e 1992): só o campeão (a RSSSF não tem página do ano; 1968/69 só com a final, 1992 só com a tabela final, 1987/88 com uma tabela do meio da temporada). Fonte que resolveria: o arquivo da FGF, o Horoya (jornal) ou a imprensa de Conakry.
- 1998 a 2008: jogos incompletos (os do Satellite FC, algumas rodadas) e tabelas só com os pontos; de 1998 a 2003 a classificação é só o campeão; 2004/05, 2007, 2008 e 2008/09 com a classificação incompleta (só a ordem e os pontos). 2004: sem campeonato, o Fello Star campeão pela federação (decisão do Guilherme, 16/12).
- Divergências que ficam (sem terceira fonte): 2008/09 Espoir de Labé (1 gol), 2009/10 AS Baté Nafadji (1 gol), 2017/18 Hafia FC x Fello Star (a Wikipédia confirma a tabela).
- Campeões em que a Wikipédia en diverge (1965, 1970, 1982; e os títulos de 1969 e 1973 a 1977, anos sem campeonato na RSSSF): vale a RSSSF (decisão do Guilherme, 16/12, como a D-44). Artilheiros só nas 5 temporadas com duas fontes (COD1-009); autores dos gols quase nenhum; cartões, nenhum. O ogol não tem a liga.
- Identidade a conferir: Conakry II = Hafia FC, Conakry I = AS Kaloum Star (o Conakry 2e arrondissement de 1970 separado); CO Coyah = Académie SOAR; Renaissance FC = FC Renaissance de Conakry; Baraka SSG e AS Baraka Djoma separados (fusão de 2008); Atlético Coléah e Eléphant Coléah separados. 2008: o AS Kaloum Star excluído, com os jogos anulados (os 4 "(?!)" também).
- Revisão de 24/12 (GUI1-001 a 017 e 020): feita (o GUI1-018 é do agente 1; 019, 021 e 022 estavam certos). Ficam: 2004/05, os eliminados sem pontos pela posição no grupo da rodada 16 (a ordem entre os grupos não tem fonte); 2008, o CO Kakandé em 13º por inferência e o Kaloum (excluído) em 14º, "posição desconhecida"; as diferenças com o Soccerway (4 placares, 35 mandos, cerca de 100 datas) esperam uma 3ª fonte.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/gui-1.md`):

- GUI1-001 (alta) B rebaixados — 2004/05; 2008; 2015/16: guinea05 l.241-244: "Relegated: Association Sportive des Mineurs [Sangarédi] / Gangan Football Club [Kindia] / Club Industriel de Kamsar / Etoile de Guinée [Conakry]"; guinea08 l.210: "Relegated: Club Olympique de Kankan
- GUI1-002 (alta) B classificação — 2007: guinea07 l.198-205: "Final Table: 1.AS Kaloum Star 62 Champions / 2.Fello Star 57 / . / 15.Soumba FC Relegated / 16.Sifo FC Relegated" (16 clubes, l.33). A posição da página é 15 e 16; o código renumera (mesmo defeito do
- GUI1-003 (media) A vice — 2001; 2002; 1980; 1982; 1983; 1965: guinea01 l.60-61: "Final [Sep 23 ...] Horoya 3-1 Satellite FC"; guinea05 l.341-342: "Satellite (founded only in 2000) champions for the second time (first title in 2002; runners-up in 2001)"; guinea02 l.66-74: "Final [No
- GUI1-004 (media) C jogos — 2004/05: guinea05 l.314-317: "Round 9 [Nov 10] Horoya AC 1t Fello Star / AS Kaloum 1t Hafia FC / ASFAG drw Satellite FC": "1t" é erro de digitação de "lt" (vitória do visitante): nas "Top table" antes e depois da rodada (l.310-31
- GUI1-005 (media) C grupo — 2002; 2004/05: guinea02 l.18-23: "Round 1 / Group A / ... / Satellite Football Club bye"; os adversários dos "Results Satellite: First Stage" (l.43-57: Horoya, ASM Sangarédi, Hafia, Gangan, Niandan, Fello Star) são todos do grupo A; o 
- GUI1-006 (media) C datas — 1999/00; 2002; 2008; 2010/11: guinea00 l.26-38 e l.62-80 ("Round 1 [Nov 28]" e depois "Other known results:", sem data; l.12: "started Nov 28"); guinea02 l.32-64 ("[Apr 21]" da rodada 2 e depois "Results Satellite:", sem data); guinea08 l.118-125 e l
- GUI1-007 (media) D autores — 2006; 2008/09; 2009/10; 2010/11; 2019/20: ex.: guinea06 l.272-275: "[Jul 10] / Sifo 1-0 Hafia / Satellite 0-1 Soumba / [tba]": o "[tba]" é a data do jogo de baixo, não autor do de cima; guinea2011 l.144-146: "[Apr 10] Espoir de Labé 1-1 Sankaran / [Apr ??]" | SU
- GUI1-008 (media) C placar — 2017/18: guinea2018 l.134: "Hafia FC 3-2 Fello Star [possibly later awarded 2-0]" (a decisão não é certa); a tabela da RSSSF (l.50 e 55) e a da Wikipédia en 2017-18 (Hafia 44-23, Fello 27-32) contam o 3-2; o Soccerway confirma o 
- GUI1-009 (media) C datas — 2022/23: guinea2023 l.331-339: "Round 22 / [Apr 26] / [Apr 27] / [Apr 28]" depois de "Round 21 [May 18] [May 19] [May 20]" e antes de "Round 23 [May 31]": "Apr" é erro de digitação; o Soccerway dá os 7 jogos em 26, 27 e 28/05/202
- GUI1-010 (baixa) B classificação — 2006: D-02 A: os eliminados na mesma fase "pelos pontos da campanha toda" (é o CIV1-019); tabelas guinea06 l.18-43 | SUGESTÃO: 7 UC Kankan 24, 8 CO Kakandé 22, 9 ASM Sangarédi 19, 10 Milo FC 19, 11 Sifo FC 18, 12 CI Kamsar 17,
- GUI1-011 (baixa) C W.O. — 2003; 2004/05; 2006; 2007; 2008; 2009/10; 2011/12: a RSSSF usa "bt"/"lt" para vitória com placar desconhecido (ex.: guinea2012 l.184 "AS Kaloum w-l Santoba [bt; also reported 1-1]"), não W.O. É o CIV1-014/CGO1-021 | SUGESTÃO: o resultado especial de "vitória sem placar" 
- GUI1-012 (baixa) C rodada e fase — 1999/00; 2002; 2003; 2008: guinea02 l.59-70 ("Super-Division", "Final [Nov 10]", sem rodada); guinea03 l.57-60 ("Round 8 [May 24,25]" vazio e depois "Other results Satellite:"); guinea08 l.121-125, l.159 e l.168 ("Round 18 [before May 11]"); guine
- GUI1-013 (baixa) C jogos — 2013/14 a 2025/26: revisao/GUI1/sw_x_pacote.txt (1.321 jogos casados): as tabelas da RSSSF fecham com os placares da página (a conferência da coleta) | SUGESTÃO: nada sem 3ª fonte; nas 2 datas vazias de 2018/19, 02/05/2019 do Soccerway (a 
- GUI1-014 (baixa) A edições — 1965 a 2008: guinea05 l.122-145 (18 clubes), guinea07 l.15-33 (16), guinea08 l.15-29 (14), guinea98 (12), guinea00 (14), guinea02 l.15 (14), guinea03 l.37-55 (16); é o ZAM1-023 | SUGESTÃO: num_clubes pela lista de participantes ou ta
- GUI1-015 (baixa) D artilheiros — 2014/15; 2016/17; 2020/21: duas fontes que se conferem (D-75): a "Top goalscorers" da en (https://en.wikipedia.org/wiki/Guin%C3%A9e_Championnat_National) e a infobox da fr de cada temporada: 2014/15 Aboubacar Kilé Bangoura (Soumba FC) 13; 2016/17 
- GUI1-016 (baixa) E clube — 2016/17 a 2024/25: en: "formerly known as CO Coyah ... located in Ratoma" e "changed its name ... in 2019"; fr: "anciennement Club olympique de Coyah", siège Ratoma (Conakry). D-29 a (1): mesmo clube, com a cidade de cada época na observaç
- GUI1-017 (baixa) E clube — 1965 a 2025/26: guineachamp.html: "Hafia FC and Horoya AC were dissolved in 1980 and refounded in 1983"; pela D-29 a (2) refundação = outro clube. Mas a própria RSSSF conta os 11 títulos do Hafia juntos ("[includes Conakry II]"), a fr e
- GUI1-020 (baixa) A títulos — 2004; 2019/20: guineachamp.html [*1] "no league was held in 2004, but Fello Star won the 2004 cup ... considered champions by the federation" e [*2] "league abandoned just after halfway stage; leaders Horoya AC ... considered champions

## 10. Arquivos e comandos

Código em `coleta/gui-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Guiné para data/coleta/gui-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Guinée Championnat National") e o de cada temporada |
| `clubes_gui.py` | Identidade dos clubes da Guiné: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Guiné (gui-1): de 1965 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Guiné, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Guiné e grava o pacote em data/coleta/gui-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/gui-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gui-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/gui-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/gui-1/pacote/`; relatório: `docs/coleta/gui-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/gui-1/baixar_rsssf.py
python coleta/gui-1/baixar_wikipedia.py
python coleta/gui-1/importar.py
python coleta/gui-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py gui-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

