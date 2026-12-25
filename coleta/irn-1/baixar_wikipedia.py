"""Baixa da Wikipédia em inglês, para data/coleta/irn-1/wikipedia/:
- a lista de campeões iranianos ("List of Iranian football champions": campeão, vice e 3º de 1970/71 em diante), segunda
  fonte do campeão e do vice;
- os artigos da Local League de 1970/71 (confere a página iran70 da RSSSF) e da Qods League de 1989/90 (os nomes
  abreviados da RSSSF);
- os artigos dos clubes de identidade duvidosa (trocas de nome, mudanças de cidade, vagas compradas), em clubes/: a
  prova das regras de clubes_irn.py. Redirecionamento é seguido.
- (pendências de fonte, 25/12/2026) os artigos das temporadas, em inglês e em persa, para data/cache/wikipedia-irn-1/
  (fora do git): en_<título>.txt e fa_<ano em que termina>.txt (TEMPORADAS_EN, TEMPORADAS_FA). A fa tem matrizes de
  resultados de 1974/75 a 1978/79 (do jornal Ettela'at, que não fecham com a tabela), de 2010/11 e de 2011/12; a en,
  de 1998/99 a 2005/06 (o mando dos jogos que a RSSSF repete), de 2010/11 e de 2011/12, os jogos do mata-mata de
  1989/90, 1992/93 e 1994/95 e o artilheiro de 2006/07 a 2025/26 (conferência dos autores das fichas).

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


CACHE = AQUI.parent.parent / "data" / "cache" / "wikipedia-irn-1"
TEMPORADAS_EN = ["1973–74 Takht Jamshid Cup", "1974–75 Takht Jamshid Cup", "1975–76 Takht Jamshid Cup",
                 "1976–77 Takht Jamshid Cup", "1977–78 Takht Jamshid Cup", "1978–79 Takht Jamshid Cup",
                 "1991–92 Azadegan League", "1992–93 Azadegan League", "1993–94 Azadegan League", "1994–95 Azadegan League",
                 "1995–96 Azadegan League", "1996–97 Azadegan League", "1997–98 Azadegan League", "1998–99 Azadegan League",
                 "1999–2000 Azadegan League", "2000–01 Azadegan League", "2001–02 Iran Pro League", "2002–03 Iran Pro League",
                 "2003–04 Iran Pro League", "2004–05 Iran Pro League", "2005–06 Iran Pro League",
                 "2006–07 Iran Pro League", "2007–08 Iran Pro League", "2008–09 Iran Pro League", "2009–10 Persian Gulf Cup",
                 "2010–11 Persian Gulf Cup", "2011–12 Iran Pro League", "2012–13 Iran Pro League", "2013–14 Iran Pro League",
                 "2014–15 Iran Pro League"] + [f"{a}–{(a + 1) % 100:02d} Persian Gulf Pro League" for a in range(2015, 2026)]
TEMPORADAS_FA = {1974: "جام تخت جمشید ۱۳۵۲", 1975: "جام تخت جمشید ۱۳۵۳", 1976: "جام تخت جمشید ۱۳۵۴",
                 1977: "جام تخت جمشید ۱۳۵۵", 1978: "جام تخت جمشید ۱۳۵۶", 1979: "جام تخت جمشید ۱۳۵۷",
                 1990: "جام قدس ۶۹–۱۳۶۸", 1992: "لیگ آزادگان ۷۱–۱۳۷۰", 1993: "لیگ آزادگان ۱۳۷۱", 1994: "لیگ آزادگان ۱۳۷۲",
                 1995: "لیگ آزادگان ۱۳۷۳", 1996: "لیگ آزادگان ۱۳۷۴", 1997: "لیگ آزادگان ۷۶–۱۳۷۵", 1998: "لیگ آزادگان ۷۷–۱۳۷۶",
                 1999: "لیگ آزادگان ۷۸–۱۳۷۷", 2011: "لیگ برتر فوتبال ایران ۹۰–۱۳۸۹", 2012: "لیگ برتر فوتبال ایران ۹۱–۱۳۹۰"}


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = (f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_"))
           + "&action=raw")
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in CLUBES:
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in TEMPORADAS_EN:
        n = baixar(titulo, CACHE / ("en_" + re.sub(r"[^\w.-]+", "_", titulo) + ".txt"))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
    for fim, titulo in TEMPORADAS_FA.items():
        n = baixar(titulo, CACHE / f"fa_{fim}.txt", lingua="fa")
        print(fim, "404" if n is None else f"{n} bytes", flush=True)
