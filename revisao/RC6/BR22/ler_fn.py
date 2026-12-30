"""Lê uma página do FN em cache (argv1 = arquivo) com o leitor da revisão BRB e imprime os jogos que contêm argv2 e argv3."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "BRB"))
from fn_jogos import ler  # noqa
sys.stdout.reconfigure(encoding="utf-8")
info = ler(Path(sys.argv[1]).read_bytes().decode("latin-1"))
print({k: v for k, v in info.items() if k != "jogos"}, len(info["jogos"]))
for j in info["jogos"]:
    t = j["mandante"] + " " + j["visitante"]
    if all(a in t for a in sys.argv[2:]):
        print(j)
