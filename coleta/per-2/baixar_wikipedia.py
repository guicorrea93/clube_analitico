"""Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão peruana (1912 a 2026) para
data/coleta/per-2/wikipedia/es_<ano>.txt. Os títulos são os links do "Anexo:Campeones de la Segunda División del Perú"
(es_anexo.txt, baixado junto): "Segunda División Peruana <ano>", "División Intermedia <ano> (Perú)", "Liga 2 <ano> (Perú)"...
Um título por ano (o primeiro link do anexo); título que redireciona: o download segue e grava a página de destino.

São a segunda fonte do campeão e do vice (a ficha) e a base dos jogos onde a RSSSF não tem.

Uso: python coleta/per-2/baixar_wikipedia.py [ano ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "per-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
ANEXO = "Anexo:Campeones de la Segunda División del Perú"


def paginas() -> dict[str, str]:
    """{ano: título}, pelos links do anexo (o primeiro de cada ano)."""
    t = (PASTA / "es_anexo.txt").read_text(encoding="utf-8")
    saida: dict[str, str] = {}
    for m in re.finditer(r"\[\[((?:Segunda Divisi[oó]n Peruana|Liga ?2|División Intermedia|Primera División B|"
                         r"Ascenso a la División)[^\]|#]*?(\d{4})[^\]|#]*)", t):
        saida.setdefault(m.group(2), m.group(1).strip())
    saida.setdefault("2026", "Liga2 2026 (Perú)")   # o anexo ainda não liga a temporada de 2026
    return dict(sorted(saida.items()))


def baixar(chave: str, titulo: str) -> str | None:
    destino = PASTA / f"es_{chave}.txt"
    for _ in range(3):   # segue até dois redirecionamentos
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), destino, espera=1.0)
        if b is None:
            return None
        t = b.decode("utf-8", "ignore")
        m = re.match(r"#(?:REDIRECT|REDIRECCIÓN)\s*\[\[([^\]|#]+)", t, re.I)
        if not m:
            return t
        destino.unlink()
        titulo = m.group(1).strip()
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pegar(URL.format(t=urllib.parse.quote(ANEXO.replace(" ", "_"))), PASTA / "es_anexo.txt")
    alvo = set(sys.argv[1:])
    for chave, titulo in paginas().items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(f"{chave}:{'404' if t is None else len(t)}", end="  ", flush=True)
    print()
