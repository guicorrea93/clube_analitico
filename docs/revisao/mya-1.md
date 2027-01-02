# Revisão: Campeonato Birmanês (`mya-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS24, prefixo `MYA1`. Revisei o pacote **do commit c73160932** (30/12,
"mya-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`, não do disco. É o último commit do pacote
no origin/main.

Achados com prefixo `MYA1`: 6 no total.
- Nenhum alto.
- 1 médio, 2 baixos abertos e 3 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma.

**Resumo.**
- **O que está certo:**
  - os 30 campeões e os vices, contra a Wikipédia en;
  - os 24 rebaixados, edição a edição, com os casos fora do padrão anotados;
  - 756 jogos contra o transfermarkt (fonte nova): 753 placares iguais, e as 3 diferenças são erro do transfermarkt.
- **Problemas:**
  - 182 pares de grafias do mesmo jogador, no mesmo clube e temporada, não foram juntados, e isso muda somas de gols
    (MYA1-001);
  - faltam 3 artilheiros com duas fontes (MYA1-002);
  - o marcador de homônimo "(2)" da Wikipédia ficou no nome (MYA1-003).
- **Pode subir pelo c73160932?** Sim. Não há alto.
- **No ar:** nada. A `mya-1` não está no banco nem no site.

## Pacote
- **Números:** 30 edições (1995/96 a 2025/26; 2021 não houve; 9 sem jogos), 2.192 jogos, 4.052 gols com autor, sem
  cartões, 45 clubes, 301 linhas de tabela publicada e 1 artilheiro.
- **Varredura** (`revisao/MYA1/varredura_pacote.py`; saída `varredura.txt`):
  - "mesmo mando repetido" em 2009/10 (20 pares), 2010 (12) e 2011 (1): já na PENDENCIAS;
  - 2008/09 tem só 5 clubes na classificação, de 14: a tabela de março, já explicada.
- **Consistência** (`consistencia.txt`):
  - nenhum gol com autor acima do placar e nenhum "awd" sem placar;
  - as tabelas de 2005/06 em diante fecham com os jogos; 2002/03 a 2004/05 têm jogos parciais, como já anotado;
  - os nomes com "(1)" e "(2)" estão no MYA1-003.
- **D-228:** nenhum intervalo.

## A. Edições e títulos
- **MYA1-005 (`nao-e-erro`):** batem com as duas listas da Wikipédia en:
  - os 30 campeões e os vices, contra a lista "Winners" da Myanmar Premier League (1996 a 2009);
  - contra a tabela "Champions" da Myanmar National League (2009/10 a 2025/26).
  - Delta United = Ayeyawady e Kanbawza = Shan United estão nos nomes_fonte.
- 1995/96 a 2001/02 (menos 1999/00) e 2006/07 só têm o campeão, por limite da fonte. A Wikipédia my copia a RSSSF.

## B. Classificação e rebaixados (o foco)
- **MYA1-004 (`nao-e-erro`):** conferi edição a edição contra a RSSSF e o "relegated =" da Wikipédia en. Os casos fora
  do padrão estão todos certos, com nota:
  - 2002/03: o Army e o Electricity eram "Relegated", mas a liga passou a 16 e os dois jogaram 2003/04, então ficam sem
    marca;
  - 2012: os dois abaixo da linha de corte foram para a MNL-2;
  - 2016: só o Horizon (= City Yangon) caiu; o Southern Myanmar escapou com a saída do Zeyar Shwe Myay. A Wikipédia dá
    os dois, a RSSSF explica;
  - 2018: só o Myawady caiu; o GFA ficou;
  - 2020: o Chin United e o Zwekapin desistiram, e os jogos foram anulados (D-18);
  - 2024/25: o Rakhine foi "reprieved".
- A Premier League de Rangum acabou em 2009 ("folded"). Não há rebaixamento pela reforma.
- **Ordem D-263/D-268:** a `mya-1` não tem `parte2.py` nem fases. Nada a registrar.

## C. Jogos e datas
- **MYA1-006 (`nao-e-erro`), amostra transfermarkt** (`revisao/MYA1/tm_amostra.py`; MYA1, saison 2016 a 2019, 2022,
  2024 e 2025; a coleta não usou o transfermarkt): 756 jogos.
  - **Placares:** 753 iguais. As 3 diferenças são do transfermarkt: o 0-3 dado ao contrário em 2017, e dois jogos do GFA
    que o ogol dá como a RSSSF.
  - **Datas:** 737 iguais, 12 com ±1 dia e 7 diferentes, todas conferidas. Os jogos suspensos e completados ficam no dia
    do início (D-259). A 11ª rodada de 2024/25 o transfermarkt põe uma semana depois, e a RSSSF e o ogol concordam
    entre si.
- O 2016-08-13 Ayeyawady 3-1 Zeyar Shwe Myay já está resolvido pela RSSSF e pelo Soccerway.

## D. Gols e artilheiros
- **MYA1-001 (médio), grafias** (`revisao/MYA1/grafias.py`, lista em `grafias.txt`): 182 pares de nomes parecidos no
  mesmo clube e temporada não foram juntados. Uns 80% são o mesmo jogador. Exemplos:
  - 2023: "Bello", "Bello R." e "Racheen Bello";
  - 2017: "Christopher", "Christopher Chizoba" e "Chiristopher Chizoba";
  - 2017: quatro grafias do "Abdulsalam".
  - Juntado, o Bello de 2023 soma 13, o mesmo da Golden Boot da Wikipédia.
- **MYA1-002 (baixa), D-75:** a Golden Boot da Wikipédia e a lista do transfermarkt dão o mesmo artilheiro em:
  - 2017: Keith Martu Nah e Christopher Chizoba, 15;
  - 2019: Win Naing Soe, 18;
  - 2025/26: Sa Aung Pyae Ko, 17.
  - O de 2022 (Yan Kyaw Htwe, 14) tem as duas. 2018 e 2024/25 divergem.
- **MYA1-003 (baixa):** "Nyi Nyi Aung (2)" e "Aung Moe Htwe (1)/(2)" trazem o marcador que a Wikipédia usa para separar
  homônimos. Separar está certo, mas o número não é nome.

## E. Clubes
- `revisao/IRQ1/nomes.py`: nenhum choque. Os nomes de ministério com o país ("Ministry of Commerce (Mianmar)") já evitam
  homônimos. Não há clube birmanês no banco.
- **Fechados por falta de prova** (Myawady x Tatmadaw, Banner x Myanmar Railways, Royal FC x Royal Eleven): aceito.
  - O artigo do Myawady dá a fundação em 2009, pelo Ministry of Defence, depois do fim da Premier League de Rangum.
  - Nenhuma fonte liga os outros pares.

## F. Painel
- A liga não está no banco nem no site.

## Perguntas ao Guilherme
- Nenhuma.

## Fontes
- RSSSF: tablesm/myan98 a myan2027, myanchamp e myanfound (cópias da coleta).
- Wikipédia en: Myanmar Premier League (Winners), Myanmar National League (Champions, Golden Boot) e as temporadas
  (cópias da coleta).
- transfermarkt MYA1: gesamtspielplan e torschuetzenliste (cache em `data/cache/revisao/MYA1/`).
- ogol: as cópias da coleta em `data/coleta/mya-1/ogol/`, para os 3 jogos divergentes.
