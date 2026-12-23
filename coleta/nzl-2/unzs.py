"""Leitor das páginas de ano das ligas regionais do Ultimate New Zealand Soccer (data/coleta/nzl-2/unzs/<Região>_<ano>.htm,
baixadas por baixar_unzs.py; também os subsites das federações: Capital_<ano>, CentralFootball_<ano>, Mainland_<ano>,
FootballSouth_<ano>).

A página é iso-8859-1, em tabelas HTML. Cada divisão é um bloco:
- a matriz de resultados: a 1ª linha tem o nome da divisão (ou nada, nas páginas de 2004 em diante e nos subsites) e as
  siglas dos times; cada linha seguinte, o time da casa e os placares contra cada visitante ("2-1", "0-0a" com a letra
  da nota, "DNP" não jogado, "A" sem placar: ver a nota, "1-3 0-2" dois jogos no mesmo campo). As colunas quase sempre
  seguem a ordem das linhas, mas às vezes vêm ao contrário (Northern 1983, turno único em triângulo): a coluna é ligada
  ao time pela inicial da sigla. Casos de 1993 em diante:
  - a 2ª linha de um time sem o nome (1ª célula vazia): mais jogos no campo dele (Central Football 2023, 4 turnos);
  - siglas repetidas no cabeçalho (duas matrizes lado a lado: Mainland 2018, liga de qualificação);
  - mais siglas que linhas: o time sem linha (Football South 2006-2009, "Soccersouth Youth") sai da tabela ou de
    Bloco.extras (Northern 2010 P: os 18 da fase de classificação, com os resultados dela);
- a tabela: " | P | W | D | L | F | A | GD | Pts" (logo depois da matriz, com a 1ª célula vazia) ou com o nome da divisão
  na 1ª célula quando não há matriz; a linha vazia no meio da tabela (liga dividida em duas metades depois do 1º turno,
  Football South 2008-2009 e 2020) não a encerra;
- as notas de rodapé, da página toda: "a | Metro College fielded ineligible player, lost points - both points awarded
  to Mt Roskill" (minúsculas: o placar vale, os pontos não; maiúsculas: vitória sem placar ou caso especial);
- a final de ida e volta (Southern 1980-1986 e 1993-1995): "Caversham | 0-2 |  | 0-3 | Woolston Working Mens Club won 5-0
  on aggregate" (os dois placares do ponto de vista do 1º time; o 1º jogo no campo dele, o 2º no do outro).

blocos(regiao, ano) ou blocos_arq("Capital_2000") -> [Bloco]; notas(regiao, ano) ou notas_arq(...) -> {letra: texto};
finais(regiao, ano) -> [(a, p1, p2, b, nota, linha)].
"""
from __future__ import annotations

import difflib
import html
import re
from dataclasses import dataclass, field
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "nzl-2" / "unzs"
CAB = ["P", "W", "D", "L", "F", "A"]
_NOTA = re.compile(r"[A-Za-z]|\*+|\^+|#")
_PLACAR = re.compile(r"\d+\s*-\s*\d+")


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


def _ini(n: str) -> str:
    return re.sub(r"^(The )", "", n)[0].upper()


def _casa(n: str, sigla: str) -> bool:
    """A sigla começa pela inicial do nome ou, se não, pela de outra palavra dele ("HS" = Christchurch HSOB)."""
    return _ini(n) == sigla[0] or sigla[0] in {w[0].upper() for w in re.split(r"[\s\-]+", n) if w}


