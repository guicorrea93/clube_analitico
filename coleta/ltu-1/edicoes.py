"""Temporadas do campeonato lituano (ltu-1), de 1922 a 2026.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 56 títulos da Lituânia independente na lista da RSSSF
(tablesl/litochamp.html, "as independent state"):
  1922-1936          o campeonato de ano civil (liga de Kaunas em 1922 e 1923; grupos regionais e final de 1924 a 1930 e
                     em 1935; liga nacional de 1931 a 1934 e em 1936);
  "1937"             a 1ª temporada de outono a primavera (ago/1936 a jul/1937), com a chave "1937", como na RSSSF;
  1937/38, 1938/39   outono-primavera;
  1990               a Aukščiausioji lyga (1ª fase) e o mata-mata de 8 pelo título;
  1991               primavera: turno único e mata-mata;
  1991/92-1998/99    outono-primavera;
  "1999"             o outono de transição para o ano civil;
  2000-2026          ano civil (A Lyga; Toplyga desde 2026).
Ficam de fora 1939/40 (abandonada), 1941 e 1943/44 (incompletas), 1942 e 1942/43 (guerra), a liga da RSS da Lituânia
(1945-1989), o grupo B de 1996/97 (2º nível pela RSSSF), as barragens com a I Lyga e 2027.

A chave de cada temporada: "1922" (ano civil, e as exceções "1937" e "1999") ou "1991/92" (outono-primavera).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ltu-1"
CACHE = RAIZ / "data" / "cache"

ENTREGUERRAS = [str(a) for a in range(1922, 1938)] + ["1937/38", "1938/39"]   # 1922-1936, "1937", 1937/38, 1938/39
OUTONO = [f"{a}/{str(a + 1)[-2:]}" for a in range(1991, 1999)]                 # 1991/92-1998/99
MODERNAS = ["1990", "1991"] + OUTONO + ["1999"] + [str(a) for a in range(2000, 2027)]
TEMPORADAS = ENTREGUERRAS + MODERNAS
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
OGOL_ROTULO: dict[str, str] = {}
OGOL_DESDE = "2005"   # o ogol tem as edições de 1990 a 2026, mas as de antes de 2005 vêm vazias


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    """"1937" começou em agosto de 1936 (a 1ª de outono a primavera): o ano de início é 1936."""
    return 1936 if t == "1937" else int(t[:4])


def ano_fim(t: str) -> int:
    return 1937 if t == "1937" else int(t[:4]) + (1 if "/" in t else 0)


def outono_primavera(t: str) -> bool:
    return "/" in t or t == "1937"


def nome_oficial(t: str) -> str:
    """O nome dos títulos dos artigos da Wikipédia (en): "LFF Lyga" antes da guerra, "A Lyga" desde 1991 e "Toplyga" em
    2026; 1990, a Aukščiausioji lyga com o mata-mata."""
    a = ano_inicio(t)
    if a < 1945:
        return "LFF Lyga"
    if a == 1990:
        return "Aukščiausioji lyga e mata-mata"
    return "Toplyga" if a >= 2026 else "A Lyga"


def wiki_titulo(t: str) -> str:
    a = int(t[:4])
    if t in ENTREGUERRAS:
        return f"{a}–{str(a + 1)[-2:]} LFF Lyga" if "/" in t else f"{t} LFF Lyga"
    if t == "1990":
        return "1990 Lithuanian Top League"
    if t == "2026":
        return "2026 Toplyga"
    return f"{a}–{str(a + 1)[-2:]} A Lyga" if "/" in t else f"{t} A Lyga"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF: lito90.html (1990), lito91.html (1991), lito92.html (1991/92) ... lito99.html
    (1998/99), lito99b.html (o outono de 1999), lito00.html ... lito09.html, lito2010.html ... lito2026.html; antes de
    1945, a litohist.html (só as tabelas finais e os placares das finais)."""
    if t in ENTREGUERRAS:
        return "litohist"
    if t == "1999":
        return "lito99b"
    a = ano_fim(t)
    return f"lito{str(a)[-2:]}" if a < 2010 else f"lito{a}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesl/{rsssf_nome(t)}.html"
