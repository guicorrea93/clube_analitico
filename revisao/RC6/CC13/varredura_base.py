"""Varreduras simples no pacote da 1ª revisão (78959d9d), para separar o que é antigo do que é novo."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
sys.argv = ["x"]
import importlib.util, pathlib
spec = importlib.util.spec_from_file_location("r", pathlib.Path(__file__).with_name("regressao.py"))
src = pathlib.Path(__file__).with_name("regressao.py").read_text(encoding="utf-8").split("for slug in LIGAS:")[0]
g = {"__file__": str(pathlib.Path(__file__).with_name("regressao.py"))}
exec(src, g)
for slug in g["LIGAS"]:
    v = g["varreduras"](slug, g["ler_base"](slug, "edicoes"), g["ler_base"](slug, "partidas"), g["ler_base"](slug, "clubes"))
    print("==", slug, "(base 78959d9d)", "nada" if not v else "")
    for m in v:
        print(m)
