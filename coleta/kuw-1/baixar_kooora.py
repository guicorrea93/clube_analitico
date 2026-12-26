"""Baixa do Web Archive os calendários antigos do kooora (árabe) e do goalzz (inglês) da liga do Kuwait (pendências de
fonte, 26/12/2026; leitor em kooora.py) para data/cache/goalzz-kuw-1/ (fora do git): o "All fixtures" de cada temporada
que o Web Archive guardou (a captura mais nova de cada página). A lista das capturas saiu do índice do Web Archive
(http://web.archive.org/cdx/search/cdx?url=goalzz.com/main.aspx?c=<id>*; o mesmo com kooora.com/default.aspx).

Uso: python coleta/kuw-1/baixar_kooora.py
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
sys.path.insert(0, str(AQUI))
import kooora as K  # noqa: E402
from baixar import pegar  # noqa: E402

WA = "http://web.archive.org/web/{ts}id_/{url}"
# temporada -> (arquivo no cache, captura, endereço)
CALENDARIOS = {
    "2002/03": ("c14_s1_sch.html", "20050427200149", "http://goalzz.com:80/main.aspx?c=14&stage=1&sch=true"),
    **{f"2003/04 fase {n}": (f"g_c_138_stage_{n}_sch_true_{ts}.html", ts,
                             f"http://goalzz.com:80/main.aspx?c=138&stage={n}&sch=true")
       for n, ts in ((1, "20051112215615"), (2, "20051205135043"), (3, "20051112215640"), (4, "20050907064823"),
                     (5, "20050906194244"), (6, "20051130173010"), (7, "20050908031138"))},
    "2005/06": ("g1454_sch_20060114.html", "20060114040533", "http://goalzz.com:80/main.aspx?c=1454&stage=1&sch=true"),
    "2006/07": ("k2166_sch_20070713144504.html", "20070713144504",
                "http://www.kooora.com:80/default.aspx?c=2166&stage=1&sch=true"),
    "2007/08": ("k3014_sch_20080626.html", "20080626200638", "http://www.kooora.com:80/default.aspx?c=3014&stage=1&sch=true"),
    "2008/09": ("k3836_sch_20090218142738.html", "20090218142738",
                "http://kooora.com:80/default.aspx?c=3836&stage=1&sch=true"),
    "2009/10": ("k4677_sch_20100504171004.html", "20100504171004",
                "http://www.kooora.com:80/default.aspx?c=4677&stage=1&sch=true"),
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for tp, (arq, ts, url) in CALENDARIOS.items():
        b = pegar(WA.format(ts=ts, url=url), K.CACHE / arq, espera=3)
        print(tp, arq, len(b or b""), len(K.jogos(K.CACHE / arq)), "jogos", flush=True)
