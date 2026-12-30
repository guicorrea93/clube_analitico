# Campeonato Cingalês (1ª divisão do Sri Lanka) — coleta de dados

Gerado por `python coleta/sri-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/sri-1/pacote/`.

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões inteira da RSSSF
(`srilankachamp.html`, "Number of Titles (35)", atualizada em 11/08/2026), de 1985 a 2021/22. A Colombo Football League
(1985 a 1988) conta como 1ª divisão, como na RSSSF e na Wikipédia. Os nomes da liga: Colombo Football League (1985 a
1988), Bristol League / Super League (1989 a 1998/99), Premier League (1999/00 a 2008/09), Champions League (2009/10 a
2018/19) e Super League (2021). Títulos: Saunders SC 12, Ratnam SC 5, Renown SC (Colombo) 4, Colombo FC 3, Negombo Youth SC 2, Blue Star SC 2, Defenders FC 2, Old Bens SC 1, Pettah United SC 1, Don Bosco SC (Negombo) 1, Blue Eagles SC (Colombo) 1, Solid SC 1.

Decisões do Guilherme (23/12/2026): (1) a Super League de 2026, em andamento, fica fora (entra quando acabar); (2)
rótulos: o ano civil nas cinco temporadas de um ano só (2002, 2007, 2008, 2009 e 2021), com o rótulo da RSSSF na
observação; nas outras, o rótulo da lista ("2003", "2013", "2015"); (3) 1988: Old Bens campeão (a final de 04/03/1989),
com a nota do York SC ("other sources report York SC as champions"); (4) o Champions of Champions fica fora (copa).

O que há em cada período:
- só o campeão: 1986, 1987, 1990, 1992 a 1995, 1997 e 1999/00; o campeão e o vice: 1991;
- só a tabela: 1985 (sem os gols, 2 pontos por vitória) e 2011/12 (os 132 jogos vêm do ogol);
- tabela parcial e jogos parciais: 1996 (o topo da tabela e 18 jogos), 2000/01 (a tabela e 44 jogos), 2001/02 (parte da
  tabela e 22 jogos), 2002 (o topo da tabela e 85 jogos) e 2003 (a tabela só com parte dos números e 137 de 210 jogos);
  as tabelas parciais estão digitadas em `explicacoes.MANUAL`;
- tabela e todos os jogos: 2004/05, 2005/06 e 2006/07 (o Segment A; em 2005/06 faltam 8 jogos sem o placar), 2010/11,
  2014/15, 2017/18, 2018/19 e 2021;
- em fases (`parte2.py`): 1988 (dois grupos e a final), 1989 (dois grupos em tabela de confrontos, semifinais e final),
  1997/98 (dois grupos e o quadrangular final), 1998/99 (a liga, semifinais e final), 2007, 2008 e 2009 (dois grupos,
  semifinais e final), 2013 (dois grupos de 10, quartas, semifinais e final), 2015 e 2016/17 (dois grupos e o Super 8).

**Fora do pacote:** os anos não disputados (2019/20, 2020/21, 2022/23 a 2024/25); a I-League de 2025 (torneio de
convite); a Champions League desde 2021/22 (a 2ª divisão); o Segment B de 2005/06 e 2006/07 (a 2ª divisão); o Champions
of Champions (2003/04, 2005/06, 2006/07, 2011/12); as copas (FA Cup e outras); as ligas regionais (a Colombo City
League de antes de 1985, a liga de Kandy); a Super League de 2026 (em andamento).

**Fontes:** RSSSF (`data/coleta/sri-1/rsssf/`, pasta `tabless/`: a lista de campeões, as 27 páginas de temporada que ela
liga e a lista de datas de fundação dos clubes, `srilankafound.html`); a temporada de cada página vem do rótulo da lista
("1988/89" é a de 1989; "2003/04" é a de 2003; "2012/13" é a de 2013; "2015/16" é a de 2015; ver `ler_rsssf.ARQUIVO`);
ogol (competição "liga-sri-lanka": jogos só em 2010/11, 2011/12, 2017/18, 2018/19 e 2021, com os rótulos deslocados,
"2011" = 2010/11, "2018" = 2017/18; `fontes.OGOL_EDICAO`; `data/coleta/sri-1/ogol/` e `data/cache/ogol-sri-1/`);
Wikipédia em inglês (o artigo "Sri Lanka Champions League", com a lista de campeões, os vices e os artilheiros; o
"Sri Lanka Super League"; as temporadas, com a tabela em 2010/11, 2011/12, 2013, 2014/15, 2015, 2016/17, 2017/18, 2018/19 e 2021, a matriz em
2016/17 e 2021 e as caixas de jogo de 2021; os artigos dos clubes em `data/coleta/sri-1/wikipedia/clubes/`).

**Clubes:** 50, todos do Sri Lanka (país novo: SRI, o código da FIFA). Nome atual sem o patrocínio. Identidade pela
regra D-29 a (motivos no `coleta/sri-1/clubes_sri.py`): Defenders FC = Army SC (renomeado em 2018/19; a RSSSF soma os dois
títulos); Blue Eagles SC = Air Force SC (2021; o "Sri Lanka SC" do ogol); Navy Sea Hawks FC = Navy SC; Sri Lanka Police
SC = Police SC; Civil Security SC = Nandimithra SC (2016/17); Matara City SC = Matara SC; Old Bens SC = Old
Benedictans; Ratnam SC = Ratnams. Dois York SC: o de Colombo (a Colombo Football League de 1985 a 1989) e o de Kandy (de
1996 em diante). Levam a cidade entre parênteses os nomes que já existem no banco ou em outro pacote: Renown, Don Bosco,
Victory, Red Star, Crystal Palace, Blue Eagles e Municipal.

