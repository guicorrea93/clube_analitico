# Campeonato Chinês (`chn-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/chn-1/pacote/`, do código `coleta/chn-1/` e do relatório `docs/coleta/chn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 33, de 1994 a 2026; 0 sem jogos.
- **Jogos:** 6891 (6891 com placar); **gols:** 18445; **gols com autor:** 4930 (27%); **cartões:** 0.
- **Clubes:** 47; **artilheiros:** 9 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 33 edições; **tabelas publicadas guardadas para conferência:** 512 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Jia-A League (1994-2003) e Chinese Super League (2004 em diante); de 1951 a 1993 (amador e semiprofissional) na parte 2

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 33. Parte 1 do escopo aprovado pelo Guilherme em 16/12/2026 (opção C, de 1951 a 2026, em duas partes): a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante). A parte 2 (1951 a 1993, as eras amadora e semiprofissional) vem depois. Pontos corridos em turno e returno (vitória valendo 2 pontos em 1994); 2020 e 2021 (covid) com duas fases. Campeão: a lista da RSSSF (`chinachamp.html`); vice: o 2º da classificação. 2003 sem campeão: o título do Shanghai Shenhua foi cassado em 2013 por manipulação de resultados. Títulos: Dalian Shide 8, Guangzhou FC 8, Shandong Taishan 5, Shanghai Port 4, Shanghai Shenhua 1, Shenzhen FC 1, Changchun Yatai 1, Beijing Guoan 1, Jiangsu FC 1, Wuhan Three Towns 1, Dalian Yingbo 1.

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999 sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta `tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos gols de 2001 a 2010); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`).