@dataclass
class Bloco:
    nome: str
    linha: int                                   # índice da 1ª linha (<tr>) do bloco na página
    siglas: list[str] = field(default_factory=list)
    pos_siglas: list[int] = field(default_factory=list)     # coluna (célula) de cada sigla no cabeçalho
    linhas_matriz: list[tuple[int, list[str]]] = field(default_factory=list)   # (índice da linha, células)
    tabela: list[dict] = field(default_factory=list)        # pos, nome, j, v, e, d, gp, gc, pts, extra
    extras: list[str] = field(default_factory=list)         # times das colunas sem linha na matriz (ver colunas)

    @property
    def times(self) -> list[str]:
        return [c[0] for _, c in self.linhas_matriz]

    def todos(self) -> list[str]:
        """Os times das linhas e, depois, os das colunas sem linha (da tabela ou de extras)."""
        t = self.times
        if len(self.siglas) <= len(t):
            return t
        perto = lambda x: any(difflib.SequenceMatcher(None, x.lower(), y.lower()).ratio() > 0.85 for y in t)
        de_fora = [x for x in self.extras if x not in t] or [r["nome"] for r in self.tabela if not perto(r["nome"])]
        return t + de_fora

    def colunas(self) -> list[int]:
        """Índice do time (em todos()) de cada coluna: na ordem, ou ao contrário, conferido pela inicial; com siglas
        repetidas (matrizes lado a lado) ou a mais (times sem linha), pela inicial, na ordem."""
        t, s = self.times, self.siglas
        if len(t) == len(s):
            if all(_ini(t[k]) == s[k][0] for k in range(len(s))):
                return list(range(len(s)))
            if all(_ini(t[len(s) - 1 - k]) == s[k][0] for k in range(len(s))):
                return list(range(len(s) - 1, -1, -1))
            if all(_casa(t[k], s[k]) for k in range(len(s))):
                return list(range(len(s)))
            if all(_casa(t[len(s) - 1 - k], s[k]) for k in range(len(s))):
                return list(range(len(s) - 1, -1, -1))
            raise AssertionError(("siglas", self.nome, t, s))
        if t and len(s) % len(t) == 0 and s == s[:len(t)] * (len(s) // len(t)) and \
                all(_ini(t[k]) == s[k][0] for k in range(len(t))):
            return list(range(len(t))) * (len(s) // len(t))
        if len(s) > len(t):
            todos = self.todos()
            if len(todos) != len(s):
                raise AssertionError(("siglas sem time", self.nome, todos, s))
            usados: set[int] = set()
            out = []
            prox = 0   # as linhas, na ordem; o que não bate com a próxima linha é um dos de fora, pela inicial
            for x in s:
                if prox < len(t) and _ini(t[prox]) == x[0]:
                    out.append(prox)
                    usados.add(prox)
                    prox += 1
                    continue
                k = next((k for k in range(len(t), len(todos)) if k not in usados and _ini(todos[k]) == x[0]), None)
                if k is None:
                    raise AssertionError(("sigla sem time", self.nome, x, todos, s))
                out.append(k)
                usados.add(k)
            if prox != len(t):
                raise AssertionError(("linhas sem coluna", self.nome, t, s))
            return out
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
                    if (k, col[j]) in cel:   # matrizes lado a lado: mais jogos no mesmo campo
                        cel[(k, col[j])] = (cel[(k, col[j])][0] + " " + x, cel[(k, col[j])][1])
                    else:
                        cel[(k, col[j])] = (x, i)
        # turno único em triângulo (todas as células de um lado da diagonal): o mando não é conhecido
        tri = all((b, a) not in cel for (a, b) in cel) and (all(a < b for a, b in cel) or all(a > b for a, b in cel))
        t = self.todos()
        out = []
        for (a, b), (x, i) in sorted(cel.items()):
            for parte in re.findall(r"\d+\s*-\s*\d+\s*(?:[A-Za-z#]|\*+|\^+)?(?![\d-])|[A-Za-z]+\*?|\S+", x):
                m = re.fullmatch(r"(\d+)\s*-\s*(\d+)\s*((?:[A-Za-z#]|\*+|\^+)?)", parte)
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
    return bool(c) and len(sig) >= 3 and all(re.fullmatch(r"[A-Z][A-Za-z&.'\-]{0,5}", x) for x in sig) \
        and sig[:2] != ["P", "W"]


def _e_cab_tabela(c: list[str]) -> bool:
    return len(c) > 6 and c[1:7] == CAB


def _int(x: str) -> int | None:
    x = x.strip().replace("−", "-")
    return int(x) if re.fullmatch(r"[+-]?\d+", x) else None


def _e_nota(c: list[str]) -> bool:
    return len(c) > 1 and bool(_NOTA.fullmatch(c[0])) and len(c[1]) > 15


def _linha_tabela(c: list[str]) -> bool:
    return len(c) > 8 and bool(c[0]) and all(_int(x) is not None for x in c[1:7])


def _acerta(out: list[Bloco]) -> list[Bloco]:
    """Tabela presa à matriz errada (Mainland 2018: as duas matrizes vêm antes das duas tabelas): a tabela vai para a
    matriz sem tabela cujos times ela tem, e a tabela com nome próprio ("QUALIFYING LGE") vai para a matriz que ficou."""
    chave = lambda n: re.sub(r"[^a-z]", "", n.lower())
    nomes = lambda b: {chave(r["nome"]) for r in b.tabela}
    for k, b in enumerate(out):
        de_b = {chave(x) for x in b.times + b.extras}
        if not (b.tabela and b.linhas_matriz) or nomes(b) <= de_b or \
                len(nomes(b) & de_b) >= len(b.times) - 1 and len(nomes(b)) <= len(b.siglas):
            continue   # a tabela é da matriz (salvo um nome escrito diferente ou o time sem linha)
        dono = next((o for o in out[:k] if o.linhas_matriz and not o.tabela and nomes(b) == {chave(x) for x in o.times}),
                    None)
        if dono is None:
            continue
        dono.tabela, b.tabela = b.tabela, []
        so_tab = next((o for o in out[k + 1:] if o.tabela and not o.linhas_matriz
                       and nomes(o) == {chave(x) for x in b.times}), None)
        if so_tab is not None:
            b.tabela = so_tab.tabela
            out.remove(so_tab)
    return out


def blocos_arq(stem: str) -> list[Bloco]:
    ls = linhas(f"{stem}.htm")
    out: list[Bloco] = []
    atual: Bloco | None = None
    modo = ""
    for i, c in enumerate(ls):
        if not any(c):
            modo = {"matriz": "pos_matriz", "tabela": "pos_tabela"}.get(modo, modo)
            continue
        if (c[0] or modo != "matriz") and _e_matriz(c):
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
            if not c[0] and atual.linhas_matriz and any(_PLACAR.search(x) for x in c[1:]):
                # 2ª linha do mesmo time (mais jogos no campo dele): junta às células da linha de cima
                i0, c0 = atual.linhas_matriz[-1]
                c0 = c0 + [""] * (len(c) - len(c0))
                atual.linhas_matriz[-1] = (i0, [a if not b else (f"{a} {b}" if a else b) for a, b in
                                                zip(c0, c + [""] * (len(c0) - len(c)))])
                continue
            atual.linhas_matriz.append((i, c))
            continue
        if modo == "pos_tabela" and atual.tabela and _linha_tabela(c):
            modo = "tabela"   # a tabela continua depois da linha vazia (liga dividida em duas metades)
        if modo == "tabela" and len(c) > 8:
            nums = [_int(x) for x in c[1:9]]
            if nums[7] is None and (m := re.fullmatch(r"([+-]?\d+)\s*(\*+|\^+|#|[a-z])", c[8].strip())):
                nums[7] = int(m[1])   # pontos com a marca da nota ("52*": pontos tirados ou dados, ver as notas)
            if c[0] and all(n is not None for n in nums[:6]):
                atual.tabela.append({"pos": len(atual.tabela) + 1, "nome": c[0], "j": nums[0], "v": nums[1], "e": nums[2],
                                     "d": nums[3], "gp": nums[4], "gc": nums[5],
                                     "pts": nums[7] if nums[7] is not None else nums[6], "linha": i,
                                     "extra": " ".join(x for x in c[9:] if x)})
    return _acerta(out)


def blocos(regiao: str, ano: int) -> list[Bloco]:
    return blocos_arq(f"{regiao}_{ano}")


def notas_arq(stem: str) -> dict[str, str]:
    """Notas de rodapé da página: as das tabelas ("a | ...") e as soltas no texto ("*: Western awarded points ...")."""
    ls = linhas(f"{stem}.htm")
    out = {c[0]: " ".join(x for x in c[1:] if x) for c in ls if _e_nota(c)}
    for c in ls:   # a nota numa célula só: "* The match was drawn 2-2, but Red Sox fielded an ineligible player ..."
        if c and (m := re.fullmatch(r"(\*+|\^+|#|[a-z])\s*[-:]?\s+(\S.{15,})", c[0])):
            out.setdefault(m[1], m[2])
    t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<table.*?</table>", " ", (PASTA / f"{stem}.htm")
                                                       .read_text(encoding="latin-1"), flags=re.S | re.I)))
    for m in re.finditer(r"(?m)(\*+|\^+)\s*:\s*([^\n]+)", t):
        out.setdefault(m[1], re.sub(r"\s+", " ", m[2]).strip())
    for m in re.finditer(r"(?m)(\*+|\^+)[ \t\xa0]+([A-Z0-9][^\n*]{15,})", t):   # "* The match was drawn 2-2, but ..."
        out.setdefault(m[1], re.sub(r"\s+", " ", m[2]).strip())
    tudo = html.unescape(re.sub(r"<[^>]+>", " ", (PASTA / f"{stem}.htm").read_text(encoding="latin-1")))
    for m in re.finditer(r"(?m)^[ \t\xa0]*([a-z])[ \t\xa0]*[-:]?[ \t\xa0]+([A-Za-z0-9][^\n]{15,})", tudo):
        out.setdefault(m[1], re.sub(r"\s+", " ", m[2]).strip())   # "  a  Central won 4-2, but ...", "a - Lower Hutt won"
    return out


def notas(regiao: str, ano: int) -> dict[str, str]:
    return notas_arq(f"{regiao}_{ano}")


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
