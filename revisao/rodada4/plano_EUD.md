# Plano de correção — grupo EUD (nor-1, den-1, sui-1, aut-1), 03/12/2026

Ordem: gravidade x tamanho x custo. Fontes novas: rsssf.no, haslund.info, transfermarkt, da/de/it.wikipedia (ver fontes_EUD.md).

## coleta-europa

### Regra comum (antes da próxima liga): `clubes_de` dos importadores
- NOR1-002, SUI1-001, AUT1-001 (alta): `coleta/nor-1/importar.py` (l. ~564), `coleta/sui-1/importar.py` (l. 791), `coleta/aut-1/importar.py` (l. 582); o `den-1` (l. 636) tem o mesmo código, mas não deu erro. Montar `clubes_de` só com a tabela da 1ª divisão da temporada seguinte; rodar `python -I revisao/EUD/rebaixados.py` para conferir (deve sobrar só a era sem rebaixamento e as trocas de licença).
- AUT1-002 (alta): `coleta/aut-1/importar.py`, `NAO_REBAIXADOS` (Innsbruck 1985/86, 1991/92, 1992/93; depende da decisão AUT1-007a); Mattersburg 2019/20 com observação.

### `coleta/den-1/importar.py`
- DEN1-001 (media): `DECIDIDOS` para 1951/52 (AB x Skovshoved, Skovshoved x B 1903) e 1965 (B 1913 x B 1909), números oficiais na classificação (haslund.info, da.wikipedia).
- DEN1-002 (media): leitura de `dentops.html` (clube sem a cidade: "Frem Kobenhavn" -> Frem; "B 1909 Odense" -> B 1909).
- DEN1-003 (baixa): artilheiros de 11 temporadas pela da.wikipedia.
- DEN1-004 (baixa): datas de 1945/46-1990 pelo haslund.info (`baixar.py` + `importar.py`).
- DEN1-006 (decisão): `coleta/comum-europa/clubes_den.py`.

### `coleta/nor-1/importar.py`
- NOR1-001 (media): criar `DECIDIDOS` (Vålerenga x Kongsvinger 1996) e a classificação oficial (rsssf.no, no.wikipedia).
- NOR1-003, NOR1-004, NOR1-005, NOR1-006 (baixa): mando 1971, 7 datas confirmadas por duas fontes, ordem 1973, artilheiros (3ª fonte).

### `coleta/sui-1/rsssf_sui.py` e `importar.py`
- SUI1-002 (media): ano dos jogos de julho (1925/26, 1931/32, 1932/33), datas dos replays de 1906/07, W.O. sem data em 1918/19.
- SUI1-003 (baixa): `CORRIGE_OGOL` com as datas dos adiados (2004/05 R21, 2014/15 R11).
- SUI1-004 (baixa): rodadas duplicadas de 1952/53-1958/59 (RSSSF/jornal).
- SUI1-005, SUI1-006, SUI1-008 (baixa): 2º lugar dividido, artilheiros em dúvida, linha do Xamax 2011/12 sem números.
- SUI1-007 (decisão): `coleta/comum-europa/clubes_sui.py`.

### `coleta/aut-1/importar.py` e `coleta/comum-europa/clubes_aut.py`
- AUT1-003 (media): `clubes_aut.py`, separar o SC Wiener Neustadt (2009-2015) e juntar 1950/51-1966/67 no 1. Wiener Neustädter SC.
- AUT1-004 (media): datas de 1995/96 (transfermarkt); 1926/27 e 1943/44 a conferir.
- AUT1-005, AUT1-006 (baixa): artilheiros 1911/12-1919/20 (de.wikipedia); textos do formato 1985/86-1987/88 e "punições".
- AUT1-007 (decisão): `clubes_aut.py`.
- Já registrados antes (não repetir): CL4-023 (SVS Linz x LASK 1960/61-1963/64, confirmado de novo pela RSSSF oost61: os 12 jogos "SVS Linz" que diferem são os do LASK) e CL4-037.

## banco-painel
- NOR1-007 (baixa): mostrar a observação da edição (1987, pênaltis) — `gerar_dashboard_v2.py` (NOTAS) e `painel/index.html` (cp-nota).
- NOR1-008, DEN1-005, SUI1-009, AUT1-008 (baixa): escudos (`baixar_escudos.py`, PAGINAS): KB, Nykøbing FC/B 1901, B 1913, Randers Freja, Old Boys Basel, Étoile-Sporting, Brühl, Anglo-American; trocar os de Sandefjord BK e Nicholson Viena; nome da época (D-03) nas telas de edição.
