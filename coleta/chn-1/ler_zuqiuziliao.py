"""Lê os quadros de resultados (战绩表) das páginas do zuqiuziliao.cn (Web Archive; baixar_zuqiuziliao.py), de 1951 a
1993, e liga cada quadro a uma tabela da RSSSF (pendência de fonte de 25/12/2026: de 1951 a 1992 a RSSSF quase só tem as
tabelas).

- Quadro: um bloco de linhas de uma tabela HTML em que a linha k tem a diagonal ("X", "-", "--") na coluna k+1; o nome
  de cada time é a 1ª célula da linha; cada célula traz o placar do time da linha contra o da coluna ("2:1") e, embaixo,
  os autores (fora: não se sabe o lado de cada um em todas as células). Célula com um placar só: turno único em sede
  (cidade-sede, sem mando); com dois ou mais: os jogos do par, sem o mando (fica fora).
- O quadro só vale quando cada linha, somada, dá a linha de um time de uma tabela da RSSSF do mesmo ano (jogos, vitórias,
  empates, derrotas, gols pró e contra) e o quadro inteiro fecha com essa tabela, time a time; o nome do time do pacote
  sai da RSSSF. Placar de uma célula que não é o espelho da célula do outro lado: o quadro fica fora.
- Resultado levado de uma fase para a outra (o par que já se enfrentou não joga de novo; 1961: "在第一阶段已相遇的队不再比赛"):
  o mesmo par com o mesmo placar num quadro anterior da página não é outro jogo; se aquele quadro entrou,
  fica só lá; se não entrou, entra com o grupo do quadro novo e a marca "levado".
- O intervalo do torneio (para a nota da D-228) é o do título da página ("（1961年9月3日-11月8日）").

Uso como biblioteca: quadros(ano, tabelas_rsssf) -> {"jogos": [...], "intervalo": "data entre ...", "relato": [...]};
para ver: python coleta/chn-1/ler_zuqiuziliao.py <ano>
"""
from __future__ import annotations

import html
import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CACHE = AQUI.parent.parent / "data" / "cache" / "zuqiuziliao-chn-1"
DIAGONAL = {"x", "X", "-", "--", "×", "—", "－"}
PLACAR = re.compile(r"^(\d{1,2})\s*[:：]\s*(\d{1,2})$")


def _limpo(x: str) -> str:
    x = re.sub(r"(?i)<br\s*/?>|</p>", " / ", x)
    x = html.unescape(re.sub(r"<[^>]+>", " ", x))
    x = re.sub(r"[ \t\r\n\xa0　]+", " ", x)
    return re.sub(r"\s*/\s*(?:/\s*)*", " / ", x).strip(" /")


def linhas(ano: int) -> list[list[str]]:
    """As linhas de todas as tabelas da página, cada uma com as células limpas."""
    arq = CACHE / f"{ano}a.htm"
    if not arq.exists():
        return []
    s = arq.read_bytes().decode("gb18030", "replace")
    s = re.sub(r"(?is)<(script|style).*?</\1>", "", s)
    saida = []
    for tr in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", s):
        cel = [_limpo(c) for c in re.findall(r"(?is)<t[dh]\b[^>]*>(.*?)(?=<t[dh]\b|$)", tr)]
        saida.append(cel)
    return saida


def intervalo(ano: int) -> str | None:
    """"data entre 03/09 e 08/11" do título da página ("（1961年9月3日-11月8日）"; o 2º mês pode faltar)."""
    arq = CACHE / f"{ano}a.htm"
    if not arq.exists():
        return None
    t = _limpo(arq.read_bytes().decode("gb18030", "replace"))
    m = re.search(rf"{ano}年(\d{{1,2}})月(\d{{1,2}})日?\s*[-－—–~至]\s*(?:(\d{{4}})年)?(?:(\d{{1,2}})月)?(\d{{1,2}})日", t)
    if not m:
        return None
    m1, d1, a2, m2, d2 = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4) or m.group(1)), int(m.group(5))
    if a2 and int(a2) != ano:
        return f"data entre {d1:02d}/{m1:02d}/{ano} e {d2:02d}/{m2:02d}/{a2}"
    return f"data entre {d1:02d} e {d2:02d}/{m2:02d}" if m1 == m2 else f"data entre {d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"


def _placares(celula: str) -> list[tuple[int, int]]:
    return [(int(m.group(1)), int(m.group(2))) for m in (PLACAR.match(p.strip()) for p in celula.split(" / ")) if m]


