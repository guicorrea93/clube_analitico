"""Jogos dos artigos das temporadas na Wikipédia em vietnamita (data/coleta/vie-1/wikipedia/vi/<temporada>.txt, baixados
por baixar_wikipedia_vi.py), pendências de fonte de 25/12/2026.

Os artigos de algumas temporadas trazem cada jogo num "{{football box collapsible" (ou "{{footballbox"), com a data
("1 tháng 3 năm 1998"), a hora, o placar, os autores dos gols ("[[Ngô Quang Trường|Quang Trường]] {{goal|39}}",
"{{goal|86|o.g.}}" gol contra, "{{goal|88|pen.}}" pênalti, "{{goal|90+1}}" acréscimo), o estádio e o público, quase
sempre com o link do relatório da época (vnn.vn, vnexpress, o site da VFF). O gol contra vem na linha do clube que ganhou
o gol (o jogador é do outro clube).

Uso como biblioteca: jogos(tp) -> [{"data", "hora", "mandante", "visitante", "gm", "gv", "gols": [...], "publico",
"estadio", "rodada"}]; para ver: python coleta/vie-1/wiki_vi.py <temporada>
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_vie import clube as _clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "vie-1" / "wikipedia" / "vi"
# o nome do link ou do texto do artigo vi -> uma grafia que clubes_vie.clube conhece
APELIDO = {"cau lac bo quan doi": "Quân Đội", "hai quan": "Hải Quan"}
# as predefinições de clube do artigo ("{{SLNA}}", "{{HNFC}}") -> uma grafia que clubes_vie.clube conhece; as que não estão
# aqui (TTBP, PHFC, BNFC: clubes da 2ª divisão, nos jogos da repescagem) deixam o jogo de fora
PREDEF = {"BFC": "Becamex Bình Dương", "BHCMC": "Becamex Bình Dương", "SLNA": "SLNA", "ĐATH": "Thanh Hóa",
          "THFC": "Thanh Hóa", "HAGL": "HAGL", "TBĐFC": "Bình Định", "BĐFC": "Bình Định", "SHBĐN": "SHB Đà Nẵng",
          "HPFC": "Hải Phòng", "HNFC": "Hà Nội T&T", "HLHT": "Hồng Lĩnh Hà Tĩnh", "VTFC": "Viettel",
          "HCMC": "Thành phố Hồ Chí Minh", "NĐFC": "Nam Định", "TXNĐ": "Nam Định", "SGFC": "Sài Gòn",
          "CAHN": "Công An Hà Nội", "KHFC": "Sanna Khánh Hòa", "TQNFC": "Than Quảng Ninh", "PVFCAND": "PVF-CAND"}
CAIXA = re.compile(r"\{\{\s*football ?box(?: collapsible)?\s*\n(.*?)\n\}\}", re.S | re.I)
RODADA = re.compile(r"(?m)^=+\s*Vòng\s+(\d+)\s*=+\s*$")


def arquivo(tp: str) -> Path:
    return PASTA / f"{tp.replace('/', '-')}.txt"


def _limpa(v: str) -> str:
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<nowiki>.*?</nowiki>|<[^>]+>", "", v, flags=re.S)
    return v.strip()


def clube(campo: str, tp: str) -> str | None:
    """O clube do campo team1/team2 ("[[Đội bóng đá Thể Công|Câu lạc bộ Quân đội]]", "{{SLNA}}"): pelo texto do link;
    se não conhece, pelo artigo ligado; None na predefinição de fora de PREDEF."""
    import clubes_vie as C
    v = _limpa(campo)
    p = re.fullmatch(r"\{\{\s*([^|}]+?)\s*(?:\|[^}]*)?\}\}", v)
    if p:
        return _clube(PREDEF[p.group(1)], tp) if p.group(1) in PREDEF else None
    m = re.search(r"\[\[([^|\]]+)(?:\|([^\]]+))?\]\]", v)
    candidatos = [m.group(2) or m.group(1), m.group(1)] if m else [re.sub(r"\{\{[^}]*\}\}", "", v)]
    for n in candidatos:
        n = re.sub(r"^(Câu lạc bộ bóng đá|Đội bóng đá|CLB)\s+", "", n.strip()).strip()
        n = APELIDO.get(C.chave(n), n)
        # "Công an Thành phố Hồ Chí Minh": até 2025 é o Công An TP Hồ Chí Minh de 1979 (clubes_vie.py dá o nome de
        # 2025/26, o do Thành phố Hồ Chí Minh)
        if re.fullmatch(r"cong an (thanh pho (ho chi minh|hcm)|tp hcm)( \(1975\))?", C.chave(n)) and tp < "2025/26":
            n = "Công An TP HCM"
        c = _clube(n, tp)
        if c:
            return c
    raise SystemExit(f"wiki_vi: clube sem regra: {campo!r} ({tp})")


def _data(v: str) -> str | None:
    m = re.search(r"(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})", v)
    if not m:
        return None
    return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()


def gols(campo: str) -> list[tuple[str, int | None, int | None, str]] | None:
    """[(jogador, minuto, acréscimo, tipo)] do campo goals1/goals2; None quando uma marca não se lê."""
    v = _limpa(campo)
    v = re.sub(r"\{\{(?!\s*goal\b)[^{}]*\}\}", "", v, flags=re.I)   # cartões ("{{yel|21}}", "{{Thẻ đỏ|0|24}}"), bandeiras
    v = re.sub(r"\{\{\s*goal\b([^{}]*)\}\}", lambda g: "{{goal" + re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", g.group(1)) + "}}", v,
               flags=re.I)   # "{{goal||[[Phạt đền|p.đ.]]}}"
    saida = []
    for m in re.finditer(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]\s*((?:\{\{\s*goal\b[^}]*\}\}\s*)+)|"
                         r"([^\[\]{}*\n<>]+?)\s*((?:\{\{\s*goal\b[^}]*\}\}\s*)+)", v, flags=re.I):
        nome = re.sub(r"\s+", " ", m.group(1) or m.group(3) or "").strip(" *,;")
        for g in re.finditer(r"\{\{\s*goal\b([^}]*)\}\}", m.group(2) or m.group(4), flags=re.I):
            # a predefinição vem em pares (minuto, tipo): "{{goal|25||31}}" são dois gols, "{{goal||p.đ.}}" um pênalti
            # sem o minuto, "{{goal}}" um gol sem o minuto
            partes = [p.strip() for p in g.group(1).split("|")[1:]] or [""]
            k = 0
            while k < len(partes):
                mi = partes[k]
                tipo = partes[k + 1] if k + 1 < len(partes) else ""
                if re.match(r"\d", tipo):   # "{{goal|12|45}}": o 2º também é minuto
                    tipo, k = "", k + 1
                else:
                    k += 2
                if mi and not re.fullmatch(r"\d+(?:\+\d*)?'?", mi):
                    return None   # uma marca que não é minuto onde se espera o minuto
                mm = re.fullmatch(r"(\d+)(?:\+(\d*))?'?", mi)   # "90+": nos acréscimos, sem o minuto deles
                t = "contra" if re.match(r"(?i)o\.?\s*g|l\.?\s*n", tipo) else \
                    "penalti" if re.match(r"(?i)pen|p\.?\s*đ|ph", tipo) else "normal"
                saida.append((nome, int(mm.group(1)) if mm else None, int(mm.group(2)) if mm and mm.group(2) else None, t))
    return saida


def jogos(tp: str) -> list[dict]:
    arq = arquivo(tp)
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8")
    rodadas = [(m.start(), int(m.group(1))) for m in RODADA.finditer(t)]
    saida = []
    for cx in CAIXA.finditer(t):
        b = cx.group(1)

        def campo(k: str) -> str:
            m = re.search(rf"(?m)^\s*\|\s*{k}\s*=(.*?)(?=^\s*\|\s*[a-z0-9_]+\s*=|\Z)", b, flags=re.S)
            return m.group(1).strip() if m else ""

        sc = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", _limpa(campo("score")))
        if not sc:
            continue
        rod = next((r for p, r in reversed(rodadas) if p < cx.start()), None)
        m, v = clube(campo("team1"), tp), clube(campo("team2"), tp)
        if not m or not v:
            continue
        pub = re.sub(r"\D", "", _limpa(campo("attendance")))
        hora = re.match(r"\s*(\d{1,2})[:h](\d{2})", _limpa(campo("time")))
        g1, g2 = gols(campo("goals1")), gols(campo("goals2"))
        saida.append({"data": _data(campo("date")), "hora": f"{int(hora.group(1)):02d}:{hora.group(2)}" if hora else None,
                      "mandante": m, "visitante": v,
                      "gm": int(sc.group(1)), "gv": int(sc.group(2)), "gols1": g1, "gols2": g2,
                      "publico": int(pub) if pub else None, "estadio": _limpa(re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", campo("stadium"))),
                      "rodada": rod, "relatorio": _limpa(campo("report"))[:200]})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(sys.argv[1])
    print(len(js), "jogos")
    for j in js:
        print(j["rodada"], j["data"], j["hora"], j["mandante"], j["gm"], j["gv"], j["visitante"], j["publico"], "|",
              j["gols1"], "|", j["gols2"])
