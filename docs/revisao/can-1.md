# Revisão: Campeonato Canadense (`can-1`)

Revisão da 4ª rodada (grupo CCA), 03/12/2026. Prefixo dos achados: `CAN1-`. Agente dono: coleta CONCACAF.

**Resumo.** Os 15 campeões e vices estão certos e os placares da CPL batem com o transfermarkt (364 de 364). Os quatro avisos
do painel são erro do pacote: o leitor de tabelas joga fora linhas com número no nome ("Vancouver 86ers", "York 9 FC") ou com
soma errada (Toronto 1988). 7 achados abertos: 2 altos, 3 médios, 2 baixos (mais 1 `nao-e-erro`).

Pacote, banco e site iguais: 15 edições, 922 jogos, 28 clubes.

## A. Edições e títulos

- Escopo (decisão de 25/11): CPSL 1983, CSL 1987-1992 e CPL 2019-2026; NSL, Canadian Championship e canadenses da MLS fora.
- **Campeões e vices (15):** contra a RSSSF `canchamp` e a Wikipédia en (CPSL 1983, temporadas do CSL, "CPL results by
  year"): 15/15. 2025 Atlético Ottawa x Cavalry e 2026 Cavalry x Atlético Ottawa conferem; o campeão é o da final (North
  Star Cup), não o da fase regular (CPL Shield). CAN1-008 (`nao-e-erro`).

## B. Classificação

- **Avisos do painel:**
  - 1987 (Vancouver Whitecaps jogou e não está na tabela): **ERRO DO PACOTE**; e de 1988 a 1992 o Vancouver aparece sem
    campanha — **CAN1-001** (alto, no ar);
  - 1988 (Toronto Blizzard (CSL)): **ERRO DO PACOTE** (soma errada na RSSSF; a Wikipédia tem 8-13-7) — **CAN1-003**;
  - 2019 e 2020 (Inter Toronto): **ERRO DO PACOTE** (York9 fora da tabela; em 2019 era o 3º) — **CAN1-002** (alto).
- "Punições" de 1987 e 1990 que são erro de digitação da RSSSF — **CAN1-004**; as de 1992 (London e Toronto -3) são reais.
- Amostra contra a Wikipédia en: 1983, 1987, 1988, 1990, 1992 (CSL), 2019 e 2020 (CPL): fora os achados, iguais (2019:
  Cavalry 62, Forge 56, Edmonton 32, Pacific 31, HFX e Valour 28).
- 1983 (temporada abandonada): a tabela é a do abandono, com o campeão dos playoffs (Edmonton Eagles): certo.

## C. Jogos

- CPL contra o transfermarkt: 2020 (28), 2021 (112), 2024 (112) e 2026 (112, a temporada que veio só do ogol): 364/364
  placares iguais; datas exatas em 2021, quase todas em 2020 e 2024; em 2026, 4 jogos com 2 dias de diferença — **CAN1-007**.
- CSL 1987-1992: só os playoffs, conferidos por amostra com a Wikipédia en (mandante = o "at" da RSSSF): ok.
- Datas dos playoffs da CPL (2019, 2022-2024) com o dia do último jogo da fase regular — **CAN1-005** (mesma causa do
  USA1-005 e MEX1-005). 2025: playoffs sem data.

## D. Gols e artilheiros

Sem autores e sem artilheiro (limite da RSSSF); a Wikipédia en e o canpl.ca têm a artilharia da CPL — **CAN1-006**.

## E. Clubes e escudos

- Identidades: Vancouver 86ers = Vancouver Whitecaps (o cadastro da MLS no `usa-1`, decisão de 25/11); York9 / York United
  = Inter Toronto; National Capital Pioneers = Ottawa Intrepid; Calgary Kickers = Calgary Strikers (1989); Kitchener
  Spirit = Kickers; Toronto Blizzard (CSL) separado do da NASL; Hamilton Steelers do CPSL e do CSL num cadastro (a Wikipédia
  en trata como o mesmo clube, 1981-92). Certas.
- País CAN em todos. Escudos: só o Vancouver (já registrado em CL4-035; não repetido).

## F. Painel (site)

Telas: 1988 Classificação (Vancouver campeão sem campanha e Toronto no fim com '—'), 2019 Classificação, 1987 Jogos. Sem tela
quebrada além dos achados.

## Perguntas ao Guilherme

Nenhuma.

Fontes: Wikipédia en (Canadian Professional Soccer League (1983), temporadas 1987/1988/1990/1992 do CSL, Canadian Premier
League, temporadas 2019/2020/2025 da CPL), transfermarkt.us (`/canadian-premier-league/gesamtspielplan/wettbewerb/CDN1/
saison_id/AAAA`: o saison_id é o ano anterior), RSSSF (para achar a causa).
