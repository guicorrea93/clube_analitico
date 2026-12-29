"""Liga FUTVE (ligafutve.org, a liga oficial), fonte da ven-2 achada pela revisão de 16/12/2026 (VEN2-002, VEN2-003,
VEN2-017): as tabelas oficiais da fase regular e o quadro da fase final de 2025 e 2026.

As páginas foram baixadas pela revisão em 16/12/2026 (data/cache/revisao/VEN2/lf_<nome>.html, só leitura). guardar() copia
delas só o que interessa para data/coleta/ven-2/ligafutve/<nome>.txt, com o endereço na 1ª linha:
- tabela: uma linha por clube, "pos|clube|J|V|E|D|GP|GC|DG|Pts", como a página mostra;
- fase final: o texto do quadro ("FINAL", "IDA: Titanes 1-2 Trujillanos", "VUELTA: ... (tiros penales 2-4)").

Fica de fora a tabela de 2024: a página da Liga FUTVE perdeu as linhas dos dois promovidos (Yaracuyanos e Anzoátegui FC;
7 linhas em cada grupo); as outras 14 são iguais às da tabela "Clausura" da Wikipédia em espanhol (revisao/VEN2/
oficial_x_pacote.txt), que fica como a tabela da fase regular de 2024 (VEN2-001).

Uso: tabelas(temporada) -> list[Tabela] (fonte "ligafutve_<nome>"); jogos(temporada) -> list[Jogo] (texto
"ligafutve_<nome>:<linha>"); python coleta/ven-2/ligafutve.py [--guardar] (resumo).
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from rsssf_sul import Jogo, Tabela  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ven-2" / "ligafutve"
CACHE_REVISAO = RAIZ / "data" / "cache" / "revisao" / "VEN2"
# nome do arquivo -> (temporada, grupo; "" = fase final, endereço)
PAGINAS = {
    "2025_occ": ("2025", "Centro-Occidental", "https://ligafutve.org/table/liga-futve-2-2025-fase-regular-centro-occidental/"),
    "2025_or": ("2025", "Centro-Oriental", "https://ligafutve.org/table/liga-futve-2-2025-fase-regular-centro-oriental/"),
    "2025_ff": ("2025", "", "https://ligafutve.org/clasificacion-liga-futve-2-fase-final-temporada-2025/"),
    "2026_occ": ("2026", "Centro-Occidental", "https://ligafutve.org/table/liga-futve-2-2026-fase-regular-centro-occidental/"),
    "2026_co": ("2026", "Centro-Oriental", "https://ligafutve.org/table/liga-futve-2-2026-fase-regular-centro-oriental/"),
    "2026_ff": ("2026", "", "https://ligafutve.org/clasificacion-liga-futve-2-fase-final-temporada-2026/"),
}
# nomes curtos da Liga FUTVE que clubes_ven2.clube() não reconhece -> grafia que ele reconhece
NOMES = {"Lara": "Deportivo Lara", "Puerto Cabello B": "Academia Puerto Cabello B", "Atl. Barinas": "Atlético Barinas"}
# fase do quadro da página -> fase do pacote (as da Wikipédia: wikipedia_jogos.FASES)
FASES = {"FINAL": "Final", "SEMIFINALES": "Semifinal", "CUARTOS DE FINAL": "Quartas de final", "REPECHAJE": "Fase preliminar"}


def guardar() -> None:
    """Copia das páginas da revisão o que interessa (não baixa nada)."""
    PASTA.mkdir(parents=True, exist_ok=True)
    for nome, (_t, grupo, url) in PAGINAS.items():
        t = (CACHE_REVISAO / f"lf_{nome}.html").read_text(encoding="utf-8", errors="replace")
        cab = f"# {url} (página baixada pela revisão em 16/12/2026: data/cache/revisao/VEN2/lf_{nome}.html)"
        if grupo:
            i = t.find("<table")
            j = t.find("</table>", i)
            linhas = []
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t[i:j], re.S):
                cel = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip()
                       for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
                linhas.append("|".join(cel))
        else:
            i = t.find(">FASE FINAL TEMPORADA") + 1   # o texto do artigo (o mesmo começo está no resumo do <meta>)
            j = t.find("La Liga", i)
            texto = html.unescape(re.sub(r"<[^>]+>", "\n", t[i:j]))
            linhas = [re.sub(r"\s+", " ", l).strip() for l in texto.splitlines() if l.strip() and l.strip() != "\xa0"]
        (PASTA / f"{nome}.txt").write_text("\n".join([cab] + linhas) + "\n", encoding="utf-8")


def _linhas(nome: str) -> list[str]:
    return (PASTA / f"{nome}.txt").read_text(encoding="utf-8").splitlines()


def tabelas(temporada: str) -> list[Tabela]:
    saida = []
    for nome, (t_, grupo, _url) in PAGINAS.items():
        if t_ != temporada or not grupo:
            continue
        t = Tabela(linha=0, secao=f"Liga FUTVE: fase regular, grupo {grupo}", fase="", grupo=grupo)
        for k, l in enumerate(_linhas(nome)):
            c = l.split("|")
            if len(c) == 10 and c[0].isdigit():
                n = lambda x: int(x.replace("+", ""))
                t.linhas.append({"pos": int(c[0]), "nome": NOMES.get(c[1], c[1]), "cidade": None, "j": n(c[2]), "v": n(c[3]),
                                 "e": n(c[4]), "d": n(c[5]), "gp": n(c[6]), "gc": n(c[7]), "pts": n(c[9]), "obs": ""})
        t.fonte = f"ligafutve_{nome}"
        saida.append(t)
    return saida


_JOGO = re.compile(r"^(?:IDA|VUELTA):\s*(.+?)\s+(\d{1,2})-(\d{1,2})\s+(.+?)(?:\s*\((?:tiros penales|p\.)\s*(\d{1,2})-(\d{1,2})\))?$")
_UNICO = re.compile(r"^(.+?)\s+(\d{1,2})-(\d{1,2})\s+(.+?)$")


def jogos(temporada: str) -> list[Jogo]:
    """Jogos do quadro da fase final (sem data: a página não dá; o importador põe a do Soccerway)."""
    saida = []
    for nome, (t_, grupo, _url) in PAGINAS.items():
        if t_ != temporada or grupo:
            continue
        fase = None
        for k, l in enumerate(_linhas(nome)):
            if l in FASES:
                fase = FASES[l]
                continue
            if fase is None or l.startswith(("CLASIFICADO", "LLAVE", "CAMPEÓN", "#")):
                continue
            m = _JOGO.match(l) or (fase == "Fase preliminar" and _UNICO.match(l))
            if not m:
                continue
            g = m.groups()
            pen = (int(g[4]), int(g[5])) if len(g) > 4 and g[4] else (None, None)
            saida.append(Jogo(linha=k, mandante=NOMES.get(g[0], g[0]), visitante=NOMES.get(g[3], g[3]), gm=int(g[1]),
                              gv=int(g[2]), fase=fase, pen_m=pen[0], pen_v=pen[1], texto=f"ligafutve_{nome}:{k}"))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--guardar" in sys.argv:
        guardar()
    for t in ("2025", "2026"):
        for tb in tabelas(t):
            print(t, tb.fonte, tb.grupo, len(tb.linhas), tb.linhas[0])
        for j in jogos(t):
            print(t, j.texto, j.fase, j.mandante, j.gm, j.gv, j.visitante, j.pen_m, j.pen_v)
