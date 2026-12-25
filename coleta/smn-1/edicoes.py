"""Edições da 1ª divisão de Saint-Martin (smn-1; o lado francês de São Martinho), uma por título, como na lista de campeões
da RSSSF (tabless/stmartinchamp.html, seção "Saint-Martin"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a liga
inteira, os 52 títulos de 1970/71 a 2024/25, mais 1970 (campeão desconhecido, "not known", com as tabelas dos dois grupos) e
2018/19 (abandonada, sem campeão):

- 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas e ficam de fora;
- depois de 2021/22 a temporada passa a ser por ano: a lista chama de "2023" a temporada de janeiro a abril de 2023 (o ogol
  chama de 2022/23) e de 2023/24 e 2024/25 as duas seguintes (a página de 2024/25 chama de "2025");
- ficam de fora a liga de Saint-Barthélemy (a outra ilha da coletividade, com campeonato próprio, que a lista traz na 2ª
  seção), a Division d'Excellence (2011/12 a 2013/14, com clubes de Saint-Martin, Sint Maarten e Saint-Barthélemy), a Ligue
  du Nord de 2008/09 (só o registro dos 17 clubes), as copas (Coupe de Saint-Martin, Coupe de Noël, Coupe des Îles du
  Nord/CCISM, Trophée des Clubs Champions, Coupe de France), a Rencontre des Champions 2023 (o campeão de Saint-Martin x o de
  Saint-Barthélemy), o torneio Saint-Martin/Sint Maarten de 2000/01 e a 2ª divisão;
- em 1999/00 o título saiu de um quadrangular final depois da 1ª fase; em 2014/15 de semifinais e final depois da fase
  regular; em 2015/16 do "SMFA Playoff" (grupos, semifinais e final) depois da fase regular (o 1º da fase regular foi o FC
  Marigot); em 2020/21 das semifinais e da final depois da fase regular;
- pontos: 3 por vitória, 2 pelo empate e 1 pela derrota em 1999/00 e 2000/01 ("3-2-1 point system", com pontos de bônus em
  2000/01); 4, 2 e 1 de 2008/09 em diante ("the point system in Saint-Martin is 4/win, 2/draw, 1/loss"; a tabela de 2008/09
  e a da 6ª rodada de 2009/10 fecham assim; a da 2ª rodada de 2009/10 ainda era 3-2-1). Nas edições só com o campeão a
  pontuação não é conhecida e fica em branco.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "smn-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

FIM_PADRAO = (r"^(list of champions|list of cup winners|About this document|\d{4}(/\d{2,4})?( \(.*\))?\.?$)")


@dataclass
class Edicao:
    temporada: str
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)
    wiki: str | None = None
    hist: str = ""
    ogol: int | None = None
    espn: tuple[str, str] | None = None
    espn_fases: list[tuple[str, str]] = field(default_factory=list)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    parcial: tuple[str, int, int] | None = None
    incompleta: str = ""
    sem_campeao: str = ""
    liga: str = ""
    pontos_fora: str = ""
    torneios: bool = False
    pts_vitoria: int | None = None   # None: pontuação não conhecida (só o campeão)
    pts_empate: int | None = None
    pts_derrota: int | None = None

    @property
    def pontos_vitoria(self) -> int | None:
        """3 por vitória em 1999/00 e 2000/01; 4 de 2008/09 em diante; None nas edições só com o campeão."""
        return self.pts_vitoria

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.wiki is None and self.espn is None


def _e(temporada, ini, fim, trechos, nome, campeao="", obs="", **kw):
    return Edicao(temporada, ini, fim, trechos, nome, campeao, obs, **kw)


def _rsssf():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
    import rsssf_concacaf
    return rsssf_concacaf


@lru_cache(maxsize=None)
def _texto(pagina: str) -> tuple[str, ...]:
    return tuple(l.replace("–", "-") for l in _rsssf().texto(PASTA_DADOS / "rsssf" / f"{pagina}.html"))


def _linha(pagina: str, rx: str, depois: int = 0) -> int:
    ls = _texto(pagina)
    for i in range(depois, len(ls)):
        if re.fullmatch(rx, ls[i].strip(), re.I):
            return i
    raise ValueError(f"{pagina}: título {rx!r} não achado")


def _fim(pagina: str, ini: int, rx: str = FIM_PADRAO) -> int:
    ls = _texto(pagina)
    return next((i for i in range(ini + 3, len(ls)) if re.match(rx, ls[i].strip())), len(ls))


def _nome(t) -> str:
    return f"Campeonato de Saint-Martin {t}"


EDICOES: list[Edicao] = []
_SO_CAMPEAO = "só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada"

# temporada -> (página, título do começo, procurar depois da linha, título do fim ou None: FIM_PADRAO)
# (nas páginas das Antilhas Francesas, o título "Saint-Martin (Ligue)" aparece antes no índice da seção: o número diz de
# onde procurar)
_PAGINAS: dict[str, tuple[str, str, int, str | None]] = {
    "1999/00": ("stmartin00", r"Première Division", 8, r"Cup Tournaments 1999/2000"),
    "2002/03": ("stmartin03", r"Première Division", 8, None),
    "2008/09": ("stmartin09", r"Championnat de Saint-Martin 2009", 30, r"Saint-Barthelemy \(Saint-Barth\)"),
    "2009/10": ("frant2010", r"St\. Martin \(Ligue\)", 2451, r"Coupe de Saint-Martin"),
    "2010/11": ("frant2011", r"St\.-Martin \(Ligue\)", 1370, r"Saint-Martin \(Coupe de Noël\)"),
    "2011/12": ("frant2012", r"Saint-Martin \(Ligue\)", 1300, r"Saint-Martin \(Trophée des Clubs Champions\)"),
    "2012/13": ("frant2013", r"Saint-Martin \(Ligue\)", 1550, r"Coupe de Saint-Martin"),
    "2013/14": ("frant2014", r"Saint-Martin \(Ligue\)", 1510, r"Coupe de l'Alliance des Îles du Nord"),
    "2014/15": ("frant2015", r"Saint-Martin \(Ligue\)", 1470, r"Coupe de Saint-Martin"),
    "2015/16": ("frant2016", r"Saint-Martin \(Ligue\)", 1030, None),
    "2016/17": ("frant2017", r"Saint-Martin \(Ligue\)", 977, None),
    "2018/19": ("frant2019", r"Saint-Martin \(Ligue\) 2019", 1158, None),
    "2020/21": ("frant2021", r"Saint-Martin \(Ligue\) 2020/21", 688, None),
    "2023": ("frant2023", r"Saint-Martin \(Ligue\) 2023", 1609, r"Rencontre des Champions"),
}
# páginas só com a tabela (sem jogos): temporada -> (página, título do começo, procurar depois da linha, título do fim)
_SO_TABELA: dict[str, tuple[str, str, int, str | None]] = {
    "1970": ("stmartin70", r"Saint-Martin 1970", 5, r"1999/00"),
    "2000/01": ("stmartin01", r"Première Division", 8, r"COUPE de SAINT-MARTIN"),
    "2024/25": ("frant2025", r"Saint-Martin \(Ligue\) 2025", 664, None),
}
_OBS_SEM_JOGOS = {
    "1970": ("a página da RSSSF tem só as tabelas dos dois grupos de 17/06/1970, sem os jogos (o grupo A sem os números, o B "
             "só com os pontos dos dois primeiros)"),
    "2000/01": "a página da RSSSF tem só a tabela final, sem os jogos",
    "2004/05": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes e o "
                "campeão"),
    "2005/06": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes, com a "
                "cidade, e o campeão"),
    "2006/07": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada dá só o campeão de Saint-Martin "
                "(\"Champions: Orleans Attackers FC\") e a liga de Saint-Barthélemy"),
    "2007/08": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só a liga e as copas de "
                "Saint-Barthélemy"),
    "2021/22": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2021/22 (frant2022) "
                "não tem a seção de Saint-Martin"),
    "2023/24": ("só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2023/24 (frant2024) "
                "não tem a seção de Saint-Martin"),
    "2024/25": "a página da RSSSF tem só a tabela final, sem os jogos",
}

_TEMPORADAS = (["1970"] + [f"{a}/{(a + 1) % 100:02d}" for a in range(1970, 2017)] +
               ["2018/19", "2020/21", "2021/22", "2023", "2023/24", "2024/25"])
_INCOMPLETAS = {
    "1999/00": ("a página da RSSSF tem a tabela da 1ª fase, sem os jogos, e os 6 jogos do quadrangular final (\"Championship "
                "Playoff\"), numa tabela de confrontos"),
    "2002/03": "a página da RSSSF tem só o último jogo (18ª rodada, sem placar) e parte da tabela final (1º, 2º e 8º)",
    "2008/09": "a página da RSSSF tem só as rodadas 8 e 9 (10 jogos) e a tabela final (\"Final (?) Table\")",
    "2009/10": ("a página da RSSSF tem só as rodadas 1, 2 e 6 (9 jogos), a tabela da 2ª rodada e a da 6ª (só jogos e pontos); "
                "o campeão vem declarado"),
    "2010/11": ("a página da RSSSF tem os jogos conhecidos das 14 rodadas (parte sem placar, parte só com o vencedor) e a "
                "tabela deles (\"based on known results\"), mais o topo da tabela final (os 3 primeiros, sem números)"),
    "2011/12": ("a página da RSSSF tem os jogos das rodadas 1 a 11 e 14 (parte só com o vencedor), sem as rodadas 12 e 13, e "
                "a tabela sem os gols: o topo final (os 2 primeiros, 12 jogos) e os outros pelos jogos conhecidos"),
    "2012/13": ("a página da RSSSF tem só as 3 primeiras rodadas (11 jogos) e a tabela delas; o resto do calendário vem sem "
                "placar e o campeão vem só declarado"),
    "2014/15": ("a página da RSSSF tem parte dos jogos da fase regular (sem as rodadas 5, 6, 11, 13 e 14, e parte das outras "
                "sem placar), a tabela da 4ª rodada e as semifinais e a final"),
    "2023": "a página da RSSSF tem só 1 jogo com placar (o resto do calendário sem placar); o campeão vem declarado",
}
for _t in _TEMPORADAS:
    _a0 = int(_t[:4])
    _a1 = _a0 + 1 if "/" in _t else _a0
    if _t in _SO_TABELA:
        _pg, _rx, _dep, _rf = _SO_TABELA[_t]
        _ini = _linha(_pg, _rx, _dep)
        _f = _linha(_pg, _rf, _ini + 1) if _rf else _fim(_pg, _ini)
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_OBS_SEM_JOGOS[_t], tabelas=[(_pg, _ini, _f)]))
        continue
    if _t not in _PAGINAS:
        EDICOES.append(_e(_t, _a0, _a1, [], _nome(_t), obs=_OBS_SEM_JOGOS.get(_t, _SO_CAMPEAO)))
        continue
    _pg, _rx, _dep, _rf = _PAGINAS[_t]
    _ini = _linha(_pg, _rx, _dep)
    _f = _linha(_pg, _rf, _ini + 1) if _rf else _fim(_pg, _ini)
    EDICOES.append(_e(_t, _a0, _a1, [(_pg, _ini, _f)], _nome(_t), incompleta=_INCOMPLETAS.get(_t, "")))

_POR = {x.temporada: x for x in EDICOES}
_POR["1970"].sem_campeao = ("campeão desconhecido (lista da RSSSF: \"not known\"; a página: \"eventual champions not "
                            "known\"; os grupos iam até 14/07, e depois vinham as semifinais)")
# 2018/19: o Junior Stars é o campeão declarado (D-225, opção A; SMN1-001), sem vice (importar.SEM_VICE)
_POR["2018/19"].campeao_rsssf = "Junior Stars"
_POR["2018/19"].obs = ("campeonato interrompido; campeão declarado (Le Pélican, 03/12/2019: \"Junior Stars (Champion "
                       "2018/2019)\"; a página da RSSSF: \"according to some sources Junior were declared champions\"; a lista "
                       "da RSSSF: \"abandoned\")")
for _t in ("1999/00", "2000/01"):
    _POR[_t].pts_vitoria, _POR[_t].pts_empate, _POR[_t].pts_derrota = 3, 2, 1
for _x in EDICOES:   # (2021/22 e 2023/24, só com o campeão, ficam com a pontuação da época)
    if _x.ano_inicio >= 2008:
        _x.pts_vitoria, _x.pts_empate, _x.pts_derrota = 4, 2, 1
