"""Calendários antigos do kooora.com (árabe) e do goalzz.com (a versão em inglês do mesmo site), pelo Web Archive
(pendências de fonte, 26/12/2026). O site antigo não existe mais (os dois endereços levam ao site novo, sem o arquivo).

Os ids das temporadas da liga do Kuwait (o seletor da página, data/cache/goalzz-kuw-1/menu_20111121020958.html) vão de
1961/62 (c=1979) a 2011/12 (c=7298), mas das temporadas antigas o Web Archive só guardou a página da tabela final;
o calendário completo ("All fixtures", "&stage=N&sch=true") só existe em 2002/03 (goalzz, c=14), 2003/04 (goalzz, c=138,
as 7 fases), 2005/06 (goalzz, c=1454, até 12/01/2006), 2006/07 (kooora, c=2166), 2007/08 (kooora, c=3014), 2008/09
(kooora, c=3836, até 15/02/2009) e 2009/10 (kooora, c=4677, até 25/04/2010). Páginas em data/cache/goalzz-kuw-1/ (fora
do git; baixar_kooora.py).

Cada jogo traz o dia (a linha "d2" com "dd=..&mm=..&yy=....", ou dh(...) no formato de script de 2009/10), a hora em
GMT, os dois clubes (ids "team=" do site), o placar e, embaixo de cada clube, os gols do lado dele: minuto ("55'" no
goalzz, "'55" no kooora), o ícone (goal.gif) e o jogador, com o id ("player=") e as marcas "penalty"/"ضربة جزاء"
(pênalti) e "own goal"/"هدف في مرماه" (gol contra, listado no lado que ganhou o gol). O goalzz dá o nome em letras
latinas; o kooora, em árabe (por isso os calendários do kooora de 2006/07 a 2009/10 não entram: ver o relatório).

Uso como biblioteca: jogos(arquivo) -> [{"data", "hora", "m", "v", "m_id", "v_id", "gm", "gv", "gols": [[lado, minuto,
jogador, player_id, tipo]]}].
"""
from __future__ import annotations

import html
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CACHE = AQUI.parent.parent / "data" / "cache" / "goalzz-kuw-1"
# os calendários do goalzz (em inglês) usados pelo importar.py para os autores dos gols (importar.autores_goalzz)
GOALZZ = {"2002/03": ["c14_s1_sch.html"], "2003/04": [f"g_c_138_stage_{n}_sch_true_{ts}.html" for n, ts in (
    (1, "20051112215615"), (2, "20051205135043"), (3, "20051112215640"), (4, "20050907064823"), (5, "20050906194244"),
    (6, "20051130173010"), (7, "20050908031138"))]}
PENALTI = ("penalty", "ضربة جزاء")
CONTRA = ("own goal", "هدف في مرماه")


def _texto(b: bytes) -> str:
    """O goalzz em windows-1252, o kooora em windows-1256 (o charset da página)."""
    m = re.search(rb"charset=([\w-]+)", b[:3000])
    cod = m.group(1).decode() if m else "windows-1252"
    return b.decode(cod, "replace")


def _gols(trecho: str, lado: str) -> list[list]:
    saida = []
    for tr in re.findall(r"<tr>(<td class=goals>.*?)</tr>", trecho, re.S):
        if "goal.gif" not in tr:   # cartões e outros lances
            continue
        mi = re.search(r"<td class=goals><nobr>'?(\d+)'?", tr)
        pl = re.search(r"player=(\d+)'>(.*?)</a>", tr, re.S)
        if not pl:
            saida.append([lado, int(mi.group(1)) if mi else None, "", None, "normal"])
            continue
        bruto = html.unescape(re.sub(r"<[^>]+>", " ", pl.group(2)))
        tipo = "contra" if any(c in bruto.lower() for c in CONTRA) else "penalti" if any(p in bruto.lower() for p in PENALTI) \
            else "normal"
        nome = bruto
        for marca in CONTRA + PENALTI:
            nome = re.sub(re.escape(marca), "", nome, flags=re.I)
        saida.append([lado, int(mi.group(1)) if mi else None, re.sub(r"\s+", " ", nome).strip(), pl.group(1), tipo])
    return saida