**Regras:** placar oficial (o jogo dado com o placar dado e o de campo na observação; o 1989 Saunders 3-3 Ratnam e o
2003 Jupiter x Saunders dados sem o placar, com o vencedor); os jogos abandonados e jogados de novo ("abd") ficam fora, com
a nota; os jogos sem placar ("-", "bt", "lt", "drw", "ppd") ficam fora, na observação; os anulados de quem foi excluído
(Don Bosco 2015, Super Sun 2018/19) ficam fora. Regras comuns (30/12/2026, importar.regras_comuns): o dia com "?" da
RSSSF ("[Jul 14?]") fica, com "data incerta (a página: 14/07?)" (D-246); o jogo da rodada de vários dias ("[Aug 16,17]",
"[Aug 8-11]") fica sem data, com "data entre 16 e 17/08 (a página dá só o intervalo)" (D-228; nenhuma fonte independente
dá o dia); o jogo abandonado e completado depois do minuto em que parou ("[remaining 55']") é um jogo só, com a data do
início e "suspenso em ... e completado em ..." (D-259). Os jogos só com o mês ou com outra data incerta ("[Nov]",
"[dates unknown]", "[Aug 15 (Aug 20?)]") ficam sem a data, com o texto da RSSSF na observação. O mando: o da lista da RSSSF (às vezes o mesmo clube na frente nos dois
jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, os finalistas, os
eliminados no mata-mata e os outros pela primeira fase (o Super 8 em 2015 e 2016/17), pela fase alcançada (D-02, D-263)
e, entre os eliminados na mesma fase, pelos pontos da primeira fase (por jogo só com grupos de tamanhos diferentes: 1988,
1989 e 2015; D-247), o saldo e os gols pró. Pontos por vitória: 2 em 1985; 3
nas outras. Artilheiro: o publicado pela RSSSF ou pela Wikipédia (`explicacoes.ARTILHEIRO`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com todos os jogos, menos 2011/12,
com os jogos do ogol); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol (2010/11, 2017/18,
2018/19 e 2021) e contra a matriz e as caixas de jogo da Wikipédia (2016/17 e 2021).

**Edições sem jogos:** 11 (1985, 1986, 1987, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1999/00).

**Resumo:** 2152 jogos, 140 gols com autor (de 1998/99 a 2017/18 só nos jogos com os autores na RSSSF; em 2021 pelas
caixas de jogo da Wikipédia); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Esperados | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|---|
| 1985 | 17 | 0 | 136 | 0 | 0 | nenhuma | Saunders SC | York SC (Colombo) |
| 1986 |  | 0 |  | 0 | 0 | nenhuma | Saunders SC | — |
| 1987 |  | 0 |  | 0 | 0 | nenhuma | Saunders SC | — |
| 1988 | 13 | 1 |  | 2 | 0 | RSSSF | Old Bens SC | Saunders SC |
| 1989 | 9 | 19 | 19 | 74 | 0 | RSSSF | Saunders SC | Renown SC (Colombo) |
| 1990 |  | 0 |  | 0 | 0 | nenhuma | Renown SC (Colombo) | — |
| 1991 |  | 0 |  | 0 | 0 | nenhuma | Saunders SC | Ratnam SC |
| 1992 |  | 0 |  | 0 | 0 | nenhuma | Saunders SC | — |
| 1993 |  | 0 |  | 0 | 0 | nenhuma | Renown SC (Colombo) | — |
| 1994 |  | 0 |  | 0 | 0 | nenhuma | Renown SC (Colombo) | — |
| 1995 |  | 0 |  | 0 | 0 | nenhuma | Pettah United SC | — |
| 1996 |  | 18 |  | 40 | 0 | RSSSF | Saunders SC | — |
| 1997 |  | 0 |  | 0 | 0 | nenhuma | Saunders SC | — |
| 1997/98 | 11 | 4 |  | 10 | 0 | RSSSF | Ratnam SC | Saunders SC |
| 1998/99 | 20 | 26 |  | 84 | 2 | RSSSF | Saunders SC | Ratnam SC |
| 1999/00 |  | 0 |  | 0 | 0 | nenhuma | Ratnam SC | — |
| 2000/01 | 22 | 44 | 231 | 169 | 0 | RSSSF | Saunders SC | Negombo Youth SC |
| 2001/02 | 14 | 22 | 91 | 76 | 0 | RSSSF | Saunders SC | Negombo Youth SC |
| 2002 |  | 85 | 182 | 213 | 0 | RSSSF | Negombo Youth SC | Sri Lanka Police SC |
| 2003 | 15 | 137 | 210 | 356 | 0 | RSSSF | Blue Star SC | Ratnam SC |
| 2004/05 | 16 | 240 | 240 | 697 | 0 | RSSSF | Saunders SC | Ratnam SC |
| 2005/06 | 10 | 82 | 90 | 236 | 0 | RSSSF | Negombo Youth SC | Ratnam SC |
| 2006/07 | 9 | 72 | 72 | 215 | 0 | RSSSF | Ratnam SC | Blue Star SC |
| 2007 | 12 | 63 | 63 | 184 | 7 | RSSSF | Ratnam SC | Saunders SC |
| 2008 | 12 | 63 | 63 | 181 | 10 | RSSSF | Defenders FC | Ratnam SC |
| 2009 | 12 | 63 | 63 | 219 | 5 | RSSSF | Renown SC (Colombo) | Blue Eagles SC (Colombo) |
| 2010/11 | 12 | 132 | 132 | 382 | 0 | RSSSF | Don Bosco SC (Negombo) | Defenders FC |
| 2011/12 | 12 | 132 | 132 | 301 | 0 | ogol | Ratnam SC | Defenders FC |
| 2013 | 20 | 184 | 184 | 526 | 17 | RSSSF | Blue Eagles SC (Colombo) | Renown SC (Colombo) |
| 2014/15 | 21 | 203 | 203 | 594 | 0 | RSSSF | Solid SC | Colombo FC |
| 2015 | 21 | 128 | 128 | 392 | 0 | RSSSF | Colombo FC | Renown SC (Colombo) |
| 2016/17 | 18 | 100 | 100 | 333 | 0 | RSSSF | Colombo FC | Renown SC (Colombo) |
| 2017/18 | 18 | 153 | 153 | 479 | 1 | RSSSF | Colombo FC | Renown SC (Colombo) |
| 2018/19 | 17 | 136 | 136 | 439 | 0 | RSSSF | Defenders FC | Colombo FC |
| 2021 | 10 | 45 | 45 | 137 | 98 | RSSSF | Blue Star SC | Navy Sea Hawks FC |

## Conferência e observações, edição a edição

### 1985

- Formato: pontos corridos, 17 clubes, turno único (só a tabela).
- Jogos: nenhuma.
- a Colombo Football League (a 1ª divisão de fato, como na RSSSF e na Wikipédia), 17 clubes em turno único; a RSSSF só dá a tabela final, sem os gols (2 pontos por vitória); o York SC vice é o de Colombo (clubes_sri.py).
- Diferenças: 0 jogos para 136 esperados.

### 1986

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Colombo League"; a Wikipédia também).

### 1987

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Colombo League"; a Wikipédia também).

### 1988

- Formato: primeira fase (2 grupos de 7/6 clubes); final.
- Jogos: RSSSF.
- a Division 1 da Colombo Football League em dois grupos (A com 7 clubes, B com 6, turno único) e a final, jogada em 04/03/1989 ("season is 1988 but finished late"); as semifinais não são conhecidas; a RSSSF dá o título ao Old Bens ("Old Bens SC champions 1988. NB: other sources report York SC as champions but they must have lost to Saunders in the semifinals"), decisão do Guilherme de 23/12/2026; a classificação depois dos dois finalistas segue a posição no grupo e os pontos.
- a RSSSF anota na tabela do grupo B "total GD +4; presumably error at CTB" (os gols pró passam os contra em 4); ficam os números da RSSSF.
- Primeira fase, Grupo A: a RSSSF não tem todos os jogos; a tabela é a publicada.
- Primeira fase, Grupo B: a RSSSF não tem todos os jogos; a tabela é a publicada.

### 1989

- Formato: primeira fase (2 grupos de 5/4 clubes); semifinais; final.
- Jogos: RSSSF.
- a Super League de 1989, organizada pela Colombo Football League (a página da RSSSF se chama "1988/89"): dois grupos ("Pool A" com 5 clubes e "Pool B" com 4, turno único, em tabela de confrontos: sem data e sem o mando, o mandante é só o clube da linha), semifinais e final (21/05/1989, Sugathadasa Stadium); na semifinal Saunders 3-3 Ratnam o jogo foi dado ao Saunders ("Ratnam refused to (continue?) play").

### 1990

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF: "Super League"; a página de 1990/91 diz "Renown SC (defending champions)").

