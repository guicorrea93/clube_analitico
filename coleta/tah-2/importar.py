"""Segunda Divisão Taitiana (tah-2): a 2ª divisão da ilha de Tahiti, abaixo da 1ª divisão (tah-1), com acesso e queda.
Grava o pacote em data/coleta/tah-2/pacote/ e o relatório em docs/coleta/tah-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Taiti", inclusive as decisões menores):
- só a 2ª divisão de Tahiti, de 1965 a 2025/26, numa parte só: 31 edições. Nomes: Première Division (até 1985),
  Division 1 (1999/00-2003/04), Division d'Excellence (2004/05-2006/07), Division 1 (2007/08), Division 2 (2008/09-2011/12),
  Ligue Vini (2012/13) e Ligue 2 (2013/14-2025/26). Em 2026/27 a liga acabou (os 5 clubes foram para a 1ª divisão);
- os anos só com o campeão ou o promovido entram como "só o campeão" (1965, 1968, 1985, 1999/00, 2001/02, 2002/03); as
  tabelas de 1969-1971 e 2015/16-2016/17; os jogos da RSSSF (2005/06-2014/15) e os da FTF (2017/18-2025/26, conferidos
  com as tabelas da RSSSF e da FTF);
- campeão = o 1º da tabela final da 2ª divisão (ou o campeão declarado), mesmo quando é um time B sem direito ao acesso
  (AS Tefana B em 2014/15, 2015/16, 2022/23 e 2024/25), com o promovido na observação; sem campeão, a D-31;
- os playoffs mistos com os últimos da 1ª divisão (2008/09, 2009/10 "Playin", 2011/12, a "Super Ligue Vini" de 2012/13,
  a fase 2 de 2013/14 e 2014/15) e as barragens com a 1ª divisão entram como fase final (os clubes da 1ª aparecem nelas;
  a tah-1 as deixou de fora de propósito);
- fora: Mooréa e as outras ilhas (Huahine, Raiatea, Nuku Hiva, Marquesas), a Deuxième Division / Division 3 e as copas
  da 2ª divisão (Coupe Excellence, Coupe Ligue 2);
- times B, 2 e reservas são clubes à parte, com o sufixo "B" (clubes_tah2.py); 2019/20 (covid): campeão o Excelsior,
  pela média de pontos da RSSSF, com os jogos com placar da FTF ("jogos incompletos"); 2017/18-2025/26: vale a FTF
  (fonte principal), conferida com a tabela da RSSSF.

Decisões do agente (onde a pesquisa não dizia; a opção mais conservadora):
- 2003/04 (só os dois promovidos, Central Sport e Vairao) e 2004/05 (só o líder do meio da temporada): sem campeão (D-31);
  2004/05 com o único jogo conhecido;
- 2011/12 (só a tabela do playoff misto): sem campeão (D-31), a tabela só em tabelas_publicadas;
- campeão dos anos com playoff misto: o 1º da fase da própria 2ª divisão (o playoff misto só decide o acesso);
  classificação: a ordem da fase regular, com a ordem do grupo do rebaixamento / play-down (e do play-in só da 2ª, em
  2020/21) para os clubes que jogaram essas fases;
- as barragens com a 3ª divisão (1969-1971, citadas na pesquisa, e a de 2016/17) entram também, como fase final;
- jogos dos clubes que desistiram no meio da liga (Teva FC 2018/19, Vaiete 2019/20, Mataiea B e Pirae B 2021/22, Pirae B
  2022/23): a FTF tem os placares, mas a FTF e a RSSSF os tiraram da tabela: "n/p" com o placar de campo na observação;
- 1965: a classificação traz o top-3 da RSSSF (sem números), como o 1968 da tah-1.

Uso: python coleta/tah-2/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import ftf as FTF  # noqa: E402
import ftf_jogos  # noqa: E402
import rsssf_oce  # noqa: E402
from clubes_tah2 import CLUBES, clube as _clube  # noqa: E402
from explicacoes import CONSERTA_TEXTO, CORRIGE, FTF_CORRIGE  # noqa: E402

_spec = importlib.util.spec_from_file_location("autores_tah1", AQUI.parent / "tah-1" / "autores.py")
autores = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(autores)

SLUG = "tah-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

UNICA, REGULAR, ACESSO, REBAIX = "Fase única", "Fase regular", "Playoff de acesso", "Grupo do rebaixamento"
PLAYIN, PLAYDOWN, BARRAGEM = "Play-in", "Play-down", "Barragem"
BAR_DH, BAR_DD = "Barragem com a Division d'Honneur", "Barragem com a Deuxième Division"
CRITERIO = {
    UNICA: "pontos corridos; o 1º é o campeão da 2ª divisão",
    REGULAR: "pontos corridos; o 1º é o campeão da 2ª divisão; depois os de cima vão ao playoff de acesso e os de baixo "
             "ao grupo do rebaixamento",
    ACESSO: "playoff misto: os últimos da 1ª divisão e os primeiros da 2ª (com bônus pela fase regular); os de cima jogam a "
            "1ª divisão na temporada seguinte",
    REBAIX: "os de baixo da fase regular; os últimos caem para a 3ª divisão",
    PLAYIN: "os 7 primeiros da fase regular: o 1º sobe, o 2º vai à barragem com a 1ª divisão",
    PLAYDOWN: "os 6 últimos da fase regular",
    BARRAGEM: "barragem entre um clube da 1ª divisão e um da 2ª pela vaga na 1ª",
    BAR_DH: "barragem com os da Division d'Honneur (1ª divisão) pela vaga nela",
    BAR_DD: "barragem com os da Deuxième Division (3ª divisão) pela vaga na 2ª",
}
DESC = {UNICA: "pontos corridos", REGULAR: "fase regular", ACESSO: "playoff de acesso misto com a 1ª divisão",
        REBAIX: "grupo do rebaixamento", PLAYIN: "play-in", PLAYDOWN: "play-down", BARRAGEM: "barragem com a 1ª divisão",
        BAR_DH: "barragem com a 1ª divisão", BAR_DD: "barragem com a 3ª divisão"}
MISTAS = {ACESSO, BARRAGEM, BAR_DH, BAR_DD}


@dataclass
class F:
    """Uma fase. rs = (página, linha inicial, linha final) da RSSSF (jogos e tabelas; linhas de rsssf_oce.texto, inclusive);
    ftf = arquivo da FTF (jogos e o classement); tab_rs = trecho da RSSSF só para a tabela (anos da FTF); tabela = qual
    tabela vale para a classificação e a conferência."""
    nome: str
    rs: tuple[str, int, int] | None = None
    ftf: str | None = None
    tab_rs: tuple[str, int, int] | None = None
    tabela: str = "rsssf"
    acumula: bool = False
    so_tabela: bool = False
    parcial: str = ""
    wo_sem_gols: bool = False   # o classement da FTF conta o W.O. sem os 3 gols (2021/22)
    compara_rs: tuple[str, int, int] | None = None   # jogos da RSSSF só para comparar com os da FTF (2023/24)

    @property
    def tipo(self) -> str:
        return "mata_mata" if self.nome in (BARRAGEM, BAR_DH, BAR_DD) else "liga"


@dataclass
class E:
    temporada: str
    ai: int
    af: int
    nome: str
    pontos: tuple[int, int, int] | None
    fases: list[F] = field(default_factory=list)
    campeao: str | None = None        # campeão declarado (edição sem tabela)
    vice: str | None = None
    sem_campeao: bool = False         # D-31
    top: list[str] = field(default_factory=list)   # ordem sem números (1965)
    obs: str = ""
    incompleta: str = ""
    promovidos: tuple[str, ...] = ()
    rebaixados: tuple[str, ...] = ()
    fora: tuple[str, ...] = ()        # clubes que desistiram: os jogos deles ficam "n/p"
    num_clubes: int | None = None
    turnos: str = ""
    faltam: int = 0                   # jogos da liga não disputados (contados na leitura)
    so_campeao_vice: bool = False


def _t(a: int) -> tuple[str, int, int]:
    return f"{a}/{(a + 1) % 100:02d}", a, a + 1


P421, P321 = (4, 2, 1), (3, 2, 1)
EDICOES: list[E] = [
    E("1965", 1965, 1965, "Première Division 1965", None, campeao="AS PTT", top=["AS PTT", "AS Racing", "AS Fei Pi"],
      obs="a RSSSF chama a Première Division de \"second level\" e dá só o top-3 (\"1.Postes 2.Racing 3.Fei-Pi\"), os três "
          "empatados em pontos; o Postes (AS PTT) campeão e promovido pelo goal average; o Racing tinha subido da Deuxième "
          "Division em 1964"),
    E("1968", 1968, 1968, "Première Division 1968", None, campeao="AS Arue",
      obs="a RSSSF dá só o promovido: \"Arue (full name: Tamarii Nahiti d'Arue)\"; entra como campeão (escopo de 23/12)"),
    E("1969", 1969, 1969, "Première Division 1969", P321, [
        F(UNICA, rs=("tahiti69", 251, 270), so_tabela=True),
        F(BAR_DH, rs=("tahiti69", 181, 189)), F(BAR_DD, rs=("tahiti69", 272, 280))],
      obs="só a tabela final (\"Reported Final Table\") e as barragens; o Racing subiu; o Paea (AS Manu-Ura) perdeu a "
          "barragem com o Arue e os dois ficaram onde estavam; o Papeari perdeu a barragem com o Tautira (da Deuxième "
          "Division) e caiu; Papeari com 1 ponto a menos",
      incompleta="só a tabela da liga (sem os jogos)", promovidos=("AS Racing",), rebaixados=("Papeari",)),
    E("1970", 1970, 1970, "Première Division 1970", P321, [
        F(UNICA, rs=("tahiti70", 268, 289), so_tabela=True),
        F(BAR_DH, rs=("tahiti70", 190, 198)), F(BAR_DD, rs=("tahiti70", 291, 299))],
      obs="só a tabela final e as barragens; o Paea (AS Manu-Ura) subiu; o Vaiete ganhou a barragem com o Racing e subiu "
          "também; a volta da barragem com a Deuxième Division (Z'Alamort x Tautira) não tem resultado na RSSSF "
          "(\"unk\"; os dois ficaram onde estavam)",
      incompleta="só a tabela da liga (sem os jogos)", promovidos=("AS Manu-Ura", "AS Vaiete")),
    E("1971", 1971, 1971, "Première Division 1971", P321, [
        F(UNICA, rs=("tahiti71", 202, 219), so_tabela=True),
        F(BAR_DH, rs=("tahiti71", 182, 196)), F(BAR_DD, rs=("tahiti71", 221, 235))],
      obs="só a tabela final e as barragens; Excelsior e A.S.P.T. (AS PTT) subiram; a Entente Tefana/CSA ganhou a "
          "barragem com o Paea (AS Manu-Ura, da 1ª divisão) e subiu; nas barragens com a Deuxième Division todos ficaram "
          "onde estavam",
      incompleta="só a tabela da liga (sem os jogos)", promovidos=("AS Excelsior", "AS PTT", "Entente Tefana/CSA")),
    E("1985", 1985, 1985, "Première Division 1985", None, campeao="AS Juventus",
      obs="a RSSSF dá só o campeão (\"Champions 1985 ... Première Division: AS Juventus\")"),
    E(*_t(1999), "Division 1 1999/00", None, campeao="AS Mataiea", vice="Central Sport",
      obs="a RSSSF dá só os promovidos: \"Mataiea (champions of Division 1) and AS Central Sport (runners-up)\""),
    E(*_t(2001), "Division 1 2001/02", None, [F(BARRAGEM, rs=("tahiti02", 160, 163))], campeao="AS Jeunes Tahitiens",
      vice="AS Fei Pi",
      obs="a RSSSF dá o campeão (\"Jeunes Tahitiens (D1 champions)\") e o vice (\"Fei-Pi (2nd level runners-up)\"); com a 1ª "
          "divisão reduzida a 10 clubes, o Fei-Pi jogou a barragem com o Matavai (último da 1ª), ganhou e subiu também",
      incompleta="só o campeão, o vice e a barragem", promovidos=("AS Fei Pi",)),
    E(*_t(2002), "Division 1 2002/03", None, campeao="AS Tamarii Faa'a", num_clubes=12,
      obs="a RSSSF dá só os 12 participantes (AS Punaruu, AS Excelsior, AS Aorai, AS Vaiete, AS Toanui, AS Tamarii Faa'a, "
          "AS Vairao, AS Matavai, AS Papenoo, AS Papara, AS Mataiea, AS Phénix Punaauia) e o promovido, o Tamarii Faa'a, "
          "que entra como campeão (escopo de 23/12; a Wikipédia também o dá)"),
    E(*_t(2003), "Division 1 2003/04", None, sem_campeao=True,
      obs="sem campeão (D-31): a RSSSF dá só os promovidos, \"Central and Vairao\", sem dizer quem foi o campeão (a Wikipédia "
          "dá \"unknown\")"),
    E(*_t(2004), "Division d'Excellence 2004/05", None, [F(UNICA, rs=("tahiti05", 120, 131))], sem_campeao=True,
      obs="sem campeão (D-31): a RSSSF tem um jogo (11/03) e o \"Top of Table\" do meio da temporada (1. Taravao AC; 2-4. "
          "Olympique de Mahina, Aorai e Punaruu), sem a tabela final; \"two clubs to be promoted\" (a Wikipédia dá "
          "\"unknown\")",
      incompleta="um jogo só", turnos="um jogo conhecido"),
    E(*_t(2005), "Division d'Excellence 2005/06", P421, [F(UNICA, rs=("tahiti06", 519, 777))]),
    E(*_t(2006), "Division d'Excellence 2006/07", P421, [F(UNICA, rs=("tahiti07", 546, 789))],
      promovidos=("AS Jeunes Tahitiens", "Central Sport")),
    E(*_t(2007), "Division 1 2007/08", P321, [F(UNICA, rs=("tahiti08", 586, 839))],
      obs="pontuação 3-2-1 nesta temporada (\"points system changed from 4-2-1 to 3-2-1\")",
      promovidos=("AS Excelsior",), rebaixados=("AS Vaiotaha", "AS Hitiaa")),
    E(*_t(2008), "Division 2 2008/09", P421, [
        F(REGULAR, rs=("tahiti09", 763, 979)), F(ACESSO, rs=("tahiti09", 981, 1185)),
        F(REBAIX, rs=("tahiti09", 1189, 1275), acumula=True)],
      obs="os 4 primeiros jogaram o playoff de acesso com os 4 últimos da 1ª divisão (bônus de 4, 2 e 1 ponto pela fase "
          "regular); o Vénus subiu; os outros 6 jogaram o grupo do rebaixamento somando a fase regular; o AS Papara não "
          "se inscreveu",
      promovidos=("AS Vénus",)),
    E(*_t(2009), "Division 2 2009/10", P421, [
        F(REGULAR, rs=("tahiti2010", 266, 476)), F(ACESSO, rs=("tahiti2010", 779, 931)),
        F(PLAYDOWN, rs=("tahiti2010", 932, 1028))],
      obs="os 5 primeiros jogaram o \"Playin\" com os 3 últimos da 1ª divisão; Excelsior, Vairao e Central Sport subiram; os "
          "outros 5 jogaram o \"Playdown\"; bônus por obrigações com treinadores, árbitros e categorias de base",
      promovidos=("AS Excelsior", "Central Sport")),
    E(*_t(2011), "Division 2 2011/12", P421, [F(ACESSO, rs=("tahiti2012", 64, 75), so_tabela=True)], sem_campeao=True,
      obs="sem campeão (D-31): a RSSSF tem só a tabela do playoff de acesso misto (o Olympic Mahina subiu), sem a tabela da "
          "2ª divisão", incompleta="só a tabela do playoff misto"),
    E(*_t(2012), "Ligue Vini 2012/13", P421, [
        F(REGULAR, rs=("tahiti2013", 453, 532)), F(ACESSO, rs=("tahiti2013", 281, 450))],
      obs="a 2ª divisão (\"Ligue Vini\") em turno único; depois os 8 jogaram a \"Super Ligue Vini\" com os 6 últimos da 1ª "
          "(\"Ligue Mana\"), que parou antes do fim (os jogos que faltavam ficaram sem resultado); ficaram na Ligue Mana de "
          "2013/14 Pirae, Vénus e Olympic Mahina (da 1ª) e subiram Excelsior e Vairao; o Taravao AC, 1º da Ligue Vini, não "
          "subiu",
      incompleta="a Super Ligue Vini parou antes do fim", promovidos=("AS Vairao", "AS Excelsior")),
    E(*_t(2013), "Ligue 2 2013/14", P421, [
        F(REGULAR, rs=("tahiti2014", 256, 373)),
        F(ACESSO, rs=("tahiti2014", 374, 397), so_tabela=True, parcial="tabela de 1º de maio, antes do fim")],
      obs="a fase 2, mista com os da 1ª divisão, só tem a tabela de 1º de maio na RSSSF; o Central Sport subiu; o Tamarii "
          "Punaruu não subiu porque a seleção sub-17 entrou na 1ª divisão",
      incompleta="a fase 2 (mista) só com a tabela de 1º de maio", promovidos=("Central Sport",)),
    E(*_t(2014), "Ligue 2 2014/15", P421, [
        F(REGULAR, rs=("tahiti2015", 406, 520)), F(ACESSO, rs=("tahiti2015", 243, 404))],
      obs="o AS Tefana B, 1º, não tinha direito ao acesso; os 9 jogaram o playoff de acesso com o Vénus e o Excelsior, da 1ª; "
          "o Aorai subiu; \"distribution of bonus points or point deductions not known\" (o Tamarii Punaruu com 3 pontos)",
      promovidos=("AS Aorai",)),
    E(*_t(2015), "Ligue 2 2015/16", P421, [
        F(UNICA, ftf="2015-2016_L2_P1_2015", tab_rs=("tahiti2016", 264, 286), tabela="rsssf"),
        F(BARRAGEM, rs=("tahiti2016", 252, 260))],
      obs="o AS Tefana B, 1º, não tinha direito ao acesso; o Arue subiu e o Olympic Mahina ganhou a barragem com o Taiarapu "
          "(que acabou ficando na 1ª, ampliada para 10 clubes); jogos da FTF (acrescentados em 23/12/2026), tabela da RSSSF "
          "(a FTF não tem os pontos de bônus: ela inverte o 2º e o 3º, e o 7º e o 8º)",
      promovidos=("AS Arue", "AS Olympic Mahina"), turnos="três turnos"),
    E(*_t(2016), "Ligue 2 2016/17", P421, [
        F(UNICA, ftf="2016-2017_L2_P1_2016", tab_rs=("tahiti2017", 319, 337), tabela="rsssf"),
        F(BAR_DD, rs=("tahiti2017", 338, 344))],
      obs="o Tamarii Punaruu e o Aorai subiram; o Papenoo, último, ganhou a barragem com o Central Sport B (3ª divisão); "
          "jogos da FTF (acrescentados em 23/12/2026; 4 W.O. com 3-0), tabela da RSSSF",
      promovidos=("AS Tamarii Punaruu", "AS Aorai"), turnos="três turnos"),
    E(*_t(2017), "Ligue 2 2017/18", P421, [
        F(UNICA, ftf="2017-2018_ligue_2", tab_rs=("tahiti2018", 325, 344), tabela="ftf"),
        F(BARRAGEM, rs=("tahiti2018", 315, 321))],
      obs="o Jeunes Tahitiens subiu; o Arue ganhou a barragem com o Aorai nos pênaltis e subiu também",
      promovidos=("AS Arue",), turnos="três turnos"),
    E(*_t(2018), "Ligue 2 2018/19", P421, [
        F(UNICA, ftf="2018-2019_ligue_2", tab_rs=("tahiti2019", 334, 352), tabela="ftf"),
        F(BARRAGEM, ftf="2018-2019_barrages_ligue_1ligue_2")],
      obs="o Taravao AC subiu; o Olympic Mahina ganhou a barragem com o Arue e subiu também; o AS Teva FC desistiu",
      promovidos=("AS Olympic Mahina",), fora=("AS Teva FC",), turnos="três turnos"),
    E(*_t(2019), "Ligue 2 2019/20", P421, [
        F(UNICA, ftf="2019-2020_ligue_2", tab_rs=("tahiti2020", 249, 268), tabela="rsssf")],
      obs="temporada parada pela covid-19: a RSSSF fecha a tabela pela média de pontos por jogo (o Excelsior, com 3,50, "
          "campeão; o Arue também subiu, com a 1ª divisão ampliada para 12 clubes); o Vaiete desistiu",
      incompleta="temporada parada pela covid-19: 2 jogos não disputados (o Tefana B x Vaiete sem placar era do Vaiete, "
                 "que desistiu)", promovidos=("AS Arue",), fora=("AS Vaiete",),
      turnos="turno e returno"),
    E(*_t(2020), "Ligue 2 2020/21", P421, [
        F(REGULAR, ftf="2020-2021_ligue_2", tab_rs=("tahiti2021", 426, 443), tabela="ftf"),
        F(PLAYIN, ftf="2020-2021_ligue_2_play_in", tab_rs=("tahiti2021", 449, 463), tabela="ftf"),
        F(PLAYDOWN, ftf="2020-2021_ligue_2_play_down", tab_rs=("tahiti2021", 465, 475), tabela="rsssf"),
        F(BARRAGEM, ftf="2020-2021_barrages_ligue_1ligue_2")],
      obs="turno único, depois o play-in (7 primeiros) e o play-down (6 últimos); o Tamarii Punaruu subiu e o Tamarii "
          "Temanava ganhou a barragem com o Manu-Ura e subiu também; o classement do play-down na FTF tem só 4 jogos por "
          "clube (vale a tabela da RSSSF, igual aos jogos)",
      promovidos=("AS Tamarii Temanava",), turnos="turno único"),
    E(*_t(2021), "Ligue 2 2021/22", P421, [
        F(UNICA, ftf="2021-2022_ligue_2", tab_rs=("tahiti2022", 328, 351), tabela="ftf", wo_sem_gols=True)],
      obs="o Taiarapu e o Jeunes Tahitiens subiram; o Mataiea B e o Pirae B desistiram (os jogos deles saíram da tabela); "
          "o classement da FTF conta os W.O. sem os 3 gols; o Vaiete x Arue de 03/07 (2-2) está no calendário e no classement "
          "da FTF, mas a RSSSF diz \"remaining match apparently declared void\" e dá 21 jogos aos dois (vale a FTF)",
      promovidos=("AS Jeunes Tahitiens",), fora=("AS Mataiea B", "AS Pirae B"), turnos="turno e returno"),
    E(*_t(2022), "Ligue 2 2022/23", P421, [
        F(UNICA, ftf="2022-2023_ligue_2", tab_rs=("tahiti2023", 383, 405), tabela="ftf"),
        F(BARRAGEM, rs=("tahiti2023", 374, 380))],
      obs="o AS Tefana B, 1º, não tinha direito ao acesso; o Papenoo subiu; o Manu-Ura perdeu a barragem com o Taiarapu; o "
          "Pirae B desistiu; os 3 jogos sem placar no calendário da FTF foram remarcados (estão de novo, com placar, na mesma "
          "rodada); o Arue x Manu-Ura que falta na RSSSF (\"remaining match apparently declared void\", 19 jogos aos dois) "
          "está na FTF (vale a FTF)",
      promovidos=("AS Papenoo",), fora=("AS Pirae B",), turnos="turno e returno"),
    E(*_t(2023), "Ligue 2 2023/24", P421, [
        F(UNICA, ftf="2023-2024_ligue_2", tab_rs=("tahiti2024", 386, 583), tabela="ftf", compara_rs=("tahiti2024", 386, 583)),
        F(BARRAGEM, ftf="2023-2024_match_barrage_l1_vini_ligue_2")],
      obs="o AS Mira (de Mooréa) subiu; o AS Tefana B, 2º, não tinha direito ao acesso; o Manu-Ura ganhou a barragem com o "
          "Jeunes Tahitiens e subiu também; a RSSSF tem os 72 jogos também (vale a FTF, fonte principal)",
      promovidos=("AS Mira", "AS Manu-Ura"), turnos="turno e returno"),
    E(*_t(2024), "Ligue 2 2024/25", P421, [
        F(UNICA, ftf="2024-2025_ligue_2", tab_rs=("tahiti2025", 340, 354), tabela="ftf"),
        F(BARRAGEM, ftf="2024-2025_match_de_barrages")],
      obs="o AS Tefana B, 1º, não tinha direito ao acesso; o Jeunes Tahitiens subiu; o Papenoo perdeu a barragem com o "
          "Taiarapu (só na FTF); o Taiarapu B desistiu antes de jogar",
      promovidos=("AS Jeunes Tahitiens",), turnos="três turnos"),
    E(*_t(2025), "Ligue 2 2025/26", P421, [
        F(UNICA, ftf="2025-2026_ligue_2", tab_rs=("tahiti2026", 411, 421), tabela="ftf")],
      obs="a última edição: em 2026/27 a liga de Tahiti acabou e os 5 clubes foram admitidos na 1ª divisão (RSSSF, "
          "tahiti2027)", turnos="quatro turnos"),
]


# ------------------------------------------------------------------------------------------------ leitura

FALTA: set[str] = set()


def clube(nome: str, ano: int) -> str:
    c = _clube(nome, ano)
    if not c or c not in CLUBES:
        FALTA.add(f"{ano}: {nome!r} -> {c}")
        return f"?{nome}"
    return c


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_oce.texto(RSSSF / f"{pagina}.html")]
    ls = [re.sub(r"(Faa|Hitia)['’¹´]a", r"\1a", l) for l in ls]   # apóstrofo no fim do nome do mandante = minuto
    # time "2" na tabela ("6.AS Tam. Punaruu 2   22  11 ..."): o "2" seria lido como a coluna de jogos; "_2" até ler a linha
    ls = [re.sub(r"^(\s*\d+\.\s*\D*?\S) 2(?=\s+\d+\s+\d)", r"\1_2", l) for l in ls]
    for (pg, n), (antes, depois, _m) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n - 1], f"{pagina}:{n} mudou: {ls[n - 1]!r}"
            ls[n - 1] = ls[n - 1].replace(antes, depois)
    # "[date?]" / "[dates?]": data desconhecida (o leitor comum tomava pelos autores do jogo de cima)
    ls = [re.sub(r"^\[dates?\s*\?\]$", "[date unknown]", l.strip()) if re.match(r"^\s*\[dates?\s*\?\]\s*$", l) else l for l in ls]
    # rodada com intervalo de datas ("Round 14 [Feb 15-17]"): o leitor comum dava o 1º dia a todos os jogos; sai a data e o
    # intervalo vai para a observação (FAIXA), com o texto da D-228 (revisão de 29/12/2026, RC5-385)
    for k, l in enumerate(ls):
        if (m := re.match(r"^(Round \d+)\s*\[([A-Z][a-z]{2}) (\d{1,2})-(\d{1,2})\]\s*$", l)):
            FAIXA[(pagina, k + 1)] = rsssf_oce.intervalo(f"{m[2]} {m[3]}-{m[4]}")[1]
            ls[k] = m[1]
    return tuple(ls)


FAIXA: dict[tuple[str, int], str] = {}


def _faixa(pag: str, n: int, ini: int) -> str:
    """Nota da rodada com intervalo de datas, para o jogo da linha n sem data: a rodada de cima, sem data no meio."""
    ls = linhas(pag)
    for k in range(n - 1, ini - 1, -1):
        s = ls[k - 1].strip()
        if (pag, k) in FAIXA:
            return FAIXA[(pag, k)]
        if s.startswith(("Round", "[")):
            return ""
    return ""


@dataclass
class J:
    fase: str
    m: str
    v: str
    nome_m: str
    nome_v: str
    gm: int | None
    gv: int | None
    data: str = ""
    rodada: int | None = None
    pen_m: int | None = None
    pen_v: int | None = None
    esp: str = ""           # "", wo, awd, abd, n/p
    vence: str = ""         # W.O. sem placar: quem venceu ("m"/"v"); "nenhum" = derrota para os dois
    estadio: str = ""
    fonte: str = "RSSSF"
    fonte_id: str = ""
    gols_texto: str = ""
    obs: list[str] = field(default_factory=list)
    pagina: str = ""
    gols_conta: tuple[int, int] | None = None   # só para a conferência (ver soma)


@dataclass
class Tab:
    fase: str
    fonte: str
    linhas: list[dict]
    usa: bool
    parcial: str = ""


def _ano(e: E, mes: int) -> int:
    return e.ai if e.af == e.ai or mes >= 8 else e.af   # a temporada vai de agosto/setembro a junho/julho


def _placar(j: rsssf_oce.Jogo) -> tuple[int | None, int | None, str, str, list[str]]:
    gm, gv, esp, vence, obs = j.gm, j.gv, "", "", []
    if j.especial in ("wo_m", "wo_v"):
        gm = gv = None
        esp, vence = "wo", j.especial[-1]
        obs.append("vitória sem placar (decisão fora de campo)")
    elif j.gm_of is not None:
        orig = re.search(r"originally (\d+)-(\d+)", j.nota)
        if orig:
            obs.append(f"placar em campo {orig[1]}-{orig[2]}")
        elif j.gm is not None and (j.gm, j.gv) != (j.gm_of, j.gv_of):
            obs.append(f"placar em campo {j.gm}-{j.gv}")
        if re.search(r"forfa", j.nota, re.I):
            obs.append("W.O. (forfait)")
        gm, gv, esp = j.gm_of, j.gv_of, "awd"
    elif j.especial == "abd" or re.search(r"abandon", j.nota, re.I) and j.especial:
        obs.append("abandonado" + (f" com {j.gm}-{j.gv}" if j.gm is not None else "") + "; não vale na tabela")
        gm = gv = None
        esp = "abd"
    elif j.especial in ("n/p", "anulado") or j.especial.startswith("ann"):
        orig = re.search(r"originally (\d+)-(\d+)", j.nota)
        obs.append("jogo anulado" + (f" (placar em campo {orig[1]}-{orig[2]})" if orig else ""))
        gm = gv = None
        esp = "n/p"
    elif j.especial:
        esp = j.especial
    return gm, gv, esp, vence, obs


def _gols(txt: str, gm: int | None, gv: int | None) -> tuple[list, list] | None:
    """Autores: os dois lados separados por ";" (Tahiti) ou por " - " (leitor da tah-1)."""
    if not txt or gm is None:
        return None
    t = re.sub(r"\s+", " ", txt.strip().strip("[]"))
    if t.count(";") == 1:
        a, b = t.split(";")
        casa, fora = autores._lado(a, False), autores._lado(b, False)
        if casa is not None and fora is not None and len(casa) == gm and len(fora) == gv:
            return casa, fora
        return None
    return autores.gols(t, gm, gv, "")


def ler_rs(e: E, f: F, trecho: tuple[str, int, int], com_jogos: bool, sem_res: list[str]) -> tuple[list[J], list[Tab]]:
    pag, ini, fim = trecho
    ls = linhas(pag)
    lidos, tabs = rsssf_oce.ler(list(ls[ini - 1:fim]), e.ai, e.af)
    jogos: list[J] = []
    for x in lidos if com_jogos else []:
        n = ini + x.linha
        if x.gm is None and not x.especial and x.gm_of is None:
            sem_res.append(f"{e.temporada}: {x.mandante} x {x.visitante} ({f.nome.lower()}; RSSSF {pag}, linha {n}: "
                           f"\"{x.texto.strip()}\")")
            continue
        gm, gv, esp, vence, obs = _placar(x)
        nota = re.sub(r"\s+", " ", x.nota).strip(" ;")
        intervalo = re.findall(r"data entre [^()]*\(a página dá só o intervalo\)(?:; data incerta \(a página: \"[^\"]*\"\))?", nota)   # do leitor comum (D-228)
        for x_ in intervalo:
            nota = re.sub(r"^[;\s]+|[;\s]+$", "", nota.replace(x_, ""))
        j = J(f.nome, clube(x.mandante, e.ai), clube(x.visitante, e.ai), x.mandante, x.visitante, gm, gv, rodada=x.rodada,
              pen_m=x.pen_m, pen_v=x.pen_v, esp=esp, vence=vence, fonte_id=f"rsssf:{pag}:{n}", gols_texto=x.gols_texto,
              obs=obs, pagina=pag)
        if x.data:
            j.data = f"{_ano(e, int(x.data[5:7]))}{x.data[4:]}"
        elif (fx := _faixa(pag, n, ini)):
            j.obs.append(fx)
        j.obs += intervalo
        if nota and not re.fullmatch(r"(aet|\d+-\d+ pen|aet, \d+-\d+ pen)", nota) and not esp:
            j.obs.append(f"RSSSF: {nota}")
        elif nota and esp in ("awd", "abd", "n/p", "wo"):
            j.obs.append(f"RSSSF: {nota}")
        if (c := CORRIGE.get((pag, n), ...)) is not ...:
            if c[0] is None:
                continue
            for k, val in c[0].items():
                setattr(j, k, val)
            j.obs.append(f"corrigido: {c[1]}")
        jogos.append(j)
    out_t, vistos = [], set()
    for tb in tabs:
        chave_tb = tuple((r["nome"], r["j"], r["gp"], r["gc"]) for r in tb.linhas)
        if chave_tb in vistos or not tb.linhas or re.search(r"at start", tb.secao or "", re.I):
            continue   # repetida, ou a tabela de partida do grupo do rebaixamento ("Table at start")
        vistos.add(chave_tb)
        rows = [{**r, "nome": r["nome"].replace("_2", " 2"), "clube": clube(r["nome"].replace("_2", " 2"), e.ai)}
                for r in tb.linhas]
        out_t.append(Tab(f.nome, f"RSSSF ({pag}, linha {ini + tb.linha})", rows, False, f.parcial))
    return jogos, out_t


def ler_ftf(e: E, f: F, sem_res: list[str]) -> tuple[list[J], list[Tab]]:
    arq = PASTA / "ftf" / f"{f.ftf}.html"
    temp, comp = f.ftf.split("_", 1)
    js = FTF.jogos(arq)
    rotulos = list(dict.fromkeys(x["rodada"] for x in js))
    jogos = []
    for x in js:
        m, v = clube(x["m"], e.ai), clube(x["v"], e.ai)
        if x["gm"] is None:
            if m in e.fora or v in e.fora:
                motivo = f"jogo do {m if m in e.fora else v}, que desistiu"
            elif any((y["m"], y["v"], y["rodada"]) == (x["m"], x["v"], x["rodada"]) and y["gm"] is not None for y in js):
                motivo = "remarcado: o mesmo jogo está de novo na rodada, com placar"
            else:
                motivo = "não disputado"
                e.faltam += 1
            sem_res.append(f"{e.temporada}: {m} x {v} ({x['rodada']}, {x['dia']:02d}/{x['mes']:02d}; FTF, jogo {x['id']}: "
                           f"sem placar no calendário; {motivo})")
            continue
        est = x["estadio"].title() if x["estadio"].isupper() else x["estadio"]
        j = J(f.nome, m, v, x["m"], x["v"], x["gm"], x["gv"], data=f"{_ano(e, x['mes'])}-{x['mes']:02d}-{x['dia']:02d}",
              rodada=rotulos.index(x["rodada"]) + 1 if f.tipo == "liga" else None, estadio=est, fonte="FTF",
              fonte_id=f"ftf:{temp}/{comp}:{x['id']}", pagina=f.ftf)
        if x["forf_m"] or x["forf_v"]:
            j.esp = "awd"
            j.obs.append(f"W.O.: o {m if x['forf_m'] else v} não compareceu (forfait na FTF); placar dado {x['gm']}-{x['gv']}")
        if m in e.fora or v in e.fora:
            quem = m if m in e.fora else v
            j.obs.append(f"jogo anulado: o {quem} desistiu da liga e os jogos dele saíram da tabela (FTF e RSSSF); placar em "
                         f"campo {x['gm']}-{x['gv']}" + (" (W.O.)" if j.esp else ""))
            j.gm = j.gv = None
            j.esp = "n/p"
        if (c := FTF_CORRIGE.get((f.ftf, x["id"]), ...)) is not ...:
            if c[0] is None:
                continue
            for k, val in c[0].items():
                setattr(j, k, val)
            j.obs.append(f"corrigido: {c[1]}")
        jogos.append(j)
    tabs = []
    cl = FTF.classement(arq)
    if cl and any(r["j"] for r in cl):
        rows = [{"pos": r["pos"], "nome": r["nome"], "clube": clube(r["nome"], e.ai), "j": r["j"], "v": r["v"], "e": r["e"],
                 "d": r["d"], "gp": r["gp"], "gc": r["gc"], "pts": r["pts"],
                 "obs": "; ".join(x for x in (f"bônus {r['bonus']}" if r["bonus"] else "",
                                              f"pénalités {r['penalites']}" if r["penalites"] else "") if x)} for r in cl]
        tabs.append(Tab(f.nome, f"FTF ({f.ftf})", rows, False))
    return jogos, tabs


def ler_fase(e: E, f: F, sem_res: list[str]) -> tuple[list[J], list[Tab]]:
    jogos, tabs = [], []
    if f.rs:
        j_, t_ = ler_rs(e, f, f.rs, not f.so_tabela, sem_res)
        jogos += j_
        tabs += t_
    if f.ftf:
        j_, t_ = ler_ftf(e, f, sem_res)
        jogos += j_
        tabs += t_
    if f.tab_rs:
        _, t_ = ler_rs(e, f, f.tab_rs, False, [])
        tabs += t_[-1:]
    principal = [t for t in tabs if t.fonte.startswith("FTF" if f.tabela == "ftf" else "RSSSF")]
    if principal:
        principal[-1].usa = True
    return jogos, tabs


# ------------------------------------------------------------------------------------------------ conferência

def soma(jogos: list[J], wo_gols: bool = True) -> dict[str, list[int]]:
    s: dict[str, list[int]] = defaultdict(lambda: [0] * 6)
    for j in jogos:
        if j.esp in ("abd", "n/p"):
            continue
        a, b = s[j.m], s[j.v]
        a[0] += 1
        b[0] += 1
        if j.gols_conta:   # a tabela conta gols de um jogo sem placar oficial (derrota para os dois, 2008/09)
            a[4] += j.gols_conta[0]
            a[5] += j.gols_conta[1]
            b[4] += j.gols_conta[1]
            b[5] += j.gols_conta[0]
        if j.gm is not None and j.esp == "awd" and not wo_gols and "forfait na FTF" in " ".join(j.obs):
            a[1 if j.gm > j.gv else 3] += 1
            b[1 if j.gv > j.gm else 3] += 1
            continue
        if j.gm is None:   # W.O. sem placar
            if j.vence == "m":
                a[1] += 1
                b[3] += 1
            elif j.vence == "v":
                b[1] += 1
                a[3] += 1
            else:
                a[3] += 1
                b[3] += 1
            continue
        a[4] += j.gm
        a[5] += j.gv
        b[4] += j.gv
        b[5] += j.gm
        if j.gm > j.gv:
            a[1] += 1
            b[3] += 1
        elif j.gm < j.gv:
            b[1] += 1
            a[3] += 1
        else:
            a[2] += 1
            b[2] += 1
    return s


def base(e: E) -> F:
    """A fase da própria 2ª divisão (fase única ou fase regular)."""
    return next((f for f in e.fases if f.nome in (UNICA, REGULAR)), None)


def conferir(e: E, jogos: list[J], tabs: list[Tab]) -> list[tuple[Tab, str, list, list]]:
    """Cada tabela de fase com jogos contra a soma dos jogos (a fase e, se acumula, a anterior)."""
    difs = []
    for k, f in enumerate(e.fases):
        js = [j for j in jogos if j.fase == f.nome]
        if not js or f.tipo != "liga":
            continue
        if f.acumula:
            js = js + [j for j in jogos if j.fase == base(e).nome]
        s, s_wo = soma(js), soma(js, wo_gols=False)
        for t in tabs:
            if t.fase != f.nome or t.parcial:
                continue
            ss = s_wo if f.wo_sem_gols and t.fonte.startswith("FTF") else s
            for r in t.linhas:
                tab = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]]
                if ss.get(r["clube"]) != tab:
                    difs.append((t, r["clube"], tab, ss.get(r["clube"])))
    return difs


# ------------------------------------------------------------------------------------------------ montagem

def classificacao(e: E, tabs: list[Tab]) -> list[dict]:
    usa = {t.fase: t for t in tabs if t.usa}
    base = next((f for f in e.fases if f.nome in (UNICA, REGULAR) and f.nome in usa), None)
    if base is None:
        if e.sem_campeao:
            return []
        nomes = e.top or [e.campeao] + ([e.vice] if e.vice else [])
        return [{"clube": c, "j": None, "v": None, "e": None, "d": None, "gp": None, "gc": None, "pts": None,
                 "fonte": "RSSSF (top-3 sem números)" if e.top else "RSSSF (só o campeão" + (" e o vice)" if e.vice else ")"),
                 "obs": ""} for c in nomes]
    t0 = usa[base.nome]
    cls = [{**r, "fonte": t0.fonte, "obs": r["obs"]} for r in t0.linhas]
    for f in e.fases:
        if f is base or f.nome in MISTAS or f.nome not in usa:
            continue
        t = usa[f.nome]
        nomes = {r["clube"] for r in t.linhas}
        slots = sorted(i for i, r in enumerate(cls) if r["clube"] in nomes)
        assert len(slots) == len(t.linhas), (e.temporada, f.nome)
        for i, r in zip(slots, t.linhas):
            cls[i] = {**r, "fonte": t.fonte, "obs": f"campanha no {f.nome.lower()}" if f.nome != REBAIX else
                      "campanha no grupo do rebaixamento (somando a fase regular)" if f.acumula else
                      "campanha no grupo do rebaixamento"} | ({"obs2": r["obs"]} if r["obs"] else {})
    notas_rs = {}   # anos da FTF: a nota da RSSSF ("Promoted", "Ineligible for promotion") vai junto
    for t in tabs:
        if not t.usa and t.fonte.startswith("RSSSF"):
            for r in t.linhas:
                notas_rs[(t.fase, r["clube"])] = _obs_rsssf(r["obs"])
    for r in cls:
        o = [x for x in (r.get("obs"), _obs_rsssf(r.get("obs2", ""))) if x] if "obs2" in r else [_obs_rsssf(r.get("obs", ""))]
        if r["fonte"].startswith("FTF"):
            fase = next(t.fase for t in tabs if t.fonte == r["fonte"])
            o.append(notas_rs.get((fase, r["clube"]), "") and f"RSSSF: {notas_rs[(fase, r['clube'])]}")
        r["obs"] = re.sub(r"\s+", " ", "; ".join(x for x in o if x)).strip(" ;")
    return cls


_TRADUZ = [(r"ineligible for promotion", "sem direito ao acesso"), (r"promotion playoff", "foi ao playoff de acesso"),
           (r"relegation playoff", "foi à barragem para não cair"), (r"promoted", "subiu"), (r"relegated", "caiu"),
           (r"play in", "foi ao play-in"), (r"play down", "foi ao play-down"), (r"triangulaire", "foi ao triangular"),
           (r"champions", "")]


def _obs_rsssf(s: str) -> str:
    """Nota da linha da tabela da RSSSF -> observação: sai o que já está nas colunas (bônus "[2]", punição "(-2)", "[-1]",
    confronto direto "[2 1 0 1 3-3 5]", média "[3.50]") e as marcas de rodapé ("[R]", "[P]", "[N]", "[TAC]"); o resto em
    português. As notas da FTF ("bônus 2", "pénalités 1") ficam como estão."""
    if not s or re.match(r"^(bônus|pénalités)", s):
        return s or ""
    s = re.sub(r"\[[^\]]*\]|\{[^}]*\}|\(\s*-?\d+\s*\)", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for rx, pt in _TRADUZ:
        s = re.sub(rf"\b{rx}\b", pt, s, flags=re.I)
    return re.sub(r"\s+", " ", s).strip(" ;,")


def formato(e: E, fases_com: list[str], ncl: dict[str, int]) -> str:
    if not fases_com:
        return "só o campeão (sem jogos nem tabela)" if not e.sem_campeao else "sem jogos nem tabela"
    partes = ["só o campeão e o vice da liga"] if base(e) is None and e.campeao else []
    for f in fases_com:
        n = ncl.get(f)
        txt = DESC[f] + (f" ({n} clubes" + (f", {e.turnos}" if e.turnos and f in (UNICA, REGULAR) else "") + ")" if n and
                         f not in (BARRAGEM, BAR_DH, BAR_DD) else f" ({e.turnos})" if e.turnos and f in (UNICA, REGULAR) else "")
        partes.append(txt)
    txt = " + ".join(partes)
    if e.pontos:
        txt += f"; {e.pontos[0]} pontos por vitória, {e.pontos[1]} por empate e {e.pontos[2]} por derrota"
    return f"jogos incompletos: {txt}" if e.incompleta else txt


def comparar(e: E, f: F, fj: list[J]) -> list[str]:
    """Jogos da RSSSF contra os da FTF (mesmo mandante e visitante): placar e data."""
    rj, _ = ler_rs(e, f, f.compara_rs, True, [])
    pool: dict[tuple[str, str], list[J]] = defaultdict(list)
    for j in fj:
        pool[(j.m, j.v)].append(j)
    out = []
    pl = lambda j: f"{j.gm}-{j.gv}" if j.gm is not None else j.esp or "sem placar"
    for r in rj:
        cand = pool.get((r.m, r.v), [])
        if not cand:
            out.append(f"só na RSSSF: {r.m} {pl(r)} {r.v} ({r.data or 'sem data'}; {r.fonte_id})")
            continue
        best = next((c for c in cand if c.data == r.data), None) or             next((c for c in cand if (c.gm, c.gv) == (r.gm, r.gv)), None) or cand[0]
        cand.remove(best)
        if (best.gm, best.gv) != (r.gm, r.gv) and not (best.esp == "awd" and r.esp in ("awd", "wo")):
            out.append(f"placar: {r.m} x {r.v} ({best.data}): FTF {pl(best)}, RSSSF {pl(r)} ({r.fonte_id})")
        elif best.data != r.data and r.data:
            out.append(f"data: {r.m} x {r.v}: FTF {best.data}, RSSSF {r.data} ({r.fonte_id})")
    for rest in pool.values():
        for c in rest:
            out.append(f"só na FTF: {c.m} {pl(c)} {c.v} ({c.data}; {c.fonte_id})")
    return out


def montar(e: E) -> dict:
    sem_res: list[str] = []
    jogos, tabs = [], []
    for f in e.fases:
        j_, t_ = ler_fase(e, f, sem_res)
        jogos += j_
        tabs += t_
    cls = classificacao(e, tabs)
    compara = []
    for f in e.fases:
        if f.compara_rs:
            compara += comparar(e, f, [j for j in jogos if j.fase == f.nome])
    campeao = None if e.sem_campeao else (cls[0]["clube"] if cls else e.campeao)
    if e.campeao and campeao != e.campeao:
        raise AssertionError((e.temporada, campeao, e.campeao))
    vice = cls[1]["clube"] if campeao and len(cls) > 1 else (e.vice if campeao else None)
    todas = conferir(e, jogos, tabs)
    difs = [x for x in todas if x[0].usa]     # a tabela que vale (conferencia.csv)
    difs2 = [x for x in todas if not x[0].usa]   # a outra tabela publicada (só no relatório)
    fases_com = [f.nome for f in e.fases if any(j.fase == f.nome for j in jogos) or any(t.fase == f.nome for t in tabs)]
    ncl = {}
    for f in fases_com:
        ts = [t for t in tabs if t.fase == f and t.usa] or [t for t in tabs if t.fase == f]
        if ts:
            ncl[f] = len(ts[-1].linhas)
    return {"e": e, "jogos": jogos, "tabs": tabs, "cls": cls, "campeao": campeao, "vice": vice, "difs": difs,
            "sem_res": sem_res, "difs2": difs2, "compara": compara, "fases": list(dict.fromkeys(fases_com)), "ncl": ncl}


def _tah1() -> dict[int, set[str]]:
    """Clubes da tah-1 por ano de início da temporada (do pacote da tah-1)."""
    ini = {r["temporada"]: int(r["ano_inicio"]) for r in csv.DictReader(open(RAIZ / "data/coleta/tah-1/pacote/edicoes.csv",
                                                                               encoding="utf-8"))}
    out: dict[int, set[str]] = defaultdict(set)
    for r in csv.DictReader(open(RAIZ / "data/coleta/tah-1/pacote/partidas.csv", encoding="utf-8")):
        out[ini[r["temporada"]]].update((r["mandante"], r["visitante"]))
    for r in csv.DictReader(open(RAIZ / "data/coleta/tah-1/pacote/classificacao_final.csv", encoding="utf-8")):
        out[ini[r["temporada"]]].add(r["clube"])
    return out


_T1 = None


def subiu(clube: str, e) -> bool:
    """O clube que está na tah-1 da temporada seguinte e não na desta (revisão de 23/12/2026, TAH2-001): todo promovido
    leva a situação "acesso", também o vice (o painel só mostra como "subiu" quem tem a marca)."""
    global _T1
    _T1 = _T1 if _T1 is not None else _tah1()
    # só com as duas temporadas da tah-1 conhecidas (a deste ano e a do ano seguinte; 1964-1966 e 1972 só com o campeão)
    atual, seguinte = _T1.get(e.ai, set()), _T1.get(e.ai + 1, set())
    return len(atual) > 2 and len(seguinte) > 2 and clube in seguinte and clube not in atual and not clube.endswith(" B")


def situacao(r: dict, d: dict) -> str:
    e = d["e"]
    if r["clube"] == d["campeao"]:
        return "campeao"
    if r["clube"] in e.promovidos or subiu(r["clube"], e):
        return "acesso"
    if r["clube"] == d["vice"]:
        return "vice"
    if r["clube"] in e.rebaixados:
        return "rebaixado"
    return ""


def esperados(d: dict) -> int:
    n = 0
    e = d["e"]
    for k, f in enumerate(e.fases):
        js = [j for j in d["jogos"] if j.fase == f.nome]
        t = next((t for t in d["tabs"] if t.fase == f.nome and t.usa and not t.parcial), None)
        if t and js and f.tipo == "liga":
            n += sum(r["j"] for r in t.linhas) // 2
            if f.acumula:
                t0 = next(t for t in d["tabs"] if t.fase == base(e).nome and t.usa)
                nomes = {r["clube"] for r in t.linhas}
                n -= sum(r["j"] for r in t0.linhas if r["clube"] in nomes) // 2
            n += sum(1 for j in js if j.esp in ("abd", "n/p"))
        else:
            n += len(js)
    return n


def _csv(arq: str, cab: list[str], linhas_: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas_)


def _v(x) -> str:
    return "" if x is None else x


def _wiki() -> dict[str, str | None]:
    """Lista "Recent champions" da Wikipédia ("Tahiti Ligue 2"), só para conferir: temporada -> clube (None = unknown)."""
    out = {}
    txt = (PASTA / "wikipedia" / "liga.wiki").read_text(encoding="utf-8")
    for m in re.finditer(r"^\*\s*(?:\[\[[^|\]]*\|)?(\d{4})[–-](\d{2})\]?\]?:\s*(.*)$", txt, re.M):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", m[3])
        nome = re.sub(r"\s*\(\d+\)|\{\{.*?\}\}|<ref.*$|''", "", nome).strip()
        out[f"{m[1]}/{m[2]}"] = None if nome.lower() == "unknown" else _clube(nome.replace("A.S.", "AS"), int(m[1]))
    return out


WIKI = _wiki()
MOOREA = {"AS Tamarii Temanava", "AS Tiare Tahiti"}


def gravar(eds: list[dict]) -> None:
    PACOTE.mkdir(parents=True, exist_ok=True)
    nomes_fonte: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    ed_l, fa_l, pa_l, go_l, cl_l, tp_l, co_l = [], [], [], [], [], [], []
    # os autores dos gols das páginas de jogo da FTF, pelo número do jogo do calendário (revisão de 25/12/2026)
    ftf_gols = {x["id"]: x for x in ftf_jogos.carregar(AQUI.parent.parent / "data" / "coleta" / "tah-2" / "ftf")}
    for d in eds:
        e = d["e"]
        n_gols = n_autor = 0
        for n, j in enumerate(d["jogos"], 1):
            pid = f"{e.temporada.replace('/', '-')}-{n:04d}"
            nomes_fonte[j.m][f"{j.fonte.lower()}:{j.nome_m}"].append(e.ai)
            nomes_fonte[j.v][f"{j.fonte.lower()}:{j.nome_v}"].append(e.ai)
            sep = _gols(j.gols_texto, j.gm, j.gv) if j.gols_texto and j.esp in ("",) else None
            if j.gm is not None:
                n_gols += j.gm + j.gv
            if sep:
                for lado, cg in ((sep[0], j.m), (sep[1], j.v)):
                    for jog, mi, ac, tipo in lado:
                        go_l.append([pid, cg, jog, _v(mi), ac or "", tipo, "RSSSF"])
                n_autor += j.gm + j.gv
            elif j.esp in ("",) and j.gm is not None and j.fonte_id.startswith("ftf:") and                     (x := ftf_gols.get(j.fonte_id.rsplit(":", 1)[1])) and x["gols"] is not None and (x["gm"], x["gv"]) == (j.gm, j.gv):
                for mi, ac, lado, jog, tipo in x["gols"]:
                    go_l.append([pid, j.m if lado == "m" else j.v, ftf_jogos.nome(jog), mi, "" if ac is None else ac, tipo, "FTF"])
                n_autor += j.gm + j.gv
            pa_l.append([pid, e.temporada, j.fase, "", _v(j.rodada), j.data, "", j.m, j.v, _v(j.gm), _v(j.gv), _v(j.pen_m),
                         _v(j.pen_v), j.esp, j.estadio, "", "", j.fonte, j.fonte_id, j.gols_texto if j.gols_texto and not sep else "",
                         "; ".join(j.obs)])
        d["n_gols"], d["n_autor"] = n_gols, n_autor
        for k, f in enumerate([f for f in e.fases if f.nome in d["fases"]], 1):
            js = [j for j in d["jogos"] if j.fase == f.nome]
            pares = Counter(frozenset((j.m, j.v)) for j in js)
            serie = "pontos_corridos" if f.tipo == "liga" else ("ida_volta" if pares and max(pares.values()) > 1 or
                                                                   e.ai <= 1971 else "jogo_unico")   # 1970: a volta sem resultado
            fa_l.append([e.temporada, k, f.nome, f.tipo, "", serie, CRITERIO[f.nome]])
        for r in d["cls"]:
            nomes_fonte[r["clube"]]
        pts = e.pontos
        for k, r in enumerate(d["cls"], 1):
            aj = r["pts"] - (pts[0] * r["v"] + pts[1] * r["e"] + pts[2] * r["d"]) if pts and r["pts"] is not None else None
            cl_l.append([e.temporada, k, r["clube"], _v(r["j"]), _v(r["v"]), _v(r["e"]), _v(r["d"]), _v(r["gp"]), _v(r["gc"]),
                         _v(r["pts"]), aj or "", situacao(r, d), r["fonte"], r["obs"]])
        for t in d["tabs"]:
            for k, r in enumerate(t.linhas, 1):
                nomes_fonte[r["clube"]][f"{t.fonte.split()[0].lower()}:{r['nome']}"].append(e.ai)
                tp_l.append([e.temporada, t.fase, "", r["pos"] or k, r["nome"], r["clube"], r["j"], r["v"], r["e"], r["d"],
                             r["gp"], r["gc"], r["pts"], t.fonte + (f" ({t.parcial})" if t.parcial else "")])
        if d["campeao"]:
            nomes_fonte[d["campeao"]]
        n_clubes = d["ncl"].get(base(e).nome) if base(e) else None
        n_clubes = n_clubes or e.num_clubes
        fontes = sorted({j.fonte for j in d["jogos"]} | {t.fonte.split()[0] for t in d["tabs"]} | {"RSSSF"})
        obs = [x for x in (e.obs,) if x]
        if e.faltam:
            obs.append(f"{e.faltam} jogo(s) da liga não disputado(s) (sem placar na fonte)")
        ed_l.append([e.temporada, e.ai, e.af, e.nome, _v(n_clubes), *(e.pontos or ("", "", "")),
                     formato(e, d["fases"], d["ncl"]), d["campeao"] or "", d["vice"] or "", "", " + ".join(fontes),
                     "; ".join(obs), ""])
        ndif = len({id(t) for t, *_ in d["difs"]})
        nconf = len({id(t) for t in d["tabs"] if t.usa and not t.parcial and any(j.fase == t.fase for j in d["jogos"]) and
                     next(f for f in e.fases if f.nome == t.fase).tipo == "liga"})
        wc = WIKI.get(e.temporada)
        ob = [f"campeão {d['campeao']}" if d["campeao"] else "sem campeão (D-31)"]
        if e.temporada in WIKI:
            ob.append(f"Wikipédia: {wc or 'unknown'}" + ("" if wc in (d["campeao"], None) else
                      " (campeão de Mooréa: a lista da Wikipédia mistura as ligas)" if wc in MOOREA else " (diverge)"))
        if ndif:
            ob.append("divergências: " + "; ".join(f"{c} {t.fonte}: tabela {tab}, jogos {calc}" for t, c, tab, calc in d["difs"][:6]))
        if e.incompleta:
            ob.append(e.incompleta)
        co_l.append([e.temporada, len(d["jogos"]), esperados(d) if d["jogos"] else "", nconf, ndif, n_gols, n_autor, "; ".join(ob)])
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    # uma grafia só por jogador nas três ligas do Taiti: a da RSSSF, sem olhar acento, hífen e espaço (RC5-249, RC5-384)
    print("nomes da FTF com a grafia da RSSSF:", ftf_jogos.unificar(go_l, 2, 6, "tah-2"))
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes_fonte):
        cidade, ilha = CLUBES[c]
        nf = []
        for k, anos in sorted(nomes_fonte[c].items()):
            a = sorted(set(anos))
            nf.append(f"{k}:{a[0]}" + (f"-{a[-1]}" if a[-1] != a[0] else ""))
        if not nf:
            nf.append(f"rsssf:{c}:" + str(min(d['e'].ai for d in eds if c in {r['clube'] for r in d['cls']} | {d['campeao']})))
        clubes_l.append([c, ilha, cidade, "TAH", "|".join(nf)])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Segunda Divisão Taitiana", "nome_curto": "Taitiano 2ª div.", "tipo": "liga", "nivel": 2,
            "pais": "TAH", "pais_nome": "Taiti", "regiao": None, "confederacao": "OFC", "rotulo_painel": "Taitiano 2ª divisão",
            "menu_painel": "Taiti · 2ª divisão", "do_painel": "da 2ª divisão taitiana", "o_painel": "a 2ª divisão taitiana",
            "observacao": "2ª divisão da ilha de Tahiti (Polinésia Francesa), abaixo da 1ª divisão, de 1965 a 2025/26, com "
                          "muitos nomes: Première Division, Division 1, Division d'Excellence, Division 2, Ligue Vini e Ligue 2. "
                          "Até 2004/05 quase só o campeão; jogos de 2005/06 a 2014/15 (RSSSF) e de 2017/18 a 2025/26 (FTF). "
                          "Entram os playoffs mistos e as barragens com a 1ª divisão; o campeão é o 1º da 2ª divisão, mesmo "
                          "quando é um time B sem direito ao acesso. Em 2026/27 a liga acabou: os clubes foram para a 1ª."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    return clubes_l


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    eds = [montar(e) for e in EDICOES]
    assert not FALTA, "clubes sem regra: " + " | ".join(sorted(FALTA))
    clubes_l = gravar(eds)
    relatorio(eds, clubes_l)
    for d in eds:
        print(f"{d['e'].temporada}: {len(d['jogos'])} jogos ({esperados(d) if d['jogos'] else 0} esperados), "
              f"{d['n_autor']}/{d['n_gols']} com autor, campeão {d['campeao']}, vice {d['vice']}, "
              f"difs {len(d['difs'])}, sem resultado {len(d['sem_res'])}")
        for t, c, tab, calc in d["difs"]:
            print("    DIF", t.fonte, c, "tabela", tab, "jogos", calc)


DECISOES_ESCOPO = [
    "só a 2ª divisão da ilha de Tahiti, de 1965 a 2025/26, numa parte só (alternativa A); Mooréa, Huahine, Raiatea, Nuku Hiva "
    "e as Marquesas fora, como na tah-1; a Deuxième Division / Division 3 e as copas da 2ª divisão fora",
    "anos só com o campeão ou o promovido entram como \"só o campeão\": 1965, 1968 (o promovido Arue), 1985, 1999/00, "
    "2001/02 e 2002/03 (o promovido Tamarii Faa'a)",
    "campeão = o 1º da tabela final, mesmo time B sem direito ao acesso (AS Tefana B em 2014/15, 2015/16, 2022/23 e 2024/25), "
    "com o promovido na observação",
    "playoffs mistos (2008/09, 2009/10, 2011/12, 2012/13, 2013/14, 2014/15) e barragens com a 1ª divisão como fase final",
    "times B e 2 como um clube à parte com o sufixo \"B\" (\"AS Tefana B\", o nome da tah-copa)",
    "2019/20: campeão o Excelsior, pela média de pontos da RSSSF (a tabela que vale nessa temporada); os jogos com placar da "
    "FTF; \"jogos incompletos\"",
    "2017/18 a 2025/26: a FTF é a fonte principal (jogos e o classement), conferida com a tabela da RSSSF; em 2023/24, a "
    "única com os jogos nas duas, vale a FTF",
]
DECISOES_AGENTE = [
    "2003/04 (só os dois promovidos, Central Sport e Vairao) e 2004/05 (só o líder do meio da temporada): sem campeão (D-31); "
    "2011/12 (só a tabela do playoff misto): sem campeão",
    "nos anos com playoff misto, o campeão é o 1º da fase da própria 2ª divisão; a classificação segue a fase regular, com a "
    "ordem do grupo do rebaixamento / play-down (e do play-in, só da 2ª, em 2020/21) para quem jogou essas fases; os clubes "
    "da 1ª divisão não entram na classificação",
    "as barragens com a 3ª divisão (1969-1971 e 2016/17) entram também, como fase final",
    "jogos dos clubes que desistiram (Teva FC 2018/19, Vaiete 2019/20, Mataiea B e Pirae B 2021/22, Pirae B 2022/23): "
    "\"n/p\", com o placar de campo na observação (a FTF e a RSSSF os tiraram da tabela)",
    "2021/22: o Arue x Dragon B de 08/04 (1-2), jogado de novo em 07/05 (4-3), fica \"n/p\"; o Vaiete x Arue de 03/07 (2-2) "
    "vale (está no classement da FTF; a RSSSF o dá como anulado); o classement da FTF conta os W.O. sem os 3 gols",
    "2022/23: o Arue x Manu-Ura que a RSSSF dá como anulado vale (FTF)",
    "1965: a classificação traz o top-3 da RSSSF sem números (como o 1968 da tah-1); 1999/00 e 2001/02: campeão e vice",
    "\"A.S.P.T.\" (1969-1971) = AS PTT (a RSSSF: \"A.S.P.T. aka A.S. Postes\"); \"Paea\" (1969-1971) = AS Manu-Ura",
    "W.O. da FTF (\"(FORF)\"): \"awd\" com o placar dado (3-0)",
    "rodada com intervalo de datas (\"Round 14 [Feb 15-17]\", 2007/08): os jogos ficam sem data, com o intervalo na "
    "observação",
]


def relatorio(eds: list[dict], clubes_l: list) -> None:
    import explicacoes as ex
    tot_j = sum(len(d["jogos"]) for d in eds)
    out = ["# Coleta: Segunda Divisão Taitiana (`tah-2`)", "",
           "Gerado por `python coleta/tah-2/importar.py`. Pacote em `data/coleta/tah-2/pacote/`.", "", "## Resumo", "",
           f"- {len(eds)} edições (1965 a 2025/26), {sum(1 for d in eds if d['jogos'])} com jogos; {tot_j} jogos, "
           f"{sum(d['n_gols'] for d in eds)} gols, {sum(d['n_autor'] for d in eds)} com autor; {len(clubes_l)} clubes.",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/tah-2/importar.py`): só a 2ª divisão de "
           "Tahiti; playoffs mistos e barragens com a 1ª divisão como fase final; campeão = o 1º da 2ª divisão, mesmo time B "
           "sem direito ao acesso; Mooréa e as outras ilhas fora.",
           "- Pontuação: 3-2-1 (vitória, empate, derrota) em 1969-1971 e 2007/08; 4-2-1 nos outros anos com tabela. A "
           "classificação traz os pontos oficiais; `ajuste_pontos` = bônus e punições.", "",
           "## Fontes", "",
           "- **RSSSF** (`data/coleta/tah-2/rsssf/`, cópias das páginas da tah-1 e a tahiti65 baixada na pesquisa): tabelas e "
           "jogos da 2ª divisão no fim de cada página de temporada; as barragens e os playoffs mistos na seção da 1ª divisão.",
           "- **FTF** (`data/coleta/tah-2/ftf/`, `baixar_ftf.py`; `ftf.py` lê): o calendário oficial de 2015/16 a 2025/26 (data, "
           "estádio, placar, W.O.), o play-in, o play-down e as barragens; o \"Classement\" da FTF é a tabela oficial (de "
           "2017/18 em diante). Os autores dos gols (com o minuto) vêm da página de cada jogo da FTF (`ftf_jogos.py`, cache em "
           "`data/cache/ftf-tah/`, resumo em `ftf/gols_*.json`), quando a cronologia fecha com o placar e com o resumo dos "
           "autores da página (revisão de 25/12/2026); uma grafia só por jogador nas três ligas do Taiti (a da RSSSF, sem olhar "
           "acento, hífen e espaço) e o gol da ficha desativada da FTF (\"Ne Pas Utilisé\") sem autor (revisão de 29/12/2026, "
           "RC5-383 e RC5-384).",
           "- **Wikipédia** (`data/coleta/tah-2/wikipedia/liga.wiki`, \"Tahiti Ligue 2\"): só para conferir; a lista de campeões "
           "mistura os de Mooréa (Temanava, Tiare Tahiti) com os de Tahiti.", "",
           "## Decisões", "", "Do escopo (aprovado pelo Guilherme em 23/12/2026, a recomendação da pesquisa):", "",
           *[f"- {x}" for x in DECISOES_ESCOPO], "", "Do agente (onde a pesquisa não dizia; a opção mais conservadora):", "",
           *[f"- {x}" for x in DECISOES_AGENTE], "",
           "## Correções", ""]
    for k, (a, b, m) in ex.CONSERTA_TEXTO.items():
        out.append(f"- `{k[0]}`, linha {k[1]}: \"{a}\" -> \"{b}\": {m}.")
    for k, v in list(ex.CORRIGE.items()) + list(ex.FTF_CORRIGE.items()):
        out.append(f"- `{' / '.join(str(x) for x in k)}`: {v[1]}.")
    if not (ex.CONSERTA_TEXTO or ex.CORRIGE or ex.FTF_CORRIGE):
        out.append("- nenhuma.")
    out += ["", "## Edição a edição", "",
            "| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |",
            "|---|---|---|---|---|---|---|---|---|"]
    for d in eds:
        e = d["e"]
        out.append(f"| {e.temporada} | {formato(e, d['fases'], d['ncl'])} | {len(d['jogos'])} | "
                   f"{esperados(d) if d['jogos'] else 0} | {d['n_gols']} | {d['n_autor']} | {d['campeao'] or '-'} | "
                   f"{d['vice'] or '-'} | {e.obs} |")
    out += ["", "## Conferência com as tabelas", ""]
    alguma = False
    for d in eds:
        for t, c, tab, calc in d["difs"]:
            alguma = True
            out.append(f"- {d['e'].temporada}, {t.fase.lower()}, {c}: {t.fonte} dá {tab}, os jogos somam {calc}.")
    if not alguma:
        out.append("- a tabela que vale (a da RSSSF até 2016/17; a da FTF de 2017/18 em diante, salvo 2019/20 e o play-down "
                   "de 2020/21, pela RSSSF) fecha com os jogos em todas as fases com jogos.")
    out += ["", "## A outra tabela publicada (só para registro)", ""]
    d2 = [(d["e"].temporada, x) for d in eds for x in d["difs2"]]
    out += [f"- {tp}, {t.fase.lower()}, {c}: {t.fonte} dá {tab}, os jogos somam {calc}." for tp, (t, c, tab, calc) in d2] or \
        ["- nenhuma diferença."]
    out += ["", "Explicação: 2020/21, o classement do play-down na FTF parou na 4ª rodada; 2021/22, a RSSSF anula o Vaiete x "
            "Arue de 03/07 (\"remaining match apparently declared void\"), que a FTF conta; 2022/23, a RSSSF anula um Arue x "
            "Manu-Ura que a FTF conta.", "", "## RSSSF x FTF, jogo a jogo (2023/24, a única temporada com os jogos nas duas)", ""]
    cp = [(d["e"].temporada, x) for d in eds for x in d["compara"]]
    out += [f"- {tp}: {x}" for tp, x in cp] or ["- iguais."]
    out += ["", "## Jogos sem resultado na fonte (fora do pacote)", ""]
    sr = [x for d in eds for x in d["sem_res"]]
    out += [f"- {x}" for x in sr] or ["- nenhum."]
    out += ["", "## O que não deu para coletar", "",
            "- 1948-1964, 1966-1967, 1972-1984, 1986-1998/99, 2000/01 e 2010/11: nenhuma fonte.",
            "- Jogos de 1965-1985, 1999/00-2004/05 e 2011/12 (só campeão, promovidos ou a tabela); a fase 2 "
            "de 2013/14 só com a tabela de 1º de maio; a Super Ligue Vini de 2012/13 parou antes do fim.",
            "- Autores dos gols dos jogos em que a cronologia da FTF não fecha com o placar (ou a página deu erro); hora, público "
            "e cartões.", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")


if __name__ == "__main__":
    main()
