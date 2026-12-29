"""Jogos da Chatham Cup de 1965 em diante (partes 2 e 3): as três fontes juntas.

- Ultimate NZ Soccer (unzs.ano): a base, com todas as fases (só times, placar e as notas de pênaltis, escanteios e jogo
  repetido); a fase vem do rótulo dele ("Rd 1" -> 1ª fase, "Qtrs" -> quartas de final);
- RSSSF (página da temporada, seção da copa): o mesmo jogo, com a região da eliminatória (o grupo), a prorrogação e os
  pênaltis; em boa parte dos anos tem todas as fases;
- Wikipédia (wikipedia_cc.jogos): data, estádio, cidade, público, árbitro e autores (em geral da 3ª fase em diante).

Cada jogo das outras fontes é casado com o da base pelo par de clubes (e pelo placar, quando o par se repete: jogo
repetido). Placar diferente: vale o que duas fontes dão; sem isso, a RSSSF; sem a RSSSF, a Wikipédia (como na parte 1).
O jogo que só a RSSSF ou a Wikipédia tem (em geral o empate antes do jogo repetido) entra, com a fonte.

Os nomes da RSSSF e da Wikipédia que as regras de clubes_copa não resolvem são procurados entre os clubes do mesmo ano
no Ultimate NZ Soccer (mesmo começo do nome: "Onehunga-Mangere" -> Onehunga-Mangere United).

Uso: juntar(ano) -> (jogos, nomes sem clube); uso direto: python coleta/nzl-copa/ler_moderno.py ano
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402
import unzs  # noqa: E402
import wikipedia_cc  # noqa: E402
from clubes_copa import clube  # noqa: E402
from rsssf_oce import chave  # noqa: E402

RSSSF = AQUI.parent.parent / "data" / "coleta" / "nzl-copa" / "rsssf"


def fase_unzs(rot: str) -> str:
    r = rot.strip().rstrip(".").lower()
    if r.startswith("prelim"):
        return "Fase preliminar"
    if (m := re.match(r"rd (\d)", r)):
        return f"{m.group(1)}ª fase"
    return {"last 16": "Oitavas de final", "last 32": "Fase de 32", "qtrs": "Quartas de final", "semis": "Semifinal",
            "final": "Final"}.get(r, rot)


def _notas_unzs(j, notas: list[tuple[str, str]]) -> list:
    """Interpreta as notas do Ultimate NZ Soccer; devolve os jogos a mais (o empate antes do jogo repetido)."""
    extras, sobra = [], []
    if (bf := next(((l, m) for l, t in notas if (m := re.search(r"won (\d+)-(\d+) but fielded (?:an )?ineligible", t, re.I))),
                   None)):
        # "won 4-0 but fielded an ineligible player": o placar da página é o oficial (dado pela federação); o vencedor em
        # campo foi desclassificado (2005, 2008, 2021; quem joga a fase seguinte é o vencedor pelo placar oficial)
        _, m = bf
        j.especial = "awd"   # o placar da página é o dado pela federação (revisão de 23/12, NZLC-016)
        if j.gm is not None and j.gm != j.gv:
            perdeu = j.visitante if j.gm > j.gv else j.mandante
            j.nota = "; ".join(x for x in (j.nota, f"placar dado pela federação; em campo, o {perdeu} venceu por "
                                                    f"{m.group(1)}-{m.group(2)}, mas usou jogador irregular") if x)
        return extras
    if (wd := next((l for l, t in notas if re.search(r"withdrew", t, re.I)), None)):   # "withdrew due to Covid 19 issues"
        j.especial = "wo_m" if wd == "v" else "wo_v"
        saiu = j.visitante if wd == "v" else j.mandante
        j.nota = "; ".join(x for x in (j.nota, f"o {saiu} desistiu (covid-19)") if x)
        return extras
    if (df := next((l for l, t in notas if re.search(r"won by default", t, re.I)), None)):   # "* won by default"
        j.especial = "wo_m" if df == "m" else "wo_v"
        return extras
    if any(re.search(r"fielded (?:an )?ineligible|disqualif", t, re.I) and not re.search(r"replay after", t, re.I)
           for _, t in notas):
        # "Caversham * fielded ineligible player -" + "disqualified": o time da nota foi desclassificado, o outro passou
        lado = next(l for l, t in notas if re.search(r"fielded (?:an )?ineligible|disqualif", t, re.I)
                    and not re.search(r"replay after", t, re.I))
        fora = j.mandante if lado == "m" else j.visitante
        j.especial = "wo_v" if lado == "m" else "wo_m"
        campo = f"placar em campo {j.gm}-{j.gv}; " if j.gm is not None else ""
        j.nota = "; ".join(x for x in (j.nota, f"{campo}o {fora} usou jogador irregular e foi "
                                                f"desclassificado") if x)
        return extras
    for lado, t in notas:
        dono = j.mandante if lado == "m" else j.visitante
        if (m := re.search(r"(\d+)-(\d+) on pens", t, re.I)):
            a, b = int(m.group(1)), int(m.group(2))
            j.pen_m, j.pen_v = (a, b) if lado == "m" else (b, a)
        elif re.search(r"won on pens", t, re.I):
            sobra.append(f"o {dono} passou nos pênaltis")
        elif (m := re.search(r"won (?:(\d+)-(\d+) )?on corners", t, re.I)):
            sobra.append(f"o {dono} passou nos escanteios" + (f" ({m.group(1)}-{m.group(2)})" if m.group(1) else ""))
        elif re.search(r"toss of (a )?coin", t, re.I):
            sobra.append(f"o {dono} passou no cara ou coroa")
        elif re.search(r"second replay following (\d+)-(\d+) and (\d+)-(\d+) draws", t, re.I):
            m = re.search(r"(\d+)-(\d+) and (\d+)-(\d+)", t)
            sobra.append(f"segundo jogo repetido (depois de {m.group(1)}-{m.group(2)} e {m.group(3)}-{m.group(4)})")
        elif (m := re.search(r"(?:re)?play(?:ed)? (?:following|after) (?:a )?(\d+)-(\d+) draw", t, re.I)):
            extras.append((int(m.group(1)), int(m.group(2))))   # "Result of play following 1-1 draw" (sic): o mesmo
            sobra.append("jogo repetido")
        elif (m := re.search(r"replayed after (\w+) won first game (\d+-\d+)", t, re.I)):
            sobra.append(f"jogo repetido (o primeiro, {m.group(2)} para o {m.group(1)}, foi anulado)")
        elif (m := re.search(r"replay after (\w+) fielded ineligible player", t, re.I)):
            sobra.append(f"jogo repetido (o {m.group(1)} usou jogador irregular no primeiro)")
        else:
            sobra.append(t)
    j.nota = "; ".join(x for x in [j.nota] + sobra if x)
    return extras


def ler_unzs(ano: int):
    from ler import J
    out = []
    for g in unzs.ano(ano):
        f = fase_unzs(g["fase"])
        m, v = clube(g["mandante"], ano, auto=True), clube(g["visitante"], ano, auto=True)
        j = J(ano, "unzs", f"unzs:{ano}:{g['linha']}:{g['col']}", f, "", m, v, g["gm"], g["gv"], nome_m=g["mandante"],
              nome_v=g["visitante"])
        for a, b in _notas_unzs(j, g["notas"]):   # o empate antes do jogo repetido, que a página não lista à parte
            out.append(J(ano, "unzs", j.ref + ":empate", f, "", m, v, a, b, nota="empate; houve jogo repetido",
                         nome_m=g["mandante"], nome_v=g["visitante"]))
        out.append(j)
    return out


def _pagina_rsssf(ano: int) -> Path:
    if ano == 2021:
        return RSSSF / "nz2021a.html"   # a copa de 2021 (final em março de 2022) tem página própria
    return RSSSF / (f"nz{ano}.html" if ano < 1950 or ano >= 2010 else f"nz{ano % 100:02d}.html")


def ler_rsssf(ano: int, pagina: Path | None = None):
    """Jogos da seção da copa na página da temporada, com a região (o grupo) e a rodada da página."""
    from ler import J
    p = pagina or _pagina_rsssf(ano)
    if not p.exists():
        return []
    ls = rsssf_oce.texto(p)
    ini = [k for k, l in enumerate(ls) if re.match(r"^\s*(New Zealand\s+)?Chatham Cup", l)]   # 2000, 2004: "New Zealand Chatham Cup"
    if not ini:
        return []
    trecho = list(ls[ini[-1]:])
    # a seção acaba no título da próxima competição ("Air New Zealand Tournament", "Northern League") ou no rodapé
    fim = next((k for k, l in enumerate(trecho) if k and (re.search(r"About this document|^\s*\d{4}\.\s*$|list of champions", l)
                or re.match(r"^(?!Chatham)[A-Z][\w' &/().-]*(Tournament|League|Trophy|Shield|Cup|Championship|Trophies|LEAGUES|"
                            r"Level|Division|Zone|Leagues)(\s+\d{4})?\s*$", l)
                or re.match(r"^New Zealand\s", l)
                or re.match(r"^(Final Tables?:|(Division|Premier Division|Premier League) (One|Two|Three|\d)\b)", l)
                or re.match(r"^\d{4}\s+(?!Chatham)[A-Z].*(Championship|Trophy|League|Tournament)", l))),
               len(trecho))
    trecho = trecho[:fim]
    regiao, rodada, ctx = "", "", {}
    # Dois formatos de página (revisão de 24/12/2026, RC5-166 e NZLC-017):
    # - a região dentro da rodada ("Round 5" e logo "Northern:", "Central:", "Southern:"; 1979, 1986, 1989, 1996): a rodada
    #   seguinte, qualquer que seja ("Round 3", "Quaterfinals"), é nacional, sem o grupo;
    # - as rodadas dentro da região ("Canterbury:" e logo "Round 1", "Semi-finals", "Final"; 1965-1981): tudo é regional até
    #   "Competition Proper" / "Last 16". A correção de 23/12 apagava aqui o grupo de ~690 jogos.
    dentro = False      # formato "a região dentro da rodada"
    ult_rodada = False  # a última linha com texto foi o título de uma rodada
    for k, l in enumerate(trecho):
        s = l.strip()
        if not s or re.fullmatch(r"[-=_~ ]+", s):
            ctx[k] = (regiao, rodada)
            continue
        if re.search(r"(?i)\bplay-?off\b.*:\s*$", s) and not re.match(r"^[A-Z][A-Za-z' .&/()-]+? Region:", s):
            # "[*] Additional play-off:" (1971, Southland x Otago) não é da região de cima (revisão de 25/12/2026, NZLC-017)
            regiao, ult_rodada = "", False
        elif (m := re.match(r"^([A-Z][A-Za-z' .&/()-]+?)(?: Region)?:\s*$", s)) and not re.match(r"^(Final|Replay|SUMMARY|For )", s) \
                and len(m.group(1).split()) <= 4:   # "For results from rounds prior to the quarter-finals see:" não é região
            regiao = m.group(1).strip()
            dentro = dentro or ult_rodada
            ult_rodada = False
        elif re.match(r"^(Preliminary Round|Qualifying Round|Round \d+|\d+(?:st|nd|rd|th) Round|"
                      r"(First|Second|Third|Fourth|Fifth|Sixth) Round|Quar?ter[- ]?finals?|"
                      r"Semi[- ]?finals?|Final|Competition Proper|COMPETITION PROPER|Last 16|Round of 16)\b", s, re.I):
            rodada = s
            if dentro or re.match(r"^(Competition|Last 16|Round of 16)", s, re.I):
                regiao, dentro = "", False
            ult_rodada = True
        else:
            ult_rodada = False
        ctx[k] = (regiao, rodada)
    jogos, _ = rsssf_oce.ler(trecho, ano, ano)
    out = []
    for j in jogos:
        if j.gm is None and j.especial not in ("wo_m", "wo_v", "vit_m", "vit_v"):
            continue
        reg, rod = ctx.get(j.linha, ("", ""))
        out.append(J(ano, "rsssf", f"rsssf:{p.stem}:{ini[-1] + j.linha}", rod, reg, j.mandante, j.visitante, j.gm, j.gv,
                     especial=j.especial if j.especial in ("wo_m", "wo_v", "vit_m", "vit_v", "abd") else "", prorrogacao=j.prorrogacao,
                     pen_m=j.pen_m, pen_v=j.pen_v, nota=j.nota, nome_m=j.mandante, nome_v=j.visitante, data=j.data))
    return out


def _resolve(nome: str, ano: int, alvo: str | None, do_ano: dict[str, str]) -> str | None:
    """Nome da RSSSF ou da Wikipédia: pelas regras; sem elas, pelo clube do mesmo ano no Ultimate NZ Soccer com o mesmo
    começo de nome."""
    n = clube(nome, ano, alvo)
    if n:
        return n
    k = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome))
    cands = [c for kk, c in do_ano.items() if kk == k or kk.startswith(k + " ") or k.startswith(kk + " ")]
    if len(set(cands)) == 1:
        return cands[0]
    return None


def _compat(nome: str, ano: int, alvo: str | None, base_nomes: dict[str, set[str]]) -> dict[str, int]:
    """Clubes da base (do mesmo ano) com que o nome da outra fonte pode ser o mesmo, com a força: 3 = pela regra ou o nome
    limpo igual; 2 = um nome é o começo do outro ("Onehunga-Mangere" e Onehunga-Mangere United); 1 = só a primeira palavra
    igual ("Sparta United" e Sparta Newmarket). base_nomes: clube -> chaves dos nomes dele na base (o limpo e o da fonte)."""
    from clubes_copa import limpa
    from difflib import SequenceMatcher
    out: dict[str, int] = {}
    r = clube(nome, ano, alvo)
    k_todo = chave(limpa(re.sub(r"\s*\([^)]*\)\s*$", "", nome)))
    k = re.sub(r"^(a ?f ?c|f ?c) (?=\w)", "", k_todo)   # "AFC Bohemian Celtic (SUN)"
    k1 = k.split(" ")[0] if k else ""
    for c, ks in base_nomes.items():
        if c == r or chave(limpa(nome)) in ks:
            out[c] = 3
        elif any(x == kk or x.startswith(kk + " ") or kk.startswith(x + " ") for x in ks for kk in {k, k_todo}):
            out[c] = 2
        elif len(k) > 6 and any(SequenceMatcher(None, x, k).ratio() >= 0.88 for x in ks):   # erro de digitação
            out[c] = 2
        elif k1 and len(k1) > 3 and any(x.split(" ")[0] == k1 for x in ks):
            out[c] = 1
        elif k and any(x.endswith(" " + k) for x in ks):   # "HSOB", "Thistle": a abreviação no fim do nome da base
            out[c] = 1
    return out


def juntar(ano: int):
    from clubes_copa import limpa
    from explicacoes import CORRIGE
    from ler import ler_wikipedia
    base = [b for b in ler_unzs(ano) if CORRIGE.get(b.ref, ...) is not None]   # None: linha da base descartada (motivo lá)
    for b in base:   # correções na base antes de casar (o nome com a nota grudada, 2014)
        if (c := CORRIGE.get(b.ref)):
            for campo, valor in c[0].items():
                setattr(b, campo, valor)
            b.correcao = c[1]
    base_nomes: dict[str, set[str]] = {}
    for b in base:
        for c, n in ((b.mandante, b.nome_m), (b.visitante, b.nome_v)):
            base_nomes.setdefault(c, {chave(c)}).update({chave(n), chave(limpa(n))})
    por_par: dict[frozenset, list] = {}
    for b in base:
        por_par.setdefault(frozenset((b.mandante, b.visitante)), []).append(b)
    usado: set[tuple] = set()
    falta: set[str] = set()
    extras = []
    sec = []
    for s in ler_rsssf(ano) + ler_wikipedia(ano):   # correções nos jogos das outras fontes, antes de casar (motivo lá)
        c = CORRIGE.get(s.ref, ...)
        if c is None:
            continue
        if c is not ...:
            for campo, valor in c[0].items():
                setattr(s, campo, valor)
            s.correcao = c[1]
        sec.append(s)
    compat = {id(s): (_compat(s.mandante, ano, s.alvo_m, base_nomes), _compat(s.visitante, ano, s.alvo_v, base_nomes))
              for s in sec}
    sobra = []
    for passada in (1, 2):   # 1ª: só o jogo de placar igual (o par que se repete, jogo repetido); 2ª: o resto
        pendentes, sobra = (sec if passada == 1 else sobra), []
        for s in pendentes:
            cm, cv = compat[id(s)]
            melhor = None
            for par, bs in por_par.items():
                a, b_ = tuple(par) if len(par) == 2 else (next(iter(par)),) * 2
                for x, y in ((a, b_), (b_, a)):
                    f = (cm.get(x, 0), cv.get(y, 0))
                    if min(f) >= 1 and max(f) >= 2:
                        for b in bs:
                            if (id(b), s.fonte) in usado:
                                continue
                            mesmo = ((s.gm, s.gv) if b.mandante == x else (s.gv, s.gm)) == (b.gm, b.gv)
                            if passada == 1 and not mesmo:
                                continue
                            confirmado = any(((o.gm, o.gv) if o.mandante == b.mandante else (o.gv, o.gm)) == (b.gm, b.gv)
                                             for o in b.__dict__.get("outras", []))
                            if not mesmo and s.gm is not None and s.gm == s.gv and confirmado:
                                continue   # o empate antes do jogo repetido (que a base não lista): jogo a mais
                            nota = (sum(f), mesmo)
                            if melhor is None or nota > melhor[0]:
                                melhor = (nota, b, x, y)
            if melhor:
                _, b, x, y = melhor
                s.mandante, s.visitante = x, y
                usado.add((id(b), s.fonte))
                b.__dict__.setdefault("outras", []).append(s)
            else:
                sobra.append(s)
    for s in sobra:
        # a mesma linha repetida na fonte (RSSSF de 2001): igual (par e placar) a um jogo da base já casado com ela
        if any(s.fonte in {o.fonte for o in b.__dict__.get("outras", [])} and
               any(cm_ >= 2 for cm_ in (compat[id(s)][0].get(b.mandante, 0), compat[id(s)][0].get(b.visitante, 0))) and
               any(cv_ >= 2 for cv_ in (compat[id(s)][1].get(b.mandante, 0), compat[id(s)][1].get(b.visitante, 0))) and
               {(s.gm, s.gv), (s.gv, s.gm)} & {(b.gm, b.gv)} for b in base):
            continue
        m = _resolve(s.mandante, ano, s.alvo_m, {chave(c): c for c in base_nomes})
        v = _resolve(s.visitante, ano, s.alvo_v, {chave(c): c for c in base_nomes})
        if m is None or v is None:
            falta |= {x for x, y in ((s.mandante, m), (s.visitante, v)) if y is None}
            continue
        s.mandante, s.visitante = m, v
        extras.append(s)
    for b in base:
        _combina(b)
    # placar escolhido que troca o vencedor do Ultimate NZ Soccer: se só o vencedor dele joga a fase seguinte (na base),
    # o placar das outras fontes está errado (1968 Wanganui East x Wanganui United, 1986 Tauranga City x Matamata)
    from ler import FASES
    nivel = {f: k for k, f in enumerate(FASES)}
    for b in base:
        u = getattr(b, "placar_unzs", None)
        if not getattr(b, "divergencia", "") or u is None or None in u or b.gm is None:
            continue
        venc = lambda gm, gv: b.mandante if gm > gv else b.visitante if gv > gm else None
        vu, ve = venc(*u), venc(b.gm, b.gv)
        if vu and ve and vu != ve:
            depois = lambda c: any(nivel.get(x.fase, -1) > nivel.get(b.fase, -1) and c in (x.mandante, x.visitante) for x in base)
            if depois(vu) and not depois(ve):
                b.gm, b.gv = u
                b.divergencia = (f"placar do Ultimate NZ Soccer, que tem o {vu} na fase seguinte; "
                                 + b.divergencia.split("; ", 1)[0].replace("placar ", "o placar ") + " dava o contrário")
    # o mesmo jogo a mais nas duas fontes (as finais de ida e volta, os empates antes do jogo repetido): um jogo só, com os
    # dados da Wikipédia e o grupo e a prorrogação da RSSSF
    unicos: list = []
    for s in extras:
        igual = next((u for u in unicos if u.fonte != s.fonte and {u.mandante, u.visitante} == {s.mandante, s.visitante}
                      and ((s.gm, s.gv) if u.mandante == s.mandante else (s.gv, s.gm)) == (u.gm, u.gv)
                      and not getattr(u, "outras", None)), None)
        if igual:
            w, r = (s, igual) if s.fonte == "wikipedia" else (igual, s)
            w.grupo = w.grupo or r.grupo
            w.prorrogacao = w.prorrogacao or r.prorrogacao
            if w.pen_m is None and r.pen_m is not None:
                w.pen_m, w.pen_v = (r.pen_m, r.pen_v) if r.mandante == w.mandante else (r.pen_v, r.pen_m)
            w.outras = [r]
            if igual is not w:
                unicos[unicos.index(igual)] = w
        else:
            unicos.append(s)
    out = base + [_extra(s, por_par) for s in unicos]
    for s in out:
        if getattr(s, "so_nesta", False) and getattr(s, "outras", None):
            s.fontes = sorted({s.fonte} | {o.fonte for o in s.outras})
    return out, falta


def _combina(b) -> None:
    """Junta no jogo da base o que as outras fontes trazem; decide o placar."""
    outras = b.__dict__.get("outras", [])
    vistos = {"unzs": (b.gm, b.gv)}
    data_rsssf = None
    for s in outras:
        gs = (s.gm, s.gv) if s.mandante == b.mandante else (s.gv, s.gm)
        vistos[s.fonte] = gs
        if s.fonte == "rsssf":
            b.grupo = b.grupo or s.grupo
            data_rsssf = s
        b.prorrogacao = b.prorrogacao or s.prorrogacao
        if b.pen_m is None and s.pen_m is not None:
            b.pen_m, b.pen_v = (s.pen_m, s.pen_v) if s.mandante == b.mandante else (s.pen_v, s.pen_m)
        if s.fonte == "wikipedia":
            b.data, b.estadio, b.cidade, b.publico, b.arbitro = s.data, s.estadio, s.cidade, s.publico, s.arbitro
            b.gols_m, b.gols_v = (s.gols_m, s.gols_v) if s.mandante == b.mandante else (s.gols_v, s.gols_m)
            if s.nota:
                b.nota = "; ".join(x for x in (b.nota, s.nota) if x)
        if s.especial in ("wo_m", "wo_v") and not b.especial:
            venc = s.mandante if s.especial == "wo_m" else s.visitante
            b.especial = "wo_m" if venc == b.mandante else "wo_v"
            if b.gm is not None:   # o 2-0 do Ultimate NZ Soccer é o registro do W.O. (revisão de 23/12, NZLC-003)
                b.nota = "; ".join(x for x in (b.nota, f"o Ultimate NZ Soccer dá {b.gm}-{b.gv}") if x)
    if not b.data and data_rsssf is not None and data_rsssf.data:
        # sem a data da Wikipédia, vale a da RSSSF (revisão de 24/12/2026, NZLC-014: 2015 ficava toda sem data), com a nota
        # da data aproximada quando houver
        b.data = data_rsssf.data
        nd = re.findall(r"data aproximada \(RSSSF[^)]*\)", data_rsssf.nota or "")
        # a RSSSF dá o dia que a Wikipédia não dá (ela só o intervalo): sai a nota do intervalo da Wikipédia (RC5-224)
        b.nota = re.sub(r"(?:; )?data entre [^()]*\(a página dá só o intervalo\)", "", b.nota or "").strip("; ")
        b.nota = "; ".join(x for x in [b.nota, "data da RSSSF"] + nd if x)
    elif not b.data and data_rsssf is not None and (ni := re.findall(r"data entre [^()]*\(a página dá só o intervalo\)",
                                                                     data_rsssf.nota or "")):
        # o intervalo da RSSSF, sem data (D-228); com o da Wikipédia (o jogo, não a rodada: "13/14 June" x "[Jun 14-29]"),
        # vale só o dela (RC5-224)
        if "data entre" not in (b.nota or ""):
            b.nota = "; ".join(x for x in [b.nota] + ni if x)
    # a RSSSF às vezes soma os pênaltis ao placar ("6-5" = 1-1 e 5-4 nos pênaltis) ou dá só o dos pênaltis ("3-4" para o
    # 2-2 e 3-4 nos pênaltis): é o mesmo placar da base
    if b.gm is not None and b.gm == b.gv and b.pen_m is not None:
        for f, p in list(vistos.items()):
            if p in ((b.gm + b.pen_m, b.gv + b.pen_v), (b.pen_m, b.pen_v)):
                vistos[f] = (b.gm, b.gv)
    # o mesmo, sem os pênaltis na base: só a RSSSF e o Ultimate NZ Soccer, ele com empate e ela com mais gols dos dois
    # lados e sem falar em pênaltis (2000: "3-4" para o 2-2): ela somou; fica o empate, com os pênaltis pela diferença
    r = next((s for s in outras if s.fonte == "rsssf"), None)
    if (r is not None and set(vistos) == {"unzs", "rsssf"} and b.gm is not None and b.gm == b.gv and b.pen_m is None
            and vistos["rsssf"][0] is not None and vistos["rsssf"] != (b.gm, b.gv) and not re.search(r"pen", r.nota or "", re.I)
            and min(vistos["rsssf"]) >= b.gm and vistos["rsssf"][0] != vistos["rsssf"][1]):
        a, c = vistos["rsssf"]
        b.pen_m, b.pen_v = a - b.gm, c - b.gv
        b.nota = "; ".join(x for x in (b.nota, f"a RSSSF dá {a}-{c}, a soma do empate com os pênaltis") if x)
        vistos["rsssf"] = (b.gm, b.gv)
    b.fontes = sorted(vistos)
    b.placar_unzs = vistos["unzs"]
    placares = [v for v in vistos.values() if v[0] is not None]
    if len(set(placares)) > 1:
        cont = {p: placares.count(p) for p in placares}
        melhor = max(cont.values())
        if melhor > 1:
            escolha = next(p for p, c in cont.items() if c == melhor)
        else:
            escolha = vistos.get("rsssf") or vistos.get("wikipedia") or vistos["unzs"]
        do = {"unzs": "do Ultimate NZ Soccer", "rsssf": "da RSSSF", "wikipedia": "da Wikipédia"}
        art = {"unzs": "o Ultimate NZ Soccer", "rsssf": "a RSSSF", "wikipedia": "a Wikipédia"}
        com = " e ".join(do[f] for f, p in vistos.items() if p == escolha)
        outros = "; ".join(f"{art[f]} dá {p[0]}-{p[1]}" for f, p in vistos.items() if p != escolha and p[0] is not None)
        b.divergencia = f"placar {escolha[0]}-{escolha[1]} {com}; {outros}"
        b.gm, b.gv = escolha


def _extra(s, por_par):
    """Jogo que só a RSSSF ou a Wikipédia tem: a fase vem do jogo da base com o mesmo par (o jogo repetido); sem ele, da
    rodada da fonte."""
    irmaos = por_par.get(frozenset((s.mandante, s.visitante)), [])
    if getattr(s, "fase_certa", None):   # a fase dada pela correção (explicacoes.CORRIGE: "fase_certa")
        s.fase = s.fase_certa
    elif irmaos:
        s.fase = irmaos[0].fase
        s.grupo = s.grupo or irmaos[0].grupo
    elif s.fonte == "wikipedia":
        pass   # a fase já vem da seção da Wikipédia (ler.fase)
    else:
        s.fase = _fase_rsssf(s.fase)
    s.fontes = [s.fonte]
    s.so_nesta = True
    return s


def _fase_rsssf(rod: str) -> str:
    r = rod.lower()
    for chave_, f in (("prelim", "Fase preliminar"), ("quarter", "Quartas de final"), ("semi", "Semifinal"),
                      ("last 16", "Oitavas de final"), ("round of 16", "Oitavas de final")):
        if chave_ in r:
            return f
    if (m := re.search(r"round (\d)", r)):
        return f"{m.group(1)}ª fase"
    for k, o in enumerate(("first", "second", "third", "fourth", "fifth", "sixth"), 1):
        if r.startswith(o):
            return f"{k}ª fase"
    if r.startswith("final"):
        return "Final"
    return "Fase regional"


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js, falta = juntar(int(a))
        n = len(js)
        so = [j for j in js if getattr(j, "so_nesta", False)]
        div = [j for j in js if getattr(j, "divergencia", "")]
        com_r = sum(1 for j in js if "rsssf" in getattr(j, "fontes", []))
        com_w = sum(1 for j in js if "wikipedia" in getattr(j, "fontes", []))
        print(f"{a}: {n} jogos; com RSSSF {com_r}, com Wikipédia {com_w}; só em outra fonte {len(so)}; divergências {len(div)}; "
              f"nomes sem clube {len(falta)}")
        for j in so:
            print("   SÓ", j.fonte, j.fase, j.grupo, "|", j.mandante, j.gm, j.gv, j.visitante, "|", j.nota, j.ref)
        for j in div:
            print("   DIV", j.fase, j.mandante, "x", j.visitante, "|", j.divergencia)
        if falta:
            print("   SEM CLUBE", sorted(falta))


if __name__ == "__main__":
    main()
