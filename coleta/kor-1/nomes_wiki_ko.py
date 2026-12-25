"""Nome dos estrangeiros de antes de 2013 pela Wikipédia em coreano (pendência de fonte de 24/12/2026).

O portal dá os estrangeiros só em hangul, e de antes de 2013 o site oficial não tem o nome em inglês. As páginas
"NNNN년 K리그의 경기 결과" da Wikipédia em coreano (baixar_wikipedia.py --ko, cache em data/cache/wikipedia-ko-kor-1/)
ligam cada autor de gol ao artigo dele ("[[사샤 드라쿨리치|샤샤]]"), e o artigo coreano liga ao inglês (langlinks da API,
mesmo cache). O jogador da Wikipédia só vale quando o jogo é o mesmo do portal (mesmo dia, mesmo placar) e o portal tem
o mesmo hangul marcando pelo mesmo lado: aí o (hangul, clube, ano) do portal fica com o título do artigo inglês, sem o
parêntese de desambiguação ("Ricardo (footballer, born 1971)" -> "Ricardo"). Quem não tem artigo em inglês, ou só tem
cartões, fica com o hangul romanizado (aproximação, como antes).

Saída: data/coleta/kor-1/wikipedia/estrangeiros_ko.json, lido pelo importar.py (nome_wiki_ko).

Uso: python coleta/kor-1/nomes_wiki_ko.py   (depois de python coleta/kor-1/baixar_wikipedia.py --ko)
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import urllib.parse
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "wikipedia-ko-kor-1"
SAIDA = RAIZ / "data" / "coleta" / "kor-1" / "wikipedia" / "estrangeiros_ko.json"
ANOS = range(1983, 2013)

# o artigo inglês tem outro apelido, que não é o nome de jogo do hangul ("따바레즈" Tavares é o artigo "Andrezinho"): o
# nome de jogo não sai do título, e o jogador fica com a aproximação
NAO_USAR = {("따바레즈", "Andrezinho"), ("산타나", "Rinaldo"), ("세자르", "Cezinha"), ("카를로스", "Cadu"),
            ("에벨찡요", "Héverton"), ("산토스", "Rogério Pinheiro"), ("토니", "Antonio Franja")}


def jogos_wiki(ano: int) -> list[dict]:
    arq = CACHE / (urllib.parse.quote(f"{ano}년_K리그의_경기_결과", safe="") + ".txt")
    if not arq.exists():
        return []
    saida = []
    # dois modelos: "축구 경기 정보2" com "1984년 3월 31일" e "축구 경기 정보" (1983, 2007) com "[[5월 8일]]", sem o ano
    for bl in re.findall(r"\{\{축구 경기 정보2?\s*\n(.*?)\n\}\}", arq.read_text(encoding="utf-8"), re.S):
        campos = {}
        for linha in ("\n" + bl).split("\n|"):
            if "=" in linha:
                k, v = linha.split("=", 1)
                campos[k.strip()] = v.strip()
        m = re.search(r"(?:(\d{4})년\s*)?(\d+)월\s*(\d+)일", campos.get("날짜", ""))
        sc = re.match(r"\s*(\d+)\s*[-–:]\s*(\d+)", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", campos.get("득점", "")))
        if not m or not sc:
            continue
        saida.append({"data": f"{m.group(1) or ano}-{int(m.group(2)):02d}-{int(m.group(3)):02d}",
                      "placar": (int(sc.group(1)), int(sc.group(2))),
                      "g": {"m": _gols(campos.get("골1", "")), "v": _gols(campos.get("골2", ""))}})
    return saida


def _gols(s: str) -> list[tuple[str, str]]:
    """[(hangul exibido, título do artigo)] dos gols (sem os gols contra)."""
    out = []
    for alvo, disp, mins in re.findall(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]\s*\{\{(?:득점|골)\|?([^}]*)\}\}", s):
        if "자책골" not in mins:
            out.append(((disp or alvo).strip(), alvo.strip()))
    return out


def langlinks(titulos: list[str]) -> dict[str, str]:
    """{título coreano: título inglês} pela API (50 por pedido; cache em CACHE/langlinks_<n>.json)."""
    sys.path.insert(0, str(AQUI.parent / "comum-asia"))
    from baixar import pegar
    saida = {}
    for i in range(0, len(titulos), 50):
        lote = titulos[i:i + 50]
        url = ("https://ko.wikipedia.org/w/api.php?action=query&format=json&prop=langlinks&lllang=en&lllimit=max"
               "&redirects=1&titles=" + urllib.parse.quote("|".join(lote)))
        chave = hashlib.md5("|".join(lote).encode("utf-8")).hexdigest()[:10]
        d = json.loads(pegar(url, CACHE / f"langlinks_{i // 50:03d}_{chave}.json", espera=1.5))
        destino = {t: t for t in lote}
        for r in d.get("query", {}).get("normalized", []) + d.get("query", {}).get("redirects", []):
            for t, v in list(destino.items()):
                if v == r["from"]:
                    destino[t] = r["to"]
        en = {p["title"]: p["langlinks"][0]["*"] for p in d.get("query", {}).get("pages", {}).values() if p.get("langlinks")}
        for t, v in destino.items():
            if v in en:
                saida[t] = en[v]
    return saida


def montar() -> None:
    sys.path.insert(0, str(AQUI))
    import ler_portal
    from importar import lista
    from nomes_kor import eh_coreano
    ligados = defaultdict(lambda: defaultdict(set))   # (hangul, clube) -> título coreano -> anos
    for ano in ANOS:
        wiki = defaultdict(list)
        for w in jogos_wiki(ano):
            wiki[w["data"]].append(w)
        for j in lista(ano):
            b = ler_portal.boletim(j["ano"], j["meet_seq"], j["game_id"])
            ev = (sum(g["lado"] == "m" for g in b["gols"]), sum(g["lado"] == "v" for g in b["gols"]))
            cands = [w for w in wiki.get(b["data"], []) if w["placar"] == ev]
            if len(cands) != 1:
                continue
            w = cands[0]
            for lado in ("m", "v"):
                portal = {re.sub(r"\d+$", "", g["jogador"]) for g in b["gols"] if g["lado"] == lado and g["tipo"] != "contra"}
                cod = b["mandante_id"] if lado == "m" else b["visitante_id"]
                for h, titulo in w["g"][lado]:
                    # hangul com letra no fim ("산드로C"): o portal separa dois jogadores de mesmo nome, e o artigo
                    # daria o mesmo nome aos dois ("Sandro"): fica a aproximação
                    if h in portal and not eh_coreano(h) and not re.search(r"[A-Za-z]$", h):
                        ligados[(h, cod)][titulo].add(ano)
    titulos = sorted({t for d in ligados.values() for t in d})
    en = langlinks(titulos)
    saida = []
    for (h, cod), d in sorted(ligados.items()):
        for titulo, anos in sorted(d.items()):
            if titulo in en:
                saida.append({"hangul": h, "clube": cod, "anos": sorted(anos), "titulo_ko": titulo, "titulo_en": en[titulo],
                              "nome": re.sub(r"\s*\([^)]*\)\s*$", "", en[titulo]).strip()})
    SAIDA.write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(ligados)} (hangul, clube) ligados a artigo; {len(titulos)} artigos; {len(en)} com artigo em inglês; "
          f"{len(saida)} linhas em {SAIDA.name}")


@lru_cache(maxsize=1)
def _tabela() -> dict[tuple, str]:
    """{(hangul, clube, ano): nome de exibição}: cada ano entre o primeiro e o último gol ligado do jogador naquele clube
    (os anos só com cartões no meio também); dois artigos para o mesmo (hangul, clube, ano): nenhum. O nome de exibição é
    a parte do título que mais se parece com o hangul (nomes_kor.estrangeiro, como no nome do site oficial); se dois
    hangul diferentes dariam o mesmo nome ("에두" e "에듀": Edu), quem tem nome e sobrenome no título fica com ele ("Edu
    Sales"), para não juntar dois jogadores."""
    if not SAIDA.exists():
        return {}
    sys.path.insert(0, str(AQUI))
    from nomes_kor import estrangeiro
    linhas = [x for x in json.loads(SAIDA.read_text(encoding="utf-8")) if (x["hangul"], x["nome"]) not in NAO_USAR]
    hangul_por_nome = defaultdict(set)
    for x in linhas:
        x["exibir"] = estrangeiro(x["hangul"], x["nome"])
        hangul_por_nome[x["exibir"]].add(x["hangul"])
    for x in linhas:
        if len(hangul_por_nome[x["exibir"]]) > 1 and " " in x["nome"]:
            x["exibir"] = x["nome"]
    t, conflito = {}, set()
    for x in linhas:
        for ano in range(min(x["anos"]), max(x["anos"]) + 1):
            k = (x["hangul"], x["clube"], ano)
            if k in t and t[k] != x["exibir"]:
                conflito.add(k)
            t[k] = x["exibir"]
    return {k: v for k, v in t.items() if k not in conflito}


def nome_wiki_ko(h: str, clube: str, ano: int) -> str | None:
    return _tabela().get((re.sub(r"\d+$", "", h), clube, ano))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    montar()
