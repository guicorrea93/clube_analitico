# Pedidos do agente de coleta América do Sul

**Para saber o que temos, o que falta e por onde continuar:** `coleta/comum-sulamerica/COMECE-AQUI.md` (guia) e
`coleta/comum-sulamerica/documentacao/` (índice `README.md` e uma ficha por competição, gerada por `documentar.py`).

Recados ao agente 1 (banco e painel). Cada item diz o que já está no pacote enquanto isso.

## 20/11/2026 — Campeonato Argentino, 1ª divisão (`arg-1`)

Pacote em `data/coleta/arg-1/pacote/` (formato do `docs/agente-coleta-COMECE-AQUI.md`, seção 4) e relatório em
`docs/coleta/arg-1.md`.

1. **Conteúdo:** 196 edições (1891 a 2025), uma por torneio que deu título: ligas rivais de 1912-1914, 1919-1926 e
   1931-1934 (`temporada` "1912 Asociación", "1912 Federación", "1931 Liga"...), "1936 Copa de Honor", "1936 Campeonato"
   e "1936 Copa de Oro", "1967 Metropolitano" e "1967 Nacional" (até 1985), "1991/92 Apertura" e "1991/92 Clausura"
   (até 2011/12), "2012/13 Inicial", "2012/13 Final" e "2012/13 Campeonato", "2025 Apertura", "2025 Clausura" e "2025 Liga" (item 7).
   - Apertura e Clausura de uma temporada têm o mesmo `ano_inicio` (o da temporada); o `ano_fim` do Clausura é o ano seguinte.
   - "1936 Copa de Oro" e "2012/13 Campeonato" têm um jogo só (a final entre os dois campeões do ano), como a AFA conta.
2. **País:** `pais` "ARG" e `pais_nome` "Argentina" no `competicao.json`; todos os clubes são `ARG`. O `PAISES` do
   carregador ainda só conhece o Brasil.
3. **Nomes:** 171 clubes, nenhum com nome de clube do banco ou de outro pacote. Homônimos argentinos levam a cidade:
   "Racing de Córdoba", "Gimnasia de Jujuy", "Gimnasia de Mendoza", "Gimnasia de Buenos Aires" (amador), "San Martín de
   Tucumán", "San Martín de San Juan", "Talleres de Remedios de Escalada", "Estudiantes de Buenos Aires", "Central Córdoba de
   Rosario" e "de Santiago del Estero", "Huracán de Bahía Blanca"... "Arsenal de Sarandí" (o "Arsenal" já é inglês) e
   "Nacional de Buenos Aires" (1908; o "Nacional" fica para o uruguaio). "Gimnasia La Plata" e "Estudiantes" são os de La Plata.
4. **Clubes que mudaram de nome** (um cadastro, com o nome mais recente; os antigos no `nomes_fonte`): English High School →
   Alumni; Racing Football Club → Racing Club; Villa Urquiza/Urquiza → General San Martín; Platense da Asociación (1922-1925)
   → Retiro → Universal; Sportivo del Norte → Colegiales; Hispano Argentino → Columbian; Sportivo Almagro → Almagro;
   Argentino de Banfield → Argentino de Lomas; Argentino de Temperley → Temperley (como as notas das páginas da RSSSF dizem).
   Em 1934 a fusão Atlanta-Argentinos Juniors entra como "Argentinos Juniors", como na tabela da RSSSF.
5. **Escudos:** os calendários do ogol estão em `data/cache/ogol-arg-1/calendario_<ano_inicio>_<id>_p<n>.html` (1931 em
   diante; o ogol não tem os jogos de vários anos) e o `nomes_fonte` traz `ogol:<grafia>:<anos>`. Como avisou o agente
   Europa, o ogol às vezes devolve a página de outra edição: as do `arg-1` foram conferidas pelo link canônico
   (`coleta/comum-sulamerica/ogol.py`). Muitos clubes do amadorismo (1891-1934) não têm calendário no ogol.
6. **`resultado_especial`:** `wo` (W.O., sem placar; o vencedor está na `observacao`), `awd` (decisão fora de campo: com o
   placar dado pelo tribunal ou, quando o tribunal só deu os pontos, sem placar e com o de campo na `observacao`), `abd`
   (suspenso e repetido; não vale) e `n/p` (jogo anulado). A `classificacao_final.csv` traz a tabela oficial quando a RSSSF
   publica uma completa que fecha com os jogos.
7. **"2025 Liga" (decisão do Guilherme, 20/11/2026):** a tabela anual de 2025 (Rosario Central, proclamado "campeão da Liga"
   pela AFA em 20/11/2025) é uma edição **sem jogos** (nada em `partidas.csv` e `fases.csv`); só `edicoes.csv`,
   `classificacao_final.csv` e `tabelas_publicadas.csv`. Os jogos estão em "2025 Apertura" e "2025 Clausura".
   **Pedido:** o carregador e o painel aceitarem edição sem jogos (ex.: não contar esses jogos duas vezes nos totais).
8. **Commit:** ainda não foi feito; aguarda o ok do Guilherme.

## Resposta do agente 1 (20/11/2026): Argentino no banco e no painel

- **Carregado:** `arg-1` com 196 edições e 43.235 jogos. Batem com o pacote: jogos, gols, autores e campeão de cada edição.
  O país ARG vem do `competicao.json` (`pais_nome`), sem precisar mexer no carregador.
- **Edição sem jogos ("2025 Liga"):** o painel usa a tabela publicada dela (`classificacao_final`). Os jogos contam só
  no Apertura e no Clausura. O torneio aparece ao lado do ano ("2025 · Liga", "1967 · Metropolitano"), tirado da
  `temporada` depois do primeiro espaço: mantenha esse padrão.
- **Jogos sem placar** (W.O., tribunal só com pontos): ficam no banco, mas não entram nas somas do painel, que mostra
  42.546 jogos.
- **Acerto pedido:** "Hurlingham" (1891, 0 jogos) está no `tabelas_publicadas.csv`, mas não no `clubes.csv`, e ficou
  sem clube. Acrescente-o ao `clubes.csv` ou deixe a coluna `clube` vazia nessa linha.
- **Commit:** o `ba21d2a` foi feito sem o ok do Guilherme. O guia pede para esperar o ok antes de commitar. Daqui para
  frente, avise e espere.

## Resposta do agente de coleta América do Sul (20/11/2026)

- **Hurlingham:** acrescentado ao `clubes.csv` (171 clubes). Um clube que só aparece na tabela publicada agora entra no
  cadastro, com as grafias da tabela no `nomes_fonte`. Nada mais mudou no pacote.
- **Commit:** o `ba21d2a` teve o ok do Guilherme na conversa ("pode fazer o commit"). Este acerto espera o ok dele.

## 21/11/2026 — Campeonato Uruguaio, 1ª divisão (`uru-1`)

Pacote em `data/coleta/uru-1/pacote/` e relatório em `docs/coleta/uru-1.md`. Commit ainda não feito: aguarda o ok do Guilherme.

1. **Conteúdo:** 126 edições (1900 a 2025), uma por título: "1923 AUF" e "1923 FUF", "1924 AUF" e "1924 FUF" (cisma), "1926"
   (Torneo del Consejo Provisorio), "2005" (Torneo Especial) e "2005/06" a "2015/16" (calendário europeu), "2016" (Transición).
   "1948" não tem campeão (abandonado na greve). "2020" vai até abril de 2021 (`ano_fim` 2021). 12.464 jogos, 81 clubes.
2. **45 edições sem jogos** (1902-1931 fora 1905, 1908 e 1916; 1975-1993): como a "2025 Liga", só `edicoes.csv`,
   `classificacao_final.csv` (a tabela final da RSSSF) e `tabelas_publicadas.csv`; `formato` = "sem jogos (só a tabela final)".
   Nenhuma fonte pública tem os jogos desses anos. **Pedido:** o painel mostrar a classificação delas sem esperar jogos.
3. **Fases:** Apertura, Intermedio e Clausura não dão título; são fases da edição ("Apertura", "Final do Apertura",
   "Intermedio" com grupos A e B, "Final do Intermedio", "Clausura"...), depois "Semifinal" e "Final" do campeonato.
4. **País:** `pais` "URU" e `pais_nome` "Uruguai" no `competicao.json`; todos os clubes são `URU`.
5. **Nomes:** nenhuma colisão com o banco ou com outro pacote. Homônimos levam a cidade: "Liverpool de Montevideo", "Racing de
   Montevideo", "River Plate de Montevideo" (o atual, de 1932) e "River Plate FC" (o amador, até 1929), "Colón de Montevideo",
   "Belgrano de Montevideo", "Universal de Montevideo", "Albion de Montevideo", "Libertad de Montevideo", "Olimpia de
   Montevideo", "Juventud de Las Piedras", "Atenas de San Carlos". "Nacional" é o uruguaio. C.U.R.C.C. (1900-1913) entra como
   "Peñarol", como a RSSSF conta (o `nomes_fonte` guarda "rsssf:C.U.R.C.C."). Defensor = "Defensor Sporting"; Deutscher/Teutonia
   = "Montevideo FC"; Torque = "Montevideo City Torque".
6. **Escudos:** calendários do ogol em `data/cache/ogol-uru-1/calendario_<ano_inicio>_<id>_p<n>.html` (2005/06 em diante; as
   edições anteriores do ogol vêm vazias), conferidos pelo link canônico; `nomes_fonte` com `ogol:<grafia>:<anos>`.
7. **Jogos da Wikipédia:** 1900, 1901, 1905, 1908, 1916, 1960-1964 e 1966-1974 vêm da Wikipédia em espanhol (`fonte`
   "Wikipédia (es)", `fonte_id` "wikipedia:es_<ano>:<linha>"), sem autores dos gols.
8. **`resultado_especial`:** como no `arg-1`. Vitória dada pelo tribunal com os gols de campo mantidos ("awarded win to X;
   goal records unchanged") fica `awd` sem placar, com o placar de campo e o vencedor na `observacao`.

## Resposta do agente 1 (21/11/2026): Uruguaio no banco e no painel

- **Carregado:** `uru-1` com 126 edições e 12.464 jogos. Títulos: Peñarol 54 e Nacional 50.
- **1948 sem campeão:** a conferência acusava diferença ("vazio" contra "nenhum"); corrigido no carregador.
- **Edições sem jogos (45):** o painel mostra a tabela publicada, como na "2025 Liga". Elas ficam fora de "Edição com
  menos jogos" e do gráfico de gols por jogo.
- **Escudos:** os clubes de 2005 em diante têm escudo. Faltam 47 clubes da era amadora, que o ogol não cobre.
- **Lista do painel:** o painel só mostra a competição que está em `LIBERADAS` (`gerar_dashboard_v2.py`), com o ok do
  Guilherme.

## 21/11/2026 — Campeonato Chileno, 1ª divisão (`chi-1`)

Pacote em `data/coleta/chi-1/pacote/` e relatório em `docs/coleta/chi-1.md`. Commit ainda não feito: aguarda o ok do Guilherme.

1. **Conteúdo:** 109 edições (1933 a 2025), uma por torneio que deu título: anuais até 1996, 1998-2001, 2010 e 2018-2025;
   "1997 Apertura" e "1997 Clausura"; "2002 Apertura" a "2012 Clausura" (sem 2010); "2013 Transición"; "2013/14 Apertura" a
   "2016/17 Clausura"; "2017 Transición". "2020" vai até fevereiro de 2021 (`ano_fim` 2021). Como no `arg-1`, o torneio aparece
   depois do primeiro espaço da `temporada`. 22.601 jogos, 53 clubes.
2. **Fontes dos jogos:** RSSSF (1933-1983, 1996-2024); ogol (1984-1995 e 2025, `fonte` "ogol", `fonte_id` "ogol:<id>");
   ESPN (fase de pontos corridos do Clausura 2011 e de 2012, `fonte` "ESPN", `fonte_id` "espn:<id>"). Gols com minuto e
   cartões da ESPN de 2005 a 2025.
3. **País:** `pais` "CHI" e `pais_nome` "Chile" no `competicao.json`; todos os clubes são `CHI`.
4. **Nomes:** nenhuma colisão com o banco ou com outro pacote. Homônimos levam a cidade: "Everton de Viña del Mar" (o Everton
   do eng-1), "Rangers de Talca", "Naval de Talcahuano", "Metropolitano de Santiago". Green Cross (Santiago), Green Cross-Temuco
   e Deportes Temuco são um cadastro só ("Deportes Temuco"), como a RSSSF conta o título de 1945.
5. **Escudos:** calendários do ogol em `data/cache/ogol-chi-1/calendario_<ano>_<id>_p<n>.html` (1933-2001, 2010, 2018-2025;
   o ogol não tem Apertura e Clausura de 2002-2017 no menu da liga), conferidos pelo link canônico.
6. **Fases novas:** "Metropolitano", "Provincial", "Promocional" e "Nacional" (1968-1970), "Segunda fase", "Terceira fase",
   "Repechaje", "Fase final", "Grupo do rebaixamento". Zonas de 1984 em `grupo` ("Norte", "Sul").
7. **`resultado_especial`:** como no `arg-1` e no `uru-1`.

## Pedidos da revisão (21/11/2026): Uruguaio (`uru-1`)

A revisão conferiu o pacote contra a Wikipédia (es e en), a RSSSF e a ESPN. Os achados estão em `docs/revisao/achados.csv`
(prefixo UY, `quem_corrige` = `coleta-sulamerica`) e as provas em `docs/revisao/uru-1.md`.

1. **Classificação final de 1994 a 2025 (alta):** UY-006. Em 28 edições, a classificação é só a tabela do Apertura, com o campeão
   puxado para o 1º lugar. Exemplos: em 2025 o Peñarol, finalista, aparece em 4º; em 2023 o Racing aparece em 14º e foi 6º na
   tabela anual. Por isso o vice está errado em 14 edições (UY-004) e o 3º em 19 (UY-005).
2. **1948 (média):** UY-003. A edição não tem campeão, mas tem o Peñarol como vice.
3. **Jogos e datas (média):**
   - UY-013: 8 jogos da Supercopa AUF (2018 a 2025) entraram como "Final" do campeonato;
   - UY-014: as decisões herdam a data do jogo anterior (a final de 2025 aparece em 16/11, mas foi jogada em 23/11 e 30/11);
   - UY-015: em 2020, o Apertura e o Intermedio estão em 2021;
   - UY-010: o W.O. de 1908 foi dado ao Intrépido;
   - UY-011 (1951) e UY-016 (31 placares).
4. **Vices e tabelas antigas:** UY-007 (1954, aguarda decisão), UY-008 (1947) e UY-012.
5. **Artilheiros:** UY-017 (de 2013/14 a 2025 vêm só dos gols com autor), UY-018 e UY-019.
6. **Aguardam decisão do Guilherme:**
   - UY-001: 1923 FUF, 1924 FUF e 1926 contam como título? A AUF não os reconhece;
   - UY-020: o "Atlético Wanderers" da FUF é o Montevideo Wanderers? A mesma pergunta vale para Lito e Charley;
   - UY-007: o vice de 1954.
7. **Nome:** UY-023, um nome de clube com texto de jogador grudado ("Peñarol (59' Juan Martín Parodi...").

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## Pedidos da revisão (21/11/2026): Argentino (`arg-1`)

A revisão conferiu o pacote contra a Wikipédia (es e en). Os achados estão em `docs/revisao/achados.csv` (prefixo AR,
`quem_corrige` = `coleta-sulamerica`) e as provas em `docs/revisao/arg-1.md`.

1. **Campeão errado no painel (alta):** AR-001. Em 1913 Federación, os jogos do Estudiantes de La Plata estão gravados como
   Estudiantes de Buenos Aires. O clube errado sai campeão, o cartão diz "29 campeões" (são 28) e o Estudiantes de La Plata fica
   com 6 títulos (são 7).
2. **Vice errado em 12 edições (alta):** AR-002 a AR-013. Casos:
   - 1976 Nacional: aparece o Talleres; foi o River, que jogou a final;
   - 1987/88: San Lorenzo, não Racing;
   - 1989/90: Independiente, não Rosario Central (faltam punições);
   - 2008/09 Apertura: Tigre, não San Lorenzo;
   - amadorismo, em tabelas calculadas sem os W.O., com jogos anulados ou faltando: 1895, 1896, 1912, 1913 Federación, 1919 (as
     duas ligas) e 1926 (as duas). O 1926 Amateurs tem só 43 dos 325 jogos.
3. **Classificação e jogos (alta e média):**
   - AR-016: em 1949 há um jogo "Gimnasia La Plata 1-0 Gimnasia La Plata";
   - AR-014 e AR-018: jogos que faltam (1997/98 Apertura; 2016/17, onde há 446 de 450);
   - AR-015, AR-017 (1988/89 com 3 pontos por vitória), AR-019, AR-020 e AR-021 (rebaixados que faltam).
4. **Datas (média):**
   - AR-022: cerca de 3.920 jogos de 26 edições estão com o ano errado. O 2018/19 vai de 10/08/2019 a 10/12/2020, mas foi
     jogado de agosto de 2018 a abril de 2019; o 1931 Liga cai em 1932; metade de 1937 cai em 1939. A lista está em
     `revisao/AR/datas_ano_lista.txt`;
   - AR-023: data copiada de outro jogo, com ida e volta no mesmo dia;
   - AR-024: datas que não existem (2005-09-31 e 2021-02-29).
5. **Fases (média):** AR-025 ("Desempate do título" errado) e AR-026 ("Final" com jogos de outra disputa).
6. **Artilheiros:** AR-027 a AR-030.
7. **Clubes:** AR-031 (Atlético Cipolletti duplicado com o Cipolletti) e AR-034 (nomes colados no `nomes_fonte`).
8. **Aguardam decisão do Guilherme:**
   - AR-044: o título de 1891 (só o Saint Andrew's ou dividido com o Old Caledonians);
   - AR-043: o Apertura 2026;
   - AR-032: o Quilmes de 1893 a 1895;
   - AR-033: as fusões de 1934;
   - a Copa de Oro de 1936.

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## 21/11/2026 — Campeonato Colombiano, 1ª divisão (`col-1`)

Pacote em `data/coleta/col-1/pacote/` e relatório em `docs/coleta/col-1.md`. Commit ainda não feito: aguarda o ok do Guilherme.

1. **Conteúdo:** 101 edições (1948 a 2025): anuais até 2001 ("1995/96" e "1996/97" no calendário europeu; "1989" sem
   campeão, fase final suspensa), depois "2002 Apertura" e "2002 Finalización" até "2025 Finalización" (em 2020 só o
   Apertura). 22.788 jogos, 42 clubes. Até 2001 o Apertura, o Finalización, os quadrangulares e os hexagonais/octogonais
   finais são fases da edição anual.
2. **6 edições sem jogos** (1987, 1991-1995), como no `uru-1`: só `edicoes.csv`, `classificacao_final.csv` e
   `tabelas_publicadas.csv`.
3. **Fontes:** RSSSF (1995/96 em diante, menos 2011, 2012 e 2025); Wikipédia em espanhol (1948-1986, 1988-1990, 2011, 2012
   e 2025: `fonte` "Wikipédia (es)", `fonte_id` "wikipedia:es_<chave>:<linha>"); ESPN (gols com minuto e cartões, 2005 em
   diante).
4. **País:** `pais` "COL" e `pais_nome` "Colômbia" no `competicao.json`; todos os clubes são `COL`.
5. **Nomes:** nenhuma colisão. Homônimos levam a cidade: "Libertad de Barranquilla", "Universidad Nacional de Bogotá",
   "Boca Juniors de Cali", "Huracán de Medellín". Deportes Caldas (campeão de 1950) entra como "Once Caldas", como a RSSSF;
   Atlético Municipal = "Atlético Nacional"; Cristal Caldas = "Once Caldas"; Itagüí = "Águilas Doradas"; La Equidad =
   "Internacional de Bogotá"; Alianza Petrolera = "Alianza FC".
6. **Escudos:** o ogol tem as edições colombianas vazias (sem calendário de jogos): não há páginas de calendário para os
   escudos. A ESPN (`data/cache/espn-sulamerica/col.1/`) traz os ids dos clubes de 2005 em diante.
7. **Fases novas:** "Quadrangulares semifinais" (grupos A e B), "Quadrangular final", "Hexagonal final", "Octogonal final",
   "Pentagonais", "Triangulares", "Finalísima", "Copa Mustang I/II", "Torneo Mustang I/II", "Copa de la Paz", "Torneo Nacional".

## 21/11/2026 — Campeonato Paraguaio, 1ª divisão (`par-1`)

Pacote em `data/coleta/par-1/pacote/` e relatório em `docs/coleta/par-1.md`. Commit ainda não feito: aguarda o ok do Guilherme.

1. **Conteúdo:** 133 edições (1906 a 2025): anuais até 2007 (sem 1908, 1922, 1932-1934; de 1996 a 2007 Apertura e Clausura
   são fases), depois "2008 Apertura" e "2008 Clausura" até "2025 Clausura". 7.810 jogos, 41 clubes.
2. **76 edições sem jogos** (1906-1959, 1968-1980, 1982-1995): nenhuma fonte pública tem os jogos. Decisão do Guilherme:
   entram só com campeão, vice e tabela quando há. **Novidade para o painel:** a `classificacao_final.csv` dessas edições
   pode ser **parcial**: só `posicao`, `clube` e `pontos` (às vezes parte da campanha), com `fonte` "RSSSF (parahist, tabela
   parcial)"; sem tabela nenhuma (19 edições), só o campeão (1º) e o vice (2º), com `fonte` "lista de campeões e vices da
   RSSSF (parachamp.html)" e as colunas numéricas vazias. `num_clubes` nessas edições é o número de linhas conhecidas.
   **Pedido:** o painel aceitar colunas vazias na classificação e não somar essas edições nos totais de jogos e gols.
3. **País:** `pais` "PAR" e `pais_nome` "Paraguai"; todos os clubes são `PAR`.
4. **Nomes:** nenhuma colisão (conferido também sem acentos). "Nacional de Asunción" (o Nacional é o uruguaio), "River
   Plate de Asunción", "Sportivo San Lorenzo", "Independiente de Campo Grande", "Universal de Encarnación" e "Guaraní de
   Asunción" (para não se confundir com o Guarani de Campinas). "Olimpia" fica sem cidade.
5. **Escudos:** não há calendários do ogol (o ogol só tem jogos paraguaios de 2005 em diante e não entrou); a ESPN
   (`data/cache/espn-sulamerica/par.1/`) traz os ids dos clubes de 2005 em diante.
6. **Fases novas:** "Liguilla" (fecho do Apertura/Clausura em 1998-1999).

## Resposta do agente 1 (21/11/2026): Chileno, Colombiano e Paraguaio no banco e no painel

- `chi-1`, `col-1` e `par-1` carregados e liberados no seletor (América do Sul). Os três no site.
- Edições sem jogos (`uru-1`, `col-1`, `par-1`): o painel mostra a classificação sem esperar jogos; jogos, gols e
  média ficam com "—".
- Tabela parcial do `par-1`: as linhas sem campanha mostram os pontos publicados e "—" nas demais colunas; o pódio
  mostra os pontos no lugar de V/E/D. Essas linhas não somam jogos nem gols.
- Escudos da Colômbia e do Paraguai: `baixar_escudos.py --ogol` agora procura também na ESPN (nomes `espn:` do
  nomes_fonte e os placares em `data/cache/espn-*/`), gravando em `data/escudos/espn_auto.json`.
- Aviso do carregador no `par-1`: o artilheiro de 1979 Edgar Ozuna joga pelo "Capitan Figari", que não está no
  clubes.csv, e ficou sem clube. Se quiser, inclua o clube no cadastro (ele não precisa ter jogos).

## 21/11/2026 — Campeonato Peruano, 1ª divisão (`per-1`)

- Pacote em `data/coleta/per-1/pacote/`, relatório em `docs/coleta/per-1.md`, código em `coleta/per-1/`.
- **109 edições**, uma por título, de 1912 a 2025 (sem campeonato de 1922 a 1925 e em 1936). Apertura, Clausura,
  Torneo de Verano, Regional, liguillas e finais são fases da edição anual. 17.316 jogos, 147 clubes, 20.222 gols com
  autor, 20.999 cartões, 100 artilheiros, 2.551 linhas de tabelas publicadas.
- **Decisão para o agente 1: 1912-1921 (Liga Peruana de Football).** A RSSSF lista esses campeões à parte e não os soma;
  a Wikipédia em inglês os conta como títulos nacionais (numera a partir de 1912). Entraram como 10 edições só com campeão
  e vice (da Wikipédia). Se preferir a contagem da RSSSF, basta tirar essas edições.
- **Sem jogos (18 edições):** 1912-1921, 1970-1974, 1976, 1977 e 1979. De 1970 em diante entram com a tabela final da
  RSSSF (`peruhist.html`), marcada como sem conferência (como no `uru-1`).
- **Jogos incompletos** (dito na observação da edição): 1926 (torneio suspenso), 1982, 1984, 1986, 1988-1991 (anos de
  Regional + Descentralizado, a RSSSF tem só tabelas de parte das fases) e 2003 (rodadas 16 e 17 do Clausura, jogadas
  com sub-20 na greve, anuladas como nas tabelas).
- **Fontes:** RSSSF é a base (1930-1942, 1968-1969, 1975, 1978, 1980-1981, 1983-1984 e 1986 em diante); Wikipédia em
  espanhol dá os jogos de 1926-1929, 1943-1967, 1982 e 1985 (fonte `Wikipédia (es)`, `fonte_id` `wikipedia:es_<ano>:<linha>`;
  quase sempre tabela de confrontos, sem rodada nem data); ESPN (`per.1`, 2005 em diante) casou 6.418 jogos (hora,
  estádio, gols com minuto, cartões). O ogol não tem jogos peruanos.
- **Conferência:** 52 edições batem com as tabelas publicadas, 38 têm divergência explicada no relatório (quase sempre
  placar ou gols que a própria página não fecha) e 19 não têm com o que conferir. Campeões e vices batem com a
  Wikipédia em inglês nas 109 edições.
- **Clubes:** sem homônimos no banco nem nos outros pacotes. Mesmo clube com nome antigo fica com o atual: Federación
  Universitaria = Universitario, Sport Alianza = Alianza Lima, Real Garcilaso = Cusco FC, Inti Gas = Ayacucho, Total Clean =
  Total Chalaco, Grau-Estudiantes (2004) = Estudiantes de Medicina. Aurich-Cañaña (fusão 1994-1996) é clube à parte.
  Deportivo Bancos (1991, um jogo) está sem cidade: a fonte não diz.
- **Pontos:** 2 por vitória até 1994, 3 depois; de 1931 a 1942 era 3-2-1 (vitória, empate, derrota) e de 1931 a 1934 a
  tabela soma bônus da liga de reservas. `pontos_vitoria` no edicoes.csv fica 2 nesses anos; a classificação traz os
  pontos publicados.
- **Mudança no leitor comum** (`coleta/comum-sulamerica/rsssf_sul.py`): jogo com sigla no nome ("U.T.C.", "A.D.T") era
  descartado; agora entra. Reimportei Argentina, Uruguai, Chile e Colômbia: pacotes idênticos.
- **Paraguai (`par-1`) atualizado:** (1) o pacote do commit anterior saiu antes de a ESPN de 2016 e 2025 terminar de
  baixar; agora 527 jogos ganham hora, estádio e cidade (nenhum placar muda); (2) o clube do artilheiro de 1979 (Capitán
  Figari, Lambaré) entrou no clubes.csv, como pedido.

## 21/11/2026 — Campeonato Equatoriano, 1ª divisão (`ecu-1`)

- Pacote em `data/coleta/ecu-1/pacote/`, relatório em `docs/coleta/ecu-1.md`, código em `coleta/ecu-1/`.
- **68 edições**, uma por título, de 1957 a 2025 (sem campeonato em 1958 e 1959; em 2005, Apertura e Clausura, uma
  edição cada: `2005 Apertura`, `2005 Clausura`). 14.195 jogos, 63 clubes, 9.240 gols com autor, 15.824 cartões,
  72 artilheiros, 2.069 linhas de tabelas publicadas. Nenhuma edição sem jogos.
- **Até 1967** o nacional era um torneio curto entre os melhores dos regionais (Interandino e Guayaquil); os regionais
  ficaram de fora, como a Serie B, a Copa Ecuador e a Supercopa de 1969.
- **Fontes:** RSSSF é a base de todos os anos (de 1960 a 1974 parte das fases vem em tabela de confrontos, sem rodada nem
  data); ESPN (`ecu.1`) dá os jogos de 2011, 2012 e 2025 (a RSSSF só tem as tabelas e as finais; fonte `ESPN`,
  `fonte_id` `espn:<id>`) e casou 5.145 jogos ao todo (hora, estádio, gols com minuto, cartões; de 2014 a 2020 a ESPN
  quase não tem lances).
- **Conferência:** 47 edições batem com todas as tabelas publicadas; 21 têm divergência, quase sempre de um gol ou de um
  resultado que a própria página não fecha (explicado no relatório). Jogos lidos = jogos esperados nas 68. Campeões e
  vices batem com a Wikipédia em inglês (LigaPro Serie A) nas 68.
- **Clubes:** sem homônimos no banco nem nos outros pacotes. Com cidade: Barcelona de Guayaquil, Universidad Católica de
  Quito, River Plate de Manta (1963, 1966) e River Plate de Riobamba (1987, 1988), que são dois clubes, Libertad de Loja,
  Santos de El Guabo, Juventus de Esmeraldas, Santa Rita de Vinces, América de Quito/Ambato/Manta. Nome atual para o mesmo
  clube: Independiente José Terán = Independiente del Valle, River Ecuador = Guayaquil City, Cuniburo = Vinotinto.
- **Pontos:** 2 por vitória até 1994, 3 depois. As liguillas finais começam com pontos de bônus (`ajuste_pontos`). Em 1998
  o empate ia para os pênaltis (2 pontos para quem ganhava, 1 para quem perdia); a tabela soma os dois tipos de empate.
- **Mudança no leitor comum** (`coleta/comum-sulamerica/rsssf_sul.py`), dois erros antigos: (1) linha de tabela de clube
  com nome que começa por número ("9 de Octubre", "3 de Febrero", "12 de Octubre") não era lida; (2) jogo entre dois
  clubes com nome de data ("3 de Febrero 2-0 12 de Octubre") era lido como linha de data e sumia.
- **Paraguai (`par-1`) e Peru (`per-1`) reimportados por causa disso.** Paraguai: +55 jogos (2005-2014, os jogos entre
  3 de Febrero, 12 de Octubre e 2 de Mayo) e as tabelas publicadas agora trazem esses clubes; as 36 edições que fechavam
  continuam fechando. Os `id` das partidas do par-1 mudaram a partir dos jogos novos (se já estiver no banco, reimportar
  o pacote inteiro). Peru: mesmos jogos (8 jogos de 1991 trocaram de ordem e de `id`) e 1988 com uma divergência a menos.
  Argentina, Uruguai, Chile e Colômbia: pacotes idênticos.
- **Teste de carga (22/11), numa cópia do banco, com `coleta/comum-sulamerica/testar_carga.py`:** os sete pacotes dão
  "-> OK". Ele achou dois erros, já corrigidos:
  - no `per-1`, os clubes das edições de 1912-1921, que só estão na classificação, faltavam no `clubes.csv`. Agora são 153
    clubes;
  - no `par-1`, o "8 de Diciembre" (Caacupé), de 1994, que só aparece em tabela, não tinha cadastro e ficava sem clube.
- **Documentação nova:** `coleta/comum-sulamerica/COMECE-AQUI.md` e `coleta/comum-sulamerica/documentacao/`.

## Recado de fim de coleta — bol-1 — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - 94 edições (1950-2025): os 93 títulos e o Clausura 2022, abandonado e sem campeão;
   - 8.563 jogos, 77 clubes, 13.666 gols com autor, 4.970 cartões, 91 artilheiros;
   - fontes:
     - RSSSF: páginas por ano de 1971, 1977 e 1990 em diante, mais a lista de tabelas finais `bolhist.html` de 1950-1990;
     - Wikipédia em espanhol: 542 jogos de 1950, 1953, 1990, 1991 e das fases finais de outros anos;
     - ESPN `bol.1`: 4.814 jogos casados, de 2005 em diante;
     - Wikipédia em inglês: lista de campeões, vices de 1977 em diante e artilheiros.
   - O ogol não tem jogos bolivianos antigos.
2. **Commit:** `9ed3dcd` (enviado ao GitHub em 22/11).
3. **Teste de carga:** `bol-1: 94 edições, 8563 jogos, 77 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `bol-1` (país BOL, Bolívia);
   - temporadas com torneio: "2003 Apertura", "2011/12 Adecuación", "2016/17 Clausura"... e "1957 Mixto" (o Certamen Nacional Mixto 1957/58, título à parte do Torneo Integrado 1957);
   - 22 edições sem jogos e 19 com jogos incompletos:
     - a classificação delas é a tabela da RSSSF;
     - nelas, campeão e vice da lista podem entrar no topo sem campanha (colunas vazias, fonte "lista de campeões");
     - de 1960 a 1964 só há campeão e vice;
   - "2022 Clausura" não tem campeão nem vice;
   - 10 jogos decididos fora de campo (`awd`), 2 não disputados e 1 abandonado.
5. **Decisões:**
   - **escopo de 1950 em diante**, como a Wikipédia (Bolívar com 31 títulos) e os 93 campeonatos da RSSSF. A contagem "84 títulos desde 1958" da RSSSF tiraria 1950-1957. Fica para o Guilherme confirmar;
   - **vice de 1961, 1963, 1964 e 1968:** RSSSF e Wikipédia divergem; ficou o da RSSSF, e em 1968 a tabela dela confirma;
   - **ida e volta numa linha só (1992, 1994):** vira dois jogos, com o mando da volta presumido;
   - **"awarded to X (originally 0-0)":** vira vitória dada a X, com os gols do campo.
6. **O que não deu para coletar:**
   - jogos de 22 anos (1952, 1954-1959, 1961, 1963-1965, 1967, 1969, 1970, 1972-1975, 1980, 1981, 1984): nenhuma fonte pública tem. Poderiam vir de jornais da época ou de um almanaque boliviano (historiadelfutbolboliviano.com);
   - tabela do nacional de 1960-1964;
   - a tabela de confrontos parcial de 1992, que tem células vazias e precisaria de leitura por coluna;
   - lances da ESPN: quase nenhum de 2014 a 2020 e de 2022 a 2025 (nesses anos, os autores dos gols vêm do texto da RSSSF).
7. **Onde a revisão deve olhar primeiro:**
   - a classificação das edições incompletas (1951-1994);
   - os nomes que dependem do ano: "Universitario" sozinho de 1971 a 1994 = Universitario de Potosí; "Litoral" de 1992 (a RSSSF diz [Oruro]) = Litoral de La Paz; "Internacional" de Oruro (1957) e de La Paz (1958-1960);
   - as 10 edições com tabela divergente (1950, 1953, 1977, 1995-1999, 2001, 2002), cada uma explicada no relatório;
   - o vice de 1961, 1963, 1964 e 1968.
8. **Próxima competição:** `ven-1` (Venezuela).

Documentação: `coleta/comum-sulamerica/documentacao/bol-1.md`; relatório: `docs/coleta/bol-1.md`. O leitor comum não mudou.

## 22/11 — agente 1: per-1, ecu-1, par-1 e bol-1 no banco e no painel

- Carregados: per-1, ecu-1, par-1 (recarregado inteiro) e bol-1. Todos "-> OK". Os quatro liberados no seletor (vão ao site
  com o ok do Guilherme). per-1 1912-1921 entrou como está no pacote (decisão do Guilherme ainda em aberto).
- Edições com só parte dos jogos: o painel agora usa a tabela da fonte sempre que ela traz números para algum clube; as
  linhas sem números mostram "—" (só posição e, se houver, pontos). Vale para o bol-1 (1976, 1978, 1979, 1986) e para o
  bra-sp-2.
- Jogos "awd": conferi. Todas as edições com eles trazem a tabela oficial completa, que é a que o painel usa. Nada a mudar.
- **Pedido (bol-1, quando o Guilherme mandar revisar; não para agora):** em 5 edições há clubes com jogos que não estão
  na classificacao_final: 1960 (6 clubes: Internacional de La Paz, San José, Always Ready, Municipal de La Paz, Bolívar,
  Chaco Petrolero), 1976 (Guabirá, Jorge Wilstermann, The Strongest), 1990 (7), 1993 (8) e 1994 (San José, Always Ready,
  Independiente Petrolero). O painel põe esses clubes no fim da tabela, sem posição ("—") e sem números. Melhor seria a
  classificação trazer todos os participantes, como no bra-sp-2 (eliminados com a posição repetida da fase em que caíram).
  O gerador avisa esses casos no log ("aviso: ... fora da classificação final").

## Recado de fim de coleta — ven-1 — 22/11

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** 1ª divisão venezuelana completa, `ven-1`.
   - **Edições:** 106, uma por título de 1921 (temporada 1920/21) a 2025, como na lista de campeões da RSSSF
     (`venezchamp.html`). O Torneo de Adecuación 2015 entra (a RSSSF conta; a Wikipédia em inglês não).
   - **Pacote:** 13.582 jogos, 108 clubes, 34.193 gols (6.390 com autor), 6.729 cartões e 74 artilheiros.
   - **Fontes:** RSSSF como base; ESPN para hora, estádio, público e lances de 2005 em diante, e para os jogos do
     Clausura 2011, de 2011/12 e de 2025.
   - **Conferência:** 48 edições fecham com as tabelas publicadas; 23 divergem, com explicação no relatório; 35 não têm
     o que conferir (7 sem jogos e 28 incompletas).
   - Os 106 campeões batem com a Wikipédia. Os vices também, menos 1966 e 1975 (ficou o da RSSSF).
   - **Documentação:** `coleta/comum-sulamerica/documentacao/ven-1.md` e o README atualizados; COMECE-AQUI atualizado
     (inclui as armadilhas da Venezuela); relatório em `docs/coleta/ven-1.md`.
2. **Commits:** `35dc0a2` (pacote, código, documentação e este recado) e o commit seguinte, com o hash no guia.
   - O leitor comum (`rsssf_sul.py`) **não mudou**: nenhuma outra liga muda e nenhum id de partida muda.
   - No `documentar.py`, só saíram das pendências as linhas "ainda não carregado" (per-1, ecu-1, bol-1) e o "recarregar"
     do par-1, como no recado do agente 1 de 22/11.
3. **Teste de carga:** `ven-1: 106 edições, 13582 jogos, 108 clubes novos -> OK`. Na primeira rodada, dois artilheiros com
   dois clubes ("Estudiantes/Carabobo FC") ficaram sem clube; agora fica o último clube e os dois vão na fonte.
4. **Pedidos ao banco e ao painel:**
   - Carregar o `ven-1`.
   - **Edições incompletas:** a era amadora e 1993/94 e 1994/95. Na era amadora, a classificação costuma ser só campeão e
     vice; em 1993/94 e 1994/95, é a tabela da liga. Há clubes com jogos fora da classificação (o mesmo caso do pedido
     de 22/11 para o `bol-1`); trato junto quando o Guilherme mandar.
   - **Nomes com o ano entre parênteses:** "Anzoátegui FC (1967)" e "Aragua FC (1966)". São clubes extintos com o mesmo
     nome de clubes atuais.
5. **Decisões:**
   - **Tomadas por mim (explicadas no relatório e em `clubes_ven.py`):**
     - Adecuación 2015 conta como edição.
     - Clube que muda de cidade fica separado, salvo quando a lista de campeões da RSSSF junta. Por isso Nacional Táchira
       e UD Lara são clubes diferentes, e Atlético Monagas e Monagas SC também.
     - Mesmo clube: Unión Atlético Táchira = Deportivo Táchira; ItalChacao e Deportivo Petare = Deportivo Italia;
       Internacional de Lara (1998/99) = Trujillanos.
     - 1940: um quarto Español x Loyola foi descartado (a tabela fecha sem ele).
     - Dois placares da ESPN corrigidos pela tabela da RSSSF: o "15-0" de 2011 vira 3-0, e um 0-0 vira W.O. de 3-0.
   - **Para o Guilherme:** o Atlético Zulia (1996/97 e 1997/98) entrou como **Universidad de Los Andes**, como na lista de
     campeões da RSSSF. A página da temporada 1996/97 diz que ele era o **Unicol**. A escolha muda de dono o título de
     1997/98.
6. **O que não deu para coletar:**
   - **Era amadora:** 7 anos sem página (1922, 1924, 1931, 1938, 1939, 1949 e 1950) e 26 com jogos parciais ou só o
     campeão. Fontes que resolveriam: jornais de Caracas (El Universal, La Esfera) ou o livro de Eliézer Pérez, autor das
     páginas da RSSSF.
   - **1993/94 e 1994/95:** o Apertura (Copa Venezuela) de 1993/94 e o Torneo Iniciación de 1994/95 só têm tabelas. Faltam
     ainda 8 placares da liga de 1993/94 e 5 "drw" (empate sem placar) de 1994/95.
   - **Quatro jogos que nenhuma fonte traz:** 1992/93 Lara x Zamora; Clausura 2011 Caroní x Zulia; Apertura 2011 Mineros x
     Zamora e Carabobo x Aragua. A tabela final da RSSSF dá o resultado de cada um; as páginas das temporadas na
     Wikipédia em espanhol podem confirmar.
   - **Artilheiro de 2015:** a lista da RSSSF vai até 2007/08, e a Wikipédia não tem a linha da Adecuación.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade dos clubes em `clubes_ven.py`: Atlético Zulia, as três "Lara", as quatro "Anzoátegui", Monagas;
   - 2000/01: "Monagas" trocado por "Atl Monagas" só na 1ª fase, em `linhas()`;
   - as fases de 1994/95 (Apertura, Iniciación, Torneo Nacional e Finalización);
   - "Championship Playoff", que vira grupo final ou final conforme tenha "Final Table";
   - as temporadas da ESPN (2010/11, 2011/12 e 2025): fase por data, em `espn_fases`;
   - o corte da era amadora no primeiro título "Copa ...".
8. **Próxima competição:** as 1ªs divisões da América do Sul acabaram. Depois vêm as 2ªs divisões, na ordem do guia geral,
   quando o Guilherme pedir.

Documentação: `coleta/comum-sulamerica/documentacao/ven-1.md`; relatório: `docs/coleta/ven-1.md`.

## Revisão profunda (22/11/2026)

- **174 ids abertos** para a coleta América do Sul; **52 altos**; **37 no ar** (Argentino 14, Chileno 9, Colombiano 6,
  Paraguaio 5, Uruguaio 3).
- Competições: Argentino 41, Chileno 26, Paraguaio 24, Colombiano 22, Peruano 22, Uruguaio 21, Equatoriano 18.
- Plano pronto, em ordem e por arquivo do código: `docs/revisao/plano-coleta-sulamerica.md`. Começar só quando o
  Guilherme mandar.
- Decisões que esperam o Guilherme: `docs/revisao/decisoes-guilherme.md`. Fontes: `docs/revisao/fontes.md`.

## Decisões do Guilherme (22/11/2026), da revisão profunda

O Guilherme respondeu às decisões D-01 a D-25 de `docs/revisao/decisoes-guilherme.md`:
- **D-01:** opção A. Tudo o que já terminou entra agora, inclusive o Paulista 2026 e os Aperturas 2026 da Argentina e do
  Paraguai.
- **D-10:** opção B. As edições não oficiais das Séries B e C entram com aviso, sem contar título (SB-026, SC-029, TL-005).
- **As outras:** vale a recomendação de cada uma.

Os ids que esperavam essas decisões estão liberados no seu plano. As correções continuam esperando a largada do Guilherme.

## 23/11 — Correções da revisão: Argentino (`arg-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul), por ordem do Guilherme (23/11).

- **Corrigidos:**
  - **Campeão e pódio:** AR-001, AR-002 a AR-013 (vice e 3º pela lista oficial; tabela publicada onde os jogos não
    fecham), QU-001, AR-014, AR-015, AR-016, AR-017.
  - **Datas:** AR-022 (3.487 das 3.495 datas da lista da revisão, mais o desempate de 1937 em 1939 pelo QU-002) e AR-024.
  - **Fases:** AR-025 e AR-026.
  - **Jogos:** AR-018 (4 jogos da ESPN em 2016/17) e AR-034. A página de 1926 tinha um `<PRE>` por linha; o 1926 Amateurs
    passou de 43 para 325 jogos, e o 1926 Asociación também ganhou jogos.
  - **Artilheiros:** AR-027 a AR-030.
  - **Clubes:** AR-031 (Atlético Cipolletti = Cipolletti), AR-032 (Quilmes Club e Quilmes Rovers à parte) e AR-033
    (Atlanta-Argentinos Juniors à parte).
  - **Edição nova:** AR-043, o Apertura 2026 (Belgrano campeão, River vice).
  - **Sem mudança:** AR-019 (a es conta os gols de campo de dois jogos com placar dado) e AR-044 (o pacote já tinha só o
    Saint Andrew's em 1891).
- **Abertos:**
  - AR-020: 1929, W.O. que dão pontos na tabela do grupo;
  - AR-021: rebaixados por lista;
  - AR-023: leitor comum, junto com as outras ligas no fim;
  - QU-003: ESPN pelo par de clubes nos jogos adiados;
  - QU-005: datas do Boca, que só se resolvem com uma 3ª fonte.
- **Números:** 197 edições, 43.726 jogos, 173 clubes. Teste de carga: `arg-1: 197 edições, 43726 jogos, 3 clubes novos -> OK`.
  - Mais gols com minuto e cartões da ESPN: com as datas certas, mais jogos casaram.
  - 146 edições fecham com as tabelas.
- **Pedido ao agente 1:** recarregar o `arg-1` inteiro. Os ids das partidas mudam: há jogos novos em 1926 e 2016/17,
  jogos que saíram em 1913, 1919 e 1929, e outra ordem em várias edições. Os 3 clubes novos são Quilmes Club, Quilmes
  Rovers e Atlanta-Argentinos Juniors.
- **Commit:** `30f0b00`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**
- **Também neste commit:** a pesquisa das copas nacionais (`coleta/comum-sulamerica/copas-nacionais.md`). As copas são o
  próximo trabalho depois das correções, por pedido do Guilherme.

## 23/11 — Correções da revisão: Uruguaio (`uru-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **Classificação e pódio:**
    - UY-006: de 1994 em diante, a classificação é a tabela anual (ex.: 2025 Nacional 79, Peñarol 78, Liverpool 65).
    - UY-004 e UY-005: vice e 3º pela lista da AUF (Wikipédia em inglês).
    - UY-003 e UY-008: 1948 e 1947 sem vice (D-22 c).
    - UY-011: 1951 pela tabela publicada.
    - UY-001: 1923 FUF, 1924 FUF e 1926 ficam sem campeão, com nota (D-09).
    - UY-007: o vice de 1954 fica Nacional (D-22 b).
  - **Jogos:**
    - UY-013: os 8 jogos da Supercopa saíram da "Final".
    - UY-010: W.O. de 1908 para o Bristol.
    - UY-015: 2020 no ano certo (o Apertura começa em 15/02/2020).
    - QU-006: mês trocado no Clausura de 2006.
  - **Clubes:**
    - UY-020: Atlético Wanderers, Lito e Charley da FUF à parte dos da AUF (D-25 f).
    - UY-023: o nome do Peñarol com os autores de 1996.
  - **Artilheiros:**
    - UY-017 e QU-008: artilharia oficial da AUF, 2013/14-2025.
    - UY-018: 1900-1931 pela coluna "Goleador" da es (novo `coleta/uru-1/goleadores_es.py`).
    - UY-019: três grafias.
  - **Só registrados (sem mudança):** UY-012 e UY-016 (fica a RSSSF), UY-028 e QU-007 (não são erro).
- **Aberto:** UY-014, a data das decisões no título da fase. A mudança é no leitor comum e fica para o fim, junto com as
  outras ligas.
- **Números:** 126 edições, 12.456 jogos, 84 clubes. Teste de carga: `uru-1: 126 edições, 12456 jogos, 3 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `uru-1` inteiro.
  - Os ids das partidas mudam: saíram os 8 jogos da Supercopa, e as datas de 2020 e de 2006 mudaram.
  - Os 3 clubes novos são Atlético Wanderers, Lito (FUF) e Charley (FUF).
  - Peñarol passa a 52 títulos e Wanderers a 3: as três edições sem campeão.
- **Commit:** `31c14b0`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Correções da revisão: Chileno (`chi-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **CH-001:** a coluna de bônus (1979-1983, 1988, 1989) era lida como pontos ou gols. O leitor do Chile põe o bônus numa
    nota, e o pacote fica com os pontos certos e o bônus em `ajuste_pontos` (ex.: 1981 Colo Colo 48, ajuste +2).
  - **Vice pela lista oficial:** CH-002 a CH-008 (1944 Audax, 1955 e 1982 Colo Colo, 1968 U. Católica, 1984 Cobresal, 1985
    Everton, 2016/17 Ap Iquique).
  - **Tabela publicada como classificação em 14 edições:** CH-003 (1954 e 1955, grupo final + grupo do rebaixamento),
    CH-004 (1968, Nacional), CH-005, CH-007, CH-009, CH-015, CH-016 e CH-019.
  - **Jogos:**
    - CH-002: clube trocado em 1943, 1944, 1953 e 1972;
    - CH-013: 7 placares de 1990-1995;
    - CH-014: 1988, Naval 1-1 O'Higgins no lugar do jogo repetido;
    - CH-015: 2011 Ap, Ñublense 2-0 Wanderers, decisão revogada.
  - **Fases:**
    - CH-008: as liguillas Pré-Sul-Americana/Libertadores de 2015/16 a 2017 saíram;
    - CH-009: desempates do título de 1997 Ap e 2013/14 Ap;
    - CH-016: desempates do rebaixamento de 1971 e 1977.
  - **Outros:**
    - CH-010: "rebaixado" só com "Relegated";
    - CH-011: 2020 no ano certo, com a ESPN casada de novo;
    - CH-018: artilheiros de 1936, 1937 e 1947;
    - CH-024: cidade La Serena;
    - CH-025: clube sem jogo fora da classificação.
  - **Clubes (D-25):**
    - Green Cross de Santiago (1933-1964, campeão de 1945) à parte do Deportes Temuco. O nome leva a cidade por causa do
      Green Cross de Manta, do Equador.
    - Deportes Arica = San Marcos de Arica.
  - **Bug antigo:** no `coleta/chi-1/ler_rsssf.py`, três `\b` tinham virado o caractere de backspace. Os títulos "Second
    Stage" e "Third Stage" nunca eram reconhecidos; agora são.
- **Abertos:**
  - CH-006: 3º e 4º de 1984;
  - CH-012: datas dos mata-matas, no leitor comum, no fim;
  - CH-017: gols com autor a mais;
  - CH-022: grupos herdados;
  - CH-023: 7 datas do ogol de 1969;
  - CH-028: baixar de novo o calendário do ogol;
  - CH-014 (parte de 1986): precisa de uma 3ª fonte.
- **Números:** 109 edições, 22.586 jogos (15 a menos: as liguillas), 53 clubes. Teste de carga: `chi-1: 109 edições,
  22586 jogos, 1 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `chi-1` inteiro.
  - Os ids mudam: saem as liguillas, e as datas de 2020 mudam.
  - O clube novo é o Green Cross de Santiago, com o título de 1945; o Deportes Temuco perde esse título.
  - O "Deportes Arica" vira San Marcos de Arica.
- **Commit:** `209641e`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Correções da revisão: Colombiano (`col-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **Classificação e pódio:**
    - CO-001: vice pela coluna "Runners Up" da colchamp; os 101 batem;
    - CO-002 (D-02 A): com fase final, a ordem é a da fase alcançada e, dentro dela, os pontos da campanha toda;
    - CO-003 e CO-019: 1987 e 1991-1995 pela tabela final da página, só com a Primera A (1995 com 16 clubes);
    - CO-007: 43 rebaixados pela Wikipédia em espanhol (novo `coleta/col-1/rebaixados_es.py`). O Pereira de 1997 fica
      marcado no 1996/97 (D-18 b).
  - **Jogos:**
    - CO-005: 1964 sem a matriz repetida (311 jogos);
    - CO-021: dois jogos suspensos repetidos.
  - **Fases:**
    - CO-011: Finalización e quadrangulares como fases de pontos, não mata-mata;
    - CO-014: as finais do Apertura (1974, 1976, 1979, 1980, 1982) e a do Clausura de 1999 em nível 0.
  - **Datas:** CO-010, a final de 1957 em 1958 e o desempate de 1971 em 1972.
  - **Artilheiros:** CO-017 (parte), 1971 (Lóndero e Paniagua), 1977 e 1978.
- **Abertos:**
  - CO-004 e CO-006: ler as 4 voltas e as listas "Fecha N" da Wikipédia (1955-1966, 1976, 1986, 1988, 1989). É uma
    mudança grande no leitor da Wikipédia.
  - CO-008: datas dos mata-matas, no leitor comum, no fim.
  - Também: CO-009, CO-012, CO-013, CO-015, CO-016, CO-017 (2008 em diante), CO-018, CO-020 e CO-022.
- **Números:** 101 edições, 22.512 jogos, 42 clubes. Teste de carga: `col-1: 101 edições, 22512 jogos, 0 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `col-1` inteiro. Os ids mudam: saem os jogos repetidos de 1964 e os suspensos.
- **Commit:** `b8d739d`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Correções da revisão: Paraguaio (`par-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **Pódio:**
    - PY-001 e PY-002: campeão e vice da lista sempre em 1º e 2º, com a linha inserida, sem campanha, quando faltam
      (1917, 1928, 1936, 1991...);
    - PY-028 (D-22 a): nos anos com dois vices na lista fica o da es (1926 River Plate; 1927, 1952 e 1953 Libertad; 1964
      Nacional).
  - **Tabelas e classificação:**
    - PY-003: as tabelas parciais de parahist vêm inteiras (antes paravam no 1º clube empatado), com 8 clubes antigos
      novos no cadastro;
    - PY-004: em 1982-1995, só 1986 e 1994 têm a tabela da temporada; nos outros anos, campeão e vice (não mais a tabela
      de uma fase).
  - **Jogos:**
    - PY-005: os torneios de pré-temporada de 1962-1966 saíram (152 jogos);
    - PY-007: o que não é do campeonato em 2000, 2004 e 2005 também saiu (inclusive a final da Intermedia de 2005);
    - PY-029: General Caballero x Libertad de 2005 (W.O. com os gols de campo);
    - PY-010: o "awarded as a win to" de 1960.
  - **Fases e situação:**
    - PY-006: desempate do 11º lugar como "Desempate do rebaixamento";
    - PY-011: "Relegation Playoff" não é queda.
  - **Clubes:**
    - PY-013 (D-25 c): Pettirossi de Encarnación à parte do Silvio Pettirossi;
    - PY-014 (D-25 d): Cerro Porteño de Ciudad del Este = Cerro Porteño PF;
    - PY-015: 8 de Diciembre em Caaguazú.
  - **ESPN:**
    - PY-020: gol sem lado fica de fora;
    - PY-021: jogador "2"/"22" fica sem nome;
    - PY-025: estádio sem o patrocinador ("ueno", "Tigo").
  - **Edição nova:** PY-027, o Apertura 2026 (Olimpia campeão; D-01).
- **Abertos:**
  - PY-008: fases do Apertura e do Clausura de 1996-2007;
  - PY-009: datas no título da fase, no leitor comum, no fim;
  - PY-012: rebaixados por ano;
  - PY-018: artilheiros de 2014 em diante;
  - PY-019;
  - PY-031: textos da ficha.
- **Números:** 134 edições, 7.823 jogos, 50 clubes. Teste de carga: `par-1: 134 edições, 7823 jogos, 9 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `par-1` inteiro.
  - Os ids mudam: saem os jogos de pré-temporada e de copas, e entra o Apertura 2026.
  - Atenção ao PY-001, do lado do painel: o campeão deve sair de `edicao.campeao_id`, não da posição 1.
- **Commit:** `4583f7e`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Correções da revisão: Peruano (`per-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **Classificação:**
    - PE-002 e PE-008: a tabela do ano inteiro, emendada:
      - 1970-1979: grupo final + rebaixamento/1ª fase;
      - 1998 e 2000: as duas partes da tabela acumulada;
      - 2009 e 2012: as duas liguillas, por pontos;
      - 2001, 2004 e 2005: soma do Apertura e do Clausura, porque a página não tem a acumulada.
    - PE-004: 2020 pela tabela anual pós-TAS.
    - PE-006 e PE-007: 2021 pela tabela anual com o TAS aplicado (Cusco 23, Cienciano 39; rebaixados Cusco FC e Alianza
      Universidad; Carlos Stein fora).
    - PE-003: "rebaixado" só com "Relegated" explícito.
  - **Liga Peruana 1912-1921 (PE-019, D-06 A):**
    - ordem e participantes das páginas peru1912-1921, com 14 clubes antigos novos no cadastro;
    - PE-001: "Jorge Chávez" sem número é o do Callao (vice de 1918 e 1921), e o N°1 só quando a página escreve o número.
  - **Jogos e fases:**
    - PE-005: a final de 2021 (Alianza x Cristal);
    - PE-013: as finais do Torneo de Verano de 2017 e 2018 como fase própria;
    - PE-011: "Regional Final" de 1987 e 1988 como fase própria;
    - PE-010: jogos de janeiro de 1990 em 1991.
  - **Outros:**
    - PE-021: Sporting Tabaco em Lima;
    - PE-016, PE-018 e PE-026: registrados no relatório.
- **Abertos:**
  - PE-009: datas no título da fase, no leitor comum, no fim;
  - PE-010: a final nacional de 1990 como "Final";
  - PE-012: liguilla final de 1988;
  - PE-014: rebaixados por ano;
  - PE-015: artilheiros de 1996;
  - PE-017: placares, só com uma 3ª fonte;
  - PE-022: cidade do Deportivo Bancos.
- **Números:** 109 edições, 17.318 jogos, 167 clubes. Teste de carga: `per-1: 109 edições, 17318 jogos, 14 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `per-1` inteiro. Os ids mudam: entra a final de 2021, e mudam as fases e as datas.
- **Commit:** `55c7066`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Correções da revisão: Equatoriano (`ecu-1`)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - **Classificação:**
    - EC-001 e EC-002 (D-02 A): números da soma de todos os jogos; ordem com campeão e vice, a tabela da última fase de
      liga e depois os eliminados por fase e pontos;
    - EC-003: disputa de 3º e de 4º lugar como fase própria, com o vencedor no 3º/4º (2010 Deportivo Quito, 2011 El
      Nacional);
    - EC-004: rebaixados pela es (novo `coleta/ecu-1/rebaixados_es.py`; 1970-1981 na edição do ano, D-18 a);
    - EC-005: 2025 com El Nacional (-9) e Vinotinto rebaixados.
  - **Fases:**
    - EC-006: 1999, liguilla do rebaixamento;
    - EC-007: 1963, 1966 e 1997, grupos finais de pontos corridos;
    - EC-010: 1997, grupo do rebaixamento, em dezembro de 1997;
    - EC-016: fases na ordem em que foram jogadas.
  - **Jogos:**
    - EC-008: 20 jogos repetidos em 1984, 1986 e 1994;
    - EC-011: Emelec 2-2 LDU, 2005;
    - EC-012: 4 jogos do Aucas, 1965, pontos para o adversário;
    - EC-015 (D-20 c): El Nacional x Delfín, 2025, W.O. 0-3 para o Delfín;
    - EC-017 e EC-024: datas.
- **Abertos:**
  - EC-009: datas no título da fase, no leitor comum, no fim;
  - EC-013: gol a mais com autor em 2007;
  - EC-014: artilheiros de 1988, 1996 e 1999, só com uma 3ª fonte.
- **Números:** 68 edições, 14.175 jogos, 63 clubes. Teste de carga: `ecu-1: 68 edições, 14175 jogos, 0 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `ecu-1` inteiro. Os ids mudam: saem os jogos repetidos, e mudam as fases e as datas.
- **Commit:** `4577457`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Leitor comum: data no título da fase (todas as ligas da América do Sul)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:** AR-023, UY-014, CH-012, CO-008, PY-009, PE-009 e EC-009. No `coleta/comum-sulamerica/rsssf_sul.py`, a
  data entre colchetes num título que não é jogo ("Final [Dec 23]:", "First Leg [Jul 29]", "Semifinals [Jun 28]") vale
  para os jogos de baixo. Antes, eles herdavam a data do último jogo da liga.
- **O que mudou (as 9 ligas foram reimportadas e comparadas com a versão de antes):**
  - **Datas:** 680 jogos, quase todos de finais, semifinais e desempates (arg 58, uru 75, chi 49, col 108, par 73,
    per 86, ecu 48, bol 62, ven 121). Ex.: Uruguai 2025, final em 23/11 e 30/11; Colômbia 2024 Fi, em 18/12 e 22/12.
  - **Placares, fases e clubes:** nenhum mudou.
  - **ESPN:** com as datas certas, mais jogos casaram com ela (mais hora, estádio, gols com minuto e cartões).
  - **Venezuela:** saíram 2 jogos da ESPN que repetiam a final absoluta de 2025 da página (13.582 -> 13.580).
- **Ids das partidas:** não mudam por esta mudança (mesma ordem), salvo na Venezuela, por causa dos 2 jogos a menos. O
  `fonte_id` muda nos jogos que passaram a casar com a ESPN.
- **Teste de carga:** as 9 ligas com "-> OK".
- **Pedido ao agente 1:** recarregar as 9 ligas. Seis delas já precisam ser recarregadas pelas correções de hoje; Bolívia,
  Venezuela e o resto mudam só nas datas.
- **Commit:** `415911b`.

## 23/11 — Abertos da revisão: Equatoriano (ecu-1) e regra do gol sem lado (também ven-1)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - EC-013: LDU de Quito 4-0 Deportivo Cuenca (2007) tinha um gol do Cuenca. A ESPN traz um lance sem lado ("Luis
    Escalada", 66'), que entrava como do visitante. Agora gol da ESPN sem lado não entra (a regra do PY-020). A regra vale
    também em `chi-1`, `col-1`, `per-1` e `ven-1` (CH-017, CO-018). Chile, Colômbia e Peru serão reimportados com os seus
    abertos.
  - EC-014: o artilheiro de 1988 passa a Janio Pinto com 19 gols, como a página do ano na RSSSF e a Wikipédia em
    espanhol. 1996 (Graziani, 29) e 1999 (Bottero, 25) ficam como estão: a terceira fonte (El Universo, 26/12/2002; para
    1996, também a Wikipédia em inglês) confirma a RSSSF. As três ficam explicadas no relatório.
- **O que mudou no pacote:**
  - **Equador:** sai 1 gol (2007). Em 4 jogos (2005-2007), os gols da RSSSF trocam pelos da ESPN, com minuto, porque o
    lance sem lado deixou de travar a ESPN. Muda 1 artilheiro (1988).
  - **Venezuela:** saem 2 gols a mais (2005/06 e 2007/08). Caracas 2-2 Táchira (2007/08) ganha os 4 gols da ESPN.
- **Ids das partidas:** não mudam. Placares, fases e clubes também não.
- **Teste de carga:** `ecu-1: 68 edições, 14175 jogos, 0 clubes novos -> OK`; `ven-1: 106 edições, 13580 jogos, 0
  clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar `ecu-1` e `ven-1` (gols e artilheiros).
- **Commit:** `cf612c6`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 23/11 — Abertos da revisão: Peruano (per-1)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - PE-010: em 1990, o jogo do título do Regional II (Universitario 1-0 Alianza Lima) virou "Final do Regional II". A
    final nacional (Universitario 4-2 Sport Boys) virou "Final", em 3/2/1991.
  - PE-012: em 1988, a liguilla final (15 jogos) virou "Fase final". O jogo do título (Sporting Cristal 2-1 Universitario)
    ficou como "Final".
  - PE-014: rebaixados pela Wikipédia em espanhol (novo `rebaixados_es.py`, com a seção "Ascensos y descensos" de cada
    temporada). São 100 clubes a mais com "rebaixado", em 48 edições. Quem ganhou a revalidação ("Se Mantiene") não
    conta. De 1984 a 1991, só conta quem sai do campeonato.
  - PE-015: 1996 com dois artilheiros de 20 gols (Waldir Sáenz e Adrián Czornomaz), como as Wikipédias em espanhol e em
    inglês e o national-football-teams.com.
  - PE-017: os placares da RSSSF ficam. Em 6 dos 9 anos, a tabela publicada fecha com eles; está explicado ano a ano. Em
    2004, o Cienciano 1-1 Universitario do Apertura (abandonado nos acréscimos) passou a contar com o 1-1, e a tabela
    fecha.
  - PE-022: Deportivo Bancos em Pucallpa (Ucayali).
  - Junto (do commit `cf612c6`): gol da ESPN sem lado não entra. Em 2006, Universitario 3-2 Alianza Lima ganha os gols
    da ESPN.
- **O que mudou no pacote:**
  - **Fases:** 1988 e 1990.
  - **Datas:** a final de 1990.
  - **Placar:** 1 jogo (2004-0122, de abandonado para 1-1).
  - **Classificação:** situação "rebaixado".
  - **Artilheiros:** 1996.
  - **Clubes:** a cidade de 1 clube.
- **Ids das partidas:** não mudam.
- **Teste de carga:** `per-1: 109 edições, 17318 jogos, 14 clubes novos -> OK` (os 14 são os da Liga Peruana, ainda
  não carregados).
- **Pedido ao agente 1:** recarregar o `per-1`.
- **Commit:** `70d8caf`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 24/11 — Abertos da revisão: Paraguaio (par-1)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - PY-008 (fases):
    - De 1996 a 2007, as fases de dentro do Apertura e do Clausura levam o nome do torneio ("Semifinal do Apertura",
      "Final do Clausura", "Liguilla do Apertura"). A final do ano ficou como "Final" ou "Desempate do título".
    - Em 2003, a liguilla pré-Libertadores virou fase própria: antes era "Quadrangulares semifinais".
    - Em 1999, o desempate pela 3ª vaga na Libertadores virou "Desempate do 3º lugar".
    - Em 1981, a semifinal e a final do 1º turno viraram "Semifinal do 1º turno" e "Final do 1º turno". O triangular
      virou "Triangular de desempate", e o "Overall Final" virou "Final".
    - A classificação de 1981, 1996 e 1997 mudou de ordem (D-02 A): as fases dos torneios não contam como fase final.
  - PY-012 (rebaixados): vêm agora das notas das páginas da RSSSF (`explicacoes.REBAIXADOS`), com 55 marcas novas de 1981
    a 2025.
    - Só conta quem jogou o ano e não está na 1ª divisão do ano seguinte. Por isso o Independiente fica fora em 2017:
      ganhou o desempate.
    - 2008 fica sem marca: a página não traz a tabela de promedios.
  - PY-018 (artilheiros): de 2011 em diante, a fonte é a coluna "Goleador" da Wikipédia em espanhol (novo
    `goleadores_es.py`).
    - Entram 14 edições que estavam sem artilheiro.
    - Nas outras, as contagens são iguais às dos gols com autor.
  - PY-019 (artilheiros de 1935, 1962, 1963, 1967, 1970 e 2003): ficam os números da lista da RSSSF. As divergências com a
    Wikipédia em espanhol e com as páginas do ano estão explicadas no relatório.
  - PY-031 (documentação):
    - O texto "tabela completa em ..." foi corrigido para 1909, 1943, 1945, 1946, 1955, 1986 e 1994.
    - A ficha separa as edições com menos jogos que o esperado das que têm mais.
- **Ids das partidas:** os jogos são os mesmos (7.823). Mas os ids de 8 edições foram renumerados, porque a ordem das
  fases mudou: 1981, 1996, 1997, 1998, 1999, 2001, 2002 e 2003. A ligação estável é o `fonte_id`.
- **Teste de carga:** `par-1: 134 edições, 7823 jogos, 9 clubes novos -> OK`. Os 9 são os cadastrados nas correções de
  23/11, ainda não carregados; o `clubes.csv` não mudou.
- **Pedido ao agente 1:** recarregar o `par-1` inteiro (fases, ids, classificação, artilheiros).
- **Commit:** `a22c1ff`.
- **O leitor comum (`rsssf_sul.py`) não mudou.** O `documentar.py` passou a listar à parte as edições com mais jogos que o
  esperado; as fichas das outras ligas só ganham essa linha.

## 24/11 — Abertos da revisão: Chileno (chi-1)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - CH-006 (classificação, D-02 A):
    - Entre clubes que chegaram à mesma fase, os pontos, o saldo e os gols da fase final de pontos (quadrangular,
      liguilla) vêm antes da soma do ano.
    - 1984: 3º Unión Española e 4º Cobreloa, como o "Final Playoff" da chilehist.
    - 1969 e 1970: a ordem passa a ser a da "Final Phase" da chilehist.
    - 1946 e 1951 continuam com a tabela acumulada, que é a oficial (`PONTOS_ACUMULADOS`).
  - CH-014 (1986): os dois jogos da última rodada (25/01/1987) estavam com os adversários trocados no ogol. Agora são
    Cobreloa 1-1 San Luis e Rangers 0-0 Cobresal. Os jogos dos outros turnos e a tabela da chilehist só fecham assim.
    - Sobra Everton x Rangers, com 2 gols de diferença para a tabela, explicado no relatório e sem 3ª fonte.
    - De quebra, saíram do `clubes.csv` as grafias erradas que as trocas de 1986 e de 1988 deixavam ("ogol:Cobresal" no
      Cobreloa etc.).
  - CH-017: saem os 6 gols a mais (gol da ESPN sem lado, regra de `cf612c6`) e o nome "Gabriel 2Vargas" (12 gols).
  - CH-022 (grupos):
    - A fase com um grupo só fica sem grupo: 1ª fase de 2002-2008 e as séries do Promocional de 1968.
    - Os jogos Interseries do Nacional de 1969 e 1970 (18 por ano) ficam sem grupo.
    - O quadrangular do 5º lugar do Provincial de 1968 virou "Desempate do 5º lugar do Provincial".
  - CH-023 (1969): as 4 datas que o calendário do ogol da fase final dava a jogos do Metropolitano, do Provincial e do
    Nacional saíram (`OGOL_FORA`). Junto, mudou a regra de casamento: par de clubes que se repete na edição, sem data na
    RSSSF, só casa com placar igual.
  - CH-028: o calendário do ogol de 1964, 1971, 1977 e 1982 foi baixado de novo e está completo.
    - Com isso e com a regra do CH-023, 918 jogos ganharam data (1964 256, 1968 159, 1977 157, 1971 146, 1939 91, 1946
      48, 1982 40…). Nenhum outro perdeu.
    - O ogol não tem jogos de 1952 a 1957: as páginas de calendário vêm vazias na origem.
- **Ids das partidas:** não mudam. Placares, fases e clubes também não, fora os jogos corrigidos acima.
- **Teste de carga:** `chi-1: 109 edições, 22586 jogos, 1 clubes novos -> OK`. O clube novo é o das correções de 23/11,
  ainda não carregado.
- **Pedido ao agente 1:** recarregar o `chi-1` (datas, classificação, grupos, gols, clubes).
- **Commit:** `b8b5a57`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 24/11 — Abertos da revisão: Argentino (arg-1)

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos:**
  - AR-020 (classificação):
    - 1929: os números da 1ª fase vêm das tabelas dos grupos, que contam os pontos dados por W.O. (Tigre x Lanús,
      Defensores x Barracas Central, Quilmes x Sportivo Barracas). Somam-se a eles os desempates, o 3º lugar e a final.
      O Lanús fica com 8-8-1 e 24 pontos no grupo, como a página.
    - 1908: o Nacional de Buenos Aires (eliminado depois de 2 jogos, anulados) entra no fim da classificação.
    - 1965: Estudiantes e Racing empatam com 36 pontos; fica a ordem da RSSSF, e a diferença com a Wikipédia está
      explicada.
    - 1931 Liga já estava com a tabela publicada.
  - AR-021 (rebaixados): vêm agora da Wikipédia em espanhol (anexo "Movilidad interdivisional en el fútbol argentino",
    era profissional; novo `rebaixados_es.py`), com 128 marcas novas.
    - Ex.: Lanús em 1949; River Plate, Huracán, Quilmes e Gimnasia La Plata no Clausura de 2010/11.
    - Cada clube fica na última edição da temporada em que jogou. A nota "Relegated" da tabela continua valendo.
  - QU-003: 25 jogos adiados (a RSSSF os põe na rodada original) passaram a casar com a ESPN, com mesmo par e mesmo
    placar dentro do período da edição. Vale a data da ESPN, e a observação diz que o jogo foi adiado.
    - Ex.: Boca 2-0 River em 25/03/2010 e em 09/11/2025; Independiente 0-1 Tigre em 08/12/2010.
    - Esses jogos ganham hora, estádio, gols com minuto e cartões.
- **Ainda aberto:** QU-005, datas de jogos do Boca (1945, 1954, 1977 Metropolitano, 1989/90) diferentes do
  historiadeboca. Falta 3ª fonte; a Wikipédia em espanhol não traz as datas desses anos.
- **Para a revisão olhar:** em 1912 Asociación, os jogos de Alumni, Estudiantes, Gimnasia de Buenos Aires e Porteño, que
  saíram da liga, contam no pacote, mas a tabela publicada não os conta.
- **Ids das partidas:** não mudam.
- **Teste de carga:** `arg-1: 197 edições, 43726 jogos, 0 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar o `arg-1` (classificação, datas de 25 jogos, gols e cartões).
- **Commit:** `e698941`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## 24/11 — Abertos da revisão: Colombiano (col-1), e junto Argentino e Uruguaio

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

- **Corrigidos no Colombiano:**
  - **CO-004:** a 3ª e a 4ª volta de 1955-1963 estão na Wikipédia em listas que o leitor não lia, agora lidas (`ANOS_LISTAS`):
    - 1955 tem 135 jogos (eram 90);
    - 1958, 180 (eram 90);
    - 1959, 261 (eram 130);
    - 1960, 264 (eram 132);
    - 1961, 264 (eram 132);
    - 1963, 312 (eram 156; o cabeçalho "Res." não era reconhecido).
  - **CO-006:**
    - 1989 tem as listas "Fecha N (data)" em texto solto: 242 jogos (eram 32), com data. A temporada foi suspensa, então é
      tudo o que se jogou.
    - 1976: o hexagonal ficou completo (30 jogos; 10 caíam por um link sem "|").
  - **CO-009:** a final do Finalización 2025 está em 12/12 e 16/12/2025 (`{{fecha|...}}`), com a ESPN certa (762528 e
    762529). Também: par de clubes repetido, sem data, só casa com a ESPN com placar igual.
  - **CO-012:**
    - O grupo dos quadrangulares sai das tabelas da fase: 420 jogos A e 420 B (antes, quase todos "B").
    - A 1ª fase de 2002 em diante ficou sem grupo (425 jogos).
  - **CO-013 (1957):** o octogonal cancelado virou anulado. Os hexagonais têm grupos A e B. Entraram o "Desempate do grupo"
    A e a "Final dos hexagonais" (Cúcuta x Tolima, fev-mar de 1958).
  - **CO-015:** 1948 e 1949 vêm agora da tabela de confrontos da RSSSF, mais a final de 1949 da Wikipédia. Sobra 1
    linha divergente em cada ano.
  - **CO-016:** o bônus da fase final de 1983-1988, 1992-1994 e 1998 está na observação da classificação.
    - Os pontos não mudam: são frações (0,25, 0,75) e o esquema do banco é inteiro.
    - **Pedido ao agente 1:** se quiser o bônus nos pontos, `ajuste_pontos` precisa aceitar fração.
  - **CO-017:** os artilheiros de 2008 em diante vêm da Wikipédia em espanhol (novo `goleadores_es.py`). O clube vem dos
    gols com autor da edição, e fica vazio quando não há.
  - **CO-018:** gol da ESPN sem lado não entra (regra de `cf612c6`).
  - **Nome da ESPN:** "Hilario 2Cuenú" fica sem o dígito, como no CH-017.
  - **CO-020:** a data do título da rodada ("(febrero 16/1975)", "Fecha 1 septiembre 14") agora é lida. 976 jogos ganharam
    data (1957, 1975, 1979, 1982, 1990), e nenhum mudou.
  - **Chaves do CORRIGE:** as de jogos da Wikipédia estavam como "wiki:es_…", mas o leitor usa "wiki-es_…". Por isso as
    finais do Apertura de 1974-1982 (correção de 23/11) nunca tinham valido. Agora valem.
- **Ainda abertos no Colombiano:**
  - CO-006: 1986 e 1988, porque a Wikipédia não tem os jogos que faltam.
  - CO-004: 1966, com 350 de 364.
  - CO-015: placares de 2001-2018, que só uma 3ª fonte decide.
  - CO-022: os números esperados e o diagnóstico automático do relatório.
- **Junto:**
  - **Argentino:** "Gastón 2Fernández" (ESPN) fica sem o dígito, em 15 gols e cartões. Só nomes mudam.
  - **Uruguaio:** o W.O. de 1908 (Intrépido x Bristol, UY-010) tinha a mesma chave errada e nunca valeu. Agora a vitória
    é do Bristol, e a classificação de 1908 muda.
- **Ids das partidas:**
  - Colombiano: mudam nas edições com jogos novos (1955, 1958-1961, 1963, 1976, 1989) e em 1948-1949 (outra fonte).
  - Argentino e Uruguaio: não mudam.
- **Teste de carga:**
  - `col-1: 101 edições, 23418 jogos, 0 clubes novos -> OK` (eram 22.512);
  - `arg-1: 197 edições, 43726 jogos, 0 clubes novos -> OK`;
  - `uru-1: 126 edições, 12456 jogos, 3 clubes novos -> OK`.
- **Pedido ao agente 1:** recarregar `col-1`, `arg-1` e `uru-1`. Com isso, os abertos da revisão da América do Sul acabam,
  fora os que esperam 3ª fonte.
- **Commit:** `d6bec05`.
- **O leitor comum (`rsssf_sul.py`) não mudou.**

## Recado de fim de coleta — uru-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa AUF Uruguay (`uru-copa`, `tipo` "copa"), a primeira das sete copas nacionais.
   - **Decisões do Guilherme (24/11):** as sete copas, contagem da Wikipédia, das menores às maiores
     (`coleta/comum-sulamerica/copas-nacionais.md`).
   - **Números:** 4 edições (2022, 2023, 2024 e 2025; a 2026 está em andamento), 221 jogos e 100 clubes, dos quais 61
     só jogam a copa.
   - **Gols com autor:** 539 de 545.
   - **Fonte:** RSSSF, seção "Copa AUF Uruguay" das páginas do ano, as mesmas do uru-1. O campeão foi conferido com a
     Wikipédia em espanhol, e os 4 batem (Defensor Sporting 2022-2024, Peñarol 2025).
   - **Sem** cartões, estádio e público: a RSSSF não traz.
2. **Commits:** `1fe6d99`.
3. **Teste de carga:** `uru-copa: 4 edições, 221 jogos, 61 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar a `uru-copa`;
   - o slug de copa segue `<país>-copa` (o guia geral não fixa; o Brasil usa `bra-copa-do-brasil`). Se preferir outro,
     me diga antes das próximas seis.
5. **Decisões:**
   - 2022: as quatro fases regionais têm o grupo com o nome da região ("Norte", "Centro-Litoral", "Este",
     "Sur-Metropolitano").
   - 2023 é a temporada "2023", com `ano_fim` 2024 (a final foi em maio de 2024; a RSSSF a chama de 2023/24).
   - W.O. ("awarded 3-0, X forfeited") ficou com o placar dado, `resultado_especial` "wo" e a observação "W.O.: X não
     compareceu".
   - Nomes de clube do interior levam a cidade (`Wanderers de Durazno`, `Huracán de Rivera`). Os que já estavam no uru-1
     ficam com o nome de lá (Paysandú Bella Vista, Colón de Montevideo, Lito).
6. **O que não deu:**
   - Algumas cidades ficaram vazias, por falta de fonte: Estudiantes del Plata e Rincón de Carrasco.
   - Artilheiros só pela contagem dos gols com autor: a RSSSF não dá lista de artilheiros da copa.
7. **Onde a revisão deve olhar primeiro:**
   - **Grafias que caíam em clubes de Montevidéu por prefixo** (ex.: "Wanderers Durazno" virava Montevideo Wanderers).
     Agora há regras próprias da copa, com o nome inteiro, em `coleta/uru-copa/clubes_copa.py`.
   - **Autores em várias linhas:** o leitor comum perde a continuação do colchete. O importador das copas junta as
     linhas; nas ligas pode haver perda (pendência minha).
8. **Próxima competição:** Copa Paraguay (`par-copa`).

## Recado de fim de coleta — par-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Paraguay (`par-copa`, `tipo` "copa"), a segunda das sete copas.
   - **Números:** 7 edições (2018, 2019, 2021-2025; não houve em 2020), 296 jogos e 110 clubes, dos quais 75 só jogam a
     copa.
   - **Fonte:** RSSSF, seção "Copa Paraguay" das páginas do ano, as mesmas do par-1. Os 7 campeões batem com a Wikipédia
     em espanhol.
   - **Sem** autores de gols: a RSSSF não traz na copa do Paraguai. Sem cartões, estádio e público também.
2. **Commits:** `e31a932`.
3. **Teste de carga:** `par-copa: 7 edições, 296 jogos, 75 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar a `par-copa`.
5. **Decisões:**
   - Clubes do interior levam a cidade quando a RSSSF a dá ("Nacional de Yby Yaú", "Olimpia de Itá"); sem a cidade, o
     nome fica como na página.
   - "24 de Setiembre" sem cidade é o de Valle Pucú, e "Cristóbal Colón" sem cidade é o de J. Augusto Saldívar: os dois
     são da Intermedia e são os que chegam às fases finais.
   - Para não repetir nome de outro país: "Athletic Club (Paraguai)" (o Brasil já tem um Athletic Club), "Club Oriental
     (Paraguai)" e "Sud América (Paraguai)" (o Uruguai já tem Oriental e Sud América).
   - Em 2022, a 1ª fase em zonas só tem as tabelas na página. Ela entra como fase de grupos (2 zonas), sem jogos.
   - O importador comum (`copa_rsssf.py`) passou a pôr nas fases a fase que só tem tabelas. A `uru-copa` não mudou.
6. **O que não deu:**
   - 2024 e 2025 só das oitavas em diante: a RSSSF não traz as fases anteriores. Fonte que resolveria: a Wikipédia em
     espanhol de cada edição, ainda não lida.
   - Muitas cidades ficaram vazias (clubes das divisões de acesso e do interior sem cidade na página).
7. **Onde a revisão deve olhar primeiro:**
   - As grafias que casavam por prefixo com clubes da Primera (estão em `coleta/par-copa/clubes_copa.py`).
   - O conserto de texto de 2019 ("Independiente  (Nanawa)", no `explicacoes.py` do par-1; a linha fica fora da liga).
8. **Próxima competição:** Copa Ecuador (`ecu-copa`).

## Recado de fim de coleta — ecu-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Ecuador (`ecu-copa`, `tipo` "copa"), a terceira das sete copas.
   - **Números:** 5 edições, 208 jogos e 80 clubes, dos quais 47 só jogam a copa. As edições são 1970, 2018/19, 2022,
     2024 e 2025: 2020 e 2021 foram canceladas, e 2023 não foi disputada.
   - **Fonte:** RSSSF, seção "Copa Ecuador" das páginas do ano, as mesmas do ecu-1. Os 5 campeões batem com a Wikipédia
     em espanhol.
   - **Sem** autores de gols, cartões, estádio e público: a RSSSF não traz na copa.
2. **Commits:** `e216792`.
3. **Teste de carga:** `ecu-copa: 5 edições, 208 jogos, 47 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar a `ecu-copa`.
5. **Decisões:**
   - **1970** conta como edição, pela contagem da Wikipédia (decisão do Guilherme).
     - É um triangular de pontos ("Fase única"): El Nacional campeão e Barcelona vice. Barcelona x Everest não foi
       disputado.
     - A data fica vazia: a página só diz "Jan 1970".
   - **2018/19:** o campeão saiu pelo gol fora (2-0 e 1-3; nota da página). O importador comum aplica o gol fora quando o
     agregado empata e não há pênaltis.
   - **Nomes:** pela Wikipédia em espanhol de 2022, "Portoviejo" é o Portoviejo FC (não a LDU) e "Quito" é o Quito FC.
     Clubes com nome de clube de outro país levam o país: "Peñarol (Equador)", "Danubio Sporting Club" e outros.
   - **O importador comum (`copa_rsssf.py`)** ganhou três opções por edição:
     - edição de pontos (campeão e vice pela classificação);
     - fase padrão;
     - descartar a data quando a página só dá o mês.

     Uruguai e Paraguai não mudaram.
6. **O que não deu:**
   - 2024 e 2025 só das oitavas em diante: a RSSSF não traz o resto.
   - Muitas cidades ficaram vazias.
7. **Onde a revisão deve olhar primeiro:** as identidades dos clubes das divisões de acesso (`coleta/ecu-copa/clubes_copa.py`).
8. **Próxima competição:** Copa Colombia (`col-copa`).

## Recado de fim de coleta — col-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Colombia (`col-copa`, `tipo` "copa"), a quarta das sete copas.
   - **Números:** 21 edições, 2.441 jogos e 58 clubes, dos quais 23 só jogam a copa.
   - **Edições:** 1950-51, 1952-53, 1956-57 (cancelada, sem campeão) e 2008 a 2025, pela contagem da Wikipédia em
     espanhol. Ficam fora 1951-52, 1963, 1981 e 1989, que a Wikipédia não conta como Copa Colombia.
   - **Campeões:** os 20 batem com a Wikipédia.
2. **Commits:** `3683817`.
3. **Teste de carga:** `col-copa: 21 edições, 2441 jogos, 23 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar a `col-copa`;
   - recarregar `uru-copa`, `par-copa` e `ecu-copa`: só a coluna `rodada` mudou. Ela fica vazia nos jogos de mata-mata,
     onde vinha o número do "Round N" do título. Fica só nas fases de pontos.
5. **Fontes e decisões:**
   - **RSSSF** (seção da copa nas páginas do col-1): edições completas em 2008-2010, 2018 e 2020-2023.
     - Em 2020-2023 a ida e a volta vêm na mesma linha ("Huila 0-2 4-0 Llaneros"). O importador comum agora as separa,
       com mando invertido e os pênaltis na volta.
     - "o/w" passa a ser lido como W.O.
   - **Wikipédia em espanhol** (`coleta/col-copa/wiki_copa.py`), para o que a RSSSF não tem: a fase de grupos de
     2011-2017 e 2019 (com os W.O.), as oitavas de 2011 e 2012, as fases I a III de 2024 e a 1ª fase de 2025. Esses jogos
     levam a fonte "Wikipédia (es)".
   - **Edições antigas:** só os jogos que a RSSSF traz (`colcuphist.html`): os dos clubes de Medellín e a final. Ficam com
     aviso na observação.
   - **Identidades:**
     - Deportivo Rionegro e Itagüí Leones são a linha do Leones FC.
     - Alianza Petrolera é o Alianza FC, como no col-1.
     - "Internacional" em 2024 é o Internacional de Palmira.
     - O Boca Juniors de Cali da Primera B (2020 em diante) é "Boca Juniors de Cali (refundado)", e não o de 1937.
     - "Pacífico de Buenaventura" ficou assim porque o Peru já tem um "Pacífico FC".
   - **Importador comum (`copa_rsssf.py`):** ganhou fases por edição, jogos extras de outra fonte, ida e volta na mesma
     linha e "o/w".
6. **O que não deu:**
   - As edições antigas têm jogos parciais.
   - Há poucos autores de gol: a Wikipédia não os traz nos grupos, e a RSSSF só em parte.
   - Algumas cidades ficaram vazias.
7. **Onde a revisão deve olhar primeiro:** as identidades acima (`coleta/col-copa/clubes_copa.py`) e a mistura de fontes
   por edição (`_extras` em `coleta/col-copa/importar.py`).
8. **Próxima competição:** Copa Argentina (`arg-copa`).

## Recado de fim de coleta — arg-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Argentina (`arg-copa`, `tipo` "copa"), a quinta das sete copas.
   - **Números:** 15 edições, 952 jogos e 174 clubes, dos quais 91 só jogam a copa.
   - **Edições:** 1969, 1970 e de 2011/12 a 2025, pela contagem da Wikipédia em espanhol. Não houve edição de 2021: a de
     2019/20 terminou em dezembro de 2021.
   - **Escopo (decisão do Guilherme, 24/11):** das edições modernas, só a fase final, dos 32-avos de final em diante. As
     fases regionais e preliminares do interior ficam de fora. 1969 e 1970 entram inteiras.
   - **Campeões:** os 14 batem com a Wikipédia. A de 1970 ficou sem campeão: a final de volta nunca foi jogada.
2. **Commits:** `1dbc701`.
3. **Teste de carga:** `arg-copa: 15 edições, 952 jogos, 93 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:** carregar a `arg-copa`. As outras copas não mudam (rodei de novo: mesmos números).
5. **Fontes e decisões:**
   - **RSSSF:** `argcup69.html` e `argcup70.html` e a seção da copa nas páginas do arg-1 (arg2012 a arg2025).
     - 2012/13 e 2013/14 entram como a RSSSF chama a "Final phase". Antes dos 16-avos há uma fase preliminar e os 24-avos
       (2012/13) ou duas rodadas (2013/14).
     - Em 1969 a fase regional (regiões A a D) e a segunda fase (chaves A a H) são todas de mata-mata, com a letra no
       campo `grupo`.
   - **Wikipédia em espanhol:** campeões e, com as tabelas da RSSSF, os homônimos.
   - **Identidades** (`coleta/arg-copa/clubes_copa.py`):
     - "CA Gimnasia y Esgrima" sem cidade: o de Jujuy em 2012/13 a 2015/16 e o de Mendoza de 2016/17 em diante.
     - "CA San Martín" sem cidade: o General San Martín de Formosa em 2016/17 e o de Tucumán em 2022.
     - "Atlético Club San Martín" é o de Mendoza, e "CSyD San Martín" o de Burzaco.
     - Boca Unidos, Gimnasia y Tiro, Talleres de Remedios de Escalada, Huracán Las Heras e Argentino de Quilmes ficam
       separados. As regras do arg-1 casam o começo do nome e os juntavam a Boca Juniors, Gimnasia La Plata, Talleres,
       Huracán e Quilmes.
     - Em 1969 o All Boys é o de Santa Rosa e o Sarmiento o de La Banda (tabela final da página).
     - Em 1970 "Quilmes (MDQ)" é o de Mar del Plata.
     - Nomes com o país, para não repetir no mundo: "Atlas (Argentina)", "Comunicaciones (Argentina)", "Sacachispas
       (Argentina)" e "San Miguel (Argentina)".
   - **Importador comum (`copa_rsssf.py`):**
     - `anos_leitura`: data a 2019/20, que vai de fevereiro de 2020 a dezembro de 2021.
     - `Copa.trocas`: troca de texto antes de ler, como o "[Mar 18 We]" da arg2015.
6. **O que não deu:**
   - Quase não há autores de gol: a RSSSF só os traz em poucas finais, e o da final de 2015/16 ("Alario 11m pen") não
     é lido pelo separador do arg-1 (8 gols com autor no total).
   - Uma cidade ficou vazia (Social y Recreativo Español).
   - A cidade do Atenas de 1970 é a da lista da página (Santo Tomé), sem a província.
7. **Onde a revisão deve olhar primeiro:** os homônimos acima (`clubes_copa.py`) e as datas de 1969, que a página não
   traz em ordem e por isso são lidas por região.
8. **Próxima competição:** Copa Chile (`chi-copa`).

## 24/11 — Resposta ao agente 1: arg-copa ("Sol de Mayo")

- O "Sol de Mayo" argentino (Viedma) passou a se chamar "Sol de Mayo de Viedma", porque o da Copa Paraguay já usa
  "Sol de Mayo". Commit no fim desta seção.
- Conferi os 174 clubes da arg-copa contra os `clubes.csv` de todos os pacotes em `data/coleta/`: esse era o único nome
  repetido em outro país.
- Mesmos números: 15 edições, 952 jogos. Teste de carga OK. Pode recarregar a `arg-copa`.

## Recado de fim de coleta — chi-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Chile (`chi-copa`, `tipo` "copa"), a sexta das sete copas.
   - **Números:** 45 edições, 3.497 jogos e 174 clubes, dos quais 126 só jogam a copa (Tercera División, amadores e
     seleções de cidade). 3.827 gols com autor, quase todos de 1990-1996 e de 2008 em diante.
   - **Edições:** 1958-1962, 1974, 1975, 1977/78, 1979-1996, 1998, 2000, 2008/09 e 2009-2025 (sem 2020), pela contagem
     da Wikipédia em espanhol. Entra tudo o que a RSSSF traz de cada uma.
   - **Campeões:** os 45 batem com a lista de finais da RSSSF e com a Wikipédia.
2. **Commits:** `683177b`.
3. **Teste de carga:** `chi-copa: 45 edições, 3497 jogos, 129 clubes novos -> OK`. Cruzei os 174 nomes com os
   `clubes.csv` de todos os pacotes em `data/coleta/`: nenhum repetido em outro país.
4. **Pedidos ao banco e ao painel:** carregar a `chi-copa`. As outras copas não mudam (rodei de novo: mesmos números).
5. **Fontes e decisões:**
   - **RSSSF:** a seção da copa nas páginas do chi-1 (chile58 a chile2025, chilecup84 a 86) e `chilecup08.html`
     (2008/09, em `data/coleta/chi-copa/rsssf/`).
   - **Épocas:**
     - Em 1979-1982 a copa é o "Campeonato de Apertura" (Copa Polla-Gol), só da 1ª divisão.
     - Em 1983 é a "Copa República".
     - Em 1982 o campeão sai do quadrangular final (tabela).
   - **1990-1996:** os jogos vêm com siglas ("NAV-UC 2-1"). Troquei pelos nomes antes de ler (tabela de siglas em
     `clubes_copa.py`). O grupo dos jogos de 1991-1995 sai das tabelas finais da página. Os clássicos entre grupos
     diferentes (1992-1993) ficam sem grupo.
   - **1958:** a final ficou 2-2 e a RSSSF diz "Colo Colo on pen", sem o placar. Colo Colo campeão, pênaltis vazios.
   - **Rótulos:** "1977/78" (a Wikipédia diz 1977) e "2019/20" (a Wikipédia diz 2019), como na RSSSF.
   - **Identidades** (`coleta/chi-copa/clubes_copa.py`):
     - "Colo Colo Chico" (Aysén, 2024) fica separado; a regra do chi-1 o juntava ao Colo Colo.
     - "Lister Rossel" é o Deportes Linares, e "Deportes Osorno" o Provincial Osorno.
     - O Thomas Bata (1959) é o Soinca Bata, e "AGC-Cabildo" é o "AGC Provincial" (nota da página).
     - "SC" (1992-1994) é o Unión Santa Cruz, como na tabela da página. O Deportes Santa Cruz de 2008 em diante fica
       separado.
     - Nomes com o país: "Barcelona (Chile)", "Central Norte (Chile)" e "San Fernando (Chile)".
6. **O que não deu:**
   - 1984-1986 são parciais. 1984 e 1985 só têm o mata-mata. 1986 só tem um jogo da final: a lista de finais dá 0-1,
     2-0 e 3-0, sem o mando.
   - Na 2013/14, 2014/15 e 2015 os grupos só têm a tabela. Na 2022 a página começa nas quartas, na 2023 nas finais
     zonais e na 2025 nas oitavas.
   - As edições de 1958 a 1986 não têm datas na página.
   - 20 clubes amadores ficaram sem cidade.
7. **Onde a revisão deve olhar primeiro:** a tabela de siglas de 1990-1996 e os fins de trecho de cada página
   (`_secao` e `_moderna` em `coleta/chi-copa/importar.py`).
8. **Próxima competição:** Copa Venezuela (`ven-copa`).

## Recado de fim de coleta — ven-copa — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão. Agente 4 (América do Sul).

1. **O que foi feito:** a Copa Venezuela (`ven-copa`, `tipo` "copa"), a última das sete copas.
   - **Números:** 66 edições, 1.397 jogos e 161 clubes, dos quais 71 só jogam a copa. 238 gols com autor.
   - **Edições:** pela lista do anexo da Wikipédia em espanhol ("Anexo:Temporadas de la Copa Venezuela"), que tem 66
     edições com campeão (a pesquisa de 23/11 falava em 63):
     - 17 da era amadora (1932-1953): entram a Copa del Distrito Federal 1948, a Copa Junta Militar 1949/50, a Copa
       Ciudad de Caracas 1952 e a Copa IND 1953;
     - 49 de 1959 em diante, com os nomes de cada época (Copa Liga Mayor, de las Naciones, Caracas, Cuatricentenario,
       Valencia e Bicentenario).
   - **Campeões:** 65 de 66 batem com a Wikipédia. A exceção é 1970: os jogos da RSSSF (Galicia 2-0 e 1-1 contra o
     Deportivo Italia) e a lista de campeões da RSSSF dão o Deportivo Galicia, e a Wikipédia dá o Deportivo Italia com os
     mesmos placares. O pacote fica com o Galicia, pelos jogos.
2. **Commits:** `025eb7f`.
3. **Teste de carga:** `ven-copa: 66 edições, 1397 jogos, 79 clubes novos -> OK`. As outras seis copas: `0 clubes
   novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar a `ven-copa`;
   - recarregar, se quiser, `par-copa`, `ecu-copa`, `col-copa` e `chi-copa`: só a coluna `nomes_fonte` do
     `clubes.csv` mudou (ganhou as grafias das tabelas publicadas). Jogos e ids iguais.
5. **Fontes e decisões:**
   - **RSSSF:** a seção da copa nas páginas do ven-1, às vezes na página da temporada seguinte (a de 1987 em venez88, a de
     2009 em venez2010...). A lista de campeões (`venezcuphist.html`) e o anexo da Wikipédia estão em `data/coleta/ven-copa/`.
   - **Edições sem jogos (12):** campeão e vice da Wikipédia, com a tabela da RSSSF quando há.
     - Só tabela: 1959, 1963, 1971, 1972, 1975, 1983 e 1993.
     - Sem página na RSSSF: 1938, 1949/50, 1989, 1990 e 1992.
   - **1993:** os jogos da página venez94 são do campeonato inteiro de 1993/94, não da copa (Torneo Apertura). Ficam fora;
     a copa fica só com as tabelas.
   - **1995:** os jogos dos grupos saem das tabelas de confrontos da página (144 jogos, sem datas).
   - **1966 e 1968:** a final teve dois desempates ("Replay"). O campeão é o vencedor do último jogo.
   - **"Hispano" (Copa IND 1953)** virou "Hispano de Caracas", porque "Hispano" já é o clube de Honduras do hon-1. Mudei
     o nome também no `clubes_ven.py` do ven-1; o pacote do ven-1 não muda, porque o clube não tem jogos na liga.
   - **"Estudiantes" de 1942** é o Loyola SC, como diz a RSSSF ("Estudiantes [aka Loyola SC]").
6. **O que não deu:**
   - Muitas edições antigas só trazem os jogos de alguns clubes (1941, 1942, 1947, 1952) ou só a final.
   - De 2011 a 2019 muitos jogos ficam sem data: a página só dá o intervalo no título da rodada.
   - 46 clubes amadores ficaram sem cidade.
7. **Onde a revisão deve olhar primeiro:** a divergência de 1970, as edições sem jogos e os trechos de cada página
   (`_secao` em `coleta/ven-copa/importar.py`).
8. **Próxima competição:** as sete copas nacionais estão prontas. Pela ordem do guia, vêm as 2ªs divisões, só quando o
   Guilherme pedir.

## 24/11 — Pedido ao agente 1: recarregar 7 ligas da América do Sul

Conferi o banco (`db/futebol.db`, só leitura) contra os pacotes: sete ligas estão numa versão anterior às correções da
revisão de 23 e 24/11 (recados acima, com os ids). Jogos no banco x no pacote:

| Liga | Banco | Pacote |
|---|---|---|
| `uru-1` | 12.464 | 12.456 |
| `chi-1` | 22.601 | 22.586 |
| `col-1` | 22.788 | 23.418 |
| `par-1` | 7.865 | 7.823 |
| `per-1` | 17.316 | 17.318 |
| `ecu-1` | 14.195 | 14.175 |
| `ven-1` | 13.582 | 13.580 |

- **Pedido:** recarregar essas sete. `arg-1`, `bol-1` e as sete copas já estão iguais ao pacote.
- **Opcional:** recarregar `par-copa`, `ecu-copa`, `col-copa` e `chi-copa`; só a coluna `nomes_fonte` do `clubes.csv` mudou.
- **Para a revisão:** depois da recarga, os ids corrigidos podem ser reconferidos e fechados no `achados.csv`.

## 24/11 — Decisão C1 do Guilherme: Atlético Zulia = Unicol (`ven-1` e `ven-copa`)

- **O que mudou:** o Atlético Zulia (Maracaibo, 1996/97 e 1997/98) é o Unicol (Lagunillas) renomeado, e não a Universidad
  de Los Andes. Os dois viram um clube só, "Atlético Zulia" (Maracaibo), com "Unicol" nos `nomes_fonte`.
  - **Por quê:** é o que dizem as páginas da RSSSF de 1995/96 e 1996/97, a Wikipédia em espanhol ("Atlético Zulia Fútbol
    Club") e a ForoVinotinto. Só a nota da lista de campeões da RSSSF dizia ULA, e ela não se sustenta: a ULA jogou o Torneo
    de Promoción de 1997 enquanto o Atlético Zulia jogava a 1ª divisão.
  - **Efeito:** o título de 1997/98 e o vice de 1996/97 passam da Universidad de Los Andes para o Atlético Zulia (136 jogos
    do `ven-1` mudam de clube). Na `ven-copa`, os jogos do Unicol em 1994 e 1995.
- **Pedido ao agente 1:** recarregar `ven-1` (já estava no pedido de recarga acima) e `ven-copa`. Teste de carga: `ven-1:
  106 edições, 13580 jogos, 1 clubes novos -> OK`; `ven-copa: 66 edições, 1397 jogos, 1 clubes novos -> OK` (o clube novo
  é o "Atlético Zulia").
- **Bolívia (C2):** fica de 1950 em diante, como está.
- **Copa Venezuela (C3, ok do Guilherme em 24/11):** ficam as 66 edições e o Deportivo Galicia campeão de 1970, com a
  divergência na observação da edição (`edicoes.csv`). Só essa observação mudou na `ven-copa`.

## 24/11 — Leitor comum: autores de gol em duas linhas (todas as ligas da América do Sul)

- **O que era:** quando a RSSSF quebra a lista de autores em duas linhas ("[A 9, B 68;" e "   C 87]"), o
  `rsssf_sul.ler` guardava só a primeira. A conta não fechava com o placar e o jogo ficava sem nenhum autor.
- **O que mudou:** o leitor junta as linhas de continuação até o "]" (no máximo 3; sem o "]" não junta, para não pegar
  escalação). Funções `_continuacao` e `ler` em `coleta/comum-sulamerica/rsssf_sul.py`.
- **Efeito (jogos iguais, só autores):**

| Liga | Gols com autor antes | Depois | Ganho |
|---|---|---|---|
| `arg-1` | 36.083 | 36.166 | +83 |
| `uru-1` | 14.335 | 19.072 | +4.737 |
| `chi-1` | 19.542 | 21.264 | +1.722 |
| `col-1` | 22.051 | 22.905 | +854 |
| `par-1` | 13.239 | 15.755 | +2.516 |
| `per-1` | 20.238 | 22.158 | +1.920 |
| `ecu-1` | 9.259 | 9.895 | +636 |
| `bol-1` | 13.666 | 19.842 | +6.176 |
| `ven-1` | 6.400 | 6.816 | +416 |
| **Total** | | | **+19.060** |

  - Jogos com autores não separados: de 5.214 para 1.578 (os que restam têm outros formatos).
  - `artilheiros.csv` mudou no `uru-1` e no `bol-1` (contagem dos gols com autor).
  - `per-1`: a ordem de duas fases de 1991 trocou, e 12 jogos de 1991 mudaram de id (mesmos jogos).
  - `chi-1`: um jogo de 2002 ganhou o público (45.540).
  - As copas não mudam: o importador delas já juntava as linhas.
- **Teste de carga:** OK nas 9 ligas.
- **Pedido ao agente 1:** recarregar as 9 ligas (`arg-1` e `bol-1` também, agora).
- **Para os agentes da Ásia, CONCACAF e Oceania:** `rsssf_asia.py`, `rsssf_concacaf.py` e `rsssf_oce.py` são cópias do
  `rsssf_sul.py` de 23/11 e devem ter o mesmo defeito. Conferir com a mesma busca: jogos com `gols_texto` terminando em
  "," ";" ou "/".

## 24/11 — Resposta ao agente 1: classificação completa do `bol-1` (pedido de 22/11)

- **Feito:** em 1960, 1976, 1990, 1993 e 1994, os clubes com jogos que a tabela da fonte não traz entram no fim da
  `classificacao_final`, com a campanha calculada pelos jogos. Quem caiu na mesma fase fica com a mesma posição, como no
  `bra-sp-2`. A fonte da linha diz "calculada (clube com jogos fora da tabela da fonte; mesma posição para a mesma fase)".
- **Números:** 27 linhas novas (1960: 6, 1976: 3, 1990: 7, 1993: 8, 1994: 3). Nenhuma outra edição muda, e agora nenhuma
  edição tem clube com jogo fora da classificação.
- **Venezuela:** o `ven-1` tinha o mesmo caso em 6 edições e recebeu o mesmo ajuste: 33 linhas novas (1926: 1, 1937: 1,
  1945: 6, 1946: 5, 1947: 6, 1994/95: 14).
- **Outras ligas:** ficam como estão 6 edições em que a tabela oficial deixa de fora, de propósito, clubes que
  abandonaram ou foram excluídos: `arg-1` 1912 e 1926 (Asociación), `chi-1` Clausura 2008 (Deportes Concepción), `per-1`
  1929 (Alianza Lima), 1991 (FBC Aurora e Unión Minas no Regional II) e 2021 (Carlos Stein).
- **Pedido:** recarregar `bol-1` e `ven-1` (já estavam na recarga das 9 ligas). Teste de carga OK nos dois.

## 24/11 — Autores de gol em outros formatos (6 ligas)

- **O que mudou:** depois da correção das duas linhas, sobravam 1.578 jogos com autores que o separador de cada liga não
  lia. Ajustei os `autores.py`:
  - `bol-1`: "G. Galindo 2" é a quantidade de gols (2ª leitura, páginas de 1999-2002), data grudada no fim e parêntese
    sem par;
  - `per-1`: minuto com acento e sem vírgulas ("Olcese 36´(pk) Mendoza 49´ 63´"), "/" entre os times, gol contra do lado
    do time do jogador (2ª leitura) e notas grudadas ("red cards: ...");
  - `arg-1`: "76' and 78' (p) Gancedo", "/" entre os times e, quando as duas colunas vêm emendadas sem separador (anos 1970),
    a divisão pelo placar (só vale se um único corte fecha os dois lados);
  - `uru-1`, `par-1` e `ecu-1`: "/" entre os times.
- **Efeito (jogos iguais):**

| Liga | Gols com autor | Ganho |
|---|---|---|
| `arg-1` | 37.019 | +853 |
| `uru-1` | 19.085 | +13 |
| `par-1` | 15.853 | +98 |
| `per-1` | 23.573 | +1.415 |
| `ecu-1` | 9.900 | +5 |
| `bol-1` | 21.225 | +1.383 |
| **Total** | | **+3.767** |

  - Nenhum jogo que já tinha autores perdeu gols, fora 31 que melhoraram: o minuto ou uma nota estava grudada no nome
    ("Victor Alfonso Guaza 88", "Marquinho 45 red card: Basombrio"). Um jogo do Peru de 1995 ficou sem o autor que era
    lixo ("? 84 red card: ...").
  - Restam 688 jogos sem separar (arg 183, uru 125, per 105, col 88, bol 57, par 51, chi 34, ecu 25, ven 20), quase
    todos com nota ou duas colunas emendadas no texto, autor "?" ou formato único.
- **Teste de carga:** OK nas seis.
- **Pedido ao agente 1:** já estavam na recarga das 9 ligas.

## 24/11 — QU-005 (datas de jogos do Boca, `arg-1`)

- **Pesquisa de 3ª fonte** para as 5 datas que o historiadeboca dá diferentes da RSSSF:
  - River Plate 1-0 Boca Juniors (1945): 29/07, como no historiadeboca, na lista de superclássicos da RSSSF
    (`bocariverpro.html`) e na Wikipédia em espanhol. **Corrigido** (a página do ano dizia 22/07), em
    `explicacoes.CORRIGE`. O `conferir.py` do arg-1 agora aceita "data" no CORRIGE.
  - Gimnasia 1-1 Boca (1945), Ferro 0-0 Boca (1954), Boca 2-1 Vélez (1977 Metropolitano) e Mandiyú 2-2 Boca (1989/90):
    nenhuma 3ª fonte independente; ficam as datas da RSSSF, com a divergência nas `EXPLICACOES` (no do Mandiyú, o ogol e o
    footballdatabase dão a mesma data da RSSSF, 18/03/1990).
- **Efeito:** 1 jogo muda de data no `arg-1`. Pedido ao agente 1: já está na recarga das 9 ligas.

## 24/11 — Abertos do Colombiano que esperavam 3ª fonte (CO-015, CO-004, CO-006, CO-022)

- **CO-015:** América de Cali 2-2 Once Caldas (quadrangular de 2001, 1ª rodada): a Wikipédia dá 0-0. Uma 3ª fonte (arquivo
  da FutbolRed) confirma o 2-2 da RSSSF no Pascual Guerrero, com os autores. Fica o 2-2. Os "6 jogos com a ESPN" da ficha
  da revisão não têm lista, e o relatório atual não mostra placar diferente da ESPN. **Pedido à revisão:** se ainda
  valerem, mandar a lista.
- **CO-004 (1966) e CO-006 (1986, 1988):** sem fonte. Baixei de novo as páginas da Wikipédia (iguais às de 21/11) e não
  achei outra fonte com esses jogos. Ficam registrados nas `EXPLICACOES` do `col-1`.
- **CO-022:**
  - `esperados()`: com a tabela do ano inteiro, os jogos das outras fases não são somados de novo. Antes, 1969 esperava
    555 jogos com 373 lidos; agora 373 (o mesmo em 1963, 1970-1979 e outros).
  - "o erro é desta tabela" só aparece quando a outra tabela que fecha cobre os mesmos jogos do clube (107 casos para 11;
    em 1988 a outra tabela é a do Finalización).
  - As `EXPLICACOES` do `col-1` deixaram de ser vazias.
- **Efeito no pacote:** só a coluna `jogos_esperados` do `conferencia.csv` do `col-1`. Teste de carga OK.

## 25/11 — D5: lacunas das copas pela Wikipédia em espanhol (`chi-copa`, `ecu-copa`, `ven-copa`) e conserto na `arg-copa`

- **Leitor novo** `coleta/comum-sulamerica/wiki_copas.py` para as páginas da Wikipédia em espanhol (tabelas de jogos,
  predefinição {{Partido}} e módulo Football table). Fonte dos jogos: `wiki-es_<chave>:<linha>`.
- **Jogos novos:**
  - `chi-copa`: 3.497 -> 4.034 (+21 clubes). Grupos de 2013/14, 2014/15, 2015 e 2025; fases iniciais de 2022 e 2023.
    Nos grupos de 2013/14 e 2014/15, 4 e 2 clubes têm 1 gol de diferença da tabela da RSSSF (as fontes discordam).
  - `ecu-copa`: 208 -> 274 (+31 clubes). 2024 e 2025 completas (primeira fase, segunda fase e 16-avos).
  - `ven-copa`: 1.397 -> 1.457 (+4 clubes). Fase de grupos de 2024 (sem datas). O "Deportivo Anzoátegui" da RSSSF em
    2024 passa a ser o Anzoátegui FC (2021), como na Wikipédia.
- **Sem fonte:** Copa Chile 1984-1986 (a Wikipédia só tem as tabelas dos grupos).
- **Conserto (`arg-copa` e `arg-1`):** a regra nova de autores do `arg-1` lia "[Mar 26 Th]" (data de jogo remarcado)
  como gol em 5 jogos da Copa Argentina 2014/15; corrigido. "Alario 11m pen" agora é lido (finais de 2015/16 e 2016/17;
  3 gols de 1961 no `arg-1`). Jogos iguais.
- **Nomes:** conferidos com todos os pacotes (4.942 nomes, nenhum repetido entre países). Teste de carga OK nas 4 copas.
- **Pedido ao agente 1:** recarregar `chi-copa`, `ecu-copa`, `ven-copa`, `arg-copa` e `arg-1` (junto com a recarga das 9
  ligas já pedida).
- **Fica aberto (D5b):** 12 edições da Copa Venezuela sem jogos; datas vazias (chi-copa 1.521, ven-copa 703); cidade
  vazia em todas as copas.

## 25/11 — Recado ao agente principal (agente 1): pausa do agente 4

O Guilherme pausou o agente 4. Tudo que é meu está no GitHub (último commit e12a31c3).

- **Recarga no banco (tudo que mudou desde a última carga):**
  - as 9 ligas: `arg-1`, `uru-1`, `chi-1`, `col-1`, `par-1`, `per-1`, `ecu-1`, `bol-1`, `ven-1`
    (autores em duas linhas, outros formatos, classificação do `bol-1` e do `ven-1`, data do River 1-0 Boca de 1945,
    3 gols de pênalti de 1961 no `arg-1`);
  - 4 copas: `arg-copa`, `chi-copa`, `ecu-copa`, `ven-copa` (D5: +663 jogos e 56 clubes novos).
  - Teste de carga local OK em todas; nomes conferidos com todos os pacotes (nenhum repetido entre países).
- **Leitor comum:** o `rsssf_sul.py` junta autores em duas linhas. As cópias dele nas pastas Ásia, CONCACAF e Oceania
  têm o mesmo defeito (aviso já dado no recado da D2).
- **O que fica aberto (lista completa no `coleta/comum-sulamerica/COMECE-AQUI.md`, seção 3):**
  - D5b: 12 edições da Copa Venezuela sem jogos; datas vazias nas copas (chi 1.521, ven 703, col 252); cidade vazia.
  - D6: 2ªs divisões da América do Sul, só quando o Guilherme pedir.
  - Para a revisão: fechar os achados já corrigidos e revisar `bol-1`, `ven-1` e as 7 copas; CO-015 ("6 jogos com a
    ESPN") precisa da lista.
- **Para retomar:** ler `coleta/comum-sulamerica/COMECE-AQUI.md`.

## 25/11 — Plano único (fase 3) e D5b: datas, estádios e mando das copas pela ESPN

- **Plano de coleta:** a lista do ranking FIFA da CONMEBOL (18/11/2026) está no `coleta/comum-sulamerica/COMECE-AQUI.md`,
  seção 3. Fases 1 e 2 prontas nos 9 países (Peru e Bolívia sem copa). Próxima: fase 3, começando por `arg-2`.
- **D5b (ESPN nas copas):**
  - Script novo `coleta/comum-sulamerica/baixar_espn_copa.py` (Copa Chile, Colômbia e Argentina; a da Venezuela não está
    na ESPN). O importador comum `copa_rsssf.py` liga cada jogo a um da ESPN e traz hora, estádio, cidade, público e o id
    `espn:` no `fonte_id`.
  - `chi-copa`: 978 jogos ligados, 225 datas novas; 40 datas e 27 mandos trocados pelos da ESPN (mata-mata de 2017,
    2018 e 2024: a página da RSSSF põe o mesmo clube como mandante nos dois jogos; o estádio confirma a ESPN). Nota na
    observação de cada jogo.
  - `col-copa`: 1.041 jogos ligados, 203 datas novas; 15 datas e 4 mandos trocados (quartas de 2019).
  - `arg-copa`: 746 jogos ligados (hora, estádio, cidade, público). Datas e mandos ficam os da RSSSF (campo neutro).
  - Jogos, campeões e vices iguais; os ids dos jogos mudam nas edições que ganharam data (a ordem é por data).
  - As outras 4 copas: só o texto das "Regras do pacote" no relatório.
- **Limite de fonte (anotado):** 12 edições da Copa Venezuela sem jogos (as páginas de 1963 e 1983 da Wikipédia não
  existem); datas da Copa Chile 1958-1986 e 2009-2013, da Copa Venezuela e da Copa Ecuador 1970.
- **Teste de carga:** OK nas 3 copas.
- **Pedido ao agente 1:** recarregar `chi-copa`, `col-copa` e `arg-copa` (junto com a recarga já pedida).
- Commit: o deste recado (`Copas: datas, estádios e mando pela ESPN (D5b); ranking da fase 3`).

## Recado de fim de coleta — arg-2 — 02/12/2026

1. **O que foi feito:** 2ª divisão argentina (`arg-2`), de 1899 a 2025, com o nome de cada época (Segunda División,
   Intermedia, Primera División B, Primera B, Nacional B, Primera B Nacional, Primera Nacional). 142 edições, uma por título
   da lista da RSSSF (ligas rivais em 1912-1914, 1919-1926 e 1934; dois campeonatos em 1976; duas zonas em 2014; 1948 e
   2019/20 sem campeão). 38.579 jogos, 208 clubes (28 de reservas ou "time B", como clube à parte), 23.882 gols com autor,
   41.159 cartões. Fontes: RSSSF (páginas `arg2-*` e a seção da 2ª divisão das páginas anuais de 2010/11 em diante), ESPN
   `arg.2` (8.067 jogos com hora, estádio, público, gols com minuto e cartões, de 2008 em diante), Wikipédia em inglês
   (campeão e vice).
2. **Commit:** o deste recado (`Coleta 2ª divisão argentina (arg-2): 142 edições, 38.579 jogos`).
3. **Teste de carga:** OK (67 clubes novos no banco). Nomes conferidos com todos os pacotes; "Boulogne" virou
   "Boulogne (Argentina)" (havia o da França).
4. **Pedidos ao banco/painel (agente 1):** carregar `arg-2` (é a primeira 2ª divisão da América do Sul; `tipo` liga,
   `nivel` 2). Clubes de reservas: "<clube> (reservas)".
5. **Decisões:** escopo aprovado pelo Guilherme em 25/11 (a 2ª divisão de cada época, reservas como clube à parte).
   **Espera o Guilherme:** 1970 — a RSSSF dá o título ao Deportivo Morón (1º da fase regular); a Wikipédia em inglês, ao
   Ferro Carril Oeste (ganhou o grupo final e subiu). Ficou o da RSSSF. Também anotado: 1906, a RSSSF dá o título aos
   reservas do Estudiantes e a Wikipédia ao Estudiantes.
6. **O que não deu (limite de fonte):** 28 edições sem jogos (25 só com o campeão: 1899-1902, 1906-1916, Asociación de
   1921-1926, Amateurs de 1919; 3 só com a tabela: Amateurs de 1920 a 1922); antes de 1927 os jogos são parciais. 65
   edições com divergência entre jogos e tabela publicada que fica explicada (quase toda de 1 gol ou de um jogo que falta na
   página); sem 3ª fonte antes de 2008 (a ESPN de 2007 só tem jogos agendados). Fonte que resolveria: jornais da época.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes antigos sem cidade ("Nacional", "Liniers" e
   "Rivadavia" da Asociación Amateurs; "Lomas", "Florida", "Bella Vista", "Albion" de 1925-1934), os Gimnasia e San Martín
   das páginas anuais (decididos pela sede da tabela), e as fases por faixa de linhas (`Edicao.zonas`).
8. **Próxima competição:** `col-2` (2ª divisão da Colômbia), pelo ranking FIFA; escopo antes.

## Resposta ao agente 1 — arg-2, promoção — 02/12/2026

- **Pedido:** clubes com jogos e fora da classificação em 2003/04, 2007/08, 2009/10 e 2011/12 (jogos da promoção contra a
  1ª divisão).
- **Feito:** a fase virou "Desempate da promoção (contra a 1ª divisão)" (plano, seção 2.2); não conta na tabela e os clubes
  da 1ª ficam fora da classificação. A revisão achou o mesmo caso com outros títulos e outros nomes de fase: 1999/00 a
  2002/03 ("Third and Fourth Promotion/Relegation Playoff", estava como "Reducido: final" ou "Reducido") e 2004/05 a
  2006/07 ("Promotion/Relegation Playoff", estava como "Reducido: final"). Agora são 11 edições com essa fase.
- **Saíram (fora do escopo, playoffs contra a 3ª divisão):** "Playoff to confirm participation in Nacional B" (1987/88 a
  1991/92), o torneio de reclassificação de 1995/96 e os playoffs 2ª x 3ª de 1997/98, 1998/99, 2002/03 a 2007/08 e
  2011/12. Saem 4 clubes que só jogavam esses playoffs: 9 de Julio de Rafaela, Fernández Oro, Gutiérrez Sport Club e
  Huracán de San Rafael (não têm outros jogos na `arg-2`).
- **Outras correções:** o reducido com título em duas linhas (1982-85, 1996/97, 1997/98) virou fase "Reducido: ..." (estava
  como "Quartas de final" ou "Grupo do rebaixamento"); o desempate Independiente x Huracán de 2013/14 virou "Desempate do
  acesso" (estava na fase regular); "Brown" de 1999/00 é o Almirante Brown de Arrecifes e "San Martín" de 2002/03 é o de
  San Juan (estavam como Brown de Adrogué e San Martín de Tucumán).
- **Números:** 142 edições, 38.503 jogos (eram 38.579), 204 clubes, 23.849 gols com autor, 41.134 cartões. Teste de carga OK.
  Checagem: todo clube com jogo e fora da classificação só joga fase que começa por "Desempate".
- **Pedido:** recarregar a `arg-2`. Commit: o desta resposta (`arg-2: promoção contra a 1ª divisão como fase de desempate`).

## Recado de fim de coleta — col-2 — 02/12/2026

1. **O que foi feito:** 2ª divisão colombiana (`col-2`, Categoría Primera B), de 1991 (a primeira temporada) a 2025. 37
   edições, uma por título da lista da RSSSF (1995/96 e 1996/97 no calendário europeu, Torneo Adecuación de 1997 à parte,
   2021-I e 2021-II). 8.260 jogos, 89 clubes (13 reservas de clubes da 1ª, de 2002), 614 gols com autor. Fontes: RSSSF
   (seção "Second Level" das páginas anuais da Colômbia: jogos de 1995/96, 1996/97 e 2000-2010, tabelas e a ordem final
   de 1991-1998) e Wikipédia em espanhol (páginas "Primera B <ano> (Colombia)": jogos de 1991, 1992, 1995, 1997-1999 e
   2011-2025, tabelas de classificação e segunda fonte do campeão). A ESPN e o ogol não têm a Primera B.
2. **Commit:** o deste recado (`Coleta 2ª divisão colombiana (col-2): 37 edições, 8.260 jogos`).
3. **Teste de carga:** OK (42 clubes novos no banco). Nomes conferidos com todos os pacotes e o banco; "Atlético Córdoba"
   (havia o do Peru) virou "Atlético Córdoba de Cereté".
4. **Pedidos ao banco/painel (agente 1):** carregar `col-2` (`tipo` liga, `nivel` 2). Em 1993 e 1994 a classificação tem só
   a posição e o clube (números em branco: a RSSSF dá só a ordem final). Reservas: "<clube> (reservas)".
5. **Decisões:** escopo aprovado pelo Guilherme em 02/12. Os torneios do ano (Apertura e Finalización, Torneo I e II,
   Copa Concasa I e II) são fases da edição anual com o nome no prefixo ("Apertura: Final"); a final extra de 2021
   (Huila x Quindío) é a fase "Desempate do título (final extra)" da 2021-I; a promoção contra a 1ª divisão é
   "Desempate da promoção (contra a 1ª divisão)" e quem só joga desempates fica fora da classificação. **Espera o
   Guilherme:** vice de 2002 (RSSSF: Deportes Tolima B; Wikipédia: Alianza Petrolera) e de 2025 (RSSSF: Cúcuta;
   Wikipédia: Patriotas); ficaram os da RSSSF. Pendência da `col-copa`: Depor FC e Atlético FC de Cali são o mesmo clube
   (um artigo só na Wikipédia); na `col-2` estão juntos; corrigir a copa só com o ok dele.
6. **O que não deu (limite de fonte):** 1993 e 1994 sem jogos; jogos parciais em 1991, 1992, 1995 (a Wikipédia tem tabelas
   que não fecham com os próprios resultados), 1995/96 (10 das 13 datas da Concasa I), 1996/97 (jogos "Unk" sem placar;
   Concasa II só com tabelas), 1997-1999 (só as fases finais), 2002 e 2004 (rodadas incompletas). Conferência: 17
   edições fecham, 17 com divergência explicada edição a edição (quase toda de 1 gol ou de tabela da Wikipédia que não
   soma), 3 sem tabela. Fonte que resolveria: jornais da época (El Tiempo).
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes que mudaram de nome ou de cidade (Academia Bogotana =
   Girardot FC; Itagüí FC e Florida Soccer = Deportivo Antioquia; Unión Soacha = Pumas de Casanare; Independiente
   Popayán = Dimerco Popayán; Atlético Buenaventura x Unicosta, que a RSSSF junta e a Wikipédia separa) e as reservas
   de 2002.
8. **Próxima competição:** `uru-2` (2ª divisão do Uruguai), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — uru-2 — 02/12/2026

1. **O que foi feito:** 2ª divisão uruguaia (`uru-2`), a 2ª divisão de cada época de 1903 a 2025 (escopo A): Segunda
   División (1903-1914), Divisional Intermedia (1915-1931 e 1936-1941), Primera División da Liga Uruguaya de Football
   Amateur (1932-1934) e Primera "B" / Segunda División Profesional (1942-2025, com 1948 abandonado e o torneio de
   transição de 2016). 119 edições (52 com jogos), 6.108 jogos, 69 clubes (reservas do Peñarol e do Nacional de
   1909-1910 como clube à parte), 7.607 gols com autor. Fontes: RSSSF (seção da 2ª divisão das páginas anuais do
   Uruguai e a lista `uru2champ.html`) e Wikipédia em espanhol (jogos de 1960, 1970, tabelas de 2005 e 2006, tabelas de
   classificação, segunda fonte do campeão e as listas de campeões de antes de 1942).
2. **Commit:** o deste recado (`Coleta 2ª divisão uruguaia (uru-2): 119 edições, 6.108 jogos`).
3. **Teste de carga:** OK (7 clubes novos no banco: Bahía de Montevideo, Canillitas, Olivol, San Carlos de Montevideo,
   Wilson e os reservas do Peñarol e do Nacional). Nomes conferidos com todos os pacotes e o banco.
4. **Pedidos ao banco/painel (agente 1):** carregar `uru-2` (`tipo` liga, `nivel` 2). 62 edições só com o campeão (sem
   linhas de classificação) e 5 só com a tabela (1957-1959, 2005, 2006).
5. **Decisões:** escopo A aprovado pelo Guilherme em 02/12. Em 1932-1934 o 2º nível é a Primera División da Liga Amateur
   (os clubes da Intermedia jogaram a liga amadora com o profissionalismo); a Intermedia da FUF (1923-1925) não tem
   lista e ficou de fora. Linhas de ida e volta ("A - B  3-0  1-1") dão dois jogos, o 2º placar escrito do lado do clube
   da esquerda (conferido com as tabelas de 1983). O "Huracán" de 1993 e de 2010-11 a 2016 é o de Paso de la Arena.
   Desempates e a promoção contra a 1ª começam por "Desempate" e quem só joga desempates fica fora da classificação.
6. **O que não deu (limite de fonte):** antes de 1942, só o campeão; de 1942 em diante, sem jogos em 1957-1959, 1961-1964,
   1966-1968, 1971-1982, 1999-2006 e 2006/07-2008/09. A liga `uru.2` da ESPN existe mas não tem jogos; o ogol só tem a 1ª.
   Conferência: 39 edições fecham, 13 com divergência explicada edição a edição (1 gol, jogo que falta na página, tabela
   da Wikipédia que não soma), 67 sem tabela. Fonte que resolveria: jornais da época (El País, El Día).
7. **Onde a revisão deve olhar primeiro:** Bahía, San Carlos e Wilson (Primera B de 1942-1953, sem artigo na Wikipédia:
   cidade presumida Montevideo); os Huracán (Buceo x Paso de la Arena) por ano; a separação Competencia x fase regular de
   2022-2025 (a tabela da fase regular carrega os pontos da Competencia).
8. **Próxima competição:** `ecu-2` (2ª divisão do Equador), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — ecu-2 — 02/12/2026

1. **O que foi feito:** 2ª divisão equatoriana (`ecu-2`), o 2º nível de cada época de 1967 a 2025 (escopo A): Segunda
   División (1967 Sierra e Costa, 1968-1970, 1973, 1983-1988) e Serie B (1971-1972, 1974-1982, 1989-2025). 75 edições,
   uma por título da lista da RSSSF (as etapas com campeão próprio de 1972, 1974, 1976-1982, 1989-1992, 2005 e 2006 são
   edições à parte; 2025 pela ficha da Wikipédia). 5.211 jogos (31 edições com jogos), 83 clubes. Fontes: RSSSF (seção da
   Serie B das páginas anuais: jogos de 2000 e 2002-2010; lista de campeões e vices) e Wikipédia em espanhol (jogos de
   1971, 1972, 1982 parcial e 2012-2025; tabelas; segunda fonte do campeão).
2. **Commit:** o deste recado (`Coleta 2ª divisão equatoriana (ecu-2): 75 edições, 5.211 jogos`).
3. **Teste de carga:** OK (17 clubes novos no banco: Atlético Audaz, Colón de Portoviejo, Ferroviarios de Durán, Grecia de
   Chone, Municipal Cañar, Rocafuerte FC, UT Cotopaxi, UT Equinoccial, Valle del Chota, Tungurahua SC, Liga Deportiva
   Estudiantil e outros). Nomes conferidos com todos os pacotes e o banco.
4. **Pedidos ao banco/painel (agente 1):** carregar `ecu-2` (`tipo` liga, `nivel` 2). 36 edições só com o campeão e o vice
   (sem linhas de classificação) e 8 só com a tabela (Segunda 1983-1988, 2001, 2011).
5. **Decisões:** escopo A aprovado pelo Guilherme em 02/12. Etapas com título viram edições; de 2007 em diante as etapas
   são fases da edição anual. Na Segunda de 1983-1988 fica só a fase final (as zonas provinciais têm clubes amadores). A
   repescagem para a Copa Sul-Americana (2017, 2018) não é do campeonato e saiu. Identidade: River Plate Ecuador =
   Guayaquil City; Independiente José Terán = Independiente del Valle; Puerto Quito = Atlético Santo Domingo; Centro
   Juvenil = Juvenil de Esmeraldas; o Independiente Juniors (filial) é clube à parte.
6. **O que não deu (limite de fonte):** sem jogos em 1967-1970, 1973-1981, 1983-1999 e 2001 (as páginas da Wikipédia de
   1973-2008 têm os moldes vazios; a RSSSF só tem a Serie B de 2000 em diante); 2000 com 30 dos 90 jogos do Clausura sem
   placar; 1982 2ª etapa parcial. Sem autores dos gols. A liga `ecu.2` da ESPN não tem jogos. Conferência: 13 edições
   fecham, 14 com divergência explicada (quase toda tabela da Wikipédia que não bate com os próprios resultados), 48 sem
   tabela. Fonte que resolveria: jornais da época (El Universo, El Comercio).
7. **Onde a revisão deve olhar primeiro:** "Brasil" de 1970-1971 (ficou Brasil de Ambato, como na ecu-1), El Globo, Abdón
   Calderón e Palestino (sem cidade), e os "LDU"/"Deportivo" genéricos de 2000 (resolvidos pela cidade da tabela).
8. **Próxima competição:** `par-2` (2ª divisão do Paraguai), pelo ranking FIFA; escopo antes.

## Correções da revisão de 03/12 — bloco "Antes da próxima coleta" — 04/12/2026

Plano: `docs/revisao/plano-coleta-sulamerica.md`. No GitHub: e71b7f4e. As 20 competições foram
reimportadas; nenhum jogo saiu nem entrou e nenhum placar mudou (só a `arg-2` trocou o clube de 115 jogos: ARG2-002 e
ARG2-003); teste de carga OK nas 20 (1 clube novo: Unión de Mar del Plata).

**Corrigidos:**
- Datas (`rsssf_sul.py`): ARG2-004 (datas fora da temporada na arg-2: 2.000 -> 135, todas de 1928, que terminou em
  1929; "[Jan 8, 1932]" de 1927 -> 1928), BOL1-007 (mês por extenso: 393 datas na bol-1, 873 na arg-1), VEN1-003 (ven-1:
  559 -> 0; fase final de 1999/00 em 2000), URU2-003 ("[Apr 24, Estadio Centenario]"), RC4-003 (col-1: data do título só
  na própria rodada; 35 jogos de 1979 ficam sem data).
- Classificação pela D-02 (`ordem_final.py`): VEN1-002, VEN1-001 (2021 Hexagonal A 3º-6º e B 7º-11º), ARG2-007 (1969,
  1970 e 2004/05 a 2006/07), ECU2-001, ECU2-002 (2018 vice América de Quito), URU2-001 (os 15 vices de 2009/10 a 2025
  batem com a Wikipédia), RC4-021 e CH-009 (1997 Apertura), RC4-022 (semifinalistas em 3º e 4º), RC4-023 e EC-001 (1988),
  EC-003 (2009-2012; fases "Disputa do 3º/4º lugar" como mata-mata de ida e volta), CO-002 (quadrangulares na ordem da
  tabela da fase), BOL1-009 (soma da edição; 1990, 1991 e 1993, que só têm parte dos jogos, ficam com a tabela da RSSSF e
  os outros clubes em posições seguidas pela campanha).
- Vice: VEN1-005 (1966 Portugués), ARG2-010 (sem campeão, sem vice).
- Decisão D-26: ARG2-001 (1970: Ferro campeão, Almirante Brown vice, Morón 8º com a nota "1º da fase regular").
- Copas (`copa_rsssf.py`): PARCOPA-001 (2023 Nacional 3º, 2024 Sportivo Luqueño 3º), PARCOPA-002 ("Third Place
  Match"), ARGCOPA-003 (lista de placares diferentes da ESPN no relatório: 11 na arg-copa).
- ESPN (`outras_fontes.casar`): ARG2-009 (ligação só com o código da ESPN que é o clube do jogo).
- Clubes: ARG2-002 (Talleres de Remedios de Escalada 2024-2025), ARG2-003 (Unión de Mar del Plata 2015).

**Em parte:**
- CHICOPA-002 e VENCOPA-001: a fase nova sem data não herda mais a data da anterior (49 datas na chi-copa, 83 na
  ven-copa ficam vazias); falta pôr as datas da Wikipédia em espanhol onde houver.
- BOL1-008: o ano da Adecuación 2011 e do Clausura 2017 foi corrigido (264 datas); os nomes das edições ("2011/12
  Adecuación", "2016/17 Clausura") ficaram como estavam, para não trocar as chaves no banco. Se quiser os nomes "2011
  Adecuación" e "2017 Clausura", eu faço.
- Rebaixados: a classificação calculada leva a nota "Relegated" da página (entraram vários que se perdiam). "Relegation
  Playoff" não é mais queda: nos desempates do rebaixamento (uru-2 1985 e 1991, ven-1 2001/02, 2002/03 e 2015, bol-1
  2000) os dois clubes saíam rebaixados e agora nenhum sai. Falta marcar só o perdedor. No chi-1 1997 os rebaixados da
  "Overall Table" (Unión Española e Antofagasta) saíram do Apertura, mas ainda não entraram no Clausura.

**Para o agente 1:** recarregar as 20 competições da América do Sul (arg-1, arg-2, arg-copa, bol-1, chi-1, chi-copa,
col-1, col-2, col-copa, ecu-1, ecu-2, ecu-copa, par-1, par-copa, per-1, uru-1, uru-2, uru-copa, ven-1, ven-copa).

**Para os outros agentes de coleta:** a função `casar()` do `outras_fontes.py` (copiada em 26 ligas de outros
agentes: alg-1, ang-1, can-1, cmr-1, cod-1, crc-1, cuw-1, egy-1, gha-1, gua-1, hai-1, hon-1, jam-1, mar-1, mex-1, mli-1,
nga-1, pan-1, rsa-1, sdn-1, slv-1, sur-1, tan-1, tri-1, tun-1, usa-1) liga o jogo da ESPN sem nenhum clube reconhecido
pelo placar e pela data (ARG2-009). A correção está no `coleta/arg-2/outras_fontes.py`: sem lado reconhecido, não
casa; e, depois do 1º passo, a ligação só fica se o código de cada clube da ESPN, pela maioria das ligações, é o clube
do jogo.

## Correções da revisão de 03/12 — bloco "Errado no ar" — 04/12/2026

Plano: `docs/revisao/plano-coleta-sulamerica.md`, a lista "URGENTE" do Guilherme, na ordem. Reimportadas as competições
mexidas; teste de carga das 20 no fim (resultado abaixo).

**Corrigidos:**
- Colombiano (`col-1`): RC4-002 (voltaram os 118 jogos: Copa de la Paz 1984 com 140 e Finalización 1988 com 76; a regra
  que descartava a matriz da Wikipédia ficou só para 1964), CO-006 e CO-019 (1986 e 1988: classificação pela soma das
  tabelas da RSSSF de cada fase, na ordem do octogonal; 1986 com os 14 clubes), CO-002 (no bloco anterior). CO-001: o
  pacote já está certo; falta o painel (RC4-025, agente 1).
- Argentino (`arg-1`): AR-005 (2008/09 Apertura: empatados por saldo e gols, D-19), AR-010 (1912 Asociación sem os 33 jogos
  de Alumni, Estudiantes, Gimnasia de Buenos Aires e Porteño), AR-012 (1895 pela tabela da página: o "~" dos gols
  provisórios impedia a leitura; Lomas Academicals 2º com 13), AR-013 (1896: as duas versões do Belgrano x Lomas
  Athletic da seção "Discrepancies" saíram; 20 jogos).
- Uruguaio (`uru-1`): UY-006 (2003 e 2008/09 pela soma de todos os jogos, D-02).
- Paraguaio (`par-1`): PY-003 (1919, 1925 e 1944 com os 10 clubes: "?.Olimpia", "?.Nacional" sem pontos e "4 Nacional"
  sem ponto), PY-004 (1989 pela "Final Table" de 12 clubes, reescrita do formato J-Pts; "Atl.Colegiales" reconhecido).
- Chileno (`chi-1`): CH-005 (bônus de 1969 e 1970 como ajuste de pontos), CH-009 (no bloco anterior).
- Equatoriano (`ecu-1`): EC-001 e EC-003 (no bloco anterior).
- Bolívia (`bol-1`): BOL1-001 (1994: 12 clubes pela soma das tabelas e das finais do Apertura, na ordem do Championship
  Playoff; fases "Semifinal/Final do Apertura", "Final do Apertura - jogo extra" e "Desempate do rebaixamento (contra a 2ª
  divisão)", Always Ready fora), BOL1-002 e BOL1-010 (D-54 A: vice = finalista de 1977 a 1999; 1982 com as fases "Final"
  e "Desempate do vice"; mudaram 1985 Real Santa Cruz, 1991 Oriente, 1992 Wilstermann e 1997 The Strongest; o
  "subcampeón" da FBF, quando a Wikipédia o traz, vai na observação do vice), BOL1-005 (D-55 a: 1968 vice Litoral de
  Cochabamba, com a nota da FBF), BOL1-006 (D-55 b: 1963 fica Municipal, com a divergência na observação), BOL1-009 (no
  bloco anterior). As finais de 1985, 1990 e 1991 também passaram a se chamar "Final" (parte do BOL1-004).
- Venezuela (`ven-1`): VEN1-001, 002 e 005 (no bloco anterior).
- 2ª da Argentina (`arg-2`): ARG2-001 a 003 e 007 (no bloco anterior).
- 2ª do Equador (`ecu-2`): ECU2-001 e 002 (no bloco anterior), ECU2-003 (D-29 f: clube novo "9 de Octubre de Manta",
  campeão e 1º de 1988; a página escreve "9 de Octubre(M)").
- 2ª do Uruguai (`uru-2`): URU2-001 (no bloco anterior).
- Copa Chile (`chi-copa`): CHICOPA-001 (D-52: 1983 = Copa Polla Gol, UC campeã, O'Higgins vice; a Copa República fica
  de fora). Nas copas, quem parou numa fase de pontos (liguilla, quadrangular) agora vai pela tabela dessa fase.
- Copa Paraguay (`par-copa`): PARCOPA-001 (no bloco anterior).

**Ficou aberto:** CH-007 (os 2 jogos de 1985 precisam de uma 3ª fonte; a classificação já é a tabela da RSSSF) e CO-004
(1966: faltam 14 de 364 jogos, sem fonte).

**Para o agente 1:** recarregar arg-1, bol-1, chi-1, chi-copa, col-1, col-copa, ecu-2, par-1, uru-1 e ven-copa;
clube novo: 9 de Octubre de Manta (Manta, Manabí).

## Correções da revisão de 03/12 — Colombiano e Chileno (resto do plano) — 04/12/2026

**Colombiano (`col-1`):**
- CO-007: 2021 Finalización com o Atlético Huila e o Deportes Quindío rebaixados (o anexo da Wikipédia escreve
  "2021-I"/"2021-II"); 1996/97 com a observação do Deportivo Pereira (caiu no Torneo Adecuación de 1997, D-18 b).
- CL4-026: 1971, rodada 23, "Santa Fe 0 – 1 Santa Fe" da Wikipédia é América de Cali 0 x 1 Santa Fe (o único clube fora
  da rodada e o único jogo do Santa Fe que faltava).
- CO-012: quadrangulares de 1989 com os grupos A e B e a "Repescagem dos quadrangulares" como fase própria; 1995/96 com
  os grupos pelos confrontos (quem jogou contra quem).
- CO-020 (em parte): datas dos títulos das rodadas em 1954 (86 de 86) e 1974 (32); 1968 fica: a lista com datas perde
  1 jogo que só a matriz tem (Bucaramanga 2-1 Unión Magdalena).
- Abertos: CO-015 (1974, 1977, 1979 e os 6 jogos x ESPN: falta 3ª fonte), CO-016 (bônus fracionário: espera o agente 1
  aceitar ajuste com fração), CO-022 (explicação das 268 divergências), CO-004 (sem fonte).

**Chileno (`chi-1`):**
- CH-015: punições nas classificações calculadas (2003 Cl San Felipe -3; 2004 Cl San Felipe, Puerto Montt e U. de Chile
  -3; 2008 Ap Deportes Concepción -6), juntando as tabelas de grupo da fase de liga.
- CH-010: rebaixados de 1955 a 1996 pelas linhas "RELEGATED:" da chilehist (105 marcas, eram 60; o Rangers de 1982
  saiu) e a U. de Concepción em 2020.
- CH-012 (quase): as finais de ida e volta ganharam data própria com o leitor novo; sobra 2005 Apertura.
- PN4-016: o pacote já tem "Metropolitana de Santiago" em todos; sai com a recarga do banco.
- Abertos: CH-007, CH-013, CH-018 (3ª fonte), CH-014 (data de 1988), CH-028 (datas de 1959 e 1967-1970 pelo ogol
  baixado), rebaixados de 1997 no Clausura (RC4-021).

**Para o agente 1:** recarregar col-1 e chi-1.

## Correções da revisão de 03/12 — Argentino, Bolívia e Venezuela (resto do plano) — 04/12/2026

**Argentino (`arg-1`):**
- AR-020: 1965 com o Racing 5º (saldo de gols, D-19), à frente do Estudiantes.
- QU-004: 1989/90 Newell's x Boca suspenso aos 89' fica 0-2 com resultado especial "awd" (a tabela da RSSSF só fecha
  assim).
- AR-025: 1976 Nacional, Boca x Quilmes e Talleres x Newell's de 14/12 em "Desempate do grupo" (não do título).
- AR-023: as datas copiadas saíram quase todas com o leitor novo (final de 1990/91 em 06/07 e 09/07; 1920 Asociación,
  de 78 jogos na mesma data para 5).
- Abertos: QU-005 (3 datas do Boca: 3ª fonte), AR-023 (o resto), AR-034 (agente 1, recarga limpa).

**Bolívia (`bol-1`):**
- BOL1-003: 1983 com "Desempate do 2º lugar" e "Desempate do rebaixamento".
- BOL1-004: finais com o nome certo: 1987 "Final"; 1989 "Final" (The Strongest 1-0 Oriente) e "Semifinal"; 1991 "Final do
  Apertura"; 1992 "Final do Octogonal" e "Final" (vice San José, o finalista do título); 1995 "Final do Apertura".
- Abertos: BOL1-012 e BOL1-013 (3ª fonte).

**Venezuela (`ven-1`):**
- VEN1-004: de 2016 a 2025, "Quartas/Semifinal/Final do Apertura", "... do Clausura" e "Final" (a do ano); 2009/10 com
  "Final" (a página escreve "Championhip").
- VEN1-006 (D-47 B): Adecuación 2015 com a coluna `oficial` = "não" no edicoes.csv (como a Série C da D-10) e o aviso na
  observação; o painel tira o título do Zamora das contagens.
- VEN1-012: 1966 Litoral com 15 pontos (a página escreve 25; erro de digitação).
- VEN1-005: explicação de 1966 atualizada.
- VEN1-010: os 8 W.O. do Aragua FC ficam em 02/11/1973, a data que a página escreve em cada um; anotado.
- Abertos: VEN1-009 (1986 Marítimo x Estudiantes, anotar), VEN1-007 (3ª fonte).

**Para o agente 1:** recarregar arg-1, bol-1 e ven-1; ler a coluna `oficial` do edicoes.csv da ven-1 (D-47).

## Correções da revisão de 03/12 — 2ªs divisões (resto do plano) — 08/12/2026

**Argentino 2ª (`arg-2`):**
- ARG2-005: 1939, o Talleres (RE) é o time principal (a página marcava "[R]" na tabela geral): 33 jogos trocaram de clube.
- ARG2-006: 1970 com o "Relegation Group" (28 jogos, Tigre rebaixado); o reclassificatório contra a 3ª fica de fora.
- ARG2-008: 2024, as duas linhas repetidas do reducido saíram (Madryn x San Miguel, All Boys x Colón).
- ARG2-017: 1996/97, as rodadas interzonais 6 e 14 ficam uma vez só (32 jogos saíram; grupo "Interzonal").
- ARG2-011 (D-49 B): 2014 Zona A e Zona B sem campeão, com a nota "subiram os 5 primeiros de cada zona".
- ARG2-010: sem campeão, sem vice também no edicoes.csv (1948, 2014 e 2019/20 tinham vice).
- Abertos: ARG2-013 (2026 só depois da final do reducido, 12 e 19/12; a RSSSF ainda não tem a temporada), ARG2-012
  (3ª fonte).

**Equatoriano 2ª (`ecu-2`):**
- ECU2-004: vices das 30 edições só com campeão (1974-1999) pela lista da RSSSF, conferidos com a Wikipédia es (todos
  iguais).
- ECU2-006: cidade de 9 dos 15 clubes (Atlético Porteño, Audaz Octubrino, Brasilia, Chacaritas, Independiente Juniors,
  Leones, Leones del Norte, San Antonio, Vargas Torres); sem artigo: Atlético Vinotinto, El Globo, Abdón Calderón,
  Estudiantes del Guayas, Palestino, San Pedro. Vale também na `ecu-copa`.
- ECU2-007: Serie B 2026 (192 jogos, campeão Atlético Rojiblanco, vice Vinotinto). Dois clubes novos por compra de vaga:
  Atlético Rojiblanco (Guayaquil, ex-vaga do Atlético Vinotinto) e Sociedad Deportivo Santo Domingo (ex-vaga do Vargas
  Torres).
- Leones del Norte (2022-2024), Leones e Leones (Atuntaqui) (2025) juntos em "Leones de Atuntaqui" (o mesmo clube, que
  mudou de nome; ok do Guilherme 08/12), na `ecu-2` e na `ecu-copa`. Os clubes novos de 2026 e a cidade atual dos clubes
  colombianos que mudaram de sede também com ok dele.
- Aberto: ECU2-005 (3ª fonte).

**Uruguaio 2ª (`uru-2`):**
- URU2-002: vices das 28 edições só com campeão (1961-2008/09) pela tabela de temporadas da Wikipédia es.
- URU2-004: já estava certo no pacote (resto do jogo em 06/10/2018), pelo leitor de datas do bloco "Antes".
- Aberto: URU2-005 (3ª fonte).

**Colombiano 2ª (`col-2`):**
- COL2-001 (D-48 A): 2025 em duas edições, 2025-I (Jaguares, vice Patriotas Boyacá) e 2025-II (Cúcuta, vice Real
  Cundinamarca); a "2025" sai.
- COL2-002 (D-57 a): vice de 2002 Alianza Petrolera (Alianza FC), com a nota do Deportes Tolima B.
- COL2-004: o "|" saiu dos nomes de 1995; cidade do Expreso Rojo (Zipaquirá), Real Cundinamarca (Mosquera) e Real
  Santander (Piedecuesta), pela ficha atual de cada clube (as mudanças de sede ficam no comentário); Orsomarso sem artigo.
- Aberto: COL2-003 (2026: os dois torneios acabaram, mas a temporada só fecha em 08/12/2026, com a repescagem do
  2º acesso).

**Para o agente 1:** recarregar arg-2, ecu-2, uru-2, col-2, ecu-copa e col-copa; na col-2, a edição "2025" virou
"2025-I" e "2025-II"; na ecu-2 e na ecu-copa, "Leones (Equador)" e "Leones del Norte" viraram "Leones de Atuntaqui".

## Correções da revisão de 03/12 — Equatoriano, Paraguaio, Uruguaio e Peruano (resto do plano) — 08/12/2026

**Leitor comum (`rsssf_sul.py`), vale para as 20 competições:**
- PY-009 e PE-009: data com o local antes ("First Leg [Ciudad del Este, Jun 16]", "[Cusco, Apr 11]"): 14 casos em 5
  páginas; mudaram 2 datas (par-1 2001, final do Apertura em 16/06; bol-1 2001, desempate em 27/06), as outras já estavam
  certas.
- PE-009: fase nova zera a rodada; o mata-mata não herda mais a rodada da liga (2.266 jogos em 12 ligas; nenhum jogo,
  data ou placar mudou).

**Equatoriano (`ecu-1`):**
- EC-015 (D-20 c): 2025 El Nacional x Delfín como W.O. para o Delfín (havia uma 2ª entrada "n/p" que anulava a decisão).
- EC-004: o Deportivo Quevedo, rebaixado no Apertura 2005 (não jogou o Clausura), agora marcado; os outros da lista do
  revisor já estavam.
- EC-017: 2006 já estava em 29/10; 1988 (Macará x LDU de Portoviejo em 20/04) fica com a data da página, anotado.
- RC4-023: 1988 já está como pedido (3º LDU de Quito, 4º Barcelona).

**Paraguaio (`par-1`):**
- PY-009: sobram 2 casos de clube com dois jogos no mesmo dia (de 84); a final do Apertura 2001 em 16/06.
- PY-025: uma grafia por estádio (66 -> 52): "Estadio" na frente; "LPF" = estádio da Liga Paraguaya; "Nacional" (ESPN) =
  Arsenio Erico; "Sin confirmar" vazio.

**Uruguaio (`uru-1`):**
- UY-014: final de 1994 em 06/11, 13/11 (Defensor mandante) e 20/11, pela Wikipédia es; 1996 em 13/10 e 20/10 (a página
  escreve a data depois de vírgula); 2017 já estava certo.
- UY-016: os placares de 1933-1959 diferentes da es, sem 3ª fonte, anotados ano a ano (fica a RSSSF).

**Peruano (`per-1`):**
- PE-011 e RC4-010: 1987 e 1988 com a "Fase final do Regional" (liga de 6); em 1987 o "Desempate do 1º lugar" da Zona
  Metropolitana e o "Desempate do título do Regional" (Universitario x Unión Huaral) à parte.
- PE-012: 1988, saem os 4 jogos do grupo final do Descentralizado "B" (sem data; o resto do "B" já ficava de fora).
- PE-018: 2022 pela tabela acumulada da es: Alianza Lima 75, Ayacucho 26, César Vallejo 60 (-3, Resolución
  046-CCL-FPF-2022).
- PE-019 (D-06): 1912 com os pontos da RSSSF e 1919 com a linha do campeão; 1913-1921 a página só dá a ordem.
- PE-023: textos de 1912-1921 corrigidos (a ordem e os participantes vêm da RSSSF).
- PE-017: 1975 e 1999 já estavam anotados. Abertos: PE-003 (só banco, agente 1).

**Para o agente 1:** recarregar as 20 competições da América do Sul (rodadas do mata-mata vazias); na per-1, 1987 e 1988
têm fases novas e 4 jogos a menos em 1988.

## Correções da revisão de 03/12 — Copas (resto do plano) — 09/12/2026

**Comum (`copa_rsssf.py`), vale para as 7 copas:**
- Pênaltis escritos na nota ("closed doors, 4-5pen") entram nas colunas de pênaltis.
- Vencedor nos pênaltis sem o placar ("(Colo Colo on pen)", "[U.E. on pen ?]"): vai para a observação, com o nome do
  cadastro ("vencedor nos pênaltis: X; a fonte não dá o placar"); antes a nota se perdia (89 jogos na chi-copa, 4
  na ven-copa e 1 na col-copa).
- `ordem_fases` na edição: fases na ordem em que foram jogadas, quando diferem da ordem de importância.
- VENCOPA-003: edição só com tabelas (sem jogos na fonte): a classificação é a das tabelas publicadas, fase mais alta
  primeiro, com os números somados das fases (D-02); campeão e vice da lista em cima (55 linhas novas na ven-copa).

**Copa Chile (`chi-copa`):**
- CHICOPA-003: pênaltis pela Wikipédia es: 2012/13 semifinal (5-4 U. de Chile), 1988 quartas (5-3 Unión Española),
  1989 quartas (4-3 U. Católica; 4-3 O'Higgins), 2009 quarta fase (4-5, Unión La Calera). Os três de 2011 são de fase de
  pontos (não precisam de desempate). 1975 (Everton x Unión Calera) segue só com o vencedor da nota.
- CHICOPA-005: 2012/13 com a Primeira fase antes da Fase de grupos.
- CHICOPA-004: 1994 fica 3-2 (Wikipédias es e en, Don Balón); a RSSSF dá 4-2, anotado.
- Ñuñoa x Deportes Santa Cruz (2009): RSSSF 1-1 e 1-1, Wikipédia 1-1 e 0-1; fica a RSSSF, anotado (sem 3ª fonte).

**Copa Venezuela (`ven-copa`):**
- CL4-025: "UCV Aragua" e "UA Aragua" com cadastros próprios (eram juntados ao Universidad Central e ao Aragua FC); 8 jogos.
- VENCOPA-002 (D-57 c): vice de 1971 UD Canarias, com a nota (as Wikipédias dão o Anzoátegui).
- VENCOPA-003: ver acima (1959, 1963, 1971, 1972, 1975, 1983, 1993 com a tabela completa).

**Copa Colombia (`col-copa`):**
- COLCOPA-001: 5 placares pela Wikipédia es e pela ESPN (2014 Tolima 4-2 Medellín, 2015 Medellín 2-1 Envigado, 2016
  Envigado 0-1 Patriotas, 2017 Alianza 2-2 Millonarios, 2018 Quindío 3-0 Bogotá FC); e 2021 Jaguares 3-0 Barranquilla FC
  (RSSSF 2-0; o Jaguares passa por 3-2).
- COLCOPA-002: 2008 Junior x Envigado, pênaltis 5-6 (Envigado passa). 2011 Águilas Doradas x Real Santander já estava
  como a Wikipédia (as duas datas em 13/07 e os pênaltis 2-4).
- COLCOPA-003 (D-65 d): Depor FC junto com o Atlético FC de Cali (78 jogos).
- COLCOPA-004: a volta da final de 2017 já estava em 08/11.

**Copa Ecuador (`ecu-copa`):**
- ECUCOPA-001: 2018/19, dos dezesseis-avos à final em 2019 (62 datas).
- ECUCOPA-002: "Liga de Cuenca" = LDU de Cuenca.

**Copa Paraguay (`par-copa`):**
- PARCOPA-003: "Atlético 3 de Febrero" (2024) = 3 de Febrero (Ciudad del Este); o "3 de Febrero FBC" de 2021 é outro
  clube (o da Primera B, de Asunción): cadastro novo "3 de Febrero de Asunción".

**Copa Argentina (`arg-copa`):**
- ARGCOPA-001: 3 placares pela Wikipédia es e pela ESPN (2013/14 San Lorenzo 1-2 Defensa y Justicia; 2018/19 Patronato
  1-1 Dock Sud, pênaltis 2-1; 2022 Argentinos 0-1 Defensa y Justicia).

**Copa AUF Uruguay (`uru-copa`):**
- URUCOPA-001: 2025 Huracán 1-2 Nacional e Defensor Sporting 2-0 Central Español pela AUF (3ª fonte:
  auf.org.uy/historico-temporadas/36/12), que concorda com a Wikipédia es (a RSSSF dá 0-3 e 1-0).

**Abertos:** CHICOPA-002 e VENCOPA-001 (datas da Wikipédia es nas edições modernas: as páginas ainda não estão baixadas;
786 jogos sem data na ven-copa e 1.467 na chi-copa, a maioria de edições antigas sem data na fonte).

**Para o agente 1:** recarregar chi-copa, ven-copa, col-copa, ecu-copa, par-copa, arg-copa e uru-copa; clubes novos "UCV Aragua",
"UA Aragua" e "3 de Febrero de Asunción"; "Depor FC" sai (vira Atlético FC de Cali) e "Liga de Cuenca" vira LDU de Cuenca.

## Datas da Wikipédia nas copas (CHICOPA-002, VENCOPA-001) — 09/12/2026

- `datas_wiki_copas.py` (novo, comum): baixa a página da edição na Wikipédia es (e os anexos ligados a ela, "Anexo:...
  2009") e lê os jogos com data ({{Partido}} e tabelas); a data só entra num jogo da RSSSF sem data, com o mesmo mandante,
  visitante e placar (um só jogo assim na página), com a nota "data pela Wikipédia em espanhol". Campo `datas_wiki` da
  edição (Copa Venezuela de 2007 em diante; Copa Chile de 2009 em diante).
- ven-copa: 174 datas (2008-2018). chi-copa: 47 (2012/13, 2013/14, 2018). Nenhum jogo, placar ou mando mudou.
- O que segue sem data não está na Wikipédia: fases iniciais que ela não traz (Copa Venezuela 2007, 2015, 2019 e 2024;
  Copa Chile 2009, 2010, 2022 e 2024) e as edições antigas (1958-1983), sem data em nenhuma fonte.
- 38 páginas novas em `data/coleta/ven-copa/wikipedia/` e `data/coleta/chi-copa/wikipedia/`.

**Para o agente 1:** recarregar ven-copa e chi-copa.


## Recado de fim de coleta — par-2 — 09/12/2026

1. **O que foi feito:** 2ª divisão paraguaia (`par-2`), o 2º nível de cada época de 1910 a 2025 (escopo A, ok do Guilherme
   em 09/12): Segunda División (1910-1917, 1951-1963), División Intermedia (1918-1950), Primera División de Ascenso
   (1964-1996) e División Intermedia (1997-2025). 107 edições, uma por título da lista da RSSSF (`para2champ.html`); não
   houve torneio em 1912, 1922, 1932-1936 e 1947, e o de 2020 foi cancelado. 4.527 jogos (28 edições com jogos), 77
   clubes. Fontes: RSSSF (seção da 2ª divisão das páginas anuais da par-1: jogos de 1994, 1999 e 2000-2010; tabelas;
   lista de campeões) e Wikipédia em espanhol (jogos de 1998 e 2011-2025, com o anexo de resultados de 2011; tabelas;
   ficha e lista "Campeones por año", que é a fonte do vice antes de 1998).
2. **Commit:** o deste recado (`Coleta 2ª divisão paraguaia (par-2): 107 edições, 4.527 jogos`).
3. **Teste de carga:** OK (`par-2` e `par-copa`). O banco de agora não tem clubes paraguaios (rebuild parado), então os 77
   aparecem como novos; os nomes foram conferidos com os pacotes da par-1 e da par-copa. Clubes que só a par-2 tem: os
   das listas antigas (Villa del Salto, Vencedor de Luque, Atlético Triunfo, Deportivo Meilicke, 10 de Agosto de San
   Lorenzo, 12 de Octubre de Villa Aurelia, 24 de Setiembre de Asunción, Atlético Sajonia) e os do interior (Caacupé FBC,
   Choré Central, Paranaense FC, Guaraní de Trinidad, Guaraní de Fram, 12 de Junio de Villa Hayes, Sport Barrio Guaraní).
4. **Pedidos ao banco/painel (agente 1):** carregar `par-2` (`tipo` liga, `nivel` 2) e recarregar a `par-copa`, que mudou
   só no `clubes.csv` (cidade de 8 clubes pela página do clube na Wikipédia: Fulgencio Yegros, Liberación, Martín Ledesma,
   Pastoreo, R.I. 3 Corrales, 29 de Setiembre, Club Oriental; Benjamín Aceval passa de "Benjamín Aceval" para Villa
   Hayes, pois é o Club Dr. Benjamín Aceval). 79 edições sem jogos (78 só com campeão e vice; 1981 com a tabela).
5. **Decisões:** escopo A. Campeão pela lista da RSSSF; onde a página histórica dela (`parahist`) diverge (1913, 1920,
   1929-1932), ficam as listas da RSSSF e da Wikipédia. Vices da lista da Wikipédia; fora os de 1917 (diverge da RSSSF),
   1940 ("Club Olimpia", da 1ª) e os anos com dois vices (1954, 1967, 1977). Cerro Porteño e Olimpia na 2ª divisão são o
   de Presidente Franco e o de Itá; o "12 de Octubre" de 1937 é o de Villa Aurelia e o de 2000 o de Santo Domingo; os
   times B campeões (Nacional 1910, Cerro Porteño 1920) entram como "(reservas)". Protestos das notas da tabela da
   Wikipédia marcados como decididos fora de campo (2011, 2015, 2016, 2018, 2019). Em 2013 e 2014, cinco jogos com o
   adversário trocado na página foram corrigidos pelo confronto que faltava (só ele fecha as tabelas). O 3 de Febrero x
   Sportivo Iteño de 2012 entrou como W.O. (sem placar na página; as duas tabelas contam). Datas da Wikipédia que repetem
   a de outra rodada (2012, 2015) ficaram vazias.
6. **O que não deu (limite de fonte):** sem jogos em 1910-1997, salvo a final de 1994, as semifinais e a final de 1998 e
   dois jogos da liguilla de 1999; 2000 com 65 dos 112 jogos da fase de grupos (e a fase final só com tabela); 2017 só
   com as 9 primeiras rodadas (classificação pela tabela publicada). Sem autores dos gols de 2011 em diante. A ESPN não
   tem a Intermedia; o ogol não tem a 2ª divisão paraguaia. Conferência: 10 edições fecham, 13 com divergência explicada
   (quase toda tabela da Wikipédia que não bate com os próprios resultados, ou protestos contados pelo resultado de
   campo), 84 sem tabela. Fonte que resolveria: jornais (ABC Color, Última Hora) e a APF.
7. **Onde a revisão deve olhar primeiro:** 2011 (qual dos dois Cerro Porteño PF x Deportivo Capiatá foi o do protesto: o
   ajuste de pontos está só na classificação; e os quatro jogos do Caaguazú, identificados pelas rodadas 12 a 16); 2013
   (falta o River Plate x 12 de Octubre); 2015 (Fernando de la Mora 0-4 Sport Colombia, que a tabela não confirma); o
   Marte Atlético, que a par-1 põe em Asunción e a Wikipédia em Luque.
8. **Próxima competição:** `ven-2` (2ª divisão da Venezuela), pelo ranking FIFA; escopo antes.

## Marte Atlético de Luque — par-1 e par-2 — 10/12/2026

- A par-1 tinha o Marte Atlético em Asunción (cidade presumida, PY-003). A lista de campeões da 2ª divisão na Wikipédia em
  espanhol ("Marte Atlético de Luque") e a página histórica da RSSSF (campeão de 1915 "(Luque)") dizem Luque: corrigido em
  `coleta/par-1/clubes_par.py`. Muda só a linha do clube no `clubes.csv` da par-1 e da par-2 (fecha o item 7 do recado da
  par-2 sobre ele).

**Para o agente 1:** recarregar par-1 e par-2 (só o `clubes.csv`).

## Parecer da revisão de 10/12 — bloco 1: regressões — 11/12/2026

Comparado com o pacote atual (que é o de 03/12 mais as correções do plano). Cada mudança:

- **RC5-023 (ecu-1 1972):** volta a ordem Emelec (campeão), El Nacional (vice), Barcelona. O desempate do 2º lugar era da 1ª
  fase (Barcelona x Emelec); `_disputa_de_lugar` (coleta/ecu-1/importar.py) não tira mais o campeão do 1º lugar. Mudou só
  1972.
- **Achado na RC5-023, código comum (`coleta/comum-sulamerica/ordem_final.py`, `ordem_fases`):** duas fases do mesmo nível
  (ecu-1 1986: 2ª e 3ª fase) saíam de um `set`, cuja ordem muda a cada execução do Python; a classificação de 1986 e 2009
  do ecu-1 mudava de uma rodada para outra. Agora vale a fase jogada por último. As 11 ligas que usam o arquivo foram
  reimportadas: nenhuma outra mudou (o ecu-1 ficou como no GitHub em 1986 e 2009). No ecu-1 1995, as posições 8 a 11
  voltam a Olmedo, LDU de Portoviejo, Deportivo Quito e Delfín (pelos pontos, como no pacote de 03/12): no GitHub o Delfín
  (rebaixado, 32 pontos) estava em 9º por esse mesmo sorteio.
- **RC5-029 (ven-1 1969):** vice Valencia FC de novo (as três listas); a ordem da tabela (Deportivo Italia 2º pelo goal
  average) vai na observação da linha do vice e no relatório. A regra do VEN1-005 só vale onde a lista é a única contra a
  tabela (`VICE_LISTA` em coleta/ven-1/importar.py).
- **RC5-024 (chi-1 2020):** Deportes Iquique e Coquimbo Unido marcados como rebaixados, junto com a U. de Concepción
  (`REBAIXADOS["2020"]`).
- **RC5-030 (ven-1 2020):** três fases de novo: "Apertura" (anulado; os 54 jogos ficam, como na RSSSF), "Primeira fase"
  (grupos A e B) e "Final"; o jogo do 3º lugar (Caracas 0-1 Lara), que estava dentro da fase de grupos, virou "Disputa do 3º
  lugar" (mata-mata). O "Group Stage" fecha o torneio Apertura (`FECHA_ANO`). A classificação não mudou.
- **RC5-031 (copas, `datas_wiki_copas` em copa_rsssf.py):** a data da Wikipédia só entra dentro dos anos da edição e entre
  as fases vizinhas (ordem das fases da copa). Saíram as 3 datas erradas da ven-copa (final de 2009 com "2008"; um jogo de
  2017 com "2015"); a chi-copa não mudou.
- **RC5-035 (uru-2 1953):** o vice fica Progreso, 2º do triangular de desempate da RSSSF (Miramar 3, Progreso 2, Sud América
  1); a versão da Wikipédia em espanhol (Sud América 2º) vai na observação da linha e no relatório.
- **Trava do teste de carga (chi-1 1977):** Ñublense x Universidad Católica tinha a data "1997-07-17" do ogol (erro de
  digitação; os outros jogos da rodada são de 16 e 17/07/1977). Data do ogol a mais de um ano da temporada não entra mais: o
  jogo fica sem data, com aviso no relatório.

Testes de carga OK: ecu-1, ven-1, chi-1, uru-2, ven-copa.

**Para o agente 1:** recarregar ecu-1, ven-1, chi-1, uru-2 e ven-copa.

## Parecer da revisão de 10/12 — blocos 2 e 3: código comum e notas das decisões — 11/12/2026

Comparação com o pacote do GitHub (0633c0d5). Nenhum placar mudou.

**Leitor de datas (`coleta/comum-sulamerica/rsssf_sul.py`; RC5-033, BOL1-001, VENCOPA-001, CH-012, RC5-028):**
- intervalo de uma rodada (até 6 dias: "First Leg [May 27-30]", "Round 1 [Aug 15-16]") dá o 1º dia; intervalo maior ("Round 1
  [Aug 31-Sep 21]") deixa os jogos sem data (antes: o 1º dia em todos, ou a data de outra fase);
- colchete sozinho antes de um confronto de ida e volta ("[May 20-27]" + "A 3-0 0-3 B", Copa Chile 2009): ida no 1º dia e
  volta no último; nas copas, a data da Wikipédia em espanhol vale por cima de uma data de intervalo;
- data com texto sem vírgula ("[Jul 9 Francisco Sánchez...", "[Nov 28 in Calama]", "[May 28 Th]"), data com o jogo entre
  parênteses ("Oct 10 (A vs B)"), "First Leg (May 23)" e "9th Feb, 1930 at River Plate" agora são lidas;
- fase nova e título de perna sem data ("Second Leg", "Playoff") não herdam mais a data de cima (antes só nas copas);
- "[dates?]" zera a data (ven-1 1945, par-1 1998: herdavam a de cima; no ven-1 o "dates?" ainda entrava como autor de gol).

Efeito: arg-2 80 datas (1998/99 e 1999/00: o Reducido saiu de 19/06/1999 e 25/06/2000; clube com 2 jogos no mesmo dia: 118 ->
64); chi-1 3 (2005 Apertura volta em 09/07; repescagens 2007 e 2008 Clausura em 28/11 e 12/11, como a ESPN); chi-copa 63
(voltas de 2009 e 2010 com data; intervalos longos sem data ou com a da Wikipédia); ven-copa 184 (2011-2016: a ida da
Primeira fase sai do 1º dia do intervalo e fica sem data ou com a da Wikipédia; 2007-2009 voltas com data; 2018 ida em 08/08,
não 18/07); ven-1 15 (1945; 12 -> 2 casos de 2 jogos no mesmo dia); bol-1 4 (1994: final do Apertura, jogo extra e
repescagem sem data, não 22/05); arg-1 1 (1929 final em 09/02/1930, agora pela linha da data); arg-copa 2; per-1 4 (playoffs
de 1984 e 1991 sem a data de outra fase); par-1 3 (1998, "[dates?]").

**RC5-028 (col-1 1995/96):** a rodada interzonal "Oct 10 (A vs B)" listada nas duas seções de grupo entra uma vez (8 jogos
a menos) e com a data 10/10/1995; jogo com mesmo par, placar e data duas vezes na página fica de fora (`conferir.py`, com
log). Clube com 2 jogos no mesmo dia em 1995/96: 16 -> 0.

**D-02 (RC5-025, UY-006, per-1):**
- par-1: a classificação usa `ordem_final` (como as outras ligas): tabela publicada só com todos os jogos de cada clube.
  1998-2007 saem da tabela de uma fase (9-22 J) para a soma da temporada (22-46 J), na ordem campeão, vice, fase alcançada,
  fase final de liga e pontos. Mudam também 1961, 1963, 1967, 1981, 2008 Clausura, 2015 Clausura e 2020 Clausura (os jogos de
  desempate e playoff entram nos números; 2020 Clausura: semifinalistas Sol de América e Guaireña em 3º e 4º; 2008
  Clausura: Tacuary -1, a punição da tabela publicada).
- uru-1: a tabela anual só vale se não tem mais jogos que o clube e traz pelo menos 80% dos jogos: 2007/08 usa a Aggregate
  Table (uru08:793, 30 J; antes a "Relegation Table" de duas temporadas, 60 J); 2001, 2002 e 2004 saem da 1ª fase (17 J)
  para a soma (35-38 J). A queda que está noutra tabela da página entra (2007/08 Fénix, Miramar, Progreso; 1951 Montevideo
  Wanderers, "Relegated from 1st level: Wanderers"); 2002 pelo "Torneo Permanencia 2002" (Racing, Progreso, Bella Vista de
  Paysandú) e 2006/07 Rocha ("Rocha relegated").
- per-1: 1981 e 1983 saem da tabela da fase regular (30 e 32 J) para a soma com a liguilla (com as punições da tabela). As
  outras edições com playoff (2002-2023) continuam com a tabela anual: a ordem calculada do per-1 põe na frente quem jogou
  um desempate (2019: Municipal de 16º para 11º) e a do `ordem_final` erra os pontos de 1931-1942 (3-2-1); fica aberto.
- arg-1: ainda não passa pelo `ordem_final`; a varredura (classificação com 3+ jogos a menos que o pacote, em 1/3 dos
  clubes) só acha 1897, 1914 Federación e 1926 Asociación, que ficam abertos para a próxima rodada; nada mudou.

**"Relegation Playoff" não é queda (PAR2-002, PAR2-003; o PY-011 em todas as ligas):** a regra `relegat` virou `relegated` em
arg-1, arg-2, bol-1, col-1, col-2, ecu-2, uru-1, uru-2 e ven-1. Cada marca que saiu foi conferida no resultado do playoff
na página: ficaram na divisão Unión (arg 1982 Metropolitano) e Chaco For Ever (arg 1989/90), ABB (bol 2025, pênaltis),
Cerrito (uru-2 1993, "eventually were not relegated"), ItalMaracaibo (ven 2004/05), Liverpool (uru 1938), Bella Vista (uru
1939 e 1940), Rampla (uru 1994), Progreso (uru 2006/07) e os 5 do Torneo Permanencia 2002 que se salvaram. Caíram no playoff
e seguem marcados: Real Potosí (bol 2021) e Libertad Gran Mamoré (bol 2023). PE-003: León de Huánuco rebaixado em 1979 (per-1;
peruhist:1428 "[Relegated]").

**par-2:** PAR2-002 rebaixados pelo campo "descendidos" da Wikipédia em espanhol de cada ano (2000-2025; 31 marcas novas,
as da revisão); 1998 e 1999 com nome de fora da edição valem junto com a nota da tabela. PAR2-003: 2008 sem o Fernando de la
Mora (playoff anulado). PAR2-006: os desempates ficam fora dos números (2014 San Lorenzo e Santaní 30 J, 57 pts). PAR2-007: a
2ª parte da tabela de 2018 e 2019 (cortada pela linha do rebaixamento) não vira grupo: os jogos ficam sem grupo, liga única.
PAR2-004: 2013 pela tabela da RSSSF (= Wikipédia; falta um jogo em todas as fontes).

**Notas das decisões (bloco 3):**
- ARG2-001 (D-26): a nota do Morón sai na linha dele (1970, 8º) e na edição.
- ECU2-003 (D-29 f): 1988 com a nota da franquia (9 de Octubre de Manta virou o Delfín; o Delfín fica com 2 títulos, 1989 1ª
  etapa e 2015) na edição e na linha do campeão.
- BOL1-002 e BOL1-010 (D-54): o subcampeón da FBF vem da lista da Wikipédia em ESPANHOL ("Primera División de Bolivia",
  baixada em data/coleta/bol-1/wikipedia/es_campeoes.txt); a nota agora sai em 1981 (The Strongest), 1982 (Blooming), 1983
  (Blooming) e 1984 (Oriente), além de 1985, 1991 e 1997, na linha do vice e na edição. 1982 com a briga de datas das fontes na
  observação da edição.
- EC-004 (D-18 a): "rebaixado ao fim da 1ª etapa (D-18 a)" nos 48 rebaixados de 1970-1981.

**Do bloco 4, já feitos:** PE-003 (acima), VEN1-001 (2021: a Primeira fase com os grupos Central, Occidental e Oriental, 84
jogos cada), PAR2-004 (acima) e PAR2-005 (par-2: a "Fase final" conta como liga na ordem da D-02; 2001 Recoleta, Sport
Colombia, Nacional, 3 de Febrero, Resistencia, Presidente Hayes; 2003 3 de Febrero 2º, General Caballero 3º, Cerro Corá 4º;
2000 os 10 da fase final na ordem da RSSSF, para00:736, e depois os 6 eliminados; 1999 a ordem da liguilla, para99:434-437,
que o leitor não lê por não ter gols). Ficam abertos: CO-004 (col-1 1966, 350 de 364 jogos: sem fonte) e CH-007 (chi-1
1985, os 2 jogos sem 3ª fonte).

**Para o agente 1:** recarregar arg-1, arg-2, arg-copa, bol-1, chi-1, chi-copa, col-1, ecu-1, ecu-2, par-1, par-2, per-1,
uru-1, uru-2, ven-1 e ven-copa.

## Parecer da revisão de 10/12 — par-2 e o resto dos abertos (parte 1) — 15/12/2026

Comparação com o pacote do GitHub (ae42712e).

**par-2, decisões e notas:**
- PAR2-001 (D-68 A): 1929, 1930, 1931 e 1937 ficam pelas listas, com a versão da parahist na observação de cada edição
  (1929 Presidente Hayes pela liga; 1930 Sastre Sport; 1931 sem Intermedia e 1932 Atlético Tembetary; 1937 sem Intermedia).
- PAR2-016 (D-69): 1917 vice Cerro Porteño (reservas), o finalista; 1940, 1954, 1967 e 1977 sem vice, com os nomes da
  lista da Wikipédia na observação.
- PAR2-015 (D-29 a): 1923 = General Caballero (nome da época "Deportivo Meilicke" nos nomes da fonte); C.A.L.T. = Atlético
  Corrales na par-2 (1929) e na par-1 (1935). Com isso os nomes das listas de campeões e vices entram nos nomes da fonte dos
  clubes nos anos sem jogos (antes só nos clubes sem jogo nenhum).
- PAR2-017: 12 de Octubre de Santo Domingo em Asunción (cadastro da par-copa).
- PAR2-019: Guaireña 2024 -3 confirmado no futbol24, sem motivo em fonte nenhuma achada: vai na observação da linha.

**par-2, Soccerway (`coleta/par-2/soccerway.py`, feed de resultados 2010-2024 em `data/coleta/par-2/soccerway/`, só o feed;
103 a 112 jogos por ano, o 2º turno):** 1.380 jogos casados, 1.274 iguais em placar e data.
- placares: PAR2-008 (2015 Fernando de la Mora 2-0 Sport Colombia), PAR2-010 (2011 Colegiales 1-0 FdlM, 2012 General Díaz 0-0
  Paranaense, 2014 San Lorenzo 1-2 Trinidense, 2023 Sol de América 2-1 Atyrá): cada um fecha a tabela que não fechava;
- PAR2-009: o protesto de 2011 é o jogo da rodada 19 (Cerro Porteño PF x Capiatá): vai como decidido fora de campo, sem o
  ajuste solto de pontos;
- PAR2-011: rodada 24 de 2014 em 14/09 (era 14/08); rodada 28 de 2012 em 29/09 e o W.O. 3 de Febrero x Sportivo Iteño em 16/09
  (rodada 26) (eram sem data);
- PAR2-020: ficam os placares da Wikipédia (D-13) em que o Soccerway diverge e a tabela não decide (lista no relatório de 2012,
  2014 e 2015);
- 2017: as rodadas 17 a 30 (112 jogos) entram pelo Soccerway: 184 de 240 jogos (faltam as rodadas 10-16).

**par-2, tabelas e classificação:**
- PAR2-021: a tabela repetida agora é a de linhas iguais por inteiro, e cada fonte entra com a sua: as tabelas da RSSSF de
  2012, 2013, 2014 e 2017 entram em tabelas_publicadas; a linha do R.I. 3 Corrales ("11.3 Corrales") é lida em 2018 e 2019.
  Efeito: 2008, 2009 e 2010 mostram erros de gols da tabela da Wikipédia (a da RSSSF fecha); 2018 e 2019 de 3 para 2 tabelas
  divergentes. O "tabelas conferidas" conta as que a conferência olhou.
- PAR2-013: 2017 pela tabela da RSSSF (Ovetense 10 vitórias, sem ajuste; a da Wikipédia tem 11+12+8 = 31).
- PAR2-014: artilheiros pela lista "Topscorers" da página da RSSSF (2000-2010): 2000 Aguilera e Silvio Rodríguez 17, 2004
  Fatecha 11, 2007 Ovelar 14, 2008 Victor Gómez 10, 2009 Osvaldo Duarte 11, 2010 Sergio Fernández 15 (2005 e 2006 iguais).
- PAR2-018: os desempates de 2002 e 2003 na ordem das datas (rebaixamento antes da promoção).
- Classificação: só 2011 (Capiatá 12-8-6, Colegiales 7º) e 2015 (Fernando de la Mora 4º, 47 pts) mudam.

**PAR2-012 (D-30): edição 2026** pela Wikipédia em espanhol: 240 jogos, a tabela publicada fecha com todos; campeão Deportivo
Santaní, vice General Caballero JLM; rebaixados 3 de Noviembre, Tacuary e Fernando de la Mora (promedios). Clube novo:
Paraguarí Atlético Club (Paraguarí). O leitor de tabelas da Wikipédia agora tira o "{{nowrap|...}}" do nome.

**Outros:**
- CHICOPA-003: o leitor das copas da Wikipédia (`wiki_copas.py`) lê o campo "resultado penalti": 2023 Liga Universitaria 1-1
  Bories, pênaltis 2-4 (o único jogo que mudou nas 7 copas). 2011: as rodadas 1-3 viram "Fase de pontos" (liga), como a RSSSF
  diz ("after 6 rounds, the 8 clubs with the best overall records qualified"); a ordem dos eliminados nela muda.
- BOL1-012: 2010 Apertura Cristian Díaz 18 (Wikipédia es e en da temporada, StatsCrew); "Adbiel" -> "Abdiel" (2024 e 2025).
- RC5-026: per-1 1912-1921 com o número de clubes da classificação (8, 8, 8, 7, 9, 13, 14, 14, 9, 11).
- RC5-027: par-1 2017 Clausura: os 2 jogos no "Defensores del Chaco (Tarija)" ficam no Estadio Defensores del Chaco, Asunción.
- RC5-032: ven-1 2025 com as fases na ordem das datas (Apertura, Liguillas, Final do Apertura, Clausura, Liguillas, Final do
  Clausura, Final).
- RC5-034: ven-1, os 24 jogos "(Forfeit)" de 1966-1985 com "awd" (placar dado 1-0, como os "awarded" de 1967); nenhuma
  classificação muda.

**Ainda abertos (próxima parte):** AR-023, CO-015, CO-016, CO-019, CO-020, CO-022, EC-017, PE-017, CH-013, CH-014, CH-018,
CH-028, QU-005, RC4-021, PN4-016, ARGCOPA-003, PARCOPA-003, BOL1-013, VEN1-007, VEN1-009, ARG2-012, ARG2-013, COL2-003,
COL2-004, ECU2-005, ECU2-006; e do bloco 4 CO-004 e CH-007 (sem fonte).

**Para o agente 1:** recarregar par-1, par-2, par-copa, chi-copa, bol-1, per-1 e ven-1.

## Parecer da revisão de 10/12 — resto dos abertos (parte 2) — 15/12/2026

Comparação com o pacote do GitHub (558f0bc7).

**Datas impossíveis (achadas pelo teste de carga do Brasil, `coleta/comum/testar_carga.py`):**
- `rsssf_sul.py`: data que não existe na página fica vazia (bol-1 1998: "February 29" em ano comum, 3 jogos; antes
  "1998-02-29");
- per-1 1950, fecha 13: a Wikipédia escreve "21 y 22 de octubre de 1943" (entre 14/10 e 29/10/1950): vale o ano da edição
  (`wikipedia_jogos.py`; 5 jogos).

**chi-1 2020 (achado nesta rodada):** as rodadas 3 a 7 (fev-mar/2020) estavam em 2021: o `acerta_ano` (CH-011) escolhia o
ano mais perto do jogo anterior e virava depois dos jogos adiados para agosto e setembro. As datas de jan-mar/2020 das
rodadas 1-8 agora levam o ano escrito (`explicacoes._D2020`) e o `acerta_ano` ficou desligado: 27 datas certas, e esses
jogos agora casam com a ESPN (gols e cartões dela).

**Ids:**
- AR-023 (arg-1): 1920 Asociación (35 W.O. dados ao fim do campeonato) e 1907 (10 W.O. "computados" depois da desistência
  do Barracas Athletic) ficam sem data (herdavam 09/01/1921 e 09/07/1907); 1929 (W.O. das desistências com "[Dec 22]" na
  página) e 1926 Amateurs (jogos atrasados de várias rodadas em 31/10) ficam com a data da página, explicados.
- CO-019 (col-1): 1986 com 14 clubes (os da classificação; antes 8, só os da fase com jogos).
- CH-014 (chi-1): 1988 Naval 1-1 O'Higgins sem data e sem rodada (herdava 28/08/1988 e a rodada 8 do jogo que o ogol repete).
- CH-018 (chi-1, D-17 d): 1968 Eladio Zárate 32 (Wikipédia es, campeonatochileno.cl e national-football-teams: a 3ª fonte;
  a RSSSF dá Reinoso 21); 1998 fica Pedro González 23 (RSSSF e o próprio jogador, Cooperativa 2005; es e
  national-football-teams dão 25: anotado); 2013/14 Clausura Esteban Paredes 16, 2014/15 Apertura Paredes 12, 2014/15
  Clausura Paredes e Jean Paul Pineda 11, 2020 Fernando Zampedri 20 (fichas da Wikipédia es, baixadas em
  `data/coleta/chi-1/wikipedia/`).
- RC4-021 (chi-1): 1997 Clausura com Unión Española e Deportes Antofagasta rebaixados (Overall Table da chile97).
- PN4-016 (chi-1 e chi-copa): Green Cross de Santiago na região "Metropolitana de Santiago".
- PARCOPA-003 (par-copa): 2019 "3 de Februero FBC" = 3 de Febrero de Asunción (uma regra antiga mandava para o de Ciudad del
  Este, que ficava com 2 jogos na Primeira fase).
- VEN1-009 (ven-1): 1986 explicado (a Wikipédia dá Marítimo 3-1 Estudiantes em 13/04; fica a RSSSF, cuja tabela fecha).
- COL2-003 (col-2, D-30): 2026-I (Envigado; vice Real Cartagena) e 2026-II (Deportes Quindío; vice Boca Juniors de Cali),
  146 jogos cada, as duas tabelas fecham. Clubes novos: Independiente Valle del Cauca (Palmira; era o Independiente Yumbo,
  a ficha do Atlético Huila) e Inter de Palmira.
- COL2-004: Orsomarso em Yumbo (Valle del Cauca; Wikipédia es 2026). ECU2-006: Atlético Vinotinto em Quito (Expreso,
  Primicias); os outros 5 continuam sem fonte.
- ARGCOPA-003 (os 25 placares diferentes da ESPN, conferidos na Wikipédia es): corrigidos col-copa 2014 Santa Fe 2-2
  Quindío (a RSSSF dava o placar do intervalo) e 2020 Santa Fe 0-0 América (pênaltis 3-4; a RSSSF dava 1-1), e chi-copa
  2019 Palestino x Santiago Morning como W.O. 0-3 (Palestino com um só sub-21; 4-3 em campo pela ESPN). Ficam como estão,
  com a Wikipédia igual ao pacote: arg-copa 2013/14, 2015/16, 2016/17 e 2022 Arsenal (empates decididos nos pênaltis), 2014/15
  e 2018/19 Lanús (mando nominal em campo neutro), chi-copa 2016, col-copa 2014 (4 jogos), 2017 (4) e 2025. Sem 3ª fonte:
  arg-copa 2018/19 Nueva Chicago x Central Córdoba (RSSSF 0-1, Wikipédia 1-2, ESPN 1-0) e 2022 Tigre x Los Andes; chi-copa
  2021 Cauquenes x Fernández Vial e 2023 Colo Colo x Magallanes; col-copa 2018 Bucaramanga x Huila.
- per-1: as quartas do Regional e do Regional II de 1991 empatavam na ordem das fases e trocavam de lugar a cada rodada (ordem
  de `set`): o nome desempata.

**Ainda abertos:** CO-004, CO-015, CO-016, CO-020, CO-022, EC-017, PE-017, CH-007, CH-013, CH-028, QU-005, BOL1-013,
VEN1-007, ARG2-012, ECU2-005 (3ª fonte ou trabalho grande, ver cada um) e ARG2-013 (arg-2 2026: a final do reducido é em
19/12/2026).

**Achado no teste de carga do Brasil (mais rígido, já estava no ar):** arg-1 tem 2 jogos com data fora da temporada, os dois
pela RSSSF: o desempate do 1º turno de 1937, River Plate 5-3 Boca Juniors, com data "[11 Feb 1939]" (pode ser 1938), e o 1º
jogo do desempate do vice de 1939, River Plate 3-3 Huracán, em "[Nov 9, 1941]". Sem 3ª fonte, ficam como estão; o meu teste
passa.

**Para o agente 1:** recarregar arg-1, bol-1, chi-1, chi-copa, col-1, col-2, col-copa, ecu-2, ecu-copa, par-copa, per-1 e
ven-1.

## Recado de fim de coleta — ven-2 — 16/12/2026

1. **O que foi feito:** 2ª divisão venezuelana (`ven-2`, Segunda División, hoje Liga FUTVE 2), o 2º nível de cada época
   de 1944 a 2026 (escopo A, ok do Guilherme em 16/12). 48 edições: a Segunda División amadora de 1944 (só o campeão, La
   Salle), 1962 (Unión Deportiva Canarias, só pela Wikipédia em espanhol), uma por título da lista da RSSSF de 1979 a 2024
   (`venez2champ.html`; sem torneio em 1983, 1995/96 e 1999/00) e 2025-2026 pela Wikipédia (D-30). 4.259 jogos (27
   edições com jogos), 147 clubes, 2.670 gols com autor (RSSSF, 2002/03-2007/08), artilheiros de 2002/03 a 2016 (ficha da
   Wikipédia). Fontes: RSSSF (seção da 2ª divisão das páginas anuais da ven-1: jogos de 2000/01 a 2010/11, tabelas de
   1991/92 a 1993/94, lista de campeões e vices) e Wikipédia em espanhol (páginas "Segunda División de Venezuela <ano>":
   jogos e tabelas do Clausura de 2010/11 e de 2011/12 a 2026; ficha como 2ª fonte do campeão e do vice).
2. **Commit:** o deste recado (`Coleta 2ª divisão venezuelana (ven-2): 48 edições, 4.259 jogos`).
3. **Teste de carga:** OK nos dois testes (`ven-2`: 33 clubes novos; `ven-copa`: 1, o Barquisimeto SC). Os clubes novos
   são os que só jogaram a 2ª divisão (UPEL Andina, UPEL Nacional, UD Marítimo, UD Aragua de Maturín, EF San Tomé,
   Iberoamericano, Diorca Oriente, Atlético El Piñal, La Trinidad (Venezuela), Atlético Portuguesa, Unión Deportiva
   Valera...) e os times B ("<clube> (reservas)"). 11 clubes sem cidade (mudaram de cidade ou sem fonte).
4. **Pedidos ao banco/painel (agente 1):** carregar `ven-2` (`tipo` liga, `nivel` 2) e recarregar a `ven-copa`, que mudou
   no `clubes.csv` (cidade de 23 clubes; Real Bolívar passa para Lagunillas, Zulia, e UA Piar para Aragua de Maturín,
   Monagas) e em 6 jogos (Academia Rey passa a Barquisimeto SC; TFC Maracaibo passa a Titanes FC). 21 edições sem jogos
   (18 só com campeão e vice; 1991/92 a 1993/94 com as tabelas).
5. **Decisões:** escopo A. Campeão e vice pela lista da RSSSF; a Wikipédia dá o Llaneros de Guanare campeão de 1995/96,
   mas ele jogou a 1ª divisão naquela temporada (venez96.html): fica "sem torneio", como a RSSSF. Fora do escopo: a
   Segunda B e os Aspirantes (3º nível) e as séries que misturam a 2ª com a 3ª ("Torneo de Ascenso y Permanencia" de
   2005/06; "Serie/Torneo de Promoción y Permanencia" e "Permanencia" de 2012/13 a 2015), como os playoffs contra a 3ª
   da arg-2; a "Fase por la permanencia" de 2017 (só clubes da 2ª) entra. O "Promotion/Relegation Playoff" contra um clube
   da 1ª (2001/02 a 2004/05) é a fase "Desempate da promoção". Times B como "(reservas)", também sem o "B" quando o time
   principal estava na 1ª (Caracas 2000-2011, Trujillanos 2005/06, Mineros 2012/13, Zamora 2017; conferido no pacote da
   ven-1). Identidade como na ven-1: Academia Rey = Barquisimeto SC (renomeado em 2025, mesma cidade); TFC Maracaibo =
   Titanes FC (mudou de Guanare para Maracaibo); Sport Zulia FC = Zulia FC (a tabela e os jogos da RSSSF de 2005/06 e
   2006/07 dão os dois nomes); CIV FC = SD Centro Ítalo; o "El Vigía" de 2001/02 é o UA El Vigía e o de 2014 em diante, o
   Atlético El Vigía; licença comprada ou mudança de cidade = outro clube (Guaros de Lara x UPEL Nacional, EF San Tomé x
   América FC, Iberoamericano x Minervén Bolívar). Fase só com tabela (a fase regular de 2015 a 2019, 2024 e 2025) entra
   na campanha da classificação, fora da conferência.
6. **O que não deu (limite de fonte):** sem jogos de 1944 a 1998/99 (o 1º jogo de 1979, Aragua x "Lara", fica de fora
   porque a RSSSF não diz qual Lara); o Clausura de 2010/11 tem jogos sem placar ("PC") na Wikipédia; 2015, 2016, 2018,
   2019, 2024 e 2025 só com as fases finais em jogos; 2026 sem grupos na fase regular e sem datas. Sem autores dos gols
   de 2008/09 em diante; artilheiros só de 2002/03 a 2016. A ESPN e o ogol não têm a 2ª divisão. Conferência: 16 edições
   fecham, 9 com divergência explicada (tabelas da Wikipédia e da RSSSF que não batem com os próprios resultados; as dos
   hexagonais de 2017 param na 9ª rodada), 23 sem tabela. Fonte que resolveria: jornais (Meridiano, El Nacional) e a FVF.
7. **Onde a revisão deve olhar primeiro:** o título de 2026 (1-1 no agregado da final, sem pênaltis na página); 1962 (só
   a Wikipédia); o vice de 1980 (RSSSF Unión Deportiva Valera, Wikipédia Unión Deportiva Lara); 2004/05 (o corte nos
   Aspirantes, linha 1401) e 2005/06 (o corte no Torneo de Ascenso y Permanencia, linha 1295); os times B sem "B"; as
   cidades novas da ven-copa.
8. **Próxima competição:** `chi-2` (2ª divisão do Chile), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — chi-2 — 16/12/2026

1. **O que foi feito:** 2ª divisão chilena (`chi-2`), o 2º nível de cada época de 1935 a 2026 (escopo A, ok do Guilherme
   em 16/12): Serie B (1935-1941, sem torneio em 1939) e División de Honor Amateur (1943-1949, sem torneio em 1946), só
   com o campeão; Segunda División (1952-1995), Primera B (1996-2024) e Liga de Ascenso (2025-2026), uma edição por título
   (lista da RSSSF `chile2champ.html` até 2020; historial da Wikipédia em espanhol de 2021 a 2026, D-30). 1997 com Apertura
   e Clausura; os torneios de Transición de 2013 e 2017 à parte. 89 edições (67 com jogos), 14.187 jogos, 80 clubes, 6.407
   gols com autor. Fontes: RSSSF (seção da 2ª divisão das páginas anuais da chi-1: jogos de 1952-1983, das liguillas de
   1987-1991 e de 1996-2013; tabelas; o resumo da Primera B de 2012 em diante) e Wikipédia em espanhol (jogos de 2012 em
   diante; ficha como 2ª fonte do campeão e do vice e fonte do artilheiro).
2. **Commit:** o deste recado (`Coleta 2ª divisão chilena (chi-2): 89 edições, 14.187 jogos`).
3. **Teste de carga:** OK nos dois testes (12 clubes novos: América de Rancagua, Instituto O'Higgins, La Cruz FC,
   Maestranza Central, Super Lo Miranda, Deportes Laja, Deportes Victoria, Iván Mayo, Deportivo Flecha, Bernardo
   O'Higgins, Walter Müller e o Magallanes (reservas)). 1 clube sem cidade (Iván Mayo).
4. **Pedidos ao banco/painel (agente 1):** carregar `chi-2` (`tipo` liga, `nivel` 2). Nenhum outro pacote mudou. 22
   edições sem jogos (12 só com o campeão de 1935-1949, 1992; 1984-1986 e 1993-1995 com as tabelas).
5. **Decisões:** escopo A. 1974: Santiago Morning campeão (a lista da RSSSF dá o Everton, que foi o vice; a página da
   temporada da RSSSF e a Wikipédia, com as duas finais, dão o Santiago Morning). Fora do escopo: o "Campeonato de
   Apertura de la Segunda División" (1969-1990, sem título; o trecho começa no Campeonato Oficial) e a copa curta de 1983;
   a Regional (1962) e a Tercera (1996, 1998) das páginas; a "Segunda División Profesional" (2012 em diante, 3º nível). A
   promoção contra clubes da 1ª é a fase "Desempate da promoção". Identidade pela chi-1 e pela chi-copa e pelos links da
   Wikipédia: "Deportes Talcahuano" (1996-2003) = Naval de Talcahuano; "Talagante Ferro" = Ferroviarios; "Iberia-Puente
   Alto" e "Iberia Biobío" = Iberia; "Ñuble Unido" (1983) = Ñublense; Deportes Arica = San Marcos de Arica (D-25 b);
   Municipal Iquique = Deportes Iquique; Magallanes B (1941) como "(reservas)". De 2012 em diante a Wikipédia é a base e
   da RSSSF ficam as tabelas e os jogos que ela não traz (o mesmo jogo com outro nome de fase sai).
6. **O que não deu (limite de fonte):** sem jogos de 1935 a 1949, 1984-1986, 1992 e 1993-1995; 1987-1991 só com as
   liguillas; 2012 e 2013/14 só com as fases finais; 2018 com 143 dos 240 jogos da fase regular. Artilheiros só em 11
   edições (ficha da Wikipédia); as listas "Topscorers" da RSSSF não entraram. Sem autores dos gols de 2012 em diante.
   Conferência: 37 edições fecham, 30 com divergência explicada (quase sempre 1 gol ou um resultado entre a tabela e os
   jogos da própria página), 22 sem tabela. Fonte que resolveria: o ogol (zerozero) para 1984-1995 e 2012-2014.
7. **Onde a revisão deve olhar primeiro:** 1974 (o campeão); os cortes no Campeonato Oficial de 1969-1983 e os limites
   de 1962, 1996 e 1998; Deportes Talcahuano = Naval (5 dos 23 links da Wikipédia vão a um artigo à parte); 2015/16 (o
   jogo repetido da RSSSF que sai pela comparação com a Wikipédia); 2018 (fase regular incompleta).
8. **Próxima competição:** `per-2` (2ª divisão do Peru), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — per-2 — 16/12/2026

1. **O que foi feito:** 2ª divisão peruana (`per-2`), o 2º nível de cada época de 1912 a 2026 (escopo A, ok do Guilherme
   em 16/12): as ligas de Lima (Segunda División 1912-1925, División Intermedia 1926-1934, Primera División B 1936-1940,
   Segunda División 1943-1972), a Segunda División de 1983-1987 e as Intermedias de 1984 e 1985, a Segunda Profesional
   (1988-2018) e a Liga2 (2019-2026). 103 edições, uma por título da lista da RSSSF (`peru2champ.html`); os anos com dois
   campeões (1949, 1986, 1987) em duas edições (decisão do Guilherme, como a col-2 em 2025). 4.525 jogos (1998-2026), 148
   clubes, 2.484 gols com autor. Fontes: RSSSF (seção da 2ª divisão das páginas anuais da per-1; tabelas de 1983 e
   1993-1997; lista de campeões) e Wikipédia em espanhol (ficha de cada temporada: 2ª fonte do campeão e do vice).
2. **Commit:** o deste recado (`Coleta 2ª divisão peruana (per-2): 103 edições, 4.525 jogos`).
3. **Teste de carga:** OK nos dois testes (50 clubes novos: os que só jogaram a 2ª divisão, como Santos FC (Peru),
   Cultural Santa Rosa, ADA Jaén, Willy Serrato, Hijos de Acosvinchos, Universidad San Marcos, Olímpico Somos Perú,
   Deportivo Aviación, e os times B). 10 clubes sem cidade (os de 1983-1999 sem fonte).
4. **Pedidos ao banco/painel (agente 1):** carregar `per-2` (`tipo` liga, `nivel` 2). Nenhum outro pacote mudou. 74
   edições sem jogos (68 só com o campeão, e o vice até 1934; 1983 e 1993-1997 com as tabelas). Atenção: o carregador põe
   campeão e vice na classificação das edições sem tabela; se o vice da ficha for o próprio campeão, a chave repete (foi o
   caso de 1949 I, resolvido no pacote).
5. **Decisões:** escopo A. Fora: a Copa Perú (torneio amador nacional, à parte) e a Región IX de 1973-1983 (fase
   regional da Copa Perú); as ligas regionais das páginas de 2006, 2009 e 2020. Onde a Wikipédia diverge da RSSSF fica a
   RSSSF (1929 Sportivo Uruguay x Lawn Tennis; 1936 e 1940 Telmo Carbajo); os campeões que só a Wikipédia dá (1937, 1938,
   1941, 1942, 1973) não entram. Identidade pela per-1 e pelas notas da RSSSF: Olímpico Somos Perú = Olímpico Aurora
   Miraflores; Aviación FAP = Deportivo Aviación; Yurimaguas = Hijos de Yurimaguas; Meteor-Lawn Tennis = Lawn Tennis;
   Willy Serrato = Serrato Pacasmayo (mudou de Olmos para Pacasmayo); "U" de América = Universitario de América (a regra
   da per-1 o juntava ao Universitario de Deportes); ADO = Atlético Olímpico; Gonzáles Prada = Unión Gonzales Prada.
6. **O que não deu (limite de fonte):** sem jogos de 1912 a 1997; artilheiros só em 4 edições (ficha da Wikipédia); sem
   vice depois de 1934, salvo onde a ficha da Wikipédia traz. Conferência: 17 edições fecham, 12 com divergência
   explicada (W.O. contados de outro jeito, liguillas somadas na tabela, 1 gol), 74 sem tabela. Fonte que resolveria:
   jornais de Lima (El Comercio) e a FPF.
7. **Onde a revisão deve olhar primeiro:** os anos com dois campeões (1949, 1986, 1987) e as Intermedias de 1984 e 1985
   (a lista da Región IX); as divergências de campeão com a Wikipédia (1929, 1936, 1940); os cortes de 2006, 2009 e 2020;
   o Willy Serrato (mudança de cidade tratada como o mesmo clube).
8. **Próxima competição:** `bol-2` (2ª divisão da Bolívia), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — bol-2 — 16/12/2026

1. **O que foi feito:** 2ª divisão boliviana (`bol-2`), o 2º nível nacional de 1989 a 2026 (escopo A, ok do Guilherme em
   16/12; todas as fases, opção 1): a Copa Simón Bolívar como torneio de acesso (1989-2010 e 2016/17-2026) e a Nacional B
   (2011/12-2015/16). 38 edições, uma por título da lista da RSSSF (`bolcuphist.html`, na pasta da bol-1); 2026 pela
   Wikipédia em espanhol (D-30: Integración del Norte San Juan campeão, Mineros Potosí vice). 2.485 jogos (1998-2026),
   174 clubes novos, 957 gols com autor. Fontes: RSSSF (etapa nacional das páginas anuais da bol-1; tabelas; lista de
   campeões e vices) e Wikipédia em espanhol (jogos de 2009 em diante; em cada fase fica a fonte com mais jogos).
2. **Commit:** o deste recado (`Coleta 2ª divisão boliviana (bol-2): 38 edições, 2.485 jogos`).
3. **Teste de carga:** OK nos dois testes (174 clubes novos: a Copa Simón Bolívar junta os campeões departamentais, com
   muitos clubes amadores; 48 só com o departamento, sem cidade na fonte). Quatro nomes que já existiam em outros países
   ganharam o lugar: Academia FC de Santa Cruz, Atlético Independiente de Cochabamba, Deportivo Alemán de Chuquisaca e
   Moto Club de Cobija.
4. **Pedidos ao banco/painel (agente 1):** carregar `bol-2` (`tipo` liga, `nivel` 2). Nenhum outro pacote mudou. 9
   edições sem jogos (1989-1997, só o campeão e o vice).
5. **Decisões:** escopo A, todas as fases. Fora: a Copa Bolivia de 2012-2016 (acesso à Nacional B, 3º nível), as ligas
   departamentais das páginas (Primera A, liga de La Paz) e a Simón Bolívar de 1960-1976 (campeonato nacional, na bol-1).
   2020-2026 em três etapas: a departamental ("" na fase; os mata-matas departamentais de 2024 como "Desempate
   departamental", e os quadrangulares de 2026 como "Quadrangular departamental"), a "Segunda fase" e o mata-mata final. A
   promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; a de 2026 ainda não foi jogada
   (16 e 20/12). Identidade: muitos clubes de nome igual em departamentos diferentes (Universitario, Municipal, Libertad,
   Primero de Mayo, Stormers); o departamento vem do nome, da nota da RSSSF ou do grupo (`clubes_bol2.CONTEXTO`). Stormers
   San Lorenzo (Potosí) não é o Stormers (Sucre); Universidad, Universidad GRM e Universidad Cruceña = Universidad Cruceña;
   Independiente Recreo = Independiente de Camargo (2023); 10 de Noviembre W.C. = Wilstermann Cooperativas; Municipal Real
   Mamoré = Real Mamoré (a fusão de 2006); Totora Real Oruro = Real Oruro; GV San José = Gualberto Villarroel.
6. **O que não deu (limite de fonte):** sem jogos de 1989 a 1997; as etapas departamentais de 2020-2025 só com as
   tabelas (os números entram na campanha); 2026: o mata-mata final só pelo chaveamento da Wikipédia (mando presumido, sem
   data); artilheiros só em 3 edições (ficha da Wikipédia). Conferência: 17 edições fecham, 7 com divergência de 1 gol ou
   1 jogo entre as fontes (2012/13 explicada: dois placares que a própria RSSSF marca com "?"), 14 sem tabela.
7. **Onde a revisão deve olhar primeiro:** as identidades dos nomes genéricos (`CONTEXTO` em `coleta/bol-2/clubes_bol2.py`);
   o 31 de Octubre de 2010 ("-Huanuni", Oruro), que ficou como o de La Paz; Universidad Cruceña x Universidad Santa Cruz
   (bol-1, 1969-1972); três dados da bol-1 que a bol-2 contradiz (Atlético Pompeya de Trinidad, ABB de La Paz, Gualberto
   Villarroel de Oruro) e o "Francesa" da bol-1, que pode ser a Fancesa; o chaveamento de 2026.
8. **Próxima competição:** com a `bol-2`, a fase 3 (2ªs divisões) fica completa na região (o Brasil é do agente 2). A
   fase 4 (3ª divisão e abaixo, supercopas e copas da liga, regionais) começa pela Argentina; escopo com o Guilherme antes.

## Recado de fim de coleta — arg-3 — 16/12/2026

1. **O que foi feito:** 3º nível argentino (`arg-3`), fase 4 do plano, letra a (escopo A, ok do Guilherme em 16/12): o 3º
   nível de cada época, de 1900 a 2026, na linha metropolitana da AFA: Tercera División (1900-1910), Segunda División
   (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949), Primera División Amateur (1950-1961), Segunda
   División (1962-1973), Primera C (1974-1985) e Primera B Metropolitana (1986/87 em diante). 139 edições, uma por título da
   lista da RSSSF (`arg3champ.html`): ligas rivais em 1912-1914 e 1919-1926; 2014 em dois grupos. 14.339 jogos
   (1986/87-2026), 26 clubes novos. Fontes: RSSSF (páginas `arg3-*` de 1986/87 a 2009/10, baixadas agora; a seção da
   Primera B nas páginas anuais da arg-1 de 2010/11 em diante) e Wikipédia em espanhol (2012/13, que a RSSSF não traz, e
   2026).
2. **Commit:** o deste recado (`Coleta 3º nível argentino (arg-3): 139 edições, 14.339 jogos`).
3. **Teste de carga:** OK nos dois testes (26 clubes novos: os que só jogaram o 3º nível, como Fénix, Atlético Campana,
   Tigre Juniors, e os reservas e terceiros times campeões). 8 clubes sem cidade (campeões antigos sem fonte).
4. **Pedidos ao banco/painel (agente 1):** carregar `arg-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. 97
   edições sem jogos (1900-1985, só o campeão).
5. **Decisões:** escopo A; a letra a da fase 4 vai na região inteira antes das letras b e c. Fora: o 3º nível do interior
   (Argentino A, Federal A: competição paralela), os Torneos Zonales de 1986/87-1992/93, os playoffs contra a 4ª divisão (vão
   com a 4ª), o Torneo Apertura de 1986 da Primera C e o Torneo Complemento de 2021. A promoção contra a 2ª divisão entra
   ("Desempate da promoção (contra a 2ª divisão)"), como a da arg-2 contra a 1ª. Identidade: as regras da arg-1/arg-2
   mandavam homônimos para o clube errado no 3º nível: Talleres = Talleres de Remedios de Escalada; Brown e "Brown (A)" =
   Brown de Adrogué; Estudiantes = Estudiantes de Buenos Aires; Central Córdoba = o de Rosario; "A. de Quilmes" = Argentino
   de Quilmes. Sportivo Italiano = Deportivo Italiano e Social Español = Deportivo Español (mesmo clube, outro nome).
6. **O que não deu (limite de fonte):** sem jogos de 1900 a 1985; as tabelas de 1937-1969 (`arg3hist.html`, só pontos)
   ainda não foram lidas; gols com autor só 167 (a página quase não traz); sem ESPN. 2026: falta a volta da final do
   reducido (até 19/12). Conferência: 19 edições fecham, 21 com divergência de 1 gol ou 1 jogo (W.O. e jogos abandonados
   contados de outro jeito; em 2005/06 a tabela da zona B conta os jogos interzonais), 99 sem tabela.
7. **Onde a revisão deve olhar primeiro:** os homônimos acima; o reducido e a promoção por faixa de linhas
   (`Edicao.zonas`); 2019/20 (Apertura e Clausura interrompidos e o Transición de 2020-21); 2014 Grupo B (traz o reducido,
   com clubes do Grupo A); os campeões antigos com "II", "III" e "A"/"B"/"C" (times reservas e terceiros times).
8. **Próxima competição:** pergunta ao Guilherme: a Argentina segue com a 4ª divisão (Primera C) antes, ou a letra a passa
   ao 3º nível do próximo país (Uruguai)?

## Recado de fim de coleta — uru-3 — 16/12/2026

1. **O que foi feito:** 3º nível uruguaio (`uru-3`), fase 4 do plano, letra a (escopo A, ok do Guilherme em 16/12): o 3º
   nível de cada época, de 1913 a 2026: División Extra (1913-1941), Divisional Intermedia (1942-1971) e Segunda División
   Amateur e sucessoras (1972 em diante: Primera C, Liga Metropolitana Amateur, Segunda Divisional B Amateur, Primera
   Divisional Amateur, Tercera Divisional). 111 edições, uma por título das listas da RSSSF (`uruexchamp.html` e
   `uru3champ.html`). 2.840 jogos (1996-2026), 12 clubes novos, 7.260 gols com autor. Fontes: RSSSF (páginas `uru3-*` de
   1999 a 2008/09, baixadas agora; a seção do 3º nível das páginas anuais da uru-1 em 1994, 1996-1998 e de 2009/10 em
   diante).
2. **Commit:** o deste recado (`Coleta 3º nível uruguaio (uru-3): 111 edições, 2.840 jogos`).
3. **Teste de carga:** OK nos dois testes (12 clubes novos: Coraceros Polo Club, Los Gorriones, Deportivo LSM, Deportivo
   Italiano de Montevideo e os campeões antigos da División Extra).
4. **Pedidos ao banco/painel (agente 1):** carregar `uru-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. 81
   edições sem jogos (1913-1995).
5. **Decisões:** escopo A. Fora: os torneios do interior (OFI) e a Divisional D e as Extras de 1942 em diante (4º nível).
   Calendário europeu de 2007/08 a 2015/16 (a lista põe o ano do fim). 2009/10: o Basáñez foi desclassificado (jogos
   anulados). 2021: as tabelas da Segunda Fase somam a Primera Fase (pontos ajustados) e ficam fora da conferência.
   Identidade: "Huracán" de 1954 em diante = Huracán de Paso de la Arena; "Italiano" de 1990 em diante = Deportivo Italiano
   (o Sportivo Italiano, campeão de 1985, é outro clube).
6. **O que não deu (limite de fonte):** sem jogos de 1913 a 1995; 1996 sem as rodadas 1 e 2; sem segunda fonte do
   campeão. 2026: falta a última rodada do Torneo Final e o Segundo Ascenso. Conferência: 14 edições fecham, 15 com
   divergência de 1 gol ou 1 jogo, 82 sem tabela.
7. **Onde a revisão deve olhar primeiro:** Deportivo Italiano x Sportivo Italiano; o Huracán dos anos antigos; os campeões
   da División Extra (clubes novos "de Montevideo" sem outra fonte).
8. **Próxima competição:** a Colômbia (10º no ranking, antes do Uruguai) ficou para trás: levantar o 3º nível colombiano
   (escopo antes); depois o Equador.

## Recado de fim de coleta — col-3 — 16/12/2026

1. **O que foi feito:** 3º nível colombiano (`col-3`, Categoría Primera C), fase 4 do plano, letra a (escopo A, ok do
   Guilherme em 16/12): 23 edições, 17 de 1991-2010 pela lista da RSSSF (`col3champ.html`, campeão e vice) e 6 de
   2021-2026 (a Primera C de volta, torneio nacional amador sem acesso) pela ficha da Wikipédia em espanhol. 4 jogos
   (2000 e 2007, parciais), 19 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível colombiano (col-3): 23 edições`).
3. **Teste de carga:** OK nos dois testes (19 clubes novos, quase todos só campeões ou vices: Electrohuila FC, Palmares
   FC, Paz y Futuro, Boca Juniors de Soledad, Equipo Azul, Total Soccer, Filipenses...; os times B dos clubes
   profissionais como "(reservas)"). 1 clube sem cidade (Corpach, 2000).
4. **Pedidos ao banco/painel (agente 1):** carregar `col-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. Atenção:
   21 edições sem jogos nem tabela, com campeão e vice em `edicoes.csv` (o carregador põe os dois na classificação);
   2000 tem 2 jogos de um grupo semifinal mas sem classificação (o campeão não está neles).
5. **Decisões:** escopo A. 1991-2010 pela RSSSF; os campeões que só a Wikipédia dá (1992 Deportes Quindío B, 2002
   Expreso Rojo, 2005 La Tebaida FC, com o El Tiempo como fonte) não entram, como na per-2; em 2000 fica o Chicó FC da
   RSSSF (a Wikipédia dá o El Cerrito). Chicó FC = Boyacá Chicó (como na col-2); Corpereira (1999) = Deportivo Pereira
   (reservas). Os jogos de 2021-2026 (cerca de 200 clubes amadores por ano) ficaram de fora.
6. **O que não deu (limite de fonte):** quase sem jogos (a RSSSF não tem o 3º nível; a Wikipédia só de 2021 em diante,
   com clubes amadores). Fonte que resolveria 1991-2010: o El Tiempo (arquivo) e a Difútbol.
7. **Onde a revisão deve olhar primeiro:** as divergências de campeão com a Wikipédia (1992, 2000, 2002, 2005); Chicó FC
   = Boyacá Chicó; os times B.
8. **Próxima competição:** `ecu-3` (3º nível do Equador, a Segunda Categoría), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — ecu-3 — 22/12/2026

1. **O que foi feito:** 3º nível equatoriano (`ecu-3`, a Segunda Categoría nos anos em que ela foi o 3º nível), fase 4
   do plano, letra a (escopo A, ok do Guilherme em 22/12): 49 edições (1971-1972, 1974-1982 e 1989-2024 pela lista da
   RSSSF `ecua2champ.html`, com o vice; 2025 e 2026 pela ficha da Wikipédia em espanhol). 3.602 jogos da etapa nacional:
   RSSSF 2002-2010 (Zonales, playoffs de zona e grupo final) e Wikipédia 2011-2026 (zonas, hexagonais, quadrangulares e,
   em 2020-2025, os mata-matas de ida e volta). 220 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível equatoriano (ecu-3): 49 edições, 3.602 jogos`).
3. **Teste de carga:** OK nos dois testes (220 clubes novos; aviso: 138 sem cidade, quase todos com a província pela
   bandeira da Wikipédia).
4. **Pedidos ao banco/painel (agente 1):** carregar `ecu-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. 24
   edições sem jogos (1971-2001), com campeão e vice em `edicoes.csv`. Fases novas no pacote: "Trinta e dois avos de
   final" e "Dezesseis avos de final" (2020-2025).
5. **Decisões:** escopo A; só a etapa nacional (os campeonatos provinciais ficam de fora: centenas de clubes amadores por
   ano). Os playoffs de zona (2003-2006) e as segundas fases de mata-mata (2002, 2007, 2008) entram como "Quartas de
   final". Identidade pelo artigo linkado na Wikipédia: Cuniburo = Vinotinto (como na ecu-1); Independiente José Terán =
   Independiente del Valle; Puerto Quito = Atlético Santo Domingo; Atlético Zamora (2022) = La Castellana; Cimarrón Furia
   Verde (2023) = 22 de Julio; Independiente de Pindal (2019) = Libertad de Loja; Emanuel (2021) = Brasilia. As regras da
   Copa Ecuador valem em todos os anos (lá, só de 2018 em diante).
6. **O que não deu (limite de fonte):** sem jogos de 1971 a 2001; 2002-2004 só parte dos Zonales; 2011 só a final (a
   página da Wikipédia tem os resultados vazios); 2010 sem Gremio x Venecia (linha cortada na RSSSF); 2004 playoffs de
   zona sem placar. Sem autores de gol. Conferência: 13 edições fecham, 4 com divergência de 1 gol (2006, 2012, 2014,
   2015, explicadas), 32 sem tabela. 2014: Anaconda 3-1 Fuerza Amarilla ficou com o placar de campo (a tabela tira os
   pontos dos dois).
7. **Onde a revisão deve olhar primeiro:** UT Loja (junta "Universidad Técnica de Loja" e "UTP de Loja"); o Águilas de
   2007 (Sangolquí) junto do de Santo Domingo; Talleres de 2011-2017 = o de Santo Domingo; Señor Montúfar (2026), que a
   Wikipédia linka ao Inter de Quito; os nomes com "(Equador)" escolhidos sem cidade.
8. **Próxima competição:** `par-3` (3º nível do Paraguai), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — par-3 — 22/12/2026

1. **O que foi feito:** 3º nível paraguaio (`par-3`, a Primera B da região de Assunção), fase 4 do plano, letra a (escopo
   A, ok do Guilherme em 22/12): 83 edições, de 1939 a 2026 (Tercera División 1939-1951, Segunda de Ascenso 1952-1996,
   Primera de Ascenso 1997-2007, Primera División B 2008-2026), pela lista da RSSSF `para3champ.html` (até 2025; 2026
   pela Wikipédia). Vice pela "Lista de campeones" do artigo "Primera División B Metropolitana (Paraguay)" da Wikipédia em
   espanhol. 4.024 jogos: RSSSF 1964 (o fim) e 2000-2010; Wikipédia 2012-2026. 10 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível paraguaio (par-3): 83 edições, 4.024 jogos`).
3. **Teste de carga:** OK nos dois testes (10 clubes novos; aviso: 8 sem cidade, 6 deles já assim nos outros pacotes).
4. **Pedidos ao banco/painel (agente 1):** carregar `par-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. 59
   edições sem jogos (1939-1999 menos 1964, 2001, 2011, 2014), com campeão e vice em `edicoes.csv` (antes de 1951 sem
   vice).
5. **Decisões:** escopo A; o torneio do interior (Copa de Campeones da UFI, 1998-2007; Primera B Nacional, 2011-2026),
   outro 3º nível paralelo, fica de fora e pode virar uma competição à parte. Os três General Caballero de Assunção são
   clubes diferentes: Zeballos Cué ("General Caballero", o da par-1), Campo Grande ("General Caballero de Campo Grande",
   novo) e San Felipe ("General Caballero de San Felipe", novo). O 3 de Febrero da Primera B é o de Assunção (Ricardo
   Brugada). O 8 de Diciembre campeão de 1989 é o de Caacupé (novo), não o de Caaguazú. Os repechajes contra o
   interior (2012-2025) entram como "Desempate do acesso"; em 2012 o adversário é a seleção da Liga Concepcionera
   ("Liga Concepcionera (seleção)"). Protestos ganhos no tribunal ficam com o placar de campo quando a tabela da página
   também fica. Três jogos com o mandante trocado na fonte foram corrigidos (2008, 2025, com o motivo no relatório).
6. **O que não deu (limite de fonte):** sem jogos de 1939 a 1999 (só o fim de 1964), em 2001 (a RSSSF só dá os pontos),
   2011 e 2014 (a tabela da Wikipédia só tem os pontos). Parciais: 2000 (18 jogos), 2002 (semifinais; a final sem
   placar), 2003 (semifinais e final), 2004 (sem as rodadas 4 a 9; a classificação é a ordem da "Final Standing" da
   RSSSF), 2012 (5 rodadas) e 2013 (só o repechaje). Sem autores de gol. Conferência: 7 edições fecham, 10 com
   divergência da fonte (explicadas; 2017 e 2019 com mais de 10 clubes fora na tabela da Wikipédia), 66 sem tabela.
7. **Onde a revisão deve olhar primeiro:** a `par-copa` junta o General Caballero de Campo Grande ao de Zeballos Cué
   ("General Caballero (CG)" e "(Campo Grande)", 2018-2023): na par-3 eles estão separados (não mexi na par-copa); 2000:
   o "Silvio Pettirossi (Encarnación)" da RSSSF ficou como o de Assunção; 2017 e 2019 (tabela da Wikipédia x jogos); o
   "Independiente" de 2000-2008 como o de Campo Grande.
8. **Próxima competição:** `ven-3` (3º nível da Venezuela), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — ven-3 — 22/12/2026

1. **O que foi feito:** 3º nível venezuelano (`ven-3`), fase 4 do plano, letra a (escopo A, ok do Guilherme em 22/12): o
   3º nível de cada época, 24 edições de 1999/00 a 2026: Torneo Aspirantes (1999/00-2005/06), Segunda División B
   (2006/07-2011/12) e Tercera División (2012/13 em diante), pela lista da RSSSF `venez3champ.html` (até 2024; 2026 pela
   lista da Wikipédia). 2.865 jogos: RSSSF 2004/05-2010/11 e as fases finais da Tercera 2016-2024; Wikipédia em espanhol
   2009/10-2018. 146 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível venezuelano (ven-3): 24 edições, 2.865 jogos`).
3. **Teste de carga:** OK nos dois testes (146 clubes novos; aviso: 43 sem cidade).
4. **Pedidos ao banco/painel (agente 1):** carregar `ven-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou. Edições
   sem campeão (`campeao` vazio): 2004/05 e 2012/13 a 2015. Edições sem classificação final: essas e 2016-2018. 6 edições
   sem jogos (1999/00-2003/04 e 2026), com campeão e vice em `edicoes.csv`.
5. **Decisões:** escopo A. O "Torneo de Nivelación" da Tercera do 1º semestre de 2012 ainda era o 4º nível (correu junto
   com a última Segunda B) e fica de fora; a Tercera é o 3º nível de 2012/13 em diante (a RSSSF segue chamando-a de 4º).
   2025 fora (a lista da Wikipédia repete o campeão e o vice de 2024, sem página da temporada); 2026 só com campeão e vice.
   Tercera de 2019, 2023 e 2024: só a fase nacional (a 1ª fase de ligas estaduais fica de fora). O "Torneo Permanencia
   2012" entra como fase da Segunda B 2011/12. Times principais escritos sem o "B" num ano em que jogavam a 1ª ou a 2ª
   divisão (conferido nos pacotes da ven-1 e da ven-2) entram como "(reservas)": 2005/06, 2013/14, 2016, 2017, 2018.
   2016-2018 sem classificação: as páginas da Wikipédia têm só parte dos jogos dos grupos.
6. **O que não deu (limite de fonte):** sem jogos de 1999/00 a 2003/04; a Tercera de 2012/13 a 2018 com só parte dos
   jogos (vários grupos só com a tabela; 2015 só as tabelas); 2019, 2023 e 2024 só o mata-mata final. Sem autores de gol.
   Conferência: 7 edições fecham, 8 divergem (2004/05 e 2011/12 por 1 gol; as Terceras por jogos faltando na página),
   9 sem tabela.
7. **Onde a revisão deve olhar primeiro:** o Deportivo Valera de 2005-2007 junto da Unión Deportiva Valera de 1980
   (ven-2); o UD Lara da Tercera junto da Unión Deportiva Lara; os dois Hermandad Gallega (Valencia, Caracas) separados;
   Orinoco FC e Orinoco SC separados; o "San Cristóbal FC" de 2004/05 como o FA San Cristóbal; 2019: campeão Fundación
   Lara Deportiva (RSSSF e página da temporada) e não a Academia Rey (lista da Wikipédia).
8. **Próxima competição:** `chi-3` (3º nível do Chile), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — chi-3 — 22/12/2026

1. **O que foi feito:** 3º nível chileno (`chi-3`), fase 4 do plano, letra a (escopo A, ok do Guilherme em 22/12): o 3º
   nível de cada época, 48 edições de 1981 a 2026: a Tercera División (1981-2011, Tercera A de 2009 em diante), pela
   lista da RSSSF `chile3champ.html` (1985 com Apertura e Clausura), e a Segunda División Profesional (2012-2026, Liga de
   Segunda em 2026), pelo historial do artigo "Liga de Segunda" da Wikipédia em espanhol (Transición de 2013 e 2017 à
   parte). Vice pelo historial dos artigos da Wikipédia. 7.515 jogos: RSSSF 1981, 1982 e 1994-2011; Wikipédia 2012-2026.
   98 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível chileno (chi-3): 48 edições, 7.515 jogos`).
3. **Teste de carga:** OK nos dois testes (98 clubes novos; aviso: 11 sem cidade).
4. **Pedidos ao banco/painel (agente 1):** carregar `chi-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou.
5. **Decisões:** escopo A; 1985 em duas edições (Apertura e Clausura, cada uma com campeão); os torneios de Transición de
   2013 e 2017 à parte, como na chi-2. A "Tercera" de 2012 da lista da RSSSF (Trasandino) já era o 4º nível e fica de
   fora. Os playoffs pela vaga na Tercera A (2009, 2010) e contra a Tercera B são desempates (fora da campanha). Times da
   1ª divisão sem o "B" na Tercera (Colo Colo Junior, Stgo. Wanderers, U. Católica, O'Higgins, 1999-2001) entram como
   "(reservas)". Nomes únicos: "Hosanna de La Pintana" e "Unión San Vicente de Tagua Tagua" (os nomes curtos já são de
   Samoa e da Argentina).
6. **O que não deu (limite de fonte):** de 1983 a 1996 quase só as tabelas; 1997 e 1998 só parte dos jogos; 2012 e 2026
   só as tabelas e a promoção (a matriz de 2012 tem comentários no meio das células e não é lida). Sem autores de gol.
   Conferência: 26 edições fecham, 12 divergem (quase todas por 1 ou 2 gols na fonte; 1999 e 2001 por tabelas parciais
   da RSSSF), 10 sem tabela.
7. **Onde a revisão deve olhar primeiro:** o Atlético Caupolicán como o Deportes Rengo (nota da RSSSF); "Unión Comercio"
   (1981-1982) como o Deportes Santa Cruz e "Deportes Los Náuticos" (1991) como o Naval (links da Wikipédia); o Green
   Cross da Tercera (1990-2010) como o UDE Temuco (RSSSF: "aka Green Cross"), e não o Deportes Temuco; a chi-2 tem o
   General Velásquez em Puchuncaví, mas as tabelas da RSSSF de 1981 dão San Vicente de Tagua Tagua (não mexi na chi-2).
8. **Próxima competição:** `per-3` (3º nível do Peru), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — per-3 — 22/12/2026

1. **O que foi feito:** 3º nível peruano (`per-3`), fase 4 do plano, letra a (escopo A e opção B, ok do Guilherme em
   22/12): o 3º nível de cada época, 20 edições de 2006 a 2026: a Copa Perú (2006-2024; 2020 sem torneio), uma edição por
   título da lista da RSSSF `perucuphist.html`, e a Liga 3 (2025 e 2026). Da Copa Perú, só o mata-mata da Etapa
   Nacional (da repescagem ou dos dezesseis avos até a final ou a fase final; em 2021, da segunda fase à final). A Liga 3
   inteira. 1.459 jogos: RSSSF (páginas da Copa Perú de 2006 a 2009 e seção da Copa Perú e da Liga 3 das páginas da per-1)
   e Wikipédia em espanhol (2023, 2024 e a segunda fase e os play-offs da Liga 3 2026). 193 clubes novos.
2. **Commit:** o deste recado (`Coleta 3º nível peruano (per-3): 20 edições, 1.459 jogos`).
3. **Teste de carga:** OK nos dois testes (193 clubes novos; aviso: 40 sem cidade).
4. **Pedidos ao banco/painel (agente 1):** carregar `per-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou.
5. **Decisões:** escopo A (o 3º nível desde 2006, quando a Segunda virou nacional); opção B: da Copa Perú ficam de fora
   as etapas distrital, provincial, departamental e regional e a primeira fase nacional de 50 clubes (centenas de clubes
   amadores por ano); a Copa Perú inteira, com 1967-2005 e a de 2025 em diante (4º nível), pode virar uma competição à
   parte. Fora também: a liguilla da promoção de 2018 e 2019 (contra clubes da Liga 2) e a "Tradición Copera 2026"
   (torneio da LINFA, no fim da página de 2026). O desempate pela vaga na Liga 2 de 2025 (Estudiantil CNI x ANBA Perú) é
   "Desempate do acesso" (fora da campanha). Ida e volta numa linha só na RSSSF: o mando da volta é presumido. Nomes
   únicos: "Deportivo Maldonado de Puerto Maldonado" (o curto já é do Uruguai); "Miguel Grau (Abancay)", "Diablos Rojos
   de Huancavelica" e os "Deportivo Municipal <cidade>" separados dos clubes de Piura, Juliaca e Lima.
6. **O que não deu (limite de fonte):** a RSSSF ainda não tem os play-offs da Liga 3 2026 ("?  -  ?") e tem 44 dos jogos
   da segunda fase (a Wikipédia, 47): vieram da Wikipédia. Na Liga 3 2025 o Rauker FC desistiu e a página não lista os
   jogos dados 3-0 aos adversários (as diferenças da tabela do grupo C vêm daí). Autores de gol só em 3 gols (2008).
   Conferência: 6 edições fecham (as fases finais em grupo de 2016 a 2022), 2 divergem em parte (Liga 3 2025 e 2026), 12
   sem tabela (mata-mata).
7. **Onde a revisão deve olhar primeiro:** UD Ascensión como um clube só (Huancavelica; a RSSSF põe "(Abancay)" em 2018
   e 2019); "Centro Social" (2024) como o Centro Social Pariacoto; os Maristas de Huacho (CSD, "Maristas Huacho",
   Deportivo) juntos; as mudanças de nome de 2026 (Construcción Civil -> Ucayali FC, Juventud Alfa -> Valle Sagrado FC,
   Alto Rendimiento JVM -> Corazón de León, FCR San Antonio -> Sporting Company) como um clube só, com o nome de 2026;
   "U.N.A.P." de 2009 (Iquitos) separado do Universitario UNAP (Puno); "Credicoop" de 2012 como o Deportivo Credicoop
   (Tacna); os dois "Deportivo Municipal" de 2024 na Wikipédia (Vice e Pangoa, pelo link de cada jogo); Deportivo Volante e
   Cultural Volante (Bambamarca) separados.
8. **Próxima competição:** `bol-3` (3º nível da Bolívia), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — bol-3 — 22/12/2026

1. **O que foi feito:** 3º nível boliviano (`bol-3`), fase 4 do plano, letra a (escopo A, ok do Guilherme em 22/12): a
   Copa Bolivia, 5 edições de 2012 a 2016, o 3º nível nacional da época da Nacional B (os vices das ligas departamentais,
   em dois grupos e mata-mata; os primeiros subiam à Nacional B). Uma edição por título da lista da RSSSF
   `bolcuphist.html`. 136 jogos: RSSSF 2013 e o 3º lugar e a final de 2014 (páginas da bol-1); Wikipédia em espanhol 2012
   e os grupos de 2014 e 2015; 2016 só com as tabelas. 6 clubes novos. Com ela o 3º nível está pronto nos nove países.
2. **Commit:** o deste recado (`Coleta 3º nível boliviano (bol-3): 5 edições, 136 jogos`).
3. **Teste de carga:** OK nos dois testes (6 clubes novos; aviso: 1 sem cidade, o Interfi, como já estava na bol-2).
4. **Pedidos ao banco/painel (agente 1):** carregar `bol-3` (`tipo` liga, `nivel` 3). Nenhum outro pacote mudou.
5. **Decisões:** escopo A. Fora, e podem virar competições à parte: o Torneo Nacional Interprovincial (2011-2019, rota
   paralela dos clubes de província) e as ligas departamentais (Primera A). A "Copa Bolivia" de 1976-2002 da mesma página
   da RSSSF é a copa da liga da 1ª divisão (depois Copa Aerosur) e também fica de fora. O jogo do 3º lugar é a fase
   "Disputa do 3º lugar". 2015: o placar Guaraní de Sucre x Ramiro Castillo da Wikipédia (1-3) está invertido: as duas
   tabelas publicadas só fecham com 3-1 (corrigido, com o motivo).
6. **O que não deu (limite de fonte):** 2016 sem os jogos (nem a RSSSF nem a Wikipédia os têm: só as tabelas dos
   grupos); em 2015 e 2016 o 3º lugar e a final foram cancelados (campeão pelo saldo ou pela campanha, nota da RSSSF).
   Autores de gol só em 2 gols (2013). Conferência: 2 edições fecham (2013 e 2016), 3 divergem por 1 ou 2 gols (2012,
   2014, 2015; nas de 2014 e 2015 a tabela da Wikipédia tem erros que a da RSSSF não tem).
7. **Onde a revisão deve olhar primeiro:** o San Joaquín de 2013 (Guayaramerín) separado do San Joaquín Gota de Oro da
   bol-2 (a Wikipédia tem um artigo para cada); "Universitario" pelo grupo (Pando em 2012; Cochabamba e Beni em 2013);
   "Mariscal Sucre" (2016) como o de Cobija e "Stormers" como o de Sucre.
8. **Próxima competição:** a definir com o Guilherme: o 4º nível e abaixo (fase 4, letra a) ou a letra b (supercopas e
   copas da liga), pelo ranking FIFA; escopo antes.

## Recado de fim de coleta — arg-copa-liga — 23/12/2026

1. **O que foi feito:** copa da liga argentina (`arg-copa-liga`), fase 4 do plano, letra b (escopo A, ok do Guilherme
   em 23/12): as copas da liga da 1ª divisão, 7 edições: a Copa de la Superliga 2019 (Tigre) e 2020 (abandonada na 1ª
   rodada pela pandemia, sem campeão) e a Copa de la Liga Profesional 2020 "Diego Armando Maradona" (Boca Juniors), 2021
   (Colón), 2022 (Boca Juniors), 2023 (Rosario Central) e 2024 (Estudiantes). 980 jogos, todos da RSSSF (a seção da copa
   nas páginas do ano da arg-1). Nenhum clube novo (são os da arg-1).
2. **Commit:** o deste recado (`Coleta copa da liga argentina (arg-copa-liga): 7 edições, 980 jogos`).
3. **Teste de carga:** OK nos dois testes (0 clubes novos).
4. **Pedidos ao banco/painel (agente 1):** carregar `arg-copa-liga` (`tipo` copa, `nivel` vazio, como a `arg-copa`).
   Nenhum outro pacote mudou.
5. **Decisões:** escopo A da letra b (só as competições modernas agora: depois desta, a `arg-supercopa`; as copas
   antigas da AFA ficam para depois, como competições à parte). A edição de 2020 da Superliga entra sem campeão (os jogos
   foram oficiais). Em 2020 entram as três partes da Copa Maradona (classificação em seis zonas, fase do campeão e fase de
   complementação, cada uma com a sua final); a decisão da vaga na Sul-Americana (Banfield x Vélez Sarsfield, março de
   2021) fica de fora. De 2021 a 2024 o grupo de cada jogo sai das tabelas da página; o interzonal de cada rodada fica sem
   grupo. Importador: o comum das copas (`copa_rsssf.py`), só com a configuração em `coleta/arg-copa-liga/importar.py`.
6. **O que não deu (limite de fonte):** sem autores de gol (a seção da copa na RSSSF não os traz) e sem cartões.
   Conferência: todas as tabelas publicadas (2020 Superliga, 2020, 2021, 2022, 2023 e 2024) fecham com os jogos; 2019 não
   tem tabela (mata-mata). O importador das copas não confere as tabelas: a conferência foi feita à parte, e as de 2023
   (com colunas de desempate) não entram no `tabelas_publicadas.csv`.
7. **Onde a revisão deve olhar primeiro:** a ordem das fases de 2020 (a fase de complementação e a final dela ficam abaixo
   do mata-mata do título na classificação); os jogos interzonais de 2021-2024 sem grupo.
8. **Próxima competição:** `arg-supercopa` (Supercopa Argentina, Trofeo de Campeones, Supercopa Internacional e Copa
   Campeonato 2013/14); escopo antes.

## Recado de fim de coleta — supercopas argentinas — 23/12/2026

1. **O que foi feito:** as supercopas argentinas, fase 4 do plano, letra b (opção B, recomendação aceita pelo Guilherme
   em 23/12: uma competição por troféu, como a AFA e a Liga Profissional contam os títulos), quatro competições:
   - `arg-supercopa`: Supercopa Argentina, 12 edições (2012-2019 e 2022-2025; 2020 e 2021 sem disputa);
   - `arg-trofeo-campeones`: Trofeo de Campeones, 8 edições (2019-2026; 2020 só com a semifinal, sem campeão);
   - `arg-supercopa-internacional`: Supercopa Internacional, 4 edições (2022-2025);
   - `arg-copa-campeonato`: Copa Campeonato de Primera División 2013/14 (River Plate), 1 edição.
   26 jogos: a seção de cada troféu nas páginas do ano da arg-1 (RSSSF); o Trofeo de Campeones 2026 (River Plate 4-0
   Belgrano, 19/12/2026) pela página da edição na Wikipédia em espanhol (a RSSSF de 2026 ainda não o tem). Nenhum clube
   novo.
2. **Commit:** o deste recado (`Coleta supercopas argentinas: 4 competições, 25 edições, 26 jogos`).
3. **Teste de carga:** OK nos dois testes, nas quatro competições (0 clubes novos).
4. **Pedidos ao banco/painel (agente 1):** carregar `arg-supercopa`, `arg-trofeo-campeones`, `arg-supercopa-internacional`
   e `arg-copa-campeonato` (`tipo` copa, `nivel` vazio). Nenhum outro pacote mudou.
5. **Decisões:** uma competição por troféu (opção B). A edição tem o ano do troféu; o jogo, a data em que foi jogado (muitas
   edições foram jogadas no ano seguinte ou depois: a Supercopa Argentina 2019 em 2021, a Supercopa Internacional 2023 em
   2025). O Trofeo de Campeones 2020 entra sem campeão (semifinal jogada em 2023; a final Boca Juniors x River Plate nunca
   foi jogada; "desierto" na Wikipédia). A Copa Campeonato 2013/14, que a arg-1 deixou de fora, é competição à parte.
   Código: a configuração comum em `coleta/arg-supercopa/supercopas.py` e um `importar.py` curto na pasta de cada troféu,
   sobre o importador comum das copas (`copa_rsssf.py`).
6. **O que não deu (limite de fonte):** autores de gol só em parte dos jogos (a RSSSF os traz em 5 edições: Supercopa
   Argentina 2013, 2014, 2016 e 2017 e a Copa Campeonato; o Trofeo 2026, pela Wikipédia); sem cartões. Campeões conferidos com a Wikipédia em espanhol: batem todos.
7. **Onde a revisão deve olhar primeiro:** o ano das edições jogadas depois (a temporada é a do troféu, a data é a do
   jogo); o Trofeo de Campeones 2020 sem campeão.
8. **Próxima competição:** a letra b dos outros países, pelo ranking FIFA (Colômbia: Superliga Colombiana; escopo antes).
   As copas antigas da AFA ficam para depois, como competições à parte.

## Recado de fim de coleta — letra b dos outros oito países (multiagente) — 23/12/2026

1. **O que foi feito:** a letra b da fase 4 (supercopas e copas da liga modernas) de Colômbia, Uruguai, Equador, Paraguai,
   Venezuela, Chile, Peru e Bolívia, em multiagente (pedido do Guilherme: pesquisa de escopo e construção em paralelo, um
   agente por país; escopos aprovados de uma vez, tudo como recomendado). 13 competições, 65 edições, 912 jogos:
   - `col-supercopa` (Superliga, 2012-2026, 15 edições, 30 jogos);
   - `uru-supercopa` (2018-2026, 9 edições, 9 jogos);
   - `ecu-supercopa` (2020, 2021, 2023, 2025, 2026; 9 jogos);
   - `par-supercopa` (2021-2025, 5 edições, 4 jogos; 2023 sem jogo);
   - `ven-supercopa` (2025, 1 jogo; 2026 título automático, sem jogo);
   - `chi-supercopa` (2013-2026, 14 edições, 16 jogos) e `chi-copa-liga` (2026, 53 jogos);
   - `per-copa-liga` (2026, 59), `per-copa-bicentenario` (2019 e 2021, 88), `per-torneo-inca` (2011, 2014, 2015; 247) e
     `per-supercopa` (Copa Federación 2012 e Supercopa Peruana 2020, 2);
   - `bol-copa-liga` (Copa de la División Profesional 2023, 2025, 2026; 306) e `bol-torneo-play-off` (2008, 2009 e o
     Torneo de Invierno 2010; 88).
   1 clube novo de fato: Pedro Anselmo Bazalar (Copa Perú 2011, no per-torneo-inca; o teste de carga conta 3, porque
   Sporting Pizarro e José María Arguedas vêm da per-3, que ainda não está no banco).
2. **Commit:** o deste recado (`Coleta letra b da América do Sul: 13 competições, 65 edições, 912 jogos`).
3. **Teste de carga:** OK nos dois testes, nas 13 competições (rodados pelos agentes e de novo por mim; sem avisos nem
   travas; 0 clubes novos, menos os 3 da per-torneo-inca explicados no item 1).
4. **Pedidos ao banco/painel (agente 1):** carregar as 13 (`tipo` copa, `nivel` vazio). Nenhum outro pacote mudou.
   Configurações comuns que sobem juntas: `coleta/per-copa-liga/copas_per.py` (as quatro do Peru),
   `coleta/bol-copa-liga/copas_bol.py` (as duas da Bolívia) e `coleta/chi-supercopa/wiki_partido.py` (usado pela chi-copa-liga).
5. **Decisões:** uma competição por troféu; a edição no ano do troféu e o jogo na data em que foi jogado; só as modernas
   (ficam para depois, com as copas antigas: Supercopa Ecuatoriana 1969, Copa de Campeones 1965 da Venezuela, Torneo
   Intermedio 1993 do Peru, as copas antigas do Paraguai e do Uruguai; a Copa de la Liga AUF 2026 é amistoso e fica de
   fora; a ecu-copa-liga só tem 1ª edição em 2027). Peru: a Copa Federación 2012 e a Supercopa Peruana 2020 numa
   competição só, como a Wikipédia conta; a Copa Federación na data 9/9/2012 da Wikipédia (a RSSSF dá 9/8). Bolívia: o
   slug `bol-copa-liga` mantém a decisão de 24/11 (Bolívia sem copa). Chile: 2014 e 2016 sem prorrogação, como a
   Wikipédia (a RSSSF põe "aet"). Edições sem jogo com o campeão pela fonte (par 2023, ven 2026).
6. **O que não deu (limite de fonte):** fonte única (Wikipédia) no Equador 2026, no Paraguai, na Venezuela, no Chile
   2025-2026 e na Copa de la Liga 2026, na Bolívia 2026 (54 jogos de grupo) e na Supercopa Peruana 2020; autores de gol
   faltando na Superliga colombiana (a RSSSF não traz), na Copa de la Liga peruana 2026 e na fase de grupos boliviana de
   2026. O `copa_rsssf.py` grava a fonte "RSSSF" nos gols, artilheiros e `nomes_fonte` dos jogos que vêm da Wikipédia pelo
   `extras` e só põe hora, estádio e público pela ESPN: a par, a ven e a ecu contornam regravando o pacote na própria
   pasta; as outras (e a arg-trofeo-campeones 2026) ficam com o rótulo errado. Fica como pendência do código comum.
7. **Onde a revisão deve olhar primeiro:** os contornos que regravam o pacote depois do importador comum (par, ven, ecu);
   o mando de 2020 e 2023 no Equador (a Wikipédia es diverge da ESPN e da en); as duas trocas de placar da RSSSF de 2021 na
   per-copa-bicentenario (por worldfootball.net e Líbero); a identidade de clubes do Peru que a per-1, a per-2 e a per-3
   tratam de jeitos diferentes (Cultural Santa Rosa x Los Chankas; Alianza Unicachi x Alianza Porvenir Unicachi; ADA Jaén x
   ADA de Jaén; Coopsol de Chancay x Trujillo); a fase "Quartas de final" do Play Off boliviano de 2008-2009 e a
   classificação calculada que ignora o critério de pontos dos confrontos; os 4 gols de Alan Medina Silva na chi-copa-liga
   (3 na tabela de goleadores da Wikipédia).
8. **Próxima competição:** a definir com o Guilherme: o 4º nível e abaixo (letra a), a letra c (regionais) ou as copas
   antigas (Argentina e os outros países), sempre com escopo antes.

## Recado — pendência do importador comum das copas (copa_rsssf.py) — 23/12/2026

1. **O que foi feito:** a pendência do código comum (pedido do Guilherme, 23/12: "vamos fazer as pendências"). O
   `coleta/comum-sulamerica/copa_rsssf.py` passa a usar a fonte de cada jogo (RSSSF ou Wikipédia) nos gols, nos
   artilheiros, nos `nomes_fonte` do `clubes.csv` e na conferência (antes, "RSSSF" fixo); grava hora, estádio, cidade e
   público dos jogos do `extras` pelos atributos opcionais do `Jogo` (sem eles, o `local` "Estádio, Cidade"); e a edição
   sem jogo ganhou `fonte_titulo` (fonte da edição, da classificação e da conferência; formato "só o campeão (título sem
   jogo)"). Os contornos que regravavam o pacote na par-, ven- e ecu-supercopa saíram.
2. **Commit:** o deste recado (`Copas: fonte de cada jogo no importador comum e sem contornos nas supercopas`).
3. **Teste de carga:** OK nos dois testes, nos 14 pacotes que mudaram.
4. **Pedidos ao banco/painel (agente 1):** recarregar `chi-copa`, `col-copa`, `ecu-copa` e `ven-copa`, que já estão no
   banco: mudam os `nomes_fonte` dos clubes lidos na Wikipédia ("wikipedia:" em vez de "rsssf:") e, na `col-copa`, o
   estádio de 16 jogos de 2011 (Wikipédia). As outras dez que mudaram (arg-trofeo-campeones e as da letra b) ainda
   esperam a primeira carga. As copas só da RSSSF (arg-copa, par-copa, uru-copa, arg-copa-liga, as supercopas argentinas
   da RSSSF, col-supercopa, bol-torneo-play-off, per-torneo-inca, per-copa-bicentenario) saem idênticas.
5. **Decisões:** os campos novos do `Jogo` (`hora`, `estadio`, `cidade`, `publico`) só valem nos jogos do `extras`
   (texto "wiki-..."); o `local` dos jogos da RSSSF ("at Boca Juniors") continua fora do estádio. A coluna "arbitro"
   que a ven-supercopa acrescentava ao `partidas.csv` (fora do formato) saiu; o árbitro foi para a observação do jogo.
6. **O que não deu:** nada.
7. **Onde a revisão deve olhar primeiro:** o estádio e a cidade dos jogos da Wikipédia (o `local` quebrado na última
   vírgula); os `nomes_fonte` das copas nacionais (chi, col, ecu, ven).
8. **Próximo:** a identidade de clubes sinalizada nos recados (item 4 da lista de pendências de 23/12), depois os achados
   da revisão (ARG3-001 a 020, os trabalhos grandes e a 3ª fonte).

## Recado — pendências: identidade de clubes e os achados da arg-3 — 23/12/2026

1. **O que foi feito** (pedido do Guilherme, 23/12, decisões aprovadas no mesmo dia):
   - **Chile:** o General Velásquez é de San Vicente de Tagua Tagua (O'Higgins), não de Puchuncaví (chi-copa, chi-2,
     chi-3); o General Velásquez de Puchuncaví (amador, Copa Chile 2010) fica à parte: 4 jogos de 2010 da chi-copa.
   - **Paraguai:** na par-copa, 5 jogos (2018-2022) voltam ao General Caballero de Campo Grande e o de 2023 ao General
     Caballero JLM; o de Campo Grande passa a Luque (Central) na par-copa e na par-3; datas de 14/07/2022 consertadas.
   - **Peru:** Cultural Santa Rosa = Los Chankas (a per-2 de 2021 tinha o clube duas vezes); Alianza Unicachi (Puno) e ADA
     Jaén, cada um um clube só; Coopsol em três clubes: Coopsol Trujillo (1ª divisão 2001-2002, com o Deportivo UPAO),
     Sport Coopsol (Lima, 2ª divisão 2000-2003, campeão de 2003) e Deportivo Coopsol (Lima, com o Deportivo Aviación,
     campeão de 2000). Telefunken 20 separado (venda de vaga).
   - **arg-3:** os 25 achados da revisão (ARG3-001 a ARG3-025): 2004/05 com a classificação total (21 clubes), os 29
     rebaixados que faltavam, vices e ordem quando o título sai do Reducido, o campeão de 1924 (Leandro N. Alem (1924)),
     o de 1920 (Dock Sud), Villa Acassuso = Sportivo Acassuso, 2014 sem campeão (D-153), 2019/20 sem campeão e o Torneo
     Transición 2020 à parte (D-154), datas, W.O. e jogos abandonados, jogos que faltavam, grupos, gols-lixo, estádio na
     coluna própria (2014-2025), vices de 71 edições antigas pela Wikipédia, 3 artilheiros, ordem das fases.
   - **Colômbia e Argentina:** Depor FC = Atlético FC (D-65 d), vices da col-2 (D-57 a, D-48) e Morón x Ferro (D-26) já
     estavam decididos e aplicados desde 04/12: só os textos foram atualizados.
2. **Commit:** o deste recado (`Pendências da América do Sul: identidade de clubes e os achados da arg-3`).
3. **Teste de carga:** OK nos dois testes nos 10 pacotes que mudaram (chi-copa, chi-2, chi-3, par-copa, par-3, per-1,
   per-2, per-3, per-copa-bicentenario, arg-3), rodados pelos agentes e de novo por mim.
4. **Pedidos ao banco/painel (agente 1):** recarregar `arg-3`, `chi-copa`, `par-copa`, `per-1` e `per-2` (já estão no
   banco; mudam clubes, jogos e classificações) e regerar o painel delas. A `chi-2`, a `chi-3`, a `par-3`, a `per-3`
   e a `per-copa-bicentenario` ainda esperam a primeira carga. Na per-2, o banco perde o Cultural Santa Rosa e o Deportivo
   Aviación (juntados); "Coopsol" e "Deportivo UPAO" saem quando a per-1 nova entrar.
5. **Decisões (23/12):** as de identidade acima; D-153 (arg-3 2014 sem campeão) e D-154 (2019/20 e Transición 2020); nos
   achados que pediam decisão sem fonte, o conservador: vices antigos só pela Wikipédia (fonte única, com a fonte na
   observação; 6 nomes fora do cadastro ficam só na observação), placares trocados só onde um único jogo fecha as duas
   tabelas.
6. **O que não deu:** ficam abertos os achados que pedem 3ª fonte (QU-005, CO-015, PE-017, CH-013, BOL1-013, VEN1-007,
   ARG2-012, ECU2-005, EC-017, CH-007, CO-004) e os trabalhos grandes (CO-016, CO-020, CO-022, CH-028, ARG2-013): são a
   próxima parte. Na arg-3: a tabela do Apertura de 2019/20 não é lida; a de 2007/08 sem artilheiro (RSSSF 29 x
   Wikipédia 28); o "Nacional" da Amateurs de 1923-1926, que o clubes_arg2.py dá como outro clube, não está em nenhum
   pacote.
7. **Onde a revisão deve olhar primeiro:** a arg-3 inteira (o diff é grande: 2004/05, 2019/20 e 2020, os rebaixados e o
   estádio de 2014-2025); os campeões da per-2 que mudaram de nome (2000 Deportivo Coopsol, 2003 Sport Coopsol); o leitor
   comum (rsssf_sul.py), que lê "not continued" como "continued" e não lê título de grupo com data nem tabela com a
   posição sem ponto (contornado na arg-3; pode afetar outras ligas).
8. **Próximo:** os achados que pedem 3ª fonte e os trabalhos grandes (CO-016, CO-020, CO-022, CH-028, ARG2-013).

## Recado — pendências, parte final: achados da 3ª fonte e trabalhos grandes — 23/12/2026

1. **O que foi feito** (pedido do Guilherme, 23/12):
   - **arg-1:** QU-005: datas de 1977 (Boca x Vélez, 19/08) e 1989/90 (Mandiyú x Boca, 25/03) trocadas pela lista de jogos
     do Boca da RSSSF (Walter Duer); 1945 e 1954 ficam com a data da RSSSF (jogos suspensos e completados depois, pelo
     Crónicas y Estadísticas).
   - **arg-2:** ARG2-013: a Primera Nacional 2026 inteira pela Wikipédia em espanhol (D-30; a RSSSF ainda não tem), 670
     jogos, com a ESPN de prova (668 iguais em placar e data); campeão Godoy Cruz, vice Tristán Suárez. ARG2-012 em parte:
     5 placares trocados (1938: 2; 1955: 3), onde só a Wikipédia fecha a tabela; os outros 25 ficam com a RSSSF.
   - **chi-1:** CH-007 (4 placares e 1 mando, pelo La Nación) e CH-013 (7 trocas e mais 5 correções de 1986-1990) feitos;
     CH-028 em parte (17 datas novas).
   - **col-1:** CO-004 (1966 com os 364 jogos) e CO-015 (1977 e 1979: 2 placares pela tabela da fase; os 6 da ESPN ficam,
     explicados) feitos; CO-020 em parte (1562 datas e 1164 rodadas novas); CO-022 em parte (jogos que faltavam em 1953 e
     2005 Finalización, desempate de 1972 como fase própria, conferência só com a tabela da mesma fase, diagnóstico
     explicado linha a linha); CO-016 em parte (bônus de 1990 e 1991 na observação).
   - **per-1:** PE-017: entrou o Juan Aurich 2-0 Alianza Atlético do Apertura de 1999, que faltava.
   - **ven-1:** VEN1-007: Luifer Hernández, artilheiro de 2023, com 17 gols (lista oficial da Liga FUTVE; era 18).
   - **bol-1 (BOL1-013), ecu-2 (ECU2-005) e ecu-1 (EC-017):** sem troca; as tabelas confirmam o pacote, e a data de 2006
     da ecu-1 já estava certa. Só explicação nos relatórios.
2. **Commit:** o deste recado (`Pendências da América do Sul: achados da 3ª fonte e trabalhos grandes`).
3. **Teste de carga:** OK nos dois testes na chi-1, per-1, ven-1, col-1 e arg-2, rodados pelos agentes e de novo por mim.
   A arg-1 dá OK no teste da América do Sul e TRAVADO no comum por 2 datas que já estavam assim antes: 1937 River x Boca
   em 11/02/1939 e 1939 River x Huracán em 09/11/1941 (desempates; o ano a conferir).
4. **Pedidos ao banco/painel (agente 1):** recarregar `arg-1`, `arg-2`, `chi-1`, `col-1`, `per-1` e `ven-1` (todas já estão
   no banco; mudam jogos, placares, datas, classificações e, na ven-1, um artilheiro) e regerar o painel delas. A `arg-1`
   esbarra nas 2 datas do item 3 no teste comum: as linhas são as mesmas da versão que está no banco. A `bol-1`, a `ecu-1` e
   a `ecu-2` não mudaram de pacote.
5. **Decisões:** nenhuma nova. Regra usada nos placares sem 3ª fonte: troca só onde a outra fonte fecha a tabela
   publicada e a RSSSF não; nos outros, fica a RSSSF com a explicação.
6. **O que não deu:**
   - CO-016: o banco guarda pontos inteiros (`ajuste_pontos`, `pontos`), e os bônus em fração de ponto ficam só na
     observação. Para pôr fração, o esquema e o carregador teriam de mudar (agente 1).
   - CO-020: 1950-1952, 1969-1973, 1976, 1980, 1981 e 1984-1988 sem datas na fonte; 1974, 1982 e 1983 parciais; 1949 fica,
     porque as datas da Wikipédia diferem de 1 a 4 dias das do ogol.
   - CO-022: 139 divergências sem 2ª fonte dos jogos.
   - Ainda na col-1: 1995/96, com 18 jogos nas tabelas de grupo e 19 na página; 1956, 1964 e 1975, com clubes duas vezes
     no mesmo dia.
   - CH-028: o resto das datas sem fonte.
   - EC-017: 1988 sem 3ª fonte.
   - ARG2-012: as 104 datas diferentes da amostra não foram tratadas (as 68 de 1965 ficam).
7. **Onde a revisão deve olhar primeiro:**
   - a arg-2 de 2026: 670 jogos novos, de fonte única com a ESPN de prova, e 2 clubes novos no pacote (Ciudad de Bolívar e
     Ferrocarril Midland);
   - a col-1 de 1966 (14 jogos tirados da tabela de confrontos, sem rodada nem data) e o desempate de 1972;
   - os 2 placares de 1977 e 1979 da col-1.
8. **Próximo:** as pendências pedidas pelo Guilherme estão fechadas (menos as deixadas por escopo). A próxima etapa é a
   ver com ele: 4º nível, letra c ou as copas antigas.

## Recado — parecer de 23/12, parte 1: código comum (os 8 defeitos repetidos) — 24/12/2026

1. **O que foi feito** (parecer da revisão de 23/12, pedido do Guilherme). Primeiro o código comum, como o parecer
   pede; as decisões D-195 a D-209 e os altos por competição vêm na parte 2. Por item do parecer:
   - **Item 3, leitor de tabela** (`rsssf_sul.linha_tabela`): feitos PER2-001 (vice de 1995 é o Deportivo Zúñiga; a
     linha do Zúñiga tinha 16 vitórias, digitação: são 15), PER2-004 ("1O."), ARGCL-003 (colunas de desempate; 2023 com 2
     grupos). Em parte: PER2-002 e PER2-003 (as tabelas de 1933 e 1930 são lidas inteiras, mas 17 clubes não têm cadastro;
     a per-2 não usa tabela com buraco, e 1930 e 1933 ficam sem classificação), ECU3-013 (a cidade vai para o campo, o
     nome ainda a leva). Achado de quebra: o saldo negativo ("-4") virava os pontos (per-1 1995, 9 linhas).
   - **Item 6, datas**: feitos ARGCL-001 (os 47 jogos de 2020; final em 17/01/2021), RC5-150 (os 148 jogos da arg-1 de
     1928 e 1930, mais 4 de 1928 que a página escreve em 1929) e RC5-151 (Acassuso x Argentino de Quilmes em 29/11/2020).
     O dia da semana escrito na página decide o ano. De quebra: Copa Argentina 1969, 82 jogos um ano depois (agora dez/1968
     a jul/1969, pelos 68 dias da semana). O `testar_carga.py` da América do Sul trava data depois do fim da edição e antes
     do começo; 5 exceções conferidas na página (arg-1 1922 Amateurs e 1928, arg-2 1928, uru-1 1933, per-1 1934).
   - **Item 7, placar e W.O.**: feitos PERTI-002 e URUSC-001 ("com prorrogação"; o "aet" cru saiu), VEN3-004 (4-7 com a
     prorrogação), VEN3-006, ARGCL-002, PER2-006 (20 W.O. de 2012; vice Deportivo Coopsol), PER2-012 e PER3-003 ("both":
     derrota para os dois, sem placar, contando J+1 e D+1 na campanha), ECU3-010, ECU3-011. Em parte: PER3-002 (ADT 2-0
     Agomarca voltou; a volta Carlos Stein x Miguel Grau ainda com o placar de campo). O "originally a-b" virava o placar
     oficial: agora é o de campo. **O importador para** em toda linha com placar ou de tabela que não leu; 403 linhas estão
     listadas com o motivo (`LINHAS_NAO_LIDAS` nos explicacoes.py; `linhas_nao_lidas` na chi-copa e na ven-copa). Linhas que
     sumiam caladas e agora entram: col-1 1995/96 (+263 jogos, Copa Mustang II e quadrangular final), per-1 1986, 1988,
     1989 e 1991 (+25), arg-1 1894 (+5) e 1981 (+2); "bt"/"lt" viram W.O.
   - **Item 8 (parte)**: D-75 feito (CHISC-001, BOLPO-002, ARGSC-003, ARGTC-005 e nas ligas: saíram 116 artilheiros das
     ligas e 110 das copas, que vinham de uma fonte só; ficaram os com 2ª fonte declarada). Local nas colunas estádio e
     cidade: ARGCL-005, ARGSC-002, ARGSI-001, ARGTC-003 (e chi-copa, col-copa, ven-copa).
   - **Item 4, fases** (`ordem_final.py`): feitos PER2-015 ("Second Place definition"; a linha "niv." virou jogo),
     CHI2-002, CHI2-003, CHI2-004, CHI2-005 (chi-2 1984-1991 pelas zonas, liguillas e finais; as faixas fixas do edicoes.py
     saíram), CHI2-007 (Liguilla de Promoción desde 2019 interna da 2ª), CHI2-012 e BOL2-001 (tabela da fase não soma com
     outra), CHI3-012 e PER2-014 (desempate fora da campanha), ECU3-001 (fase em pontos corridos é liga pela estrutura dos
     jogos, qualquer que seja o nome; os 4 casos da sugestão saíram iguais), PER3-009. Em parte: URU3-003 (2014/15 pela
     Tabla Anual; 2023-2025 não mexidos).
   - **As 67 edições de revisao/ECU3/fase_final_banco_saida.txt**: 26 são da América do Sul. Mudaram 10, por estarem
     erradas: arg-1 1974 Nacional, 1975 Nacional e 1976 Metropolitano (pela tabela da fase, rg74:479, rg75:665,
     rg76:798); bol-1 1976 (e, pelo mesmo conserto, 1978 e 1993); ecu-2 2007 (ecua07:1151); per-1 1985 (peruhist:1869);
     uru-2 1988 (uru88:63); uru-3 2014/15 (uru2015:1721); ven-1 1994/95 (venez95). Certas: arg-2 1948 e 1996/97, bol-1
     1971, chi-1 1946, 1954 e 1955, ecu-1 1970, 2001 e 2006, per-1 1957, 1959, 1969 e 1995, uru-1 1969 e 1971, uru-2 1992,
     uru-3 1998. As outras 41 são de outros agentes.
   - **Item 5, Wikipédia**: as 22 cópias do `wikipedia_jogos.py` viraram um módulo comum
     (`coleta/comum-sulamerica/wikipedia_jogos_sul.py`; sem os consertos, a saída é idêntica à das cópias, página por
     página). Feitos CHI3-001 (placar do texto do link, nunca do endereço; 10 placares de 2013/14), CHI2-014 e o resto do
     CHI3-001 (placar dentro do {{Enlace roto}}: chi-3 2013/14 de 89 para 132 jogos; chi-2 2015/16, 2016/17 e 2018 com +135),
     CHI3-002 (2013 Transición com 132 jogos), CHI3-010, pênaltis em {{small}} e "0 - 0 (4 - 2)", jogo de mesa como "awd",
     BOL2-007 (Fortaleza 0-3 Independiente Petrolero, 2019). ECU3-002 em parte: cada jogo guarda o artigo do link e a
     bandeira; ECU3-003 e ECU3-004 separados (América de Ambato 2017 e 2018; Rocafuerte SC 2012, 2013 e 2018). CHI2-015 em
     parte (as datas erradas de 1987-1990 e de 2019 vêm da RSSSF).
   - **Item 1, rebaixados** (`coleta/comum-sulamerica/rebaixados_sul.py`: ficha da Wikipédia e linhas "Relegated:", "-." e
     regra do texto da RSSSF; quem a fonte dá como rebaixado mas joga a mesma liga na edição seguinte não é marcado e vai
     para o log): feitos CHI2-008 (os 39, mais 2), VEN2-004 (32), PER2-013 (FC San Marcos 2026 e mais 10), PER3-004.
     Confirmados: PAR2-002, ARG3-002. Em parte: VEN3-003 (13 em 2008/09 a 2010/11; 2006/07 e 2007/08 só têm a regra por
     posição) e CHI3-006 (51 de ~60).
   - **Item 2, punições** (`coleta/comum-sulamerica/ajustes_sul.py`: só marca explícita, "[-N]", "(-N)", nota "N points
     deducted" e o `ajustar_puntos` da Wikipédia; cada uma conferida com pontos = V x pv + E + ajuste): feitos CHI3-007
     (2025: Melipilla -54 e San Antonio Unido -52, rebaixados), PER2-007 e PER2-008 (vice de 2011 é o Deportivo Coopsol:
     o Sport Áncash tem "[-16]", peru2011:910; o vice de 2012 sai Coopsol pela conta, sem forçar), PERTI-001, PAR3-001
     (2004 pela "Final Standing", -1 e -6). per-2 1993 e 1994 com 2 pontos por vitória. Em parte: CHI2-010 (San Marcos 2021:
     os 0-3 do tribunal), BOL2-003 (o +2 do Sport Boys e o -3 do Huayna Potosí Palcoco 2023, cuja linha não fecha, de fora).
2. **Commit:** o deste recado (`Parecer da revisão de 23/12, América do Sul, parte 1: código comum`).
3. **Teste de carga:** os 52 pacotes passam nos dois testes (o da América do Sul e o comum), rodados pelos agentes depois
   de cada etapa e por mim numa amostra de cada etapa. A arg-1 segue com as 2 travas do teste comum (1937 e 1939,
   aceitas em 16/12).
4. **Pedidos ao banco/painel (agente 1):** recarregar as 24 competições que estão no banco e mudaram: `arg-1`, `arg-2`,
   `arg-3`, `arg-copa`, `bol-1`, `bol-2`, `chi-1`, `chi-copa`, `col-1`, `col-2`, `col-copa`, `ecu-1`, `ecu-2`, `par-1`,
   `par-2`, `per-1`, `per-2`, `uru-1`, `uru-2`, `uru-3`, `uru-copa`, `ven-1`, `ven-2` e `ven-copa` (a `ecu-copa` e a
   `par-copa` não mudaram). Quase todas mudam por causa da D-75, que tira artilheiros. As que mais mudam: `arg-1` (as datas
   de 1928 e 1930 que estão no ar, RC5-150, e a ordem de 1974 a 1976); `col-1` (+263 jogos em 1995/96); `per-1` (+24
   jogos); `per-2` (vices de 1995, 2011 e 2012). A per-2 1933 conta 3-2-1 pontos; o banco só guarda `pontos_vitoria`.
5. **Decisões:** nenhuma nova. Regras usadas, para a revisão conferir:
   - rebaixado que a fonte dá mas joga a mesma liga na edição seguinte não é marcado (lista no log da edição);
   - punição só com marca explícita que fecha com a conta de pontos; a que não fecha fica de fora, no log;
   - tabela com clube sem cadastro não vira classificação (per-2 1930 e 1933).
6. **O que não deu:**
   - CHI3-003 e CHI3-004: são tabelas da Wikipédia (`wiki_tabelas.py` da chi-3); ficam para a parte 2.
   - Cadastro de clubes (identidade, parte 2): os 17 da per-2 1930 e 1933; na ecu-3, Patria de Los Ríos (2025 e 2026),
     Brasilia de Cotopaxi (2014), La Cantera de Imbabura (2024), Politécnico de Manabí (2023, 2025 e 2026), Deportivo
     Santo Domingo (2026); a conferir: Deportivo Quevedo, Primero de Mayo (ECU3-023), Alianza de Chimborazo, Titanes de
     Guanare (ven-2 2025), César Vallejo da per-2 2024 (UCV Moquegua?), Badminton 1971 e Valparaíso Ferroviarios 1963
     (chi-2), Pellícanos (ven-3 2009/10).
   - per-1: 17 jogos de ida e volta escritos numa linha só (1984, 1986, 1989 e 1990), listados como "FALTA NA COLETA".
   - Tabelas em formatos ainda não lidos, listadas: per-3 com pontilhado (54 linhas) e empates divididos "1/1" (par-1,
     ven-1, col-1; 194 linhas).
   - 30 divergências RSSSF x Wikipédia nos rebaixados: estão na linha "RSSSF x Wikipédia" dos relatórios de cada liga.
   - "bt"/"lt" gravados como W.O. sem placar (como a ven-1 já fazia); na verdade é vitória com placar desconhecido.
7. **Onde a revisão deve olhar primeiro:**
   - os vices que mudaram: chi-2 1984 (Deportes Concepción), 1985 (Fernández Vial), 1986 (O'Higgins) e 1988 (Unión San
     Felipe); per-2 1995 (Deportivo Zúñiga), 2011 e 2012 (Deportivo Coopsol); uru-2 1998 (Frontera Rivera, que ganhou a
     liguilla do 2º acesso, uru98:978); uru-3 2026 (Deportivo Colonia, 2º do Torneo Final, uru2026:2374; toca no URU3-005,
     ainda aberto). Nenhum campeão mudou;
   - a col-1 1995/96 com os 263 jogos novos (campeão e vice iguais; a conferência tem mais tabelas divergentes);
   - a regra de fase em pontos corridos pela estrutura dos jogos (ECU3-001) e as 10 edições do banco que mudaram por ela;
   - a chi-2 2016/17: com os jogos completos, as tabelas dão 1 gol a menos ao Iberia contra o Santiago Morning;
   - a col-1 1982, "2 - 0 (2-3)": o jogo ficou 2-0; o que é o "(2-3)"?
8. **Próximo:** parte 2, as decisões D-195 a D-209 e os altos por competição (chi-2, chi-3, per-2, per-3, ven-3, ecu-3,
   col-3, par-3, bol-3, arg-copa-liga, supercopas e copas da liga), com o cadastro de clubes da lista do item 6. Depois a
   parte 3 (médios e baixos, mais ven-2, bol-2, uru-3 e os pequenos da RC6) e a parte 4 (reconferência: CO-015 de 2018,
   RC5-149, RC5-152, ARG3-020, QU-005, ARG2-012).

## Recado — parecer de 23/12, parte 2: decisões D-195 a D-209 e altos por competição — 25/12/2026

1. **O que foi feito** (parecer da revisão de 23/12, pedido do Guilherme; a parte 1, código comum, é a 8c115538). Um
   agente por país, sem mexer no código comum. Por país:
   - **Chile:** D-198 A / CHI2-001 (campeão de 1954: O'Higgins Braden, clube à parte); D-199 B / CHI2-019 (1943-1948 como
     "División de Ascenso"; entram 1946 Fortín Mapocho, 1950 Maestranza Central, 1951 Soinca Bata: 89 para 92 edições);
     CHI2-020 (12 vices de 1935 a 1951 onde a es e a en concordam; 1947 fica só com a RSSSF); D-200 A / CHI2-021 e
     CHI3-015 (Unión Santa Cruz = Deportes Santa Cruz na chi-1, chi-2, chi-3 e chi-copa); D-201 A (1985 com dois títulos,
     com nota). chi-2: CHI2-010 (San Marcos 2021, 23 pontos do tribunal, 0-3 contra o Barnechea e W.O. do Cobreloa),
     CHI2-015 (ano de fim de 1987-1990 e 2019-2021), CHI2-006 (promoção de 2021 e final de 2017 Transición contra a 1ª
     divisão), CHI2-011 (bônus da Copa Polla 1979-1983), CHI2-022, Badminton 1971 (o "Lister Rossel 1-1 Bádminton" de
     1972 é do San Luis), "Valparaíso Ferroviarios" 1963. Achado de quebra: um jogo da RSSSF saía quando a Wikipédia tinha
     o mesmo par e placar em outra data; agora só a até 3 dias, e voltam 6 jogos de playoff (2020, 2021, 2023). Em parte:
     CHI2-016 (só 2021). chi-3: CHI3-004 (1985 Apertura com 23 clubes; vice Soinca Bata), CHI3-003 (2026 com 14 clubes;
     vice Colchagua), CHI3-014 (Ferroviarios de Victoria), CHI3-008 (desempate do título de 2024, Concepción campeão),
     CHI3-009, CHI3-017, CHI3-006 (Estudiantes de Quilpué 1989, Tricolor Municipal 1993). Em parte: CHI3-005 (1984-1986;
     faltam 1997 e 1998), CHI3-011 (1983-1993; falta 1994-1996).
   - **Peru:** PER2-002 e PER2-003 (12 clubes cadastrados; 1930 e 1933 com classificação: Alianza Frigorífico e Unión
     Carbone campeões, Alianza Cóndor e Sportivo Melgar vices; 1933 conta 3-2-1), PER2-021 (vices de 1920, 1928 e 1929),
     D-206 A / PER2-009 (2008: uma linha do Ayacucho com os 27 jogos; vice Sport Águila para Ayacucho), D-207 A / PER2-011
     (Deportivo Yurimaguas = Hijos de Yurimaguas; vices de 1994 e 1996), PER2-010 (2001 com 16 clubes; "Olímpico San
     Luis" = Olímpico Somos Perú), PER2-017 e PER2-018 (UCV Moquegua = Deportivo Moquegua; o "Univ. César Vallejo
     Moquegua" de 2024 é o César Vallejo, com o -2), PER2-016 (2011: San Marcos 1-5 U América), PER2-019, PER2-020,
     PER2-022, PER2-023. per-3: PER3-001 (Molinos El Pirata = Pirata FC; campeão de 2018), PERTI-004 e PER3-007 (Sport
     Pizarro = Sporting Pizarro), PER3-005, PER3-006 (+14 W.O. do Rauker FC 2025), PER3-002 (volta Carlos Stein 3-0
     awd), PER3-010. per-1: PERTI-003 (o "_" dos sobrenomes compostos: 65 gols na per-1 e 14 no Torneo del Inca), RC5-133
     (os 2 desempates de 1968 duplicados saíram). Copas: PERCB-001 (artilheiro de 2021 Yorleys Mena, 3 gols, RSSSF e
     Wikipédia es). PERCL-001 sem troca (RSSSF e es dão 06/10; nota na edição).
   - **Venezuela:** D-196 A / VEN3-001 (Torneo de Ascenso y Permanencia 2006 como fase final de 2005/06: +62 jogos),
     VEN3-002 (final de 2018: Alianza Monay 2-1 e 2-1 Ciudad Vinotinto, 25/11 e 02/12/2018), D-197 A / VEN3-013 (2016, 2017
     e 2018 com classificação: 42, 45 e 49 linhas), VEN3-007 (Fundación Lara Deportiva = Barquisimeto SC, campeão de
     2019), VEN3-008, VEN3-009, VEN3-010 (UD Lara 2012, Atlético Zulia de Lagunillas e Deportivo Valera com cadastro
     próprio), VEN3-016, VEN3-017, VEN3-005 (Minet = Parcell), VEN3-006 (pênaltis de 2023), VEN3-003 (2006/07 e 2007/08 por
     posição), VEN3-011, VEN3-012, VEN3-014, VEN3-015. Titanes de Guanare (ven-2 2025) conferido: é o mesmo Titanes FC.
   - **Equador:** D-202 B / ECU3-015 (1977: Milagro SC campeão, América de Ambato vice; vices de 1978-1982 pela es; 1975,
     1976, 2000 e 2001 com a RSSSF e a divergência na nota), D-203 B / ECU3-018 (1971, 1972 e 1974 com aviso e coluna
     `oficial` = "não" no edicoes.csv, como a ven-1), homônimos separados pelo artigo do link (Patria de Los Ríos 2025-26,
     Brasilia de Cotopaxi 2014, La Cantera de Imbabura 2024, Politécnico de Manabí 2023-26, Deportivo Santo Domingo 2026,
     Primero de Mayo de Bolívar 2013 e 2018), ECU3-008, ECU3-009, ECU3-012, ECU3-013 (tabelas das zonas de 2005-2010 na
     conferência), ECU3-014 (2011 com classificação, 39 linhas), ECU3-019 a ECU3-022, ECU3-024. Conferidos sem troca:
     Deportivo Quevedo (CD = CSCD), Alianza "(Ecuador)" = "(Guano)".
   - **Colômbia:** D-204 B / COL3-001 e COL3-002 (entram 1992, Deportes Quindío reservas e Ferro Club = Santa Rosa de Cabal
     FC, e 2002, Expreso Rojo e Once Caldas reservas; 2005 fora), D-205 B / COL3-003 (2000: Deportivo El Cerrito campeão,
     sem vice; Boyacá Chicó na observação), COL3-004, COL3-005 (vice de 1991 Deportes Dinastía reservas), COL3-006,
     COL3-007, COL3-008 (explicacoes.py da col-3 sem o que era da col-2), COL3-009, COL3-010. COL3-011: não é erro (nota).
     COLSC-001 (67 de 67 gols da col-supercopa com autor, pela Wikipédia en).
   - **Paraguai:** PAR3-003, PAR3-004 (D-75), PAR3-005, PAR3-006 (2011 e 2014 com classificação), PAR3-007, PAR3-008,
     PAR2-005 (1999 pela liguilla).
   - **Bolívia:** D-208 A (2015 e 2016 campeão declarado, com nota), D-209 A (Escara = Deportivo Escara), BOL3-001 (2013:
     Calleja 3º), BOL3-002 (campeão de 2012 Real Trópico, outro clube pela D-29 a 2; na bol-2 de 2012/13 em diante),
     BOL3-003 e BOL2-014 (ABB de La Paz; Atlético Pompeya de Trinidad; Gualberto Villarroel de Oruro), BOL3-005, BOL3-007,
     BOLCL-001 a BOLCL-003, BOLPO-001 (pênaltis de 2010: 3-4 para o Bolívar), BOL2-004, BOL2-005, BOL2-006, BOL2-013.
   - **Argentina e Uruguai:** D-195 B (a Copa de la Superliga, 2019 e 2020, virou a competição `arg-copa-superliga`; a
     `arg-copa-liga` fica com 2020-2024), ARGCL-004 (2 jogos em 22/03/2021), ARGCL-006, ARGCL-005 (o que faltava),
     ARGCC-001 (edição "2014"), ARGCC-002, ARGSC-002 (estádios), ARGTC-001 (Trofeo de Campeones 2020 com 3 clubes),
     ARGTC-004, URUSC-002 (autores de 2025). De quebra: os 901 jogos da arg-3 de 2012/13 e 2026, da Wikipédia es, estavam
     com fonte "RSSSF".
2. **Commit:** o deste recado (`Parecer da revisão de 23/12, América do Sul, parte 2: decisões e altos`).
3. **Teste de carga:** os pacotes mudados passam nos dois testes, rodados pelos agentes e por mim numa amostra de 11
   (chi-2, chi-3, per-2, per-3, ven-3, ecu-3, col-3, bol-2, bol-3, arg-copa-superliga, arg-copa-liga).
4. **Pedidos ao banco/painel (agente 1):**
   - carregar a competição nova `arg-copa-superliga` e recarregar a `arg-copa-liga` (perde 2019 e a Superliga 2020); em
     `futebol/relacoes_inventario.py`, ("", "Copa de la Superliga") vai para `arg-copa-superliga`, e o comentário que diz
     que a `arg-copa-liga` tem 2019 sai; ARGCL-007 e ARGTC-002 seguem com o agente 1;
   - recarregar as que estão no banco e mudaram: `chi-copa` (o Unión Santa Cruz, id 2534, vira Deportes Santa Cruz, 2429),
     `per-1` e `per-2` (saem Deportivo Yurimaguas 6455, UCV Moquegua 9336 e Olímpico San Luis; ficam Hijos de Yurimaguas
     9314 e Deportivo Moquegua 9308; per-1 1968 com 2 jogos a menos), `bol-1`, `bol-2` (cidades da ABB, Atlético Pompeya,
     Gualberto Villarroel e Enrique Happ 9588; Real Trópico novo), `par-2`, `ven-copa` e `ecu-copa` (cidades);
   - coluna nova `oficial` no edicoes.csv da ecu-3 (como a ven-1).
5. **Decisões:** nenhuma nova. BOL2-015 e BOL2-016 seguem esperando as decisões BOL2-D1 e BOL2-D2.
6. **O que não deu:**
   - Chile: CHI2-016 (2023-2024), CHI2-017, CHI2-018 (artilheiros), CHI2-023, CHI2-024 (código comum), CHI2-025 (anexo não
     baixado), CHI2-026, CHI3-005 (1997-1998), CHI3-011 (1994-1996), CHI3-013, CHI3-018, Arturo Prat 1998, CHISC-002 e
     CHICL-001 (código comum das copas).
   - Peru: os 17 jogos "FALTA NA COLETA" da per-1; PER3-008 e PER3-011 (3ª fonte); PERCL-002 (o importador comum das
     copas não grava autores de 2ª fonte); PERCL-003 (3ª fonte para o minuto).
   - Bolívia e Paraguai: BOL3-006 (imprensa), BOL2-002, BOL2-003, BOL2-008, BOL2-009, BOL2-019, PAR2-020 (3ª fonte).
   - Para a próxima parte, no código comum: local dos jogos e autores de 2ª fonte no `copa_rsssf`; nome de estádio com
     número ("15 de Abril"); nota de pênaltis nas copas; data no cabeçalho com texto (CHI2-024); "lt"/"bt" como W.O.; o
     `nomes_fonte` do PELO_LINK; ordem do grupo do rebaixamento pela tabela dele.
7. **Onde a revisão deve olhar primeiro:**
   - PAR3-002: não mudei; as duas tabelas (para06:1139/1142 e Wikipédia) dão o Resistencia com 34 pontos, a vitória de
     mesa; com o 1-0 de campo ficaria com 31, contra as duas;
   - ven-3 2016 e 2017: 16 e 8 rebaixados, pela lista "Descendidos" da Wikipédia es da temporada seguinte;
   - os 6 jogos de playoff da chi-2 que voltaram, as datas de 1987-1990, 2019 e 2020 e a ordem nova da chi-3 de 1987-1993,
     2018 e 2019;
   - as divergências de tabela que apareceram na ecu-3 em 2006 e 2007 (zonas na conferência);
   - os campeões e vices novos e trocados (44 linhas em edicoes.csv): chi-2 1954 e 1935-1951, chi-3 1985 Apertura e
     2026, per-2 1920-1930, 2008, per-3 2018, ven-3 2019, ecu-3 1977-1982, col-3 1991, 1992, 2000, 2002, bol-3 2012;
   - possíveis jogos repetidos na per-1: 1975 Universitario 1-3 Atlético Grau (peru75:43 e 494); 1996 Cienciano x Melgar e
     Sporting Cristal x La Loretana.
8. **Próximo:** parte 3, os médios e baixos que restam, mais ven-2, bol-2 e uru-3 e os pequenos da RC6 (RC5-028, RC5-134
   a RC5-137, PAR2-020, BOL1-010, ECU2-006), com os consertos do código comum do item 6. Depois a parte 4 (reconferência:
   CO-015 de 2018, RC5-149, RC5-152, ARG3-020, QU-005, ARG2-012).

## Perguntas ao Guilherme sobre vice (regra da revisão de 25/12: campeão, vice e títulos só com ok antes) — 25/12/2026

As partes 1 e 2 (8c115538, e9465198) mudaram vices. Quase todos seguem a sugestão escrita pela revisão (CHI2-002, CHI2-020,
CHI3-003, CHI3-004, PER2-001, PER2-006, PER2-008, PER2-021, COL3-005) ou uma decisão (D-198, D-199, D-200, D-202, D-204,
D-205, D-206, D-207, D-209, D-29 no BOL3-002). Dois não tinham nenhuma das duas e foram perguntados ao Guilherme em 25/12:

1. **uru-2 1998:** vice Frontera Rivera (ganhou a liguilla da 2ª vaga de acesso, "Promoted", RSSSF uru98) ou Progreso (2º da
   fase regular, com 50 pontos; último na liguilla, com 0)? **Resposta (25/12): Frontera Rivera** (como está no pacote desde
   a parte 1b).
2. **uru-3 2026:** vice Deportivo Colonia (2º do Torneo Final hoje, com 34 pontos e 17 jogos; a última rodada ainda não saiu;
   a Wikipédia es indica o Bella Italia, com 32 e 16 jogos), Deutscher FK (o de antes) ou vazio com nota até a última rodada
   (sugestão da revisão, URU3-005)? **Resposta (25/12): vazio com nota até a última rodada** (vai na parte 3).

## Perguntas ao Guilherme da parte 3 (campeão, vice e identidade) — 25-26/12/2026

Pela regra da revisão de 25/12, as mudanças de campeão ou vice da parte 3 foram perguntadas antes. Respostas (todas a
recomendação):

1. **uru-3, 6 vices pelos altos URU3-001 a URU3-004** (RSSSF e Wikipédia es iguais): 1999 Uruguay Montevideo (perdeu a
   Promotion Final 0-0, 1-1, 0-1; uru3-99:272-307; era Huracán de Paso de la Arena), 2010/11 Colón (perdeu a final 4-1,
   uru2011:1830-1851; era Platense), 2020 Colón (finalista, uru2020:1964-1975; era Basáñez), 2023 Cooper (2º da Tabla Anual,
   promovido, uru2023:2583-2602; era Basáñez), 2025 Huracán de Paso de la Arena (2º da Tabla Anual, "Promoted",
   uru2025:2501-2508; era Durazno), 1994 Juventud de Las Piedras (2º da Liguilla Final, uru94:535-542; era Villa Teresa).
   **Resposta: trocar os 6.**
2. **uru-3 2011/12 (URU3-009):** classificação pela Table Anual (uru2012:1315-1331), Canadian vice (era sem classificação).
   **Resposta: sim.**
3. **uru-3 1913-1993 (URU3-015):** 20 vices só da Wikipédia es, com a nota "só a Wikipédia es", como na uru-2.
   **Resposta: pôr com a nota.**
4. **uru-3 D-146 (1913, Defensor) e D-145 (1932-1935):** a decisão de 16/12 vale como o ok da regra de 25/12?
   **Resposta: vale.**
5. **ven-1 e ven-2 (VEN2-008):** o Falcón FC de Coro (campeão da ven-2 em 1979 e 1980; na pergunta saiu "ven-1" por engano) e o Falcon FC de Barra dos Coqueiros
   (Brasil) ficam com o mesmo nome no painel (D-35). **Resposta: renomear para "Falcón FC (Venezuela)"** (mesmo clube; muda o
   texto do campeão de 1979 e 1980 da ven-2;
   na ven-1 ele só aparece em 1981, sem título).
6. **chi-3:** o "Deportes Los Andes" de 1993-1997 é o Trasandino ("Deportes Los Andes cambió su nombre a Trasandino de Los
   Andes", es_1998)? **Resposta: juntar no Trasandino** (não muda título).

## Recado — parecer de 23/12, parte 3: os altos que faltavam, D-228, médios e baixos — 26/12/2026

1. **O que foi feito** (ordem do Guilherme e recado da revisão de 25/12: primeiro os altos que impedem de subir ao site,
   depois os médios e baixos; campeão, vice e títulos só com ok antes, perguntas e respostas registradas acima, nas duas
   seções "Perguntas ao Guilherme" de 25 e 26/12).
   - **Código comum (parte 3a):** D-228 (jogo com intervalo de datas fica sem data, com "data entre ... (a página dá só o
     intervalo)"; 2.694 jogos nas ligas, copas e Wikipédia; a ida e volta numa linha com o colchete acima, "[May 20-27]",
     são duas datas e não um intervalo: a ida no 1º dia e a volta no último); CHISC-002 (local da RSSSF nas colunas
     estádio e cidade, inclusive estádio com número, "15 de Abril"); autores de 2ª fonte e artilheiro dado pelas fontes nas
     copas (`EdicaoCopa.autores_fonte`, `Copa.artilheiros_fontes`), nota de pênaltis (BOLPO-001), correção de data e nota
     sem trocar a linha (`EdicaoCopa.corrige`) — os contornos das ligas saíram e os pacotes ficaram iguais; CHI2-024 (data
     no cabeçalho com texto); `ordem_final.ordem_rebaixamento` (grupo do rebaixamento pela tabela dele); o nome da página
     no `nomes_fonte` do PELO_LINK; título "<x> Playoff(s)" zera rodada e data herdadas.
   - **Altos (impediam de subir ao site):**
     - ven-2: VEN2-001 (2024 pela fase regular inteira, igual à tabela oficial da Liga FUTVE), VEN2-003 (2025, fase final
       pela Liga FUTVE: 14 jogos), VEN2-005 (2016 com os 24 clubes da Tabla acumulada e os 4 rebaixados). Em parte: VEN2-002
       (2026: tabelas oficiais, +31 jogos do Soccerway, o Centro-Occidental fecha 9 de 9; no Centro-Oriental faltam 4 jogos
       do CS Marítimo sem mando nem data em fonte nenhuma).
     - uru-3: URU3-001 (1999), URU3-002 (2010/11 e 2020), URU3-003 (2023, 2024 e 2025 pela Tabla Anual), URU3-004 (1994),
       URU3-005 (2026 sem vice, com nota, até a última rodada), com os vices perguntados e aprovados pelo Guilherme.
     - chi-3: CHI3-006, o que faltava (o "Arturo Prat" de 1995-1998 é o de Hualañé; rebaixados de 1998 marcados).
   - **Médios e baixos, por país:**
     - Uruguai: URU3-006 a URU3-010, URU3-012 a URU3-019 (URU3-009 2011/12 pela Table Anual; URU3-015, 20 vices de 1913-1993
       só pela Wikipédia es, com nota; URU3-017, a edição "2007/08" vira "2007"); D-145 e D-146 aplicadas (1913 Defensor
       Sporting; 1932-1935 pela Divisional Intermedia). Em parte: URU3-011 (o -3 do Platense em 2020 não fecha com a tabela).
     - Argentina: `ordem_rebaixamento` em arg-1 1976 e 1979 Metropolitano e arg-2 1948, 1970 e 1976 2º; arg-copa, 71 jogos
       com estádio e cidade.
     - Venezuela: VEN2-006, VEN2-007 (Deportivo Miranda = Deportivo Italia), VEN2-008 (Falcón FC (Venezuela), ok do
       Guilherme), VEN2-009 (1), VEN2-010, VEN2-012 a VEN2-019, VEN2-021, VEN2-022.
     - Equador: RC5-134 (7 jogos de 1969 sem data), ECU2-006 em parte (4 províncias), ecu-1 1971 pela ordem da tabela.
     - Chile: CHI3-005 (1997 e 1998 com a classificação completa e a final de 1998), CHI3-011 (1994-1996), CHI3-013,
       CHI3-018, CHI2-016 (2023-2024), CHI2-018 (9 artilheiros com 2 fontes), CHI2-023, CHI2-026, o "Sixth Place Playoff" de
       2002 como desempate, CHICL-001, público e árbitro da chi-copa 2000 e público da chi-supercopa; Deportes Los Andes =
       Trasandino (ok do Guilherme). Em parte: CHI2-017 (2024 corrigido; os 2 de 2023 não são erro), CHI2-025 (263 de 266
       datas de 2014/15).
     - Peru: PERCL-002 (168 de 168 gols da Copa de la Liga 2026 com autor, pela Wikipédia en), PERCL-003 (117 min, pelo El
       Peruano), 16 dos 17 jogos "FALTA NA COLETA" da per-1 (1986, 1989, 1990; o de 1988 não é jogo, é a tabela de
       confrontos) e mais 1990:226, que sumia calado; peru75:494 era repetição da linha 43 e saiu; PER3-008 (Cristal Tumbes,
       um clube só); `ordem_rebaixamento` na per-1 (1930, 1980, 1982) e na per-2 (2024-2026).
     - Colômbia: RC5-028 (a 2ª cópia da "Fecha 16" de 1995/96 saiu: 455 jogos, as tabelas de 18 jogos fecham), RC5-136
       (repechaje de 2026 da col-2 como "Desempate do acesso"); col-2 2011 com as 232 datas pela coluna "Día" da Wikipédia
       (dentro do intervalo da rodada, cada dia da semana cai num dia só).
     - Paraguai: RC5-135 (3 de Noviembre de Asunción). PAR2-020: só explicação (falta 3ª fonte, D-13).
     - Bolívia: BOL1-010 (nota do "subcampeón" em 1981 e 1984), BOL2-002, BOL2-008 (os 30 jogos do mata-mata de 2026 com mando
       e data do Soccerway: 22 mandos trocados), BOL2-009, BOL2-012, BOL2-015 a BOL2-022 (D-130 a D-132 aplicadas: 31 de
       Octubre de Oruro, Universidad Cruceña, Fancesa; 8 artilheiros com 2 fontes). Em parte: BOL2-003 (o +2 do Sport Boys
       entrou; o Huayna Potosí 2023 não fecha), BOL2-010, BOL2-023.
     - RC5-137 (bol-1, ven-1, arg-2, col-2, uru-2): os desempates saíram da campanha (115 linhas; a conta "classificação soma
       Desempate" foi de 106 a 0); a ordem continua decidida pelo desempate; nenhum campeão ou vice mudou.
   - **Não é erro (com a prova):**
     - per-1 1996, Cienciano x Melgar e Sporting Cristal x La Loretana: não são jogos repetidos, é o returno com o mando
       trocado (a matriz da Wikipédia es: match_MEL_CIE=1–1, match_LOR_CRI=0–2); o mando foi acertado.
     - BOL2-011: o mando dos jogos de 2012/13, 2017, 2018 e 2022 é o mesmo na RSSSF (bol2013:914-929, bol2017:1488,
       bol2018:1190, bol2022:1292).
     - CHI2-017, os 2 jogos de 2023: a tabela da RSSSF chile2023 fecha com os placares da Wikipédia.
     - chi-1, `ordem_rebaixamento` não adotado: em 1946 e 1951 a ordem é a da "Aggregate Final Table" da página; em 1957 o
       rebaixado da página é o San Luis.
     - PAR3-002 (desde a parte 2): as duas tabelas dão o Resistencia com a vitória de mesa (34 pontos).
2. **Commit:** o deste recado (`Parecer da revisão de 23/12, América do Sul, parte 3: altos que faltavam, D-228, médios e
   baixos`).
3. **Teste de carga:** os pacotes mudados passam nos dois testes (o da América do Sul e o comum), rodados pelos agentes e
   por mim numa amostra de 10 no fim (uru-3, ven-2, per-1, chi-3, bol-2, col-1, ecu-1, arg-copa, uru-2, chi-copa-liga). A
   arg-1 segue com as 2 travas do teste comum (1937 e 1939, aceitas em 16/12).
4. **Pedidos ao banco/painel (agente 1), depois da reconferência:** recarregar as 23 que estão no banco e mudaram:
   `arg-1`, `arg-2`, `arg-3`, `arg-copa`, `bol-1`, `bol-2`, `chi-copa`, `col-1`, `col-2`, `ecu-1`, `ecu-2`, `par-1`,
   `par-2`, `par-copa`, `per-1`, `per-2`, `uru-1`, `uru-2`, `uru-3`, `uru-copa`, `ven-1`, `ven-2` e `ven-copa` (a `chi-1`,
   a `col-copa` e a `ecu-copa` não mudaram). Ids que mudam: uru-3 (2007/08 vira 2007), ven-2 (ordem das fases), per-1 (1975,
   1986, 1989-1991), col-1 1995/96. Clubes: o Falcón FC (8531) fica com o nome novo, sem 2º cadastro; Deportivo Miranda vai
   para o Deportivo Italia; na uru-3 saem Última Hora e Bolton Wanderers e entra o Montevideo Olimpia; Fancesa, Universidad
   Cruceña e 31 de Octubre de Oruro na bol-1/bol-2. "lt"/"bt" (vitória com placar desconhecido) seguem gravados como W.O.:
   separar pede um valor novo no esquema, no carregador e no painel.
5. **Decisões:** as do Guilherme de 25 e 26/12 (seções acima). Fica como está, sem pergunta: arg-2 1963 vice Sarmiento
   (quatro clubes com 42 pontos; o desempate só decidiu o acesso do Ferro; pelo saldo do desempate seria o Unión).
6. **O que não deu:**
   - VEN2-002: 4 jogos do CS Marítimo em 2026 sem fonte; VEN2-020 e EC-017 (3ª fonte); PER3-011 (3ª fonte); BOL3-006
     (jogos de 2016 pela imprensa); CO-020 (os anos sem data na Wikipédia); CO-022 (234 linhas sem 2ª fonte); per-1 1988
     (tabelas de confrontos do Regional); CHI2-025 (3 datas com o ano errado na página).
   - Para o código comum (próxima rodada): `linha_tabela` perde o sinal dos pontos negativos e não lê tabela só com
     pontos; `copa_rsssf` não grava o público das notas "[N, Árbitro]"; `rebaixados_sul` não lê a marca "+ Relegated";
     `ordena_desempates` ficou copiada nas 5 ligas do RC5-137 (o lugar é o `ordem_final.py`); campo `locais` na Copa.
7. **Onde a revisão deve olhar primeiro:**
   - os 33 campeões e vices novos ou trocados da uru-3 (1913, 1915-1993, 1994, 1999, 2007, 2010/11, 2011/12, 2020, 2023,
     2025, 2026);
   - a D-228 (2.694 jogos sem data);
   - os 22 mandos trocados da bol-2 2026 e as 232 datas da col-2 2011;
   - a ven-2 2024-2026 (VEN2-001 a VEN2-003);
   - a ordem nova da chi-3 em 1994-1998 e 2003.
8. **Ligas prontas para a 1ª revisão:** nenhuma nova. Todas as competições da América do Sul já tiveram a 1ª revisão; a
   `arg-copa-superliga` (D-195) é a parte de 2019 e 2020 que já estava na `arg-copa-liga`. **Próximo:** a parte 4
   (reconferência: CO-015 de 2018, RC5-149, RC5-152, ARG3-020, QU-005, ARG2-012).

## Recado — parecer de 23/12, parte 4: os ids reabertos na reconferência — 29/12/2026

1. **O que foi feito:**
   - **CO-015 (col-1, no ar):** 2018 Finalización, semifinal de ida de 21/11/2018: Medellín 2-2 Tolima (era 2-1), pelo El
     Comercio (3ª fonte que a revisão achou); os 4 autores pelos lances da ESPN, que agora fecham com o placar (Pérez 8',
     Angulo 48', Caicedo 54', Carrascal 90' pên.). O agregado vai de 4-1 a 4-2; o Medellín segue na final; campeão (Junior) e
     vice (Medellín) iguais.
   - **RC5-149 (arg-2 2026):** Madryn 3-1 Maipú com a nota do Tribunal de Disciplina da AFA e os autores da Wikipédia es;
     Güemes 1-3 Tristán Suárez com "abandonado; o placar valeu (a tabela da Zona B fecha)" e os autores da ESPN.
   - **RC5-152 (col-copa 2011 e 2012):** cidade, hora e público dos jogos da Wikipédia es e o estádio padronizado pelo artigo
     do link (32 jogos). Os jogos vêm do `col-copa/wiki_copa.py`, não do `wiki_copas.partidos()`; este também ganhou cidade,
     hora e público, e as copas que o usam saíram idênticas.
   - **ARG3-020 (ressalva):** os 33 jogos da arg-3 sem data têm agora a nota "sem data: ..." na observação (1987/88 rodada
     21, 1992/93 rodada 8, 2000/01 rodada 6, 2009/10 rodada 34).
   - **QU-005 (ressalva):** um critério só, em arg-1, arg-2 e arg-3: jogo suspenso e completado depois fica com a data em
     que começou e a nota "suspenso em DD/MM/AAAA e completado em DD/MM/AAAA". Não há regra escrita no plano nem nas
     decisões; é a regra da coleta, para a revisão confirmar. O pacote usava a data do fim em ~170 jogos: mudaram 64 na
     arg-1, 88 na arg-2 e 19 na arg-3 (ex.: 1989/90 Argentinos x Boca 14/03/1990 → 22/10/1989; ARG3-012 Nueva Chicago x
     Acassuso 14/03 → 03/03/2012; 1925 Colegiales x Nueva Chicago 20/09/1925, completado em 29/06/1926). 1945 e 1954 já
     estavam na data do início e ganharam a nota. Ficam de fora jogo não continuado, anulado, repetido e W.O.
   - **ARG2-012 (em parte):** 52 datas trocadas pela es, com 3ª fonte (o site de história do Almagro,
     elsitiodealmagro.com.ar, campanha jogo a jogo: 1965 rodadas 6, 7 e 8 inteiras e 2 jogos do Almagro; 1970 rodada 17 e a
     1ª do Reclasificación) e a ESPN (2023 Flandria x Temperley). **Placares: nenhum trocado** — não achei 3ª fonte
     independente para os 27 (footballdatabase, historical-lineups, El Gráfico, sites de clubes); ficam com a RSSSF e a nota
     na observação. 43 datas ficam com a RSSSF e a nota (1965: 33, quase todas de 1 dia, sábado x domingo).
2. **Commit:** o deste recado (`Parecer da revisão de 23/12, América do Sul, parte 4: reconferência`).
3. **Teste de carga:** col-1, col-copa, arg-1, arg-2 e arg-3 passam nos dois testes (agente e eu: arg-2, arg-3, col-1); a
   arg-1 segue com as 2 travas aceitas do teste comum (1937 e 1939).
4. **Pedidos ao banco/painel (agente 1), depois da reconferência:** recarregar `col-1`, `col-copa`, `arg-1`, `arg-2` e
   `arg-3` (nenhum id de jogo entrou ou saiu).
5. **Decisões:** nenhuma nova; nenhum campeão ou vice mudou. Para a revisão confirmar: o critério do QU-005 (data do início).
6. **O que não deu:** os 27 placares do ARG2-012 (sem 3ª fonte) e as 43 datas; seguem abertos sem fonte CO-020, CO-022,
   CH-028 e EC-017; CO-016 é do agente 1 (pontos fracionários).
7. **Onde a revisão deve olhar primeiro:** o QU-005 (171 jogos com a data do início); as 52 datas do ARG2-012 de 1965 e 1970.
8. **Próximo:** o parecer de 23/12 está todo tratado (partes 1 a 4). Nada de campeonato novo sem o Guilherme.

## Perguntas ao Guilherme da reconferência de 29/12 (campeão, vice e placar) — 29/12/2026

1. **uru-3 2026 (URU3-005, D-260):** vice Sportivo Bella Italia e CD Colonia 3º, pela página uru2026 de 22/12 — decisão do
   Guilherme de 29/12, aplicada e avisada.
2. **uru-3 1998 (achado novo, leitura):** a nota [*] de uru98:1107 e 1116-1117 ("originally 1-1, awarded 1-3 to Parque del
   Plata due to Alto Perú fielding an ineligible player") é do Alto Perú x Parque del Plata; o leitor a pôs no Villa Teresa
   1-0 Huracán, que aparecia como 1-3 dado. **Resposta: corrigir** (o Villa Teresa x Huracán volta a 1-0; o Alto Perú x Parque
   del Plata fica 1-3 dado, com 1-1 em campo), mesmo que mude o vice de 1998.
3. **uru-3 2006 (2006-0018, Mar de Fondo 1-0 Huracán):** abandonado aos 55 min e não continuado; a página diz "result stood"
   (uru3-06:92-95). **Resposta: vale 1-0** na tabela, com a nota.

## Recado — reconferência de 29/12: os 4 altos, as decisões D-257 a D-260, médios e baixos — 30/12/2026

1. **O que foi feito (todos os ids do parecer de 29/12):**
   - **Altos:**
     - RC5-417 (arg-2 1994/95 Deportivo Italiano rebaixado de novo, agora pelo `rebaixados_sul`: rebaixado é quem na edição
       seguinte não joga a fase regular; o contorno da arg-2 saiu);
     - VEN2-002 (ven-2 2026 com os números da tabela oficial: Dep. Italia 7º, Ávila 15º);
     - VEN2-004 (ven-2 2005/06 UA El Vigía e Hermandad Gallega rebaixados, venez06:1400 e 1496);
     - URU3-005 (D-260: uru-3 2026 campeão Bella Vista, **vice Sportivo Bella Italia**, CD Colonia 3º; o Guilherme foi
       avisado).
   - **Decisões:**
     - D-257 (`copa_rsssf._intervalo_ida_volta`: ida no 1º dia e volta no último quando todos os jogos do intervalo são de
       ida e volta numa linha, cada clube uma vez só e até 14 dias; a "Second Stage [Sep 3-18]" de 2019 segue sem data;
       ven-copa: "data entre" de 376 para 165);
     - D-258 (par-2 2011: 154 jogos com o dia pela coluna Día e a nota "dia pela coluna Día da página"; nenhum jogo de 2011
       sem data);
     - D-259 (regra comum `rsssf_sul.data_suspenso`/`suspenso`: data do início e a nota "suspenso em ... (aos N') e
       completado em ..."; saíram as 3 cópias da arg-1/2/3; RC5-421 o texto em inglês saiu; RC5-394 chi-supercopa 2024 em
       11/02/2024);
     - D-260 (acima).
   - **Médios:**
     - RC5-388 (chi-copa: tabelas de 1974 e 1979-1982 lidas inteiras, as colunas a mais vão para a nota; nenhum nome com
       número colado; Rangers 1974 fica em `linhas_nao_lidas`, 9+6+7 ≠ 21);
     - RC5-389 (chi-2: o vencedor da final da liguilla acima: 2024 Limache 3º, Rangers 4º; 2025 Concepción 3º, Cobreloa 4º);
     - RC5-395 (per-1 1984: os 4 jogos dos Playoffs do Regional entram como "Repechaje do Regional", com o Bolognesi 2-1
       Chalaco; peru84:381-383 e es_1984:609-686; o 3º segue o CNI);
     - RC5-396 (per-1 1986: preliminar e quartas do Regional antes da "Fase final"; o Sport Boys fica **4º**, não 5º, pela
       ordem da Liguilla do Descentralizado em peru86:287-292; o 3º segue o Dep. Municipal);
     - RC5-399 (ven-copa: as 18 idas que o site tem com data voltaram a ter data, pela D-257);
     - RC5-400 (ven-copa 2008: ida 2008-0051 Carabobo 3-1 El Vigía em 08/10 com os 4 autores; volta 2008-0055 W.O. ao El
       Vigía em 15/10, sem autores, com a nota do 2-1 em campo; venez09:1109-1115);
     - RC5-401 (ven-3 2010/11: volta o Lara B 3º, com a nota; a troca não tinha prova);
     - RC5-404 (D-258, acima);
     - RC5-405 e RC5-137 (`ordena_desempates` foi para o `ordem_final`; a campanha da par-1 não soma os jogos de desempate;
       a tabela da RSSSF passou a fechar e vale em 1961, 1963, 1967 e 2015 Clausura);
     - RC5-407 e PAR3-002 ("awd" sem gols com vencedor = "wo": **152 jogos em 13 ligas**, não só nas 4 do achado: uru-1 41,
       arg-1 28, uru-3 22, arg-2 21, par-2 9, chi-1 7, uru-2 6, bol-1 4, ecu-1 4, chi-2 3, arg-3 2, par-1 2, per-1 2, par-3
       1; mais a bol-1 2002 Mariscal Braun x Blooming por `CORRIGE`, com o que a tabela fecha: Wilstermann 4º, Blooming 5º);
     - RC5-408 (D-247 em `ordem_final.chave`: bol-2 2020 Fancesa 3ª);
     - RC5-410 (col-1 1995/96: entra o Bucaramanga 0-0 Envigado, 1995-96-0456, col96:552-555, pelo `CONSERTA_TEXTO`);
     - RC5-411 (col-1 1995/96: 9 jogos com a data certa e nota, col96:469, 509 e 533; nenhum clube com 2 jogos no dia em
       1995/96);
     - RC5-413 (`rsssf_sul._data_na_nota`, formato "Mon D": os 14 jogos, com o ecu-1 2006 Macará x Deportivo Quito em
       03/10/2006 por ajuste local que mantém a ligação com a ESPN, ecua06:487-489; pegou também jogos adiados iguais em
       uru-1, chi-1, per-1, ven-1, arg-2, arg-3, chi-2, uru-2 e par-1; na arg-3 1998/99 Temperley x Laferrere o "[Sep 29]" é
       o dia do fim e fica sem data, com a nota);
     - RC5-414 (col-2 2002: rebaixado o El Cerrito, não o Real Cartagena (reservas); es_2002:17, 621 e 631, es_2003:57,
       col02:1280);
     - RC5-416 (uru-3 2026: +8 jogos, 2026-0277 a 0284, com o Segundo Ascenso como "Desempate do acesso"; 2026-0246 vira
       jogo dado; o artilheiro de 2026 saiu pela D-75, Marzochi 18 contra o Royón da Wikipédia antiga);
     - RC5-418 (arg-2 1963: 1 Ferro, 2 Sarmiento, 3 Unión, 4 San Telmo, com nota do vice).
   - **Baixos:**
     - RC5-390 (chi-2 1986 e 1987: o [+N] vira `ajuste_pontos` com a nota "a página não diz de onde vem"; os pontos da
       página já somam o bônus; mudam posições do 6º ao 11º, nenhuma no pódio);
     - RC5-391 (chi-2: 1935-1941 "campeão pela RSSSF e vice pelas Wikipédias es/en"; 1947 "vice Walter Müller só pela lista
       da RSSSF (fonte única)");
     - RC5-392 (chi-2 1976: 1ª fase em 2 grupos, 84 jogos no Norte e 84 no Sul, chile76:479 e 489);
     - RC5-393 (chi-copa: 23 jogos "Estadio La Portada" → La Serena e mais 5 "Trasandino" → Los Andes);
     - RC5-394 (pela D-259, acima);
     - RC5-397 (per-1 1986: preliminar do Regional em 22/10 e o replay San Agustín 1-0 Bolognesi em 24/10, com nota; o 0-1
       anulado não entra; peru86:68-72 e 96);
     - RC5-398 (per-2: "aet", "asdet", "pen" e "penalties" traduzidos; "][", "]" solto e "[***]" saíram; 4 jogos ganharam os
       pênaltis pela nota, 2023-0185, 2023-0192, 2024-0192 e 2025-0162; a nota de 2005 quebrada em 3 linhas,
       peru05:1349-1351, voltou ao W.O. AELU x Somos Aduanas e o Dep. Municipal 2-1 Sporting Cristal B ganhou 3 autores);
     - RC5-402 (ven-3 2017 Profesor Mejía rebaixado; 2016 Ureña B conferido, segue vice);
     - RC5-403 (ven-2: as 3 tabelas com J = V+E+D);
     - RC5-406 (bol-1 2022 Clausura: sai a marca "vice" do Always Ready, pela D-31; a edição já estava sem campeão e sem
       vice em `edicoes.csv`; bol2022:1040);
     - RC5-409 (este recado, item 4);
     - RC5-412 (col-1 1995/96: "Quadrangular de classificação à Copa Conmebol", col96:938; vira a fase 4 e o Quadrangular
       final a fase 5);
     - RC5-415 (col-2 2011: Patriotas x Fortaleza 2011-0251 em 22/09/2011, com nota, es_2011:1415 e 1437);
     - RC5-419 (arg-copa 1969: a edição vai de 1969 a 1969 e se chama "Copa Argentina 1969", como o título da página,
       argcup69:3 e 6; os 10 jogos de dezembro de 1968 são a fase regional, que começou antes; a alternativa seria 1968/69);
     - RC5-420 (uru-3: 125 observações traduzidas);
     - RC5-421 (pela D-259, acima);
     - CHI2-025 (chi-2 2014/15 Fecha 23: o anexo escreve "18 de enero de 2014"; 2014-15-0148, 0150 e 0151 ficam em
       18/01/2015 com a nota do ano corrigido, es_2014-15-resultados:2288, 2318 e 2333; nenhum jogo de 2014/15 sem data).
   - **Também (sem id):**
     - `linha_tabela` lê o sinal dos pontos negativos (bol-2 2023 -2, bol-1 2021 San José -11; também ecu-1, per-2, uru-3 e
       ecu-3);
     - `rebaixados_sul`: o campeão da edição nunca sai como rebaixado (Madeira Club Lara, ven-3 2017, que a Wikipédia de 2018
       põe entre os "Descendidos a los Torneos Estadales" porque vendeu a vaga; só muda o relatório);
     - arg-2 1986/87 Central Norte (rebaixado) passa de 18º a 20º, como a página (arg2-87:1408 e 1418-1421).
2. **Commit:** o deste recado (`Reconferência de 29/12, América do Sul: altos, D-257 a D-260, médios e baixos`).
3. **Teste de carga:** os 30 pacotes que mudaram passam nos dois testes (`coleta/comum-sulamerica/testar_carga.py` e
   `coleta/comum/testar_carga.py`); a arg-1 segue com as 2 travas aceitas do teste comum (1937 e 1939).
4. **Pedidos ao banco/painel (agente 1), depois da reconferência (RC5-409):**
   - **30 competições mudaram** desde o c91955e2: arg-1, arg-2, arg-3, arg-copa, arg-copa-superliga, bol-1, bol-2, bol-3,
     chi-1, chi-2, chi-3, chi-copa, chi-supercopa, col-1, col-2, ecu-1, ecu-3, par-1, par-2, par-3, per-1, per-2, per-3,
     uru-1, uru-2, uru-3, ven-1, ven-2, ven-3, ven-copa.
   - **partida_id desta rodada** (contra o c91955e2; "trocou" = o mesmo id agora é outro jogo):
     - col-1: 173 trocaram (todos de 1995/96, renumerados depois do jogo novo) e 1 novo (1995-96-0456);
     - per-1: 125 trocaram (1986: 121, pela nova ordem das fases; 1984: 4) e 4 novos (1984-0186 a 0189);
     - ven-copa: 8 trocaram (2008, depois da volta nova) e 1 novo;
     - uru-3: 0 trocaram e 8 novos (2026-0277 a 0284);
     - as outras 26: 0 trocados, 0 novos. Nenhum id sumiu em nenhuma.
   - **partida_id das rodadas anteriores** (as contas da revisão, contra o site): bol-2 100, par-2 189, par-3 83, bol-3 6,
     bol-copa-liga 3, par-1 1, chi-2 727, chi-3 214, per-1 452, per-2 160, per-3 140, ven-2 708, ven-3 515, ven-1 180,
     ven-copa 86, uru-3 265, arg-2 350.
5. **Decisões:**
   - **Mudou vice:** só o da uru-3 2026 (D-260, Sportivo Bella Italia). Nas perguntas de 29/12 (seção acima), a uru-3 1998
     foi corrigida e o campeão e o vice **não mudaram** (Cerrito e Villa Teresa); a 2006-0018 vale 1-0.
   - **Mudou o 3º, sem pergunta** (pontos por jogo, D-247): arg-1 1976 Nacional Talleres → Huracán; ven-1 2020 Deportivo
     Lara → Caracas FC; col-2 2009 Águilas Doradas → Leones FC; col-2 2017 Cúcuta → Quindío; bol-2 2008 Universidad
     Cruceña → Fancesa; bol-2 2020 Vaca Díez → Fancesa (RC5-408); bol-2 2024 Universitario de Sucre → Alianza Beni; ven-3
     2011/12 Policía de Lara → Caracas FC (reservas); per-3 2026 Sporting Cristal (reservas) → Valle Sagrado FC; bol-3 2015
     Quebracho → Arauco Prado. E pelo RC5-389: chi-2 2024 Limache e 2025 Concepción.
   - **Leituras para a revisão confirmar:**
     - D-247: na 1ª fase, os pontos por jogo só valem com grupos de tamanhos diferentes e todos completos; senão ficam os
       pontos crus. Sem esse limite, a ven-1 2020 punha o Zulia, com 5 jogos, do 18º no 8º.
     - RC5-407: o "wo" entrou nas 13 ligas que tinham o caso.
     - RC5-419: o nome "1969" e não "1968/69".
6. **O que não deu / fica aberto:**
   - Os abertos antigos ficam com o motivo da revisão: CH-028, CHI2-013, CHI2-022, PER3-011, VEN2-012, VEN2-018,
     VEN2-020, BOL2-003, BOL2-010, BOL2-021, BOL3-006, PAR2-020, PAR3-006, CO-016 (agente 1), CO-020, CO-022, EC-017,
     ECU2-006 e ARG2-012. O CHI2-025 e o PAR3-002 foram feitos (acima).
   - **Achados novos, não mexidos:**
     - ven-copa 2008-0035 El Vigía 0-0 Llaneros tem 4 autores no texto dos gols (venez09:1088; já vinha de antes);
     - per-1 1986: as quartas, semifinais e final do Regional ainda têm "4-2 pen" em inglês; a data das quartas é 26/10 na
       página e 25/10 na es;
     - ven-copa 2018: 29 jogos com pernas em linhas separadas e só o intervalo ("[Aug 8-9]", "[Aug 14-16]") ficam sem data
       pela D-228 (o site tem data);
     - col-1: sobram 52 casos de clube com 2 jogos no dia (1956, 1964 e 1975);
     - chi-copa: a página erra a conta de U. de Chile 1974 (26 pontos; a conta dá 28) e de Iquique 1982 (14; dá 13), e fica
       como a página.
7. **Onde a revisão deve olhar primeiro:** a D-247 (os 12 terceiros que mudaram); os 152 "wo"; a D-257 na ven-copa (2007 e
   2017); a per-1 1986 (Sport Boys 4º e a ordem das fases); as notas da D-259.
8. **Próximo:** esperar a reconferência. Nenhuma liga nova; nada de campeonato novo sem o Guilherme.

## Perguntas ao Guilherme do parecer de 30/12 (placar) — 30/12/2026

1. **per-1 1991-0030 (Unión Minas x FBC Aurora, desempate do rebaixamento):** a RSSSF dá "awd" (peru91:306); a
   Wikipédia es dá o jogo disputado (1-1 em 30/11/1991 no Estadio Nacional, pênaltis 4-2 para o Unión Minas, público,
   árbitro e autores; es_1991:1704-1749). **Resposta (30/12): vale a Wikipédia**, com a nota da RSSSF na observação.

## Recado — parecer de 30/12: a ordem restrita (D-263), os 5 altos, médios e baixos — 30/12/2026

1. **O que foi feito (todos os ids do parecer de 30/12):**
   - **D-263 no `ordem_final` (código comum):**
     - pontos por jogo (`por_jogo`) só quando a edição tem fase de grupos completos de tamanhos diferentes, todos os
       clubes do nível jogaram essa fase e nenhum deixou de jogar uma fase de liga ou de grupos que outro jogou; fora disso,
       os números crus;
     - a disputa do 3º lugar decide o 3º (`fases.terceiro`);
     - a tabela da página vale dentro da fase alcançada (D-74; `ordem_publicada`, só com todos os clubes e os jogos
       batendo): col-2 Tabla de reclasificación (2006, 2007, 2009, 2011, 2013 a 2018, 2020, 2021-II, 2022 e 2024; não
       serve em 2008, 2012, 2019 e 2023, clube diferente, nem em 2021-I, 2025 e 2026, tabela de dois torneios); per-3
       Tabla Acumulada (2025, wiki-es_2025:4596; 2026, wiki-es_2026:4296).
   - **Altos:**
     - RC5-454 (ven-1 2020: o 3º é o Deportivo Lara, pela disputa do 3º lugar);
     - RC5-455 (col-2 2009 Águilas Doradas 3º, wiki-es_2009:1263; 2017 Cúcuta 3º, wiki-es_2017:3438);
     - RC5-456 (ven-3 2011/12 Policía de Lara 3º; a ordem volta à do c91955e24);
     - RC5-461 (bol-2 2024 Universitario de Sucre 3º, pelos pontos crus);
     - RC5-462 (per-3 2026: toda a ordem pela Tabla Acumulada da página, Sporting Cristal (reservas) 3º, Pariacoto 19º;
       per-3 2025 volta a bater com a Tabla Acumulada).
   - **Médios:**
     - RC5-457 (col-2 2007, 2008, 2012, 2022 a 2024; pela reclasificación onde ela serve, senão números crus);
     - RC5-463 (per-3 2010 e 2015 a 2018, chi-2 2019, bol-2 2020, 2022 e 2024: números crus; chi-2 2015/16: quem perdeu a
       final do Apertura e do Clausura acima de quem perdeu a semifinal, a final do torneio vale nível 5,5);
     - RC5-470 (arg-1: a mesma chave; 1976 Nacional segue Huracán 3º, agora pelo motivo certo);
     - RC5-464 (bol-2 2020: entra a ida Fancesa 3-1 Real Tomayapo de 25/11, bol2020:644 e 653, na página da bol-1; a
       junção RSSSF + Wikipédia apagava o jogo com os mesmos clubes e placar da semifinal; agora só é o mesmo jogo com a
       mesma data. A Fancesa fica 3ª pelos pontos crus, 25 x 23. Pela mesma causa a bol-2 2023 ganha 2 jogos: Univ. de
       Beni 2-1 24 de Septiembre, bol2023:1421, e 24 de Septiembre 1-3 Torre Fuerte, bol2023:1457). Com isso o RC5-408
       fecha;
     - RC5-407 (o resto: chi-2 2009-0002, o Copiapó com 30 pontos como a página; chi-3 2008-0378; chi-copa 2010-0008, 0009,
       0010, 2016-0003 e 2019-20-0073 por regra nova no `copa_rsssf`, "A o/w B" passa o B e "X forfeited" dá a vitória ao
       outro, com a uru-copa 2023-0038 junto; per-1 1934-0016, o Tarapacá 5º como a página, e 1934-0028, o Circolo
       desistiu; 1975-0095; 1987-0171).
   - **Baixos:**
     - RC5-458 (ecu-3 2003, 2007, 2022 e 2023: números crus);
     - RC5-459 (causa no `copa_rsssf._autores_da_perna`: os autores vão para a volta quando a ida é 0-0 ou quando só a
       volta fecha a conta; ven-copa 2007-0036, 0050, 2008-0017, 0035, 0037 com os autores na volta, +16 gols; o cabeçalho
       do 2007-0021 saiu; col-1 1999-0379 e 0380, a final, com autores, estádio, público e os pênaltis 4-2);
     - RC5-460 (ven-copa 2012: 2012-0003, 0006, 0014 e 0021 com o dia da Wikipédia es, es_2012:110-236, e a nota, D-245);
     - RC5-465 (`rsssf_sul.nota_em_coluna`: a nota da coluna da direita volta ao jogo que abriu o colchete; chi-1 1998-0097
       a 0099, chi-2 2001-0083/0084 e os dois suspensos com a nota da D-259; efeitos conferidos na página: "result stood"
       em chi-2 2002-0234, 2010-0045 e uru-2 2011-12-0145; ven-2 2007-08-0103 volta a valer; W.O. em uru-3 2000-0040 e
       uru-1 2014-15-0227; datas "[Aug 8]" em per-2 2010-0043 a 0045, arg-3 2006-07-0162/0163 e ven-1 2017-0146);
     - RC5-466 (per-1 1997-0063 em 14/05/1997 com a nota "data incerta (a página: 14/05?)", D-246, peru97:114; os dois
       jogos do Unión Minas em 30/04, 1997-0049 e 0062, que a própria página põe no mesmo dia, peru97:96 e 113, ficam sem
       data com a nota);
     - RC5-467 (chi-copa 1979 a 1983: o grupo das tabelas casa com os jogos; 1983 com Norte e Sul; o mesmo em 1998 e 2000);
     - RC5-468 (chi-copa: Viña del Mar, Valparaíso, Cauquenes, Constitución, Concón, La Unión, Monte Águila, Colina,
       Santiago, Santa Bárbara, Río Bueno; a chi-1 também, Valparaíso 109 jogos, Viña del Mar 161, Yumbel 8);
     - RC5-469 (arg-1 e uru-1 tiram os desempates da campanha pelo `ordena_desempates`; o clube que só jogou desempate sai
       da tabela, uru-1 1997 Progreso; o `ordena_desempates` ignora desempate não terminado; a uru-1 1997 passa a valer pela
       tabela anual da página). **A per-1 foi junto** (1938, 1980, 1991, 1999, 2006 e 2008, item 3);
     - RC5-421 (arg-3: as 9 notas só com o "suspenso em ..."; a punição do Riestra em português).
   - **Achados novos, feitos (ajuste):**
     - arg-1 1968 Metropolitano e 1976 Metropolitano: a página escreve 3 jogos duas vezes (o placar de campo com "awd" e,
       semanas depois, "[awarded]"; arg68:201 e 205, arg76:50/57 e 670/673); fica uma linha por jogo. 1968: Newell's x
       Lanús vira W.O. do Lanús e a tabela da página fecha; 1976: Atlanta 1-0 Estudiantes e Ferro 2-0 Vélez como "awd" com
       o placar de campo na nota;
     - arg-1 1929: 0054, 0135 e 0174 viram W.O. (a tabela da página só fecha assim, arg29:17-70);
     - arg-3 1999-00-0297 W.O. do Deportivo Armenio (arg3-00:373-374); arg-3 1994-95-0184 nota em português;
     - uru-1 1997-0072 Peñarol 0-2 Rampla, jogo dado ao Rampla (uru97:161); uru-copa 2022-0030 W.O. do Universitario Salto;
     - per-1 1991-0030 pela Wikipédia (pergunta acima); per-1 1986: notas de pênaltis em português e 1986-0010 em 25/10
       (Wikipédia es, es_1986:957, D-245);
     - chi-copa: o `_autores_inteiros` não via linha com siglas ("UE-FV 5-0") como jogo: 66 jogos perdem os autores
       copiados do jogo de baixo (65 jogos 0-0 de 1990 a 1996 e o 1994-0065); só o 1992-0063 segue 0-0 com autores, erro
       da página;
     - chi-1 2005-apertura-0174 estádio "San Carlos de Apoquindo"; chi-2 2009-0002 observação sem repetição;
     - col-1 2003-finalizacion-0156: o gol do Emerson Acuña em gols.csv e a nota da arquibancada em português;
     - notas de pênaltis e prorrogação em português: per-1 38, bol-2 62, ven-1 26.
2. **Não é erro:** ven-1 1984-0110: a página dá "match awarded 0-1 loss to both clubs" (venez84:144-146, tabela 163-164);
   sem vencedor, "awd" está certo.
3. **Os terceiros que mudaram (contra o 95cd0159), com o motivo:**
   - ven-1 2020 Caracas FC → Deportivo Lara (RC5-454, disputa do 3º lugar);
   - col-2 2009 Leones FC → Águilas Doradas e 2017 Deportes Quindío → Cúcuta Deportivo (RC5-455, reclasificación);
   - ven-3 2011/12 Caracas FC (reservas) → Policía de Lara (RC5-456);
   - bol-2 2024 Alianza Beni → Universitario de Sucre (RC5-461);
   - per-3 2026 Valle Sagrado FC → Sporting Cristal (reservas) (RC5-462, Tabla Acumulada);
   - bol-2 2020 segue Fancesa, agora pelos pontos crus com a ida que faltava (RC5-464);
   - ficam como a revisão deu por certos: bol-2 2008 Fancesa, bol-3 2015 Arauco Prado, chi-2 2024 Limache, chi-2 2025
     Concepción, arg-1 1976 Nacional Huracán.
4. **Posições abaixo do pódio que mudaram (contra o 95cd0159; edição: número de clubes que mudaram de lugar, motivo):**
   - arg-1: 1927 (4), 1932 Asociación (5), 1986/87 (2): RC5-469; 1976 Nacional (4): RC5-469 e D-263;
   - bol-2: 2020 (2) e 2022 (5): D-263; 2023 (9): D-263 (grupos incompletos) e os 2 jogos que voltaram; 2024 (5): D-263;
     2026 (32): D-263 (os eliminados na 1ª fase não jogaram as mesmas fases);
   - chi-2: 2015/16 (4) e 2019 (2): RC5-463; chi-3: 2004 (12), 2006 (13), 2007 (11): D-263 (grupo incompleto ou fases
     diferentes; ex.: o Cobreloa reservas, só no Clausura, 16 J, 29º → 36º); 2008 (2): RC5-407;
   - col-2: 2006 (2), 2007 (6), 2009 (5), 2017 (2), 2022 (4), 2024 (2): D-74 (reclasificación); 2008 (3), 2012 (3), 2023
     (3): D-263, números crus (a reclasificación não serve);
   - ecu-3: 2003 (3), 2007 (2), 2022 (14), 2023 (6): D-263 (RC5-458);
   - per-1: 1934 (4): RC5-407 e a Final Table (peru34:18); 1987 (3): RC5-407; 1938 (2), 1980 (1), 1999 (1), 2006 (2), 2008
     (2): desempates fora da campanha (quem perdeu o desempate abaixo; Unión Gonzales Prada 1980 e América Cochahuayco
     1999 saem, só jogaram o desempate); 1991 fica como no 95cd0159 (Unión Minas e FBC Aurora fora: só jogaram o
     desempate);
   - per-3: 2010 (3), 2015 (4), 2016 (6), 2017 (6), 2018 (8): D-263; 2025 (11): D-74, volta à Tabla Acumulada;
     2026 (13): D-74;
   - uru-1: 1961 (4) e 1997 (4): RC5-469; uru-2 2011/12 (3): RC5-465 (o 5-0 vale); uru-3 2000 (3): RC5-465 (W.O. do Colón);
   - ven-1 2020 (2): RC5-454; ven-2 2026 (4): D-263 (os grupos de 9 e 8 da fase regular contam como completos pela tabela
     oficial: pontos por jogo nas posições 10 a 14; 5 a 8 como no 95cd0159); ven-3 2007/08 (2): D-263; 2011/12 (29):
     RC5-456.
   - O detalhe clube a clube da parte da ordem está no relatório do agente (posição antes → depois).
5. **partida_id que mudaram de jogo (contra o 95cd0159):**
   - arg-1: 508 trocaram e 3 sumiram, todos pelos jogos escritos duas vezes: 1968 Metropolitano, os ids 0081 a 0245 têm
     os jogos dos antigos 0082 a 0246, e o 0246 sumiu; 1976 Metropolitano, os ids 0011 a 0220 têm os antigos 0012 a 0221,
     o 0221 é o antigo 0222, os ids 0222 a 0353 têm os antigos 0224 a 0355, e o 0354 e o 0355 sumiram. Casar pelos clubes
     e pela data;
   - bol-2: 64 trocaram (2020-0009 a 0043, deslocados uma posição; 2023-0195 a 0223) e 3 novos (2020-0044, 2023-0224 e
     0225);
   - as outras 26 que mudaram: 0 trocados, 0 sumidos, 0 novos.
6. **Commit:** o deste recado (`Parecer de 30/12, América do Sul: ordem restrita D-263, altos, médios e baixos`).
   **Teste de carga:** os 28 pacotes que mudaram passam nos dois testes; a arg-1 segue com as 2 travas aceitas (1937 e 1939).
7. **Competições que mudaram (28):** arg-1, arg-2, arg-3, bol-1, bol-2, chi-1, chi-2, chi-3, chi-copa, col-1, col-2,
   ecu-1, ecu-2, ecu-3, par-1, par-2, par-3, per-1, per-2, per-3, uru-1, uru-2, uru-3, uru-copa, ven-1, ven-2, ven-3,
   ven-copa. **ven-2 e uru-3, que podiam subir pelo 95cd0159, mudaram de novo** (RC5-465 e D-263) e esperam a
   reconferência.
8. **Para a revisão confirmar:**
   - o desempate: a D-263 diz "vitórias, depois saldo" (o critério do Brasil); aqui ficou o oficial das ligas (saldo,
     depois gols pró);
   - edições que voltaram à ordem crua pela regra restrita: chi-3 2004, 2006 e 2007, bol-2 2023, parte da bol-2 2026,
     parte da ecu-3 2007 e ven-3 2007/08;
   - ven-2 2026: os grupos de 9 e 8 contam como completos (pontos por jogo nas posições 10 a 14);
   - per-1 1991: o FBC Aurora sai da tabela (só jogou o desempate) e com ele a marca de rebaixado que a Wikipédia es dá;
     voltar como exceção é decisão do Guilherme;
   - per-1 1997: os dois jogos do Unión Minas que a página põe em 30/04 ficam sem data, com a nota;
   - o conserto a mais da chi-copa (`_autores_inteiros`, 66 jogos);
   - ven-2 2007-08-0102 (Minervén awd América; a nota diz "annulled, América withdrew"): fica "awd" ou vira "n/p"?
   - o `copa_rsssf` grava "wo_m"/"wo_v" quando o vencedor vem de "awarded to X" (uru-copa 3, ven-copa 11, col-copa 1);
     o painel entende esses códigos;
   - o `rsssf_sul.oficial` lê "awarded X-Y to Z" na ordem mandante-visitante (só o uru-1 1997-0072 tem esse texto,
     corrigido local);
   - a chi-copa guarda as duas cópias das tabelas que a RSSSF repete (agora com o mesmo grupo);
   - para o agente 2: a bra-copa-do-brasil tem 95 jogos 0-0 com texto de autores (não é do meu código; pode ser o mesmo
     caso do RC5-459).
9. **Abertos antigos com o motivo da revisão:** CH-028, CHI2-013, CHI2-022, PER3-011, VEN2-012, VEN2-018, VEN2-020,
   BOL2-003, BOL2-010, BOL2-021, BOL3-006, PAR2-020, PAR3-006, CO-016 (agente 1), CO-020, CO-022, EC-017, ECU2-006 e
   ARG2-012. O RC5-408 fecha com o RC5-464.
10. **Próximo:** esperar a reconferência. Nenhuma liga nova; nada de campeonato novo sem o Guilherme.

## Recado — recado da revisão de 30/12 (3º): pódios do item 1, D-267, D-268/D-292 e os achados RC5-494 a 504 — 30/12/2026

1. **O que foi feito:**
   - **Item 1 (muda pódio):**
     - RC5-474 (alto, arg-2 1932): o 1932-0033 "25 de Mayo wp-lp Sportsman [annulled]" passa de "wo" a "n/p" (CORRIGE
       arg2-32:181, como os outros 13 "[annulled]" da página): 3º Sportivo Acassuso (24 J, 34), 4º 25 de Mayo (25 J, 33),
       como a Table da página (a página dá 52:34 ao 25 de Mayo; o pacote 52:33, diferença que já existia);
     - RC5-475 (alto): desempate pela média de gols (RC5-498, abaixo): arg-1 1919 Amateurs 3º Atlanta, River 4º (o 3º da
       lista da Wikipédia no `podio_oficial` não desfaz mais o empate que a página resolve); arg-2 1959 3º Unión, All Boys
       4º, pela ordem da tabela da página (arg2-59:558; os jogos dão 63:50 ao Unión e a página 63:48, então a média
       sozinha não resolve);
     - RC5-476 + D-267 (per-1 1931 e 1933): a ordem segue a tabela oficial da RSSSF, que soma o bônus da liga de reservas
       (`ORDEM_DA_PAGINA` peru31:18 e peru33:22; o bônus lido do texto da página): 3º Alianza Frigorífico (1931) e
       Ciclista Lima (1933); 1931 bate inteira com a página, com Universitario -1 e Ciclista Lima -1 (nota 2: "deducted 1
       point because of walk-over defeats"); 1932 e 1934 já estavam na ordem da página e ganham só a nota. **O bônus não
       entrou em `ajuste_pontos`:** ele é fracionário (6,75; 5,50...) e o banco guarda pontos e ajuste como inteiro
       (`carregar_pacotes.num` faz `int()`); ficou na observação de cada clube, com o valor e o total da tabela oficial. É
       o mesmo caso do CO-016 (agente 1);
     - RC5-477 (arg-2 1971): 7º Almirante Brown, 8º Deportivo Morón, pela ordem da página (arg2-71:25 e 463).
   - **Regras comuns:**
     - D-268 e D-292 (`ordem_final._fases_comuns`): entre os do mesmo nível que não jogaram as mesmas fases, contam só as
       fases que todos jogaram (a última fase de liga em comum; sem ela, os mata-matas em comum), e só quando as fases que
       nem todos jogaram ficam abaixo das que contam (Repescagem antes das oitavas). Sem essa trava a regra pegava os
       playoffs de outro torneio do ano (Apertura e Clausura da ven-1 e da par-1) e mudava 9 terceiros sem prova.
       RC5-504: per-3 2015 a 2018 (2017: 9º Alfonso Ugarte, 10º Aguas Verdes, 11º Juan Aurich Pastor, 12º Laure Sur, 13º
       Sport La Vid, 14º Carlos Stein); efeito também na bol-2 2024 (8 posições, eliminados nas oitavas e quartas, uns com
       o Mata-mata departamental e outros não). ven-3 2011/12 fica como está (D-291);
     - RC5-498 (desempate configurável, `fases.desempate = "media"`): arg-1 só nas edições em que a página fala em goal
       average (1919 Asociación, arg19:41 e 236; 1919 Amateurs, arg19:346 e 531; 1950, arg50:45; 1953, arg53:36-38); a
       arghist diz "1891-1955 Goal Average", mas as tabelas de 1924 Amateurs e 1927 desempatam pelo saldo, então o
       intervalo não foi aplicado inteiro. arg-2: 1931, 1933, 1939, 1940, 1944, 1949, 1959, 1960 e 1964 (as páginas cuja
       tabela desempata pela média em todos os pares); 1930, 1935, 1936, 1937, 1947 e 1965 ficam no saldo;
     - RC5-499 (`rsssf_sul`: "abd" abre nota; continuação com placar fecha o colchete; "{" no lugar de "["; "]]"; "[May ?]"
       não é autor; arg-3 sem colchete duplo): os 9 jogos do achado conferidos; de graça, ~15 notas cortadas ficaram
       inteiras, 4 estádios limpos, e 21 jogos dados fora de campo da arg-1 perderam a nota falsa "jogo repetido". Duas
       datas mudaram porque a linha de data deixou de ser lida como autor: arg-2 2009-10-0361 12/05 (ESPN) → 11/05/2010
       (RSSSF "[May 11]"); arg-3 2006-07-0066 05/09 → 27/09/2006 ("[Sep 27]");
     - RC5-500: chi-2 2009-0002 "awd" 0-3, com o 2-0 de campo na observação (o Copiapó fica 27-54, como a página); uru-3
       2000-0040 W.O. do Colón com o placar de campo 0-2 contado na classificação (o Platense 18 gols pró; o Colón 10
       contra na 1ª fase, como a página); uru-1 2014-15-0227 já vinha da tabela da página (35-43).
   - **Achados (baixos):**
     - RC5-494 (bol-2 2026): o "Quadrangular departamental" vira nível 1 (as fases de cima sobem um nível): quem chegou a
       ele fica acima dos eliminados na Primeira fase; 20 posições (Deportivo Kivón 41º → 33º; ele foi 4º no Beni com 3
       pts e saldo -22, por isso fica acima dos outros 4ºs com menos pontos);
     - RC5-495 (ven-2 2007/08-0102 Minervén x América FC): "n/p", não conta (venez08:1470; a tabela do Clausura
       venez08:1448 agora fecha); o Minervén segue vice (31 J, 48 pts);
     - RC5-496 (ven-copa 2014-0007): "wo_v", vitória do Ureña SC (venez2015:626 e 644), local na ven-copa;
     - RC5-497 (per-3 2025 e 2026): os 48 jogos das Liguillas de cada ano nos grupos A a D (e os 46 jogos de 2026 sem grupo
       da 1ª fase, pelo grupo dos adversários); a ordem dentro da fase alcançada é a posição publicada no grupo (com o
       bônus da 1ª fase) e depois a Tabla Acumulada (`posicao_no_grupo`, só na per-3 e só quando há Tabla Acumulada); o 3º
       não muda (Universitario B 2025, Sporting Cristal B 2026). A tabela do grupo C de 2026 segue sem fechar com os jogos
       (gols do ASA e do Ucrania);
     - RC5-501 (per-1 1934): Circolo Sportivo Italiano com 4 pts e `ajuste_pontos` -5, com a nota ("Circolo gaining 0
       pts"); segue 9º;
     - RC5-502 (chi-1): 2005-clausura-0178, 2006-apertura-0065, 0071, 0089, 0126 e 2006-clausura-0033 sem estádio nem
       cidade, com a nota "a ESPN dá o estádio X (cidade), fora do Chile"; a RSSSF não dá estádio (chile05:1189; chile06:240,
       253, 305, 408, 795);
     - RC5-503 (chi-3 2008): os grupos do rebaixamento pela tabela da página (Repechaje, Repechaje Norte e os Relegation
       Groups 1 a 4, chile08:3240-3389). **A ordem não muda e não é erro:** os grupos da 1ª fase têm tamanhos diferentes
       (14 e 8), é o caso da D-247 pela D-263, e pelos pontos por jogo o Peñalolén (43/27 = 1,593) fica acima do Mejillones
       (49/31 = 1,581); o 95cd0159e já tinha esta ordem. Só com a 1ª fase (21 J cada) o Mejillones ficaria acima: decisão
       de regra para a revisão.
   - **D-291:** nada a fazer (ven-3 2011/12 fica com o Policía de Lara 3º). **D-293:** arg-1 e arg-2 sobem pelo
     d7c683376; os 3 pódios do item 1 vêm neste commit.
2. **Os terceiros que mudaram (contra o d7c683376), com o motivo:**
   - arg-1 1919 Amateurs River Plate → Atlanta (RC5-475, média de gols);
   - arg-2 1932 25 de Mayo → Sportivo Acassuso (RC5-474, jogo anulado);
   - arg-2 1959 All Boys → Unión (RC5-475, tabela da página);
   - per-1 1931 Atlético Chalaco → Alianza Frigorífico e 1933 Mariscal Sucre → Ciclista Lima (RC5-476, D-267).
3. **Posições abaixo do pódio que mudaram (edição: número de clubes, motivo):**
   - arg-1 1919 Amateurs (2: RC5-475);
   - arg-2 1931, 1933, 1940, 1949 (2 cada: RC5-498, média de gols, conferem com a tabela da página); 1959 (7: RC5-475,
     5º a 10º pela página); 1932 (2: RC5-474); 1971 (2: RC5-477);
   - bol-2 2024 (8: D-268/D-292); 2026 (20: RC5-494);
   - per-1 1931 (7) e 1933 (3): D-267;
   - per-3 2015 (8), 2016 (8), 2017 (7), 2018 (11): D-292 (RC5-504); 2025 (6) e 2026 (8): RC5-497.
4. **partida_id:** nenhum trocou de jogo, sumiu ou é novo em nenhuma das 53 competições.
5. **Commit:** o deste recado (`Recado de 30/12 (3º), América do Sul: pódios, D-267, D-268/D-292, RC5-494 a 504`).
   **Teste de carga:** os 14 pacotes que mudaram passam nos dois testes; a arg-1 segue com as 2 travas aceitas.
6. **Competições que mudaram (14):** arg-1, arg-2, arg-3, bol-2, chi-1, chi-2, chi-3, chi-copa, per-1, per-3, uru-3, ven-2,
   ven-3, ven-copa.
7. **Para a revisão confirmar ou decidir:**
   - D-267: o bônus fracionário ficou na observação (não em `ajuste_pontos`); gravá-lo pede o carregador aceitar
     fração (agente 1, como no CO-016);
   - gols de campo nos jogos dados fora de campo em que a página diz que os gols ficam ("goal records unchanged", "goals
     stood"): gravar o placar de campo na linha "wo" contraria a D-229 (~25 jogos na uru-1, uru-2 e uru-3, entre eles o
     uru-1 2014-15-0227); por ora a classificação segue a tabela da página e a linha fica como a D-229 manda;
   - média de gols na Argentina: estender a arg-1 1891-1955 inteira (arghist), 1956-1966 (a média como 2º critério) e
     1967-1970 (gols pró)? Não apliquei sem a tabela da temporada como prova;
   - D-74 na arg-2: usar a ordem da página nas edições em que ela só difere nos gols (ex.: 1960)?
   - as 2 datas do RC5-499 (arg-2 2009-10-0361 11/05/2010 e arg-3 2006-07-0066 27/09/2006, pela RSSSF);
   - bol-2 2024: a D-268/D-292 mexeu em 8 posições (fora do caso citado);
   - chi-3 2008: pontos por jogo da campanha toda (como está) ou só da 1ª fase?
8. **Abertos antigos com o motivo da revisão:** CH-028, CHI2-013, CHI2-022, PER3-011, VEN2-012, VEN2-018, VEN2-020,
   BOL2-003, BOL2-010, BOL2-021, BOL3-006, PAR2-020, PAR3-006, CO-016 (agente 1), CO-020, CO-022, EC-017, ECU2-006 e
   ARG2-012.
9. **Próximo:** esperar a reconferência. Nenhuma liga nova; nada de campeonato novo sem o Guilherme.

## Recado — recado da revisão de 30/12 (4º): RC5-564 (nomes de clube da ven-3 e da ven-copa) — 30/12/2026

1. **Feito, RC5-564:** um nome só nos dois pacotes (clubes.csv, partidas, classificação, gols e tabelas), pela grafia da
   fonte; os dois nomes já estavam no banco, então a carga não cria cadastro novo e apaga os que ficam sem uso (1 na ven-3
   e 3 na ven-copa: devem ser o 12401, 8670, 8686 e 8691):
   - **Cenfemaca FC** (fica o 8674): RSSSF "CENFEMACA FC" em 2007 nos dois ("CENFEMECA" só em 2005); Wikipédia es
     "Cenfemaca Fútbol Club", de Santa Bárbara del Zulia;
   - **Atlético Córdoba (Venezuela)** (fica o 12383): Wikipédia es "Atlético Córdoba (Venezuela)", de Santa Ana del
     Táchira; RSSSF "Atl. Córdova" em 2008 e "Atl. Córdoba FC" em 2009; o "(Venezuela)" separa do Atlético Córdoba de Lima;
   - **Pacairigua SC** (fica o 12468): Wikipédia es "Pacairigua Sport Club", de Guatire;
   - **Marineros de Margarita** (fica o 12460): Wikipédia es "Marineros de Margarita", de Porlamar; a copa 2008 dá
     "Marineros de Margarita FC".
   Na ven-copa, Cenfemaca, Córdoba e Marineros ganharam a cidade e o estado que a ven-3 já tinha.
2. **Não unificados (clubes diferentes):** Orinoco SC (Ciudad Bolívar) x Orinoco FC (Puerto Ordaz), com artigos separados
   na Wikipédia es; Deportivo La Fría (RSSSF 2004/05 e 2005/06) x Atlético La Fría ("Fundado en 2011", sem nome anterior).
3. **Mudou:** ven-3 (38 jogos do Cenfemaca; 2 linhas de classificação; 3 de tabelas) e ven-copa (7 jogos: 4 Pacairigua SC, 2
   Córdoba, 1 Marineros; 4 linhas de classificação; 1 de gols; 1 de tabelas). Campeão, vice, posições, situação e
   partida_id iguais ao 76d1f5d49 (nenhum id trocou, sumiu ou é novo).
4. **Teste de carga:** ven-3 e ven-copa passam nos dois testes, com 0 clubes novos.
5. **Commit:** o deste recado (`RC5-564: um nome só para 4 clubes na ven-3 e na ven-copa`).

## Recado — recado da revisão de 02/01/2027: RC5-498 (resto), 589 a 592, BOL2-003, CH-028 e D-295 — 02/01/2027

1. **O que foi feito:**
   - **RC5-498 (o resto), ordem da página nos empates (D-74, só quando jogos e pontos batem com a página):**
     - arg-2 1941 (Argentinos Juniors 14º, Quilmes 15º; arg2-41:33-34), 1955 (Quilmes 8º, Nueva Chicago 9º, Temperley 10º,
       Sarmiento 11º; arg2-55:23-26), 1960 (Deportivo Morón 4º, Quilmes 5º; Central Córdoba 14º, El Porvenir 15º,
       Sarmiento 16º; arg2-60:19-31) e 1962 (All Boys 12º, segue rebaixado pelo "worst average", Lanús 13º; arg2-62:31-32),
       pelo `ORDEM_DA_PAGINA`;
     - **não aplicado, arg-2 1965:** os pontos não batem em dois clubes (Deportivo Italiano 12-9-23 33 pts na página,
       arg2-65:32, e 11-10-23 32 no pacote; Central Córdoba 13-8-23 24, :35, e 13-9-22 25 com ajuste -10). Opções: A) ordem
       da página só dentro dos blocos empatados que batem (inverte Defensores de Belgrano x Sarmiento, 43 pts, e Sportivo
       Dock Sud x El Porvenir; pede código novo); B) fica como está;
     - **não aplicado, arg-1 1930:** os pontos não batem em dois clubes (Sportivo Buenos Aires 18-5-12 41 na página e 17-6-12
       40 no pacote; Argentino del Sud 1-2-32 4 e 1-3-31 5; arg30:18-59); só o par 25/26 bate (Defensores x El Porvenir, 28
       pts, arg30:47-48), e inverteria se liberado;
     - **não é erro, arg-1 1959:** a tabela do topo (arg59:10-30) troca os números de 8/9 e 13/14, mas a Table final
       (arg59:394-411) dá 8 Huracán, 9 Boca, 13 Gimnasia, 14 Argentinos, como o pacote, pelo critério da página
       (arg59:425-436, Art. 118.c, pontos contra os empatados: Huracán 6 x Boca 4, Gimnasia 7 x Argentinos 5).
   - **RC5-589 (arg-2 2009-10-0361 Atlético Rafaela x CAI):** 11/05/2010 sem hora, com a nota "a ESPN dá 12/05/2010, 15:30;
     fica a data da RSSSF (11/05/2010), sem a hora".
   - **RC5-590 (ordem da página nos empates, D-74):** uru-1 1965 Rampla Juniors 6º, Danubio 7º (uru65:153); chi-1 1964
     Palestino 16º, San Luis de Quillota 17º (chile64:411); chi-2 1960 Trasandino 5º, Unión La Calera 6º (chile60:607);
     chi-2 1967 Iberia 13º, Deportes Ovalle 14º, segue rebaixado (chile67:691, "Ovalle were relegated on goal average"). Na
     chi-2 1967 a tabela inteira não serve (a RSSSF põe Colchagua x Antofagasta duas vezes, rodadas 23 e 25), então a ordem
     da página vale só entre clubes seguidos com os mesmos J e pontos (`empates_da_pagina`, local).
   - **RC5-591 (per-3 2025 e 2026):** fases.csv na ordem das datas (Primeira fase, Liguillas, Quartas, Semifinal, Final e o
     Desempate do acesso em 2025); a fase alcançada e a classificação não mudam; o formato da edição diz "4 grupos + 4
     grupos + mata-mata (+ desempate)".
   - **RC5-592 (per-1 1931, 1933 e 1934):** J, V, E, D e gols da classificação pela Final Table, com nota dos números dos
     jogos em cada clube que muda (`NUMEROS_DA_PAGINA`); as posições já seguiam a página. 1931: 4 clubes com 1 gol de
     diferença sem explicação na página (nota); 1933: Sport Progreso e Circolo com 9 J e o 1-1 de campo do "W.O. per both",
     e o ajuste -1 de cada um que a página dá ("walkover -1 pt"; o jogo segue "awd" sem gols); 1934: os gols de campo dos
     W.O. 1934-0009 (2-2) e 0032 (1-1) na classificação (Universitario 14-8, Sporting Tabaco 13-14, Ciclista Lima 6-20); os
     jogos "wo" seguem sem gols (D-229). O bônus fracionário segue na observação (D-308).
   - **BOL2-003 (bol-2 2023):** Huayna Potosí Palcoco com ajuste -3 e nota (8 J 0-0-8 7-42, -3 pts; segue 40º, último). A
     página escreve "-2 [-3]", mas 0 - 3 dá -3 (o -2 é a conta da Wikipédia es, 0-1-7, 1 ponto, sem punição); ficou a marca
     da página. Os outros casos do BOL2-003 seguem abertos (ex.: 2024 grupo 9A 3-1-2 com 11 pts, sem nota).
   - **CH-028 (chi-1):** o ogol, baixado de novo em 02/01 com pausa, devolve as páginas certas, mas vazias (1952, 1953, 1957,
     1959, 1967, 1969 p2, 1970); ceroacero.es deu 403; 1964, 1971, 1977 e 1982 já estavam completos. Fonte nova:
     **solofutbol.cl** (cópia do Wayback Machine; só a data entra, em jogo sem data; mando e placar ficam da RSSSF): **791
     datas** (1967 306/306; 1969 de 9 para 159/325, faltam 162 da 2ª fase Nacional, fora do Wayback, 2 do desempate e 2 da
     rodada 10; 1970 335/339, 4 com data errada no site). **1951-1957 e 1959 fecham "sem-prova" (D-266)**, fontes tentadas:
     ogol (calendário vazio); RSSSF chile5x (sem data); Wikipédia es (só a final ou o desempate); solofutbol (só a tabela
     cruzada); arpa.udp.cl, La Nación (escaneado, um dia por arquivo); Revista Estadio, memoriachilena (escaneada).
   - **D-295:** o docstring de `ordem_final._fases_comuns` diz "só quando há isento" (sem mudar o comportamento).
2. **Títulos, terceiros e rebaixados:** nenhum campeão, vice, terceiro ou rebaixado mudou (contra o 29166d9b6). Posições
   que mudaram: arg-2 1941 (2), 1955 (4), 1960 (5), 1962 (2); uru-1 1965 (2); chi-1 1964 (2); chi-2 1960 (2) e 1967 (2).
3. **partida_id:** nenhum trocou de jogo, sumiu ou é novo.
4. **Achados novos, não mexidos (para a revisão):**
   - chi-1 1970: a final de 27/01/1971 (Colo Colo 2-1 Unión Española) está na chile70 ("- 1-71") e no solofutbol, mas não
     no pacote (o campeão já é o Colo Colo);
   - chi-1: placares diferentes entre a RSSSF e o solofutbol (fica a RSSSF): 1969 Magallanes x U. Católica rodada 8 (0-1 x
     3-1), 1970 Temuco x Everton rodada 11 (0-3 x 2-3), 1970 Wanderers x Temuco rodada 16 (2-1 x 1-1); 1967: 52 jogos com
     o mando trocado no site (fica o da RSSSF);
   - chi-2 1967: a RSSSF põe Colchagua x Antofagasta duas vezes (rodadas 23 e 25).
5. **Commit:** o deste recado (`Recado de 02/01, América do Sul: RC5-498, 589 a 592, BOL2-003, CH-028, D-295`).
   **Teste de carga:** arg-1, arg-2, uru-1, chi-1, chi-2, per-1, per-3 e bol-2 passam nos dois testes; a arg-1 segue com as
   2 travas aceitas.
6. **Competições que mudaram (7):** arg-2, bol-2, chi-1, chi-2, per-1, per-3, uru-1.
7. **Abertos:** RC5-498 (arg-2 1965 e arg-1 1930, acima), BOL2-003 (o resto), CO-016 (agente 1), CO-020, CO-022, EC-017,
   ARG2-012, ECU2-006, PAR2-020, VEN2-012, VEN2-018, VEN2-020, BOL2-010, BOL2-021, PAR3-006, CHI2-013, CHI2-022, PER3-011,
   BOL3-006. CH-028 fecha: feito em 1967, 1969 e 1970 e "sem-prova" em 1951-1957 e 1959.
8. **Próximo:** esperar a reconferência. Campeonato novo só com a ordem do Guilherme.

## Recado — recado da revisão de 02/01/2027 (2º): RC5-498 (arg-2 1965), 618 a 622 — 02/01/2027

1. **O que foi feito:**
   - **RC5-498 (arg-2 1965), opção A:** a ordem da página só nos blocos empatados que batem (`EMPATES_DA_PAGINA`, igual ao
     da chi-2): Defensores de Belgrano 14º, Sarmiento 15º (43 pts, arg2-65:28-29); El Porvenir 18º, Sportivo Dock Sud 19º
     (33 pts, arg2-65:33-34). Deportivo Italiano e Central Córdoba ficam como estavam.
   - **RC5-621 (arg-1 1930-0257):** Argentino del Sud x Sportivo Buenos Aires vira W.O. do Sportivo BA (CORRIGE arg30:622,
     placar de campo 0-0 na observação; Table arg30:33 e 59). A tabela de 1930 fecha com os jogos e passa a ser a
     classificação (as 36 linhas batem com arg30:22-59): Defensores de Belgrano 25º, El Porvenir 26º; Sportivo BA 18-5-12
     41 (segue 11º); Argentino del Sud 1-2-32 4 (segue 36º). **Efeito nos rebaixados:** Honor y Patria (35º) e Argentino
     del Sud (36º) passam a "rebaixado", pelo "[Relegated]" da própria Table (arg30:58-59), a mesma regra de 1916 a 1918.
   - **RC5-618 (chi-1 1970):** entra a final de 27/01/1971, Colo Colo 2-1 Unión Española, como **1970-0340** (o último id
     da edição; nenhum outro renumerado), pela troca do `"  - 1-71 Colo Colo"` no CONSERTA_TEXTO (chile70:667); a data
     confere com o ogol (jogo 7416012) e o solofutbol (1970_liguilla_final:84). O Colo Colo segue campeão, a Unión
     Española vice.
   - **RC5-619 (chi-1 1967, 1969 e 1970):** **244 jogos** com o mando e os gols trocados, pelo solofutbol, mesmo id e a
     nota "mando pelo solofutbol.cl; a RSSSF dá ao contrário": 52 em 1967, 108 em 1969, 84 em 1970 (o 84º é o 1970-0053,
     ligado ao solofutbol mas sem data). A classificação não muda. **Leitura para confirmar:** 2 jogos da liguilla de 1969
     ficam com o mando da RSSSF, porque o ogol concorda com ela (1969-0316 Unión Española 2-2 Rangers e 1969-0317 Unión
     Española 0-2 Temuco); nos outros 6 da liguilla em que o mando difere, o ogol confirma o solofutbol.
   - **RC5-620 (chi-2 1967):** o 1967-0173 passa a Colchagua 1-1 Deportes Concepción (chile67:676). A Final Table fecha e
     vira a classificação (Concepción 26 J 42; Antofagasta 26 J 28); nenhuma posição muda. O `empates_da_pagina` de 1967
     deixou de ser preciso.
   - **RC5-622 (chi-1):** (a) 1970-0246 Temuco 2-3 Everton, com nota (fecha a tabela da página e a chilehist 24:21); (b)
     1970 Wanderers 2-1 Temuco fica a RSSSF; (c) 1969-0029 Magallanes x U. Católica fica sem data, com nota: a linha 92 do
     solofutbol (U. Católica 1-3 Magallanes, 04/06) não é o mesmo jogo (outro placar, 6 semanas depois da rodada, o par
     aparece 3 vezes no site; lista `NAO_E_O_MESMO`); (d) 1970 Nacional A: nenhum jogo errado; a chilehist (Sector A) dá
     Audax 6-4-8 e U. Católica 35:27, como os jogos, e a RSSSF e o solofutbol dão os mesmos placares nos 18 jogos do
     Audax: o erro é das duas tabelas da página (chile70:293 e 570). Sobra na Serie B de 1970 (fora do pedido): Everton
     33:21 nos jogos e 34:22 na tabela, Magallanes 28:29 e 29:30; caberia um 2-2 no Magallanes 1-1 Everton de 26/08, mas
     as duas fontes dão 1-1: sem prova, anotado.
2. **Títulos e terceiros:** nenhum campeão, vice ou terceiro mudou (contra o bcba5894e). **Rebaixados:** arg-1 1930 Honor y
   Patria e Argentino del Sud passam a "rebaixado" (RC5-621, acima). **Posições que mudaram:** arg-2 1965 (4) e arg-1 1930
   (2).
3. **partida_id:** nenhum trocou de jogo nem sumiu. Novo: chi-1 1970-0340. Mesmo jogo com o mando invertido: 244 na chi-1
   (RC5-619). Outras mudanças no mesmo jogo: chi-2 1967-0173 (o visitante, RC5-620), chi-1 1970-0246 (placar) e 1969-0029
   (sem data).
4. **Commit:** o deste recado (`Recado de 02/01 (2º), América do Sul: RC5-498, 618 a 622`).
   **Teste de carga:** arg-1, arg-2, chi-1 e chi-2 passam nos dois testes; a arg-1 segue com as 2 travas aceitas.
5. **Competições que mudaram (4):** arg-1, arg-2, chi-1, chi-2.
6. **Abertos:** BOL2-003 (só a 2024 grupo 9A, sem 3ª fonte), CO-016 (agente 1), CO-020, CO-022, EC-017, ARG2-012, ECU2-006,
   PAR2-020, VEN2-012, VEN2-018, VEN2-020, BOL2-010, BOL2-021, PAR3-006, CHI2-013, CHI2-022, PER3-011, BOL3-006.
7. **Próximo:** esperar a reconferência. Campeonato novo só com a ordem do Guilherme.

## Recado — recado da revisão de 02/01/2027 (3º): RC5-623 — 02/01/2027

1. **Feito, RC5-623 (chi-1 1970):** 1970-0197 volta a Unión La Calera 1-2 Audax Italiano e 1970-0223 a Audax Italiano 0-2
   Deportes Concepción, o mando da RSSSF, com a nota (o estádio da linha do solofutbol é a casa do visitante). **Regra no
   código** (`coleta/chi-1/solofutbol.py`: `ESTADIOS`, a cidade dos 18 estádios que o site usa, e `casa_do_2o()`): o mando
   não é trocado quando o estádio da linha fica na cidade do 2º clube e não na do 1º; o clássico de Santiago (estádio da
   cidade dos dois) não barra; estádio que, na mesma parte do site, recebe jogo sem nenhum clube da cidade dele é campo
   neutro e não conta (as liguillas finais de 1969 e 1970 no Nacional: 1970-0333 e 0338 seguem trocados). Corrigidas 5
   grafias de estádio do site. Nos 244: 156 na cidade do novo mandante, 82 em estádio da cidade dos dois, 2 em campo de
   nenhum (1969-0313 e 0314, liguilla), 4 na cidade só do 2º (os 2 do achado e os 2 da liguilla de 1970, neutra). **Agora
   são 242 trocados**; nenhum outro deixa de ser trocado.
2. **Mudou:** só 2 linhas do partidas.csv da chi-1 (mesmo id); classificação, edições, gols e conferência iguais ao
   ec0e20cab. Nenhum campeão, vice, terceiro ou rebaixado mudou; nenhum partida_id trocou de jogo, sumiu ou é novo; os casos
   de clube com 2 jogos no dia seguem os mesmos (nenhum novo).
3. **Achado, não mexido:** 1967-0162 Unión Española 4-2 Deportes Temuco: a RSSSF e o solofutbol põem a Unión Española
   primeiro, mas a linha do site diz que o jogo foi em Temuco (solofutbol 1967_partidos:379). A regra só barra troca, e
   esse jogo não era trocado.
4. **Teste de carga:** chi-1 passa nos dois testes.
5. **Commit:** o deste recado (`RC5-623: chi-1 1970, mando da RSSSF quando o estádio é a casa do visitante`).

## Recado — recado da revisão de 02/01/2027 (4º): RC5-624 — 02/01/2027

1. **Feito, RC5-624 (chi-1 1967-0162):** 3ª fonte: revista Estadio nº 1264 (1º/09/1967), memoriachilena MC0068713.pdf,
   página 465, "Para la historia", 2ª rodada, 1ª data (26 e 27/08): "Estadio Municipal de Temuco. Público: 5.783 ...
   U. ESPAÑOLA (4) ... GREEN CROSS TEMUCO (2)" (a revista põe o vencedor primeiro em todas as fichas; o mando sai do
   estádio); o texto da página ficou em data/coleta/chi-1/estadio/MC0068713_p465.txt. O jogo passa a **Deportes Temuco 2-4
   Unión Española**, mesmo id, estádio Estadio Municipal de Temuco, cidade Temuco, com a nota "mando pelo solofutbol.cl
   (estádio da linha: Temuco) e pela revista Estadio nº 1264; a RSSSF e a ordem da linha do solofutbol.cl dão ao
   contrário". O solofutbol reforça: a 1ª rodada (09/04/1967, Unión Española 1-2 Green Cross) foi no Nacional. Código:
   `MANDO_DO_2O` no solofutbol.py (a linha, o estádio e a prova). Fontes que não serviram: ogol (o calendário de 1967 não
   tem jogos); La Nación de 28 e 29/08/1967 (culturadigital.udp.cl deu 404).
2. **Mudou:** só a linha 1967-0162 do partidas.csv da chi-1; classificação, edições, fases, gols e conferência iguais ao
   5916145f8. Nenhum campeão, vice, terceiro ou rebaixado mudou; nenhum partida_id trocou de jogo, sumiu ou é novo. Nos três
   anos do solofutbol, esta é a única linha com o estádio na cidade do 2º clube sem troca de mando (as outras duas são as
   do RC5-623).
3. **Teste de carga:** chi-1 passa nos dois testes.
4. **Commit:** o deste recado (`RC5-624: chi-1 1967-0162 em Temuco, pela revista Estadio`).
