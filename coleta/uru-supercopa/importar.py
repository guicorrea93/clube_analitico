"""Supercopa Uruguaya (Supercopa AUF), 2018-2026 (uru-supercopa). Fase 4 do plano único, letra b; escopo aprovado pelo
Guilherme em 23/12/2026: só a Supercopa (a Copa de la Liga AUF 2026 fica fora: a RSSSF e a Wikipédia em espanhol a tratam
como amistoso de verão; o Torneo Intermedio continua como fase da uru-1, onde os pontos contam para a Tabla Anual).

Jogo único, em janeiro ou fevereiro (a de 2021, em maio, pela pandemia), entre o campeão uruguaio da temporada anterior e o
campeão do Torneo Intermedio; quando o mesmo clube ganha os dois, entra o vice do Intermedio (2021, 2023, 2024); em 2022,
sem Intermedio em 2021, entrou o campeão do Apertura (Plaza Colonia).

Fontes:
- 2019-2026: RSSSF, seção da Supercopa na página do ANO ANTERIOR (data/coleta/uru-1/rsssf/uru2018 ... uru2025, só leitura;
  a RSSSF põe cada Supercopa na temporada que a classificou, com títulos errados ou repetidos: "Supercopa 2018" para o jogo
  de 2019, "Supercopa AUF 2020" para os de 2020 e de 2021). A edição tem o ano do troféu (AUF e Wikipédia); o jogo, a data
  em que foi jogado (sempre no ano do troféu).
- 2018: a RSSSF não tem o jogo (a uru2017 só diz que o Nacional se classificou para a "Súper Copa Uruguaya 2018 on Jan 29,
  2018"); vem da página da edição na Wikipédia em espanhol (data/coleta/uru-supercopa/wikipedia/es_2018.txt, modelo
  {{Partido}}) pelo caminho extras: Nacional 1-3 Peñarol, 26/01/2018 (marcado para 28/01 e antecipado pela estreia do
  Nacional na Libertadores).
- Campeões conferidos com o palmarés da Wikipédia em espanhol ("Supercopa Uruguaya", es_supercopa.txt); as páginas de cada
  edição (es_2019.txt ... es_2026.txt) ficam guardadas para a conferência das datas e placares.

O importador é o comum das copas (coleta/comum-sulamerica/copa_rsssf.py); os clubes são os do uru-1 (clubes_uru.py).

Uso: python coleta/uru-supercopa/importar.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "uru-1"))
import autores  # noqa: E402  (o do uru-1)
import rsssf_sul  # noqa: E402
from clubes_uru import CLUBES, clube  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402
from ler_rsssf import linhas  # noqa: E402  (o do uru-1: páginas em data/coleta/uru-1/rsssf)

SLUG = "uru-supercopa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
WIKI = RAIZ / "data" / "coleta" / SLUG / "wikipedia"
FIN = "Final"
FASES = [(r"^Final:?$", FIN)]


def _trecho(pagina: str, titulo: str) -> tuple[str, int, int]:
    """(página, linha do título da Supercopa, fim do trecho): do título (o último da página com esse texto: o primeiro é o
    índice do topo) até a linha do jogo, inclusive. Os autores dos gols, na linha seguinte, o importador comum lê da página
    inteira; a escalação e a lista dos pênaltis, depois, ficam de fora."""
    ls = linhas(pagina)
    ini = [i for i, l in enumerate(ls) if l.strip() == titulo][-1]
    jogo = next(i for i in range(ini + 1, min(ini + 15, len(ls))) if rsssf_sul._jogo(ls[i]))
    return pagina, ini, jogo + 1


def _wiki_2018() -> list:
    """Supercopa 2018 (Nacional 1-3 Peñarol, 26/01/2018, Estadio Centenario): da página da edição na Wikipédia em espanhol
    (modelo {{Partido}}); mandante o Nacional, como a ficha. A RSSSF não tem o jogo."""
    t = (WIKI / "es_2018.txt").read_text(encoding="utf-8")
    bloco = t[t.index("{{Partido"):]
    campo = lambda c: re.search(rf"^\|{c}\s*=\s*(.*)$", bloco, re.M).group(1)
    limpa = lambda s: re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1",
                             re.sub(r"\[\[(?:File|Archivo):[^\]]*\]\]|'''", "", s)).strip()
    gm, gv = map(int, re.match(r"(\d+):(\d+)", limpa(campo("resultado"))).groups())

    def gols(c: str) -> str:   # "[[Tabaré Viudez]] {{gol|71}}" e "{{penalti|39}} [[Cristian Rodríguez]]" -> "Nome 71"
        out = []
        for parte in re.split(r"<br\s*/?>", campo(c)):
            m = re.search(r"\{\{(gol|penalti)\|(\d+(?:\+\d+)?)\}\}", parte)
            nome = limpa(re.sub(r"\{\{[^}]*\}\}", "", parte))
            if m and nome:
                out.append(f"{nome} {m.group(2)}{'pen' if m.group(1) == 'penalti' else ''}")
        return ", ".join(out)
    data = re.match(r"(\d{1,2}) de enero de (\d{4})", campo("fecha"))
    j = rsssf_sul.Jogo(0, limpa(campo("local")), limpa(campo("visita")), gm, gv,
                       data=f"{data.group(2)}-01-{int(data.group(1)):02d}", fase=FIN,
                       local=f"{limpa(campo('estadio'))}, {limpa(campo('ciudad'))}",
                       gols_texto=f"{gols('goleslocal')}; {gols('golesvisita')}", texto="wiki-es_2018:0")
    return [j]


def _ed(temporada: str, pagina: str, titulo: str, obs: str, **kw) -> EdicaoCopa:
    ano = int(temporada)
    return EdicaoCopa(temporada, ano, ano, f"Supercopa Uruguaya {temporada}", [_trecho(pagina, titulo)], fase_padrao=FIN,
                      anos_leitura=(ano, ano), obs=obs, **kw)


_MANDO = ("mandante como a RSSSF; a ficha da Wikipédia em espanhol põe {} como local (campo neutro, sem mando de fato)")
EDICOES = [
    EdicaoCopa("2018", 2018, 2018, "Supercopa Uruguaya 2018", [], fase_padrao=FIN, extras=_wiki_2018,
               obs="1ª edição; Peñarol (campeão uruguaio 2017) x Nacional (campeão do Intermedio 2017); da Wikipédia em "
                   "espanhol (a RSSSF não tem o jogo: a uru2017 só diz que a partida estava marcada para 29/01/2018): "
                   "Nacional 1-3 Peñarol em 26/01/2018 no Estadio Centenario (marcado para 28/01 e antecipado pela "
                   "estreia do Nacional na Libertadores; 22.900 pessoas)"),
    _ed("2019", "uru2018", "Supercopa 2018",
        "Peñarol (campeão uruguaio 2018) x Nacional (campeão do Intermedio 2018); jogada em 03/02/2019 no Estadio "
        "Centenario; na RSSSF, na página de 2018 com o título \"Supercopa 2018\"; Nacional nos pênaltis (4-3), como a "
        "Wikipédia"),
    _ed("2020", "uru2019", "Supercopa AUF 2020",
        "Nacional (campeão uruguaio 2019) x Liverpool (campeão do Intermedio 2019); jogada em 01/02/2020 em Maldonado "
        "(Estadio Domingo Burgueño Miguel); Liverpool 4-2 na prorrogação; na RSSSF, na página de 2019; "
        + _MANDO.format("o Liverpool")),
    _ed("2021", "uru2020", "Supercopa AUF 2020",
        "Nacional (campeão uruguaio e do Intermedio 2020) x Montevideo Wanderers (vice do Intermedio); adiada pela "
        "pandemia e jogada em 02/05/2021 no Estadio Centenario; na RSSSF, na página de 2020 com o título repetido "
        "\"Supercopa AUF 2020\""),
    _ed("2022", "uru2021", "Supercopa AUF 2021",
        "Peñarol (campeão uruguaio 2021) x Plaza Colonia (campeão do Apertura 2021: não houve Intermedio em 2021); jogada "
        "em 30/01/2022 em Maldonado; Peñarol 1-0 na prorrogação (gol contra no 120+4); na RSSSF, na página de 2021"),
    _ed("2023", "uru2022", "Supercopa AUF 2022",
        "Nacional (campeão uruguaio e do Intermedio 2022) x Liverpool (vice do Intermedio, pela Wikipédia; a nota da RSSSF "
        "chama o Liverpool de campeão do Intermedio, o que não confere: o Intermedio 2022 foi do Nacional); jogada em "
        "29/01/2023 no Estadio Centenario; na RSSSF, na página de 2022"),
    _ed("2024", "uru2023", "Supercopa AUF 2023",
        "Liverpool (campeão uruguaio e do Intermedio 2023) x Defensor Sporting (vice do Intermedio); jogada em 31/01/2024 "
        "no Parque Viera; na RSSSF, na página de 2023"),
    _ed("2025", "uru2024", "Supercopa AUF 2024",
        "Peñarol (campeão uruguaio 2024) x Nacional (campeão do Intermedio 2024); jogada em 26/01/2025 no Estadio "
        "Centenario; na RSSSF, na página de 2024, sem os autores dos gols: vêm da página da edição na Wikipédia em "
        "espanhol (Nicolás López 39 de pênalti e Jeremía Recoba 44 para o Nacional, Diego García 71 para o Peñarol; a "
        "Wikipédia em inglês dá os mesmos); " + _MANDO.format("o Nacional")),
    _ed("2026", "uru2025", "Supercopa AUF 2025",
        "Nacional (campeão uruguaio 2025) x Peñarol (campeão do Intermedio 2025); jogada em 01/02/2026 no Estadio "
        "Centenario; 0-0 com prorrogação, Peñarol nos pênaltis (4-2), como a Wikipédia; na RSSSF, na página de 2025; " +
        _MANDO.format("o Peñarol")),
]

COMPETICAO = {
    "slug": SLUG, "nome": "Supercopa Uruguaya", "nome_curto": "Supercopa Uruguaya", "tipo": "copa", "nivel": None,
    "pais": "URU", "pais_nome": "Uruguai", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Supercopa Uruguaya",
    "menu_painel": "Uruguai · Supercopa", "do_painel": "da Supercopa Uruguaya", "o_painel": "a Supercopa Uruguaya",
    "observacao": "Supercopa da AUF desde 2018: jogo único, antes da temporada, entre o campeão uruguaio da temporada anterior "
                  "e o campeão do Torneo Intermedio (o vice do Intermedio quando o mesmo clube ganhou os dois; em 2022, sem "
                  "Intermedio, o campeão do Apertura). A edição tem o ano do troféu (AUF e Wikipédia); a RSSSF põe cada "
                  "jogo na página da temporada anterior. A de 2018 vem da Wikipédia em espanhol (a RSSSF não tem o jogo). "
                  "A Copa de la Liga AUF 2026 (amistoso de verão) não entra."}

# Wikipédia em espanhol, "Supercopa Uruguaya" (Títulos por año)
CAMPEOES_WIKI = {"2018": "Peñarol", "2019": "Nacional", "2020": "Liverpool", "2021": "Nacional", "2022": "Peñarol",
                 "2023": "Liverpool", "2024": "Liverpool", "2025": "Nacional", "2026": "Peñarol"}


def _gols_wiki_2025() -> str:
    """URUSC-002 (revisão de 23/12/2026): os autores da Supercopa 2025 (Peñarol 1-2 Nacional), que a RSSSF (uru2024) não
    dá, pela página da edição na Wikipédia em espanhol (es_2025.txt, modelo {{Partido}} em maiúsculas: "GOLES LOCAL" e "MIN
    GOLES LOCAL"); a Wikipédia em inglês ("2025 Supercopa Uruguaya") dá os mesmos três (revisão). Local da ficha = o
    Nacional (o visitante da RSSSF). Saída no formato da RSSSF, mandante da RSSSF primeiro: "Diego García 71; Nicolás
    López 39pen, Jeremía Recoba 44"."""
    t = (WIKI / "es_2025.txt").read_text(encoding="utf-8")
    campo = lambda c: re.search(rf"^\|\s*{c}\s*=\s*(.*)$", t, re.M).group(1)
    limpa = lambda s: re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s).strip()

    def lado(lado_: str) -> str:
        nomes = [limpa(x) for x in re.split(r"<br\s*/?>", campo(f"GOLES {lado_}"))]
        mins = re.findall(r"\{\{(gol|penalti)\|(\d+)\}\}", campo(f"MIN GOLES {lado_}"))
        assert len(nomes) == len(mins), (lado_, nomes, mins)
        return ", ".join(f"{n} {m}{'pen' if k == 'penalti' else ''}" for n, (k, m) in zip(nomes, mins))
    return f"{lado('VISITA')}; {lado('LOCAL')}"


