# Revisão: Campeonato Moldavo (`mda-1`)

Data: 25/12/2026 (primeira revisão). Revisor: grupo MDA1. Achados com prefixo `MDA1` (6: 1 alto, 1 médio, 2 baixos,
2 `nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"). A mda-1 não está no banco
local nem no site (https://clubeanalitico.pages.dev/dados/mda-1.js devolve a página inicial).

**Resumo.** A liga mais limpa das três: campeões, vices e 3ºs (35) e artilheiros batem com a Wikipédia russa; 1.721 placares
de 1992/93 a 2006/07 iguais à matriz da ru e 848 datas de 2017 a 2025/26 iguais ao transfermarkt. Os erros: a classificação de
2022/23 a 2025/26 soma as duas fases (D-74), um clube na linhagem errada (o Steaua de 2004/05) e nomes de época. Nada disso está
no ar.

## Pacote (números da ficha)
- 35 edições, 5.365 jogos, 14.174 gols (4.260 com autor), 52 clubes: conferem com os CSVs.
- Varredura adaptada ao pacote (`revisao/MDA1/varredura_pacote.py`): sem clube contra ele mesmo, jogo repetido, 2 jogos no
  mesmo dia, data fora da temporada, campeão fora do 1º. "Pontos fora de ordem" só entre o grupo do título e os de baixo
  (1998/99 e 2022/23 a 2025/26, normal).
- País MDA para todos, inclusive os da Transnístria, com a observação (escopo aprovado).

## A. Edições e títulos
- 35 edições = escopo A. Campeões, vices e 3ºs das 35 iguais à tabela de medalhistas da ru, com os nomes de época
  (Тилигул, Конструкторул, Олимпия, Кодру) (MDA1-005, `nao-e-erro`). Temporadas de transição (1992; 2010/11 com 14 clubes;
  2015/16 e 2016/17 com o jogo de ouro; 2017 de outono; 2018 e 2019 por ano civil; 2020/21): as datas do pacote batem com o
  transfermarkt em 2017, 2018 e 2019.

## B. Classificação e rebaixados
- **Pacote x tabelas publicadas** (en e RSSSF, guardadas no pacote; `classif_x_publicada.txt`): 347 de 371 linhas iguais. As
  24 que faltam são o **MDA1-001** (alta): de 2022/23 a 2025/26, o grupo do título tem os jogos da Faza 1 e da Faza 2 (24 ou
  31) e os pontos só da Faza 2, com ajuste negativo; a D-74 manda a tabela da Faza 2 (10 jogos), como a arm-1, de onde o
  importador veio, já faz (`ULTIMA_FASE`). As posições estão certas.
- **Wikipédia ru** (fonte nova; 33 páginas, sem 1999/00, 2024/25 e 2025/26): 293 de 345 linhas casadas pelos números, todas
  na mesma posição; as outras são as de 2022/23 em diante (MDA1-001), formatos que o leitor não abre (1992, 2016/17, 2017) e
  erros de digitação da ru (2012/13, 2018, 2020/21).
- Rebaixados: iguais à ru onde ela marca; onde a ru não pinta (1992/93 a 2004/05), conferidos por amostra com a en e a RSSSF
  (1996/97: Codru 10º caiu no play-off, en "RP" e "R"; 2010/11: Univer e Tighina). Não caíram e reprieved coerentes com a
  D-18 (Iskra-Stal 2012/13, Rapid 2013/14, Codru 2019, Dacia Buiucani 2020/21 e 2022/23, Florești 2021/22, Dinamo-Auto 2022/23).
  Punições (1997/98 Speranța -2, 2013/14 Rapid -2 e Speranța -3, 2021/22 Florești -6): com a explicação na linha.

## C. Jogos
- **Matriz da Wikipédia ru** (fonte nova; 1992/93 a 2006/07, menos 1998/99 e 1999/00; `comparar_ru_matriz.txt`): 1.750
  jogos, 1.721 iguais e 29 W.O. ("+:-" contra o 3-0 `awd` do pacote): nenhum placar diferente. De 2007/08 em diante (3 e 4
  turnos) o leitor não abre a matriz da ru.
- **Transfermarkt** (fonte nova; 2017 a 2025/26, `comparar_tm.txt`; antes de 2017 ele não tem a liga): 858 jogos casados,
  848 datas iguais, 9 com 1 dia, 1 diferente (2018 Milsami x Sheriff 18/04, o transfermarkt dá 14/04); 3 placares diferentes,
  2 deles W.O. certos (`awd`) e o 3º (2019 Codru 0-3 Zimbru) erro do transfermarkt (a RSSSF dá 0-3).
- Os 85 W.O. do pacote estão como `awd`; nenhum jogo com nota de W.O. sem a marca. Os anulados (Rapid 2007/08, Costuleni e
  Veris 2014/15, Hîncești 2002/03) ficam fora, como a ru ("результаты клуба аннулированы", 2002/03).

## D. Artilheiros
- 29 temporadas com o artilheiro na ru: 29 iguais (`artilheiros_ru.txt`). Autores dos gols: não conferidos nesta revisão.

## E. Clubes
- Continuidade com a urs-1: Zimbru Chișinău com a mesma chave. Dacia Chișinău e Dacia Buiucani separados (MDA1-006,
  `nao-e-erro`). Nenhum nome colide com o banco nem com outro pacote.
- **MDA1-002** (media) o Steaua de 2004/05 está no "Rapid Ghidighici (2005–2008)" (redirecionamento da en), mas a ru diz que
  é o clube de 1950 (SKA/Victoria Cahul, Steaua, CSCA, Rapid) e que o Rapid de 2005 só foi fundado em 2005. Pergunta MDA1-D1.
  O Victoria Cahul de 1996-1998 no Rapid Ghidighici está certo (mesma linhagem, mudança de cidade: falta a cidade de cada
  época na observação).
- **MDA1-003** (baixa) "ULIM Chișinău" só jogou como Codru Călărași (nome e cidade da época no cadastro).
- **MDA1-004** (baixa) nenhum nome de época (D-03): Constructorul, Olimpia, Zaria, Hîncești, Haiduc-Sporting, Dinamo Bender...
- Escudos: não conferidos.

## F. Painel
- Não se aplica (a mda-1 não está no banco nem no site).

## Perguntas ao Guilherme
1. **MDA1-D1** O Steaua Chișinău de 2004/05 vai para o Rapid Ghidighici de 1950 (rec.) ou fica no Rapid de 2005, como o
   redirecionamento da en?

Detalhes e provas: `achados_MDA1.csv` e `decisoes_MDA1.md` (entregas do grupo) e `revisao/MDA1/`.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Молдавии_по_футболу e "Чемпионат Молдовы по футболу <ano>";
  https://ru.wikipedia.org/wiki/Рапид_(футбольный_клуб,_Гидигич,_1950)
- transfermarkt: https://www.transfermarkt.com/super-liga/gesamtspielplan/wettbewerb/MO1N/saison_id/<ano> (saison 2016 = 2017)
- RSSSF (páginas já baixadas pela coleta): https://www.rsssf.org/tablesm/mold97.html , mold2019, mold2023
