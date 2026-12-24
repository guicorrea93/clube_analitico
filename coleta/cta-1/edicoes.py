"""Edições do campeonato da República Centro-Africana (cta-1): de 1968 a 2024/25, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões): a liga da lista principal
da RSSSF (tablesc/cafrchamp.html, "since independence"; o Championnat National de D1 e a Ligue de Bangui a partir de
2009), de 1968 a 2024/25: 52 edições, 49 com campeão e 3 sem (1998, invalidado com duas rodadas por jogar; 2002, anulado
em outubro; 2019/20, abandonado pela Covid-19). Decisões do Guilherme:
- de 2020/21 a 2023/24 a cta-1 é a Ligue de Bangui (a lista principal); o Championnat National (o campeão de Bangui contra
  os campeões regionais, uma lista à parte da RSSSF, 2021 a 2024) fica de fora, só na observação;
- 1998 entra sem campeão, só com a observação (o [Bak 01] dá o ASDR Fatima); 2002 entra sem campeão, com o jogo que se
  conhece;
- 1969, 1970 e 1972 (em branco na RSSSF; a Wikipédia fr dá o Anges de Fatima, sem fonte) ficam de fora, como 1987 e 2007
  ("not known");
- a Super Ligue 2025/26 (nacional, desde abril de 2026) fica de fora até a RSSSF publicar a página (cafr2026);
- rótulos como as páginas: "1993/94" (a lista diz 1994), "2018/19" (a lista diz 2019) e "2015/16" (a seção da página;
  o título diz 2015); a 1993 (dez/1992 a set/1993) e a 1993/94 são edições diferentes, como a 2016 e a 2016/17;
- 2020/21: os dois grupos e o playoff Red Star x DFC8 entram como fases; o DFC8 é o campeão;
- 2003 (a fase final abandonada; a federação declarou o Tempête campeão como líder) e 2001 (parado por uma greve de
  árbitros; campeão o Olympique Réal): o campeão da lista, os grupos parciais de 2003 como 1ª fase e os 3 jogos da fase
  final;
- identidade pela RSSSF (clubes_cta.py); a era colonial (1958, a Tempête Mocaf de Ubangi-Shari) fica de fora.
Ficam de fora também 2013 (cancelada antes de começar), 2014/15 ("not held"), a 2026/27, as copas e a 2ª divisão.

Rótulos: ano civil de 1968 a 2012 (mais a 1993/94) e duas metades de 2013/14 em diante, menos a 2016 (ano civil, de abril
a novembro de 2016, entre a 2015/16 e a 2016/17).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (cafr81 ... cafr09, cafr2010 ... cafr2025; de 1968 a
1980, em 1983, de 1985 a 1992 e de 1995 a 1998 não há página com a liga: só o campeão da lista). trechos: [(página, linha
inicial, linha final)], por linha, porque as páginas de 2020/21 em diante põem o Championnat National antes da Ligue de
Bangui e todas repetem os títulos num índice no topo. O ogol ("Campeonato da Rep. Centro Africana") só tem jogos da liga
na edição "2004" (a fase final de 2003): 2ª fonte, casado em outras_fontes.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
SLUG = "cta-1"
PASTA_DADOS = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA_DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"

# título que encerra o trecho da 1ª divisão numa página de temporada: as copas, a 2ª divisão ou outra competição (as
# notas "NB: ..." não)
FIM_PADRAO = (r"^(?![\d\s])(?!NB\b)(?:[^\[(]*\b(?-i:Cup|Cups|Coupe|Tournoi|Tournament|Deuxi[èe]me Division|"
              r"Division 2|Second Level)\b|list of champions|About this document)")


@dataclass
class Edicao:
    temporada: str                      # "1968", "1993/94", "2024/25"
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
    matriz: str | None = None                                     # (não usado)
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


# os anos de campeão desconhecido (1969, 1970, 1972, 1987, 2007) ficam de fora; a 1994 da lista é a 1993/94
_LISTA = ([str(a) for a in range(1968, 1994) if a not in (1969, 1970, 1972, 1987)] + ["1993/94"]
          + [str(a) for a in range(1995, 2013) if a != 2007]
          + ["2013/14", "2015/16", "2016", "2016/17", "2017/18", "2018/19", "2019/20", "2020/21", "2021/22", "2022/23",
             "2023/24", "2024/25"])
# rótulo da lista de campeões da RSSSF -> rótulo da edição (o título da página da temporada)
ROTULO_LISTA: dict[str, str] = {"1994": "1993/94", "2019": "2018/19"}


def _nome(t: str) -> str:
    a = int(t[:4])
    return "Championnat National" if a < 2008 else "Ligue de Bangui"


def _edicao(t: str) -> Edicao:
    a0 = int(t[:4])
    a1 = int(t[:2] + t[-2:]) if "/" in t else a0
    if a1 < a0:
        a1 += 100
    return Edicao(t, a0, a1, [], _nome(t))


EDICOES: list[Edicao] = [_edicao(t) for t in _LISTA]
_POR = {e.temporada: e for e in EDICOES}

# ------------------------------------------------------------------------------------------- sem página (só o campeão)
_SEM_PAGINA = ([str(a) for a in range(1968, 1981) if a not in (1969, 1970, 1972)] + ["1983"]
               + [str(a) for a in range(1985, 1993) if a != 1987] + ["1995", "1996", "1997", "1998"])
for _t in _SEM_PAGINA:
    _POR[_t].obs = "a RSSSF não tem página da temporada: só o campeão da lista"
_POR["1983"].obs = "a página da RSSSF (cafr83) só traz a final da copa: da liga, só o campeão da lista"
_POR["1998"].cancelada = ("campeonato interrompido e invalidado com duas rodadas por jogar (\"discontinued; invalidated "
                          "with two rounds left to play\"): sem campeão; segundo o [Bak 01], citado pela RSSSF, o ASDR "
                          "Fatima foi campeão")
_POR["1998"].obs = "a RSSSF não tem página da temporada: nenhum jogo nem classificação"

# ------------------------------------------------------------------------------- classificação incompleta (o topo)
_POR["1981"].parcial = ("cafr81", 13, 18)    # "Top Final Table": os 3 primeiros, sem números
_POR["1982"].parcial = ("cafr82", 12, 17)    # "Top Final Table": os 3 primeiros, sem números
_POR["1984"].parcial = ("cafr84", 12, 19)    # "Top Final Table": os 5 primeiros, só com os pontos
_POR["1981"].obs = ("a página da RSSSF (cafr81) só traz os três primeiros (\"Top Final Table\"), sem números: o USCA "
                    "\"1 point behind\"")
_POR["1982"].obs = ("a página da RSSSF (cafr82) só traz os três primeiros (\"Top Final Table\"), sem números: o USCA e o "
                    "Publique Sportive Mouara \"1 point behind\"")
_POR["1984"].obs = ("a página da RSSSF (cafr84) só traz os cinco primeiros com os pontos; o Tempête Mocaf e o Publique "
                    "Sportive Mouara empatados com 31")

# ------------------------------------------------------------------------------------------- 1993 e 1993/94 (jogos)
_POR["1993"].trechos = [("cafr93", 13, 219)]   # a liga inteira; sem a final da copa
_POR["1993"].obs = ("temporada de dezembro de 1992 a setembro de 1993; dois jogos da última rodada (SCB x Pétroca e "
                    "ASCOM x Anges de Fatima) não têm resultado na página e a tabela não os conta (21 jogos)")
_POR["1993/94"].trechos = [("cafr94", 13, 253)]
_POR["1993/94"].obs = ("a página da RSSSF (cafr94, \"Ligue de Bangui\", 13 clubes) termina na 21ª rodada (\"no more "
                       "data\"), com vários jogos sem resultado a partir da 16ª; a última tabela da página (o Olympique "
                       "Réal em 1º) não é a final; campeão o Tempête Mocaf pela lista da RSSSF (que diz 1994)")

# ------------------------------------------------------------------------------------------- 1999 a 2009 (pouco)
_POR["1999"].trechos = [("cafr99", 12, 31)]
_POR["1999"].incompleta = "jogos incompletos (só o playoff final)"
_POR["1999"].obs = ("a página da RSSSF (cafr99) só traz o playoff de 4 clubes em Bangui (outubro), com 4 jogos e um sem "
                    "resultado (Tempête x Anges de Fatima, 14/10): \"Tempête won championship\"")
_POR["2000"].trechos = [("cafr00", 12, 15)]
_POR["2000"].parcial = ("cafr00", 16, 20)     # os dois primeiros, sem números
_POR["2000"].incompleta = "jogos incompletos (só um jogo)"
_POR["2000"].obs = ("a página da RSSSF (cafr00) só traz um jogo (22/10/2000, Olympique Réal 1-1 Anges de Fatima), os dois "
                    "primeiros (Olympique Réal e Anges de Fatima) e os outros oito participantes, sem classificação")
_POR["2001"].trechos = [("cafr01", 13, 35)]   # sem o "Tournoi Quadrangulaire" (para as copas africanas) e a copa
_POR["2001"].incompleta = "jogos incompletos (só seis jogos)"
_POR["2001"].obs = ("a página da RSSSF (cafr01) só traz seis jogos; o campeonato foi interrompido em setembro por uma greve "
                    "dos árbitros (depois da agressão de jogadores do FCDN ao árbitro), e a federação fez um \"Tournoi "
                    "Quadrangulaire\" para indicar os clubes das copas africanas (fica de fora); \"Olympic Real won "
                    "championship\"")
_POR["2002"].trechos = [("cafr02", 13, 34)]
_POR["2002"].cancelada = ("campeonato anulado pela federação em outubro, depois de um boicote do Tempête Mocaf contra uma "
                          "sanção: sem campeão")
_POR["2002"].obs = ("a página da RSSSF (cafr02) só traz o jogo da 1ª rodada (24/05, o Anges de Fatima perdeu por W.O. para "
                    "o ASOPT); 8 clubes")
_POR["2003"].trechos = [("cafr03", 13, 131)]
_POR["2003"].incompleta = "jogos incompletos (só parte dos jogos dos grupos e a fase final)"
_POR["2003"].obs = ("dois grupos de 8 (fevereiro a outubro, todos os jogos em Bangui-M'poko) e uma fase final de 4: a página "
                    "só traz a 8ª, a 11ª e a 14ª rodadas e um jogo adiado, as tabelas depois da 8ª rodada (só jogos e "
                    "pontos) e o topo das tabelas finais; na fase final o SCAF desistiu e a federação a abandonou em 18/11, "
                    "depois de três jogos, e declarou o Tempête Mocaf campeão como líder da 1ª fase (decisão do "
                    "Guilherme: vale o campeão declarado)")
_POR["2004"].parcial = ("cafr04", 18, 30)    # "Final Table": só os pontos
_POR["2004"].obs = "a página da RSSSF (cafr04) só traz a tabela final com os pontos, sem jogos (terminou em 26/09)"
_POR["2005"].obs = ("a página da RSSSF (cafr05) só traz a 1ª rodada sem resultados; o Anges de Fatima é o campeão "
                    "\"assumed\" pela vaga na Liga dos Campeões da CAF de 2006")
_POR["2006"].trechos = [("cafr06", 15, 286)]
_POR["2006"].parcial = ("cafr06", 267, 281)  # "Table:" depois da 21ª rodada, só com os pontos (a última da página)
_POR["2006"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2006"].obs = ("a página da RSSSF (cafr06) traz uns 40 jogos com placar e muitos só com o vencedor (\"bt\", \"lt\") ou o "
                    "empate (\"drw\"); a classificação é a última tabela da página (depois da 21ª rodada, só os pontos)")
_POR["2008"].obs = ("a página da RSSSF (cafr08) só traz jogos sem resultado e o campeão; em 3 de junho o Olympique Réal e o "
                    "ASCOM foram excluídos por se recusarem a jogar")
_POR["2009"].trechos = [("cafr09", 12, 23)]
_POR["2009"].incompleta = "jogos incompletos (só um jogo, abandonado)"
_POR["2009"].obs = ("a página da RSSSF (cafr09) só traz um jogo abandonado (Tempête Mocaf x Anges de Fatima, 23/08) e o "
                    "campeão: \"Champions: DFC8 (other sources: Tempête Mocaf)\"; a Wikipédia (en e fr) e o ogol também dão "
                    "o DFC8")

# ------------------------------------------------------------------------------------------- 2010 a 2018/19
_POR["2010"].trechos = [("cafr2010", 21, 105)]
_POR["2010"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2010"].obs = ("a página da RSSSF traz a tabela final e só uns 15 jogos; o Espérance (10º) foi rebaixado no lugar do "
                    "Castel Foot (11º): \"it is unclear why Espérance were relegated instead of Castel Foot; presumably "
                    "one or more matches were later awarded\"")
_POR["2011"].parcial = ("cafr2011", 39, 44)  # "Top Final Table": o campeão e o 8º
_POR["2011"].obs = ("a página da RSSSF (cafr2011) só traz a tabela depois da 2ª rodada e o \"Top Final Table\": o DFC8 "
                    "campeão (22 jogos, 57 pontos) e o Anges de Fatima em 8º")
_POR["2012"].trechos = [("cafr2012", 22, 92)]
_POR["2012"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2012"].obs = ("a página da RSSSF (cafr2012) só traz uns poucos jogos, a classificação depois da 7ª rodada (incompleta) "
                    "e o topo depois da 19ª, da 20ª e da 21ª (o DFC8 em 1º); \"Champions: Olympique Réal\"")
_POR["2013/14"].trechos = [("cafr2013", 20, 316)]
_POR["2013/14"].parcial = ("cafr2013", 300, 315)   # "Final Table": jogos e pontos
_POR["2013/14"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2013/14"].obs = ("a temporada de 2013 foi cancelada antes de começar pela crise militar; a 2013/14 começou em 01/11/2013, "
                       "parou depois da 4ª rodada e voltou em 18/04/2014; a página traz uns 94 jogos e a tabela final só "
                       "com os jogos e os pontos (o Tempête Mocaf e o DFC8 com 48; o Olympique Réal perdeu 3 pontos pela "
                       "violência da torcida)")
_POR["2015/16"].trechos = [("cafr2015", 20, 217)]
# a "Reported Final Table" como publicada (a linha do Olympique Réal, 16 + 7 + 9 = 32 de 33 jogos, "[10 losses?]", não
# passa pelo leitor de tabelas)
_POR["2015/16"].parcial = ("cafr2015", 194, 211)
_POR["2015/16"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2015/16"].obs = ("de abril de 2015 a janeiro de 2016, 33 rodadas (a página se chama \"2015\" e a seção \"Première "
                       "Division 2015/16\"); a página traz uns 31 jogos e a \"Reported Final Table\", que não fecha (\"5 more "
                       "losses than wins; goals do not add up\"): é a classificação, como publicada")
_POR["2016"].trechos = [("cafr2016", 22, 301)]
_POR["2016"].parcial = ("cafr2016", 295, 299)   # "Top table": os dois primeiros, com jogos e pontos
_POR["2016"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2016"].obs = ("de abril a novembro de 2016 (ano civil, entre a 2015/16 e a 2016/17); a página traz uns 78 jogos e só "
                    "o topo da tabela final: o Olympique Réal campeão (22 jogos, 42 pontos) e o Tempête Mocaf (21, 37)")
_POR["2016/17"].trechos = [("cafr2017", 24, 208)]
_POR["2016/17"].parcial = ("cafr2017", 198, 203)   # "Final top table": os três primeiros, sem números
_POR["2016/17"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2016/17"].obs = ("de dezembro de 2016 a outubro de 2017, 33 rodadas; a página traz uns 28 jogos e só os três primeiros "
                       "da tabela final (Olympique Réal, Anges de Fatima e Tempête Mocaf), sem números")
_POR["2017/18"].tabelas = [("cafr2018", 25, 44)]
_POR["2017/18"].obs = ("a página da RSSSF (cafr2018) só traz a \"Reported Final Table\", sem jogos; os números não fecham "
                       "(\"3 more wins than losses; odd number of draws; total goal difference +1\"): é a classificação, "
                       "como publicada")
_POR["2018/19"].trechos = [("cafr2019", 18, 32)]
_POR["2018/19"].incompleta = "jogos incompletos (só quatro jogos)"
_POR["2018/19"].obs = ("a página da RSSSF (cafr2019, \"Ligue de Football de Bangui 2018/19\") só traz quatro jogos de maio "
                       "de 2019 e o campeão; o começo foi adiado para fevereiro de 2019 (a lista da RSSSF diz 2019)")

# ------------------------------------------------------------------------------------------- 2019/20 a 2024/25
_POR["2019/20"].trechos = [("cafr2020", 22, 230)]
_POR["2019/20"].cancelada = ("temporada suspensa pela Covid-19 em março de 2020 e abandonada em 30/05, sem campeão (\"no "
                             "champions declared (season 2019/20 annulled)\")")
_POR["2019/20"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2019/20"].obs = ("a classificação é a \"Reported Table (Mar 7)\" da página (16 jogos, a última completa); depois dela, "
                       "a página só traz uns poucos jogos até 16/03 e o topo da tabela de 16/03; dois jogos da 17ª rodada "
                       "sem o nome do adversário (\"DFC6 bt N.N.\", \"Anges de Fatima bt N.N.\") ficam de fora")
_POR["2020/21"].trechos = [("cafr2021", 104, 526)]
_POR["2020/21"].incompleta = "jogos incompletos (só os resultados que a página traz)"
_POR["2020/21"].obs = ("a Ligue de Bangui em dois grupos de 10 (outubro de 2020 a abril de 2021; as tabelas oficiais da "
                       "página) e o playoff do título entre os vencedores (Red Star 1-1 e 0-0 DFC8, e o desempate DFC8 1-0, "
                       "23/05); o DFC8 é o campeão (decisão do Guilherme); faltam vários jogos das últimas rodadas. O "
                       "Championnat National de 2021 (o DFC8 contra os campeões regionais, em Berbérati) fica de fora "
                       "(decisão do Guilherme)")
_POR["2021/22"].trechos = [("cafr2022", 102, 471)]
_POR["2021/22"].obs = ("quatro jogos da última rodada e um da 19ª não têm resultado na página e a tabela não os conta. O "
                       "Championnat National de 2022 (o Olympique Réal contra os campeões regionais) fica de fora (decisão "
                       "do Guilherme)")
_POR["2022/23"].obs = ("a página da RSSSF (cafr2023) só traz a tabela do meio da temporada (\"Reported Halfway Table\", 11 "
                       "jogos) e o campeão: \"Champions: Red Star / Relegated: Castel Foot, Sica Sport\". O Championnat "
                       "National de 2023 (o Red Star campeão) fica de fora (decisão do Guilherme)")
_POR["2023/24"].tabelas = [("cafr2024", 90, 116)]
_POR["2023/24"].obs = ("a página da RSSSF (cafr2024) só traz a tabela final da federação (\"Reported Final Table (by the "
                       "FCF)\"), sem jogos; os gols não fecham (\"total goal difference +19\"; os gols sofridos do ASOPT "
                       "\"certainly incorrect\"): é a classificação, como publicada. O Championnat National de 2024 (o "
                       "Tempête Mocaf campeão, em Bambari) fica de fora (decisão do Guilherme)")
_POR["2024/25"].trechos = [("cafr2025", 113, 435)]
_POR["2024/25"].obs = ("11 clubes (o AS CNSS saiu ou foi excluído antes de jogar: \"withdrew or excluded\"). Em 2025 não "
                       "houve Championnat National (no lugar dele, a Coupe de l'Unité Nationale, uma copa, fica de fora); "
                       "a Super Ligue nacional de 2025/26 (desde abril de 2026) fica para quando a RSSSF publicar a página "
                       "(decisão do Guilherme)")

# 2 pontos por vitória até 1993/94 (as tabelas de 1993 e 1993/94 fecham com 2); 3 de 2003 em diante (as tabelas fecham
# com 3); de 1995 a 2002 não há tabela: fica o 3
for _x in EDICOES:
    if _x.ano_fim <= 1994:
        _x.sistema = (2, 1, 0)


# ----------------------------------------------------------------------------------------------------- edições do ogol
# só a edição "2004" do ogol (id 91777, a "2003/04" do endereço) tem jogos da liga: os 3 da fase final de 2003; as
# edições "2021" e "2022" são o Championnat National (fora da cta-1) e as outras não têm jogos (visto em 24/12/2026)
_OGOL_ROTULO = {"2003": "2004"}


def _liga_ogol() -> None:
    import json
    arq = PASTA_DADOS / "ogol" / "edicoes.json"
    if not arq.exists():
        return
    por_nome = {x["nome"]: x["id"] for x in json.loads(arq.read_text(encoding="utf-8"))}
    for e in EDICOES:
        if e.temporada in _OGOL_ROTULO:
            e.ogol_id = por_nome.get(_OGOL_ROTULO[e.temporada])


_liga_ogol()
