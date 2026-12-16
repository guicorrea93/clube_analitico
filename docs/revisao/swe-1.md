# Revisão: Campeonato Sueco (`swe-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo SWE1. Achados com o prefixo `SWE1` (19: 1 alto, 10 médios, 5 baixos e 3
`nao-e-erro`). Pacote do commit 78b3208c ("Coleta Europa: Campeonato Sueco (swe-1), 1896 a 2026"). A swe-1 está no banco
local (igual ao pacote) e **não está no site** (https://clubeanalitico.pages.dev/dados/swe-1.js devolve a página inicial;
não há painel/dados/swe-1.js).

**Resumo.** Os 126 campeões e os 126 vices batem com as Wikipédias en e sv, e os 219 rebaixados batem com a sv. Os placares
estão muito bem: 7.666 jogos iguais ao transfermarkt e 16.434 de 16.476 células iguais à matriz sv. Os erros estão nas
fases: as semifinais de 1919 da copa viraram quartas (alto), a Mästerskapsserien de 1991-1992 não segue a D-74, 4 placares do
play-off vêm errados do ogol e a ordem de 1984 não segue a D-02. Há ainda 84 datas do ogol desmentidas por duas fontes, o
3-0 de 2004 dado pela federação e dois clubes da copa com a identidade errada.

## Pacote, banco e site
- Números da ficha conferidos com os CSVs: 132 edições, 17.507 jogos, 54.688 gols, 12.053 gols com autor (11.967 da ESPN e
  86 da copa na sv; o recado diz "11.967 com autor"), 14.876 cartões, 170 clubes, 116 linhas de artilheiro.
- Banco local (`revisao/SWE1/pacote_banco.py`, saída em `pacote_banco.txt`): as 132 edições, os 17.507 jogos (data, clubes e
  placar), as 1.993 linhas da classificação, os gols, os cartões, os artilheiros e os 170 clubes são iguais ao pacote. O país
  é SWE (Suécia, UEFA), e as 6 edições não oficiais estão com `oficial` = 0. Nenhum nome colide com clube de outro país.
- Site: a liga não está lá (pela regra de 16/12, só entra depois desta revisão e do conserto do alto).
- Varredura adaptada ao pacote (`revisao/SWE1/varredura_pacote.py`, saída em `varredura.txt`), com estes avisos:
  - "mesmo mando repetido": 1957/58 (turno triplo, normal), replays da copa e a final de 1989 (melhor de três, normal);
  - "pontos fora de ordem": nas copas é a ordem por fase (normal); em 1983-1989 é o play-off; em 1943/44 é o SWE1-007;
  - "clube 2 jogos no mesmo dia": 1901 AIK e 1905 IFK Sala, que a coleta já explica;
  - "data fora do ano": a final de 1924, jogada em 14/06/1925 (certa: "Not decided until the spring 1925", en);
  - "na classificação sem jogar": 1933/34 Malmö FF (SWE1-014).