### 1991

- Formato: pontos corridos (sem a tabela: só o campeão e o vice).
- Jogos: nenhuma.
- a RSSSF (página "1990/91", "Bristol League 1991") só dá o campeão, o vice (Ratnams) e o 6º lugar do Renown ("defending champions").

### 1992

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF; a Wikipédia também).

### 1993

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF; a Wikipédia também).

### 1994

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF; a Wikipédia também).

### 1995

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF; a Wikipédia também).

### 1996

- Formato: pontos corridos e semifinais (só o topo da tabela e 18 jogos).
- Jogos: RSSSF.
- a Bristol League, Division 1: a RSSSF só tem o topo da tabela pouco antes do fim ("Top of Table (just before end of season)": o Police com 16 jogos, 12-2-2 e 38 pontos, "qualified for semifinals"; Saunders e Jupiter sem os números), 18 jogos de agosto ("Known results [Aug 1996]") e a nota "[Saunders won the title]"; as semifinais e a final não são conhecidas; na classificação, só o campeão.

### 1997

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista de campeões da RSSSF; a Wikipédia também); a lista tem também a 1997/98 (Ratnams); a página da RSSSF de 1997 (srilanka97, que a lista não liga) dá o topo da tabela (Saunders 46, Ratnams 45, Renown 42 e Police 42, com um jogo a fazer), as semifinais, a final de 01/03 ("Saunders SC bt Renown SC") e os rebaixados ("Relegated: Super Beach SC, Sunny Mount SC, Colpetty United SC, Pelicans SC"): ainda não entram na edição (dariam o vice, e a página só foi achada em 30/12/2026).

### 1997/98

- Formato: primeira fase (2 grupos de 9/2 clubes); semifinais; final.
- Jogos: RSSSF.
- a Bristol League em dois grupos (A com 9 clubes, turno único; do grupo B a RSSSF só dá os dois primeiros, Renown e Air Force) e o quadrangular final ("Championship Playoff of Final Four"): semifinais em 01/08/1998 e final em 09/08/1998 (Ratnams 0-0 Saunders, 3-0 nos pênaltis); a RSSSF põe "Renown SC (Kandy)" na semifinal, mas o Renown é de Colombo (a lista de campeões: "Renown SC (Colombo)").
- Primeira fase, Grupo A: a RSSSF não tem todos os jogos; a tabela é a publicada.
- correção na página da RSSSF: final de 1997/98: a linha "Ratnams SC (Colombo) won 3-0 on penalties", embaixo do 0-0, vira a nota "[3-0 pen]" do jogo (só a forma: o leitor lia a linha como outro jogo).

### 1998/99

- Formato: Primeira fase (20 clubes); semifinais; final.
- Jogos: RSSSF.
- a Bristol League em turno único com 20 clubes (o norte, sob controle dos separatistas tâmeis, não jogou), semifinais dos 4 primeiros (07/12/1999, Sugathadasa Stadium) e final (11/12/1999); a RSSSF tem uns 30 jogos da fase de liga ("[others unknown]"; "[some results have been appealed against]").
- a tabela da RSSSF não fecha: "8 more wins than losses; 12 more goals conceded than scored (Java Lane's goal record must be wrong)" (o Java Lane, 3-13-3 e 15-58, tem "[?? - cf. Hyline]": os gols repetem os do Hyline); ficam os números da RSSSF; dos jogos da fase de liga a RSSSF só tem uns 30 ("[others unknown]").
- Primeira fase: a RSSSF não tem todos os jogos; a tabela é a publicada.
- 8 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).

### 1999/00

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF (página "1999/2000", "Premier League") só dá o campeão e o 3º ("Champions: Ratnams; Second: unknown; Third: Jupiter").

### 2000/01

