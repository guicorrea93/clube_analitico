"""Supercopa de Venezuela (ven-supercopa): jogo único entre o campeão da Liga FUTVE e o campeão da Copa Venezuela da
temporada anterior, desde 2025 (fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em 23/12/2026).

- 2025: Deportivo Táchira 1-1 Deportivo La Guaira (após a prorrogação; 1-4 nos pênaltis), 22/03/2025, no Polideportivo de
  Pueblo Nuevo (San Cristóbal). A RSSSF não tem o jogo (nem a venez2025.html da ven-1, nem a lista venezcuphist.html, que
  só conhece a Copa de Campeones 1965): vem da página da edição na Wikipédia em espanhol (ficha {{Partidos}}), conferida
  com a página em inglês (mesma data, placar, prorrogação, pênaltis, estádio e árbitro).
- 2026: sem jogo. A Universidad Central ganhou a Liga FUTVE 2025 e a Copa Venezuela 2025 e recebeu o título sem final
  (Wikipédia em espanhol: "No se disputó final por ser campeón absoluto"; em inglês: "Match cancelled"; ref. Liga FUTVE,
  30/05/2026). Edição com campeão e sem vice.
- Fora: a Copa de Campeones 1965 (Deportivo Galicia 1-2 Valencia), que a Wikipédia em espanhol trata como antecedente e
  não conta no palmarés (fica para depois, como competição à parte, pelo precedente argentino).

Páginas guardadas em data/coleta/ven-supercopa/wikipedia/ (coleta/ven-supercopa/baixar_wikipedia.py). Clubes: os da Copa
Venezuela (coleta/ven-copa/clubes_copa.py, que inclui os da ven-1). Pacote pelo importador comum das copas
(coleta/comum-sulamerica/copa_rsssf.py).

Uso: python coleta/ven-supercopa/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "ven-copa"))
sys.path.insert(1, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(2, str(AQUI.parent / "ven-1"))
import autores  # noqa: E402  (o da ven-1)
import rsssf_sul  # noqa: E402
from clubes_copa import CLUBES, clube  # noqa: E402  (os da ven-copa, com os da ven-1)
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402
from ler_rsssf import linhas  # noqa: E402  (o da ven-1; nenhuma edição lê a RSSSF)

SLUG = "ven-supercopa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
FIN = "Final"
FASES = [(r"^Final:?$", FIN)]


def _limpa(s: str) -> str:
    """Texto de um campo da ficha: sem links, negrito e modelos."""
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^{}]*\}\}|'''?|<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def _ficha_2025():
    """(linha da ficha {{Partidos}} na página, campo(nome) -> texto limpo, campo_cru(nome) -> wikitexto do campo) do jogo
    de 2025 na Wikipédia em espanhol (es_2025.txt)."""
    t = (WIKI / "es_2025.txt").read_text(encoding="utf-8")
    ini = t.index("{{Partidos")
    bloco = t[ini:t.index("\n}}", ini)]
    cru = lambda c: re.search(rf"^\|{c}\s*=\s*(.*)$", bloco, re.M).group(1)
    return t[:ini].count("\n"), lambda c: _limpa(cru(c)), cru


def _wiki_2025() -> list[rsssf_sul.Jogo]:
    """O jogo de 2025 pela ficha {{Partidos}} da Wikipédia em espanhol. A ficha dá "22 de marzo" sem o ano (o ano vem do
    título da página e do texto, edição 2025); os pênaltis vêm de "resultado penalti" do ponto de vista do mandante
    (1 – 4: o La Guaira ganhou). Hora, estádio e cidade vão nos atributos do Jogo (o copa_rsssf.py os grava nos jogos
    do extras); o árbitro, na observação."""
    linha, campo, cru = _ficha_2025()
    gm, gv = map(int, re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", campo("resultado")).groups())
    pm, pv = map(int, re.fullmatch(r"(\d+)\s*[–-]\s*(\d+)", campo("resultado penalti")).groups())
    assert campo("fecha") == "22 de marzo" and campo("prórroga") == "sí", (campo("fecha"), campo("prórroga"))
    gol = lambda c: "; ".join(f"{n.strip()} {m}" for n, m in re.findall(
        r"([^{}]+?)\s*\{\{gol\|([\d+]+)\}\}", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", cru(c))))
    gols = f"{gol('goleslocal')} - {gol('golesvisita')}"
    j = rsssf_sul.Jogo(linha, campo("local"), campo("visita"), gm, gv, data="2025-03-22", fase=FIN, pen_m=pm, pen_v=pv,
                       prorrogacao=True, nota=f"após a prorrogação; árbitro: {campo('árbitro')}", gols_texto=gols,
                       local=f"{campo('estadio')}, {campo('ciudad')}", texto=f"wiki-es_2025:{linha}")
    j.hora, j.estadio, j.cidade = campo("hora"), campo("estadio"), campo("ciudad")   # hora local (UTC-4)
    return [j]


_SV = "Supercopa de Venezuela"
EDICOES = [
    EdicaoCopa("2025", 2025, 2025, f"{_SV} 2025", [], fase_padrao=FIN, extras=_wiki_2025,
               obs="1ª edição: Deportivo Táchira (campeão da Liga FUTVE 2024) x Deportivo La Guaira (campeão da Copa Venezuela "
                   "2024), 22/03/2025, no Polideportivo de Pueblo Nuevo (San Cristóbal); 1-1 após a prorrogação e 1-4 nos "
                   "pênaltis. Jogo da Wikipédia em espanhol (página da edição), conferido com a em inglês; a RSSSF não tem a "
                   "edição"),
    EdicaoCopa("2026", 2026, 2026, f"{_SV} 2026", [], fase_padrao=FIN, campeao_fonte="Universidad Central",
               fonte_titulo="Wikipédia (es)",
               obs="sem jogo: a Universidad Central ganhou a Liga FUTVE 2025 e a Copa Venezuela 2025 e recebeu o título sem "
                   "final (Wikipédia em espanhol: \"No se disputó final por ser campeón absoluto\"; em inglês: \"Match "
                   "cancelled\"; ref. Liga FUTVE, 30/05/2026); sem vice"),
]

COMPETICAO = {
    "slug": SLUG, "nome": _SV, "nome_curto": "Supercopa de Venezuela", "rotulo_painel": "Supercopa de Venezuela",
    "menu_painel": "Venezuela · Supercopa", "do_painel": "da Supercopa de Venezuela", "o_painel": "a Supercopa de Venezuela",
    "observacao": "Jogo único entre o campeão da Liga FUTVE e o campeão da Copa Venezuela da temporada anterior, desde 2025, "
                  "abrindo a temporada. Em 2026 a Universidad Central, campeã das duas, levou o título sem jogo. A Copa de "
                  "Campeones de 1965 (Valencia campeão), que a Wikipédia em espanhol trata como antecedente, não entra. A "
                  "RSSSF não tem a competição: o jogo vem da Wikipédia.",
    "tipo": "copa", "nivel": None, "pais": "VEN", "pais_nome": "Venezuela", "regiao": None, "confederacao": "CONMEBOL",
}

# Wikipédia em espanhol, "Supercopa de Venezuela" (Historial e Palmarés)
CAMPEOES_WIKI = {"2025": "Deportivo La Guaira", "2026": "Universidad Central"}


def copa() -> Copa:
    return Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
                autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesv/{pagina}.html")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(copa(), RELATORIO)
