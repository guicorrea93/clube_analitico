"""Campeão e vice do pacote x lista de campeões da Wikipédia em inglês já baixada pela coleta
(coleta/<slug>/wiki_tabelas.campeoes(), só leitura do cache da coleta). Mostra as edições que não casam.
Uso: python -I revisao/AFA/vices_en.py"""
import csv, importlib.util, os, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from campeoes_fr import casa, RAIZ

for slug in ["egy-1", "mar-1", "alg-1", "tun-1"]:
    pasta = os.path.join(RAIZ, "coleta", slug)
    sys.path.insert(0, pasta)
    sys.path.insert(0, os.path.join(RAIZ, "coleta", "comum-africa"))
    for m in ["wiki_tabelas", "edicoes", "ler_rsssf", "baixar_wikipedia"]:
        sys.modules.pop(m, None)
    spec = importlib.util.spec_from_file_location("wiki_tabelas", os.path.join(pasta, "wiki_tabelas.py"))
    wt = importlib.util.module_from_spec(spec)
    cwd = os.getcwd()
    os.chdir(RAIZ)
    spec.loader.exec_module(wt)
    lst = wt.campeoes()
    os.chdir(cwd)
    sys.path.remove(pasta)
    eds = list(csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "edicoes.csv"), encoding="utf-8")))
    print("=" * 10, slug, len(lst), "temporadas na lista en")
    n = 0
    for e in eds:
        x = lst.get(e["temporada"], (None, None)); x = x if isinstance(x, (tuple, list)) else (x, None); c, v = x[0], (x[1] if len(x) > 1 else None)
        if c is None:
            continue
        n += 1
        msgs = []
        if not casa(e["campeao"], c):
            msgs.append(f"campeão pacote {e['campeao']!r} x en {c!r}")
        if v and e["vice"] and not casa(e["vice"], v):
            msgs.append(f"vice pacote {e['vice']!r} x en {v!r}")
        if v and not e["vice"] and e["campeao"]:
            msgs.append(f"pacote sem vice; en {v!r}")
        if msgs:
            print(e["temporada"], " | ".join(msgs))
    print("--", slug, n, "conferidas")
