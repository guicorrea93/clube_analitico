# Revisão: Campeonato Malaio (`mas-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo MAS1. Achados com prefixo `MAS1` (27: 2 altos, 9 médios, 11 baixos,
5 `nao-e-erro`). Coleta Ásia, commit f3bef587 (16/12). O pacote revisado é o desse commit, sem mudança depois.

**Resumo.**
- **Títulos e jogos:** os 44 campeões batem com a Wikipédia em malaio e com o arquivo dimos. Os vices conferidos batem
  (29). Os jogos batem quase todos com duas fontes novas: o transfermarkt (2003 a 2025/26, 2.826 jogos, nenhum placar
  diferente) e o Soccerway (2000 a 2002).
- **Erros sérios:** estão nas tabelas antigas. Em 1995 os pontos são as vitórias (MAS1-001). Em 1990 a tabela da
  Wikipédia contou 3 pontos por vitória numa época de 2 (MAS1-002). Depois vêm 28 rebaixados sem marca (MAS1-003, como
  na tha-1), 15 datas do ogol (MAS1-007, o THA1-009 repetido), o placar de 2001 que explica a tabela que não fecha
  (MAS1-006) e o Kelantan Darul Naim separado do Kelantan The Real Warriors, que é o mesmo clube (MAS1-009).
- **No ar:** nada. A `mas-1` está no banco local (igual ao pacote) e não está no site (`/dados/mas-1.js` devolve a
  página inicial).

## Pacote (números da ficha)
- **Números:** 44 edições, 3.880 jogos, 11.275 gols (1.596 com autor), 44 clubes, 550 linhas de classificação, 6
  linhas de artilheiros. Conferem com os CSVs.
- **Banco local = pacote** em edições, pódio, classificação e jogos (`revisao/MAS1/pacote_x_banco.py`: nenhuma
  diferença). Países MAS, SGP e BRU no banco; faltam as bandeiras (MAS1-020).
- **Varredura de tela** adaptada ao pacote (`revisao/MAS1/varredura_pacote.py`, saída `varredura.txt`). Nenhum clube
  contra ele mesmo, jogo repetido, clube com 2 jogos no dia ou posição repetida. Avisos:
  - "mesmo mando repetido": em 2004, 2005 e 2005/06 é esperado (8 clubes em 3 turnos); em 1997 e 1998 são 4 pares
    (MAS1-018);
  - "pontos fora de ordem" em 1990, 1995 e 2013: MAS1-002, MAS1-001 e MAS1-014;
  - "pontos ≠ conta" em 1999: certo (o empate ia para os pênaltis e valia 2 ou 1);
  - "autor suspeito": 11 gols contra marcados como normais (MAS1-012);
  - "na classificação sem jogar": as 13 edições sem jogos (esperado).
- **Nomes:** nenhum dos 44 colide com clube de outra competição do banco.

## A. Edições e títulos
- **Campeões, 44/44:** contra a Wikipédia ms (https://ms.wikipedia.org/wiki/Senarai_pemenang_Liga_Super, 1982 a
  2024/25; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia para 2025/26) e contra o índice do arquivo dimos.
- **Vices, 29 conferidos** (MAS1-026):
  - 2004 a 2025/26: 21/22 contra a ms. Em 2015 a ms troca o vice e o 3º; os 132 jogos do transfermarkt dão Pahang 44 e
    Selangor 39, como o pacote;
  - 1986 a 1992: 7/7 contra as tabelas do dimos.
  - De 1982 a 1985 e de 1993 a 2003 não há 2ª fonte para o vice além da própria RSSSF e da Wikipédia en, que a coleta
    já usou.
- **3º lugar** de 2004 a 2025/26: 21/22 (o mesmo 2015).
- **Títulos 1982-1988:** são da fase de liga da Malaysia Cup e entram como campeonato (escopo de 16/12). A ms e o dimos
  contam esses títulos como de liga.
- **Edições (MAS1-015, baixa):**
  - 1982 aparece com "3 clubes": são só os 3 conhecidos;
  - pontos_vitoria vazio em 1986, 1987, 1991, 1995 e 1999.
  - Os pontos por vitória de cada época: 2 em 1983 e de 1990 a 1992; 3 em 1984-1989 e de 1993 em diante.
- **2020:** interrompida pela covid, campeão pela tabela do dia. Igual na ms e no transfermarkt.