**Clubes:** 47, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês. Os nomes de patrocínio mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International = Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F; Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠ Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu, excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Correções com prova em `coleta/chn-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia em 2026), com o campeão em cima; 2020 pelas disputas de colocação; 2021 pelas tabelas da segunda fase. Rebaixado: o marcado na tabela ("Relegated", "Demoted"; 2026 pela Wikipédia). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 30.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (3): 2002, 2020, 2021.
- **Edições com menos jogos que o esperado:** 2002 (209 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 6 | 892 | 99% | 100% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1997 | 99% | 59% | 100% | 0% | 0% | 9% | 88% | 0.0 |
| 2010s | 10 | 2400 | 100% | 95% | 100% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 7 | 1602 | 100% | 79% | 48% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1994 a 1997: 12 clubes
- 1998 a 2001: 14 clubes
- 2002 a 2003: 15 clubes
- 2004: 12 clubes
- 2005: 14 clubes
- 2006 a 2007: 15 clubes
- 2008 a 2021: 16 clubes
- 2022: 18 clubes
- 2023 a 2026: 16 clubes

**Pontos por vitória:**

- 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1994 a 2003: Jia-A League <ano>
- 2004 a 2026: Chinese Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1994 a 1997: pontos corridos, 12 clubes
- 1998 a 2001: pontos corridos, 14 clubes
- 2002: pontos corridos, 15 clubes (jogos incompletos)
- 2003: pontos corridos, 15 clubes
- 2004: pontos corridos, 12 clubes
- 2005: pontos corridos, 14 clubes
- 2006 a 2007: pontos corridos, 15 clubes
- 2008 a 2019: pontos corridos, 16 clubes
- 2020: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título e rebaixamento, com as disputas de colocação)
- 2021: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento)
- 2022: pontos corridos, 18 clubes
- 2023 a 2026: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2020: Primeira fase (grupos, 2 grupos); Quartas de final do rebaixamento (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinais do 5º ao 8º lugar (mata_mata, ida_volta); Semifinais do 9º ao 12º lugar (mata_mata, ida_volta); Semifinais (mata_mata, ida_volta); Semifinais do 13º ao 16º lugar (mata_mata, ida_volta); Disputa do 11º lugar (mata_mata, ida_volta); Disputa do 5º lugar (mata_mata, ida_volta); Disputa do 7º lugar (mata_mata, ida_volta); Disputa do 9º lugar (mata_mata, ida_volta); Disputa do 13º lugar (mata_mata, ida_volta); Disputa do 15º lugar (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 31 edições
- calculada: disputas de colocação da segunda fase: 1 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1994: primeira temporada profissional (Jia-A); vitória valia 2 pontos
- 1997: Yanbian Funde x Bayi: placar da RSSSF (o ogol dá 2-0); 11 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 1998: 182 data(s) da RSSSF (o ogol não tem as datas da temporada)
- 1999: Tianjin Jinmen Tiger x Yanbian Funde: placar da RSSSF (o ogol dá 4-0); 172 data(s) da RSSSF (o ogol não tem as datas da temporada)
- 2001: Guangzhou City x Bayi: placar da RSSSF (o ogol dá 2-1)
- 2002: jogos pela RSSSF (o ogol não tem os jogos da temporada)
- 2003: jogos pela RSSSF (o ogol não tem os jogos da temporada); sem campeão: título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: "the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing"; a federação não deu o título a outro clube)
- 2004: 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); Dalian Shide: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Beijing Guoan: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2005: 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2007: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2008: Wuhan Optics Valley: o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: "all their matches (both those played and those till scheduled) are awarded 0-3 against them"; tabela 0-0-30, 0-90); Zhejiang FC x Guangzhou FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 3-1); Qingdao Hainiu x Henan FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 0-2); Guangzhou FC x Zhejiang FC (2008-05-17): placar da RSSSF e da Wikipédia (o ogol dá 0-0); Henan FC x Qingdao Hainiu (2008-05-18): placar da RSSSF e da Wikipédia (o ogol dá 0-0); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 3 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2009: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); Shenzhen FC: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2010: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2012: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2013: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Tianjin Jinmen Tiger: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2015: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2018: 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2020: temporada da covid, em sede única: primeira fase em dois grupos de 8 (turno e returno) e segunda fase em mata-mata de ida e volta, o do título (1º a 8º) e o do rebaixamento (9º a 16º), com as disputas de colocação; a classificação sai das disputas; o Jiangsu Suning, campeão, foi desfeito em fevereiro de 2021; tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira); jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases); classificação pelas disputas de colocação da segunda fase; o Shijiazhuang Ever Bright (16º) caiu, mas ficou na 1ª divisão de 2021 (já como Cangzhou Mighty Lions) porque o Jiangsu Suning foi desfeito
- 2021: temporada da covid, terminada em janeiro de 2022 (RSSSF: "2021/22"): primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase; jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases)
- 2022: Shanghai Shenhua x Cangzhou Mighty Lions (2022-12-23): corrigido: o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par; 6 jogo(s) sem placar no ogol entraram pela RSSSF; 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Wuhan Yangtze River: -9 ponto(s) na tabela (RSSSF; punição ou bônus); Hebei FC: -9 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2023: Shandong Taishan x Chengdu Rongcheng (2023-08-08): placar da RSSSF e da Wikipédia (o ogol dá 2-2); Chengdu Rongcheng x Shandong Taishan (2023-05-10): placar da RSSSF e da Wikipédia (o ogol dá 1-0)
- 2024: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2026: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Dalian Shide: 8
- Guangzhou FC: 8
- Shandong Taishan: 5
- Shanghai Port: 4
- Shanghai Shenhua: 1
- Shenzhen FC: 1
- Changchun Yatai: 1
- Beijing Guoan: 1
- Jiangsu FC: 1
- Wuhan Three Towns: 1
- Dalian Yingbo: 1
- Sem campeão: 2003

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1994 | Dalian Shide | Guangzhou FC |
| 1995 | Shanghai Shenhua | Beijing Guoan |
| 1996 | Dalian Shide | Shanghai Shenhua |
| 1997 | Dalian Shide | Shanghai Shenhua |
| 1998 | Dalian Shide | Shanghai Shenhua |
| 1999 | Shandong Taishan | Liaoning Whowin |
| 2000 | Dalian Shide | Shanghai Shenhua |
| 2001 | Dalian Shide | Shanghai Shenhua |
| 2002 | Dalian Shide | Shenzhen FC |
| 2003 | — | — |
| 2004 | Shenzhen FC | Shandong Taishan |
| 2005 | Dalian Shide | Shanghai Shenhua |
| 2006 | Shandong Taishan | Shanghai Shenhua |
| 2007 | Changchun Yatai | Beijing Guoan |
| 2008 | Shandong Taishan | Shanghai Shenhua |
| 2009 | Beijing Guoan | Changchun Yatai |
| 2010 | Shandong Taishan | Tianjin Jinmen Tiger |
| 2011 | Guangzhou FC | Beijing Guoan |
| 2012 | Guangzhou FC | Jiangsu FC |
| 2013 | Guangzhou FC | Shandong Taishan |
| 2014 | Guangzhou FC | Beijing Guoan |
| 2015 | Guangzhou FC | Shanghai Port |
| 2016 | Guangzhou FC | Jiangsu FC |
| 2017 | Guangzhou FC | Shanghai Port |
| 2018 | Shanghai Port | Guangzhou FC |
| 2019 | Guangzhou FC | Beijing Guoan |
| 2020 | Jiangsu FC | Guangzhou FC |
| 2021 | Shandong Taishan | Shanghai Port |
| 2022 | Wuhan Three Towns | Shandong Taishan |
| 2023 | Shanghai Port | Shandong Taishan |
| 2024 | Shanghai Port | Shanghai Shenhua |
| 2025 | Shanghai Port | Shanghai Shenhua |
| 2026 | Dalian Yingbo | Chengdu Rongcheng |

**Rebaixados marcados na classificação:** 47 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Qingdao Hainiu (3), Liaoning Whowin (3), Shenzhen FC (3), Guangzhou FC (3), Guangzhou City (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Dalian Shide -6
- 2004: Beijing Guoan -3
- 2009: Shenzhen FC -3
- 2013: Shanghai Shenhua -6
- 2013: Tianjin Jinmen Tiger -6
- 2022: Shanghai Shenhua -6
- 2022: Wuhan Yangtze River -9
- 2022: Hebei FC -9

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2022 · 2022-12-23 · Shanghai Shenhua · Cangzhou Mighty Lions:** [mandante = Cangzhou Mighty Lions, visitante = Shanghai Shenhua, gm = 0, gv = 3] o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 1)

- **2004 · Beijing Hongdeng:** [clube = Beijing Guoan] o ogol põe o "Beijing Hongdeng" na Super League de 2004; quem jogou foi o Beijing Guoan ("Beijing Hyundai Cars" na tabela da RSSSF, china04), que falta na edição do ogol

### Identidade dos clubes

Regras em `coleta/chn-1/clubes_chn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga chinesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "F.C."
quando o nome tem outra palavra ("Beijing Guoan"; "Shenzhen FC", "Henan FC" e "Zhejiang FC" ficam com o FC, como no
artigo). Os nomes de patrocínio mudam quase todo ano (Dalian Wanda, Dalian Shide, Dalian Haichang; Shandong Taishan,
Shandong Luneng; Liaoning Far East, Fushun, Bird, Zhongshun, Zhongyu, Hongyun, Whowin...): todos apontam para o clube.

