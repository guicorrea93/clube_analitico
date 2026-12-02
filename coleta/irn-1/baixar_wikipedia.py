"""Baixa da Wikipédia em inglês, para data/coleta/irn-1/wikipedia/:
- a lista de campeões iranianos ("List of Iranian football champions": campeão, vice e 3º de 1970/71 em diante), segunda
  fonte do campeão e do vice;
- os artigos da Local League de 1970/71 (confere a página iran70 da RSSSF) e da Qods League de 1989/90 (os nomes
  abreviados da RSSSF);
- os artigos dos clubes de identidade duvidosa (trocas de nome, mudanças de cidade, vagas compradas), em clubes/: a
  prova das regras de clubes_irn.py. Redirecionamento é seguido.

Uso: python coleta/irn-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "irn-1" / "wikipedia"
PAGINAS = {"en_campeoes": "List_of_Iranian_football_champions", "en_1970_71": "1970–71_Local_League",
           "en_1989_90": "1989–90_Qods_League"}
CLUBES = ["Esteghlal F.C.", "Persepolis F.C.", "PAS Tehran F.C.", "PAS Hamedan F.C.", "Paykan F.C.", "Saba Qom F.C.",
          "S.C. Damash Gilan", "Esteghlal Rasht F.C.", "Sanat Naft Abadan F.C.", "Taj Abadan F.C.", "Esteghlal Ahvaz F.C.",
          "Esteghlal Khuzestan F.C.", "Foolad F.C.", "Shahin Bushehr F.C.", "Kheybar Khorramabad F.C.", "Rah Ahan F.C.",
          "F.C. Aboomoslem", "Payam Mashhad F.C.", "Bahman F.C.", "Shahr Khodro F.C.", "Siah Jamegan F.C.",
          "Nassaji Mazandaran F.C.", "Sepidrood Rasht S.C.", "Havadar S.C.", "Malavan F.C.", "Gahar Zagros F.C.",
          "Steel Azin F.C.", "Fajr Sepasi F.C.", "Bank Melli F.C.", "Naft Tehran F.C.", "Aluminium Arak F.C.",
          "Saipa F.C.", "Sepahan S.C.", "Tractor S.C.", "Zob Ahan Esfahan F.C.", "Machine Sazi F.C.", "Mes Kerman F.C.",
          "Shahrdari Tabriz F.C.", "Gostaresh Foolad F.C.", "Naft Masjed Soleyman F.C.", "Daraei F.C.", "Homa F.C.",
          "Shahbaz F.C.", "Oghab F.C.", "Keshavarz F.C.", "Polyacryl Isfahan F.C.", "Chooka Talesh F.C.", "Ararat Tehran F.C.",
          "Shamoushak Noshahr F.C.", "Bargh Shiraz F.C.", "Pas Hamedan F.C.", "Gol Gohar Sirjan F.C.", "Mes Rafsanjan F.C.",
          "Pars Jonoubi Jam F.C.", "Shams Azar F.C.", "Chadormalou Ardakan F.C.", "Moghavemat Mersad Shiraz F.C."]


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


def baixar(titulo: str, destino: Path, saltos: int = 3) -> int | None:
    url = "https://en.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1)
    return len(b)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in CLUBES:
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
