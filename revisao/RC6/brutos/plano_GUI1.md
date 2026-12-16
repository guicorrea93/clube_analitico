# Plano de correção: Campeonato Guineense (`gui-1`), 1ª revisão (16/12/2026)

A `gui-1` está no banco local (= pacote) e não está no site. Pela regra de 16/12, só entra na LIBERADAS depois dos 2
altos.

## coleta-africa
1. **Antes de publicar (altos):**
   - GUI1-001 rebaixados de 2004/05 (4), 2008 (2) e 2015/16 (1): `coleta/gui-1/importar.py` (SITUACAO_FIXA,
     parcial_class) e o leitor comum `coleta/comum-africa/rsssf_africa.py` (LBY1-001).
   - GUI1-002 2007 com os rebaixados em 3º e 4º: `importar.py` (parcial_class/podio: posição da página).
2. **Médios, por arquivo:**
   - `coleta/gui-1/explicacoes.py` (CONSERTA_TEXTO/CORRIGE): GUI1-004 ("1t" de 2004/05), GUI1-005 (grupos de 2002 e
     2004/05), GUI1-008 (2017/18 Hafia 3-2 Fello Star), GUI1-009 (2022/23 rodada 22 em maio; Soccerway).
   - `coleta/gui-1/ler_rsssf.py` + `rsssf_africa.py`: GUI1-006 (datas herdadas, LBY1-017), GUI1-007 (o "[tba]" como
     autor; também `coleta/gui-1/autores.py`).
   - `importar.py`: GUI1-003 (vices de 2001 e 2002; 1980-1983 depois da GUI1-D2).
3. **Baixos, junto com a próxima liga:** GUI1-010 (CIV1-019), GUI1-011 (CIV1-014), GUI1-012 (rodada herdada, CGO1-023),
   GUI1-013 (2 datas de 2018/19 pelo Soccerway), GUI1-014 (num_clubes, ZAM1-023), GUI1-015 (3 artilheiros, D-75),
   GUI1-016 (observação do Académie SOAR, `clubes_gui.py`), GUI1-017 e GUI1-020 depois das decisões.

## banco-painel
- GUI1-018 bandeira `painel/bandeiras/gn.png`.

## Decisões
- GUI1-D1 (GUI1-019, GUI1-020), GUI1-D2 (GUI1-003), GUI1-D3 (GUI1-017).
