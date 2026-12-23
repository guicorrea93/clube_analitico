"""Baixa da Wikipédia em inglês, para data/coleta/mac-1/wikipedia/:
- o artigo da liga ("Liga de Elite", en_liga_de_elite.txt: a história, a lista de campeões e os links das temporadas) e
  o "Football in Macau";
- o artigo da liga na Wikipédia em português (pt_liga_de_elite.txt: a lista de campeões, para conferir);
- o artigo de cada temporada (temporadas/<ano>.txt: "2009.txt", "2026.txt"), pelo nome do link ("2009 Campeonato da 1ª
  Divisão do Futebol" até 2016; "2017 Liga de Elite" em diante).
Redirecionamento é seguido; o artigo que não existe fica de fora. Os artigos dos clubes (lista CLUBES) ficam em
wikipedia/clubes/, para a identidade (clubes_mac.py).

Uso: python coleta/mac-1/baixar_wikipedia.py [--clubes]   (--clubes: só os artigos dos clubes)
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mac-1" / "wikipedia"
PAGINAS = {"en_liga_de_elite": "Liga de Elite", "en_football_in_macau": "Football in Macau"}
# artigos em português: {nome do arquivo: título}
PAGINAS_PT = {"pt_liga_de_elite": "Liga de Elite"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}

# os artigos dos clubes (para a identidade, no pacote)
CLUBES: list[str] = [
    "Polícia de Segurança Pública (football)", "G.D. Lam Pak", "C.D. Monte Carlo", "S.L. Benfica de Macau",
    "Sporting Clube de Macau", "F.C. Porto de Macau", "Windsor Arch Ka I", "MUST IPO SC", "Chao Pak Kei", "GD Artilheiros",
    "G.D. Artilheiros", "Serviços de Alfândega", "MFA Development", "Hang Sai SC", "Cheng Fung FC", "Lai Chi (football)",
    "Casa de Portugal em Macau", "Kei Lun", "Hoi Fan", "Vá Luen", "Kuan Tai", "Lun Lok", "Tim Iec", "Chuac Lun",
    "Hong Ngai", "Lam Ieng", "A.D. Vong Chiu", "G.D. Hong Lok", "Shao Jiang SA", "Gala FC", "Macau Chiba FC",
    "Gorilla of the Universe FC", "Hap Kuan", "Heng Tai", "Kin Chong", "Keong Sai", "CFB Macau", "Toi Seng",
]


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2009": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_liga_de_elite.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4} (?:Campeonato da 1ª Divisão do Futebol|Liga de Elite))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida[tit[:4]] = tit
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in CLUBES:
        n = baixar(titulo, PASTA / "clubes" / (re.sub(r'[\/:*?"<>|]', "_", titulo) + ".txt"))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv:
        sys.exit()
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for nome, titulo in PAGINAS_PT.items():
        n = baixar(titulo, PASTA / f"{nome}.txt", lingua="pt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
