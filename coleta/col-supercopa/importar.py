"""Superliga de Colombia (col-supercopa): supercopa da Dimayor, 2012-2026 (fase 4 do plano único, letra b; escopo aprovado
pelo Guilherme em 23/12/2026). Ida e volta entre os campeões do Apertura e do Finalización do ano anterior; quando o mesmo
clube ganha os dois (2013, Atlético Nacional) entra o melhor da reclasificación que não foi campeão (Deportivo Cali, 2014);
em 2020 houve um só torneio e a de 2021 foi entre o campeão (América) e o líder da reclasificación (Santa Fe). Decide por
pontos, depois saldo, depois pênaltis, sem gol fora (nas 15 edições o agregado e os pênaltis bastam).

Fonte (importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF "Colombia - List of Superliga Winners" (tablesc/colsupcuphist.html, atualizada em 11/06/2026), em
  data/coleta/col-supercopa/rsssf/ (baixar.py): os 30 jogos, com data sem ano ("First Leg [Jul 18]"), placar e pênaltis;
  sem autores dos gols, estádio nem público;
- Wikipédia em espanhol: palmarés ("Superliga de Colombia", campeões conferidos) e a página de cada edição ("Superliga de
  Colombia <ano>"), em data/coleta/col-supercopa/wikipedia/, usadas para conferir data, mando, placar e pênaltis de cada jogo
  (conferir.py), não como fonte do pacote.

A edição tem o ano do troféu (o da temporada em que foi jogada); os jogos caem todos nesse ano (janeiro ou fevereiro; julho
em 2012, setembro em 2020 e outubro em 2021). Clubes: os do col-1 (coleta/col-1/clubes_col.py), nenhum novo.

Uso: python coleta/col-supercopa/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "col-1"))
import autores  # noqa: E402  (o do col-1)
import rsssf_sul  # noqa: E402
from clubes_col import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

SLUG = "col-supercopa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
PAGINA = RAIZ / "data" / "coleta" / SLUG / "rsssf" / "colsupcuphist.html"
FIN = "Final"
FASES = [(r"^NUNCA$", FIN)]   # ida e volta: tudo é a final (fase_padrao)


def linhas(pagina: str) -> tuple[str, ...]:
    assert pagina == "colsupcuphist", pagina
    return tuple(l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(PAGINA))


# "First Leg [Jul 18]" / "Second Leg [Feb 7]" -> "[Jul 18]" (a data do jogo; o ano vem da edição)
_TROCAS = [(r"^\s*(?:First|Second) Leg\s*(\[[A-Z][a-z]{2} \d{1,2}\])\s*$", r"\1")]


def _trecho(ano: int) -> tuple[str, int, int]:
    """Do título do ano ("2014", sozinho na linha, depois da lista de vencedores) ao título do ano seguinte ou ao fim."""
    ls = linhas("colsupcuphist")
    lista = next(i for i, l in enumerate(ls) if l.strip() == "List of Matches")
    ini = next(i for i in range(lista, len(ls)) if ls[i].strip() == str(ano))
    fim = next(i for i in range(ini + 1, len(ls)) if re.fullmatch(r"20\d\d|About this document", ls[i].strip()))
    return "colsupcuphist", ini + 1, fim


# quem entrou em cada edição (RSSSF, linhas "Apertura/Finalización winners", e a Wikipédia), para a observação
_ENTRADA = {
    2012: "campeões de 2011: Atlético Nacional (Apertura) x Junior (Finalización); jogada em julho de 2012",
    2013: "campeões de 2012: Santa Fe (Apertura) x Millonarios (Finalización); os dois jogos no El Campín",
    2014: "o Atlético Nacional ganhou o Apertura e o Finalización de 2013: entrou o Deportivo Cali, 2º da tabela anual "
          "(RSSSF; 'líder de la reclasificación' entre os não campeões, na Wikipédia); campeão nos pênaltis (4-3)",
    2015: "campeões de 2014: Atlético Nacional (Apertura) x Santa Fe (Finalización)",
    2016: "campeões de 2015: Deportivo Cali (Apertura) x Atlético Nacional (Finalización); ida em Palmira (Estadio "
          "Deportivo Cali)",
    2017: "campeões de 2016: Independiente Medellín (Apertura) x Santa Fe (Finalización)",
    2018: "campeões de 2017: Atlético Nacional (Apertura) x Millonarios (Finalización)",
    2019: "campeões de 2018: Deportes Tolima (Apertura) x Junior (Finalización); Junior campeão nos pênaltis (3-0)",
    2020: "campeões de 2019: Junior (Apertura) x América (Finalización); adiada para setembro de 2020 pela pandemia",
    2021: "em 2020 houve um só torneio: o campeão (América) x o líder da tabela anual / reclasificación (Santa Fe); jogada em "
          "outubro de 2021",
    2022: "campeões de 2021: Deportes Tolima (Apertura) x Deportivo Cali (Finalización); ida em Palmira",
    2023: "campeões de 2022: Atlético Nacional (Apertura) x Deportivo Pereira (Finalización)",
    2024: "campeões de 2023: Millonarios (Apertura) x Junior (Finalización)",
    2025: "campeões de 2024: Atlético Bucaramanga (Apertura) x Atlético Nacional (Finalización); Nacional campeão nos "
          "pênaltis (4-3)",
    2026: "campeões de 2025: Santa Fe (Apertura) x Junior (Finalización); a de 2027 (Junior x Santa Fe, campeões de 2026) "
          "ainda não foi jogada",
}

EDICOES = [EdicaoCopa(str(a), a, a, f"Superliga de Colombia {a}", [_trecho(a)], fase_padrao=FIN, anos_leitura=(a, a),
                      obs=_ENTRADA[a]) for a in range(2012, 2027)]

COMPETICAO = {
    "slug": SLUG, "nome": "Superliga de Colombia", "nome_curto": "Superliga", "rotulo_painel": "Superliga de Colombia",
    "menu_painel": "Colômbia · Superliga", "do_painel": "da Superliga de Colombia", "o_painel": "a Superliga de Colombia",
    "tipo": "copa", "nivel": None, "pais": "COL", "pais_nome": "Colômbia", "regiao": None, "confederacao": "CONMEBOL",
    "observacao": "Supercopa oficial da Dimayor (Superliga Postobón 2012-2015, Superliga Águila 2016-2020, Superliga BetPlay "
                  "desde 2021), em ida e volta entre os campeões do Apertura e do Finalización do ano anterior, desde 2012; "
                  "quando um clube ganhou os dois torneios (2013) ou houve um torneio só (2020), entrou o melhor da "
                  "reclasificación. A edição tem o ano do troféu. Jogos, datas, placares e pênaltis da RSSSF "
                  "(colsupcuphist.html), conferidos com as páginas das edições na Wikipédia em espanhol; sem autores dos "
                  "gols, estádio nem público (a RSSSF não traz).",
}

# Wikipédia em espanhol, "Superliga de Colombia" (tabela "Campeonatos"; data/coleta/col-supercopa/wikipedia/es_competicao.txt)
CAMPEOES_WIKI = {"2012": "Atlético Nacional", "2013": "Santa Fe", "2014": "Deportivo Cali", "2015": "Santa Fe",
                 "2016": "Atlético Nacional", "2017": "Santa Fe", "2018": "Millonarios", "2019": "Junior",
                 "2020": "Junior", "2021": "Santa Fe", "2022": "Deportes Tolima", "2023": "Atlético Nacional",
                 "2024": "Millonarios", "2025": "Atlético Nacional", "2026": "Santa Fe"}


def copa() -> Copa:
    return Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
                autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesc/{pagina}.html",
                trocas=_TROCAS)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(copa(), RELATORIO)