- Formato: pontos corridos, 22 clubes, turno único (jogos incompletos).
- Jogos: RSSSF.
- 22 clubes em turno único; a RSSSF dá a tabela final ("Source for final table: AFC Media Guide") e uns 50 jogos, a maioria sem a data certa; a liga de 2001/02 ficou com 16 clubes (os 14 primeiros e os dois promovidos, Victory e Premil): os 8 últimos estão na 2ª divisão de 2001/02 da RSSSF e ficam rebaixados.
- jogo fora dos jogos (abandonado): Saunders SC "abd" Ratnam SC (2001-01-27) [abd at 1-0 in 65' after Ratnams players attacked the referee].
- Diferenças: 44 jogos para 231 esperados.

### 2001/02

- Formato: pontos corridos, 14 clubes, turno único (jogos incompletos) (tabela final parcial).
- Jogos: RSSSF.
- a liga ficou com 14 clubes em turno único depois da exclusão do Wanathamulla Youth e da desistência do Premil; a RSSSF dá só parte da tabela final (os números completos só do Saunders) e uns 40 jogos; o Cooray e o Ratnam foram ao playoff do rebaixamento (o Ratnam ficou).
- jogo fora dos jogos (sem placar): Jupiters SC "-" Cooray SC (dates unknown) [to be ruled on, probably Jupiter win].
- 8 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos.
- 2 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 1 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Diferenças: 22 jogos para 91 esperados.

### 2002

- Formato: pontos corridos, 14 clubes, turno e returno (só o topo da tabela e parte dos jogos).
- Jogos: RSSSF.
- rótulo da lista de campeões da RSSSF: "2002/03".
- a "Premier League" de 2002 (a página e a lista de campeões da RSSSF dizem "2002/03"; rótulo "2002", o ano civil, decisão do Guilherme de 23/12/2026), 14 clubes em turno e returno, de julho de 2002 a março de 2003; a RSSSF só dá o topo da tabela final (Negombo Youth 26 18 3 5 57; Police 51 pontos, "(41?)") e os números do Pettah United (26 2 12 12, 18 pontos), além de tabelas do meio do campeonato; o primeiro título de um clube de fora de Colombo; na classificação, só os dois primeiros.
- jogo fora dos jogos (vitória do mandante sem o placar): Renown SC (Colombo) "bt" Navy Sea Hawks FC (2002-07-06).
- jogo fora dos jogos (vitória do visitante sem o placar): Saunders SC "lt" Negombo Youth SC (Jul 14?).
- jogo fora dos jogos (vitória do mandante sem o placar): Sri Lanka Police SC "bt" Victory SC (Colombo).
- jogo fora dos jogos (vitória do mandante sem o placar): Saunders SC "bt" Navy Sea Hawks FC.
- jogo fora dos jogos (vitória do mandante sem o placar): Saunders SC "bt" Old Bens SC (Aug 17,18).
- jogo fora dos jogos (abandonado): Saunders SC "abd" Pettah United SC (Oct 7?) [abd in 84' due to heavy rain].
- jogo fora dos jogos (abandonado): Negombo Youth SC "abd" Victory SC (Colombo) (2002-12-04) [abd at 1-1 in 45' due to rain].
- jogo fora dos jogos (abandonado): Victory SC (Colombo) "abd" Navy Sea Hawks FC (Dec ?).
- jogo fora dos jogos (vitória do visitante sem o placar): Blue Eagles SC (Colombo) "lt" Negombo Youth SC (2003-01-04).
- jogo fora dos jogos (vitória do visitante sem o placar): Negombo Youth SC "lt" Sri Lanka Police SC (2003-02-09).
- jogo fora dos jogos (vitória do mandante sem o placar): Java Lane SC "bt" Negombo Youth SC (2003-03-08).
- 5 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos.
- 8 jogo(s) adiados ("ppd") na lista da RSSSF; os que foram jogados depois aparecem mais adiante.
- Blue Eagles SC (Colombo) 1-0 Sri Lanka Police SC, fora dos jogos: a lista "[Dec ?]" do fim da página dá "Police 1-0 Air Force" e, oito linhas depois, "Air Force 1-0 Police"; o primeiro encontro foi o Air Force 2-1 Police da 6ª rodada, e o segundo (adiado em setembro, "Police ppd Air Force") é o Police 1-0 Air Force; o "Air Force 1-0 Police" é a mesma partida com os lados trocados e fica de fora.
- Negombo Youth SC 2-0 Navy Sea Hawks FC, fora dos jogos: na lista "[Oct 7?]" a RSSSF dá "Negombo Y. 2-0 Navy" e, quatro linhas depois, "Navy 2-0 Negombo Youth" (o mesmo 2-0, com o vencedor trocado), e em 28/10 ainda "Negombo Y. 1-0 Navy": seriam três jogos do par num turno e returno; os dois 2-0 ficam de fora (um deles está errado, e a página não diz qual) e fica o 1-0.
- a lista "[Dec ?]" do fim da página (depois do "Top of table: 1.Negombo Youth 16 12 2 2 38") repete jogos já listados com a data ("Negombo Y. 2-1 Renown", "Java Lane 3-3 Saunders", "Army 3-1 Old Bens", "Navy 1-1 Saunders", "Ratnams 5-1 Old Bens", "Java Lane 1-0 Air Force", "Air Force 1-0 Victory", "Blue Star 0-0 Java Lane"): o jogo do mesmo par com o mesmo placar fica uma vez só, o de antes; os outros jogos da lista entram, sem a data.
- 38 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 10 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Diferenças: 85 jogos para 182 esperados.

### 2003

- Formato: pontos corridos, 15 clubes, turno e returno (jogos incompletos) (tabela final parcial).
- Jogos: RSSSF.
- o "Dialog Premier League" 2003 (a página da RSSSF se chama "2003/04"; a lista, "2003"), 15 clubes em turno e returno (o Pettah United desistiu antes do início, por falta de dinheiro), de junho a dezembro de 2003; a RSSSF lista as 28 rodadas, mas 69 jogos sem o placar ("-") e 2 só com o empate ("drw"); alguns placares são deduzidos por ela ("[inferred]"), e entram com a nota; a tabela final só com a linha do campeão completa; do 10º ao 13º lugar a RSSSF não dá a ordem (Java Lane, Old Bens, Renown e Victory, nessa ordem na classificação); a RSSSF dá Matara e Hyline "Relegated", mas o Matara jogou a 1ª divisão de 2004/05 e fica sem a marca; o Hyline rebaixado.
- jogo fora dos jogos (empate sem o placar): Blue Eagles SC (Colombo) "drw" Blue Star SC (Nov 1,2).
- jogo fora dos jogos (empate sem o placar): Ratnam SC "drw" Saunders SC (later; last match).
- 69 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos.
- 8 jogo(s) adiados ("ppd") na lista da RSSSF; os que foram jogados depois aparecem mais adiante.
- 6 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 56 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Diferenças: 137 jogos para 210 esperados.
- Artilheiro: M.A.M. Farzeen (Blue Star SC), 19.

### 2004/05

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: RSSSF.
- o "Kit Premier League" 2004/05, 16 clubes em turno e returno (240 jogos); os 6 últimos foram para o Segment B de 2005/06.
- jogo fora dos jogos (abandonado): Victory SC (Colombo) "abd" Renown SC (Colombo) (2004-11-24) [abandoned due to rain].
- 2 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).

### 2005/06

- Formato: pontos corridos, 10 clubes, turno e returno (jogos incompletos).
- Jogos: RSSSF.
- só o Segment A (os 10 primeiros de 2004/05, turno e returno); o Segment B era a 2ª divisão; os 3 primeiros foram ao Champions of Champions (fora do escopo); alguns jogos só com o vencedor ou o empate, sem o placar ("bt", "drw"), ficam de fora, na observação.
- jogo fora dos jogos (abandonado): Sri Lanka Police SC "abd" Ratnam SC (2005-09-25) [abandoned at 1-0?].
- jogo fora dos jogos (vitória do mandante sem o placar): Jupiters SC "bt" Blue Star SC (dates?; inferred) [by 2 goals?].
- jogo fora dos jogos (empate sem o placar): Java Lane SC "drw" Defenders FC (dates?; inferred).
- jogo fora dos jogos (vitória do mandante sem o placar): Defenders FC "bt" Renown SC (Colombo) (Aug 12-14?; inferred; Round 4 [Aug 12-14?; inferred]) [by 2 goals?].
- jogo fora dos jogos (empate sem o placar): Java Lane SC "drw" Jupiters SC (Aug 12-14?; inferred; Round 4 [Aug 12-14?; inferred]).
- jogo fora dos jogos (vitória do mandante sem o placar): Blue Star SC "bt" Negombo Youth SC (Aug 12-14?; inferred; Round 4 [Aug 12-14?; inferred]) [by 1 goal?].
- jogo fora dos jogos (empate sem o placar): Saunders SC "drw" Renown SC (Colombo) (Aug 19-21?; inferred; Round 5 [Aug 19-21?; inferred]).
- jogo fora dos jogos (empate sem o placar): Jupiters SC "drw" Defenders FC (Aug 19-21?; inferred; Round 5 [Aug 19-21?; inferred]).
- jogo fora dos jogos (vitória do mandante sem o placar): Negombo Youth SC "bt" Java Lane SC (Aug 19-21?; inferred; Round 5 [Aug 19-21?; inferred]) [by 2 goals?].
- 23 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Diferenças: 82 jogos para 90 esperados.

### 2006/07

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- só o Segment A (9 clubes em turno e returno; o Navy desistiu e foi para o Segment B de 2007); os rebaixamentos não valeram ("Relegations not effective due to extension first and second level").
- a RSSSF dá entre colchetes o saldo de gols da federação, diferente em 4 clubes (Blue Star "[26-21?]", Negombo Youth "[36-19?]", Saunders "[23-16?]", Army "[23-23?]"); fica o número principal, que fecha com os 72 jogos.
- jogo fora dos jogos (abandonado): Ratnam SC "abd" Blue Star SC (2006-10-22).
- 7 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 1 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Artilheiro: Kasun Jayasuriya (Ratnam SC), 24.

### 2007

- Formato: primeira fase (2 grupos de 6/6 clubes); semifinais; final.
- Jogos: RSSSF.
- o "Kit Premier League" 2007 (a página da RSSSF se chama "2007/08"; a lista de campeões, "2007/08"; rótulo "2007", o ano civil da liga, decisão do Guilherme de 23/12/2026): o Segment A em dois grupos de 6 (turno e returno), semifinais dos dois primeiros de cada grupo e final (07/11/2007).
- jogo fora dos jogos (abandonado): York SC (Kandy) "abd" Ratnam SC (2007-09-09) [abandoned at 1-0 in 10' due to rain].
- 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- Artilheiro: Kasun Jayasuriya (Ratnam SC), 12.

### 2008

- Formato: primeira fase (2 grupos de 6/6 clubes); semifinais; final.
- Jogos: RSSSF.
- o "Dialog Premier League" 2008 (a página da RSSSF se chama "2008/09"; rótulo "2008", decisão do Guilherme de 23/12/2026): o Segment A em dois grupos de 6 (turno e returno; o Pelicans no lugar do Navy, que desistiu pela situação de segurança do país), semifinais e final (16/12/2008).
- jogo fora dos jogos (abandonado): Ratnam SC "abd" Java Lane SC (2008-10-11) [abandoned at 1-0 due to bad weather].
- jogo fora dos jogos (abandonado): Saunders SC "abd" Ratnam SC (2008-11-15) [abandoned at 0-0 in 43' due to crowd trouble].
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 7 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228).
- Artilheiro: Kasun Jayasuriya (Renown SC (Colombo)), 13.

### 2009

- Formato: primeira fase (2 grupos de 6/6 clubes); semifinais; final.
- Jogos: RSSSF.
- a Dialog Champions League 2009 (a página da RSSSF e a lista de campeões dizem "2009/10"; rótulo "2009", decisão do Guilherme de 23/12/2026): dois grupos de 6 (turno e returno), semifinais e final; a final de 22/11 foi abandonada aos 73' com 1-0 para o Renown, pela chuva, e repetida em 27/11 (2-2, 3-1 nos pênaltis, sem prorrogação).
- jogo fora dos jogos (abandonado): Renown SC (Colombo) "abd" Blue Eagles SC (Colombo) (2009-11-22) [abandoned at 1-0 in 73' due to heavy rain].
- 9 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- Artilheiro: Mohamed Fazal (Renown SC (Colombo)), 14.

### 2010/11

- Formato: pontos corridos, 12 clubes, turno e returno.
- Jogos: RSSSF.
- 12 clubes em turno e returno; a RSSSF dá a tabela final duas vezes, com os gols do New Young's e do Blue Star diferentes: fica a segunda, a do fim da página, que fecha com os jogos.
- a RSSSF dá a tabela final duas vezes: a primeira, do começo da página, com o New Young's 40-34 e o Blue Star 21-18, e a segunda, do fim, com 43-38 e 25-21; a diferença é o Blue Star 4-5 New Young's da 22ª rodada (a primeira tabela corresponde a um 0-2, o placar do ogol); fica a segunda, que fecha com os 132 jogos e é igual à da Wikipédia; o ogol dá outro placar em mais 4 jogos (Police 6-1 New Young's: 6-0; New Young's 0-2 Kalutara Park: 1-2; Jupiters 2-5 Ratnam e Saunders 1-2 Police: o vencedor trocado), e a tabela da RSSSF e a da Wikipédia confirmam a RSSSF; o ogol grava a data um dia antes em 112 jogos (e a data da rodada programada em outros 17); fica a da RSSSF.
- jogo fora dos jogos (abandonado): Renown SC (Colombo) "abd" Defenders FC (2010-11-20) [abandoned at 1-0 in 70' due to rain].
- jogo fora dos jogos (abandonado): Sri Lanka Police SC "abd" Blue Eagles SC (Colombo) (2010-11-20) [abandoned at 3-0 in 67' due to rain].
- jogo fora dos jogos (abandonado): Saunders SC "abd" Java Lane SC (2010-11-20) [abandoned at 1-0 in 65' due to rain].
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- ogol: 132 jogos; 124 placares iguais, 5 diferentes, 0 com o mando trocado, 3 jogos da RSSSF sem par no ogol; 129 datas diferentes.
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Diferenças: 2010-09-05 Sri Lanka Police SC 6-1 New Young's FC (ogol 6-0); 2010-12-30 New Young's FC 0-2 Kalutara Park SC (ogol 1-2); None Blue Star SC 4-5 New Young's FC (ogol 0-2); 2010-12-18 Jupiters SC 2-5 Ratnam SC (ogol 5-2); 2010-12-21 Saunders SC 1-2 Sri Lanka Police SC (ogol 2-1).

### 2011/12

- Formato: pontos corridos, 12 clubes, turno e returno.
- Jogos: ogol.
- 12 clubes em turno e returno; a RSSSF só dá a tabela final, e os 132 jogos vêm do ogol (edição "2012"; o Champions of Champions de março de 2012, na mesma edição do ogol, fica de fora); os 4 primeiros foram ao Champions of Champions.
- os 132 jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 2 clubes: Air Force 6-10-6 e 22-24 (RSSSF 7-10-5 e 24-20) e New Young's 4-8-10 e 26-40 (3-8-11 e 22-42); a diferença bate com um New Young's x Air Force de 16/10/2011 que o ogol dá 4-1 e teria sido 0-3 (um jogo dado?), mas nenhuma fonte diz (o Sunday Times de 16 e 23/10/2011 não tem o jogo); ficam os jogos do ogol e a tabela da RSSSF na classificação; o Navy x Don Bosco de 14/01/2012 (o ogol dá 1-0) foi dado ao Navy (Sunday Times de 15/01/2012) e entra com o 3-0, que fecha a tabela dos dois.
- Navy Sea Hawks FC x Don Bosco SC (Negombo): corrigido: o jogo de 14/01/2012 em Welisara foi abandonado aos 35' com 1-0 para o Navy (os jogadores do Don Bosco saíram de campo depois de um cartão vermelho) e a vitória foi dada ao Navy (Sunday Times de 15/01/2012, "Army, Blue Star victorious, Navy awarded win": "the match official awarded the win to the hosts"); o ogol dá o 1-0 de campo; o placar dado 3-0 é o que fecha a tabela da RSSSF (Navy 31-12, Don Bosco 27-20).
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela, Blue Eagles SC (Colombo): RSSSF {'jogos': 22, 'vitorias': 7, 'empates': 10, 'derrotas': 5, 'gols_pro': 24, 'gols_contra': 20}, jogos {'jogos': 22, 'vitorias': 6, 'empates': 10, 'derrotas': 6, 'gols_pro': 22, 'gols_contra': 24}; tabela, New Young's FC: RSSSF {'jogos': 22, 'vitorias': 3, 'empates': 8, 'derrotas': 11, 'gols_pro': 22, 'gols_contra': 42}, jogos {'jogos': 22, 'vitorias': 4, 'empates': 8, 'derrotas': 10, 'gols_pro': 26, 'gols_contra': 40}.

### 2013

- Formato: primeira fase (2 grupos de 10/10 clubes); quartas de final; semifinais; final.
- Jogos: RSSSF.
- a Dialog Champions League 2013 (a página da RSSSF se chama "2012/13"; a Wikipédia, "2013–14"; rótulo "2013", o da lista): a FFSL não fez a liga de 2012/13 e aumentou a 1ª divisão para 20 clubes em dois grupos de 10 (turno e returno); os 4 primeiros de cada grupo nas quartas de final; no grupo A os jogos que faltavam não foram jogados ("remaining (abandoned) matches apparently not played due to irrelevance").
- a tabela da Wikipédia ("2013–14 Sri Lanka Football Premier League") é diferente da RSSSF em 12 dos 20 clubes (Colombo 11-4-3, Army 11-4-3, Don Bosco 10-3-5...); a da RSSSF fecha com os 184 jogos dela, e fica; a lista de campeões da Wikipédia dá o Ratnam como vice, mas a final foi Renown 0-1 Air Force (22/12/2013, RSSSF): o vice é o Renown.
- jogo fora dos jogos (abandonado): Super Sun SC "abd" Negombo Youth SC (2013-05-29).
- jogo fora dos jogos (abandonado): Matara City SC "abd" Negombo Youth SC (2013-11-03) [abandoned in 18' due to waterlogged pitch].
- jogo fora dos jogos (abandonado): Saunders SC "abd" Java Lane SC (2013-11-23) [abandoned in 66' due to darkness].
- 1 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Primeira fase Grupo A, Colombo FC: (18, 12, 4, 2, 50, 12) x (18, 11, 4, 3, 48, 14); tabela RSSSF x Wikipédia, Primeira fase Grupo A, Saunders SC: (16, 5, 6, 5, 14, 11) x (16, 6, 6, 4, 15, 10); tabela RSSSF x Wikipédia, Primeira fase Grupo A, Negombo Youth SC: (17, 1, 7, 9, 13, 33) x (17, 1, 7, 9, 14, 32); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Defenders FC: (18, 12, 4, 2, 47, 14) x (18, 11, 4, 3, 45, 16); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Renown SC (Colombo): (18, 10, 5, 3, 33, 23) x (18, 9, 5, 4, 32, 24); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Solid SC: (18, 9, 5, 4, 31, 20) x (18, 8, 6, 4, 30, 19); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Don Bosco SC (Negombo): (18, 8, 4, 6, 30, 20) x (18, 10, 3, 5, 32, 17); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Upcountry Lions SC: (18, 6, 4, 8, 26, 35) x (18, 6, 5, 7, 27, 33); tabela RSSSF x Wikipédia, Primeira fase Grupo B, New Young's FC: (18, 5, 3, 10, 24, 31) x (18, 4, 4, 10, 23, 32); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Kalutara Park SC: (18, 4, 5, 9, 20, 30) x (18, 5, 5, 8, 20, 29); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Pelicans SC: (18, 4, 5, 9, 22, 34) x (18, 3, 5, 10, 20, 35); tabela RSSSF x Wikipédia, Primeira fase Grupo B, Sri Lanka Police SC: (18, 3, 4, 11, 20, 38) x (18, 4, 4, 10, 20, 36); vice RSSSF x Wikipédia: Renown SC (Colombo) x Ratnam SC.

### 2014/15

- Formato: pontos corridos, 21 clubes, turno único.
- Jogos: RSSSF.
- 21 clubes em turno único (o Ratnam desistiu antes do início, "withdrew for financial reasons"); alguns jogos não foram jogados ("-"); ninguém caiu ("eventually no clubs were relegated").
- a tabela da Wikipédia conta como jogados os 6 jogos que a RSSSF dá sem placar ("-", não jogados: Kalutara Park x Air Force, Saunders x Super Sun, Army x Upcountry Lions, Pelicans x Colombo, Upcountry Lions x Super Sun e o replay Kalutara Park x New Young's), quase todos como vitória de 3-0, e por isso difere em 9 clubes (Colombo 20 jogos e 48-24; RSSSF 19 e 45-24); a tabela da RSSSF, sem esses jogos, fecha com os 203 jogos dela, e fica.
- jogo fora dos jogos (abandonado): Super Sun SC "abd" Pelicans SC (2014-09-06) [abandoned in 51' due to bad weather].
- jogo fora dos jogos (abandonado): Kalutara Park SC "abd" Saunders SC (2014-12-06) [abandoned in 34' as Kalutara Park coach entered field to "question" the referee].
- jogo fora dos jogos (abandonado): Kalutara Park SC "abd" New Young's FC (2014-12-18) [abandoned at 1-0 in 24'].
- jogo fora dos jogos (sem placar): Kalutara Park SC "-" New Young's FC (2015-02-01) [replay].
- 5 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos.
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 1 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259).
- Wikipédia: 12 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Colombo FC: (19, 13, 3, 3, 45, 24) x (20, 14, 3, 3, 48, 24); tabela RSSSF x Wikipédia, Defenders FC: (19, 12, 3, 4, 72, 16) x (20, 13, 3, 4, 75, 16); tabela RSSSF x Wikipédia, Upcountry Lions SC: (18, 9, 3, 6, 25, 17) x (20, 10, 3, 7, 28, 20); tabela RSSSF x Wikipédia, Blue Eagles SC (Colombo): (19, 7, 8, 4, 21, 16) x (20, 8, 8, 4, 24, 16); tabela RSSSF x Wikipédia, Super Sun SC: (18, 7, 7, 4, 30, 23) x (20, 7, 7, 6, 30, 29); tabela RSSSF x Wikipédia, New Young's FC: (19, 8, 1, 10, 26, 32) x (20, 8, 2, 10, 26, 32); tabela RSSSF x Wikipédia, Pelicans SC: (19, 5, 7, 7, 22, 39) x (20, 5, 7, 8, 22, 42); tabela RSSSF x Wikipédia, Saunders SC: (18, 4, 5, 9, 15, 25) x (20, 6, 5, 9, 21, 25); tabela RSSSF x Wikipédia, Kalutara Park SC: (17, 1, 7, 9, 12, 29) x (20, 1, 8, 11, 12, 35).
- Artilheiro: Mohamed Izzadeen (Defenders FC), 26.

### 2015

- Formato: primeira fase (2 grupos de 11/10 clubes); Super 8 (8 clubes).
- Jogos: RSSSF.
- a Dialog Champions League 2015 (a página da RSSSF se chama "2015/16"; a Wikipédia, "2015–16"; rótulo "2015", o da lista): dois grupos (A com 11 clubes, B com 10 depois da exclusão do Don Bosco, turno único) e o Super 8 dos 4 primeiros de cada grupo (turno único), com os pontos de bônus da primeira fase pela posição no grupo ("[3]" na tabela; ajuste_pontos); o Don Bosco foi desclassificado por escalar jogadores irregulares ("record at exclusion: 4 2 0 2 3-4 6"), e os jogos dele ficam de fora.
- jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Navy Sea Hawks FC (2015-09-06).
- jogo fora dos jogos (não jogado): Super Sun SC "n/p" Don Bosco SC (Negombo) (2015-09-13).
- jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Thihariya Youth SC (2015-09-19).
- jogo fora dos jogos (não jogado): Colombo FC "n/p" Don Bosco SC (Negombo) (2015-09-30).
- jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Java Lane SC (2015-10-03).
- jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Blue Star SC (2015-10-11).
- o Don Bosco foi desclassificado por escalar jogadores irregulares ("disqualified for using ineligible players; record at exclusion: 4 2 0 2 3-4 6"); os 4 jogos dele ficam de fora, como a tabela da RSSSF.
- jogo fora dos jogos (abandonado): Defenders FC "abd" Blue Star SC (2015-11-01) [abandoned at 2-0 at half-time due to heavy rain].
- 7 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259).
- Wikipédia: 19 linhas da tabela iguais às da RSSSF.
- Artilheiro: M.C.M. Rifnaz (Renown SC (Colombo)), 9.

### 2016/17

- Formato: primeira fase (2 grupos de 9/9 clubes); Super 8 (8 clubes).
- Jogos: RSSSF.
- a Dialog Champions League 2016/17: dois grupos de 9 (turno único) e o Super 8 dos 4 primeiros de cada grupo (turno único, sem bônus; "competition interrupted for four months" depois da 1ª rodada); depois da temporada a federação rebaixou só dois clubes, e não quatro.
- a tabela do Super 8 da Wikipédia dá ao Army 25-9 de gols (a RSSSF 25-12, que fecha com os jogos); na matriz da Wikipédia, Saunders 3-2 Super Sun é o placar de campo do jogo dado ao Super Sun ("awarded 0-3; originally 3-2"), Super Sun 0-0 Police (RSSSF 0-1) e Renown 0-2 Blue Star com o mando trocado; fica a RSSSF.
- jogo fora dos jogos (abandonado): Blue Star SC "abd" Colombo FC (2017-02-19) [abandoned at 1-0 at half-time due to torrential rain].
- Wikipédia: 25 linhas da tabela iguais às da RSSSF.
- Matriz da Wikipédia: 88 jogos iguais, 2 com outro placar, 2 com o mando trocado, 0 sem o jogo na RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Super 8, Defenders FC: (7, 4, 1, 2, 25, 12) x (7, 4, 1, 2, 25, 9); matriz da Wikipédia: Saunders SC 3-2 Super Sun SC; RSSSF 0-3; matriz da Wikipédia: Super Sun SC 0-0 Sri Lanka Police SC; RSSSF 0-1; matriz da Wikipédia: Renown SC (Colombo) 0-2 Blue Star SC com o mando trocado (RSSSF Blue Star SC 2-0 Renown SC (Colombo)); matriz da Wikipédia: New Young's FC 0-0 Colombo FC com o mando trocado (RSSSF Colombo FC 0-0 New Young's FC).
- Artilheiro: Job Michael (Renown SC (Colombo)), 18; Mohamed Izzadeen (Defenders FC), 18.

### 2017/18

- Formato: pontos corridos, 18 clubes, turno único.
- Jogos: RSSSF.
- 18 clubes em turno único; artilheiro fora: só a lista do artigo da liga na Wikipédia dá o Job Michael (Renown), 19 gols, sem uma segunda fonte (D-75; procurado no Sunday Times, no Daily FT e no ThePapare).
- a tabela da Wikipédia dá ao Solid 26-18 (RSSSF 26-28) e ao Upcountry Lions 32-51 (RSSSF 36-51); a da RSSSF fecha com os 153 jogos; o ogol tem os 144 jogos jogados com os mesmos placares (os 9 dados ficam de fora da conta), mas grava a data da rodada programada (96 datas diferentes) e o ano 2017 nos 9 jogos de janeiro de 2018; fica a data da RSSSF.
- ogol: 153 jogos; 144 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 96 datas diferentes.
- Wikipédia: 16 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Solid SC: (17, 6, 5, 6, 26, 28) x (17, 6, 5, 6, 26, 18); tabela RSSSF x Wikipédia, Upcountry Lions SC: (17, 6, 2, 9, 36, 51) x (17, 6, 2, 9, 32, 51).

### 2018/19

- Formato: pontos corridos, 17 clubes, turno único.
- Jogos: RSSSF.
- 17 clubes em turno único (o Super Sun foi excluído e os jogos dele anulados); a Army e a Navy com os nomes novos (Defenders FC e Navy Sea Hawks); a reforma da liga deixou na 1ª divisão só os 8 primeiros, o Air Force (como Blue Eagles) e o New Young's: os outros cinco (Matara City, Solid, Java Lane, Pelicans e Saunders) ficam rebaixados, além do Crystal Palace e do Negombo Youth, que caíram na tabela.
- o ogol tem os 136 jogos com os mesmos placares, mas grava a data da rodada programada (97 datas diferentes, até 50 dias); fica a data da RSSSF.
- jogo fora dos jogos (abandonado): Crystal Palace SC (Gampola) "abd" Navy Sea Hawks FC (2018-11-18) [abandoned at 0-2 at half-time].
- jogo fora dos jogos (abandonado): Blue Star SC "abd" Colombo FC (2018-12-02) [abandoned at 1-1 in 75' due to crowd trouble].
- jogo fora dos jogos (não jogado): Saunders SC "n/p" Renown SC (Colombo) (2019-01-05) [no referees].
- o Super Sun foi excluído e todos os resultados dele foram anulados ("excluded; all results annulled", depois de abandonar o jogo contra o Renown na 13ª rodada); os 12 jogos dele ficam de fora, como a tabela da RSSSF (e como Hong Kong 2019/20).
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- 4 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259).
- ogol: 136 jogos; 136 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 97 datas diferentes.
- Wikipédia: 17 linhas da tabela iguais às da RSSSF.

### 2021

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- rótulo da lista de campeões da RSSSF: "2021/22".
- a Super League de 2021 (a lista de campeões da RSSSF diz "2021/22"; rótulo "2021", o ano civil, decisão do Guilherme de 23/12/2026), a primeira edição da liga profissional: 10 clubes em turno único (pela covid), de abril de 2021 a janeiro de 2022 (as rodadas 8 e 9).
- a matriz de resultados da Wikipédia não tem o mando (cada par uma vez, na linha do clube que vem antes na ordem alfabética; todos os jogos em Colombo, no Sugathadasa e no Racecourse); pelo par e pelo placar, 43 de 45 batem: o Navy 1-0 Upcountry Lions é o placar de campo do jogo dado ao Upcountry Lions ("awarded 0-3; originally 1-0") e o Blue Eagles 3-2 Blue Star tem o vencedor trocado (a RSSSF dá Blue Star 3-2 Blue Eagles em 11/01/2022, e a tabela da RSSSF e a da Wikipédia dão 0 vitórias ao Blue Eagles); as caixas de jogo dão o mesmo placar em 43 jogos (um com o mando trocado); os autores dos gols vêm das caixas, quando o placar é o mesmo e a caixa tem o autor de todos os gols; o ogol grava a data da rodada programada em 21 jogos.
- jogo fora dos jogos (abandonado): Blue Eagles SC (Colombo) "abd" Navy Sea Hawks FC (2021-04-20) [abandoned at 0-1 at half-time due to bad weather].
- ogol: 45 jogos; 44 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 21 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Matriz da Wikipédia: 43 jogos iguais, 1 com outro placar, 0 com o mando trocado, 1 sem o jogo na RSSSF.
- Caixas da Wikipédia: 43 jogos iguais, 1 com outro placar, 1 com o mando trocado, 0 sem o jogo na RSSSF.
- Autores dos gols pelas caixas da Wikipédia em 23 jogos.
- Diferenças: matriz da Wikipédia: Blue Eagles SC (Colombo) 3-2 Blue Star SC sem o jogo na RSSSF; matriz da Wikipédia: Navy Sea Hawks FC 1-0 Upcountry Lions SC; RSSSF 0-3; caixas da Wikipédia: Blue Star SC 3-0 Ratnam SC com o mando trocado (RSSSF Ratnam SC 0-3 Blue Star SC); caixas da Wikipédia: Navy Sea Hawks FC 1-0 Upcountry Lions SC; RSSSF 0-3; caixas da Wikipédia: Red Star FC (Ratmalana) x Defenders FC em 2022-01-07 (RSSSF 2022-01-06).
- Artilheiro: Shenal Sandesh (Blue Star SC), 10.
