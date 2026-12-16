# Plano de correção: Campeonato Zambiano (zam-1), 1ª revisão (16/12/2026)

Todos são da coleta-africa, fora o ZAM1-027 (banco-painel). Nada está no ar (a zam-1 só está no banco local).

## coleta-africa

### 1. Código comum `coleta/comum-africa/rsssf_africa.py` (vale para as próximas ligas)
- ZAM1-002, ZAM1-003, ZAM1-007: `linha_tabela` descarta a linha com V+E+D != J (l.116); guardar com aviso. Altas de 1997 e 1999.
- ZAM1-010: cabeçalho de rodada sem data ("Week 28") deve zerar a data corrente (mesmo conserto do RC5-083/LBY1-017).

### 2. `coleta/zam-1/importar.py`
- ZAM1-001 e ZAM1-005 (altas): vice só de fonte (dicionário VICE: 1962 pela ZAM1-D2, 1963 e 1964 Roan United, 1982
  Mufulira Blackpool; sem vice em 1965, 1967, 1971, 1973, 1975, 1976, 1980); nunca da classificação calculada.
- ZAM1-006: `podio()` não renumera as posições das classificações parciais.
- ZAM1-004 (alta): ler a linha "Relegated: ..." (1986; 1981 na observação) — conserto do LBY1-001.
- ZAM1-008: 2019, 3º lugar pelo jogo do 3º lugar e eliminados por pontos (CIV1-019, D-02 A).
- ZAM1-012: artilheiros pela D-75 (lista da RSSSF conferida com a en), sem a contagem; ZAM1-D3 para 2003-2008.
- ZAM1-021, ZAM1-022, ZAM1-025, ZAM1-028: datas de 2017 (Soccerway), notas, ordem de 2013, esperados de 2019/20.

### 3. `coleta/zam-1/ler_rsssf.py`
- ZAM1-009: FASES não pode transformar "Final Round"/"final round" em "Fase final" (1981, 1997, 2019/20).
- ZAM1-011: tirar o jogo repetido de 2000 (zamb00:104).

### 4. `coleta/zam-1/clubes_zam.py` (depois da ZAM1-D1)
- ZAM1-013 a ZAM1-020: juntar Broken Hill/Kabwe Warriors, Bancroft North End/Konkola Blades, Profund/NAPSA, Prison/FC
  Leopards, Chibuluma/Kalulushi Modern Stars, Lusaka/Kafue Celtic; separar Ndola FC e Nkwiza (Kitwe).

### 5. `coleta/zam-1/edicoes.py` e `conferir.py`
- ZAM1-023 (num_clubes das parciais), ZAM1-024 (3 pontos desde 1988), ZAM1-026 (nota de 1998), ZAM1-007 (obs de 1979),
  ZAM1-028 (conferir 2000 e 2001 com a tabela).

## banco-painel
- ZAM1-027: bandeira zm.png antes de pôr a zam-1 na LIBERADAS (só depois dos altos consertados, regra de 16/12).

## Fontes novas a usar
- Soccerway (2006 a 2025/26) para datas; Wikipédia en (artigo da liga e temporadas 2014+) e zambianfootball.co.zm para
  artilheiros, vice de 1962 e identidades.