## B. Classificação
- **Amostra:**
  - tabelas completas do dimos de 1986 a 1992: 89 linhas;
  - a linha do campeão na ms de 1989 a 2024/25: 36 edições;
  - de 2003 a 2025/26 (menos 2011 e 2012), as tabelas que os jogos do transfermarkt refazem: são os mesmos jogos do
    pacote, que já fecham com a RSSSF.
- **Formatos de época** (item do recado da coleta):
  - 1986 (J-Pts) e 1987/1991 (só os pontos): lidos certos;
  - 1994: tabela de 13/08, já documentada. A ms dá a linha final do campeão: 30 jogos, 19-5-6, 66-29, 62 pontos;
  - 1999 (pênaltis): certo;
  - 1995: errado (MAS1-001).
- **MAS1-001 (alta) 1995:** a RSSSF escreve os gols sem traço ("28 20 5 3 46 23 65"). O leitor pegou o número de
  vitórias como pontos e deixou o resto vazio: Pahang aparece com 20 pontos em vez de 65.
- **MAS1-002 (alta) 1990:** a tabela da Wikipédia (Module:Sports table) soma 3 por vitória, e o pacote mostra o campeão
  Selangor (35) abaixo do Singapore (36). Pela RSSSF, pela ms e pelo dimos eram 2 por vitória: Selangor 25 e Singapore
  25.
- **Tabelas da Wikipédia** (item do recado):
  - 1989: certa;
  - 1990: MAS1-002;
  - 1993: Perak com 3 gols pró. A soma dos gols manda 23 (MAS1-008, média).
- **MAS1-005 (média) 2020:** o PDRM ficou sem V/E/D e com 0 pontos. A RSSSF dá 0-2-9, 5-29, -1 ponto, com 3 pontos tirados
  por salários atrasados (ms). O leitor não lê pontos negativos.
- **MAS1-014 (baixa) 2013:** a RSSSF põe o PKNS (28) acima do Perak (29). A Wikipédia en dá o Perak em 7º.
- **Punições conferidas:**
  - certas: 2017 T-Team e Kelantan -3 ("as de 6 foram reduzidas"); 2020 e 2021 Melaka -3; 2024/25 KL City -6 e Kedah
    -3; 2007/08 Selangor sem os -3, que ficaram suspensos;
  - 2014 Kelantan: a punição foi o 3-0 dado contra ele, e esse jogo está no pacote (`awd`);
  - 2016 Kedah x Pahang: 0-3 dado. Certo.
- **MAS1-003 (média, THA1-015 herdado): 28 rebaixados sem marca.** Em 1989 e 1990 a RSSSF marca, mas a tabela veio da
  Wikipédia e a marca ficou para trás. Nas outras, a queda foi por repescagem ou play-off ou a RSSSF não escreve
  "Relegated". Os casos:
  - 1988: 10º a 17º (divisão da liga em duas em 1989);
  - 1989: Penang e Kelantan;
  - 1990: Perlis e Sarawak;
  - 1992: Sabah (repescagem);
  - 1997: Johor FA e Kelantan (torneio de classificação de 1998);
  - 1999: Kedah;
  - 2003: Johor FC, Melaka Telekom e Kelantan (play-off da Super League);
  - 2004: Sarawak e Kedah;
  - 2011: Pahang e Perlis;
  - 2012: Sarawak, Kedah e Sabah (repescagem);
  - 2015: ATM (repescagem).
  - Lista de entradas e saídas: `revisao/MAS1/rebaixados.txt`.
- **MAS1-004 (média) 2009 Pahang:** está marcado como rebaixado, mas foi readmitido (nota da RSSSF). Pela D-18 d fica
  sem marca, com nota.
- **MAS1-013 (baixa, THA1-016): 22 saídas sem nota**, entre desistências, licenças negadas e expulsões:
  - 1986: Sabah desistiu em março (resultados anulados, dimos);
  - 1994: Singapore FA;
  - 2002: NS Chempaka;
  - 2007/08: DPMM;
  - 2009: Kuala Muda e UPB;
  - 2017: Felda e T-Team;
  - 2022: PJ City, Melaka e Sarawak United;
  - 2023: Kelantan;
  - 2024/25: Perak, Kedah e Sri Pahang;
  - e outras.
