"""Futebol Nacional: baixa a página de cada edição (códigos em fn_resumo.json) do Carioca, Mineiro, Gaúcho e Paranaense
e lê os jogos (fase, data, mandante, placar, visitante, nota) e o cabeçalho (total de jogos, artilheiro, observações).
Grava revisao/BRA/fn_jogos_<slug>.json, com a temporada já no formato do pacote.
Uso: python -I revisao/BRA/fn_jogos.py [slug ...]"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "QS"))
from baixar import baixar  # noqa: E402
from fn_jogos import ler  # noqa: E402  (leitor da revisão QS, só leitura)
from fn_temporada import temporada  # noqa: E402

AQUI = Path(__file__).resolve().parent
URL = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"


def main():
    res = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))
    for slug in sys.argv[1:] or list(res):
        saida = {}
        for r in res[slug]["edicoes"]:
            t = temporada(slug, r["temporada"])
            if not t or not r["code"]:
                print(slug, r["temporada"], "fora", flush=True)
                continue
            url = URL.format(code=r["code"])
            a, s = baixar(url)
            if not a:
                print(slug, r["temporada"], "falhou", s, flush=True)
                continue
            info = ler(a.read_bytes().decode("latin-1"))
            info.update(url=url, temporada_fn=r["temporada"], campeao_fn=r["campeao"], vice_fn=r["vice"])
            saida[t] = info
            print(slug, t, s, len(info["jogos"]), info["jogos_registrados"], flush=True)
        (AQUI / f"fn_jogos_{slug}.json").write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    main()
