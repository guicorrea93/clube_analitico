"""Campeão e vice de cada temporada da liga da Mongólia pela lista da RSSSF (data/coleta/mng-1/rsssf/mongchamp.html, de Neil
Morrison e Andre Zlotkowski, atualizada em 10/11/2026), de 1955 a 2025/26: o escopo de 23/12/2026 (opção A), 58 edições.

- National Championship, de 1955 a 1995: os 27 anos com o campeão conhecido. Ficam fora os anos "not known" (1956 a
  1963, 1986 e 1991 a 1993), "not held" (1965) e "not played?" (1977). A Wikipédia dá campeão para 1986 (Nairamdal), 1991
  (Sor), 1992 (Idsskh) e 1993 (Udriin-Od), sem outra fonte além da própria RSSSF: ficam fora (decisão do Guilherme de
  23/12/2026), com a nota no relatório.
- MFF League, de 1996 a 2025/26: 31 temporadas. 2006 entra sem campeão (decisão do Guilherme): a MFF não conta o título
  ("the 2006 championship was not held as a normal league but in two stages of four-team groups due to reconstruction of
  the only football field in Mongolia and therefore does not count as an official MFF League championship"); a final foi
  do Khasiin Khulguud, que a lista põe na linha do ano e a Wikipédia conta como campeão.
- Fica fora a temporada de transição de 2026 (MFF Development League, "[*3]"; decisão do Guilherme).

O vice: o da lista (1955: o "Soyol (2nd team)", o time reserva do campeão, fica só na observação). O 3º lugar das edições
só com o pódio sai das páginas da temporada (importar.PODIO).

Uso como biblioteca: lista() -> [{"temporada": "1955", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": ""}]; para conferir: python coleta/mng-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mng import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mng-1"
# o título que a MFF não conta (decisão do Guilherme de 23/12/2026)
SEM_CAMPEAO = {"2006": "a MFF não conta o título de 2006, disputado em duas fases de grupos de 4 por causa da reforma do "
                       "único campo de futebol do país (RSSSF: \"does not count as an official MFF League championhip\"); "
                       "o Khasiin Khulguud ganhou a final (2-2, 4-2 nos pênaltis contra o Khoromkhon) e a Wikipédia o "
                       "conta como campeão"}
# o vice da lista que não entra (o time reserva do campeão)
SEM_VICE = {"1955": "a RSSSF dá o vice como \"Soyol (2nd team)\", o time reserva do campeão"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_mng.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "mongchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("National Championship"):t.find("MFF League Championships")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)not (known|held|played)", m.group(2)):
            continue
        tp = m.group(1)
        if tp == "2026":   # a transição (MFF Development League), fora do escopo
            continue
        resto = re.sub(r"\s*\[\*\d\]\s*$", "", m.group(2))
        resto = re.sub(r"\s*\[[^\]]*pen\]\s*$|\s*\[aet\]\s*$", "", resto)
        # o vice depois do placar da final, de dois espaços ou do parêntese da cidade ("Khasiin Khulguud (Ulaanbaatar)
        # Khoromkhon (Ulaanbaatar)", 2006)
        partes = re.split(r"\s+\d+-\d+\s+|\s{2,}|(?<=\))\s+(?=[A-Z])", resto, maxsplit=1)
        camp = _c(partes[0].strip(), tp)
        vice = _c(partes[1].strip(), tp) if len(partes) > 1 and partes[1].strip() and tp not in SEM_VICE else None
        if tp in SEM_CAMPEAO:
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": SEM_CAMPEAO[tp]})
            continue
        saida.append({"temporada": tp, "campeao": camp, "co_campeao": None, "vice": vice, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