- **Temporadas com fases (D-02, D-74):** não há. A liga nunca teve mata-mata (o da página é da Malaysia Cup, fora). A
  repescagem e o play-off de 2003 ficam fora da tabela (plano 2.2): certo.

## C. Jogos
- **transfermarkt** (fonte nova, calendário completo de 2003 a 2025/26, sem 2011; `revisao/MAS1/comparar_jogos.txt`):
  - 2.829 casados, 2.751 iguais em data, mando e placar;
  - 0 placares diferentes fora de 2010;
  - em 2010 o transfermarkt troca o Johor FA com o Johor FC (com a troca, 170/181 iguais; o pacote = RSSSF = matriz da
    Wikipédia: MAS1-024, `nao-e-erro`).
- **Soccerway** (fonte nova): 2000-2002 328 casados, 327 iguais; 2019 100/104.
- **Amostra por década** (jogos do pacote conferidos com fonte que a coleta não usou):
  - 1980s: 25 de 25 (dimos, 23 iguais: MAS1-019);
  - 1990s: 0 de 577 (1994-1999 só existem na RSSSF);
  - 2000s: 1.229 de 1.348;
  - 2010s: 1.103 de 1.106;
  - 2020s: 824 de 824.
  - Ao todo, 3.181 dos 3.880 jogos.
- **MAS1-006 (média) 2001** (item do recado): a tabela não fecha por um jogo só. Em 14/07/2001 foi Melaka 2-1 Kelantan
  (Soccerway), não 1-1. Com 2-1 fecham a tabela da RSSSF e a da Wikipédia.
- **2005** (item do recado): os 28 placares "diferentes da Wikipédia" são o 3º turno (cada par jogou 3 vezes e a
  matriz só tem 2). O transfermarkt bate os 84 jogos (MAS1-023, `nao-e-erro`).
- **Nomes trocados no ogol** (item do recado), conferidos com o transfermarkt: 2019 PKNS e PJ City, 2021 e 2022 Penang,
  2022 Sarawak United. Os 132 jogos de cada ano batem: as correções estão certas.
- **Mando do ogol x RSSSF (THA1-006/007):** não herdado. Nenhum mando invertido de 2000 a 2025/26 contra o transfermarkt
  e o Soccerway. Só restam os 4 pares de 1997-1998 sem 2ª fonte (MAS1-018, baixa).
- **MAS1-007 (média, THA1-009 herdado): 15 datas do ogol** contra RSSSF + transfermarkt (e Soccerway em 2019):
  - 2009: 1;
  - 2010: a rodada de 17/07 inteira (7 jogos) em 20/07;
  - 2017: 3; 2018: 1; 2019: 3.
  - Em 3 deles a coleta trocou o placar do ogol pelo da RSSSF e deixou a data do ogol, que é de outro jogo.
  - Lista: `revisao/MAS1/datas.txt`.
- **Outras datas:**
  - MAS1-017 (baixa): 3 datas em que ogol e transfermarkt concordam contra a RSSSF;
  - MAS1-027 (`nao-e-erro`): a 1ª rodada de 2003 foi adiada para 25/03 (RSSSF).
- **MAS1-016 (baixa, THA1-012 herdado):** a hora do ogol está no horário de Brasília (1.747 jogos: 10:00 = 21:00 em
  Kuala Lumpur).
- **Edições sem jogos (MAS1-022, baixa):** há fontes que cobrem:
  - 1986 a 1992: arquivo dimos (decisão MAS1-D3);
  - 2012: transfermarkt (182 jogos; 6 clubes não fecham com a tabela);
  - 2011: Soccerway (113 de 182).

## D. Gols e artilheiros
- **Artilheiros de 2002, 2003 e 2005:** iguais à ms (e à RSSSF em 2002).
- **MAS1-011 (média) 2004:** o artilheiro é Indra Putra (15, sozinho, como diz a ms). Um gol dele está escrito
  "Mahayudin", e a soma separou as duas grafias, deixando 14 e 14 com Frank Seator.
- **MAS1-012 (baixa):** 11 gols contra (" og") estão como gols normais do jogador.
- **MAS1-021 (baixa, D-75):** artilheiros que podem entrar onde duas fontes conferem:
  - 1997, 1999 e 2024/25: a RSSSF e a ms já concordam;
  - 2005/06 a 2023: ms + transfermarkt.
- **Gols com autor nunca acima do placar:** a varredura não acusou nada.

