"""Edições da Chatham Cup (nzl-copa), a copa nacional da Nova Zelândia, de 1923 a 2026. Escopo aprovado pelo Guilherme em
16/12/2026, depois de pesquisa a fundo:
- todas as edições, salvo as que não houve: 1937 (poucos inscritos), 1941-1944 (guerra) e 2020 (covid); a de 2021 teve a
  final em março de 2022 e fica como "2021";
- todas as fases que as fontes têm, das eliminatórias regionais à final;
- 1952: taça dividida entre North Shore United e Western: a edição fica sem campeão (D-31);
- jogo desempatado nos escanteios ou no cara ou coroa: empate, com quem passou na observação; os jogos repetidos e as finais
  de ida e volta (1986-1988) são jogos separados.
Coleta em três partes, cada uma com o seu commit: 1923-1964 (fonte principal: Wikipédia), 1965-1997 e 1998-2026 (fonte
principal: Ultimate NZ Soccer, com data, estádio e autores da RSSSF e da Wikipédia). Parte 1 no GitHub em 16/12 (e5a7c3af);
parte 2 (1965-1997) pronta em 16/12; as finais de ida e volta (1986-1988) entram como os dois jogos (o Ultimate NZ Soccer
dá o agregado numa linha só, que sai).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "nzl-copa"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

SEM_EDICAO = {1937: "poucos inscritos (12)", 1941: "guerra", 1942: "guerra", 1943: "guerra", 1944: "guerra", 2020: "covid-19"}
PARTE_1 = range(1923, 1965)
PARTE_2 = range(1965, 1998)
ANOS = [a for a in (*PARTE_1, *PARTE_2) if a not in SEM_EDICAO]   # as edições já coletadas; a parte 3 entra aqui
SEM_CAMPEAO = {1952: "taça dividida entre North Shore United e Western (1-1 depois da prorrogação, que contava gols e "
                     "escanteios; empatado também nos escanteios): a edição fica sem campeão (D-31)"}
