# Revisão: Campeonato Honconguês (`hkg-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS23. Revisei o pacote do commit **bcec07cb2** (30/12, "hkg-1: pendências
de fonte (parte 3) e rebaixamento"). Li o pacote por `git show`, não pelo disco. A hkg-1 não está no banco nem no site.

Achados com prefixo `HKG1`: 8 no total, sem alto.
- 2 médios (HKG1-001 e 003) e 6 baixos.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 112 campeões comparáveis batem com a Wikipédia zh;
  - os 11 vices da Premier League batem com a Wikipédia zh;
  - o rebaixamento bate com a página em todas as 115 edições, fora 2 casos da D-269 e 2 notas;
  - 409 dos 412 jogos comparados com o transfermarkt têm o mesmo placar.
- **Problemas:**
  - o artilheiro de 2012/13 está com o número errado, por causa de uma grafia (HKG1-001);
  - o transfermarkt, que a coleta não usou, resolve um placar de 2010/11 e dá as 90 datas dessa temporada (HKG1-003 e
    004).
- **Pode subir pelo bcec07cb.** Os médios entram no próximo conserto.

## A. Edições e títulos
- **Campeões:** comparei com a Wikipédia zh, artigo 香港甲組足球聯賽, tabela 歷屆冠軍 (1908/09 a 2012/13), e com o artigo
  香港超級聯賽, tabela 歷屆三甲 (2014/15 a 2025/26). A saída está em `revisao/HKG1/campeoes_zh.txt`.
  - **Batem 112 de 112.** A zh não tem 2013/14.
  - **De 1995/96 a 2000/01,** a zh dá o vencedor de cada turno e o 總冠軍, o vencedor da final. O campeão do pacote é o
    總冠軍 nos seis anos.
  - **1941/42 e 2021/22:** não têm campeão, e a zh também marca "腰斬" (interrompido).
- **Vices:** os 11 da Premier League batem com a zh (2014/15 a 2025/26; 2021/22 não teve). Antes de 2014, a zh não tem
  vice, e não achei 2ª fonte nova.
- **Escopo:** as 115 edições seguem a decisão de 23/12 (as de antes da guerra contam como oficiais).

## B. Classificação, rebaixados e acessos
- **Rebaixamento, edição a edição:** comparei as 115 edições com as páginas da RSSSF guardadas pela coleta. Olhei as
  linhas "Relegated", "Withdrew", "reprieved" e "not relegated" e quem some da temporada seguinte
  (`revisao/RC6/AS23/rebaixamento.py`, saída `revisao/HKG1/rebaixamento.txt`).
  - **Batem:** os 98 rebaixados de 55 edições, de 1956/57 a 2023/24, e os casos da Wikipédia:
    - 2002/03 e 2006/07;
    - 2013/14, com o Southern, o Sun Hei e o Citizen fora da Premier League nova;
    - 2016/17 e 2018/19, com os "Demoted".
  - **Sem queda, certo:** 1969/70 e 1984/85 ("no relegation"), os "Withdrew" e as exclusões com os jogos anulados
    (2009/10, 2013/14, 2019/20).
  - **HKG1-006 (baixa), D-269:**
    - 1982/83: o South China foi o último e não caiu porque o Police recusou o acesso. Está sem a marca e sem nota.
    - 1990/91: a página dá o Sing Tao "Relegated", mas ele ficou porque o Lai Sun desistiu. Está sem a marca.
    - Pela D-269, a marca fica nos dois, com a nota.
  - **HKG1-007 (baixa):** os salvos pela ampliação da liga (2005/06 South China; 2012/13 Metro Gallery, o "Yokohama FC")
    estão sem a marca, o que está certo, mas falta a nota.
- **Ordem (D-263/D-295):** a varredura (`revisao/RC6/AS20/ordem_d295.py`) não achou eliminados fora de ordem. As fases de
  grupo de 1995/96 a 2000/01 e de 2020/21 seguem as tabelas da página (D-74).
- **Ajustes de pontos:** os pontos dos pênaltis de 1987/88 e 1988/89 batem com a RSSSF ("2/6" etc.).

## C. Jogos e datas
- **Varredura:** `revisao/RC6/AS23/varredura_pacote.py`, saída `revisao/HKG1/varredura.txt`. Só aparecem as edições sem
  jogos (antes de 1995, esperado) e mandos repetidos. Não há clube com 2 jogos no dia.
