"""Futebol Nacional: resumo de cada estadual do grupo BRB (CE, GO, SC, BA, PE): edições, código, campeão, vice,
artilheiro. Acha o link do resumo a partir da página de uma edição recente. Grava revisao/BRB/fn_resumo.json.
Uso (raiz): python -I revisao/BRB/fn_resumo.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar  # noqa: E402

AQUI = Path(__file__).resolve().parent
B = "https://futebolnacional.com.br/siteapp/controller.jsp?"
UFS = {"CE": "Campeonato Cearense", "GO": "Campeonato Goiano", "SC": "Campeonato Catarinense",
       "BA": "Campeonato Baiano", "PE": "Campeonato Pernambucano"}


def conserta(s):
    try:
        return s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip())


def main():
    saida = {}
    for uf, nome in UFS.items():
        a, s = baixar(B + "module=championshipfederationyearitems&state=%s&country=BR&year=2015&lang=pt-br" % uf)
        t = a.read_bytes().decode("latin-1")
        code = None
        for linha in t.split("<tr"):
            m = re.search(r"module=championship&code=([0-9A-F]+)", linha)
            if m and re.search(nome + r" 2015\b", limpo(linha)):
                code = m[1]
                break
        print(uf, "edição 2015:", code)
        a, s = baixar(B + "module=championship&code=%s&lang=pt-br" % code)
        t = a.read_bytes().decode("latin-1")
        m = re.search(r"module=summary&lang=pt-br&name=([0-9A-F]+)&state=%s&country=BR" % uf, t)
        url = B + "module=summary&lang=pt-br&name=%s&state=%s&country=BR" % (m[1], uf)
        a, s = baixar(url)
        t = a.read_bytes().decode("latin-1")
        linhas = []
        blocos = re.split(r"<h5>", t)
        for bl in blocos[1:]:
            comp = limpo(bl.split("</h5>")[0])
            for linha in re.split(r"<tr>", bl)[1:]:
                tds = re.split(r"<td[^>]*>", linha)[1:]
                if len(tds) < 6:
                    continue
                mc = re.search(r"module=championship&code=([0-9A-F]+)", tds[1])
                st = re.search(r'title="([^"]*)"', tds[0])
                linhas.append({"competicao": comp, "temporada": limpo(tds[1]), "code": mc[1] if mc else None,
                               "campeao": limpo(tds[2]), "vice": limpo(tds[3]), "inicio": limpo(tds[4]),
                               "artilheiro": limpo(tds[5]), "status": conserta(st[1]) if st else ""})
        saida[uf] = {"url": url, "linhas": linhas}
        comps = {}
        for r in linhas:
            comps[r["competicao"]] = comps.get(r["competicao"], 0) + 1
        print(uf, comps)
    (AQUI / "fn_resumo.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
