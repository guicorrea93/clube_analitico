# Revisão: Campeonato Palestino, Cisjordânia (`ple-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS25, prefixo PLE1. Revisei o pacote **do commit 82833e40** (30/12, parte 3 das
pendências de fonte), lido por `git show` e não do disco. O disco é igual ao commit. A liga não está no banco nem no site.

Achados com prefixo `PLE1`: 5 no total.
- 2 médios abertos; 3 `nao-e-erro`.
- Pergunta ao Guilherme: nenhuma.

**Resumo.**
- **Certo:**
  - os 23 campeões e os 20 vices;
  - os 41 rebaixados, inclusive os 12 da reforma de 2008/09 (caso da D-113 e da D-290);
  - placares: 314 de 317 jogos iguais ao Soccerway (fonte nova); os 3 diferentes são datas.
- **Errado:**
  - 3 datas de 2021/22 herdaram um erro de digitação do mês na página;
  - 2010/11 e 2011/12 ficaram sem jogos, mas o Soccerway os tem. O fechamento por falta de prova não vale para esses dois anos.
- **Pode subir pelo 82833e40?** Sim. Nenhum dos dois achados muda campeão, vice, tabela ou rebaixado; os jogos de 2010/11 e
  2011/12 podem vir depois.

## A. Edições e títulos
- **Campeões:** batem com a lista da RSSSF (paleschamp, "West Bank League") e com a Wikipédia de (West Bank Premier League).
- **Vices:** batem com a de onde ela os dá (1976/77, 1981/82, 1984).
- **PLE1-005 (`nao-e-erro`):**
  - a de põe "2000 Taraji Wadi al-Nes", que a RSSSF dá como campeão da 2ª divisão de 1998/99;
  - a de põe "2006 Markaz Tulkarem", como o ogol, sem fonte; fica a D-266;
  - 2024/25 e 2025/26 "keine Austragung": o escopo termina certo em 2023/24.

## B. Classificação e rebaixados
- **PLE1-003 (`nao-e-erro`):** todos os "Relegated" da página, de 2009/10 a 2022/23, batem com o pacote.
- 2008/09: "top-10 qualify for Division A, teams 11-20 for Division B, bottom-2 clubs relegated to 3rd level", com o desempate
  do 10º (Shabab Al-Khalil 2-1 Markaz Askar). A Division B de 2009/10 é a 2ª divisão ("Markaz Askar Promoted"). Os 12
  rebaixados estão certos.
- 2011/12: a tabela do Soccerway (90 jogos) é igual à da RSSSF clube a clube. Isso decide a divergência com a Wikipédia
  (Jabal Al-Mukaber x Thaqafi Tulkarm) a favor da RSSSF, como a coleta escolheu.

**Ordem (D-263, D-268; RC5-597).** Todas as temporadas com tabela são de pontos corridos numa fase só. Não se aplica.

## C. Jogos
- **Varredura:** `revisao/PLE1/varredura_pacote.py`, saída `varredura.txt`. Achou "na classificação sem jogar" e "fase sem
  jogos" nas edições só com a tabela (1976/77 a 1997, 2006/07, 2010/11, 2011/12), e o par de 2009/10 com o mesmo mando, que já
  está na D-266.
- **Soccerway** (`revisao/PLE1/comparar_soccerway.py`, fonte nova), **PLE1-004 (`nao-e-erro`):**
  - 2019/20: 107 de 107 iguais;
  - 2021/22: 101 de 104 iguais;
  - 2022/23: 106 de 106 iguais.
- **PLE1-001 (média):** 2021/22, rodada 12. A página dá "[Feb 28]" e, logo abaixo, "[Jan 29]". O ogol e o Soccerway dão
  28/01/2022 aos 3 jogos do "[Feb 28]". O pacote tem 28/02, que cai depois da rodada 16.
- **PLE1-002 (média):** o Soccerway tem os 90 jogos de 2011/12 e 105 dos 132 de 2010/11, com a data. O pacote não tem jogos
  nesses anos.
- O Soccerway não tem as temporadas anteriores a 2010/11 (404). Ficam de fora 2005/06 e 2008/09.

## D. Gols e artilheiros
- Nenhuma fonte tem os autores nem os artilheiros. Está certo.

## E. Clubes
- Nenhum clube da Palestina no banco, nenhum homônimo nos outros pacotes.
- O Soccerway confirma as identidades: "Al Amari" = Markaz Shabab Al-Am'ari, "Merkaz" = Markaz Balata, "Albirah" = Mosaset
  Al-Bireh, "Wadi Al-Nes" = Taraji Wadi Al-Nes, "Palestinian Forces" = Al-Quwaat Al-Falistinia.

## F. Painel
- Não se aplica: a liga não está no banco nem no site.

## Fechados por falta de prova (D-266)
- **Não aceito** o de 2010/11 e 2011/12 ("Soccerway não mostra os jogos"): no endereço novo
  (int.soccerway.com/palestine/west-bank-league-AAAA-AAAA/results/) os jogos aparecem (PLE1-002).
- Aceitos: 2005/06 (o Soccerway não tem), as tabelas de 1976/77 a 1997 e o mando de 2009/10.

## Arquivos
- Scripts em `revisao/PLE1/`: `comparar_soccerway.py`, `varredura_pacote.py` (e `varredura.txt`), `baixar.py`.
- Usados também: `revisao/MNG1/tabelas_rsssf.py`, `clubes_banco.py` e `homonimos_pacotes.py`.
- Cache: `data/cache/revisao/PLE1/` (Soccerway, Wikipédia de e ar).