## E. Clubes
- **Conferidos:** os 44 cadastros, pelos `nomes_fonte`, pelos ids do transfermarkt (37 clubes), pelo Soccerway e pelos
  artigos que a coleta baixou.
- **Certos (MAS1-025, `nao-e-erro`):**
  - as privatizações de 2020-2021 como troca de nome (o transfermarkt usa um id só para cada FA/FC);
  - Johor FA ≠ JDT (item do recado): a ms liga o título de 1991 ao "Johor Darul Ta'zim II"; o Soccerway chama o Johor
    até 2001 de "Johor DT II"; o transfermarkt separa johor-darul-tazim-ii (7013) do JDT (15817); as honras do JDT não
    têm 1991;
  - Melaka FC separado do Melaka United: "did not inherit the honours", pela regra do Pas Hamedan;
  - Kelantan (FA/FC, expulso em 2024) separado do Kelantan United;
  - Singapore FA ≠ Lions XII; Brunei FA ≠ DPMM (o Soccerway chama o Brunei de 2000 de "DPMM"; fica a escolha da coleta).
- **MAS1-009 (média, MAS1-D2) Kelantan:** "Kelantan Darul Naim" e "Kelantan The Real Warriors" são o mesmo clube
  renomeado em 2025. Dizem isso o artigo que a coleta baixou, o transfermarkt (verein 77911) e a RSSSF.
- **MAS1-010 (média, MAS1-D1) "Air Force" de 1988:** o dimos chama esse time de "ATM", com os mesmos números, e o mesmo
  acontece em 1992. Recomendação: juntar ao ATM.
- **Escudos:** o pacote não tem (agente 1, na carga). Bandeiras: MAS1-020.

## F. Painel
- Não há telas: a `mas-1` não está no site nem em `painel/dados/`. Quando entrar, conferir:
  - 1990 e 1995 (pódio x pontos);
  - os títulos por clube depois da MAS1-D1 e da MAS1-D2.

## Perguntas ao Guilherme
1. **MAS1-D1** O "Air Force" de 1988 é o ATM? Recomendação: A, juntar (nome de época "Air Force").
2. **MAS1-D2** Kelantan Darul Naim = Kelantan The Real Warriors? Recomendação: A, juntar (troca de nome, D-29 a 3).
3. **MAS1-D3** Aceitar o arquivo dimos (blog) para os jogos de 1986 a 1992 e as tabelas de 1987 e 1991? Recomendação:
   A, só onde fecha com a tabela da RSSSF, com a fonte e um aviso.

Detalhes, opções e provas estão nas entregas do grupo MAS1 no scratchpad da sessão (`RC6/achados_MAS1.csv`,
`RC6/decisoes_MAS1.md`, `RC6/fontes_MAS1.md`, `RC6/plano_MAS1.md`) e em `revisao/MAS1/`.

## Fontes
- **transfermarkt:** https://www.transfermarkt.com/malaysia-super-league/gesamtspielplan/wettbewerb/MYS1/saison_id/2018
  (saison_id N = temporada N+1; 2005 = 2005/06 ... 2008 = 2009; 2024 = 2024/25, 2025 = 2025/26).
- **Soccerway:** https://int.soccerway.com/malaysia/super-league-2001/results/ (2000 a 2025-2026).
- **Wikipédia ms:** https://ms.wikipedia.org/wiki/Senarai_pemenang_Liga_Super ;
  https://ms.wikipedia.org/wiki/Liga_Super_Malaysia ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia_2004 (até
  2025–26).
- **Arquivo dimos:** https://malaysiafootball-dimos.blogspot.com/2007/10/malaysia-football-league-league.html (índice) e
  as páginas de 1986 a 1992 (em `RC6/fontes_MAS1.md`).
- **RSSSF** (páginas da coleta, para ler as notas): https://www.rsssf.org/tablesm/malay95.html ,
  https://www.rsssf.org/tablesm/malay90.html , https://www.rsssf.org/tablesm/malay2012.html ,
  https://www.rsssf.org/tablesm/malay2026.html .
- **Wikipédia en** (artigos que a coleta baixou, lidos para o que ela não usou):
  https://en.wikipedia.org/wiki/Kelantan_The_Real_Warriors_F.C. ; https://en.wikipedia.org/wiki/1993_Liga_Semi-Pro_Divisyen_1 .
