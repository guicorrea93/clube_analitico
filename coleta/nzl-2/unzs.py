"""Leitor das páginas de ano das ligas regionais do Ultimate New Zealand Soccer (data/coleta/nzl-2/unzs/<Região>_<ano>.htm,
baixadas por baixar_unzs.py).

A página é iso-8859-1, em tabelas HTML. Cada divisão é um bloco:
- a matriz de resultados: a 1ª linha tem o nome da divisão e as siglas dos times; cada linha seguinte, o time da casa e
  os placares contra cada visitante ("2-1", "0-0a" com a letra da nota, "DNP" não jogado, "A" sem placar: ver a nota,
  "1-3 0-2" dois jogos no mesmo campo). As colunas quase sempre seguem a ordem das linhas, mas às vezes vêm ao contrário
  (Northern 1983, turno único em triângulo): a coluna é ligada ao time pela inicial da sigla;
- a tabela: " | P | W | D | L | F | A | GD | Pts" (logo depois da matriz, com a 1ª célula vazia) ou com o nome da divisão
  na 1ª célula quando não há matriz;
- as notas de rodapé, da página toda: "a | Metro College fielded ineligible player, lost points - both points awarded
  to Mt Roskill" (minúsculas: o placar vale, os pontos não; maiúsculas: vitória sem placar ou caso especial);
- a final de ida e volta (Southern 1980-1986): "Caversham | 0-2 |  | 0-3 | Woolston Working Mens Club won 5-0 on
  aggregate" (os dois placares do ponto de vista do 1º time; o 1º jogo no campo dele, o 2º no do outro).

blocos(regiao, ano) -> [Bloco]; notas(regiao, ano) -> {letra: texto}; finais(regiao, ano) -> [(a, p1, p2, b, nota)].
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "nzl-2" / "unzs"
CAB = ["P", "W", "D", "L", "F", "A"]
_NOTA = re.compile(r"[A-Za-z]|\*+|\^|#")


@dataclass
class Jogo:
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    texto: str          # a célula
    letra: str          # a letra da nota ("" sem nota)
    linha: int          # índice da linha (<tr>) na página
    turno_unico: bool   # matriz em triângulo: o mando não é conhecido


@dataclass
class Bloco:
    nome: str
    linha: int                                   # índice da 1ª linha (<tr>) do bloco na página
    siglas: list[str] = field(default_factory=list)
    pos_siglas: list[int] = field(default_factory=list)     # coluna (célula) de cada sigla no cabeçalho
    linhas_matriz: list[tuple[int, list[str]]] = field(default_factory=list)   # (índice da linha, células)
    tabela: list[dict] = field(default_factory=list)        # pos, nome, j, v, e, d, gp, gc, pts, extra

    @property
    def times(self) -> list[str]:
        return [c[0] for _, c in self.linhas_matriz]

    def colunas(self) -> list[int]:
        """Índice do time (linha) de cada coluna: na ordem, ou ao contrário, conferido pela inicial."""
        t, s = self.times, self.siglas
        if len(t) != len(s):
            raise AssertionError((self.nome, t, s))
        ini = lambda n: re.sub(r"^(The )", "", n)[0].upper()
        if all(ini(t[k]) == s[k][0] for k in range(len(s))):
            return list(range(len(s)))
        if all(ini(t[len(s) - 1 - k]) == s[k][0] for k in range(len(s))):
            return list(range(len(s) - 1, -1, -1))
        raise AssertionError(("siglas", self.nome, t, s))

    def jogos(self) -> list[Jogo]:
        if not self.linhas_matriz:
            return []
        col = self.colunas()
        cel = {}
        for k, (i, c) in enumerate(self.linhas_matriz):
            # a célula na mesma posição da sigla (Central 1970: uma coluna vazia antes das siglas)
            for j, p in enumerate(self.pos_siglas):
                x = c[p] if p < len(c) else ""
                if x and col[j] != k:
                    cel[(k, col[j])] = (x, i)
        tri = all((b, a) not in cel for (a, b) in cel)
        t = self.times
        out = []
        for (a, b), (x, i) in sorted(cel.items()):
            for parte in re.findall(r"\d+\s*-\s*\d+\s*[A-Za-z*^#]?(?![\d-])|[A-Za-z]+\*?|\S+", x):
                m = re.fullmatch(r"(\d+)\s*-\s*(\d+)\s*([A-Za-z*^#]?)", parte)
                if m:
                    out.append(Jogo(t[a], t[b], int(m[1]), int(m[2]), parte, m[3], i, tri))
                else:
                    out.append(Jogo(t[a], t[b], None, None, parte, parte if _NOTA.fullmatch(parte) else "", i, tri))
        return out


def linhas(arq: str) -> list[list[str]]:
    t = (PASTA / arq).read_text(encoding="latin-1")
    out = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S | re.I):
        out.append([re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).replace("\xa0", " ").strip()
                    for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S | re.I)])
    return out


def _e_matriz(c: list[str]) -> bool:
    sig = [x for x in c[1:] if x]
    return bool(c and c[0]) and len(sig) >= 3 and all(re.fullmatch(r"[A-Z][A-Za-z&.'\-]{0,5}", x) for x in sig) \
        and sig[:2] != ["P", "W"]


def _e_cab_tabela(c: list[str]) -> bool:
    return len(c) > 6 and c[1:7] == CAB


def _int(x: str) -> int | None:
    x = x.strip().replace("−", "-")
    return int(x) if re.fullmatch(r"[+-]?\d+", x) else None


def _e_nota(c: list[str]) -> bool:
    return len(c) > 1 and bool(_NOTA.fullmatch(c[0])) and len(c[1]) > 15


def blocos(regiao: str, ano: int) -> list[Bloco]:
    ls = linhas(f"{regiao}_{ano}.htm")
    out: list[Bloco] = []
    atual: Bloco | None = None
    modo = ""
    for i, c in enumerate(ls):
        if not any(c):
            modo = {"matriz": "pos_matriz", "tabela": "pos_tabela"}.get(modo, modo)
            continue
        if _e_matriz(c):
            atual = Bloco(c[0], i, siglas=[x for x in c[1:] if x], pos_siglas=[p for p, x in enumerate(c) if p and x])
            out.append(atual)
            modo = "matriz"
            continue
        if _e_cab_tabela(c):
            if c[0] or atual is None or modo not in ("pos_matriz", "matriz"):
                atual = Bloco(c[0], i)
                out.append(atual)
            modo = "tabela"
            continue
        if atual is None or _e_nota(c):
            continue
        if modo == "matriz":
            atual.linhas_matriz.append((i, c))
            continue
        if modo == "tabela" and len(c) > 8:
            nums = [_int(x) for x in c[1:9]]
            if c[0] and all(n is not None for n in nums[:6]):
                atual.tabela.append({"pos": len(atual.tabela) + 1, "nome": c[0], "j": nums[0], "v": nums[1], "e": nums[2],
                                     "d": nums[3], "gp": nums[4], "gc": nums[5],
                                     "pts": nums[7] if nums[7] is not None else nums[6], "linha": i,
                                     "extra": " ".join(x for x in c[9:] if x)})
    return out


def notas(regiao: str, ano: int) -> dict[str, str]:
    """Notas de rodapé da página: as das tabelas ("a | ...") e as soltas no texto ("*: Western awarded points ...")."""
    out = {c[0]: " ".join(x for x in c[1:] if x) for c in linhas(f"{regiao}_{ano}.htm") if _e_nota(c)}
    t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<table.*?</table>", " ", (PASTA / f"{regiao}_{ano}.htm")
                                                       .read_text(encoding="latin-1"), flags=re.S | re.I)))
    for m in re.finditer(r"(?m)(\*+|\^)\s*:\s*([^\n]+)", t):
        out.setdefault(m[1], re.sub(r"\s+", " ", m[2]).strip())
    return out


def finais(regiao: str, ano: int) -> list[tuple[str, str, str, str, str, int]]:
    """Finais de ida e volta: (time A, placar do 1º jogo, placar do 2º, time B, nota, linha); a nota ("X won 5-0 on
    aggregate") pode estar grudada no A ou no B."""
    out = []
    for i, c in enumerate(linhas(f"{regiao}_{ano}.htm")):
        if len(c) >= 5 and re.fullmatch(r"\d+-\d+", c[1]) and not c[2] and re.fullmatch(r"\d+-\d+", c[3]) and c[0] and c[4]:
            a, b, nota = c[0], c[4], ""
            for lado in ("a", "b"):
                x = a if lado == "a" else b
                m = re.search(r"\s+won .*$", x)
                if m:
                    nota = x.strip()   # a frase inteira: "Woolston Working Mens Club won 5-0 on aggregate"
                    x = x[:m.start()].strip()
                    if lado == "a":
                        a = x
                    else:
                        b = x
            out.append((a, c[1], c[3], b, nota, i))
    return out
