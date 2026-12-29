"""Jogos das páginas da Wikipédia em espanhol da Supercopa de Chile e da Copa de la Liga de Chile, com os autores dos gols
(o wiki_copas.py comum lê o {{Partido}} sem os gols; aqui, sem mexer nele, um leitor próprio que devolve rsssf_sul.Jogo
para o caminho `extras` do importador comum das copas).

Três formatos:
- {{Partido|fecha=|local=|resultado=|visita=|goleslocal=|golesvisita=|resultado penalti=|estadio=|ciudad=|asistencia=}}
  (Supercopa 2025 e 2026, Copa de la Liga 2026): partidos();
- {{Ficha partido de fútbol|MIN GOLES LOCAL=|GOLES LOCAL=|...}} (Supercopa 2013 e 2024): gols_ficha();
- a tabela feita à mão das páginas de 2014 a 2023 (a linha "!colspan=2|Goles" e duas tabelas, a do clube da esquerda e a
  do da direita, com "{{gol}} || 38' || Nome || 1–1"): gols_tabela().

Os gols saem no texto que o separador de autores do chi-1 lê ("Altamirano 14pen, Cañete 56; Larrivey 25"): mandante e
visitante separados por ";", pênalti "pen" e gol contra "og" grudados no minuto. O gol contra fica do lado de quem ganhou o
gol (como a Wikipédia o põe).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-sulamerica"))
from rsssf_sul import Jogo  # noqa: E402
from wiki_copas import limpa  # noqa: E402

MESES = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
         "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12}
_MIN = re.compile(r"^\d{1,3}(?:\+\d{1,2})?$")


def ler(arquivo: Path) -> list[str]:
    return arquivo.read_text(encoding="utf-8").splitlines()


def sem_comentarios(t: str) -> str:
    return re.sub(r"<!--.*?-->", "", t, flags=re.S)


def data(txt: str) -> str | None:
    """"{{fecha|21|3|2026}}, 12:00", "20 de enero de 2026; 19:00", "Domingo {{fecha|11|2|2024}}" -> "AAAA-MM-DD"."""
    if m := re.search(r"\{\{[Ff]echa\|(\d{1,2})\|(\d{1,2})\|(\d{4})", txt):
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    if m := re.search(r"(\d{1,2}) de ([a-zé]+) de (\d{4})", txt.lower()):
        if m.group(2) in MESES:
            return f"{m.group(3)}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"
    return None


def _gol(nome: str, minuto: str, nota: str = "") -> str:
    nota = nota.lower()
    suf = "pen" if re.search(r"pen|p\.?$|penal", nota) and "p.p" not in nota else (
        "og" if re.search(r"a\.?g\.?|p\.p\.|autogol|en contra", nota) else "")
    return f"{nome} {minuto}{suf}"


def gols_campo(campo: str, completo: bool = False) -> list[str]:
    """Um campo goleslocal/golesvisita do {{Partido}}: "[[X|Altamirano]] {{gol|14|pen.}}<br>[[Y|Cañete]] {{gol|56}}",
    "{{gol|25||52}} [[Z|Larrivey]]", "[[R|Riveros]] {{gol|31}}, {{gol|55}}" -> ["Altamirano 14pen", "Cañete 56", ...].
    Os parâmetros do {{gol}} alternam minuto e nota ("{{gol|40||67|pen.}}": 40 e 67 de pênalti). Com `completo`, o nome é
    o do artigo do jogador (o alvo do link, sem o "(futbolista)"), não o que a página mostra ("Fernando Zampedri", não
    "Zampedri"): como as tabelas das edições antigas da Supercopa."""
    saida = []
    for parte in re.split(r"<br\s*/?>", campo or ""):
        modelos = re.findall(r"\{\{\s*[Gg]ol\s*\|([^{}]*)\}\}", parte)
        nome = limpa(re.sub(r"\{\{[^{}]*\}\}", "", parte)).strip(" ,;")
        if completo and (ml := re.search(r"\[\[(?!(?:Archivo|File|Imagen):)([^\]|]+)(?:\|[^\]]*)?\]\]", parte)):
            nome = re.sub(r"\s*\([^)]*\)\s*$", "", ml.group(1)).strip()
        if not modelos or not nome:
            continue
        for m in modelos:
            toks = [t.strip() for t in m.split("|")]
            gols: list[list[str]] = []
            for t in toks:
                if _MIN.match(t):
                    gols.append([t, ""])
                elif t and gols:
                    gols[-1][1] = t
            saida += [_gol(nome, mi, no) for mi, no in gols]
    return saida


# CHICL-001 (parte 3b, 25/12/2026): o estádio é o artigo do link do campo "estadio" ("[[Estadio Nacional Julio Martínez
# Prádanos|Nacional]]"), não o nome curto que a página mostra; a cidade das comunas da Grande Santiago é "Santiago", como nos
# pacotes da chi-1, da chi-copa e nas edições 2013-2023 da Supercopa (o Santa Laura era "Independencia" na Supercopa 2025 e
# "Santiago" na Copa de la Liga 2026). Grafias do artigo que a chi-1 escreve por extenso
ESTADIOS = {"Estadio Monumental (Chile)": "Estadio Monumental David Arellano"}
GRANDE_SANTIAGO = {"Santiago", "Santiago de Chile", "Ñuñoa", "Macul", "Las Condes", "La Florida", "La Cisterna", "La Pintana",
                   "Independencia", "Estación Central", "Recoleta", "Puente Alto", "Maipú", "San Joaquín", "Lo Barnechea",
                   "Quilicura", "Renca", "Cerrillos", "Pudahuel", "Peñalolén", "La Granja", "Providencia", "Vitacura",
                   "San Miguel", "La Reina", "El Bosque", "Conchalí", "Huechuraba", "Lo Prado", "Quinta Normal", "Cerro Navia",
                   "San Ramón", "Lo Espejo", "Pedro Aguirre Cerda"}


def _artigo(campo: str) -> str:
    """O artigo do primeiro link do campo, sem escudos ("[[Estadio Sausalito|Sausalito]]" -> "Estadio Sausalito")."""
    m = re.search(r"\[\[(?!(?:Archivo|File|Imagen):)([^\]|]+)(?:\|[^\]]*)?\]\]", campo or "")
    return m.group(1).strip() if m else ""


def partidos(arquivo: Path, chave: str, fase: str, secoes: dict[str, str] | None = None,
             neutro: bool = False, completo: bool = False) -> list[Jogo]:
    """Jogos dos {{Partido}} da página. `secoes` ({regex do título: fase}) troca a fase pelo título em vigor; o grupo é o
    título "== Grupo A ==" em vigor. Com `neutro`, o estádio e a cidade vão para a nota (que o importador põe na
    observação do jogo): campo neutro. `completo`: o nome dos autores (gols_campo)."""
    ls = sem_comentarios(arquivo.read_text(encoding="utf-8")).splitlines()
    saida: list[Jogo] = []
    fase_v, grupo, i = fase, "", 0
    while i < len(ls):
        s = ls[i].strip()
        if m := re.match(r"^(=+)\s*(.*?)\s*=+$", s):
            if secoes:
                fase_v = next((f for rx, f in secoes.items() if re.search(rx, m.group(2), re.I)), fase_v)
            if mg := re.match(r"(?i)grupo\s+([A-Z0-9]{1,2})\b", m.group(2)):
                grupo = mg.group(1).upper()
            elif len(m.group(1)) <= 2:
                grupo = ""
        if not s.startswith("{{Partido"):
            i += 1
            continue
        ini, campos, nivel = i, {}, 0
        while i < len(ls):
            t = ls[i]
            nivel += t.count("{{") - t.count("}}")
            if mc := re.match(r"^\s*\|\s*(\w+(?: \w+)?)\s*=\s*(.*)$", t):
                campos[mc.group(1).lower()] = mc.group(2)
            i += 1
            if nivel <= 0:
                break
        res = limpa(campos.get("resultado", ""))
        mp = re.match(r"^(\d{1,2})\s*[:\-–]\s*(\d{1,2})", res)
        casa, fora = limpa(campos.get("local", "")), limpa(campos.get("visita", ""))
        if not mp or not casa or not fora:
            continue
        pen = re.search(r"(\d{1,2})\s*[:\-–]\s*(\d{1,2})", limpa(campos.get("resultado penalti", "")))
        gl, gv = gols_campo(campos.get("goleslocal", ""), completo), gols_campo(campos.get("golesvisita", ""), completo)
        estadio, cidade = limpa(campos.get("estadio", "")), limpa(campos.get("ciudad", ""))
        art = _artigo(campos.get("estadio", ""))
        estadio = ESTADIOS.get(art, art) or estadio   # CHICL-001 (parte 3b)
        cidade = "Santiago" if cidade in GRANDE_SANTIAGO else cidade
        # parte 3b: o público vai para a coluna (o copa_rsssf lê o atributo publico do jogo do extras); antes ficava na nota
        publico = re.sub(r"\D", "", limpa(campos.get("asistencia", "")))
        nota = "campo neutro" if neutro and estadio else ""
        j = Jogo(linha=ini, mandante=casa, visitante=fora, gm=int(mp.group(1)), gv=int(mp.group(2)),
                 data=data(campos.get("fecha", "")), fase=fase_v, grupo=grupo,
                 pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                 local=", ".join(x for x in (estadio, cidade) if x) or None, nota=nota,
                 gols_texto=f"{', '.join(gl)}; {', '.join(gv)}" if gl or gv else "",
                 texto=f"wiki-es_{chave}:{ini}")
        j.estadio, j.cidade, j.publico = estadio or None, cidade or None, int(publico) if publico else None
        saida.append(j)
    return saida


def gols_ficha(arquivo: Path) -> tuple[list[str], list[str]]:
    """Gols da {{Ficha partido de fútbol}}: "MIN GOLES LOCAL = {{gol|35}}<br />{{gol|90}}" e "GOLES LOCAL = Gustavo
    Canales<br />Óscar Hernández" (um nome por minuto, na ordem); "{{p}}" depois do nome é pênalti."""
    t = sem_comentarios(arquivo.read_text(encoding="utf-8"))

    def campo(nome: str) -> str:
        m = re.search(rf"^\|[ \t]*{nome}[ \t]*=[ \t]*(.*)$", t, re.M)
        return m.group(1) if m else ""

    lados = []
    for lado in ("LOCAL", "VISITA"):
        mins = [re.findall(r"\{\{gol\|(\d{1,3}(?:\+\d{1,2})?)", p) for p in re.split(r"<br\s*/?>", campo(f"MIN GOLES {lado}"))]
        mins = [m[0] for m in mins if m]
        nomes = [p for p in re.split(r"<br\s*/?>", campo(f"GOLES {lado}")) if limpa(re.sub(r"\{\{[^{}]*\}\}", "", p))]
        assert len(mins) == len(nomes), (arquivo, lado, mins, nomes)
        lados.append([_gol(limpa(re.sub(r"\{\{[^{}]*\}\}", "", n)), mi, "pen" if re.search(r"\{\{p\}\}", n) else "")
                      for mi, n in zip(mins, nomes)])
    return lados[0], lados[1]


