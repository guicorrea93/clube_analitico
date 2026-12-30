# Revisão do inventário, grupo INVA (AFC): perguntas ao Guilherme (30/12/2026)

### INVA-D1 Liga que foi o 1º nível e continua ativa num nível de baixo

**Hoje:** a linha fica inteira, desde o 1º ano, com `coleta` = falta e sem `parte_de`. Só a observação avisa que os anos
de topo já estão no pacote da 1ª divisão. O `ordem-de-importancia.csv` não tem a observação, então quem segue a lista
coleta de novo essas temporadas. Na AFC são 9 linhas assim, 4 delas na camada 4 (a 2ª divisão, que vem logo no começo):
- Hong Kong First Division (103 temporadas no hkg-1);
- Indian Football League, a antiga I-League (15 no ind-1);
- Sri Lanka Champions League (34 no sri-1);
- Singapore Football League Division One (13 no sgp-1);
- Azadegan League (10 no irn-1);
- Kabul A Division (18 no afg-1) e Kabul Premier League (4 no afg-1);
- Dhaka First Division (42 no ban-1);
- Thimphu League (16 no bhu-1).

Há casos parecidos de uma edição só: a PFL Finals Series de 2017 (no phi-1), os National Games do Laos de 2000 (no
lao-1) e a Western Region League saudita de 1957/58 a 1960/61 (no ksa-1).

**Opção A:** separar a era de topo numa parte (`parte_de` = a 1ª divisão do país, com o slug do pacote). A linha ativa
passa a começar no ano em que a liga desceu de nível. É o que a seção 5 do guia já faz com as antecessoras.

**Opção B:** manter uma linha só e pôr no `ordem-de-importancia.csv` uma coluna nova (por exemplo, `ja_no_pacote`, com
os anos), que o guia manda respeitar.

**Prova:** em cada pacote, o `data/coleta/<slug>/pacote/edicoes.csv` traz as temporadas com o nome da liga (achados
INVA-001 a INVA-012). Fontes: https://en.wikipedia.org/wiki/Hong_Kong_First_Division_League (levels "2 (2014–)"),
https://en.wikipedia.org/wiki/Azadegan_League ("1991 (as first tier)") e https://www.rsssf.org/tabless/srilankachamp.html.

**Recomendação:** A. A lista fica certa sozinha, sem depender de quem coleta ler a observação. Vale para todas as
confederações (a observação de Dhaka já cita o mesmo caso da Liga Leumit de Israel).

**Ids:** hkg-nac-hong-kong-first-division-league, ind-nac-indian-football-league, sri-nac-sri-lanka-champions-league,
sgp-nac-singapore-football-league-division-one, irn-nac-azadegan-league, afg-kab-kabul-a-division-football-league,
afg-kab-kabul-premier-league, ban-dha-dhaka-first-division-league, bhu-15-thimphu-league,
phi-nac-philippines-football-league-finals-series, lao-nac-national-games-football-tournament, ksa-wes-western-region-league.

### INVA-D2 Qual copa vai para a camada 3 quando não há slug `<pais>-copa`

**Hoje:** a regra é "a mais antiga ativa". Na AFC ela escolhe copas que as próprias observações dizem que não são as
principais:
- Singapura: a FA Cup, que é só dos níveis 2 a 4, no lugar da Singapore Cup ("a principal copa do país", vaga na ACL Two);
- Maldivas: a President's Cup, hoje uma copa dos 4 primeiros com anos sem edição, no lugar da FA Cup ("a principal copa
  do país");
- Índia: a Durand Cup, de convite até 2021 e sem vaga continental, no lugar da AIFF Super Cup (a copa da AIFF, com vaga
  na ACL Two);
- Coreia do Norte: o Republic Championship no lugar da Hwaebul Cup ("a AFC e a Wikipédia a tratam como a copa nacional");
- Indonésia: a I-League Cup, cuja 1ª edição (2026-27) ainda não acabou.

**Opção A:** manter a regra como está.