- RC5-129 (cabeçalho de dois dias "[Apr 4,5]" ignorado) está herdado em `datas_rsssf()` de `coleta/swe-1/importar.py`. Não
  muda nenhum dado (a data da RSSSF só corrige o ano do ogol), mas infla as contagens do relatório (1998: "112 datas
  diferentes") e levou a coleta a ficar com o ogol nas datas erradas (SWE1-008).
- RC5-130 ("Giornata zero"): não se aplica. Não há rodada de abertura nem jogo repetido na swe-1.

## A. Edições e títulos
- 126 campeões e 126 vices contra a Wikipédia en "List of Swedish football champions" (campeão e vice) e a Wikipédia sv
  "Svenska mästare i fotboll" (campeão): todos iguais (SWE1-017, `nao-e-erro`). De 1982 a 1990 o vice é o finalista do
  play-off e em 1991 e 1992 o 2º da Mästerskapsserien, como na en. As 6 Allsvenskan não oficiais (1924/25 a 1929/30) estão
  com o vencedor e o vice das tabelas sv. A Svenska Serien e a Kvalsvenskan ficam de fora por escopo (16/12).
- Copa (1896 a 1925), conferida jogo a jogo pela chave (`revisao/SWE1/copa.py`, saída em `copa.txt`). Em todos os 22 W.O.,
  o vencedor marcado é quem joga a fase seguinte. A final bate com o campeão e o vice nas 30 edições. Os pontos com erro:
  - **SWE1-001** (alta) 1919: as semifinais ficaram como "Quartas de final", porque o título da seção tem um `<ref>`. A
    classificação põe Sandvikens AIK e IFK Uddevalla em 3º e 4º e os semifinalistas Helsingborg e IFK Eskilstuna em 5º e 6º.
  - **SWE1-011** (media) 1905: o Gefle IF 2-1 IK Stjärnan de 27/08 foi anulado e repetido, mas está como jogo normal.
  - **SWE1-012** (baixa) 1915: o IK Sleipner 1-3 IFK Stockholm de 06/09 não está na chave e parece de outra competição.
  - **SWE1-015** (baixa) 1905: falta a nota do Örgryte x IK Vikingen, abandonado aos 60 minutos.
  - Limites da fonte, que não são erro: o Södermalms IK some depois de vencer em 1905; em 1917 o GAIS segue depois de um
    0-0 com o Elfsborg, sem replay na página.

## B. Classificação
- As 100 tabelas da Wikipédia sv (fonte que a coleta não usou) foram comparadas posição a posição
  (`revisao/SWE1/comparar_svwiki.py`, saída em `comparar_svwiki.txt`). 75 são idênticas; 16 diferem só no nome
  ("Jönköpings Södra"); as outras são estas:
  - **SWE1-002** (media) 1991 e 1992: os 6 da Mästerskapsserien têm a soma das duas fases (28 jogos, ajuste de -10 a -18).
    Pela D-74, valem os 10 jogos do grupo do título mais o bônus. `ULTIMA_FASE` está vazio no importador.
  - **SWE1-004** (media) 1982 a 1990 (D-02): depois do campeão e do vice, a ordem segue a liga, não a fase alcançada. Em 1984
    os semifinalistas Hammarby e Brage estão em 5º e 6º, atrás de AIK e Malmö (quartas). Somando os pontos do play-off,
    mudam também 1982 (7º e 8º) e 1990 (3º e 4º). Os números com ou sem o play-off são a pergunta SWE1-D1.
  - **SWE1-007** (media) 1943/44 e 1953/54: as três tabelas (en, RSSSF e sv) concordam entre si e o pacote fica com a
    matriz. Em 1943/44 o AIK tem 33 pts, contra 32 oficiais, e aparece em 3º acima do vice Elfsborg (32). A ficha diz o
    contrário do que o pacote faz.
  - **SWE1-006** (media) 2004: Sundsvall 34 e Örgryte 27 oficiais, por causa do 3-0 dado pela SvFF (bloco C).
  - **SWE1-014** (baixa) 1933/34: o Malmö FF, excluído, aparece com zeros; a sv dá 13 jogos (5-0-8). Só falta a observação.
- **SWE1-003** (media) rodada a rodada de 1991 e 1992: o bônus da Mästerskapsserien entra desde a 1ª rodada (18 pts depois de
  1 empate), e faltam as 10 rodadas do grupo do título. A última rodada das outras 85 temporadas bate com a final.
- Rebaixados: os 219 do pacote são iguais ao "Nedflyttade" da sv em todas as temporadas, nos dois sentidos, e nenhum clube
  sai da liga sem a marca (SWE1-018, `nao-e-erro`; `revisao/SWE1/rebaixados.txt`). Isso inclui 1982 (o AIK, 11º, ficou pela
  kvalspel), 2004 (Örebro, sem licença) e 1991 e 1992 (pela Kvalsvenskan).
- Punições: só 2006 (Hammarby -3), igual à sv. Não há punição sem Wikipédia (regra HUN1-011).
- Temporadas de transição: 1957/58 com 33 rodadas (turno triplo, 18 meses) e as de outono-primavera de 1924/25 a 1957/58
  estão certas (jogos e datas dentro dos anos da edição).

## C. Jogos
- transfermarkt (fonte nova; `revisao/SWE1/comparar_tm.py`, saída em `comparar_tm.txt`), nas temporadas completas (1924/25,
  1925/26, 1927/28, 1944/45, 1955/56, 1962, 1965, 1976, 1979 e 1998 a 2026): 7.666 jogos casados, nenhum mando trocado e 6
  placares diferentes, todos erro do transfermarkt. As datas são iguais em 6.947, com 1 dia de diferença em 201 e com mais
  em 121. Ele traz também as datas de 1924/25, 1925/26 e 1927/28, que o pacote não tem (396 jogos).
- Matriz da Wikipédia sv em todas as temporadas, fora 1957/58 (`comparar_matriz_sv.txt`): 16.434 de 16.476 células iguais,
  e as 12 diferentes são erro da sv ou casos já anotados pela coleta, fora o de 2004. Isso cobre todas as décadas, inclusive
  as de 1930 e 1980, que o transfermarkt não tem completas.
- **SWE1-005** (media) play-off: 4 placares errados do ogol. São 1984 Hammarby 0-4 Norrköping (certo 0-0, com Norrköping
  5-4 nos pênaltis), 1989 Malmö 1-3 GAIS (1-0), Norrköping 3-4 Örebro (3-0) e o 3º jogo da final, Malmö 0-3 Norrköping
  (0-0, com 4-3 nos pênaltis). Com os placares do pacote, quem perde é que passa de fase. Os outros 64 jogos de 1982 a 1990
  batem com a sv.
- **SWE1-006** (media) 2004: o GIF Sundsvall x Örgryte terminou 1-1 em campo, e a SvFF deu 3-0 ao Sundsvall em 05/11/2004.
  O pacote fica com o 1-1 como jogo normal.
- **SWE1-008** (media) 84 datas do ogol que o transfermarkt e a RSSSF desmentem com a mesma data (desde 2012 também o
  football-data, que a coleta já tem):
  - 2000: 28 jogos em junho que eram de julho (a liga parou na Euro 2000) e 4 da rodada 21 que a coleta deixou em 20/09;
  - 1998: os adiados com a data da 1ª rodada;
  - 2003: 24 jogos;
  - outros 18 entre 2004 e 2019.
  A lista, com o código do ogol, está em `revisao/SWE1/datas_erradas.txt`, e o desempate em `datas_3fontes.txt`.
- W.O. e jogos decididos fora de campo: os 9 `awd` da liga (2001 Elfsborg, 2011, 2013, 2016) batem com a sv e o
  transfermarkt. Falta o de 2004.

## D. Artilheiros
- As 102 temporadas da liga foram comparadas com a en (desde 1930/31) e a sv (`revisao/SWE1/artilheiros.txt`). Todas são
  iguais, com diferença só na grafia (Jakobsson/Jacobsson, Zetherlund/Zethlerlund, Hysen/Hysén). Em 1968 a sv dá 17 gols a
  Ove Eklund; a RSSSF e a en dão 16, e fica o 16 (parte do SWE1-019).
- **SWE1-013** (baixa) 2026 está sem artilheiro. A sv e a en dão Paulos Abraham (Hammarby), com 18 gols: são duas fontes,
  como pede a D-75.
- Gols com autor: em nenhum jogo há mais gols com autor que o placar, e desde 2010 todos os gols têm autor.

## E. Clubes
- Identidade da copa pelos links das páginas sv (`revisao/SWE1/identidade_copa.py`). As grafias juntadas estão certas:
  Johanneshof, Verdandi, IK Stjärnan = Sandvikens AIK, Kalmar IS = Kalmar FF, IK City = Eskilstuna City. Os erros:
  - **SWE1-009** (media) o IF Svithiod de Helsingborg (1905) foi juntado ao IF Swithiod de Estocolmo. Os dois jogam a mesma
    rodada.
  - **SWE1-010** (media) o IF Gothia de 1917 é o de Kalmar (link e nota da sv). Pela D-29 a, é o Kalmar FF, como a coleta já
    fez com o Kalmar IS. No pacote, o clube está em Gotemburgo e separado.
- Os clubes de nomes parecidos estão certos. Örgryte IS e "Örgryte IS 2" são separados (o segundo time nas finais de 1897
  e 1901, como na en). IFK Göteborg, GAIS, Göteborgs IF e Göteborgs FF são clubes diferentes, assim como AIK e Djurgården,
  IFK Eskilstuna, IK City e AFC Eskilstuna, IFK Malmö e Malmö FF, Söderhamns IF, IK e SK, e IK, IF e IS Göta.
- **SWE1-016** (baixa) 9 clubes da copa estão sem cidade.
- Escudos: não conferidos. A liga não está no painel, e os escudos virão dos calendários do ogol (429 páginas em
  `data/cache/ogol-swe-1/`).

## F. Painel
- Não se aplica. A swe-1 não está no site nem em `painel/dados/`.

## Perguntas ao Guilherme
1. **SWE1-D1** 1982 a 1990: os números da classificação levam só os 22 jogos da liga, como as fontes publicam (rec.), ou
   também os do play-off, pela D-02 ao pé da letra? A ordem segue a D-02 nos dois casos (SWE1-004).
2. **SWE1-D2** a) O IF Gothia de 1917 é o Kalmar FF, pela D-29 a (rec.)? b) O IF Svithiod de Helsingborg (1905) fica
   separado do IF Swithiod de Estocolmo (rec.)?

Detalhes, opções e provas estão nas entregas do grupo SWE1 (achados, decisões, fontes e plano, no scratchpad da sessão, em
`RC6/`) e em `revisao/SWE1/`.

## Fontes
- Wikipédia sv: https://sv.wikipedia.org/wiki/Fotbollsallsvenskan_1984 (e as outras temporadas;
  "Fotbollsallsvenskan_1933/1934" nas de outono-primavera); https://sv.wikipedia.org/wiki/Svenska_m%C3%A4stare_i_fotboll ;
  https://sv.wikipedia.org/wiki/Kalmar_FF ; https://sv.wikipedia.org/wiki/IF_Swithiod
- Wikipédia en: https://en.wikipedia.org/wiki/List_of_Swedish_football_champions
- transfermarkt: https://www.transfermarkt.com/allsvenskan/gesamtspielplan/wettbewerb/SE1/saison_id/<ano-1>
- RSSSF (páginas já baixadas pela coleta): https://www.rsssf.org/tablesz/zwed98.html ... zwed2026.html
- Páginas da copa usadas pela coleta (para conferir o próprio leitor):
  https://sv.wikipedia.org/wiki/Svenska_m%C3%A4sterskapet_i_fotboll_1919 (1905, 1915, 1917)
