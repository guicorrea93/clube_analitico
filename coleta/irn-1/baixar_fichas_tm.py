"""Baixa a ficha de cada jogo do transfermarkt (spielbericht) da liga iraniana de 2006/07 a 2011/12, para os autores dos
gols (pendência de fonte 3, 25/12/2026): nesses anos a ficha do ogol vem sem os gols. Só os jogos com gol. Os ids vêm
do calendário já guardado (data/cache/tm-irn-1/<ano de início>.html); cache comprimido em
data/cache/tm-ficha-irn-1/<id>.html.gz (fora do git). O leitor é o da Europa (coleta/comum-europa/transfermarkt.py).

Com --faltam, baixa nos anos do ogol (2012/13 em diante) só as fichas dos jogos com gol que ficam sem autor pela ficha do
ogol (autores_fichas.faltam_tm).

Uso: python coleta/irn-1/baixar_fichas_tm.py [ano de início ...]
     python coleta/irn-1/baixar_fichas_tm.py --faltam [ano em que a temporada termina ...]
"""
from __future__ import annotations

import gzip
import importlib.util
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

_spec = importlib.util.spec_from_file_location("tm_europa", AQUI.parent / "comum-europa" / "transfermarkt.py")
TM_EU = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(TM_EU)

CAL = RAIZ / "data" / "cache" / "tm-irn-1"
CACHE = RAIZ / "data" / "cache" / "tm-ficha-irn-1"
ANOS = list(range(2006, 2012))   # 2006/07 a 2011/12


def calendario(ano: int) -> list[dict]:
    return TM_EU.calendario((CAL / f"{ano}.html").read_text(encoding="utf-8", errors="replace"))


def ficha(id_tm: str) -> str | None:
    a = CACHE / f"{id_tm}.html.gz"
    return gzip.decompress(a.read_bytes()).decode("utf-8", "replace") if a.exists() else None


def baixar(ano: int) -> tuple[int, int]:
    novos = tem = 0
    for c in calendario(ano):
        if not c["gm"] + c["gv"]:
            continue
        a = CACHE / f"{c['id']}.html.gz"
        if a.exists():
            tem += 1
            continue
        b = pegar(TM_EU.URL_FICHA.format(id=c["id"]), None, espera=3.0)
        if b is None:
            continue
        CACHE.mkdir(parents=True, exist_ok=True)
        a.write_bytes(gzip.compress(b))
        novos += 1
    return novos, tem


def baixar_faltam(fim: int) -> int:
    sys.path.insert(0, str(AQUI))
    import autores_fichas as AF
    import importar as I
    from campeoes_wiki import lista
    of = next(o for o in lista() if o["fim"] == fim)
    novos = 0
    for i in AF.faltam_tm(fim, I.edicao(of)["jogos"]):
        b = pegar(TM_EU.URL_FICHA.format(id=i), None, espera=3.0)
        if b is None:
            continue
        CACHE.mkdir(parents=True, exist_ok=True)
        (CACHE / f"{i}.html.gz").write_bytes(gzip.compress(b))
        novos += 1
    return novos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["--faltam"]:
        for fim in [int(a) for a in sys.argv[2:]] or range(2013, 2027):
            print(fim, "novos", baixar_faltam(fim), flush=True)
        sys.exit()
    for ano in [int(a) for a in sys.argv[1:]] or ANOS:
        print(ano, "novos %d, já tinha %d" % baixar(ano), flush=True)
