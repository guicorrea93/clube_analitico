"""Baixa o calendário de cada edição do campeonato de Ruanda no ogol ("Liga Ruanda", id 2899) para
data/coleta/rwa-1/ogol/<id>.json.

As edições vêm do seletor da página da competição (ogol.com.br/competicao/liga-ruanda), guardada em
data/coleta/rwa-1/ogol/competicao.html. O seletor vai de "1974/75" (a 1975 da RSSSF) a "2026/27", com os rótulos de duas
metades e o ano do fim igual ao da RSSSF nos anos civis ("1982/83" é a 1983; "2005/06" é a 2006); de 2006/07 em diante
os rótulos são os da RSSSF. Alguns nomes são de patrocínio ("Turbo King NFL 14/15", "Premier League 17/18", "Azam Rwanda
Premier League 2021/22"); a 2020/21 só tem o "Championship Playoff 2021" (sem a fase de grupos). O ogol só tem jogos de
2014/15, 2017/18 a 2025/26 (visto em 23/12/2026); as edições de antes de 2006/07 não têm jogo nenhum e não são baixadas.
As páginas de calendário ficam em data/cache/ogol-rwa-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do
git). O ogol às vezes devolve a página de outra competição: o comum (ogol.calendario) confere o link da edição e tenta de
novo com pausa.

Uso: python coleta/rwa-1/baixar_ogol.py [ano do fim ...]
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
PASTA = RAIZ / "data" / "coleta" / "rwa-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-rwa-1"
ULTIMO = 2026   # a última temporada terminada (2025/26)
PRIMEIRO = 2007   # 2006/07, a primeira com o rótulo da RSSSF (antes, o ogol não tem jogos)


def temporada(nome: str) -> str | None:
    """Rótulo do seletor -> temporada do pacote ("Liga Ruanda 2025/26" -> "2025/26", "Turbo King NFL 14/15" ->
    "2014/15", "Championship Playoff 2021" -> "2020/21"); de 2006/07 em diante só."""
    if (m := re.search(r"(\d{2}|\d{4})/(\d{2})$", nome)):
        a1 = 2000 + int(m.group(2)) if int(m.group(2)) < 50 else 1900 + int(m.group(2))
    elif (m := re.search(r"Playoff (\d{4})$", nome)):
        a1 = int(m.group(1))
    else:
        return None
    return f"{a1 - 1}/{a1 % 100:02d}" if PRIMEIRO <= a1 <= ULTIMO else None


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome no seletor, temporada)] de 2006/07 até a última temporada terminada."""
    arq = PASTA / "competicao.html"
    t = (pegar("https://www.ogol.com.br/competicao/liga-ruanda", arq) or b"").decode("utf-8", "ignore")
    if 'rel="canonical" href="https://www.ogol.com.br/competicao/liga-ruanda"' not in t:
        arq.unlink(missing_ok=True)
        raise SystemExit("o ogol não devolveu a página da Liga Ruanda: rode de novo daqui a pouco")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if (tp := temporada(nome)):
            saida.append((int(i), nome, tp))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": tp, "ano_inicio": int(tp[:4])}
                                                    for i, n, tp in lista], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]}
    for i, nome, tp in lista:
        ano = int(tp[:4]) + 1
        if anos and ano not in anos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{ano}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{tp} {nome} ({i}): {len(js)} jogos", flush=True)
