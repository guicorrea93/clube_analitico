"""Edições do campeonato nacional do Gabão (gab-1): de 1977/78 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o Championnat National desde a primeira edição jogada (1977/78), como a parte
"Championnat National" da lista da RSSSF (tablesg/gabchamp.html, "Number of Titles (since 1977; 44)"): 47 edições, 44
com campeão e três sem (1997, 2020 e 2022/23, abandonadas). Decisões do Guilherme (23/12, opção A em todas):
- a era regional do "Championnat de l'Estuaire" (1966/67 a 1976/77, a liga da província de Libreville) fica de fora, e o
  torneio nacional de 1976/77, anunciado e nunca jogado ("cancelled"), também;
- 1997 (liga abandonada após 9 rodadas) entra sem campeão, com a ordem dos três primeiros na interrupção (as Wikipédias
  dão o FC 105); 1999, 2000 e 2004, interrompidas, entram com o campeão que a RSSSF e a federação deram;
- 2003: o US Bitam campeão (o título primeiro foi negado por corrupção e depois dado sob pressão da CAF);
- os rótulos das temporadas são os da RSSSF (duas metades de 1977/78 a 1991/92, ano civil de 1993 a 2006, duas metades de
  2006/07 a 2013/14, depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026);
- de 1977/78 a 1983/84 (torneio entre os campeões provinciais), só a fase final nacional, sem as ligas provinciais;
- os resultados anulados seguem a tabela oficial (1996: 6 clubes desclassificados; 2016/17: o 2º turno do Port-Gentil FC).
Ficam de fora as copas, a supercopa, a 2ª divisão, as ligas regionais e os play-offs de acesso contra os clubes da 2ª
divisão (como o play-off de acesso da moz-1), 2021 e 2023/24 ("not held") e a 2026/27, em andamento.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gab78 ... gab99, gab00 ... gab09, gab2010 ...
gab2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
("Championnat National", "Championnat National de D1", "Championnat National Professionnel", "Gabon Oil National Foot
1", "LINAF National Foot 1"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga do Gabão") tem os
jogos de 2013/14, 2016/17, 2017/18 (= 2018), 2018/19 (= 2019), 2019/20 (= 2020), 2021/22 (= 2022), 2024/25 e 2025/26
(= 2026): 2ª fonte (data e placar), casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "gab-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas ou outra competição (as notas "NB: ..."
# não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Coupe|Cup|Division 2|Division 3|D2|National Foot 2|"
              r"Second Level|Tournoi|Ligue des Champions|Provincial)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1977/78", "1993", "2026"
    ano_inicio: int
    ano_fim: int
    trechos: list[tuple[str, int, int | None]]
    nome_oficial: str
    campeao_rsssf: str = ""
    obs: str = ""
    fases: list[tuple[str, str]] = field(default_factory=list)
    nomes: dict[str, str] = field(default_factory=dict)
    soma_de: list[str] = field(default_factory=list)              # (não usado)
    wiki: int | None = None                                       # (não usado)
    hist: str = ""                                                # (não usado)
    ogol: int | None = None                                       # (o ogol não é a base de nenhuma edição)
    espn: tuple[str, str] | None = None                           # (não usado)
    tabelas: list[tuple[str, int, int | None]] = field(default_factory=list)
    matriz: str | None = None
    parcial: tuple[str, int, int] | None = None
    cancelada: str = ""
    incompleta: str = ""
    sistema: tuple[int, int, int] = (3, 1, 0)
    ogol_id: int | None = None                                    # edição do ogol (2ª fonte: data e placar)
    ogol_fases: dict[str, tuple[str, str]] = field(default_factory=dict)

    @property
    def pontos(self) -> tuple[int, int, int]:
        return self.sistema

    @property
    def pontos_vitoria(self) -> int:
        return self.pontos[0]

    @property
    def sem_jogos(self) -> bool:
        return not self.trechos and self.ogol is None and self.matriz is None


_LISTA = ([f"{a}/{(a + 1) % 100:02d}" for a in range(1977, 1992)] + [str(a) for a in range(1993, 2007)]
          + [f"{a}/{(a + 1) % 100:02d}" for a in range(2006, 2014)]
          + ["2015", "2015/16", "2016/17", "2018", "2019", "2020", "2022", "2022/23", "2024/25", "2026"])
# página da RSSSF de cada temporada: "gab78" é a 1977/78 (o ano do fim); de 1993 a 2006, o ano; de 2009/10 em diante,
# "gab2010" ... (o ano do fim; a 2015 é a "gab2015" e a 2015/16 a "gab2016")
_PAG = {f"{a}/{(a + 1) % 100:02d}": f"gab{(a + 1) % 100:02d}" for a in range(1977, 1992)}
_PAG.update({str(a): f"gab{a % 100:02d}" for a in range(1993, 2007)})
_PAG.update({"2006/07": "gab07", "2007/08": "gab08", "2008/09": "gab09"})
_PAG.update({f"{a}/{(a + 1) % 100:02d}": f"gab{a + 1}" for a in range(2009, 2014)})
_PAG.update({"2015": "gab2015", "2015/16": "gab2016", "2016/17": "gab2017", "2018": "gab2018", "2019": "gab2019",
             "2020": "gab2020", "2022": "gab2022", "2022/23": "gab2023", "2024/25": "gab2025", "2026": "gab2026"})
# rótulo da lista de campeões da RSSSF -> rótulo da edição (a lista já usa os mesmos rótulos)
ROTULO_LISTA: dict[str, str] = {}


def _nome(a: int) -> str:
    return ("Championnat National" if a < 2012 else "Championnat National Professionnel" if a < 2019 else
            "Gabon Oil National Foot 1" if a < 2021 else "LINAF National Foot 1")


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    pg = _PAG.get(t, "")
    return Edicao(t, a0, a1, [(pg, 0, None)] if pg else [], _nome(a0))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}
_POR["1983/84"].nome_oficial = "Championnat National Expérimental"

# ------------------------------------------------------------------------------------------- 1977/78 a 1983/84: fase final
# torneio entre os campeões provinciais, em Libreville: um grupo de 5 (1977/78) ou de 4 (1982/83 e 1983/84), ou dois grupos
# e as semifinais e a final (1978/79 a 1981/82). Em 1983/84 a página traz a 1ª fase por zonas (só o topo da Zona A e os
# vencedores das zonas B e C): fica de fora (decisão do Guilherme, 23/12), o trecho começa na "Phase Final" (linha 33)
_POR["1983/84"].trechos = [("gab84", 33, None)]
_POR["1983/84"].obs = ("só a fase final; a 1ª fase por zonas (a Zona A, ganha pelo AS Sogara, com o USM em 2º, e as "
                       "zonas B e C, ganhas pelo USO e pelo ENSP) fica de fora: a página só traz o topo da Zona A")
for _t in ("1977/78", "1978/79", "1979/80", "1980/81", "1981/82", "1982/83", "1983/84"):
    _POR[_t].obs = (_POR[_t].obs + "; " if _POR[_t].obs else "") + \
        "torneio nacional entre os campeões provinciais, em Libreville (só a fase final)"

# --------------------------------------------------------------------------------- 1984/85 a 1991/92: liga, sem os jogos
# só a tabela final (1984/85: a tabela de 10 de junho, com três jogos que faltam; 1985/86 e 1986/87)
for _t in ("1984/85", "1985/86", "1986/87"):
    _POR[_t].tabelas, _POR[_t].trechos = _POR[_t].trechos, []
_POR["1984/85"].obs = ("a página só traz a tabela de 10 de junho (\"Table (Jun 10)\"), com a Ndella Energie e o CSB com 17 "
                       "jogos e o Sogara com 16; o CSB perdeu jogos no tribunal (jogador irregular)")
# 1987/88 e 1988/89: a tabela final e algumas rodadas (30 e 48 dos 132 jogos)
for _t in ("1987/88", "1988/89"):
    _POR[_t].incompleta = "jogos incompletos (só as rodadas que a página traz)"
# 1988/89: o play-off do rebaixamento (o Mangasport, 11º, com o Mach 2, da 2ª divisão) fica de fora (o FIM_SEMPRE)
_POR["1988/89"].obs = ("o play-off do rebaixamento (Mangasport, 11º, x Mach 2, vice da 2ª divisão: 5-0 e 2-2) fica de "
                       "fora, como a 2ª divisão; os dois ficaram onde estavam")
# 1989/90 e 1990/91: a tabela sem os gols (classificação incompleta)
_POR["1989/90"].parcial, _POR["1989/90"].trechos = ("gab90", 33, 46), []
_POR["1989/90"].obs = ("a página só traz a tabela final sem os gols, com 11 dos 12 clubes (\"Vautour Club (Mangoungou) "
                       "apparently were excluded\"); sem rebaixamento nem acesso")
_POR["1990/91"].parcial, _POR["1990/91"].trechos = ("gab91", 32, 44), []
_POR["1990/91"].obs = ("a página só traz a tabela final sem os gols, com 9 dos 11 clubes (\"unclear whether Mangasport and "
                       "AS Douanes were excluded\")")
# 1991/92: duas rodadas (8 jogos) e o topo da tabela final (4 de 8, com pontos de bônus)
_POR["1991/92"].parcial = ("gab92", 65, 71)
_POR["1991/92"].incompleta = "jogos incompletos (só as rodadas 8 e 9)"
_POR["1991/92"].obs = ("a página só traz as rodadas 8 e 9 e os quatro primeiros da tabela final, com pontos de bônus (o "
                       "Sogara 6, o Shellsport 9, o Pétrosport 8 e o Delta 4); o CSB caiu")
# 2 pontos por vitória até 1991/92 (as tabelas fecham assim); 1993 e 1994: 3 pela vitória, 2 pelo empate com vitória
# nos pênaltis, 1 pelo empate com derrota nos pênaltis ("points 3-2(win pen)-1-0"); 3-1-0 de 1995 em diante
for _x in EDICOES:
    if _x.ano_fim <= 1992:
        _x.sistema = (2, 1, 0)

# ---------------------------------------------------------------------------------------------- 1993 a 2000: incompletas
# 1993 a 1995: algumas rodadas e a tabela final só com os pontos
_POR["1993"].parcial = ("gab93", 126, 135)
_POR["1994"].parcial = ("gab94", 57, 67)
_POR["1995"].parcial = ("gab95", 49, 61)
for _t in ("1993", "1994"):
    _POR[_t].obs = ("pontos 3-2-1-0 (\"points 3-2(win pen)-1-0\"): 3 pela vitória, 2 pelo empate com vitória nos "
                    "pênaltis, 1 pelo empate com derrota nos pênaltis; a tabela final da página só traz os pontos")
_POR["1993"].obs += "; sem rebaixamento"
_POR["1994"].obs += ("; o Sogara foi excluído da liga de 1995 por irregularidades financeiras (\"AS Sogara ... were "
                     "excluded from 1995 league due to financial irregularities\")")
_POR["1995"].obs = "a tabela final da página só traz os pontos"
for _t in ("1993", "1994", "1995", "1996", "1998", "1999", "2000"):
    _POR[_t].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["1996"].obs = ("6 clubes desclassificados com três W.O. e todos os resultados anulados (Aigles Verts, Anges ABC, "
                    "Ndzimba FC, Stade d'Akébé, USM e Wongosport): a tabela é a dos 5 que ficaram, com 2 dos 20 jogos na "
                    "página")
_POR["1997"].parcial = ("gab97", 23, 26)
_POR["1997"].cancelada = ("liga de 5 clubes abandonada após 9 rodadas (\"League ... abandoned after 9 rounds of "
                          "matches\"; a lista da RSSSF: \"championship abandoned\"): sem campeão; a ordem dos três "
                          "primeiros na interrupção é a da página (ela definiu as vagas na CAF)")
_POR["1997"].incompleta = "só a 1ª rodada"
_POR["1998"].parcial = ("gab98", 161, 163)
_POR["1998"].obs = ("a página só traz parte dos jogos (rodadas 6, 7, 9, 11, 12, 13, 15 a 17 e um jogo da 27ª) e o 1º e o "
                    "2º da tabela final (FC 105 e Ndzimba FC); o Anges ABC e o Mbilinga caíram (\"probably as "
                    "punishment\")")
_POR["1999"].obs = ("liga interrompida em setembro por falta de dinheiro; o Pétrosport, 1º, não continuou (\"Champions, "
                    "because Petrosport dns\") e o título foi para o FC 105, 2º; a classificação é a tabela na "
                    "interrupção, com o campeão em cima")
_POR["2000"].parcial = ("gab00", 13, 30)
_POR["2000"].obs = ("liga parada no meio, em 11 de julho, por decisão do ministro dos Esportes; o Mangasport, 1º, ficou "
                    "com o título (\"Mangasport were awarded the 2000 title\"); a tabela da página (14 rodadas) só traz "
                    "o saldo de gols; o AS Scolaire, rebaixado, foi readmitido (\"later readmitted after renewed "
                    "government interference\")")

# 2001: a temporada começou em 25/11/2000 (rodada 1, "[Nov 25,26 - postponed to Dec 13]") e acabou em 2001
_POR["2001"].ano_inicio = 2000
_POR["2001"].obs = ("temporada de novembro de 2000 a 2001; a classificação é a tabela do jornal (\"Table given by "
                    "paper\"); a RSSSF dá também a tabela dos resultados conhecidos e deduzidos (\"Table based on known "
                    "and inferred results\")")

# ---------------------------------------------------------------------------------------- 2009/10 a 2011/12
_POR["2009/10"].incompleta = "jogos incompletos (a página não traz o placar de 26 jogos das rodadas 14 a 20)"
# 2010/11: a tabela final só com o saldo de gols (a de nove rodadas antes do fim tem os gols, mas não é a final)
_POR["2010/11"].parcial, _POR["2010/11"].trechos = ("gab2011", 45, 61), []
_POR["2010/11"].obs = ("a página só traz a tabela final com o saldo de gols (\"Reported Final Table\") e a tabela com nove "
                       "jogos por fazer; duas derrotas a mais que vitórias (\"presumably one match awarded loss to both "
                       "clubs\")")
# 2011/12: só a tabela final
_POR["2011/12"].tabelas, _POR["2011/12"].trechos = _POR["2011/12"].trechos, []

# ------------------------------------------------------------------------------------------- sem campeão (abandonadas)
_POR["2020"].cancelada = ("liga parada pela Covid-19 e abandonada em 9 de julho (\"league suspended due to Covid-19 "
                          "pandemic and abandoned on Jul 9\"), na 1ª fase em dois grupos; a fase final não foi jogada: "
                          "sem campeão; a classificação são as tabelas dos grupos na interrupção")
_POR["2022/23"].cancelada = ("liga suspensa em 13 de maio de 2023 (\"league suspended as of May 13\"; a lista da RSSSF: "
                             "\"championship abandoned\"): sem campeão; a classificação é a tabela na suspensão")


# ----------------------------------------------------------------------------------------------------- edições do ogol
# o ogol rotula tudo em duas metades; as temporadas de um ano só da RSSSF pelo ano do fim
_OGOL_ROTULO = {"2014/15": "2015", "2017/18": "2018", "2018/19": "2019", "2019/20": "2020", "2021/22": "2022",
                "2025/26": "2026"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_temp = {x["temporada"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        e.ogol_id = por_temp.get(e.temporada)


_liga_ogol()
