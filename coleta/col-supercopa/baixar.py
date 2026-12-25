"""Baixa as fontes da Superliga de Colombia (col-supercopa):

- RSSSF: "Colombia - List of Superliga Winners" (tablesc/colsupcuphist.html), com os 30 jogos de 2012-2026, para
  data/coleta/col-supercopa/rsssf/;
- Wikipédia em espanhol: a página de cada edição ("Superliga de Colombia <ano>", fichas dos jogos: estádio, público, autores
  dos gols) e a da competição ("Superliga de Colombia", palmarés), em texto cru, para data/coleta/col-supercopa/wikipedia/.

Download educado (coleta/comum-sulamerica/baixar.py: espera entre pedidos, não baixa de novo o que já tem).

Uso: python coleta/col-supercopa/baixar.py
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

DADOS = RAIZ / "data" / "coleta" / "col-supercopa"
RSSSF = "https://www.rsssf.org/tablesc/colsupcuphist.html"
WIKI = "https://es.wikipedia.org/w/index.php?title={}&action=raw"
ANOS = range(2012, 2027)


def paginas_wiki() -> dict[str, str]:
    """{chave do arquivo: título da página}"""
    p = {"competicao": "Superliga de Colombia"}
    p.update({str(a): f"Superliga de Colombia {a}" for a in ANOS})
    return p


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ok = pegar(RSSSF, DADOS / "rsssf" / "colsupcuphist.html")
    print("colsupcuphist.html", "ok" if ok else "404", flush=True)
    for k, titulo in paginas_wiki().items():
        url = WIKI.format(urllib.parse.quote(titulo.replace(" ", "_")))
        ok = pegar(url, DADOS / "wikipedia" / f"es_{k}.txt", espera=1.0)
        print(f"es_{k}.txt", "ok" if ok else "404", len(ok or b""), flush=True)
    # COLSC-001 (23/12/2026): a página de cada edição na Wikipédia em inglês ("<ano> Superliga Colombiana", {{Football box}}),
    # fonte dos autores dos gols (a RSSSF não traz; as páginas em espanhol mudam de formato de ano para ano)
    for a in ANOS:
        url = WIKI.replace("es.wikipedia", "en.wikipedia").format(urllib.parse.quote(f"{a} Superliga Colombiana".replace(" ", "_")))
        ok = pegar(url, DADOS / "wikipedia" / f"en_{a}.txt", espera=1.0)
        print(f"en_{a}.txt", "ok" if ok else "404", len(ok or b""), flush=True)
