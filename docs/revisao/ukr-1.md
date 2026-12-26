# Revisão: Campeonato Ucraniano (`ukr-1`)

Data: 25/12/2026 (1ª revisão). Revisor: grupo UKR1. Achados com o prefixo `UKR1` (14: 1 alto, 5 médios, 6 baixos e 2
`nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"). A ukr-1 está no banco local
(igual ao pacote, menos a hora) e **não está no site** (https://clubeanalitico.pages.dev/dados/ukr-1.js devolve a página
inicial; não há `painel/dados/ukr-1.js`).

**Resumo.** Os 34 campeões e os 34 vices batem com a Wikipédia ucraniana, e os placares estão muito bem: 7.484 de 7.509
jogos iguais aos do transfermarkt. O alto é o rebaixamento: 6 clubes que saíram por falência, exclusão, falta de licença,
anexação da Crimeia ou desistência estão como "rebaixado" (UKR1-001). Faltam o jogo extra pelo título de 2005/06 e a
derrota para os dois de 2007/08. Há 106 datas do ogol desmentidas pelo transfermarkt e pela RSSSF juntos. Uma pergunta de
identidade: os refundados Karpaty, Metalist e Obolon.

## Pacote, banco e site
- Números da ficha conferidos com os CSVs: 35 edições, 7.944 jogos, 50 clubes, 0 gols com autor, 38 linhas de artilheiro.
- Banco local (`revisao/UKR1/pacote_banco.py`, saída em `pacote_banco.txt`): edições, campeões, os 7.944 jogos (data,
  clubes e placar), as 544 linhas da classificação, os 38 artilheiros e os 50 clubes são iguais ao pacote; país UKR (Ucrânia,
  UEFA). A hora não: o banco ainda tem a hora de Brasília em 4.740 jogos, e o pacote tem a local desde a PE-T1 (24/12).
  Falta a recarga (**UKR1-012**, baixa, agente 1).
- Site: a liga não está lá. Bloco F não se aplica.
- Varredura adaptada ao pacote (`revisao/UKR1/varredura_pacote.py`, saída em `varredura.txt`): só "pontos fora de ordem"
  (1992, por grupo; 2016/17 a 2019/20, o grupo de rebaixamento) e "fase fora de ordem" em 2018/19 (o grupo de
  rebaixamento começou um dia antes), os dois normais. Nenhum clube com 2 jogos no mesmo dia nem jogo repetido. Uma
  varredura mais estrita do ano em temporada que cruza o ano achou 3 jogos de 2005/06 com data de julho de 2006 (UKR1-005);
  os 26 de julho de 2020 são da covid (certos).
- Teste de carga: a liga já está no banco (carregada antes do PE-T1).

## A. Edições e títulos
- 35 edições: a primavera de 1992 (dois grupos, final e 3º lugar) e as temporadas de outono a primavera de 1992/93 a
  2025/26. Os campeões e os vices foram conferidos com o quadro e a tabela das 35 páginas de temporada da Wikipédia
  ucraniana (`revisao/UKR1/comparar_ukwiki.py`, saída em `comparar_ukwiki.txt`): todos iguais (**UKR1-013**, `nao-e-erro`).
  2025/26 também pela tabela recalculada com os jogos do transfermarkt (Shakhtar 72, LNZ 60).
- 2021/22 (interrompida na 18ª rodada pela invasão): sem campeão e sem vice, como manda a D-31 (a uk: "не визначено").
  Falta a nota na edição (**UKR1-009**, baixa).
- 2005/06: o título foi decidido no "Golden Match" de 14/05/2006, em Kryvyi Rih (Shakhtar 2-1 Dynamo na prorrogação). O jogo
  não está no pacote (**UKR1-003**, média). O campeão e o vice estão certos.
- 2007/08: o Metalist perdeu o bronze no CAS (02/08/2013), e o jogo Metalist 4-0 Karpaty de 19/04/2008 virou derrota para
  os dois. O pacote conta o 4-0 (**UKR1-004**, média; detalhes no bloco B).

## B. Classificação
- 40 tabelas da Wikipédia uk casadas pelos números (jogos, V, E, D, gols) com a classificação final: 27 idênticas. As
  diferenças:
  - 1992: a uk dá os dois grupos à parte; o pacote junta (D-02). Certo.
  - 2007/08: a uk aplica a derrota para os dois (Metalist 18-6-6 47-27 60; Karpaty 29-37 33). É o UKR1-004.
  - 2013/14 e 2015/16: gols de Hoverla, Volyn, Olimpik e Chornomorets diferentes por 1 a 3. A RSSSF dá o mesmo que o pacote:
    erro da uk.
  - 2016/17 a 2019/20: a uk só tem os grupos de 6, todos iguais.
- **UKR1-001** (alta) rebaixados que não caíram em campo (`revisao/UKR1/comparar_ukwiki.txt` e as notas das tabelas da RSSSF):
  - 2002/03 Oleksandriya (13º, falência; caíram o Metalurh Zaporizhzhia e o Metalist);
  - 2012/13 Kryvbas (7º, "Expelled", sem o atestado);
  - 2013/14 Sevastopol (9º, acabou com a anexação da Crimeia; caiu só o Tavriya);
  - 2015/16 Metalist (10º) e Hoverla (13º, acima da linha), sem licença para 2016/17;
  - 2020/21 Olimpik (13º, desistiu; o Mynai ficou).
  A coleta tem a regra certa (D-18; 8 casos em `NAO_REBAIXADOS`), mas não a aplicou a estes. É o defeito de código comum já
  conhecido, "rebaixado = ausente no ano seguinte".
- **UKR1-002** (baixa) os readmitidos sem a nota "rebaixado em campo, readmitido" (D-18 d): 2002/03 Metalurh Zaporizhzhia,
  2012/13 Hoverla e Metalurh Zaporizhzhia, 2020/21 Mynai.
- Os outros rebaixados (de 1992 a 2025/26) batem com o "Вибули" da uk e com as marcas da RSSSF. Desistências e fusões estão
  certas pela D-18: Metalurh Donetsk 2014/15, Metalurh Zaporizhzhia 2015/16, Karpaty 2019/20, Desna e Mariupol 2021/22, Dnipro-1
  2023/24 e Rukh 2025/26. 1992/93: o rebaixamento cancelado está certo.
- Punições: as 13 do pacote batem com as tabelas da uk e da RSSSF.
- 2016/17 a 2019/20: a fase regular e os grupos com os pontos levados, como as tabelas publicadas (D-74). Certo.

## C. Jogos
- Transfermarkt (fonte nova; `revisao/UKR1/comparar_tm.py`, saída em `comparar_tm.txt`). Ficam de fora o 1992/93, que o tm
  não tem, e os grupos de 2016/17 a 2019/20. Resultado: 7.509 jogos casados, 7.484 placares iguais. Os 25 diferentes:
  - os 14 anulados do Arsenal (2013/14), que estão sem placar no pacote, de propósito;
  - o W.O. de 1993/94;
  - os casos de mando (abaixo);
  - 2016/17 Karpaty 2-1 Zirka, em que a RSSSF fica com o pacote (erro do tm);
  - **UKR1-006** (média) 2012/13 Zorya 3-0 Dnipro: era vitória dada ("awarded 3-0; Dnipro due to fielding 8 foreign players",
    RSSSF), 3-2 em campo. Falta a marca "awd".
- Datas (`revisao/UKR1/desempate_rsssf.py`, com as rodadas da RSSSF como 3ª fonte; saída em `desempate_rsssf.txt`). 6.957
  iguais ao tm, 318 com 1 dia e 220 com 2 dias ou mais de diferença. Nos 220, a RSSSF fica com o tm em 106, com o pacote em 27
  e em 79 não tem data. **UKR1-005** (média) são as 106 datas do ogol desmentidas pelas duas fontes juntas, quase todas de
  1995/96 a 2003/04: o jogo adiado ficou com a data da rodada. Entram também os 3 jogos de 2005/06 com data de julho de 2006 e
  o par Vorskla x Polissya de 2024/25. Lista em `revisao/UKR1/datas_erradas.txt`. Os 318 com 1 dia não têm um lado certo.
- **UKR1-007** (baixa) mando com fontes divididas: 2009/10 Shakhtar x Zorya e 2014/15 Illichivets x Volyn, Chornomorets e
  Dynamo. O ogol e as matrizes en e uk dão um mando; o tm e a RSSSF, com as datas, dão o outro nos dois jogos de cada par.
  Em 2014 houve troca de mando por causa da guerra. Precisa de uma 4ª fonte.
- **UKR1-008** (baixa) o tm tem as datas dos 14 jogos anulados do Arsenal (2013/14), que o pacote não tem.
- Amostra por década: a comparação com o tm cobre todos os jogos das 34 temporadas que ele tem, ou seja, todas as décadas.

## D. Artilheiros
- Os 35 artilheiros (38 linhas, de uma fonte só no pacote) batem com a tabela "Найкращі бомбардири" da Wikipédia uk e com as
  páginas de 2021/22 e 2025/26 (**UKR1-014**, `nao-e-erro`; `revisao/UKR1/artilheiros.txt`). A D-75 está atendida. Não há
  gols com autor.

## E. Clubes
- Nome único (`revisao/UKR1/nomes_unicos.py`, saída em `nomes_unicos.txt`): nenhum dos 50 nomes colide, sem acento e sem
  caixa, com clube de outro país no banco ou nos outros pacotes.
- Continuidade com a urs-1: os 10 clubes que jogaram as duas ligas usam a mesma chave nos dois pacotes, todos com o país UKR:
  Dynamo Kyiv, Shakhtar, Dnipro, Chornomorets, Metalist (o de 1925), Karpaty, Metalurh Zaporizhzhia, Tavriya, Zorya e o SC
  Odesa (SKA). O histórico vai juntar as duas ligas.
- Mudança de cidade: o Shakhtar, o Zorya, o Olimpik e o Stal têm um cadastro só, como manda a D-29 a 1. Falta a cidade de
  cada época na observação (**UKR1-010**, baixa).
- Nomes da época: 13 entradas "epoca:" (CSKA, Illichivets, Zakarpattia, Prykarpattia, Dnipro Dnipropetrovsk...). Certo.
- **UKR1-011** (média) refundados no cadastro do antigo pela identidade 1: o Karpaty de 2024/25 e 2025/26, o Metalist de
  2022/23 e o Obolon de 2024/25 e 2025/26. A Wikipédia uk tem artigos separados para os três. Pergunta UKR1-D1.
- Escudos: não conferidos (a liga não está no painel).

## F. Painel
- Não se aplica: a ukr-1 não está no site nem em `painel/dados/`.

## Perguntas ao Guilherme
1. **UKR1-D1** Os refundados Karpaty (2020), Metalist (2019) e Obolon (2013) ficam separados dos antigos, pela D-29 a e pela
   Wikipédia uk (rec.), ou juntos, como hoje (identidade 1)?

As opções e as provas estão em `RC6/decisoes_UKR1.md` e os achados em `RC6/achados_UKR1.csv`, no scratchpad da sessão. Os
scripts e as saídas estão em `revisao/UKR1/`.

## Fontes
- Wikipédia uk: https://uk.wikipedia.org/wiki/Чемпіонат_України_з_футболу (campeões, artilheiros) e as páginas de temporada
  (https://uk.wikipedia.org/wiki/Чемпіонат_України_з_футболу_2012—2013:_Прем'єр-ліга e as outras; até 2007/08, "вища ліга").
- transfermarkt: https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/UKR1/saison_id/<ano> (1991 = 1992;
  sem 1992/93).
- RSSSF (as páginas da coleta, usadas para outra coisa: notas das tabelas, datas das rodadas):
  https://www.rsssf.org/tableso/oekr06.html (Golden Match), oekr2013.html, oekr2014.html, oekr2016.html, oekr2021.html.
- Não abriu: klisf.info (a conexão cai).
