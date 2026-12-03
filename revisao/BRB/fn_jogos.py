"""Futebol Nacional: baixa a página de cada edição dos 5 estaduais (códigos em fn_resumo.json) e lê os jogos
(fase, data, mandante, placar, visitante, nota) e o cabeçalho. Grava revisao/BRB/fn_jogos.json.
Uso (raiz): python -I revisao/BRB/fn_jogos.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar  # noqa: E402

AQUI = Path(__file__).resolve().parent
URL = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"


def conserta(s):
    try:
        return s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip())


def ler(t):
    cab = limpo(t.split('<table class="table table-striped break">')[0])
    info = {}
    for chave, rx in [("jogos_registrados", r"Total de Jogos Registrados: (\d+)"),
                      ("jogos_com_resultado", r"Total de Jogos com Resultados: (\d+)"),
                      ("gols", r"Núm\. de Gols: (\d+)"), ("completude", r"Completude: ([\d.]+)%"),
                      ("campeao", r"Campeão (.*?) Artilheiro"),
                      ("artilheiro", r"Artilheiro\(s\) (.*?) (?:Observações|1º Turno|Primeira|Fase|Turno|Grupo|$)"),
                      ("observacoes", r"Observações (.*?)$")]:
        m = re.search(rx, cab)
        info[chave] = m[1] if m else None
    jogos = []
    fase = data = None
    for pedaco in re.split(r"(?=<thead>|<tr>)", t):
        if pedaco.startswith("<thead>"):
            x = limpo(pedaco)
            if re.match(r"\d\d/\d\d/\d{4}", x):
                data = x[6:10] + "-" + x[3:5] + "-" + x[0:2]
            elif x and "Col." not in x and "Equipe" not in x:
                fase, data = x, None
            continue
        if 'class="td-item"><b>' in pedaco and "matchdetails" in pedaco:
            tds = re.split(r"<td[^>]*>", pedaco)
            cel = [limpo(c) for c in tds]
            try:
                i = next(k for k, c in enumerate(tds) if c.startswith("<b>"))
            except StopIteration:
                continue
            jogos.append({"fase": fase, "data": data, "mandante": cel[i - 2], "placar": cel[i],
                          "visitante": cel[i + 2], "nota": ""})
        elif pedaco.startswith("<tr><td><td colspan=\"7\">") and jogos:
            jogos[-1]["nota"] = limpo(pedaco)
    info["jogos"] = jogos
    return info


def main():
    res = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))
    saida = {}
    for uf, d in res.items():
        for r in d["linhas"]:
            if not r["code"]:
                continue
            a, s = baixar(URL.format(code=r["code"]))
            if not a:
                print("falhou", uf, r["temporada"], s, flush=True)
                continue
            info = ler(a.read_bytes().decode("latin-1"))
            info["url"] = URL.format(code=r["code"])
            saida.setdefault(uf, {})[r["temporada"]] = info
            print(uf, r["temporada"], s, len(info["jogos"]), info["jogos_registrados"], flush=True)
    (AQUI / "fn_jogos.json").write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    main()