def gols_tabela(arquivo: Path) -> tuple[list[str], list[str]]:
    """Gols da tabela feita à mão (páginas de 2014 a 2023): depois da linha "!colspan=2|Goles", a 1ª célula da linha é a
    do clube da esquerda (o 1º do cabeçalho, o local) e a 2ª a do da direita, cada uma com uma tabela (ou vazia, sem gol);
    cada gol, uma linha com "{{gol}}", o minuto ("38'"), o nome e o placar parcial ("1–1"); "Penal.svg" na linha é gol de
    pênalti. Confere o lado pelo placar parcial (o k-ésimo gol da esquerda tem k no 1º número)."""
    ls = sem_comentarios(arquivo.read_text(encoding="utf-8")).splitlines()
    ini = next(i for i, l in enumerate(ls) if re.match(r"^!colspan=2(?: colspan=2)?\|Goles\s*$", l.strip()))
    tabelas: list[list[str]] = [[], []]
    parciais: list[list[tuple[int, int]]] = [[], []]
    col, dentro, linha = -1, False, []

    def fecha_linha():
        nonlocal linha
        txt = " || ".join(linha)
        linha = []
        if "{{gol}}" not in txt:
            return
        assert col in (0, 1), (arquivo, txt)
        cel = [c.strip() for c in re.split(r"\|\|", txt)]
        cel = [re.sub(r"^\s*(?:(?:width|align|style)\s*=\s*\"?[^|\"]*\"?\s*)+\|(?!\|)", "", c).strip() for c in cel]
        k = next(k for k, c in enumerate(cel) if re.fullmatch(r"\d{1,3}(?:\+\d{1,2})?'", c.strip()))
        nome = limpa(cel[k + 1])
        tabelas[col].append(_gol(nome, cel[k].rstrip("'"), "pen" if "Penal.svg" in txt else ""))
        if mp := re.fullmatch(r"(\d+)\s*[-–]\s*(\d+)", limpa(cel[-1])):
            parciais[col].append((int(mp.group(1)), int(mp.group(2))))

    for l in ls[ini + 1:]:
        s = l.strip()
        if s.startswith("!colspan"):
            break
        if not dentro and s.startswith("|-") and col >= 1:
            break
        if not dentro and s.startswith("|") and not s.startswith("|-") and not s.startswith("|}"):
            col += 1   # célula de fora: "|width=50%|" ou "|"
            continue
        if s.startswith("{|"):
            dentro = True
            continue
        if not dentro:
            continue
        if s.startswith("|}"):
            fecha_linha()
            dentro = False
            continue
        if s.startswith("|-"):
            fecha_linha()
            continue
        if s.startswith("|"):
            linha.append(s[1:])
    for lado, ps in enumerate(parciais):   # o placar parcial confirma o lado
        assert [p[lado] for p in ps] == list(range(1, len(ps) + 1)), (arquivo, lado, ps)
    return tabelas[0], tabelas[1]
