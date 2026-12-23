"""Supercopa Paraguay (par-supercopa): jogo único da APF entre o campeão da Primera División com mais pontos na tabela
acumulada e o campeão da Copa Paraguay, desde 2021 (fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em
23/12/2026). Edições 2021 a 2025; a de 2026 (Olimpia x Sol de América, marcada para janeiro de 2027) fica fora até ser jogada.

Fonte: só a Wikipédia em espanhol. A RSSSF não tem a Supercopa (nem seção nas páginas para2021 a para2026, nem página
própria) e a ESPN não tem os jogos. As páginas ficam em data/coleta/par-supercopa/wikipedia/ (baixar_wikipedia.py): a de
cada edição dá o jogo (modelo {{Partidos}}: mandante como a página põe, placar, autores; a data vem da ficha da edição) e
a página-mãe ("Supercopa de Paraguay") dá o palmarés para a conferência dos campeões. Os jogos entram pelo `extras` do
importador comum das copas (coleta/comum-sulamerica/copa_rsssf.py), como o Trofeo de Campeones 2026 da Argentina.

A edição tem o ano do troféu; o jogo, a data em que foi jogado (as de 2022 e 2024 foram jogadas em janeiro do ano
seguinte). A de 2023 não teve jogo: o Libertad ganhou Apertura, Clausura e Copa Paraguay e levou o título direto
(campeao_fonte, sem vice). Clubes: os da par-copa (que inclui os da par-1); nenhum clube novo.

Depois do importador comum, três ajustes no próprio pacote (o importador comum supõe a RSSSF): a fonte dos gols
(gols.csv) e da edição 2023 sem jogos (edicoes.csv) passa a "Wikipédia (es)", e a conferência diz "Wikipédia: final".

Uso: python coleta/par-supercopa/importar.py
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "par-copa"))
sys.path.insert(1, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(2, str(AQUI.parent / "par-1"))
import autores  # noqa: E402  (o do par-1)
import rsssf_sul  # noqa: E402
from clubes_copa import CLUBES, clube  # noqa: E402  (os da par-copa, com os da par-1)
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

SLUG = "par-supercopa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
PACOTE = RAIZ / "data" / "coleta" / SLUG / "pacote"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
FIN = "Final"
FASES = [(r"^Final:?$", FIN)]
WIKI_FONTE = "Wikipédia (es)"

_MESES = {m: k for k, m in enumerate(("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                      "octubre", "noviembre", "diciembre"), 1)}


def _limpa(s: str) -> str:
    """Tira links ([[Club Olimpia|Olimpia]] -> Olimpia), negrito e espaços."""
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s.replace("'''", ""))
    return re.sub(r"\s+", " ", s).strip()


def _campo(bloco: str, nome: str) -> str:
    m = re.search(rf"^\|\s*{nome}\s*=(.*)$", bloco, re.M)
    return m.group(1).strip() if m else ""


def _data(texto: str) -> str | None:
    """"12 de diciembre de 2021" ou "{{fecha|22|1|2025}}" -> "AAAA-MM-DD"."""
    if m := re.search(r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})\}\}", texto):
        d, mes, a = map(int, m.groups())
    elif m := re.search(r"(\d{1,2}) de ([a-z]+) de (\d{4})", texto):
        d, mes, a = int(m.group(1)), _MESES[m.group(2)], int(m.group(3))
    else:
        return None
    return f"{a:04d}-{mes:02d}-{d:02d}"


def _gols(campo: str, contra_ok: bool = True) -> list[str]:
    """Autores de um lado do {{Partidos}} no formato que o autores.py do par-1 lê: "Nome 15", "Nome 24, 71",
    "Nome 79pen", "Nome 53og", "Nome 90+3". O gol contra vem do lado de quem ganhou o gol (como a Wikipédia põe)."""
    saida = []
    for item in re.split(r"<br\s*/?>", campo):
        item = item.strip()
        if not item:
            continue
        partes = []
        for tipo, args in re.findall(r"\{\{(gol|penalti|autogol)\|([^}]*)\}\}", item):
            for mn in [a.strip() for a in args.split("|") if a.strip()]:
                if not re.fullmatch(r"\d{1,3}(\+\d{1,2})?", mn):
                    raise ValueError(f"minuto estranho: {item!r}")
                partes.append(mn + {"gol": "", "penalti": "pen", "autogol": "og"}[tipo])
        nome = _limpa(re.sub(r"\{\{[^}]*\}\}", "", item))
        nome = re.sub(r"^y\s+", "", nome).strip()   # "y Ignacio Aliseda" (2025)
        if not nome or not partes:
            raise ValueError(f"gol sem autor ou sem minuto: {item!r}")
        saida.append(f"{nome} {', '.join(partes)}")
    return saida


INFO: dict[str, tuple[str, str, str, str]] = {}   # temporada -> (hora, estádio, cidade, público) da página, para o pacote


def jogo_wiki(ano: int) -> rsssf_sul.Jogo:
    """O jogo da Supercopa Paraguay <ano> pela página da edição (data/coleta/par-supercopa/wikipedia/es_supercopa_<ano>.txt).
    Data: a da ficha da edição (o {{Partidos}} às vezes só traz o dia), conferida com o dia do {{Partidos}} e com a linha da
    ficha do jogo; hora e estádio do {{Partidos}}; público da linha da ficha do jogo ("— 33.570 Espectadores")."""
    t = (WIKI / f"es_supercopa_{ano}.txt").read_text(encoding="utf-8")
    ficha = t[:t.index("\n}}")]   # a ficha da edição (no topo da página)
    data = _data(_campo(ficha, "fecha"))
    ini = t.index("{{Partidos")
    bloco = t[ini:t.index("\n}}", ini)]
    m = re.match(r"(\d+):(\d+)", _limpa(_campo(bloco, "resultado")))
    if not m or not data:
        raise ValueError(f"{ano}: placar ou data não lidos")
    gm, gv = int(m.group(1)), int(m.group(2))
    if re.search(r"pen", _campo(bloco, "resultado"), re.I) or _campo(bloco, "penaltis"):
        raise ValueError(f"{ano}: pênaltis no resultado (não previsto)")
    dia_p = re.search(r"(\d{1,2})", re.sub(r"\{\{fecha\|", "", _campo(bloco, "fecha")))
    if not dia_p or int(dia_p.group(1)) != int(data[8:]):
        raise ValueError(f"{ano}: o dia do {{{{Partidos}}}} não bate com a ficha ({data})")
    linha_ficha = re.search(r"^\|colspan=2\|(.*Final de la Supercopa Paraguay.*)$", t, re.M).group(1)
    if _data(linha_ficha) != data:
        raise ValueError(f"{ano}: a ficha do jogo dá outra data ({linha_ficha[:40]!r})")
    hora = re.search(r"(\d{1,2}:\d{2})", _campo(bloco, "hora") or _campo(bloco, "fecha"))
    estadio, cidade = _limpa(_campo(bloco, "estadio")), _limpa(_campo(bloco, "ciudad"))
    publico = re.search(r"—\s*([\d.]+)\s*Espectadores", linha_ficha)
    lm, lv = _gols(_campo(bloco, "goleslocal")), _gols(_campo(bloco, "golesvisita"))
    nota = "campo neutro"
    INFO[str(ano)] = (hora.group(1) if hora else "", estadio, cidade, re.sub(r"\D", "", publico.group(1)) if publico else "")
    return rsssf_sul.Jogo(0, _limpa(_campo(bloco, "local")), _limpa(_campo(bloco, "visita")), gm, gv, data=data, fase=FIN,
                          local=f"{estadio}, {cidade}", nota=nota, gols_texto=f"{', '.join(lm)}; {', '.join(lv)}",
                          texto=f"wiki-es_supercopa_{ano}:{t[:ini].count(chr(10)) + 1}")   # linha do {{Partidos}}


_WIKI = "do jogo único na Wikipédia em espanhol (a RSSSF não tem a Supercopa)"
EDICOES = [
    EdicaoCopa("2021", 2021, 2021, "Supercopa Paraguay 2021", [], fase_padrao=FIN, extras=lambda: [jogo_wiki(2021)],
               obs="1ª edição: Olimpia (campeão da Copa Paraguay 2021) x Cerro Porteño (campeão com mais pontos na tabela "
                   "acumulada de 2021), 12/12/2021 no Defensores del Chaco; dados " + _WIKI + "; único com público (33.570)"),
    EdicaoCopa("2022", 2022, 2023, "Supercopa Paraguay 2022", [], fase_padrao=FIN, anos_leitura=(2023, 2023),
               extras=lambda: [jogo_wiki(2022)],
               obs="jogada em janeiro de 2023 (25/01): Sportivo Ameliano (campeão da Copa Paraguay 2022) x Olimpia (tabela "
                   "acumulada); dados " + _WIKI),
    EdicaoCopa("2023", 2023, 2023, "Supercopa Paraguay 2023", [], fase_padrao=FIN, campeao_fonte="Libertad",
               obs="sem jogo: o Libertad ganhou o Apertura, o Clausura e a Copa Paraguay de 2023 e levou o título sem "
                   "jogar (Wikipédia em espanhol; ABC Color, 05/12/2023); campeão pela fonte, sem vice"),
    EdicaoCopa("2024", 2024, 2025, "Supercopa Paraguay 2024", [], fase_padrao=FIN, anos_leitura=(2025, 2025),
               extras=lambda: [jogo_wiki(2024)],
               obs="jogada em janeiro de 2025 (22/01): Libertad (campeão da Copa Paraguay 2024) x Olimpia (tabela "
                   "acumulada); dados " + _WIKI),
    EdicaoCopa("2025", 2025, 2025, "Supercopa Paraguay 2025", [], fase_padrao=FIN, extras=lambda: [jogo_wiki(2025)],
               obs="06/12/2025: Cerro Porteño (tabela acumulada) x General Caballero JLM (campeão da Copa Paraguay 2025, o "
                   "1º clube do interior na Supercopa); dados " + _WIKI),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Supercopa Paraguay", "nome_curto": "Supercopa Paraguay", "tipo": "copa", "nivel": None,
    "pais": "PAR", "pais_nome": "Paraguai", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Supercopa Paraguay",
    "menu_painel": "Paraguai · Supercopa Paraguay", "do_painel": "da Supercopa Paraguay", "o_painel": "a Supercopa Paraguay",
    "observacao": "Jogo único da APF, em campo neutro (Defensores del Chaco), entre o campeão da Primera División com mais "
                  "pontos na tabela acumulada e o campeão da Copa Paraguay, desde 2021 (a de 2020 não houve: a Copa Paraguay "
                  "foi cancelada). Em 2023 o Libertad ganhou tudo e levou o título sem jogo. Fonte: só a Wikipédia em "
                  "espanhol (a RSSSF não tem a Supercopa). A edição de 2026 (Olimpia x Sol de América, janeiro de 2027) "
                  "entra quando for jogada."}

# Wikipédia em espanhol, "Supercopa de Paraguay" (tabela das finais e palmarés)
CAMPEOES_WIKI = {"2021": "Olimpia", "2022": "Sportivo Ameliano", "2023": "Libertad", "2024": "Libertad", "2025": "Cerro Porteño"}

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=lambda pagina: (), clube=clube,
            clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI,
            fonte_pagina="https://es.wikipedia.org/wiki/{pagina}")


def _conferir_palmares() -> None:
    """Os campeões de CAMPEOES_WIKI têm de ser os da tabela das finais da página-mãe (o campeão vem em negrito)."""
    t = (WIKI / "es_supercopa.txt").read_text(encoding="utf-8")
    for temp, esperado in CAMPEOES_WIKI.items():
        m = re.search(rf"\[\[Supercopa Paraguay {temp}\|{temp}\]\][^\n]*'''\[\[[^\]|]*\|([^\]]*)\]\]'''", t)
        if not m or m.group(1) != esperado:
            raise SystemExit(f"palmarés da Wikipédia: {temp} = {m and m.group(1)!r}, esperado {esperado!r}")


def _reescrever(arq: str, troca) -> None:
    caminho = PACOTE / arq
    with open(caminho, encoding="utf-8", newline="") as f:
        linhas = list(csv.reader(f))
    linhas = [linhas[0]] + [troca(l, linhas[0]) for l in linhas[1:]]
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(linhas)


def _ajustes() -> None:
    """O importador comum supõe a RSSSF (e a ESPN para hora, estádio e público); aqui toda a fonte é a Wikipédia em
    espanhol: acerta o rótulo da fonte nos gols, artilheiros, clubes, edição e classificação de 2023 e na conferência, e
    põe nas colunas próprias da partida a hora, o estádio, a cidade e o público que a página da edição dá."""
    def partidas(l, cab):
        hora, estadio, cidade, publico = INFO[l[cab.index("temporada")]]
        for col, v in (("hora", hora), ("estadio", estadio), ("cidade", cidade), ("publico", publico)):
            l[cab.index(col)] = v
        return l

    def gols(l, cab):
        l[cab.index("fonte")] = WIKI_FONTE
        return l

    def artilheiros(l, cab):
        l[cab.index("fonte")] = "contagem dos gols com autor (Wikipédia es)"
        return l

    def clubes(l, cab):
        # "rsssf:Libertad:2024|wikipedia:Libertad:2023" -> "wikipedia:Libertad:2023-2024" (o nome é o da página)
        anos: dict[str, list[int]] = {}
        for parte in l[cab.index("nomes_fonte")].split("|"):
            _, nome, faixa = parte.split(":")
            a, b = (faixa.split("-") + [faixa])[:2]
            anos.setdefault(nome, []).extend((int(a), int(b)))
        l[cab.index("nomes_fonte")] = "|".join(f"wikipedia:{n}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "")
                                               for n, a in sorted(anos.items()))
        return l

    def edicoes(l, cab):
        if l[cab.index("temporada")] == "2023":
            l[cab.index("fontes")] = WIKI_FONTE
        return l

    def classificacao(l, cab):
        if l[cab.index("temporada")] == "2023":
            l[cab.index("fonte")] = "Wikipédia (es): título sem jogo"
        return l

    def conferencia(l, cab):
        k = cab.index("observacao")
        l[k] = l[k].replace("(RSSSF: final;", "(página da edição na Wikipédia: final;" if l[cab.index("jogos")] != "0" else
                            "(página da edição na Wikipédia: título sem jogo;").replace("; Wikipédia:", "; palmarés da Wikipédia:")
        return l

    for arq, f in (("partidas.csv", partidas), ("gols.csv", gols), ("artilheiros.csv", artilheiros), ("clubes.csv", clubes),
                   ("edicoes.csv", edicoes), ("classificacao_final.csv", classificacao), ("conferencia.csv", conferencia)):
        _reescrever(arq, f)
    rel = RELATORIO.read_text(encoding="utf-8")
    rel += ("\n**Fonte desta competição:** só a Wikipédia em espanhol (página de cada edição e a página-mãe "
            "\"Supercopa de Paraguay\", em data/coleta/par-supercopa/wikipedia/). Por isso, ao contrário da regra acima, a "
            "hora, o estádio e a cidade de cada jogo vêm da página da edição (e o público, só em 2021: 33.570; nas outras "
            "a página deixa vazio). O importador comum rotula a fonte como RSSSF nos gols, artilheiros e clubes: o "
            "coleta/par-supercopa/importar.py acerta para a Wikipédia depois. A RSSSF (para2021 a para2026) e a ESPN não "
            "têm estes jogos; não há terceira fonte de jogos conferida.\n")
    RELATORIO.write_text(rel, encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    _conferir_palmares()
    importar(COPA, RELATORIO)
    _ajustes()
