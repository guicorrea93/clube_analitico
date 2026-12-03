"""Futebol Nacional: 'Resumo de Competições' do Carioca, Mineiro, Gaúcho e Paranaense (todas as edições, com o código,
campeão, vice e artilheiro). Grava revisao/BRA/fn_resumo.json. Uso: python -I revisao/BRA/fn_resumo.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar  # noqa: E402

BASE = "https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name={n}&state={uf}&country=BR"
NOMES = {"bra-rj-1": ("CAF3DECC099DB1D10A15062E5DA29A786A90237F8126E74F62C2B9ACAE780838", "RJ"),
         "bra-mg-1": ("F816564FADE709942CB9F163E512A0CF95EC6C45C2C376D7E8C4D326DCBC1E6E", "MG"),
         "bra-rs-1": ("9E5624EA1B14399FB52320324E3882C9202A667AD0ACEFB8B962B5632FD2B97C", "RS"),
         "bra-pr-1": ("1CA7BEEFD6958E5E9B52EC5435200C74725430B74E60DA227DDFCC7AFB8F35AF", "PR")}


def conserta(s):
    try:
        return s.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip())


def main():
    saida = {}
    for slug, (n, uf) in NOMES.items():
        url = BASE.format(n=n, uf=uf)
        a, s = baixar(url)
        t = a.read_bytes().decode("latin-1")
        lin = []
        for bl in re.split(r"<h5>", t)[1:]:
            comp = limpo(bl.split("</h5>")[0])
            for linha in re.split(r"<tr>", bl)[1:]:
                tds = re.split(r"<td[^>]*>", linha)[1:]
                if len(tds) < 6:
                    continue
                m = re.search(r"module=championship&code=([0-9A-F]+)", tds[1])
                lin.append({"competicao": comp, "temporada": limpo(tds[1]), "code": m[1] if m else None,
                            "campeao": limpo(tds[2]), "vice": limpo(tds[3]), "inicio": limpo(tds[4]),
                            "artilheiro": limpo(tds[5])})
        saida[slug] = {"url": url, "edicoes": lin}
        print(slug, s, len(lin), sorted({x["competicao"] for x in lin}))
    Path(__file__).with_name("fn_resumo.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
