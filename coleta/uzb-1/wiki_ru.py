"""Lê os artigos de temporada da Wikipédia em russo (data/coleta/uzb-1/wikipedia/ru/<ano>.txt, baixar_wikipedia_ru.py).
O leitor é o da 1ª revisão (revisao/UZB1/ru.py, 16/12/2026), com o clube no nome do pacote (clubes_uzb.py).

- matriz(ano): a matriz "Результаты матчей" (wikitable antiga ou #invoke:sports results): {(mandante, visitante):
  "g:g"} (o texto da célula: "2:1", "+:-", "-:+"...);
- placares(ano): o mesmo, só as células com placar, em (gm, gv);
- tabela(ano): a tabela final ({{ФТ-команда}}, Module:Sports table ou wikitable antiga);
- jogos(ano): a lista de jogos com data ("Список матчей" e "Football box collapsible").

Uso: python coleta/uzb-1/wiki_ru.py <ano>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "uzb-1" / "wikipedia" / "ru"

# link (ou rótulo) da ru -> clube do pacote (o da revisão; o Chirchiq FK separado do Kimyogar Chirchiq, D-135 b)
LINK = [
    (r"^(АГМК|Алмалык) \(футбольный клуб\)$|^АГМК$|^Алмалык$|^ОКМК", "OKMK"),
    (r"^Академия", "Akademiya Tashkent"), (r"^Ангрен|^Семург", "Angren"), (r"^Андижан|^Навруз", "Andijon"),
    (r"^Арал|^Орол", "Orol Nukus"), (r"^Атласчи", "Atlaschi"), (r"^Бунёдкор|^Бунедкор|^Курувчи", "Bunyodkor"),
    (r"^Бухара|^Нурафшон|^Бухоро", "Bukhara"), (r"^Вабкент|^Вобкент", "Vobkent"), (r"^Гулистан|^Шифокор", "Guliston"),
    (r"^Динамо \(футбольный клуб, Самарканд\)|^Динамо$|^Мароканд|^Самарканд|^Афросиаб", "Dinamo Samarqand"),
    (r"^Дустлик|^Политотдел", "Dustlik"), (r"^Зарафшан", "Zarafshon Navoiy"), (r"^Касансай", "Kosonsoy"),
    (r"^Кимёгар \(футбольный клуб, Алмалык\)", "Kimyogar Olmaliq"),
    (r"^Кимёгар \(футбольный клуб, Чирчик\)", "Kimyogar Chirchiq"), (r"^Чирчик", "Chirchiq"),
    (r"^Коканд|^Темирйулчи", "KOKAND"), (r"^Кызылкум", "Qizilqum"), (r"^Локомотив", "Lokomotiv Tashkent"),
    (r"^МХСК|^ЦСКА|^Пахтакор-79", "MHSK"), (r"^Маш", "Mash'al Mubarek"), (r"^Металлург", "Metallurg Bekabad"),
    (r"^Навбахор", "Navbahor Namangan"), (r"^Насаф", "Nasaf"), (r"^Нефтчи", "Neftchi Fergana"), (r"^Обод", "Obod"),
    (r"^Олимпик", "Olympic Tashkent"), (r"^Пахтакор", "Pakhtakor"), (r"^Согдиана", "Sogdiana Jizzakh"),
    (r"^Сурхан|^АСК", "Surkhon Termez"), (r"^Трактор", "Traktor Tashkent"), (r"^Тупаланг|^Тўпаланг", "To'palang Sariosiyo"),
    (r"^Турон \(футбольный клуб, Фергана\)", "Turon Yaypan"), (r"^Турон|^Туран", "TURON"),
    (r"^Хорезм|^Динамо \(Ургенч", "Khorazm"), (r"^Цементчи|^Сементчи", "Sementchi Kuvasoy"), (r"^Чиланзар", "Chilanzar"),
    (r"^Шахрихан", "Shahrixon"), (r"^Шуртан", "Shurtan Guzar"), (r"^Янгиер", "Yangiyer"), (r"^Уз-Донг|^Уз Донг", "Uz-Dong-Joo"),
]


def _texto(ano: int) -> str:
    arq = PASTA / f"{ano}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def clube(txt: str, ano: int) -> str:
    m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", txt)
    cands = [m.group(1), m.group(2) or ""] if m else [re.sub(r"['{}\[\]]", "", txt).strip()]
    for c in cands:
        c = c.strip().replace("ФК ", "").strip("«» ")
        for rx, nome in LINK:
            if re.search(rx, c):
                if nome == "KOKAND":
                    return "Kokand" if ano <= 2011 else "Kokand 1912"
                if nome == "TURON":
                    return "Orol Nukus" if ano <= 2001 else "Turon Yaypan"
                return nome
    return "?" + (cands[0] if cands else txt)


def _secao(w: str, nomes: list[str]) -> str:
    for n in nomes:
        m = re.search(r"\n=+\s*" + n + r"[^\n]*=+\s*\n", w)
        if m:
            fim = re.search(r"\n==[^=]", w[m.end():])
            return w[m.end(): m.end() + (fim.start() if fim else len(w))]
    return ""


def _num(s: str) -> int | None:
    s = re.sub(r"<[^>]+>|'''|''", "", s).strip().replace("−", "-").replace("–", "-")
    m = re.search(r"-?\d+", s)
    return int(m.group()) if m else None


def tabela(ano: int) -> list[dict]:
    s = _secao(_texto(ano), ["Итоговая таблица", "Турнирная таблица", "Первый этап"])
    out = []
    if "{{ФТ-команда" in s:
        for m in re.finditer(r"\{\{ФТ-команда\|(.*?)\}\}(?=\s*(\{\{|\n|$))", s, re.S):
            ps = re.split(r"\|(?![^\[]*\]\])", m.group(1))
            v, e, d, gp, gc = (_num(x) for x in ps[2:7])
            out.append({"pos": _num(ps[0]), "clube": clube(ps[1], ano), "nome": ps[1], "j": v + e + d, "v": v, "e": e,
                        "d": d, "gp": gp, "gc": gc})
        return out
    if "#invoke:Sports table" in s:
        ordem = [x.strip() for x in re.search(r"team_order\s*=\s*([^\n]+)", s).group(1).split(",") if x.strip()]

        def g(k, t):
            m = re.search(r"\|\s*" + k + "_" + t + r"\s*=\s*([^|\n]*)", s)
            return m.group(1).strip() if m else ""
        for i, t in enumerate(ordem, 1):
            v, e, d, gp, gc = (int(g(k, t) or 0) for k in ("win", "draw", "loss", "gf", "ga"))
            out.append({"pos": i, "clube": clube(g("name", t), ano), "nome": g("name", t), "j": v + e + d, "v": v, "e": e,
                        "d": d, "gp": gp, "gc": gc})
        return out
    m = re.search(r"\{\|(.*?)\n\|\}", s, re.S)
    if not m:
        return out
    for lin in re.split(r"\n\|-[^\n]*", m.group(1))[1:]:
        lin = lin.strip()
        if not lin.startswith("|") or lin.startswith("|}"):
            continue
        cel = [re.sub(r"^\s*(align|style|bgcolor|width)[^|\[]*\|", "", c).strip() for c in re.split(r"\|\||\n\|", lin.lstrip("|"))]
        if len(cel) < 9:
            continue
        nums = [_num(c) for c in cel[2:]]
        if len(nums) >= 7 and None not in nums[:7]:
            j, v, e, d, gp, gc, _pts = nums[:7]
            out.append({"pos": _num(cel[0]), "clube": clube(cel[1], ano), "nome": cel[1], "j": j, "v": v, "e": e, "d": d,
                        "gp": gp, "gc": gc})
    return out


def matriz(ano: int) -> dict[tuple[str, str], str]:
    s = _secao(_texto(ano), ["Результаты матчей"])
    res = {}
    if "#invoke:sports results" in s:
        nomes = {k: clube(v, ano) for k, v in re.findall(r"\|\s*name_(\S+?)\s*=\s*(\[\[[^\n]*?\]\])", s)}
        for a, b, r in re.findall(r"\|\s*match_(\S+?)_(\S+?)\s*=\s*([^\n|]*)", s):
            r = r.strip()
            if r and a in nomes and b in nomes:
                res[(nomes[a], nomes[b])] = r
        return res
    m = re.search(r"\{\|(.*?)\n\|\}", s, re.S)
    if not m:
        return res
    linhas = []
    for lin in re.split(r"\n\|-[^\n]*", m.group(1))[1:]:
        lin = lin.strip()
        if not lin.startswith("|"):
            continue
        cel = re.split(r"\|\|", lin.lstrip("|"))
        vals = [re.sub(r"^\s*(bgcolor|style|align)[^|]*\|", "", c).strip() for c in cel[1:]]
        linhas.append((clube(cel[0], ano), vals))
    clubes = [c for c, _ in linhas]
    for c, vals in linhas:
        for k, v in enumerate(vals[:len(clubes)]):
            v = re.sub(r"<[^>]+>|'''", "", v).strip()
            if clubes[k] != c and v:
                res[(c, clubes[k])] = v
    return res


def placares(ano: int) -> dict[tuple[str, str], tuple[int, int]]:
    saida = {}
    for par, r in matriz(ano).items():
        m = re.fullmatch(r"(\d+)\s*[:–-]\s*(\d+)", r)
        if m:
            saida[par] = (int(m.group(1)), int(m.group(2)))
    return saida


def jogos(ano: int) -> list[dict]:
    w = _texto(ano)
    out = []
    s = _secao(w, ["Список матчей"])
    for m in re.finditer(r"\|\s*(\d\d)\.(\d\d)\.(\d{4})\s*\|\|\s*([^|]*?)\s*\|\|\s*(\[\[[^\]]+\]\])\s*\|\|\s*([^|]+?)\s*\|\|\s*(\[\[[^\]]+\]\])", s):
        d, mo, y, hora, a, r, b = m.groups()
        out.append({"data": f"{y}-{mo}-{d}", "hora": hora.strip(), "m": clube(a, ano), "v": clube(b, ano), "res": r.strip()})
    for m in re.finditer(r"\{\{Football box collapsible(.*?)\n\}\}", w, re.S):
        b = m.group(1)

        def g(k):
            mm = re.search(r"\|\s*" + k + r"\s*=\s*([^\n]*)", b)
            return mm.group(1).strip() if mm else ""
        dt = re.search(r"Start date\|(\d{4})\|(\d+)\|(\d+)", g("date"))
        hora = re.match(r"(\d\d?:\d\d)", g("time"))
        out.append({"data": "%s-%02d-%02d" % (dt.group(1), int(dt.group(2)), int(dt.group(3))) if dt else "",
                    "hora": hora.group(1) if hora else "", "m": clube(g("team1"), ano), "v": clube(g("team2"), ano),
                    "res": g("score")})
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = int(sys.argv[1])
    for x in tabela(a):
        print(x)
    mz = matriz(a)
    print(len(mz), "células na matriz;", sorted({c for p in mz for c in p if c.startswith("?")}) or "todos os clubes lidos")
    print(len(jogos(a)), "jogos na lista")
