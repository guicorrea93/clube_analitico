# 3º nível colombiano (Primera C) — coleta de dados

Gerado por `python coleta/col-3/importar.py`. Pacote em `data/coleta/col-3/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** a Categoría Primera C. **Edições:** 23: 1991-2010, uma por título da lista da RSSSF (`col3champ.html`, com o vice; 1992, 2002 e 2005 "not played"), e 2021-2026, de volta como torneio nacional amador sem acesso (cerca de 200 clubes por ano), com o campeão e o vice da ficha da Wikipédia em espanhol. Até 2002 o campeão subia à Primera B; de 2003 a 2010, sem acesso.

**Edições sem jogos (21):** todas menos 2000 (2 jogos e a tabela do começo de um grupo semifinal) e 2007 (2 dos 6 jogos do grupo final, com as tabelas); 2003 tem só a tabela do torneio final.

**Divergências com a Wikipédia em espanhol (fica a RSSSF):** a Wikipédia dá campeão em 1992 (Deportes Quindío B), 2002 (Expreso Rojo) e 2005 (La Tebaida FC), com o El Tiempo como fonte, anos que a RSSSF marca como não disputados; em 2000 dá o El Cerrito FC (a RSSSF, o Chicó FC); em 1999, o Deportivo Pereira B (a RSSSF, "Corpereira", a mesma corporação: entra como Deportivo Pereira (reservas)). Terceira fonte pedida.

**Clubes:** a identidade segue a col-2 (`coleta/col-3/clubes_col3.py` encadeia o da col-2). Os times de base dos clubes profissionais ("Millonarios B", "América B") entram como "<clube> (reservas)"; o Chicó FC de 2000 é o Boyacá Chicó (como na col-2).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Millonarios (reservas) | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión Magdalena (reservas) | - |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santa Rosa de Cabal FC | - |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cooperamos Tolima | - |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | América de Cali (reservas) | - |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Escuela Carlos Sarmiento Lora | - |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | América de Cali (reservas) | - |
| 1999 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Pereira (reservas) | - |
| 2000 | 4 | 2 (2) | 3 | 0 | 1 / 0 | Boyacá Chicó | - |
| 2001 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Independiente Medellín (reservas) | - |
| 2003 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Once Caldas (reservas) | - |
| 2004 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Cali (reservas) | - |
| 2006 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Paz y Futuro | - |
| 2007 | 4 | 2 (2) | 6 | 0 | 0 / 0 | Boca Juniors de Soledad | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Millonarios (reservas) | - |
| 2009 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Palmares FC | - |
| 2010 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Electrohuila FC | - |
| 2021 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Filipenses | - |
| 2022 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Total Soccer | - |
| 2023 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Total Soccer | - |
| 2024 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Equipo Azul | - |
| 2025 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Equipo Azul | - |
| 2026 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Equipo Azul | - |

## Conferência e correções, edição a edição

### 1991

- Divergências de 1 gol ou de um resultado em 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (sem outra fonte com os jogos).
- só o campeão e o vice (lista da RSSSF)

### 1993

- só o campeão e o vice (lista da RSSSF)

### 1994

- só o campeão e o vice (lista da RSSSF)

### 1995

- Diferenças de gols nos grupos e no hexagonal final: a tabela da Wikipédia em espanhol não bate com os resultados da própria página; a tabela do hexagonal é a mesma na RSSSF (col95:65), então o erro está nos placares da Wikipédia. Sem outra fonte com os jogos.
- só o campeão e o vice (lista da RSSSF)

### 1996

- só o campeão e o vice (lista da RSSSF)

### 1997

- Diferenças de 1 a 3 gols no hexagonal: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- só o campeão e o vice (lista da RSSSF)

### 1998

- só o campeão e o vice (lista da RSSSF)

### 1999

- Quadrangulares semifinais: a página da Wikipédia traz 21 dos 24 jogos (faltam jogos do grupo A); a fase regular não tem jogos em nenhuma fonte (só os quadrangulares e o quadrangular final).
- só o campeão e o vice (lista da RSSSF)

### 2000

- Girardot FC x El Cóndor (col00:1165): a página da RSSSF diz que a vitória de 0-2 dada ao El Cóndor foi anulada ("temporary award ... revoked") e fica o 1-0 do campo; a tabela da página ainda conta o 0-2.
- só o começo do grupo A da semifinal (a página foi feita antes do fim do torneio)

### 2001

- só o campeão e o vice (lista da RSSSF)

### 2003

- só a tabela do torneio final (em Manizales); sem acesso à Primera B de 2003 em diante

### 2004

- só o campeão e o vice (lista da RSSSF)

### 2006

- só o campeão e o vice (lista da RSSSF)

### 2007

- as tabelas dos grupos e 2 dos 6 jogos do grupo final (em Barranquilla)

### 2008

- Copa Premier I, quadrangulares: diferença de 1 gol entre Leones FC (Deportivo Rionegro) e Valledupar FC num jogo da página da RSSSF.
- só o campeão e o vice (lista da RSSSF)

### 2009

- só o campeão e o vice (lista da RSSSF)

### 2010

- só o campeão e o vice (lista da RSSSF)

### 2021

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol

### 2022

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol

### 2023

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol

### 2024

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol

### 2025

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol

### 2026

- torneio nacional amador, sem acesso (cerca de 200 clubes): só o campeão e o vice, pela ficha da Wikipédia em espanhol; D-30: terminou em 2026

