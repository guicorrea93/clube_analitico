"""Lê as páginas da RSSSF da liga uzbeque (data/coleta/uzb-1/rsssf/oezNN.html até 2009 e oezNNNN.html de 2010 em
diante, uma por temporada; de 2022 em diante em UTF-16).

Cada página traz, em seções: a tabela final da liga (às vezes repetida no fim das rodadas, com a "Halfway Table" no
meio), as rodadas com os jogos, os artilheiros e depois a copa, a supercopa, a 2ª e a 3ª divisão (Pro Liga, Birinchi
Liga, "Second Level") e a repescagem, que vão para `fora`. A leitura é por linha, como na Malásia
(coleta/mas-1/ler_rsssf.py):
- data: "[Oct 24]", "Round 1 [Mar 9]" ou no fim da linha do jogo; todas as temporadas são de um ano só;
- jogo: "Mandante   2-1  Visitante"; autores e público na linha de baixo entre colchetes. Em 1997 o jogo vem como
  "Mandante - Visitante  2:3 (autores)" e em 2022 e 2023 como "Mandante  1:0 Visitante": texto() passa os dois para o
  formato comum;
- jogo dado: "3-0 ... [awarded]", "X awd Y [awarded 0-3 ...]" e "X  +:-  Y" (vitória dada sem placar);
- tabela: " 1.Paxtakor Toshkent    26  ...".

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/uzb-1/ler_rsssf.py <temporada>   (ex.: 1992)
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "uzb-1" / "rsssf"
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+awd\s+({NOME})\s*(\[.*)$")
# "Surkhon   +:-   Semurg" (2001): vitória dada ao mandante, sem placar
DADO_SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+([+-]):([+-])\s+({NOME})(?:\s{{2,}}|\s*$)(.*)$")
# nome na tabela com dígitos ("Paxtakor-79", "FK Qo'qon 1912"): o nome é o mais curto que deixa as colunas fecharem
NOME_T = r"[A-Za-z'](?:[A-Za-z'.,&()/ -]|(?<=[A-Za-z0-9 -])\d)*?(?:[A-Za-z.)']|(?<=[A-Za-z0-9-])\d)"
TABELA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|kubog|super ?cup|pro liga|birinc?hi liga|second level|third level|first league|"
                          r"second division|promotion|relegation playoff|relegation tournament|youth|reserve|friendl|"
                          r"scorers|own goals|missed penalt|expulsion|trivia|name explanations")
# 2018: a segunda fase da liga ("Championship Playoff" e "Relegation Playoff", os grupos dos 6 de cima e dos 6 de baixo)
FASE_2018 = re.compile(r"(?i)^(regular stage|playoff stage|championship playoff|relegation playoff)\b")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|w/o|o/w|ppd|abd|awd|\?\?\?)(\s|$)")


# temporada -> arquivo da RSSSF
ARQUIVO: dict[str, str] = {str(a): f"oez{a % 100:02d}.html" for a in range(1992, 2010)}
ARQUIVO.update({str(a): f"oez{a}.html" for a in range(2010, 2027)})


def anos(tp: str) -> tuple[int, int]:
    return int(tp), int(tp)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'")   # travessão e apóstrofo do Windows (2006)
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # 1997: "Neftchi Fergana - MHSK Tashkent   2:3 (autores)" e "Chilanzar- MHSK   awd (awarded 0:3 because ...)"
    t = re.sub(rf"(?m)^(\s*{NOME})\s*-\s+({NOME})\s+awd\s+\((.*)$", r"\1  awd  \2  [\3", t)
    t = re.sub(rf"(?m)^(\s*{NOME})\s*-\s+({NOME})\s+(\d+):(\d+)", r"\1  \3-\4  \2", t)
    # 2022 e 2023: "Neftchi     1:0 Qo'qon-1912"
    t = re.sub(rf"(?m)^(\s*{NOME})\s+(\d+):(\d+)(\s+[A-Za-z'])", r"\1  \2-\3 \4", t)
    return t


def _data(s: str, tp: str) -> str | None:
    """Data entre colchetes ("[Oct 24]"; datas_rsssf.mes_dia)."""
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or int(tp), mes, dia).isoformat()


MESES = "jan feb mar apr may jun jul aug sep oct nov dec".split()
VARIOS_DIAS = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})((?:\s*[,-]\s*\d{1,2})+)\s*\]",
                         re.I)
# "Round 27 [Sep 30, Oct 1]" (1997): os dois dias em meses diferentes (pendências de fonte de 25/12/2026, D-228)
VARIOS_MESES = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*[,-]\s*"
                          r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*\]", re.I)


def _varios_dias(s: str) -> str:
    """Os dias de um cabeçalho de vários dias, em texto: "Round 1 [Mar 18,19]" -> "18 e 19/03"; "[Sep 4-6]" -> "4 a 6/09";
    "[Sep 30, Oct 1]" -> "30/09 e 01/10". A RSSSF não diz em qual deles foi cada jogo (1ª revisão de 16/12/2026, UZB1-009,
    herdado de RC5-129 e AUS1-032): o leitor guarda o 1º dia, e o importar.py deixa o jogo sem data, com "data entre ..."
    na observação (D-228, 25/12/2026)."""
    m2 = VARIOS_MESES.search(s)
    if m2:
        m1, m2_ = (MESES.index(m2.group(k).lower()) + 1 for k in (1, 3))
        return f"{int(m2.group(2)):02d}/{m1:02d} e {int(m2.group(4)):02d}/{m2_:02d}"
    m = VARIOS_DIAS.search(s)
    if not m:
        return ""
    mes = MESES.index(m.group(1).lower()) + 1
    dias = [int(m.group(2))] + [int(x) for x in re.findall(r"\d+", m.group(3))]
    if "-" in m.group(3) and len(dias) == 2:
        return f"{dias[0]} a {dias[1]}/{mes:02d}"
    return ", ".join(str(d) for d in dias[:-1]) + f" e {dias[-1]}/{mes:02d}"


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Oleg Burov 89 - Yorjon Yoraliyev 23, Rustam Do'rmonov 49. Att: 5,000]" -> ([(nome, minuto, tipo)...] do
    mandante, [...] do visitante); None quando não dá para separar os lados. tipo: normal, penalti, contra. Os lados vêm
    separados por " - " (de 2022 em diante também por "; " entre os gols do mesmo lado)."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*[+-]?\d+\s*°C.*$", "", s)               # a temperatura no fim ("... 77 0°C, slight rain")
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5}|'\d\d)\)", "", s)   # o clube do gol contra: "Nizometdinov(Q) 30 og"
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)     # "Bazarov, 64, 88 pen"
    if not s.strip():
        return None
    if gm and gv:
        lados = re.split(r"\s+[-–]\s+", s)
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def _fora(s: str, tp: str) -> bool:
    if tp == "2018" and FASE_2018.match(s):
        return False
    return bool(FORA_DA_LIGA.search(s))


def pagina(tp: str) -> dict:
    linhas = texto(tp).split("\n")
    tabelas, jogos = [], []
    secao, data, fora, viu_liga = "", None, False, False
    varios = ""   # os dias do cabeçalho de vários dias em vigor ("18 e 19/03"; UZB1-009)
    bloco = ""   # o título acima das rodadas ("Regular Stage", "Championship Playoff", "Relegation Playoff")
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": int(t.group(1)), "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        a = AWD.match(linha)
        if a:   # "Qizilqum   awd Obod   [awarded 0-0 loss to Obod]" (pode seguir na linha de baixo)
            txt = a.group(3)
            k = i
            while "]" not in txt and ")" not in txt and k < len(linhas) and k < i + 3:
                txt += " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            campo = re.search(r"(?:originally|abandoned at) (\d+)\s*[-:]\s*(\d+)", txt)
            # "awarded 0-0 loss to Obod" (2017): derrota dada sem gols; fica sem placar, com o perdedor
            perde = re.search(rf"awarded 0-0 loss to ({NOME})\s*\]", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "varios": "" if _data(txt, tp) else varios,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(),
                              "obs": txt.strip(" []()"), "linha": s, "autores": "",
                              "gm": None if perde else int(dado.group(1)), "gv": None if perde else int(dado.group(2)),
                              "awd": True, "perdedor": perde.group(1).strip() if perde else None,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
                viu_liga = viu_liga or not fora
            continue
        ds = DADO_SEM_PLACAR.match(linha)
        if ds:   # "+:-": vitória dada sem placar (código comum a, D-229; RC5-658): W.O., sem gols, com o perdedor
            perde = ds.group(4).strip() if ds.group(2) == "+" else ds.group(1).strip()
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": data, "varios": varios,
                          "mandante": ds.group(1).strip(),
                          "visitante": ds.group(4).strip(), "obs": f"{ds.group(2)}:{ds.group(3)} {ds.group(5)}".strip(),
                          "linha": s, "autores": "", "gm": None, "gv": None, "awd": True, "sem_placar": True,
                          "perdedor": perde, "campo": None})
            viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            if obs.startswith("[") and not aut:   # autores na mesma linha ("Temiryo'lchi  2-0 Paxtakor-79  [Muhiddin ...")
                aut = obs
                k = i
                while "]" not in aut and k < len(linhas) and linhas[k][:1].isspace():
                    aut += " " + linhas[k].strip()
                    k += 1
                i = k
            elif obs.startswith("("):   # 1997: "(Jabborov -3)", "(Kolyada'2 - Kurbanov'13/'59, ...)", pode seguir
                k = i
                while ")" not in obs and k < len(linhas) and linhas[k][:1].isspace():
                    obs += " " + linhas[k].strip()
                    k += 1
                i = k
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            campo = re.search(r"originally (\d+)-(\d+)", aut + " " + obs)
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d,
                          "varios": "" if _data(j.group(5), tp) else varios, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": int(j.group(2)), "gv": int(j.group(3)), "awd": awd,
                          "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp)
        if d:
            data, varios = d, _varios_dias(s)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if _fora(cab, tp) and viu_liga and cab[:1].isupper():
                    fora = True
            continue
        if SEM_DATA.match(s):   # "[?]" (1995): os jogos abaixo sem data
            data, varios = None, ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)   # título: na coluna 0
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}\.$", s)   # frase ("... remained.")
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data, varios = None, ""   # seção nova sem data não herda a da anterior (KSA1-002)
            if not re.match(r"(?i)^(round|week|from round|first legs?|second legs?|final table|tables?|halfway|"
                            r"table at start)", s):
                bloco = s
            if _fora(s, tp) and viu_liga:   # nota antes da liga não conta
                fora = True
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["bloco"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["bloco"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"],
              "|", x["autores"][:60], "|", x["obs"][:40])
