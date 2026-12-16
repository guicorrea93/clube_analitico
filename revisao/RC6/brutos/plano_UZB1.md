# Plano de correção: Campeonato Uzbeque (uzb-1), 1ª revisão de 16/12/2026

A uzb-1 não está no banco local, nem em painel/dados/, nem no site: nada está no ar. Pela regra de 16/12, só entra no site
depois do alto consertado.

## coleta-asia

### Antes de ir ao site (alto)
1. coleta/uzb-1/importar.py classificacao() (variável caiu): **UZB1-001** (2005: "play-off" com hífen marca dois
   rebaixados que ficaram). Na mesma passada: **UZB1-011** (readmitidos de 2001 e 2004 sem marca, com nota) e
   **UZB1-012** (rebaixados pela repescagem e por licença: 2004, 2017, 2021, 2022, 2024).

### Código que se repete (mesma família da tha-1, mas-1 e aus-1; corrija antes da próxima liga)
2. importar.py edicao(), troca de datas ogol x RSSSF: **UZB1-006** (74 datas do ogol contra RSSSF + transfermarkt; 2020
   inteiro com a data do 1º dia da rodada; a data também quando o placar é trocado) e **UZB1-007** (2015: não trocar
   quando outra fonte confirma o ogol).
3. explicacoes.py JOGO_CORRIGE: **UZB1-008** (2011 e 2019: corrigir o mando, não o placar).
4. ler_rsssf.py _data() / mes_dia(): **UZB1-009** (cabeçalho de vários dias em 1997 e 1998; RC5-129).
5. importar.py (artilheiros.csv): **UZB1-013** (juntar grafias; 2004 e 2005 pela RSSSF + ru) e **UZB1-021** (1995, 2000,
   2024, D-75).
6. fontes.py ogol(): **UZB1-020** (hora em Brasília).
7. importar.py classificacao() (textos): **UZB1-018** (saídas e readmissões com nota), **UZB1-019** (motivo das punições).

### Dados desta liga
8. explicacoes.py CONSERTA_TEXTO / JOGO_CORRIGE: **UZB1-003** (2000 rodada 26 = Sogdiana x Zarafshon), **UZB1-002** (2001:
   rodadas 2, 10, 26 e 34), **UZB1-004** (3 mandos de 2002 e 2005), **UZB1-005** (2011 Qizilqum 1-4 Bunyodkor e 2012
   Bukhara 2-0 Andijon; tirar as duas linhas do TABELA_RSSSF), **UZB1-015** (1997 Atlaschi e Khorazm), **UZB1-022** (1995).

### Depois da decisão do Guilherme
9. UZB1-D2 (matriz da Wikipédia ru): **UZB1-014** (89 jogos que faltam) e o resto de **UZB1-002**.
10. UZB1-D1 (coleta/uzb-1/clubes_uzb.py): **UZB1-010** (separar Chirchiq e Kimyogar Chirchiq), **UZB1-024** e
    **UZB1-025** (só notas, se ficar como está).

### Sem ação por ora
- **UZB1-016** (1994 e 2002, RSSSF x ru, sem 3ª fonte) e **UZB1-017** (ordem entre empatados, D-19).

## banco-painel
- **UZB1-023** (país novo UZB e a bandeira na carga).