Identidade (regra D-29 a: troca de nome ou de patrocínio é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube). Do agente, pelos artigos dos
clubes na Wikipédia em inglês (data/coleta/chn-1/wikipedia/clubes/, consulta de 16/12/2026, com as listas de nomes de
cada um) e pelo código do clube no ogol (o mesmo código passa por todos os nomes):
- mudança de cidade, o mesmo clube: Beijing Chengfeng = Shanghai Pudong (1995) = Shanghai Zhongyuan Huili = Shanghai
  International (2003) = Xi'an Chanba (2006) = Shaanxi Chanba/Baorong/Zhongxin/Renhe = Guizhou Renhe (2012) = Beijing
  Renhe (2016; desfeito em 2021); Guangzhou City = Shenyang Liuyao/Haishi/Ginde = Changsha Ginde (2007) = Guangzhou R&F
  (2011); Chongqing Liangjiang Athletic = Wuhan Qianwei = Qianwei Huandao = Chongqing Longxin/Lifan/Qiche/SWM/Dangdai;
  Shanghai Shenxin = Nanchang Bayi Hengyuan = Nanchang Hengyuan; Shanghai United = Zhuhai/Shanghai Zobon (2005);
  Harbin Guoli = Shaanxi Guoli; Yanbian Funde = Jilin Samsung (1994) = Yanbian Hyundai/Aodong = Jilin Aodong; o
  Liaoning foi "Beijing Sanyuan" no fim de 2003 (RSSSF, china03: "Liaoning were renamed Beijing Sanyuan");
