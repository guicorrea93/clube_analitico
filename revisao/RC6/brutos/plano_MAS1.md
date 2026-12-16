# Plano de correção — Campeonato Malaio (`mas-1`), 1ª revisão, 16/12/2026

Pacote do commit f3bef587. Nada está no ar (a `mas-1` só está no banco local). Em ordem de prioridade.

## coleta-asia

### `coleta/mas-1/ler_rsssf.py`
1. **MAS1-001** (alta) 1995: regex da tabela com os gols sem traço ("28 20 5 3 46 23 65"). Hoje a linha cai na TABELA_CURTA
   e o V vira pontos.
2. **MAS1-005** (média) 2020 PDRM: pontos com sinal (-1) e ajuste -3.
3. **MAS1-012** (baixa) " og" nos autores: tipo "contra".

### `coleta/mas-1/wiki.py` e `importar.py`
4. **MAS1-002** (alta) 1990: pontos com 2 por vitória (RSSSF e ms), ordem da RSSSF, pontos_vitoria 2.
5. **MAS1-015** (baixa) pontos_vitoria de 1986, 1987, 1995 e 1999 (3) e 1991 (2); num_clubes de 1982.
6. **MAS1-007** (média) 15 datas do ogol: quando o placar vem da RSSSF, a data também; data da RSSSF quando difere por
   mais de 1 dia e o transfermarkt concorda (lista em `revisao/MAS1/datas.txt`). **MAS1-017** (baixa): 3 datas a 1 dia,
   para conferir.
7. **MAS1-016** (baixa) hora do ogol no horário local (UTC+8).
8. **MAS1-011** (média) 2004: normalizar a grafia dos autores antes de somar (Indra Putra 15).
9. **MAS1-021** (baixa) artilheiros de fonte onde duas se conferem (D-75): 1997, 1999 e 2024/25 já; ms + transfermarkt
   de 2005/06 a 2023.

### `coleta/mas-1/importar.py` (situacao) e `explicacoes.py`
10. **MAS1-003** (média) 28 rebaixados sem marca (1988 a 2015), com o motivo; **MAS1-004** (média) 2009 Pahang sem marca,
    com "readmitido"; **MAS1-013** (baixa) 22 saídas com nota.
11. **MAS1-006** (média) 2001 Melaka United 2-1 Kelantan (Soccerway; fecha as duas tabelas).
12. **MAS1-008** (média) 1993 Perak 23-13; **MAS1-014** (baixa) 2013 Perak 7º e PKNS 8º.

### `coleta/mas-1/clubes_mas.py` (depois das decisões)
13. **MAS1-009** (média, MAS1-D2) juntar o Kelantan Darul Naim e o Kelantan The Real Warriors.
14. **MAS1-010** (média, MAS1-D1) "Air Force" 1988 -> ATM.

### Novas fontes (depois da MAS1-D3)
15. **MAS1-022** (baixa) jogos de 1986 a 1992 do dimos; 2012 do transfermarkt (conferir os 6 clubes que não fecham);
    2011 do Soccerway. **MAS1-019** (baixa) 2 jogos de 1989 que diferem do dimos. **MAS1-018** (baixa) 4 mandos
    repetidos de 1997-1998, sem fonte.

## banco-painel
16. **MAS1-020** (baixa) bandeiras my.png, sg.png e bn.png na carga.

## Parar a coleta?
Não é preciso parar. Os erros sérios vêm do leitor da RSSSF da mas-1 (formato de 1995, pontos negativos) e da
tabela da Wikipédia de 1990. Não vão se repetir em outra liga. Mas três defeitos já vieram da tha-1: as datas do ogol
(THA1-009), a hora de Brasília (THA1-012) e os rebaixados sem marca (THA1-015). Convém corrigir essas três lógicas, que a coleta leva de uma liga para a outra, antes
da aus-1.
