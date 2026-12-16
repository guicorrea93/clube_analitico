# Plano da `sen-1` (1ª revisão, 16/12/2026)

## coleta-africa

Antes de publicar (altos):
1. SEN1-001 (8 rebaixados de 1993/94 e 1996, listas "Relegated:" por grupo): conserto comum do LBY1-001 em
   coleta/comum-africa/rsssf_africa.py, ou SITUACAO_FIXA em coleta/sen-1/importar.py.
2. SEN1-002 (1993/94: classificação calculada com 11 jogos): coleta/sen-1/importar.py (SO_CAMPEAO ou classificação
   incompleta pela D-142 A, com os rebaixados do SEN1-001 no fim).

Depois (médios), por arquivo:
- coleta/sen-1/edicoes.py: SEN1-003 (2 pontos em 1991/92).
- coleta/sen-1/importar.py: SEN1-004 (tabela publicada de 2019/20, TABELAS_CLASS).
- coleta/comum-africa/rsssf_africa.py: SEN1-005 (decisão revogada, oficial()), SEN1-007 (datas de cabeçalho sem data ou
  com texto, BOT1-006).
- coleta/sen-1/explicacoes.py / ler_rsssf.py: SEN1-006 (1999, Ndiambour -> Niayes), SEN1-008 (2009, Jun 13 -> Jul 13).
- coleta/sen-1/clubes_sen.py, depois das decisões: SEN1-021 a SEN1-024 (D1 a D4).

Baixos: SEN1-009 (mando 2013), SEN1-010 (D-02, junto com o CIV1-019), SEN1-011 (bt/lt, CIV1-014), SEN1-012 (rodada
herdada, CGO1-023), SEN1-013 (nota em duas colunas, RC5-122), SEN1-014 (artilheiros, D-75), SEN1-015 (nome da época
1968/1979), SEN1-016 (rótulo 1989/90), SEN1-017 (1988/89, só a fr), SEN1-018 (observações), SEN1-019 (cidades).

## banco-painel
- SEN1-020: bandeira painel/bandeiras/sn.png antes de publicar.

Fontes novas: Soccerway (2010/11 a 2025/26), Wikipédia fr (Tableau d'honneur e artigos de clubes), transfermarkt
(lista de campeões). Ver fontes_SEN1.md.