def blocos(ls: list[list[str]]) -> list[dict]:
    """Os quadros da página: {"nomes": [...], "celulas": [[placares]...]} (a diagonal vazia)."""
    saida, i = [], 0
    while i < len(ls):
        n = 0
        while i + n < len(ls) and len(ls[i + n]) > n + 1 and ls[i + n][n + 1].strip() in DIAGONAL:
            n += 1
        if n >= 3 and all(len(ls[i + k]) > n for k in range(n)):
            nomes = [re.sub(r"\s+", "", ls[i + k][0]) for k in range(n)]
            cel = [[_placares(ls[i + k][c + 1]) if c != k else [] for c in range(n)] for k in range(n)]
            saida.append({"nomes": nomes, "celulas": cel, "linha": i})
            i += n
        else:
            i += 1
    return saida


def _soma(cel: list[list[list[tuple[int, int]]]], k: int) -> tuple[int, int, int, int, int, int]:
    j = v = e = d = gp = gc = 0
    for c, ps in enumerate(cel[k]):
        for a, b in ps:
            j += 1
            v, e, d = v + (a > b), e + (a == b), d + (a < b)
            gp, gc = gp + a, gc + b
    return j, v, e, d, gp, gc


def quadros(ano: int, tabelas: list[dict]) -> dict:
    """Os jogos dos quadros que fecham com uma tabela da RSSSF (tabelas: as linhas de ler_hist.secao, com o "titulo")."""
    por_titulo: dict[str, list[dict]] = {}
    for x in tabelas:
        if x.get("jogos") is not None and x.get("v") is not None and x.get("gp") is not None:
            por_titulo.setdefault((x.get("etapa") or "", x["titulo"]), []).append(x)   # o mesmo título em duas etapas
    jogos, relato, usadas = [], [], set()
    vistos: dict[tuple, bool] = {}   # (time, time, placar) dos quadros anteriores -> o quadro entrou no pacote
    for b in blocos(linhas(ano)):
        nomes, cel = b["nomes"], b["celulas"]
        n = len(nomes)
        antes = dict(vistos)
        for k in range(n):
            for c in range(k + 1, n):
                if len(cel[k][c]) == 1:
                    (x, y), = cel[k][c]
                    vistos.setdefault((nomes[k], nomes[c], x, y), False)
                    vistos.setdefault((nomes[c], nomes[k], y, x), False)
        so_um = all(len(cel[k][c]) == 1 for k in range(n) for c in range(n) if c != k)
        espelho = all(cel[k][c] == [(y, x) for x, y in cel[c][k]] for k in range(n) for c in range(n) if c != k)
        somas = [_soma(cel, k) for k in range(n)]
        achou = None
        for titulo, t in por_titulo.items():
            if titulo in usadas or len(t) != n:
                continue
            linhas_t = Counter((x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]) for x in t)
            if Counter(somas) == linhas_t:
                achou = titulo
                break
        if not achou:
            relato.append(f"{ano}: quadro de {n} ({', '.join(nomes[:3])}...) sem tabela da RSSSF que feche")
            continue
        if not so_um or not espelho:
            relato.append(f"{ano}: quadro de {n} fecha com \"{achou[1]}\", mas " +
                          ("tem mais de um jogo por célula (sem o mando)" if not so_um else "uma célula não é o espelho da outra"))
            continue
        t = por_titulo[achou]
        # o nome da RSSSF de cada linha: pela linha da tabela; duas linhas iguais (mesmos números) não se separam
        dono = {}
        for k in range(n):
            iguais = [x for x in t if (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]) == somas[k]]
            if len(iguais) != 1:
                dono = None
                break
            dono[k] = iguais[0]["nome"]
        if dono is None:
            relato.append(f"{ano}: quadro de {n} fecha com \"{achou[1]}\", mas dois times têm os mesmos números")
            continue
        usadas.add(achou)
        levados = 0
        for k in range(n):
            for c in range(k + 1, n):
                (a, bb), = cel[k][c]
                # o mesmo par com o mesmo placar num quadro anterior: o resultado levado da fase anterior (1961: "在第一
                # 阶段已相遇的队不再比赛"); se aquele quadro entrou, o jogo já está lá
                levado = antes.get((nomes[k], nomes[c], a, bb))
                if levado:
                    levados += 1
                    continue
                vistos[(nomes[k], nomes[c], a, bb)] = vistos[(nomes[c], nomes[k], bb, a)] = True
                jogos.append({"titulo": achou[1], "mandante": dono[k], "visitante": dono[c], "gm": a, "gv": bb,
                              "zq": (nomes[k], nomes[c]), "levado": levado is False})
        relato.append(f"{ano}: quadro de {n} fecha com \"{achou[1]}\": {n * (n - 1) // 2 - levados} jogos"
                      + (f" ({levados} levados de um quadro anterior)" if levados else ""))
    return {"jogos": jogos, "intervalo": intervalo(ano), "relato": relato}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(AQUI))
    import ler_hist  # noqa: E402
    for a in sys.argv[1:]:
        q = quadros(int(a), ler_hist.secao(a)["tabelas"])
        print(a, q["intervalo"], len(q["jogos"]), "jogos")
        for r in q["relato"]:
            print("  ", r)