def _linhas(pagina: str) -> tuple[str, ...]:
    """As linhas da página; na uru2024, os autores da Wikipédia (URUSC-002) entram na linha vazia logo abaixo do jogo, onde
    o importador comum procura os autores (copa_rsssf._autores_inteiros). A fonte dos gols vira "Wikipédia (es)" no fim
    (abaixo)."""
    ls = linhas(pagina)
    if pagina != "uru2024":
        return ls
    k = next(i for i, l in enumerate(ls) if re.match(r"^Peñarol\s+1-2 Nacional\s*$", l))
    assert not ls[k + 1].strip(), ls[k + 1]
    return ls[:k + 1] + (f"   [{_gols_wiki_2025()}]",) + ls[k + 2:]


COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=_linhas, clube=clube, clubes=CLUBES,
            autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesu/{pagina}.html")


def _fonte_gols_2025() -> None:
    """Os gols de 2025 vêm da Wikipédia em espanhol, não da RSSSF: a coluna fonte do gols.csv diz isso (o importador comum
    põe a fonte do jogo)."""
    import csv
    arq = RAIZ / "data" / "coleta" / SLUG / "pacote" / "gols.csv"
    with open(arq, encoding="utf-8", newline="") as f:
        ls = list(csv.reader(f))
    n = 0
    for r in ls[1:]:
        if r[0] == "2025-0001":
            assert r[-1] == "RSSSF", r
            r[-1] = "Wikipédia (es)"
            n += 1
    assert n == 3, n
    with open(arq, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(ls)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
    _fonte_gols_2025()
