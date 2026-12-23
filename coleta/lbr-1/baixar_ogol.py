"""Baixa o calendário de cada edição do campeonato da Libéria no ogol ("Liga Libéria", ogol.com.br/competicao/liga-liberia/
2912) para data/coleta/lbr-1/ogol/<id>.json.

A competição não aparece na lista da página do país; as edições vêm do menu da página da edição 2025/26
(ogol.com.br/edicao/liga-liberia-2025-2026/217374), guardada em data/coleta/lbr-1/ogol/competicao_ll.html. O menu tem 64
edições ("Liga Libéria 1962/63" a "Liga Libéria 2027"), uma por ano, até nos anos sem competição; os rótulos não seguem a
RSSSF e só de 2013/14 em diante há jogos (visto em 23/12/2026). Por isso as edições baixadas são as de OGOL_ID, ligadas à
temporada do pacote pelo id: "National League 13/14" é a 2013/14, "Liga Libéria 2014/15" a 2015, "Liga Libéria 2015/16"
a 2016 (as duas sem jogos), "First Division 16/17" a 2016/17, "First Division 18" a 2018, "First Division 19" a 2019,
"First Division 2020/21" a 2024/25 pelo nome, e "Liga Libéria 2026" a 2025/26 (sem jogos). A 2026/27 (em andamento) fica
de fora. As páginas de calendário ficam em data/cache/ogol-lbr-1/calendario_<temporada>_<id>_p<n>.html (o agente 1 tira
os caches do git). O ogol às vezes devolve a página de outra competição: o comum (ogol.calendario) confere o link da
edição, espera e tenta de novo.

Uso: python coleta/lbr-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "lbr-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-lbr-1"
# temporada do pacote -> id da edição no ogol
OGOL_ID: dict[str, int] = {"2013/14": 79189, "2015": 91010, "2016": 100673, "2016/17": 125451, "2018": 129811,
                           "2019": 135665, "2020/21": 154229, "2021/22": 166135, "2022/23": 167508, "2023/24": 177589,
                           "2024/25": 191962, "2025/26": 217374}


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome no menu, temporada do pacote)] das edições de OGOL_ID (o nome vem do menu da página da edição)."""
    arq = PASTA / "competicao_ll.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/liga-liberia-2025-2026/217374", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r'<select\b[^>]*name="id_edicao".*?</select>', t, flags=re.S)[0]
    nomes = {int(i): n for i, n in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)}
    return [(i, nomes.get(i, ""), temp) for temp, i in OGOL_ID.items()]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t, "ano_inicio": int(t[:4])}
                                                    for i, n, t in lista], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, temp in lista:
        if alvo and temp not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{temp.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{temp} {nome} ({i}): {len(js)} jogos", flush=True)
