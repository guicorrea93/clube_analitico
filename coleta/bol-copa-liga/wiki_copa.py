"""Jogos da Copa de la División Profesional pela Wikipédia em espanhol (data/coleta/bol-copa-liga/wikipedia/es_<ano>.txt):

- 2026 ("Copa de la División Profesional 2026"): é a fonte dos 78 jogos do pacote (EdicaoCopa.extras), porque a página da
  RSSSF de 2026 (cópia de 23/12/2026 em data/coleta/bol-copa-liga/rsssf/bol2026.html, atualizada em 19/12/2026) só tem 10
  dos 64 jogos da fase de grupos;
- 2023 ("Copa de la División Profesional 2023") e 2025 ("Copa Bolivia 2025"): 2ª fonte, só para a conferência
  (coleta/bol-copa-liga/conferir.py); os jogos do pacote são os da RSSSF.

Como a página é lida:
- fase de grupos: as tabelas "Fixture" por fecha (wikitable com as colunas [Serie,] Local, Resultado, Visitante, Estadio,
  Fecha, Hora, com rowspan; em 2023 uma tabela por fecha com um cabeçalho "Serie A/B/C" por grupo);
- mata-mata: os modelos {{Partido}} das seções "Repechaje", "Cuartos de final", "Semifinales" e "Final" (com os autores dos
  gols e os pênaltis, "resultado penalti").

Devolve rsssf_sul.Jogo (texto "wiki-es_<ano>:<linha>"). O estádio e a cidade ficam nos atributos estadio e cidade (que o
importador comum grava nos jogos do extras), com um nome por estádio (BOLCL-003, 23/12/2026: as tabelas Fixture dão o nome
curto e nenhuma cidade, os {{Partido}} o nome com "Estadio" e a cidade; a cidade, pela tabela de equipes da página); o
local cru fica em local e a hora em hora_wiki.

Uso direto: python coleta/bol-copa-liga/wiki_copa.py [ano]   (lista os jogos lidos; sem ano, 2026)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import rsssf_sul  # noqa: E402

PASTA = RAIZ / "data" / "coleta" / "bol-copa-liga" / "wikipedia"
MESES = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
         "septiembre": 9, "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12}
GRU, REP, QUA, SEM, FIN = "Fase de grupos", "Repescagem", "Quartas de final", "Semifinal", "Final"
SECOES_MATA = {"Repechaje": REP, "Cuartos de final": QUA, "Semifinales": SEM, "Final": FIN}


def _limpa(s: str) -> str:
    """Wikitexto de uma célula -> texto: sem negrito, links pelo texto mostrado, sem etiquetas e sem notas."""
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s)
    s = re.sub(r"\{\{[Nn]ota al pie[^}]*\}\}|\{\{efn[^}]*\}\}", "", s)
    s = re.sub(r"'''?", "", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.strip()


def _data(s: str, ano: int) -> str | None:
    m = re.search(r"(\d{1,2})\s+de\s+([a-záéíóú]+)", s.lower())
    if not m or m.group(2) not in MESES:
        return None
    return f"{ano}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"


def _placar(s: str) -> tuple[int, int] | None:
    m = re.search(r"(\d{1,2})\s*[–-]\s*(\d{1,2})", _limpa(s))
    return (int(m.group(1)), int(m.group(2))) if m else None


def _celula(bruta: str) -> tuple[int, str]:
    """"rowspan=3|18 de agosto" -> (3, "18 de agosto"); "bgcolor=#D0E7FF|'''Aurora'''" -> (1, "Aurora")."""
    rs = 1
    # atributos antes de um "|" único (não o "|" de dentro de um link [[a|b]])
    m = re.match(r"^((?:\s*[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^|\[\]\"]*?))+)\s*\|(?!\|)(.*)$", bruta)
    if m and "[[" not in m.group(1):
        if mr := re.search(r"rowspan\s*=\s*\"?(\d+)", m.group(1)):
            rs = int(mr.group(1))
        bruta = m.group(2)
    return rs, _limpa(bruta)


def jogos_grupos(ls: list[str], ano: int) -> list[rsssf_sul.Jogo]:
    ini = next(i for i, l in enumerate(ls) if re.match(r"^==+ ?Fixture ?==+\s*$", l.strip()))
    fim = next(i for i in range(ini, len(ls)) if ls[i].startswith("=== Tabla de resultados cruzados"))
    saida, fecha, serie_cab = [], None, None
    pend: dict[int, list] = {}   # coluna -> [valor, linhas que faltam]
    linha_ini, celulas = None, []
    cab: list[str] = []          # colunas da tabela, pelo cabeçalho (nem toda fecha tem a coluna Serie)
    em_cab = False

    def fecha_linha() -> None:
        nonlocal celulas, linha_ini
        if len(celulas) == 1 and re.match(r"(?i)equipo libre", celulas[0][1]):   # folga (2023: "Equipo libre: Palmaflor")
            celulas, linha_ini = [], None
            return
        vals, it = [], iter(celulas)
        for col in range(len(cab)):
            if pend.get(col) and pend[col][1] > 0:
                vals.append(pend[col][0])
                pend[col][1] -= 1
                continue
            try:
                rs, v = next(it)
            except StopIteration:
                vals.append(None)
                continue
            vals.append(v)
            if rs > 1:
                pend[col] = [v, rs - 1]
        assert next(it, None) is None, (linha_ini, "células a mais", celulas)
        v = dict(zip(cab, vals))
        p = _placar(v.get("Resultado") or "")
        assert p, (linha_ini, vals)
        j = rsssf_sul.Jogo(linha_ini, v.get("Local"), v.get("Visitante"), p[0], p[1], rodada=fecha,
                           data=_data(v.get("Fecha") or "", ano), fase=GRU, local=v.get("Estadio"),
                           texto=f"wiki-es_{ano}:{linha_ini}")
        j.serie_wiki = v.get("Serie") or serie_cab
        j.hora_wiki = v.get("Hora")
        saida.append(j)
        celulas, linha_ini = [], None

    for i in range(ini, fim):
        s = ls[i].strip()
        if m := re.match(r"^!\s*colspan=\"?\d+\"?[^|]*\|\s*Fecha (\d+)\s*$", s):
            fecha, pend, serie_cab = int(m.group(1)), {}, None
            continue
        if m := re.match(r"^!\s*colspan=\"?\d+\"?[^|]*\|\s*Serie ([A-D])\s*$", s):
            serie_cab, pend = m.group(1), {}
            continue
        if s.startswith("{|"):
            celulas, linha_ini, pend, cab, em_cab = [], None, {}, [], False
            continue
        if s.startswith("|-") or s.startswith("|}"):
            if celulas:
                fecha_linha()
            continue
        if s.startswith("!"):
            if "colspan" in s:
                continue
            if not em_cab:   # cabeçalho novo (em 2023 cada grupo repete o seu)
                cab, em_cab, pend = [], True, {}
            cab.append(_celula(s[1:])[1])
            continue
        if s.startswith("|"):
            if not cab:   # tabela sem cabeçalho (a das notas, "{{Listaref|group=n.}}")
                continue
            em_cab = False
            if linha_ini is None:
                linha_ini = i + 1   # linha da página (1 = a primeira)
            celulas.append(_celula(s[1:]))
    return saida


def _campo(bloco: str, nome: str) -> str:
    m = re.search(rf"^\|\s*{nome}\s*=(.*?)(?=^\||^\}}\}})", bloco, re.M | re.S)
    return m.group(1).strip() if m else ""


def _autores(campo: str) -> str:
    """"* [[Lázaro Crescencio|Crescencio]] {{gol|34}}" -> "Lázaro Crescencio 34" (o nome do artigo; "{{gol|6||20}}" = dois
    gols; "pen." vira "pen", como na RSSSF)."""
    partes = []
    for nome, gols in re.findall(r"(\[\[[^\]]+\]\]|[A-ZÀ-Ý][^\[\]{}*\n]*?)\s*\{\{gol\|([^}]*)\}\}", campo):
        n = re.sub(r"\s*\([^)]*\)$", "", re.sub(r"^\[\[([^\]|]*)(?:\|[^\]]*)?\]\]$", r"\1", nome.strip())).strip()
        mins = []
        for g in re.split(r"\|\|", gols):
            ps = g.split("|")
            if not ps[0].strip():
                continue
            suf = "pen" if len(ps) > 1 and ps[1].strip().startswith("pen") else \
                "og" if len(ps) > 1 and re.match(r"p\.?\s?p|e\.?c|en contra", ps[1].strip()) else ""
            mins.append(ps[0].strip() + suf)
        partes.append(f"{n} {', '.join(mins)}")
    return ", ".join(partes)


def jogos_mata(ls: list[str], ano: int) -> list[rsssf_sul.Jogo]:
    saida, fase = [], None
    texto = "\n".join(ls)
    pos_linha = [0]
    for l in ls:
        pos_linha.append(pos_linha[-1] + len(l) + 1)
    for m in re.finditer(r"^==+ ?(.+?) ?==+\s*$|^\{\{Partido\s*$(.*?)^\}\}", texto, re.M | re.S):
        if m.group(1) is not None:
            fase = SECOES_MATA.get(m.group(1).strip())
            continue
        if fase is None:
            continue
        bloco = m.group(2) + "\n}}"
        linha = next(k for k, p in enumerate(pos_linha) if p > m.start())   # linha da página (1 = a primeira)
        p = _placar(_campo(bloco, "resultado"))
        gl, gv = _autores(_campo(bloco, "goleslocal")), _autores(_campo(bloco, "golesvisita"))
        j = rsssf_sul.Jogo(linha, _limpa(_campo(bloco, "local")), _limpa(_campo(bloco, "visita")), p[0], p[1],
                           data=_data(_campo(bloco, "fecha"), ano), fase=fase,
                           local=", ".join(x for x in (_limpa(_campo(bloco, "estadio")), _limpa(_campo(bloco, "ciudad"))) if x),
                           gols_texto=f"{gl}; {gv}" if gl or gv else "", texto=f"wiki-es_{ano}:{linha}")
        if pm := _placar(_campo(bloco, "resultado penalti")):
            j.pen_m, j.pen_v = pm
        j.hora_wiki = _limpa(_campo(bloco, "hora"))
        saida.append(j)
    return saida


# estádio (o nome sem "Estadio", em minúsculas) -> (nome, cidade); a cidade e o estádio de cada clube, pela tabela de
# equipes da página de 2026 (o Carlos Villegas é o do San Antonio Bulo Bulo, em Entre Ríos)
_ESTADIOS = {
    "hernando siles": ("Estadio Hernando Siles", "La Paz"), "felix capriles": ("Estadio Félix Capriles", "Cochabamba"),
    "municipal de el alto": ("Estadio Municipal de El Alto", "El Alto"),
    "olimpico patria": ("Estadio Olímpico Patria", "Sucre"),
    "ramon aguilera costas": ("Estadio Ramón Aguilera Costas", "Santa Cruz de la Sierra"),
    "victor agustin ugarte": ("Estadio Víctor Agustín Ugarte", "Potosí"),
    "jesus bermudez": ("Estadio Jesús Bermúdez", "Oruro"), "gilberto parada": ("Estadio Gilberto Parada", "Montero"),
    "iv centenario": ("Estadio IV Centenario", "Tarija"), "dr carlos villegas": ("Estadio Dr. Carlos Villegas", "Entre Ríos"),
    "carlos villegas": ("Estadio Dr. Carlos Villegas", "Entre Ríos"),
}


def estadio_cidade(local: str | None) -> tuple[str | None, str | None]:
    """"Hernando Siles" -> ("Estadio Hernando Siles", "La Paz"); "Estadio Municipal, El Alto" -> ("Estadio Municipal de El
    Alto", "El Alto"); estádio fora da lista: como veio (nome, cidade do {{Partido}})."""
    if not local:
        return None, None
    nome, _, cidade = local.partition(", ")
    k = rsssf_sul.chave(re.sub(r"(?i)^estadio\s+", "", nome.strip())).replace(".", "").strip()
    if k == "municipal" and cidade == "El Alto":
        k = "municipal de el alto"
    return _ESTADIOS.get(k, (nome.strip() or None, cidade.strip() or None))


def jogos(ano: int = 2026) -> list[rsssf_sul.Jogo]:
    ls = (PASTA / f"es_{ano}.txt").read_text(encoding="utf-8").split("\n")
    js = jogos_grupos(ls, ano) + jogos_mata(ls, ano)
    for j in js:   # BOLCL-003
        j.estadio, j.cidade = estadio_cidade(j.local)
    return js


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ano_ = int(sys.argv[1]) if sys.argv[1:] else 2026
    js = jogos(ano_)
    for j in js:
        print(j.texto, j.fase, j.rodada, j.data, j.serie_wiki if hasattr(j, "serie_wiki") else "", j.mandante, j.gm, j.gv,
              j.visitante, j.pen_m, j.pen_v, "|", j.local, "|", j.gols_texto)
    print(len(js), "jogos")