**Opção B:** a camada 3 fica com a copa nacional da federação aberta à 1ª divisão. Na dúvida, a que dá a vaga
continental ou a que a fonte chama de principal. Ela é escolhida à mão, como o slug, em `relacoes_inventario.py`. Sem
copa nacional ativa, entra a copa da liga (Timor-Leste); copa sem edição terminada não entra.

**Prova:** as observações das linhas sgp-nac-singapore-cup, mdv-nac-maldives-fa-cup, ind-nac-durand-cup e
prk-nac-hwaebul-cup. Fontes: https://www.rsssf.org/tabless/singcuphist.html,
https://en.wikipedia.org/wiki/Federation_Cup_(India), https://en.wikipedia.org/wiki/Hwaebul_Cup e
https://en.wikipedia.org/wiki/I-League_Cup.

**Recomendação:** B. As escolhas ficariam assim: Singapore Cup, Maldives FA Cup, AIFF Super Cup e Hwaebul Cup. A
Indonésia fica sem copa na camada 3 até a I-League Cup terminar a 1ª edição. Na Índia, se o Guilherme preferir a
Durand pela idade e pelo reconhecimento da AFC desde 2022, é só deixar isso escrito no guia.

**Ids:** sgp-nac-singapore-fa-cup, sgp-nac-singapore-cup, mdv-nac-president-s-cup, mdv-nac-maldives-fa-cup,
ind-nac-durand-cup, ind-nac-aiff-super-cup, prk-nac-republic-championship, prk-nac-hwaebul-cup, idn-nac-i-league-cup,
tls-nac-taca-da-liga.

### INVA-D3 Supercopas de dois países na camada 1

**Hoje:** a camada 1 da AFC (posições 6 a 10) tem a Marianas Club Championship (campeão de Guam x campeão das Marianas
do Norte) e as quatro Qatar-UAE (Super Cup, Super Shield, Challenge Cup e Challenge Shield). Cada uma é um jogo por
ano, e todas vêm à frente de todas as 1ªs divisões.

**Opção A:** manter, porque a regra diz "continentais e internacionais ativas".

**Opção B:** a camada 1 fica com as continentais da AFC e os torneios regionais de clubes campeões (GCC, ASEAN). As
supercopas de dois países vão para a camada 6, com as supercopas nacionais.

**Prova:** as observações das 5 linhas e
https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games.

**Recomendação:** B. Na OFC e na CONCACAF pode haver casos iguais; o INVR decide se a regra vale para todas.

**Ids:** afc-int-marianas-club-championship, afc-int-qatar-uae-super-cup, afc-int-qatar-uae-super-shield,
afc-int-qatar-uae-challenge-cup, afc-int-qatar-uae-challenge-shield.

### INVA-D4 Marca para "em andamento" e "sem fonte"

**Hoje:** a `situacao` só tem ativo, extinto e intermitente. Na AFC, três linhas não têm nenhuma edição terminada: a
I-League Cup (camada 3), a QSL 3 (camada 5) e a K3-K4 League Championship (2026). Outras não têm fonte de jogos, como as
ligas 2 e 3 da Coreia do Norte (camada 4 e 5). Todas travariam um lote.

**Opção A:** criar uma coluna `marca` no `ordem-de-importancia.csv`, com os valores "em andamento" e "sem fonte", que a
coleta pula.

**Opção B:** pôr os valores novos na própria `situacao`.

**Prova:** as observações de idn-nac-i-league-cup ("1ª edição 2026-27") e de qat-nac-qatar-stars-league-3 ("1ª temporada
2026/27"), e a fonte da prk-nac-dpr-korea-football-league-2, que é a página da 1ª divisão.

**Recomendação:** A. A `situacao` continua dizendo se a competição existe, e a marca diz se dá para coletar agora. A
mesma pergunta deve vir do INVO (o caso de Kiribati) e do INVR; uma resposta só serve para todas.

**Ids:** idn-nac-i-league-cup, qat-nac-qatar-stars-league-3, kor-nac-k3-k4-league-championship,
prk-nac-dpr-korea-football-league-2, prk-nac-dpr-korea-football-league-3, nep-nac-anfa-national-league.
