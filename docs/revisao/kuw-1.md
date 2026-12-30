# Revisão: Campeonato Kuwaitiano (`kuw-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo KUW1. Revisei o pacote **do commit 38c81fa11** (26/12, "pendências de
fonte: mandos pelo Soccerway, 32 autores do goalzz; D-228 em 147 jogos..."), lido por `git show`, e não o disco. Em
30/12, durante a revisão, a coleta mexia no disco sem commit (bloco de regras comuns: D-246, D-259 nos jogos completados
de 2008/09 e 2018/19, e a ordem pela D-263). Essas mudanças não entram nesta revisão. A kuw-1 não está no banco nem no
site.

Achados com prefixo `KUW1`: 15 no total.
- 2 altos, 6 médios, 6 baixos e 1 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (KUW1-D1).

**Resumo.**
- **O que está certo:**
  - os 64 campeões batem com a Wikipédia ar;
  - dos 62 vices com 2ª fonte, 60 batem com a Wikipédia ar;
  - 467 jogos comparados com o Soccerway têm o mesmo placar;
  - as identidades estão certas.
- **Problemas:**
  - faltam 14 rebaixados em 1984/85, 1999/00 e 2009/10 (KUW1-001);
  - o vice de 2017/18 está errado: a FIFA tirou 3 pontos do Al-Salmiya (KUW1-002);
  - 5 jogos de 2019/20 estão com o ano errado (KUW1-004);
  - 1992/93 depende dos pontos por vitória (KUW1-D1).
- **Para a coleta:** corrigir os 2 altos antes de subir para o site.

