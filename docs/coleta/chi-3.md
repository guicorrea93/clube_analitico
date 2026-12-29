# 3ª divisão chilena (Tercera División, Segunda División Profesional) — coleta de dados

Gerado por `python coleta/chi-3/importar.py`. Pacote em `data/coleta/chi-3/pacote/`.

**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível de cada época, de 1981 a 2026. **Edições:** 48: a Tercera División de 1981 a 2011 (Tercera A de 2009 em diante), uma por título da lista da RSSSF (`chile3champ.html`; 1985 com Apertura e Clausura), e a Segunda División Profesional de 2012 em diante, uma por título do historial do artigo "Liga de Segunda" da Wikipédia em espanhol (os torneios de Transición de 2013 e 2017 à parte). A "Tercera" de 2012 da lista da RSSSF (Trasandino) já era o 4º nível e fica de fora.

**Edições sem jogos (0):** nenhuma sem tabela ou campeão: de 1983 a 1996 a Wikipédia e a RSSSF dão quase só as tabelas (e o campeão e o vice do historial).

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/chi-1/rsssf/`): jogos e tabelas de 1981, 1982 e 1994 a 2011. Wikipédia em espanhol (`data/coleta/chi-3/wikipedia/`): tabelas de 1983 a 1993 e jogos e tabelas da Segunda División Profesional; o historial dos artigos é a fonte do vice.

**Clubes:** a identidade segue a chi-1, a chi-copa e a chi-2 (`coleta/chi-2/clubes_chi2.py`), com as regras da chi-3 antes (`coleta/chi-3/clubes_chi3.py`) e as abreviações da RSSSF por extenso ("Dep.", "Mun.", "G.", "U" de Unido); cidade e região pelas tabelas da RSSSF e pelas tabelas de participantes da Wikipédia. Times B dos clubes da 1ª como "<clube> (reservas)" (também "Colo Colo Junior", "Stgo. Wanderers", "U. Católica" e "O'Higgins" sem o "B" na Tercera de 1981 a 2011).

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). Os playoffs pela vaga na Tercera A (2009, 2010) e contra a Tercera B são desempates: não contam na tabela. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1981 | 24 | 277 (277) | 735 | 0 | 2 / 1 | Fernández Vial | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1982 | 24 | 294 (294) | 848 | 0 | 4 / 0 | Deportes Laja | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1983 | 18 | 0 (0) | 0 | 0 | 3 / 0 | Super Lo Miranda | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1984 | 22 | 3 (3) | 4 | 0 | 3 / 0 | Santiago Morning | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1985 Apertura | 23 | 2 (2) | 4 | 0 | 3 / 0 | Deportes Laja | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1985 Clausura | 20 | 3 (3) | 7 | 0 | 2 / 0 | Ñublense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1986 | 22 | 12 (12) | 38 | 0 | 3 / 0 | General Velásquez | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1987 | 20 | 0 (0) | 0 | 0 | 4 / 0 | Colchagua | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1988 | 24 | 0 (0) | 0 | 0 | 4 / 0 | Soinca Bata | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1989 | 28 | 0 (0) | 0 | 0 | 8 / 0 | Lozapenco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1990 | 27 | 0 (0) | 0 | 0 | 8 / 0 | Unión La Calera | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1991 | 28 | 0 (0) | 0 | 0 | 6 / 0 | Deportes Santa Cruz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1992 | 31 | 0 (0) | 0 | 0 | 10 / 0 | Ñublense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1993 | 31 | 0 (0) | 0 | 0 | 10 / 0 | Deportes Ovalle | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1994 | 30 | 0 (0) | 0 | 0 | 5 / 0 | Deportes Linares | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1995 | 28 | 1 (1) | 5 | 0 | 6 / 0 | Magallanes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1996 | 31 | 0 (0) | 0 | 0 | 10 / 0 | Santiago Morning | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997 | 28 | 16 (16) | 44 | 0 | 1 / 0 | Universidad de Concepción | RSSSF (chile97: tabelas só com os pontos; D-02) e jogos |
| 1998 | 29 | 2 (2) | 4 | 0 | 0 / 0 | Colchagua | RSSSF (chile98: tabelas só com J, pontos e saldo; D-02) e jogos |
| 1999 | 29 | 402 (402) | 1476 | 0 | 2 / 2 | Naval de Talcahuano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 32 | 269 (269) | 826 | 0 | 1 / 0 | Unión La Calera | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 27 | 254 (254) | 755 | 0 | 2 / 1 | Lota Schwager | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 24 | 416 (416) | 1234 | 0 | 5 / 0 | Deportes Copiapó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 27 | 468 (468) | 1454 | 0 | 8 / 1 | San Luis de Quillota | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 | 36 | 457 (457) | 1664 | 0 | 18 / 0 | Ñublense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 31 | 335 (335) | 1157 | 0 | 21 / 0 | Curicó Unido | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 44 | 556 (556) | 2014 | 1 | 13 / 1 | Deportes Iquique | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 43 | 604 (604) | 2043 | 5 | 3 / 1 | San Marcos de Arica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 38 | 622 (622) | 1977 | 0 | 9 / 2 | Naval de Talcahuano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 16 | 199 (199) | 590 | 0 | 5 / 0 | Unión Temuco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 15 | 178 (178) | 533 | 0 | 5 / 0 | Magallanes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 | 16 | 87 (87) | 277 | 0 | 2 / 0 | Deportes Barnechea | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 | 11 | 0 (0) | 0 | 0 | 3 / 0 | Iberia | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 Transición | 12 | 132 (132) | 427 | 0 | 1 / 0 | Iberia | RSSSF (wiki-es_2013-T) |
| 2013/14 | 12 | 132 (132) | 436 | 0 | 1 / 0 | Iberia | RSSSF (wiki-es_2013-14) |
| 2014/15 | 12 | 192 (192) | 561 | 0 | 1 / 0 | Deportes Puerto Montt | RSSSF (wiki-es_2014-15) |
| 2015/16 | 13 | 228 (228) | 645 | 0 | 0 / 0 | Deportes Valdivia | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016/17 | 12 | 192 (192) | 552 | 0 | 0 / 0 | Deportes Barnechea | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 Transición | 11 | 112 (112) | 263 | 0 | 0 / 0 | Deportes Vallenar | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 10 | 90 (90) | 240 | 0 | 3 / 0 | Deportes Santa Cruz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 11 | 110 (110) | 314 | 0 | 3 / 0 | San Marcos de Arica | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 12 | 132 (132) | 332 | 0 | 0 / 0 | Fernández Vial | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 12 | 132 (132) | 361 | 0 | 1 / 0 | Deportes Recoleta | RSSSF (wiki-es_2021) |
| 2022 | 12 | 132 (132) | 305 | 0 | 1 / 0 | San Marcos de Arica | RSSSF (wiki-es_2022) |
| 2023 | 14 | 182 (182) | 434 | 0 | 1 / 0 | Deportes Limache | RSSSF (wiki-es_2023) |
| 2024 | 14 | 183 (183) | 482 | 0 | 0 / 1 | Deportes Concepción | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 13 | 156 (156) | 475 | 0 | 0 / 1 | Deportes Puerto Montt | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 14 | 2 (2) | 1 | 0 | 4 / 0 | Trasandino | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1981

- Grand Prix e General Velásquez: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- tabela publicada x jogos — chile81:1543: Grand Prix (Chile) tabela [22, 12, 5, 5, 21, 13] jogos [22, 12, 5, 5, 29, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile81:1543: General Velásquez tabela [22, 7, 9, 6, 30, 22] jogos [22, 7, 9, 6, 22, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1982

- sem ocorrências

### 1983

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1983:215); Fase única Norte (wiki-es_1983:147); Fase única Sur (wiki-es_1983:181): os números delas entram na campanha da classificação

### 1984

- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1984:231); Primeira fase Norte (wiki-es_1984:153); Primeira fase Sur (wiki-es_1984:192): os números delas entram na campanha da classificação

### 1985 Apertura

- D-201 A (Guilherme, 23/12/2026): 1985 com dois títulos, o Apertura (Deportes Laja, que subiu à Segunda de 1986) e o Clausura (Ñublense), como a lista da RSSSF e a Wikipédia em espanhol.
- CHI3-004 (25/12/2026): a classificação pelas tabelas da página (grupos Norte e Sur e a liguilla do acesso); vice Soinca Bata (ficha da es); os dois jogos Campos de Batalla x Deportivo Peumo são o desempate do rebaixamento (fora da campanha; o Peumo caiu).
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1985-A:234); Primeira fase Norte (wiki-es_1985-A:154); Primeira fase Sur (wiki-es_1985-A:195): os números delas entram na campanha da classificação
- rebaixados: Deportivo Peumo (fontes: Wikipédia)

### 1985 Clausura

- D-201 A: o segundo título de 1985 (Ñublense; vice Soinca Bata).
- fases só com a tabela publicada (sem os jogos): Primeira fase Norte (wiki-es_1985-C:139); Primeira fase Sur (wiki-es_1985-C:177): os números delas entram na campanha da classificação
- rebaixados: San Antonio Atlético (fontes: Wikipédia)

### 1986

- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Primeira fase Norte (wiki-es_1986:196); Primeira fase Sur (wiki-es_1986:239): os números delas entram na campanha da classificação

### 1987

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1987:245); Fase única Norte (wiki-es_1987:163); Fase única Sur (wiki-es_1987:206); Grupo do rebaixamento (wiki-es_1987:290): os números delas entram na campanha da classificação
- rebaixados: Ferroviarios (fontes: Wikipédia)

### 1988

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1988:283); Fase única Norte (wiki-es_1988:197); Fase única Sur (wiki-es_1988:239); Grupo do rebaixamento (wiki-es_1988:327): os números delas entram na campanha da classificação

### 1989

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- Grupo Norte da página: a ordem (orden_equipo) traz o Quintero Unido duas vezes e não traz o Estudiantes de Quilpué; a segunda vez é o Estudiantes (8º, 12 pontos), que caiu (ficha "descendidos").
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1989:315); Fase única Centro (wiki-es_1989:241); Fase única Norte (wiki-es_1989:204); Fase única Sur (wiki-es_1989:280); Grupo do rebaixamento (wiki-es_1989:441); Grupo do rebaixamento Centro (wiki-es_1989:392); Grupo do rebaixamento Norte (wiki-es_1989:368); Grupo do rebaixamento Sur (wiki-es_1989:417): os números delas entram na campanha da classificação
- rebaixados: Estudiantes de Quilpué, Juventud Puente Alto (fontes: Wikipédia)

### 1990

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- As liguillas do descenso estão sob o título "Campeón" da página (os grupos com o mesmo nível do título "Liguillas de descenso"): entram como grupo do rebaixamento.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1990:326); Fase única Centro (wiki-es_1990:229); Fase única Centro Sur (wiki-es_1990:261); Fase única Norte (wiki-es_1990:196); Fase única Sur (wiki-es_1990:292); Grupo do rebaixamento (wiki-es_1990:443); Grupo do rebaixamento Centro Sur (wiki-es_1990:410); Grupo do rebaixamento Norte Centro (wiki-es_1990:380): os números delas entram na campanha da classificação
- rebaixados: Juventud O'Higgins (fontes: Wikipédia)

### 1991

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- As liguillas do descenso estão sob o título "Campeón" da página: entram como grupo do rebaixamento.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1991:352); Fase única (wiki-es_1991:240); Fase única (wiki-es_1991:278); Fase única (wiki-es_1991:315); Grupo do rebaixamento Norte (wiki-es_1991:404); Grupo do rebaixamento Sur (wiki-es_1991:438): os números delas entram na campanha da classificação
- rebaixados: Comercio de Llay-Llay, Concón Nacional, Juventud Chépica (fontes: Wikipédia)

### 1992

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1992:448); Fase única Centro (wiki-es_1992:263); Fase única Centro-Norte (wiki-es_1992:228); Fase única Centro-Sur (wiki-es_1992:297); Fase única Sur (wiki-es_1992:332); Grupo do rebaixamento (wiki-es_1992:542); Grupo do rebaixamento Centro-Norte (wiki-es_1992:486); Grupo do rebaixamento Sur (wiki-es_1992:515); Segunda fase Centro - Norte (wiki-es_1992:368); Segunda fase Centro - Sur (wiki-es_1992:407): os números delas entram na campanha da classificação
- rebaixados: Chiprodal, Juventud Ferro (fontes: Wikipédia)

### 1993

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- O "Tricolor de Paine" da ficha ("descendidos") é o Tricolor Municipal de Paine.
- sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_1993:411); Fase única 1 (wiki-es_1993:201); Fase única 2 (wiki-es_1993:234); Fase única 3 (wiki-es_1993:267); Fase única 4 (wiki-es_1993:301); Grupo do rebaixamento (wiki-es_1993:506); Grupo do rebaixamento Norte (wiki-es_1993:449); Grupo do rebaixamento Sur (wiki-es_1993:478); Segunda fase Norte (wiki-es_1993:335); Segunda fase Sur (wiki-es_1993:372): os números delas entram na campanha da classificação
- rebaixados: Deportes Gasco, Lozapenco, Tricolor Municipal (fontes: Wikipédia)

### 1994

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (a segunda fase com as liguillas do acesso dos grupos Centro-Norte e Sul-Colchagua, os grupos do rebaixamento e a liguilla final) e a classificação pela D-02: a liguilla final, as liguillas do acesso (a posição no grupo, depois os pontos), e embaixo os grupos do rebaixamento; os quatro que foram ao "final play-off for relegation" (sem tabela nem jogos na página: Iberia e Deportes Maipo ficaram, Juventud O'Higgins e Defensor de Casablanca caíram, chile94:847-856) no fim. A primeira fase só dá os pontos (fica fora dos números).
- fases só com a tabela publicada (sem os jogos): Fase final (chile94:850); Grupo do rebaixamento Centro-Norte (chile94:834); Grupo do rebaixamento Sul-Colchagua (chile94:842); Segunda fase Centro-Norte (chile94:808); Segunda fase Sul-Colchagua (chile94:820): os números delas entram na campanha da classificação
- rebaixados: Defensor de Casablanca, Juventud O'Higgins (fontes: Wikipédia)

### 1995

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página e classificação pela D-02 (a liguilla final, as liguillas do acesso, os grupos do rebaixamento e, no fim, a liguilla final do rebaixamento, de onde caíram Unión Veterana e Deportes Maipo); o jogo do título (Magallanes 3-2 General Velásquez, entre os dois primeiros da liguilla final) entra como desempate do título (EXTRAS), fora da campanha. A primeira fase só dá os pontos.
- fases só com a tabela publicada (sem os jogos): Fase final (chile95:506); Grupo do rebaixamento Centro-Norte (chile95:485); Grupo do rebaixamento Sul-Colchagua (chile95:493); Liguilla final do rebaixamento (chile95:514); Segunda fase Centro-Norte (chile95:464); Segunda fase Sul-Colchagua (chile95:473): os números delas entram na campanha da classificação
- rebaixados: Deportes Maipo, Unión Veterana (fontes: Wikipédia e RSSSF)

### 1996

- Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (as três zonas da primeira fase, as liguillas do acesso Norte e Sul, os grupos do rebaixamento e a liguilla final) e classificação pela D-02, com os grupos do rebaixamento abaixo de todos os do acesso (o Curicó Unido, que a RSSSF marca com "*" na zona Norte, joga o "P.O. Relegation Central").
- O Mulchén Unido abandonou na primeira fase ("+ Quit the tournament", chile96:1223 e 1227): fica no fim da classificação (importar.ORDEM_FIM).
- fases só com a tabela publicada (sem os jogos): Fase final (chile96:1286); Fase única Centro (chile96:1200); Fase única Norte (chile96:1184); Fase única Sul (chile96:1215); Grupo do rebaixamento Centro (chile96:1263); Grupo do rebaixamento Norte (chile96:1255); Grupo do rebaixamento Sul A (chile96:1273); Grupo do rebaixamento Sul B (chile96:1279); Segunda fase Norte (chile96:1234); Segunda fase Sul (chile96:1244): os números delas entram na campanha da classificação
- rebaixados: Deportes La Unión, Deportes Laja, Iván Mayo, Juventud Puente Alto (fontes: Wikipédia)

### 1997

- Só as séries da primeira fase (ida e volta numa linha só) e a liguilla final (RSSSF); a primeira e a segunda fase só com as tabelas.
- CHI3-005 (parte 3b, 25/12/2026): a classificação tem os 28 clubes, pela D-02, com as tabelas da RSSSF (chile97:928-1038, que só dão os pontos): a liguilla final (a tabela da página), os outros seis das finais da segunda fase (ZONE 1 e 2: a posição no grupo, depois os pontos), e o resto pelos pontos das duas fases. Os números: só os pontos (as tabelas não dão jogos, vitórias nem gols), somados aos dos jogos (séries e liguilla). As tabelas da Wikipédia em espanhol (es_1997) não fecham com a RSSSF no Clausura (ex.: Trasandino 31 pontos x Deportes Los Andes 34 na RSSSF; a do grupo Sul do Apertura dá 13 jogos ao U. San Sebastián): ficam de fora. As "First Phase Finals" (as "Semifinales" da es) são mata-mata (fase "Semifinal").
- Rebaixados: Juventud O'Higgins (ficha da es_1997 e "+ Relegated" da RSSSF), Arsenal de Recoleta e Deportes Rengo ("+ Relegated" da RSSSF e "Descendidos a Cuarta División 1998" da es_1998). O Malleco Unido também tem o "+", mas a queda foi anulada (recesso do Quintero Unido, nota da es_1998) e ele joga 1998: não marcado. O "San Bernardo Unido" das tabelas da RSSSF de 1997 e 1998 é o Deportes San Bernardo (es_1996 a es_1998).
- rebaixados: Juventud O'Higgins (fontes: Wikipédia)
- rebaixado (à mão, CHI3-006): Arsenal de Recoleta (RSSSF chile97:1003 e 1024 ("+ Relegated"); es_1998, "Descendidos a Cuarta División 1998": Arsenal de Recoleta, 8º da zona Centro ("retornó a su asociación de origen"))
- rebaixado (à mão, CHI3-006): Deportes Rengo (RSSSF chile97:1012 e 1024 ("+ Relegated"); es_1998, "Descendidos a Cuarta División 1998": Deportes Rengo, 6º da zona Centro-Sul ("disuelto"))

### 1998

- Só a final (RSSSF): as tabelas da página só dão jogos, pontos e saldo.
- CHI3-005 e CHI3-006 (parte 3b, 25/12/2026): a classificação tem os 29 clubes, pela D-02, com as tabelas da RSSSF (chile98:1004-1053, J, pontos e saldo): campeão e vice da final, os outros seis da liguilla final (a posição no grupo, depois os pontos) e o resto pelos pontos da primeira fase. Os números: J e pontos das tabelas mais os da final (V, E, D e gols ficam vazios: as tabelas não dão). Rebaixados: Luis Matte Larraín e Arturo Prat de Hualañé (ficha "descendidos" de es_1998; na es_1999 também, "Descendidos a Cuarta División", com o Juventud 2000 e o Malloco Atlético, que "retornó a su asociación de origen", e o Deportes San Bernardo; a RSSSF não marca queda). As tabelas da Wikipédia em espanhol (es_1998) não fecham com a RSSSF (Trasandino 21 jogos e 51 pontos x 27 e 70; Juventud 2000 13º e Arturo Prat 14º, ao contrário da RSSSF): ficam de fora.
- CHI3-005 (parte 3b): a final tem dois jogos ("Barnechea - Deportes Colchagua 1-1 0-2", chile98:1057, ida e volta numa linha só, que o leitor lia como um jogo de 0-2): Barnechea 1-1 Colchagua e Colchagua 2-0 Barnechea, o mando da Wikipédia em espanhol. Sem data: a RSSSF dá a final entre 29/11 e 08/12/1998 e a Wikipédia, 25/11 e 29/11/1998 (as fontes não fecham).
- rebaixados: Arturo Prat de Hualañé, Luis Matte Larraín (fontes: Wikipédia)

### 1999

- A tabela da segunda fase do grupo Sul (RSSSF) é só de duas rodadas; os jogos dela entram inteiros.
- tabela publicada x jogos — chile99:2057: Naval de Talcahuano tabela [26, 19, 3, 4, 73, 26] jogos [28, 21, 3, 4, 79, 27] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: Colo Colo (reservas) tabela [26, 16, 7, 3, 63, 18] jogos [28, 17, 7, 4, 68, 22] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: General Velásquez tabela [26, 14, 4, 8, 48, 34] jogos [28, 15, 4, 9, 50, 39] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: Deportes Lota tabela [26, 14, 4, 8, 51, 42] jogos [28, 13, 5, 10, 52, 47] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: Deportes Santa Cruz tabela [26, 12, 9, 5, 46, 32] jogos [28, 13, 9, 6, 51, 37] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: Malleco Unido tabela [26, 12, 9, 5, 41, 27] jogos [28, 13, 9, 6, 45, 31] — sobram 2 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2057: Constitución Unido tabela [26, 12, 5, 9, 51, 38] jogos [26, 12, 6, 8, 52, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile99:2093: Naval de Talcahuano tabela [2, 2, 0, 0, 6, 1] jogos [12, 10, 1, 1, 27, 7] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2093: Colo Colo (reservas) tabela [2, 1, 0, 1, 5, 4] jogos [12, 6, 2, 4, 20, 14] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2093: Deportes Santa Cruz tabela [2, 1, 0, 1, 5, 5] jogos [12, 4, 3, 5, 19, 20] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2093: Malleco Unido tabela [2, 1, 0, 1, 4, 4] jogos [12, 3, 4, 5, 14, 19] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2093: General Velásquez tabela [2, 1, 0, 1, 2, 4] jogos [12, 4, 2, 6, 13, 19] — sobram 10 jogo(s) do clube na página
- tabela publicada x jogos — chile99:2093: Deportes Lota tabela [2, 0, 0, 2, 1, 5] jogos [12, 2, 2, 8, 12, 26] — sobram 10 jogo(s) do clube na página
- W.O./pontos para o mandante — UDE Temuco Deportes Maipo (1999-08-14): not played; win awarded to UDE Temuco

### 2000

- CHI3-014: o U.D. Ferroviarios de Victoria (grupo Sul) e o Ferroviarios de Santiago (grupo Norte) são clubes diferentes (RSSSF chile00: "Ferroviarios - Santiago", "U.D. Ferroviarios - Victoria").
- rebaixados: Deportes La Ligua, Ferroviarios (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Ferroviarios de Victoria Huachipato (reservas) (2000-05-24): abandoned at 2-1 in 21'

### 2001

- As tabelas da segunda fase (RSSSF) têm jogos que a página não dá (ela traz só parte dos resultados). A final teve três jogos numa linha só ("2-1 1-3 2-0"): o 2º e o 3º entram à mão (EXTRAS).
- CHI3-014: o Ferroviarios do grupo Sul é o de Victoria ("Ferroviarios (V)").
- tabela publicada x jogos — chile01:1622: Iberia tabela [24, 14, 5, 5, 41, 26] jogos [18, 12, 3, 3, 34, 20] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Unión San Vicente de Tagua Tagua tabela [24, 13, 6, 5, 42, 30] jogos [17, 9, 5, 3, 31, 22] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Lota Schwager tabela [24, 12, 4, 8, 44, 35] jogos [17, 7, 3, 7, 29, 30] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Curicó Unido tabela [24, 10, 6, 8, 30, 29] jogos [18, 8, 5, 5, 26, 21] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Constitución Unido tabela [24, 9, 8, 7, 28, 22] jogos [17, 7, 6, 4, 23, 14] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Deportes Santa Cruz tabela [24, 9, 8, 7, 32, 29] jogos [17, 6, 7, 4, 26, 23] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Colchagua tabela [24, 10, 5, 9, 24, 22] jogos [18, 6, 3, 9, 18, 21] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: O'Higgins (reservas) tabela [24, 9, 6, 9, 33, 32] jogos [18, 7, 2, 9, 26, 28] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Ferroviarios de Victoria tabela [24, 6, 8, 10, 27, 33] jogos [17, 4, 6, 7, 19, 22] — faltam 7 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Malleco Unido tabela [24, 5, 11, 8, 25, 34] jogos [18, 4, 7, 7, 19, 27] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: Ñublense tabela [24, 5, 8, 11, 26, 36] jogos [18, 3, 6, 9, 18, 27] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: General Velásquez tabela [24, 5, 8, 11, 28, 40] jogos [18, 4, 6, 8, 23, 31] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — chile01:1622: UDE Temuco tabela [24, 7, 1, 16, 24, 36] jogos [17, 7, 1, 9, 24, 30] — faltam 7 jogo(s) do clube na página
- fases só com a tabela publicada (sem os jogos): Segunda fase (chile01:1648); Segunda fase (chile01:1661): os números delas entram na campanha da classificação

### 2002

- decidido fora de campo — Deportes La Serena (reservas) CTI (Chile) (2002-07-21): awarded 0-2 due to

### 2003

- Iberia e Malleco Unido: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- CHI3-013 (parte 3b, 25/12/2026): o Apertura é torneio preliminar (os quatro primeiros de cada zona ganham de 1 a 3 pontos de bônus para o Clausura, chile03:2471-2474) e o título sai da fase final do Clausura: as fases do Apertura (semifinais, finais) não contam como fase alcançada; a ordem é a da tabela da fase final do Clausura (chile03:3126) e depois a campanha. A Universidad Católica (reservas), semifinalista do Apertura, deixa de ficar acima de UNIACC e Constitución Unido, que jogaram a fase final.
- tabela publicada x jogos — chile03:2167: Iberia tabela [6, 5, 0, 1, 13, 8] jogos [6, 4, 1, 1, 13, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile03:2167: Malleco Unido tabela [6, 2, 3, 1, 12, 9] jogos [6, 3, 2, 1, 12, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Deportes Quilicura Selección Palestina (Chile) (2003-09-14): awarded 2-0
- decidido fora de campo — Selección Palestina (Chile) San Luis de Quillota (2003-09-17): awarded 0-2
- decidido fora de campo — Lautaro de Buin Selección Palestina (Chile) (2003-09-21): awarded 2-0
- decidido fora de campo — Selección Palestina (Chile) Municipal Nogales (2003-09-28): awarded 0-2
- decidido fora de campo — Concón Nacional Selección Palestina (Chile) (2003-10-05): awarded 2-0
- decidido fora de campo — Selección Palestina (Chile) Municipal Limache (2003-10-08): awarded 0-2
- decidido fora de campo — Deportes Iquique Selección Palestina (Chile) (2003-10-16): awarded 2-0
- decidido fora de campo — Selección Palestina (Chile) Hosanna de La Pintana (2003-10-19): awarded 0-2
- decidido fora de campo — Deportes Barnechea Selección Palestina (Chile) (2003-10-26): awarded 2-0
- decidido fora de campo — Los Cóndores (Colbún) Huachipato (reservas) (2003-09-14): awarded 0-2
- decidido fora de campo — Curicó Unido Iberia (2003-09-18): awarded 2-0, Iberia dns
- decidido fora de campo — Malleco Unido Los Cóndores (Colbún) (2003-09-23): awarded 2-0
- decidido fora de campo — Los Cóndores (Colbún) Deportes Linares (2003-09-28): awarded 0-2
- decidido fora de campo — Constitución Unido Los Cóndores (Colbún) (2003-10-05): awarded 2-0
- decidido fora de campo — Los Cóndores (Colbún) General Velásquez (2003-10-12): awarded 0-2
- decidido fora de campo — Deportes Santa Cruz Los Cóndores (Colbún) (2003-10-18): awarded 2-0

### 2004

- não jogado — Trasandino Deportes Barnechea (s/d)
- não jogado — Ñublense Curicó Unido (s/d)
- decidido fora de campo — Municipal Nogales Luis Musrri (2004-08-22): awarded 1-0, Luis Musrri dns
- decidido fora de campo — Santa Fe (Recoleta) Deportes Iquique (2004-08-22): awarded 0-1, Santa Fe had
- não jogado — Deportes Quilicura Luis Matte Larraín (2004-09-18)
- decidido fora de campo — Lautaro de Buin Colchagua (2004-09-04): awarded 1-0
- decidido fora de campo — Rengo Unido Colchagua (2004-09-18): awarded 1-0

### 2005

- decidido fora de campo — Concón Nacional Unión Quilpué (2005-07-31): awarded 0-1, Con Con
- decidido fora de campo — Trasandino Concón Nacional (2005-08-07): awarded 1-0, Con Con
- decidido fora de campo — Concón Nacional Deportes Brasil (Putaendo) (2005-08-13): awarded 0-1, Con Con
- não jogado — Santa Fe (Recoleta) Luis Musrri (2005-09-07): in Malloco
- decidido fora de campo — Concón Nacional Municipal Limache (2005-09-07): awarded 0-1, Con Con
- abandonado/suspenso, sem valer — Iberia Curicó Unido (2005-11-20): abandoned at 2-1 in 71'

### 2006

- Deportes Valdivia: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- tabela publicada x jogos — chile06:2193: Deportes Valdivia tabela [12, 7, 2, 3, 22, 16] jogos [12, 7, 2, 3, 23, 17] — a outra tabela publicada (chile06) fecha com os jogos: o erro é desta tabela
- decidido fora de campo — General Velásquez Deportes Santa Cruz (2006-06-17): awarded 0-1, not played
- decidido fora de campo — Rengo Unido Constitución Unido (2006-07-02): awarded 1-0, not played
- decidido fora de campo — Constitución Unido Deportes Santa Cruz (2006-07-09): awarded 0-1, not played
- decidido fora de campo — Deportivo Arellano Municipal Ñuñoa (2006-08-16): awarded 0-1
- decidido fora de campo — Deportivo Arellano Instituto Nacional (Chile) (2006-09-16): awarded 0-1
- decidido fora de campo — Municipal Ñuñoa Deportivo Arellano (2006-09-23): awarded 1-0
- decidido fora de campo — Deportivo Arellano Juventud Puente Alto (2006-10-01): awarded 0-1
- decidido fora de campo — Ferroviarios Deportivo Arellano (2006-10-04): awarded 1-0
- decidido fora de campo — Deportivo Arellano Provincial Talagante (2006-10-07): awarded 0-1
- decidido fora de campo — Deportivo Arellano Luis Matte Larraín (2006-10-15): awarded 0-1

### 2007

- Deportes Santa Cruz e Graneros Unido: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- CHI3-006 (parte 3b, 25/12/2026): o "Arturo Prat" dos playoffs da zona Norte (chile07:3154-3199, com Alto Hospicio, Tocopilla e San Marcos) é a Universidad Arturo Prat de Iquique, 2ª do grupo Norte na mesma página; antes caía no Arturo Prat de Punta Arenas, um cadastro a mais na edição.
- tabela publicada x jogos — chile07:2239: Deportes Santa Cruz tabela [26, 14, 3, 9, 55, 36] jogos [26, 14, 3, 9, 54, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile07:2239: Graneros Unido tabela [26, 2, 6, 18, 31, 81] jogos [26, 2, 6, 18, 31, 80] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Peñalolén Deportes Cerro Navia (2007-04-15): awarded 1-0, originally 2-3
- decidido fora de campo — Deportes Arauco Iberia (2007-06-02): awarded 0-1, originally 0-0
- decidido fora de campo — Deportes Quilicura Trasandino (2007-07-01): awarded 0-1

### 2008

- Deportes Valdivia, Iberia e o grupo 2 (Juventud Puente Alto, Municipal Ñuñoa, Peñalolén, Graneros Unido): a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos); a tabela do grupo 2 tem um ou dois jogos que a página não dá.
- tabela publicada x jogos — chile08:2349: Deportes Valdivia tabela [26, 15, 5, 6, 54, 41] jogos [26, 15, 5, 6, 53, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile08:2349: Iberia tabela [26, 13, 4, 9, 44, 34] jogos [26, 13, 4, 9, 43, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile08:2367: Juventud Puente Alto tabela [21, 12, 3, 6, 36, 23] jogos [20, 11, 3, 6, 36, 23] — a diferença vem de Juventud Puente Alto x Graneros Unido (2008-08-24), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile08:2367: Municipal Ñuñoa tabela [21, 9, 4, 8, 27, 34] jogos [21, 8, 4, 9, 26, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — chile08:2367: Peñalolén tabela [21, 8, 0, 13, 25, 35] jogos [21, 9, 0, 12, 26, 34] — a diferença vem de Graneros Unido x Peñalolén (2008-08-31), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — chile08:2367: Graneros Unido tabela [21, 5, 2, 14, 31, 50] jogos [20, 5, 2, 13, 31, 50] — a diferença vem de Juventud Puente Alto x Graneros Unido (2008-08-24), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Deportes Quilicura, Deportes Santa Cruz, Ferroviarios, General Velásquez, Juventud Puente Alto, Luis Matte Larraín, Provincial Talagante, Pudahuel Barrancas, Universidad Iberoamericana (fontes: Wikipédia)
- decidido fora de campo — Deportivo Ormazábal Unión Bellavista (2008-04-26): awarded 0-1, originally 1-0
- decidido fora de campo — Juventud Puente Alto Graneros Unido (2008-08-24): awarded to J. Puente Alto
- W.O./pontos para o visitante — Graneros Unido Peñalolén (2008-08-31): awarded to Peñalolén
- decidido fora de campo — Universidad Iberoamericana Municipal Ñuñoa (2008-11-15): awarded 1-0, Ñuñoa dns
- decidido fora de campo — Deportivo Ormazábal Municipal Alto Hospicio (2008-11-29): awarded 1-0

### 2009

- O "Playoff Tercera A" do começo (clubes da Tercera B pela vaga que sobrou) e o playoff contra a Tercera B do fim são desempates (fora da campanha).
- rebaixados: Deportes Valdivia, Peñalolén (fontes: Wikipédia e RSSSF)
- decidido fora de campo — Colchagua Deportes Temuco (2009-04-18): awarded 0-1, abandoned at

### 2010

- O "Playoff Tercera A" do começo (Provincial Talagante x Deportes Santa Cruz, da Tercera B, pela vaga) é desempate (fora da campanha).
- rebaixados: Deportes Linares (fontes: Wikipédia)

### 2011

- rebaixados: Pudahuel Barrancas (fontes: Wikipédia)

### 2012

- A página da Wikipédia em espanhol traz os jogos numa matriz que o leitor não lê (comentários no meio das células): ficam as tabelas da Fase Nacional e dos pentagonais.
- fases só com a tabela publicada (sem os jogos): Fase única (wiki-es_2012:246); Fase única (wiki-es_2012:449); Fase única (wiki-es_2012:563): os números delas entram na campanha da classificação

### 2013 Transición

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- Deportes Puerto Montt e San Antonio Unido: a seção "Partido decisivo" repetia o jogo da última rodada (sai).
- corrigido — Deportes Puerto Montt x San Antonio Unido (2015-05-05): a seção "Partido decisivo" repete o jogo da última rodada (Deportes Puerto Montt 4-0 San Antonio Unido, já na rodada 32)
- rebaixados: Deportivo Maipo Quilicura (fontes: Wikipédia)

### 2015/16

- rebaixados: Deportes Linares, Deportes Ovalle, Municipal Mejillones (fontes: Wikipédia)

### 2016/17

- rebaixados: Lota Schwager, Trasandino (fontes: Wikipédia)

### 2017 Transición

- rebaixados: Provincial Osorno (fontes: Wikipédia)

### 2018

- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_2018:1661); Grupo do rebaixamento (wiki-es_2018:1700): os números delas entram na campanha da classificação
- rebaixados: Malleco Unido (fontes: Wikipédia)

### 2019

- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_2019:1516); Grupo do rebaixamento (wiki-es_2019:1560): os números delas entram na campanha da classificação

### 2020

- rebaixados: Deportes Linares, Deportes Vallenar (fontes: Wikipédia)

### 2021

- corrigido — Lautaro de Buin x General Velásquez (2021-11-02): o Soccerway (int.soccerway.com, Segunda División 2021) dá 3-3 (a página: 1-1), e com ele as tabelas da própria página fecham: duas fontes contra o placar da página (CHI3-009, revisão de 23/12/2026)
- rebaixados: Colchagua, Deportes Colina (fontes: Wikipédia)

### 2022

- corrigido — General Velásquez x Deportes Limache (2022-05-15): o Soccerway (int.soccerway.com, Segunda División 2022) dá 0-3 (a página: 3-0), e com ele as tabelas da própria página fecham: duas fontes contra o placar da página (CHI3-009, revisão de 23/12/2026)
- rebaixados: Independiente de Cauquenes, Rodelindo Román (fontes: Wikipédia)

### 2023

- rebaixados: Deportes Valdivia, Iberia (fontes: Wikipédia)
- decidido fora de campo — General Velásquez 0-3 San Antonio Unido (2023-03-11): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Deportes Rengo 3-0 Deportes Valdivia (2023-09-02): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2024

- Deportes Melipilla: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- CHI3-008: o desempate do título (Deportes Melipilla 0-0 Deportes Concepción, 4-2 nos pênaltis, 31/10/2024) entra à mão (EXTRAS), fora da campanha. O Melipilla foi desafiliado em 23/01/2025 (Tribunal da ANFP): perdeu o título e 3 pontos (o ajuste de -3: os 54 pontos da tabela da página, que dá 16V 6E 4D, sem nota); campeão Deportes Concepción.
- o Deportes Melipilla ganhou o desempate do título (0-0, 4-2 nos pênaltis, 31/10/2024), mas foi desafiliado em 23/01/2025 pelo Tribunal da ANFP (perdeu o título e 3 pontos): campeão Deportes Concepción (Wikipédia em espanhol)
- tabela publicada x jogos — wiki-es_2024:317: Deportes Melipilla tabela [26, 16, 6, 4, 59, 25] jogos [26, 17, 6, 3, 59, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Fernández Vial, Lautaro de Buin (fontes: Wikipédia)
- decidido fora de campo — Provincial Ovalle 0-3 Provincial Osorno (2024-03-31): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2025

- Provincial Osorno, Trasandino e Deportes Rengo: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_2025:324: Provincial Osorno tabela [24, 11, 6, 7, 46, 35] jogos [24, 11, 6, 7, 49, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2025:324: Trasandino tabela [24, 9, 1, 14, 37, 44] jogos [24, 9, 1, 14, 34, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2025:324: Deportes Rengo tabela [24, 5, 3, 16, 24, 55] jogos [24, 5, 3, 16, 22, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Deportes Melipilla, San Antonio Unido (fontes: Wikipédia)

### 2026

- CHI3-003 (25/12/2026): a classificação pelas tabelas da página (zonas Norte e Sur, liguillas do acesso e do descenso, D-02); a "Promoción" entre os 4ºs das zonas (General Velásquez x Trasandino, pela 7ª vaga da liguilla do acesso) é desempate, fora da campanha; vice Colchagua (ficha e historial da es).
- a temporada terminou (campeão Trasandino, vice Colchagua; historial e ficha da Wikipédia em espanhol)
- fases só com a tabela publicada (sem os jogos): Fase final (wiki-es_2026:469); Grupo do rebaixamento (wiki-es_2026:515); Primeira fase (wiki-es_2026:330); Primeira fase (wiki-es_2026:382): os números delas entram na campanha da classificação
- rebaixados: Real San Joaquín, Santiago City, Santiago Morning (fontes: Wikipédia)

