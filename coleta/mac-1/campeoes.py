"""Campeão de cada edição da liga de Macau pela lista da RSSSF (data/coleta/mac-1/rsssf/macaochamp.html, de Hans
Schöggl, atualizada em 16/08/2026), de 1984/85 a 2026: os 41 títulos que a lista conta ("Number of Titles (41; since
1984/85)"), mais 2020 (a "Macau Cup - 1a Divisão", não oficial). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A):
- os 9 campeões soltos de antes de 1984 (1948/49 a 1972/73, que a lista não conta) ficam fora;
- 2020 entra como edição não oficial (oficial = "não", como o TSC 2016 da Indonésia): a lista dá "2019/20 not held",
  mas houve a "Macau Cup - 1a Divisão" de setembro a novembro de 2020, em turno único, sem acesso nem queda; a página da
  RSSSF de 2020 diz que ela "apparently does not count as an official league championship". O Benfica de Macau ficou
  em 1º (EXTRA), sem contar como título;
- rótulo: as temporadas de um ano só (de janeiro a julho) levam esse ano, como as páginas da RSSSF, a Wikipédia e o
  ogol: a lista escreve "2004/05" a "2006/07" e "2008/09" a "2018/19", que viram 2005, 2006, 2007, 2009 ... 2019
  (RENOMEIA; a troca é de um para um). Ficam com dois anos só 1984/85 a 2003/04 e 2007/08 (de dezembro de 2007 a maio
  de 2008);
- 1993/94: Negro Rubro (a RSSSF e a Wikipédia em inglês); a Wikipédia em português dá o Lam Pak (DIVERGENCIA).

A Wikipédia em inglês (artigo "Liga de Elite") copia a lista da RSSSF e a cita como fonte; a em português dá o vice de
2000 em diante (wiki_pt()).

Uso como biblioteca: lista() -> [{"temporada", "campeao", "nome_lista", "oficial", "obs"}]; wiki_en() e wiki_pt() ->
{temporada: (campeão, vice)}; para conferir: python coleta/mac-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mac import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

WIKI = AQUI.parent.parent / "data" / "coleta" / "mac-1" / "wikipedia"
# rótulo da lista -> rótulo da edição (as temporadas de um ano só)
RENOMEIA = {f"{a - 1}/{a % 100:02d}": str(a) for a in (2005, 2006, 2007, *range(2009, 2020))}
# a edição que a lista não tem: 2020, não oficial
EXTRA = [{"temporada": "2020", "campeao": "Benfica de Macau", "nome_lista": "", "oficial": "não",
          "obs": "edição não oficial: a \"Macau Cup - 1a Divisão\" (de 18/09 a 11/12/2020), em turno único, sem acesso nem "
                 "queda, por causa da covid-19; a RSSSF diz que ela \"apparently does not count as an official league "
                 "championship and entry was not obligatory\" e a lista de campeões dá \"2019/20 not held\"; a Wikipédia "
                 "em inglês dá o Benfica de Macau como \"(Unofficial)\"; o Benfica ficou em 1º, empatado em pontos com o "
                 "Chao Pak Kei (Must IPO) e à frente no saldo de gols; não conta como título (decisão do Guilherme de "
                 "23/12/2026)"}]
DIVERGENCIA = {
    "1993/94": "a Wikipédia em português dá o Lam Pak como campeão de 1993/94 (\"1994 Lam Pak\"); a RSSSF e a Wikipédia "
               "em inglês dão o Negro Rubro, e o Lam Pak fica com 8 títulos na contagem da RSSSF (a do artigo do clube, 9, "
               "conta o de 1994): fica o Negro Rubro (decisão do Guilherme de 23/12/2026)",
}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_mac.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "macaochamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    t = t[:t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})(?:/(\d{2}))?\s+(\S.*?)\s*$", linha)
        if not m or int(m.group(1)) < 1984 or re.search(r"(?i)not (held|known)", m.group(3)):
            continue
        tp = m.group(1) + (f"/{m.group(2)}" if m.group(2) else "")
        tp = RENOMEIA.get(tp, tp)
        saida.append({"temporada": tp, "campeao": _c(m.group(3), tp), "nome_lista": m.group(3), "oficial": "",
                      "obs": ""})
    saida += [dict(e) for e in EXTRA]
    return sorted(saida, key=lambda x: x["temporada"])


def _limpo(v: str) -> str:
    v = re.sub(r"\{\{ill\|([^|}]*)[^}]*\}\}", r"\1", v)
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?|style=\"[^\"]*\"\s*\|", "", v)
    return v.strip(" |")


def wiki_en() -> dict[str, tuple[str, str]]:
    """{temporada: (campeão, "")} da lista "Champions" do artigo "Liga de Elite" (Wikipédia em inglês); "2020" vem com
    "(Unofficial)"."""
    t = (WIKI / "en_liga_de_elite.txt").read_text(encoding="utf-8")
    t = t[t.find("==Champions=="):]
    saida = {}
    for bloco in t.split("|-")[1:]:
        celulas = [c for c in (x.strip() for x in bloco.split("\n")) if c.startswith("|")]
        if len(celulas) < 2:
            continue
        ano = _limpo(celulas[0])
        m = re.fullmatch(r"(\d{4})(?:/(\d{2}|\d{4}))?", ano)
        if not m or int(m.group(1)) < 1984:
            continue
        tp = m.group(1) + (f"/{m.group(2)[-2:]}" if m.group(2) else "")
        nome = _limpo(celulas[1])
        c = clube(nome, tp)
        if c:
            saida[tp] = (c, "")
    return saida


def wiki_pt() -> dict[str, tuple[str, str]]:
    """{temporada: (campeão, vice)} da lista da Wikipédia em português ("| 1985 || Wa Seng || —"): o ano é o do fim da
    temporada até 2004 ("1985" é a 1984/85) e o da temporada depois."""
    t = (WIKI / "pt_liga_de_elite.txt").read_text(encoding="utf-8")
    saida = {}
    linhas = t.split("\n")
    for k, l in enumerate(linhas):
        m = re.match(r"^\|\s*(?:\[\[[^|\]]*\|)?(\d{4})(?:[–-](\d{2}))?\]?\]?\s*(?:\|\|(.*))?$", l.strip())
        if not m:
            continue
        ano = int(m.group(1))
        if m.group(3) is None:   # a linha só com o ano: o campeão e o vice nas duas de baixo
            resto = [x.strip() for x in linhas[k + 1:k + 3]]
            partes = [_limpo(x) for x in resto]
        else:
            partes = [_limpo(x) for x in m.group(3).split("||")]
        if ano < 1985 or not partes or not partes[0]:
            continue
        tp = f"{ano - 1}/{ano % 100:02d}" if ano <= 2004 else ("2007/08" if m.group(2) else str(ano))
        camp = clube(partes[0], tp)
        vice = clube(partes[1], tp) if len(partes) > 1 and partes[1] and partes[1] != "—" else None
        if camp:
            saida[tp] = (camp, vice or "")
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    en, pt = wiki_en(), wiki_pt()
    for x in xs:
        tp = x["temporada"]
        print(tp, "|", x["campeao"], "|", x["nome_lista"], "| en:", en.get(tp, ("?",))[0], "| pt:", pt.get(tp, ("?", ""))
              , "" if en.get(tp, ("",))[0] == x["campeao"] == pt.get(tp, ("",))[0] else "<<")
    print(len(xs), Counter(x["campeao"] for x in xs if x["oficial"] != "não").most_common())
