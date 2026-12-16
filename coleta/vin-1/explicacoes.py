"""Correções e explicações da coleta da 1ª divisão de São Vicente e Granadinas, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

import re as _re
import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parent.parent / "comum-concacaf"))
import rsssf_concacaf as _rc  # noqa: E402

_sys.path.insert(0, str(_Path(__file__).resolve().parent))
from clubes_vin import clube  # noqa: E402


def _grade_2005() -> list[dict]:
    """2005/06: a "Cross-Table (first half season only)" da página stvin06 (linhas 18 a 26) é a grade dos resultados do 1º
    turno, com cada jogo duas vezes (na linha de cada clube, do lado dele) e "F" no lado de quem perdeu por W.O. ("3-F").
    Vale a metade de cima da grade (o clube da linha antes do da coluna), sem o mando (a página não diz) e sem data."""
    ls = _rc.texto(_Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "vin-1" / "rsssf" / "stvin06.html")
    linhas = []
    for l in ls[18:27]:
        m = _re.match(r"^\s*\d+\.(\S.*?)\s{2,}(\S.*)$", l)
        linhas.append((m.group(1).strip(), _re.findall(r"xxx|F-\d|\d-F|\d-\d|\bF\b", m.group(2))))
    saida = []
    for i, (casa, cels) in enumerate(linhas):
        assert len(cels) == len(linhas), (casa, cels)
        for k in range(i + 1, len(linhas)):
            c, fora = cels[k], linhas[k][0]
            x = {"mandante": clube(casa, 2005), "visitante": clube(fora, 2005), "data": None, "fonte_id": f"rsssf:stvin06:{18 + i}",
                 "obs": "grade de resultados do 1º turno (Cross-Table): mando não informado"}
            if c == "F":   # "F" nos dois lados (System 3 x Under-20): não jogado
                saida.append({**x, "gm": None, "gv": None, "esp": "n/p",
                              "obs": x["obs"] + "; \"F\" para os dois na grade: não jogado"})
            elif "F" in c:   # "3-F": o da linha venceu por W.O.; "F-3": o da coluna
                saida.append({**x, "gm": None, "gv": None, "esp": "wo_m" if c.endswith("F") else "wo_v",
                              "obs": x["obs"] + f"; W.O. (\"{c}\" na grade)"})
            else:
                a, b = (int(v) for v in c.split("-"))
                saida.append({**x, "gm": a, "gv": b})
    return saida


EXTRAS: dict[str, list[dict]] = {"2005/06": _grade_2005()}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: espaço duplo no nome ("Digicel Jebelle  FC"): o "FC" virava o visitante
    ("stvin2010", 112): ("Digicel Jebelle  FC", "Digicel Jebelle FC", "espaço duplo no nome"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2010/11", "stvin2011:46"): "tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação",
}
EXPLICACOES: dict[str, list[str]] = {
    "1998/99": ["o \"Hairoun Club Championship\": as semifinais, a final e a classificação final (só a ordem dos 5 primeiros)"],
    "2003/04": ["a \"System 3 National League\", que a lista dá ao Hope International: a página só tem os 16 jogos do System 3 "
                "e o total dele (2º); a \"Guinness Club Championship\" da mesma página (campeão Samba), que a página não sabe "
                "ligar ao campeonato, fica de fora; o System 3 tem dois jogos com a data de 05/02/2004 (a página repete a data)"],
    "2004/05": ["a página só tem um jogo (Samba 1-0 Buccament Warriors) e o campeão"],
    "2005/06": ["os jogos do 1º turno saem da grade de resultados (\"Cross-Table (first half season only)\"), com cada jogo uma "
                "vez, sem o mando e sem data; \"F\" na grade = W.O.; a classificação é a tabela final da página"],
    "2007/08": ["campeonato abandonado (\"apparently abandoned\"): parte dos jogos e a tabela da página, sem campeão; os jogos "
                "preliminares (\"probably not part of league\") ficam de fora"],
    "2010/11": ["a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção "
                "sub-20 do país jogou (a página não sabe se valia para a tabela)"],
    "2013/14": ["fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): "
                "campeão BESCO Pastures; a classificação vai pela fase alcançada"],
    "2016": ["a \"Final Table\" só tem os 4 primeiros (13 jogos); os outros entram pela tabela de abril, na ordem dela"],
    "2018/19": ["a página tem 127 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final"],
    "2020/21": ["campeonato abandonado depois de 4 rodadas (pandemia de covid-19), sem campeão"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