- troca de nome, o mesmo clube: Guangzhou FC = Guangzhou Apollo = Xiangxue = Pharmaceutical = Evergrande (desfeito em
  2025); Shanghai Port = Shanghai East Asia = SIPG; Shandong Taishan = Jinan Taishan = Shandong Luneng; Tianjin Jinmen
  Tiger = Tianjin FC/Samsung/Lifei = Tianjin TEDA; Shenzhen FC = Feiyada = Ping'an = Jianlibao = Kingway = Shangqingyin
  = Xiangxue = Ruby (desfeito em 2024); Zhejiang FC = Zhejiang Greentown/Lucheng = Hangzhou Greentown; Henan FC =
  Henan Construction/Jianye/Siwu = Henan Songshan Longmen; Jiangsu FC = Jiangsu Maint = Sainty = Suning (desfeito em
  2021); Sichuan First City = Sichuan Quanxing = Dahe = Guancheng; Wuhan Optics Valley = Wuhan Yaqi/Hongtao K/
  Hongjinlong/Huanghelou/Guanggu; Wuhan Yangtze River = Wuhan Zall = Wuhan FC; Qingdao Hainiu = Etsong Hainiu =
  Qingdao Beer/Hademen/Beilaite/Zhongneng/Jonoon; Cangzhou Mighty Lions = Shijiazhuang Yongchang/Ever Bright; Tianjin
  Tianhai = Tianjin Quanjian; Guizhou FC = Guizhou Hengfeng (Zhicheng); Dalian Shide = Dalian Wanda = Haichang; Dalian
  Professional = Dalian Aerbin = Yifang = Pro; Bayi = August 1st = Army August 1st (Zhenbang, Xiangtan); Chengdu
  Tiancheng = Chengdu Blades; Xiamen Blue Lions = Xiamen Xiaxin = Lanshi; Yunnan Hongta; Guangzhou Matsunichi =
  Guangzhou Songri;
- separados: Dalian Shide (desfeito em 2012) ≠ Dalian Professional (refundado em 2009 pelo Aerbin) ≠ Dalian Yingbo
  (2021); Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi; Guangdong Hongyuan (desfeito em 2001; vendeu a vaga)
  separado do resto; Shanghai Shenhua ≠ Shanghai Port ≠ Shanghai Shenxin ≠ Shanghai United ≠ Beijing Chengfeng; Qingdao
  Hainiu ≠ Qingdao FC (Huanghai, 2013-2022) ≠ Qingdao West Coast; Liaoning Whowin (desfeito em 2020) ≠ Liaoning
  Tieren; Wuhan Optics Valley ≠ Wuhan Yangtze River ≠ Wuhan Three Towns; Chongqing Liangjiang Athletic ≠ Chongqing
  Tonglianglong; Tianjin Jinmen Tiger ≠ Tianjin Tianhai;
- grafias erradas da RSSSF: "Guangzhou Xiangxue" (2008, rodada 30) é o Shenzhen Xiangxue; "Shangdong", "Sichuang",
  "Shenznen", "Yabian", "Chongqing Ligan/Lijun Xinganjue", "Liaoning Hunyong" (Hongyun), "Shanghai Zhongyuan H.".
```

## 8. O que não deu para coletar

- **Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o jogo das estrelas (2006).
- **Edições sem jogos:** 0 ().
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Parte 1 (1994 a 2026) pronta; a parte 2 (1951 a 1993, as eras amadora e semiprofissional, com a RSSSF chinahist.html e as páginas de 1990 a 1993) fica para depois, no mesmo pacote.
- Diferenças de placar RSSSF x ogol que nenhuma terceira fonte resolve (2005, 2007: a ida e a volta trocadas numa das duas; 1999: Chongqing x Shandong, 0-0 no ogol e 0-1 na RSSSF, sem data), listadas em cada edição; 2002 com 209 dos 210 jogos (só a RSSSF).
- 2020: a classificação sai das disputas de colocação (a RSSSF não dá a tabela final); 2021: o Dalian Pro e o Qingdao FC foram para a repescagem (fora do pacote) e ficam sem a marca de rebaixado.
- Autores dos gols só de 2001 a 2010 (a RSSSF de 1994 a 2000 e de 2011 em diante não tem); sem cartões e estádio. Fonte que resolveria: o site da CSL (csl-china.com), o sina.com.cn ou o FBref.

## 10. Arquivos e comandos

Código em `coleta/chn-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga chinesa no ogol ("china-super-league", id 117) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga chinesa para data/coleta/chn-1/rsssf/: a lista de campeões (chinachamp.html), a |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/chn-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga chinesa pela lista da RSSSF (data/coleta/chn-1/rsssf/chinachamp.html, parte |
| `clubes_chn.py` | Identidade dos clubes da liga chinesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga chinesa, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga chinesa, já com o nome de exibição dos clubes (clubes_chn.py). A temporada é o |
| `importar.py` | Monta o pacote do Campeonato Chinês (chn-1) em data/coleta/chn-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga chinesa (data/coleta/chn-1/rsssf/chinaNN.html até 2009 e chinaNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/chn-1.md) a partir do pacote e de data/coleta/chn-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/chn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-chn-1/`.
- Pacote: `data/coleta/chn-1/pacote/`; relatório: `docs/coleta/chn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/chn-1/baixar_ogol.py
python coleta/chn-1/baixar_rsssf.py
python coleta/chn-1/baixar_wikipedia.py
python coleta/chn-1/importar.py
python coleta/chn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py chn-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

