"""Jogos dos PDFs da federação vietnamita (VFF, "vff.org.vn/uploads/docs/<ano>.pdf", a fonte que a Wikipédia cita nas
tabelas de 1981/82 a 1998), em data/coleta/vie-1/vff/<ano>.txt (o texto do PDF, extraído por baixar_vff.py com
"pdftotext -raw"). Pendências de fonte de 25/12/2026.

O PDF de cada temporada traz o regulamento, os jogos de cada fase e as tabelas. Os jogos vêm em dois formatos:
- ida e volta na mesma linha (os grupos de ida e volta, 1984 a 1987, 1996 a 1998): "1-0 CAHà Nội - CAHải Phòng 1-4",
  com o 1º placar o da ida (o 1º clube em casa) e o 2º o da volta (o 2º clube em casa), os dois na ordem da linha (o
  "1-4" é CAHà Nội 1, CAHải Phòng 4). A ordem foi conferida pela tabela: com ela, 1997 e 1998 fecham quase inteiros;
  com o placar da volta lido ao contrário, não fecham (12 e 13 clubes errados);
- um jogo por linha (os grupos de turno único e o mata-mata): "An Giang - Công an TPHCM 0-0", "CA TPHCM - CN TPHCM
  (luân lưu 11m: 4-3) 2-2" (os pênaltis, na ordem da linha).
Os números das rodadas ("Vòng 1", "Lượt 2") vêm fora do lugar no texto extraído: as rodadas não são lidas aqui.

Os trechos de texto que o PDF parte em duas linhas, os placares com erro de digitação e as linhas sem placar estão em
CONSERTA (com o motivo). Os nomes vêm abreviados ("CAHN", "SLNA", "CSG", "TCĐS"): APELIDO os leva a uma grafia que
clubes_vie.clube conhece.

Uso como biblioteca: secoes(tp) -> [{"titulo", "etapa", "jogos": [...]}]; para ver e conferir com as tabelas da
Wikipédia: python coleta/vie-1/vff.py <temporada>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import clubes_vie as C  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "vie-1" / "vff"
# temporada -> nome do PDF (vff.org.vn/uploads/docs/<nome>.pdf)
ARQUIVO = {"1980": "1980", "1981/82": "1981-1982", "1982/83": "1982-1983", "1984": "1984", "1985": "1985",
           "1986": "1986", "1987": "1987", "1989": "1989", "1990": "1990", "1991": "1991", "1992": "1992",
           "1993/94": "1993-1994", "1995": "1995", "1996": "1996", "1997": "1997", "1998": "1998"}
# (temporada, nº) -> (texto do PDF, texto corrigido, motivo)
CONSERTA: dict = {
    ("1997", 1): ("0-0 Đồng Tháp 0-0 1-1 Vĩnh Long 1-1", "0-0 Đồng Tháp - Vĩnh Long 1-1",
                  "o PDF repete os placares no meio da linha (\"Đồng Tháp 0-0 1-1 Vĩnh Long\"): ida 0-0 e volta 1-1"),
}
# chave (clubes_vie.chave, sem os espaços) -> grafia que clubes_vie.clube conhece
APELIDO = {
    "cahn": "Công An Hà Nội", "cahanoi": "Công An Hà Nội", "cahp": "Công An Hải Phòng", "cahaiphong": "Công An Hải Phòng",
    "catphcm": "Công An TP HCM", "clbquandoi": "Quân Đội", "quandoi": "Quân Đội", "csg": "Cảng Sài Gòn",
    "cangsg": "Cảng Sài Gòn", "tcds": "Tổng cục Đường sắt", "tcduongsat": "Tổng cục Đường sắt",
    "qktd": "Quân khu Thủ đô", "ttnhue": "Huế", "tthue": "Huế", "ttthue": "Huế",
    "cntphcm": "Sở Công nghiệp TP HCM", "congnghieptphcm": "Sở Công nghiệp TP HCM", "congantphcm": "Công An TP HCM",
    "qndanang": "Quảng Nam Đà Nẵng", "conganqndanang": "Công an Quảng Nam Đà Nẵng",
    "caquangnamdanang": "Công an Quảng Nam Đà Nẵng", "congnhanphukhanh": "Phú Khánh",
    "xaydunghanoi": "Công nhân xây dựng Hà Nội", "congnhanxaydung": "Công nhân xây dựng Hà Nội", "haihung": "GTVT Hải Hưng",
    "nghiabinh": "CN Nghĩa Bình", "duongsat": "Tổng cục Đường sắt", "dsvn": "Tổng cục Đường sắt",
    "canggaigon": "Cảng Sài Gòn", "conganhano": "Công An Hà Nội", "congnghiepviettrivinhphu": "CN Việt Trì Vĩnh Phú",
    # as abreviaturas das tabelas impressas (TABELA_IMPRESSA)
    "slnghean": "Sông Lam Nghệ An", "qd": "Quân Đội", "cnhnninh": "CN Hà Nam Ninh",
}
# os apelidos de uma temporada só: (temporada, chave sem espaços) -> grafia
APELIDO_TP = {
    ("1997", "canghaiphong"): "Công An Hải Phòng",   # 1997 não tem o Cảng Hải Phòng: é o CA Hải Phòng (o par da volta)
}
# "1-0 CAHà Nội - CAHải Phòng 1-4"
DOIS = re.compile(r"^(\d+)\s*-\s*(\d+)\s+(.+?)\s+(\d+)\s*-\s*(\d+)$")
# "CA TPHCM - CN TPHCM (luân lưu 11m: 4-3) 2-2", "Thể Công - Sông Bé (1-3 pen) 0-0"
UM = re.compile(r"^(.+?)\s*(?:\((?:luân lưu 11m:\s*)?(\d+)\s*-\s*(\d+)(?:\s*pen)?\))?\s+(\d+)\s*-\s*(\d+)$")
PAR = re.compile(r"^(.+?\S)\s*-\s+(\S.+?)$|^(.+?\S)\s+-\s*(\S.+?)$")
SECAO = re.compile(r"(?i)^(giai đoạn \d|bảng [a-d]\b|nhóm \d|vòng tứ kết|bán kết|chung kết|vòng chung kết ngược|"
                   r"tranh hạng ba|vòng đấu bảng|vòng bán kết|vòng chung kết)")
TABELA = re.compile(r"(?i)^(xếp hạng|bảng xếp hạng)")


def texto(tp: str) -> str:
    arq = PASTA / f"{ARQUIVO.get(tp, '-')}.txt"
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8").replace("\r", "").replace("\f", "\n")
    for (ano, _), (antes, depois, _motivo) in CONSERTA.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def clube(nome: str, tp: str) -> str:
    n = re.sub(r"\(\*\)|\(Q\)", "", nome).strip(" .(")
    n = re.sub(r"^(?:Vòng \d+|\d+)\s+", "", n)   # o número da rodada colado no nome ("Vòng 2 Long An", "7 Điện Hải Phòng")
    k = C.chave(n).replace(" ", "")
    n = APELIDO_TP.get((tp, k)) or APELIDO.get(k) or n
    c = C.clube(n, tp)
    if c is None:
        raise SystemExit(f"vff: clube sem regra: {nome!r} ({tp})")
    return c


def _par(s: str, tp: str) -> tuple[str, str] | None:
    m = PAR.match(s.strip())
    if not m:
        return None
    a, b = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
    return clube(a, tp), clube(b, tp)


def secoes(tp: str) -> list[dict]:
    """Os jogos de cada trecho do PDF (o título "Bảng A", "Giai đoạn 2", "Bán kết"...), na ordem."""
    saida = [{"titulo": "", "etapa": "", "jogos": [], "tabela": False}]
    etapa = ""
    for i, linha in enumerate(texto(tp).split("\n")):
        s = re.sub(r"\s+", " ", linha).strip()
        if not s:
            continue
        if SECAO.match(s):
            if re.match(r"(?i)^giai đoạn \d", s):
                etapa = s.rstrip(":")
            saida.append({"titulo": s.rstrip(":"), "etapa": etapa, "jogos": [], "tabela": False})
            continue
        if TABELA.match(s):
            saida[-1]["tabela"] = True
            continue
        if saida[-1]["tabela"]:
            continue
        m = DOIS.match(s)
        p = _par(m.group(3), tp) if m else None
        if m and p:
            a, b = p
            base = {"linha": i + 1, "pm": None, "pv": None}
            saida[-1]["jogos"].append(dict(base, mandante=a, visitante=b, gm=int(m.group(1)), gv=int(m.group(2)), perna=1))
            # a volta: o 2º clube em casa; o placar na ordem da linha
            saida[-1]["jogos"].append(dict(base, mandante=b, visitante=a, gm=int(m.group(5)), gv=int(m.group(4)), perna=2))
            continue
        m = UM.match(s)
        p = _par(m.group(1), tp) if m else None
        if m and p:
            a, b = p
            saida[-1]["jogos"].append({"linha": i + 1, "mandante": a, "visitante": b, "gm": int(m.group(4)),
                                       "gv": int(m.group(5)), "pm": int(m.group(2)) if m.group(2) else None,
                                       "pv": int(m.group(3)) if m.group(3) else None, "perna": None})
    return [s for s in saida if s["jogos"]]


def liga(tp: str) -> list[dict]:
    """Os jogos das temporadas de tabela única (1997 e 1998), com a rodada: as linhas vêm na ordem das rodadas da ida (n/2
    por rodada, n clubes), e a volta é a rodada + n - 1 ("Vòng 1 ... Vòng 12" em 1997). Confere que cada clube joga uma vez
    por rodada."""
    js = [dict(j) for s in secoes(tp) for j in s["jogos"]]
    clubes = {c for j in js for c in (j["mandante"], j["visitante"])}
    n = len(clubes)
    ida = [j for j in js if j["perna"] == 1]
    assert len(ida) == n * (n - 1) // 2 and len(js) == 2 * len(ida), (tp, len(ida), n)
    for k, j in enumerate(ida):
        j["rodada"] = k // (n // 2) + 1
    for k in range(0, len(js), 2):   # a volta vem logo depois da ida, na mesma linha
        js[k + 1]["rodada"] = js[k]["rodada"] + n - 1
    for r in range(1, 2 * (n - 1) + 1):
        cs = [c for j in js if j["rodada"] == r for c in (j["mandante"], j["visitante"])]
        assert len(cs) == len(set(cs)) == n, (tp, r)
    return js


def grupos(tp: str, secoes_wiki: list[dict]) -> list[tuple[str, str, list[dict]]]:
    """Os jogos dos grupos das temporadas em fases (1986 a 1996: wiki_fases.py) que o pacote só tem pela tabela: o trecho
    do PDF com os mesmos clubes da tabela da Wikipédia (fonte VFF) entra só quando os jogos fecham essa tabela clube a
    clube (no estilo "WL PK", com a vitória nos pênaltis como vitória). [(fase, grupo, jogos)]."""
    saida = []
    for s in secoes(tp):
        clubes = {c for j in s["jogos"] for c in (j["mandante"], j["visitante"])}
        for w in secoes_wiki:
            t = w["tabela"]
            if not t or w["jogos"] or t[0]["jogos"] is None or {x["clube"] for x in t} != clubes:
                continue
            if not difs(s["jogos"], t) or not difs(s["jogos"], t, pk=True):
                saida.append((w["fase"], w["grupo"], s["jogos"]))
    return saida


# D-287 (30/12/2026): as tabelas impressas no PDF que valem como a tabela final (D-74), por fecharem por dentro
# (vitórias = derrotas, gols pró = gols contra, os jogos de cada clube): temporada -> [(título no PDF, fase, grupo)]
TABELA_IMPRESSA = {
    "1997": [("Bảng xếp hạng chung cuộc", "Liga", "")],
    "1987": [("Xếp hạng bảng B", "Primeira fase", "Grupo B")],
}
# erros de digitação das tabelas impressas: (temporada, clube) -> ({campo: valor}, motivo)
TABELA_CORRIGE = {
    ("1997", "Hải Quan"): ({"pontos": 31}, "o PDF imprime 21 pontos; 9-4-9 dá 31, e com 31 os pontos fecham a tabela"),
    ("1987", "Công An Hà Nội (1956)"): ({"gp": 30, "gc": 20},
                                       "o PDF imprime 31/12; com 30/20 (o saldo da Wikipédia) os gols pró e contra do "
                                       "grupo fecham (189 e 189)"),
}
# "1 Cảng Sài Gòn 11 4 7 20/17 37", "10 . Khánh Hòa 8 4 10 20/23 28"
LINHA_TABELA = re.compile(r"^(\d+)\s*\.?\s+(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*/\s*(\d+)\s+(\d+)$")


def tabela_impressa(tp: str, titulo: str, pv: int) -> list[dict]:
    """A tabela impressa no PDF depois do título (TABELA_IMPRESSA), com as correções de TABELA_CORRIGE; o ajuste é a
    diferença entre os pontos impressos e pv * V + E (as punições, como na Wikipédia)."""
    linhas = texto(tp).split("\n")
    i = next(k for k, l in enumerate(linhas) if re.sub(r"\s+", " ", l).strip().rstrip(":").lower() == titulo.lower())
    saida = []
    for l in linhas[i + 1:]:
        s = re.sub(r"\s+", " ", l).strip()
        if s.startswith("XH "):
            continue
        m = LINHA_TABELA.match(s)
        if not m:
            break
        c = clube(m.group(2), tp)
        x = {"pos": int(m.group(1)), "nome": m.group(2).strip(" ."), "clube": c, "v": int(m.group(3)),
             "e": int(m.group(4)), "d": int(m.group(5)), "gp": int(m.group(6)), "gc": int(m.group(7)),
             "pontos": int(m.group(8)), "nota": ""}
        corr = TABELA_CORRIGE.get((tp, c))
        if corr:
            antes = {k: x[k] for k in corr[0]}
            x.update(corr[0])
            x["nota"] = f"{', '.join(f'{k} {v}' for k, v in corr[0].items())} ({corr[1]}; impresso: " \
                        f"{', '.join(f'{k} {v}' for k, v in antes.items())})"
        x["jogos"] = x["v"] + x["e"] + x["d"]
        x["ajuste"] = x["pontos"] - (pv * x["v"] + x["e"])
        saida.append(x)
    assert sum(x["v"] for x in saida) == sum(x["d"] for x in saida), (tp, titulo, "vitórias != derrotas")
    assert len({x["jogos"] for x in saida}) == 1, (tp, titulo, "jogos")
    # 1997: 314 gols pró (os "314 bàn thắng" do texto do PDF) e 315 contra: 1 gol que não fecha, sem como saber de quem
    assert abs(sum(x["gp"] for x in saida) - sum(x["gc"] for x in saida)) <= 1, (tp, titulo, "gols pró != contra")
    return saida


def tabela(jogos: list[dict], pk: bool = False) -> dict[str, tuple]:
    """(jogos, v, e, d, gp, gc) de cada clube; com pk, o empate decidido nos pênaltis conta vitória para o vencedor e
    empate para o perdedor (o estilo "WL PK" das tabelas da Wikipédia)."""
    t = defaultdict(lambda: [0] * 6)
    for j in jogos:
        for c, gp, gc, pp, pc in ((j["mandante"], j["gm"], j["gv"], j["pm"], j["pv"]),
                                  (j["visitante"], j["gv"], j["gm"], j["pv"], j["pm"])):
            x = t[c]
            x[0] += 1
            if gp != gc:
                x[1 if gp > gc else 3] += 1
            elif pk and pp is not None and pp > pc:
                x[1] += 1
            else:
                x[2] += 1
            x[4] += gp
            x[5] += gc
    return {c: tuple(x) for c, x in t.items()}


def difs(jogos: list[dict], tab: list[dict], pk: bool = False) -> list[str]:
    """As diferenças entre a tabela dos jogos e a tabela `tab` (linhas com clube, jogos, v, e, d, gp, gc)."""
    calc = tabela(jogos, pk)
    saida = []
    for x in tab:
        pub = (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"])
        if calc.get(x["clube"]) != pub:
            saida.append(f"{x['clube']}: jogos {calc.get(x['clube'])}, tabela {pub}")
    for c in set(calc) - {x["clube"] for x in tab}:
        saida.append(f"{c}: nos jogos e fora da tabela")
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    import wiki_fases as WF
    import fontes as F
    tp = sys.argv[1]
    tabs = [(s["fase"], s["grupo"], s["tabela"]) for s in WF.secoes(tp) if s["tabela"]] if tp in WF.TEMPORADAS else \
        [("Liga", "", F.wiki_tabela(tp))]
    for s in secoes(tp):
        clubes = {c for j in s["jogos"] for c in (j["mandante"], j["visitante"])}
        alvo = next(((f, g, t) for f, g, t in tabs if {x["clube"] for x in t} == clubes), None)
        print(f"== {s['etapa']} | {s['titulo']} | {len(s['jogos'])} jogos | {len(clubes)} clubes | "
              f"tabela: {alvo[0] + ' ' + alvo[1] if alvo else '-'}")
        if alvo:
            for pk in (False, True):
                d = difs(s["jogos"], alvo[2], pk)
                print(f"   pk={pk}: {len(d)} diferenças")
                for x in d:
                    print("     ", x)
        if "-v" in sys.argv:
            for j in s["jogos"]:
                print("   ", j["linha"], j["mandante"], j["gm"], j["gv"], j["visitante"], j["pm"], j["pv"], j["perna"])