- **Placar, mando e data contra o transfermarkt** (fonte nova): comparei 2010/11, 2012/13, 2016/17, 2019/20 e 2023/24
  (`revisao/RC6/AS23/comparar_tm.py`, saída `revisao/HKG1/comparar_tm.txt`).
  - **Casados:** 412 jogos; placar igual em 409 e mando igual em 412.
  - **Data:** igual em 339 dos 340 que têm data.
  - **As 3 diferenças de placar:**
    - 2023/24 Southern 3-0 HKFC: é o jogo dado fora de campo (o 2-1 foi o placar de campo), está certo;
    - 2010/11 Tai Po 1-1 HKFC: o transfermarkt dá 0-0, mas o 1-1 fecha a tabela da RSSSF;
    - **HKG1-003 (média):** 2010/11 Tuen Mun 1-2 Tai Po. O transfermarkt dá 0-3, e com ele fecha a tabela da RSSSF
      (Tai Po 37-21, Tuen Mun 16-30).
  - **2019/20:** os 30 jogos do transfermarkt que faltam no pacote são dos quatro que desistiram em abril de 2020. A
    RSSSF anulou esses jogos, então o pacote está certo.
  - **HKG1-004 (baixa):** o transfermarkt tem as datas dos 90 jogos de 2010/11, que estão sem data no pacote.
  - **HKG1-005 (baixa):** em 2009/10, o transfermarkt é uma 4ª fonte para o Tai Chung 0-3 South China. Ficam três
    fontes de cada lado, então fica o 1-1 da RSSSF, com a nota.
- **Fechados por falta de prova (D-266):**
  - **Recusados:** os itens de 2010/11 (a tabela que não fecha e a falta de datas) e o de 2009/10, porque o
    transfermarkt não foi tentado.
  - **Aceitos:** os jogos de 1908/09 a 1994/95, as tabelas de 1995/96 a 1998/99 e as datas de 1996/97. O transfermarkt
    também não tem essas temporadas: o saison_id 1997 devolve a temporada atual.

## D. Gols e artilheiros
- **HKG1-002 (baixa), D-75:** as 15 linhas do artilheiros.csv têm uma fonte só, a soma das caixas de jogo da Wikipédia
  en.
  - **A 2ª fonte:** a Wikipédia zh (a lista 歷屆神射手 e o 射手榜 de cada temporada, com a referência do hkfa.com)
    confere 13 delas.
  - **Diferem:** 2012/13 e 2014/15 (Giovane 17 na zh, 15 no pacote).
  - **Empatados que só a zh tem:** 2008/09 Detinho, 2018/19 Lucas e 2022/23 Mingazov.
- **HKG1-001 (média):** o McKee de 2012/13 tem 14 gols como "McKee" e 2 como "Mckee". Juntando, dá 16, como a zh.
- **HKG1-008 (baixa):** há 27 pares de grafias no mesmo clube e temporada e 20 casos de um nome dentro do outro
  (`revisao/HKG1/grafias.txt`).

## E. Clubes
- **Homônimos:** os 122 nomes não coincidem com nenhum clube de outro país, nem no banco nem nos outros pacotes.
- **Identidades:** as da ficha têm prova (Sun Hei, Double Flower, Rangers, Pegasus, Metro Gallery ≠ Fourway etc.). Não
  achei erro.

## F. Painel
A hkg-1 não está no banco nem no site, então não há tela para conferir.

## Fontes
- Wikipédia zh:
  - https://zh.wikipedia.org/wiki/香港甲組足球聯賽
  - https://zh.wikipedia.org/wiki/香港超級聯賽
  - os artigos "2014–15年香港超級聯賽" a "2022–23年香港超級聯賽"
- transfermarkt: https://www.transfermarkt.com/premier-league/gesamtspielplan/wettbewerb/HGKG/saison_id/2010 (e 2009,
  2012, 2016, 2019, 2023)
- RSSSF, as páginas guardadas pela coleta: https://www.rsssf.org/tablesh/ (hk83, hk91, hk06, hk2011, hk2013).
- Cache em `data/cache/revisao/HKG1/`. Saídas em `revisao/HKG1/`. Scripts em `revisao/RC6/AS23/`.