## A. Edições e títulos
- **Campeões (64):** batem com a Wikipédia ar ("سجل الأبطال" e a tabela por clube: Al-Kuwait 21, Al-Arabi 17,
  Al-Qadsia 17, Kazma 4, Al-Salmiya 4, Al-Jahra 1) e com a lista da RSSSF. 1990/91 não houve (ar: "لم تقم بسبب الغزو
  العراقي"). Não há edição abandonada nem título dividido.
- **Vices:** comparados com os 63 artigos de temporada da Wikipédia ar (`revisao/KUW1/comparar_arwiki.py`, saída `.txt`,
  mais a leitura das finais em 1993/94, 1996/97, 1998/99 e 2003/04). 60 batem, incluindo:
  - os desempates de 1963/64, 1971/72 e 1980/81;
  - as finais de 1991/92, 1993/94, 1996/97, 1998/99 e 2003/04;
  - os grupos do título de 2022/23 a 2024/25.
- **Vices que divergem:**
  - **KUW1-002 (alta), 2017/18:** a FIFA tirou 3 pontos do Al-Salmiya em 23/06/2018. A notícia está no kora.com, com a
    palavra do porta-voz da federação: o Al-Salmiya "cai para 3º, trocando de lugar com o Al-Qadsia". A ar dá a mesma
    ordem e a nota. O pacote tem o Al-Salmiya vice, sem ajuste.
  - **KUW1-008 (média), 1992/93:** com 2 pontos por vitória (ar) o vice é o Al-Qadsia; com 3 (RSSSF), o Al-Salmiya. A
    escolha é a pergunta KUW1-D1.
  - **2009/10:** o artigo da ar tem só a tabela de 14 rodadas, então não confere.
  - **2025/26:** não há artigo na ar.
- **Contagem de vices na ar:** Al-Qadsia 22, Al-Kuwait 10 e Kazma 7 batem com o pacote. A ar dá ao Al-Arabi 11 (no pacote
  são 15, os 4 de 2022/23 a 2025/26 não entraram na ar) e ao Al-Salmiya 6 (no pacote são 7; ver KUW1-D1).
- **KUW1-009 (baixa), desempate de 1980/81:** a RSSSF dá Salmiya 4-1 Al-Arabi, e a ar dá 4-1 nos pênaltis.

## B. Classificação, rebaixados e acessos
- **Classificação x Wikipédia ar:** 559 linhas comparadas em 63 temporadas, 418 iguais. A maior parte das diferenças tem
  explicação:
  - a ar usa 2 pontos por vitória de 1981/82 a 1993/94 (KUW1-D1), e isso muda a ordem de clubes empatados;
  - o leitor pegou links do texto antes da tabela em 2008/09, 2010/11, 2011/12, 2013/14 e 2021/22. Nessas temporadas
    conferi a tabela de verdade à mão: ordem igual;
  - a ar erra em algumas temporadas: troca os nomes do Al-Nasr e do Al-Shabab em 1979/80, a ordem do grupo do
    rebaixamento em 2022/23 a 2024/25 é outra, e em 2009/10 a tabela é parcial.

  A ordem bate em 1961/62 a 1970/71, 1972/73 a 1978/79, 1981/82, 1985/86, 1994/95, 1995/96, 1997/98, de 1999/00 a 2002/03,
  2005/06 a 2007/08, 2013/14, 2018/19, 2019/20 e 2020/21.
- **Rebaixados:** conferi todas as temporadas pelas linhas da RSSSF e pela lista de quem sai de um ano para o outro
  (`revisao/KUW1/rebaixados_rsssf.py`, saída `.txt`):
  - **KUW1-001 (alta):** faltam 14 rebaixados:
    - 1984/85: 7 ("remaining 7 clubs relegated"; a liga passa a 7 clubes);
    - 1999/00: 6, os 6 de baixo do grupo do rebaixamento ("Promoted: Al-Arabi and Al-Nasr");
    - 2009/10: o Al-Tadamon, que perdeu a repescagem ("Tadamon relegated, Jahra promoted").
  - **KUW1-003 (média):** em 2020/21, os 11º a 15º da fase de classificação caíram para a First League (ar:
    "والهابطة إلى دوري الدرجة الأولى"). Burgan, Al-Jahra e Al-Sulaibikhat não voltaram e estão sem marca.
  - **KUW1-014 (baixa):** em 2002/03, o Al-Sahel caiu e o Al-Nasr perdeu a repescagem, mas os dois ficaram pela ampliação
    a 14 clubes. A falta de marca está certa (como o Kazma de 2012/13). Falta só a nota.
  - O resto bate. Os de 1965/66 a 1977/78, 1986/87 a 1988/89, 1991/92, 2000/01 a 2011/12 (fora 2009/10), 2016/17 a
    2019/20 e 2021/22 a 2024/25 estão certos, assim como os anos sem queda: 1983/84, 1985/86, 1989/90, 2006/07, 2012/13, 2019/20 e 2025/26.
- **Ordem (D-263/D-268), KUW1-005 (média):** em 1991/92, os eliminados da primeira fase estão pela posição no grupo, com o
  Al-Shabab (16) acima do Kazma (19). As outras temporadas em fases batem com a fase alcançada ou com a tabela da página
  (D-74): 1993/94, 1995/96, 1998/99, 1999/00, 2003/04, 2004/05 e 2022/23 a 2025/26.
- **KUW1-010 (baixa):** em 1980/81, os dois excluídos no meio da temporada estão com as posições 13 e 14, e a RSSSF dá
  "-.".
- **Ajustes de pontos:** os "pontos de bônus" de 1995/96 batem com a ar ("ثلاثة نقاط زيادة" do Kazma, "نقطتين" do
  Al-Qadsia, "نقطة" do Khaitan). Os de 1998/99 e 2004/05 não têm 2ª fonte. Em 2017/18 falta o -3 do Al-Salmiya
  (KUW1-002).

## C. Jogos e datas
- **Varredura:** `revisao/KUW1/varredura_pacote.py`, saída `varredura.txt`. Os 217 pares com mando repetido são quase
  todos das ligas de 8 clubes em 3 turnos (esperado). Os "pontos fora de ordem" são das temporadas em fases (ver B). Não
  há jogo duplicado no mesmo dia.
- **Placar, mando e data:** `revisao/KUW1/comparar_jogos.py` compara com o feed de resultados do Soccerway, em temporadas
  em que a coleta não o usou: 2008/09, 2012/13, 2016/17, 2019/20 e 2023/24.
  - 467 jogos casados e placar 467/467;
  - mando 465/467: os 2 diferentes são de 2008/09, em 3 turnos (KUW1-012, baixa);
  - data 456/467:
    - **KUW1-004 (média):** os 5 jogos da 18ª rodada de 2019/20 estão em 03/09/2019, e o certo é 03/09/2020 (a volta da
      covid). A causa é a regra de setembro em `comum-asia/datas_rsssf.ano_na_temporada`;
    - as outras 6 diferenças são de 1 a 3 dias em 2019/20, sem decisão possível.
- **`datas_rodada.py`:** achou só esse caso de rodada fora de ordem.
- **KUW1-007 (média):** a 14ª rodada do grupo do rebaixamento de 1999/00 repete a 7ª (4 jogos iguais, com o mesmo mando).
  Não há 2ª fonte.
- **KUW1-013 (baixa):** o 3-0 de 2003/04 (Al-Shabab x Al-Tadamon) é o "presumably" da página.
- **D-228:** os 147 jogos de 1998/99 e 1999/00 estão sem data e com "data entre ...". Os 14 sem data de 1991/92 e
  1995/96 não têm data na página (certo).
- **Sem conferência independente:** de 1983/84 a 2003/04 não há fonte nova dos jogos. O Soccerway começa em 2004/05, o
  transfermarkt não tem a liga, e a ar não tem os jogos.

## D. Gols e artilheiros
- **Gols com autor (1.602, em 535 jogos):** a soma por clube é igual ao placar em todos, os minutos vão de 1 a 90, não há
  autor em "awd" e não há byte de controle.
- **KUW1-006 (média):** há 57 pares de grafias do mesmo jogador (`revisao/KUW1/variantes_nomes.txt`).
- **Artilheiros:**
  - **2001/02:** Malek John 10 bate com a ar;
  - **KUW1-011 (baixa), 2000/01:** o pacote dá Faraj Laheeb e Bashar Abdullah com 10, mas a soma e a lista vêm da mesma
    página da RSSSF. A ar dá só o Bashar Abdullah.
  - **Fora do pacote:** a ar tem a lista de todos os anos. Ela poderia ser a 2ª fonte das listas da RSSSF de 1991/92,
    1995/96 e 1999/00, mas nesses anos as duas discordam (1999/00: RSSSF Bashar Abdullah 11, ar Khalaf Al-Salama 10),
    então pela D-75 ficam fora.

## E. Clubes
- **Nomes:** os 19 clubes são todos do Kuwait, com a cidade nos nomes comuns, e nenhum coincide com clube do banco. Não
  há copa da AFC no banco.
- **KUW1-015 (`nao-e-erro`):** o Al-Tadamon é o mesmo clube antes e depois da falência de 2015/16. A ar diz "fundado em
  1965 ... jogou todas as competições desde então", então a pendência da coleta pode fechar sem pergunta (D-29 a, item 3).
- **Times de escola e da polícia (1961/62 a 1963/64):** estão à parte, como na ar ("الكلية الصناعية" etc.).

## F. Painel
A kuw-1 não está no banco nem no site, então não há tela para conferir.

## Perguntas ao Guilherme
- **KUW1-D1:** pontos por vitória de 1983/84 a 1993/94. A RSSSF dá 3 e a Wikipédia ar dá 2. Isso decide o vice de
  1992/93 (Al-Salmiya ou Al-Qadsia). A recomendação é A (como está, com a nota), até a coleta achar uma 3ª fonte.
  Detalhes em `decisoes_KUW1.md`.

## Fontes
- Wikipédia ar: https://ar.wikipedia.org/wiki/الدوري_الكويتي (campeões, vices por clube e artilheiros) e os 63 artigos
  "الدوري الكويتي <temporada>"; https://ar.wikipedia.org/wiki/نادي_التضامن_(الكويت)
- kora.com, 23/06/2018 (Web Archive):
  https://web.archive.org/web/20180921114721/https://kora.com/news/184274 (título "رسمياً : الفيفا يخصم 3 نقاط من نادي
  السالمية").
- Soccerway: https://www.soccerway.com/kuwait/premier-league-2019-2020/results/ (também 2008-2009, 2012-2013, 2016-2017 e
  2023-2024).
- RSSSF (as páginas da coleta, só para as linhas de rebaixamento): https://www.rsssf.org/tablesk/
- Cache em `data/cache/revisao/KUW1/`. Scripts e saídas em `revisao/KUW1/`.