def _jogos_js(t: str) -> list[dict]:
    """O formato de 2009/10 em diante: os jogos vêm em chamadas de script, dh(dia, mês, ano, ...) para o dia e
    mc(..., hora, id do mandante, ..., "<font>mandante", "lances", "placar", id do visitante, ..., "<font>visitante",
    "lances", ...); cada lance "g|minuto|player_id|nome" (g gol, y amarelo, r vermelho), separados por "~"."""
    saida, data = [], None
    arg = r'"((?:[^"\\]|\\.)*)"'
    for m in re.finditer(r"(dh\((\d+),(\d+),(\d{4}),[^)]*\))|mc\((.*?)\);\s*$", t, re.M):
        if m.group(1):
            data = f"{m.group(4)}-{int(m.group(3)):02d}-{int(m.group(2)):02d}"
            continue
        corpo = m.group(5)
        partes = re.findall(rf"{arg}|(-?\d+)", corpo)
        vals = [a if a or not n else n for a, n in partes]
        if len(vals) < 13:
            continue
        hora, m_id, m_nome, m_lances, placar, v_id, v_nome, v_lances = (vals[4], vals[5], vals[7], vals[8], vals[9],
                                                                       vals[10], vals[12], vals[13])
        p = re.search(r"(\d+)&nbsp;:&nbsp;<font color=\w+>(\d+)", placar)
        if not p:
            continue
        gols = []
        for lado, lances in (("m", m_lances), ("v", v_lances)):
            for x in filter(None, lances.split("~")):
                c = x.split("|")
                if c[0] != "g" or len(c) < 4:
                    continue
                bruto = html.unescape(c[3])
                tipo = "contra" if any(k in bruto.lower() for k in CONTRA) else \
                    "penalti" if any(k in bruto.lower() for k in PENALTI) else "normal"
                nome = bruto
                for marca in CONTRA + PENALTI:
                    nome = re.sub(re.escape(marca), "", nome, flags=re.I)
                gols.append([lado, int(c[1]) if c[1].isdigit() else None, re.sub(r"\s+", " ", nome).strip(), c[2], tipo])
        saida.append({"data": data, "hora": hora or None, "m_id": m_id, "m": re.sub(r"<[^>]+>", "", m_nome).strip(),
                      "v_id": v_id, "v": re.sub(r"<[^>]+>", "", v_nome).strip(), "gm": int(p.group(1)),
                      "gv": int(p.group(2)), "gols": gols})
    return saida


def jogos(arq: Path) -> list[dict]:
    t = _texto(arq.read_bytes())
    if "mc(" in t and "dh(" in t:
        return _jogos_js(t)
    saida, data = [], None
    for parte in re.split(r"(?=<tr><td class=d2 )|(?=<tr><td class=t>)", t):
        d = re.match(r"<tr><td class=d2 .*?dd=(\d+)&mm=(\d+)&yy=(\d{4})", parte, re.S)
        if d:
            data = f"{d.group(3)}-{int(d.group(2)):02d}-{int(d.group(1)):02d}"
            continue
        if not parte.startswith("<tr><td class=t>"):
            continue
        h = re.match(r"<tr><td class=t>(?:<[^>]*>)*([^<]*)<", parte)
        hora = (h.group(1).replace("&nbsp;", "").strip() or None) if h else None
        cel = re.split(r"<td class=(?:sc|s)><nobr>", parte, maxsplit=1)
        if len(cel) != 2:
            continue
        casa, resto = cel
        placar = re.match(r"(?:<a [^>]*>)?<font color=\w+>(\d+)&nbsp;:&nbsp;<font color=\w+>(\d+)", resto)
        times = re.findall(r"team=(\d+)'><font color=\w+>([^<]*)</a>", parte)
        if not placar or len(times) < 2:
            continue
        fora = resto[placar.end():]
        saida.append({"data": data, "hora": hora, "m_id": times[0][0], "m": times[0][1].strip(), "v_id": times[1][0],
                      "v": times[1][1].strip(), "gm": int(placar.group(1)), "gv": int(placar.group(2)),
                      "gols": _gols(casa, "m") + _gols(fora.split("<td class=s>", 1)[0] if "<td class=s>" in fora else fora, "v")})
    return saida
