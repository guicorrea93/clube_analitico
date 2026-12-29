"""Copas da liga peruana (fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em 23/12/2026, opção A: só as
modernas, uma competição por troféu). Configuração comum das quatro, cada uma importada pelo seu importar.py:

- per-copa-liga: Copa de la Liga 2026 (Liga de Fútbol Profesional com a FPF; clubes da Liga1 e da Liga2);
- per-copa-bicentenario: Copa Bicentenario 2019 e 2021 (FPF; clubes da Liga1 e da Liga2; a de 2020 e a de 2022 foram
  canceladas). Fica aqui como copa da liga, e não como a copa nacional (decisão de 24/11: "Peru sem copa", só Liga1 e Liga2);
- per-torneo-inca: Torneo del Inca 2011 (Copa del Inca, oficialmente "Torneo Intermedio"), 2014 e 2015 (ADFP); o Torneo
  Intermedio de 1993 fica com as copas antigas (depois);
- per-supercopa: Copa Federación 2012 (o campeão da Copa del Inca 2011 x o campeão da 1ª divisão de 2011) e Supercopa
  Peruana 2020 (o campeão da Liga1 2019 x o da Copa Bicentenario 2019) numa competição só, como a Wikipédia em espanhol
  conta ("II" e "III Supercopa Peruana"; a I é a Copa de Campeones de 1919, que fica com as copas antigas).

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF: a seção de cada troféu nas páginas do ano da per-1 (data/coleta/per-1/rsssf/, só leitura; o leitor da per-1,
  com os consertos de texto dela);
- Wikipédia em espanhol (data/coleta/<slug>/wikipedia/es_<chave>.txt): o jogo que a RSSSF não tem (Supercopa Peruana 2020)
  ou que ela traz com o mando invertido e sem a prorrogação (final da Copa de la Liga 2026), pelo modelo {{Partido}}; a
  data da Copa Federación 2012 (9/9/2012; a RSSSF dá 9/8/2012); os campeões (palmarés de cada troféu).

Clubes: os da 2ª divisão (coleta/per-2/clubes_per2.py, que já inclui os da 1ª) e, para os clubes da Copa Perú que só
jogaram a Copa del Inca 2011, os da per-3 (coleta/per-3/clubes_per3.py). A per-2 vem antes da per-3; desde 23/12/2026
(decisão do Guilherme: um clube só, com o nome atual) as duas dão o mesmo nome ao ADA Jaén (o "ADA de Jaén" da Copa Perú)
e ao Alianza Unicachi (o "Alianza Porvenir Unicachi" da Copa Perú de 2010), e o Cultural Santa Rosa (Andahuaylas) é o Los
Chankas. Um clube novo: Pedro Anselmo Bazalar (Huacho).

Uso: python coleta/<slug>/importar.py   (ou python coleta/per-copa-liga/copas_per.py <slug> ...)
"""
from __future__ import annotations

import importlib.util
import re
import sys
from collections import ChainMap
from pathlib import Path

AQUI = Path(__file__).resolve().parent
COLETA = AQUI.parent
RAIZ = COLETA.parent
sys.path.insert(0, str(COLETA / "comum-sulamerica"))


def _carregar(nome: str, arq: Path):
    spec = importlib.util.spec_from_file_location(nome, arq)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nome] = mod
    spec.loader.exec_module(mod)
    return mod


# os clubes antes do leitor da per-1: a per-2 e a per-3 tiram do sys.path e do sys.modules a pasta e os módulos da per-1
# (edicoes, explicacoes, autores...) que acharem carregados
clubes_per2 = sys.modules.get("clubes_per2") or _carregar("clubes_per2", COLETA / "per-2" / "clubes_per2.py")
clubes_per3 = sys.modules.get("clubes_per3") or _carregar("clubes_per3", COLETA / "per-3" / "clubes_per3.py")
sys.path.insert(0, str(COLETA / "per-1"))
import rsssf_sul  # noqa: E402
autores = _carregar("autores_per1", COLETA / "per-1" / "autores.py")
ler_rsssf = _carregar("ler_rsssf_per1", COLETA / "per-1" / "ler_rsssf.py")   # páginas em data/coleta/per-1/rsssf
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

linhas = ler_rsssf.linhas

# ---------------------------------------------------------------- clubes
_CLUBES_LOCAIS = {"Pedro Anselmo Bazalar": ("Huacho", "Lima")}
# (regex sobre a chave do nome, nome de exibição): antes da per-2 e da per-3
_REGRAS_LOCAIS = [
    (r"(cd |club deportivo )?pedro anselmo bazalar|anselmo bazalar", "Pedro Anselmo Bazalar"),
    # a tabela da RSSSF de 2026 escreve o nome inteiro; os jogos, "A.D.A. Jaen" (o nome da per-2, Liga2 2026)
    (r"asoc(iacion)? dep(ortiva)? agropecuaria( jaen)?|ada de jaen|club deportivo ada|ada", "ADA Jaén"),
    # o Alianza Unicachi da Segunda División 2011 (per-2; a Wikipédia liga a "Club Deportivo Alianza Unicachi")
    (r"(club deportivo )?alianza unicachi", "Alianza Unicachi"),
    # "Estudiantes CNI" (2026) é o Estudiantil CNI da Liga2 (o CNI, per-2); a regra da per-1 o levaria ao Estudiantes de
    # Medicina (Ica)
    (r"estudiant(es|il) c ?n ?i", "CNI"),
    (r"sport chavelines( jrs?| juniors?)?", "Sport Chavelines"),   # "Sport Chavelines Jrs." (2021), o da per-2
    (r"univ ?san marin de p", "Universidad San Martín"),   # "Univ.San Marin de P." (2011: erro de digitação da página)
    # nomes da Wikipédia (os jogos que vêm dela e a conferência): "U. San Martín", "Deportivo Binacional", "Escuela Municipal
    # Deportivo Binacional"
    (r"(club deportivo )?universidad de san martin de porres|u san martin", "Universidad San Martín"),
    (r"(escuela municipal )?deportivo binacional( futbol club)?", "Binacional"),
    (r"(club deportivo )?universidad cesar vallejo( club de futbol)?|u cesar vallejo", "César Vallejo"),
    (r"(club )?los chankas( cyc)?", "Los Chankas"),
]
CLUBES = ChainMap(_CLUBES_LOCAIS, clubes_per3.CLUBES)


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` (RSSSF ou Wikipédia) numa edição de `ano`; None: não reconhecido."""
    limpo = re.sub(r"\s*\((?:[^)]*)\)$", "", re.sub(r"'''?", "", nome)).strip()
    k = re.sub(r"\s+", " ", rsssf_sul.chave(limpo)).strip()
    for rx, exib in _REGRAS_LOCAIS:
        if re.fullmatch(rx, k):
            return exib
    return clubes_per2.clube(nome, ano) or clubes_per3.clube(nome, ano)


# ---------------------------------------------------------------- fases (ordem de importância; a última é a final)
PRE, GRU, D16, OIT, QUA, SEM, FIN = ("Fase preliminar", "Fase de grupos", "16-avos de final", "Oitavas de final",
                                     "Quartas de final", "Semifinal", "Final")
FASES = [(r"^NUNCA$", f) for f in (PRE, GRU, D16, OIT, QUA, SEM)] + [(r"^(FINAL|Finals?)$", FIN)]
_F_GRUPOS_MM = [(r"^Group Stage", GRU), (r"^1/16 Finals", D16), (r"^1/8 Finals", OIT), (r"^1/4 Finals", QUA),
                (r"^Semifinals", SEM), (r"^FINAL$", FIN)]
_F_2011 = [(r"^Preliminary Round", PRE), (r"^1/16 Finals", D16), (r"^1/8 Finals", OIT), (r"^Quarterfinals", QUA),
           (r"^Semifinals", SEM), (r"^Finals$", FIN)]
_F_INCA = [(r"^Semifinals$", SEM), (r"^Final$", FIN)]

# trocas comuns (antes de ler): pênaltis escritos "[3-2 in penalties]" e "[8-7p]" -> "[3-2 pen]"; a nota de quem se
# classificou ("Sport Huancayo to semifinals") sai; o estádio de cada jogo da Copa Bicentenario 2021 ("[U.N.M.S.M.
# Stadium, Lima]") sai da linha (todos em Lima e Callao: observação da edição); "[Played in X]" fica: o importador comum põe
# X na coluna cidade (parte 3a, 25/12/2026; antes virava "jogado em X" na observação)
_TROCAS = [
    (r"\[(\d{1,2})-(\d{1,2})(?: in)? penalties", r"[\1-\2 pen"),
    (r"\[(\d{1,2})-(\d{1,2})p\]", r"[\1-\2 pen]"),
    (r",\s*[^,\[\]]+ to (?:1/4 finals|semifinals|Final)\]", "]"),
    (r"\s*\[[^\[\]]+ to (?:1/4 finals|semifinals|Final)\]", ""),
    (r"(?<=\S)\s+\[[^\[\]]*\bStadium\b[^\[\]]*\]", ""),   # (só depois do jogo: a data "[Nov 7, in Callao, ... Stadium]" fica)
]


def _grupos(pagina: str, ini: int, fim: int, ano: int) -> dict[str, str]:
    """Clube -> grupo pelas tabelas 'Group “A”' do trecho (Torneo del Inca 2014 e 2015: os jogos dos grupos vêm juntos em
    cada rodada, sem o título do grupo)."""
    saida, grupo = {}, None
    for l in linhas(pagina)[ini:fim]:
        s = l.strip()
        if m := re.match(r"^Group [“\"]?([A-C])[”\"]?$", s):
            grupo = m.group(1)
            continue
        if grupo and (m := re.match(r"^\d+\.\s*(.+?)\s{2,}\d+\s", s)):
            c = clube(m.group(1), ano)
            assert c, (pagina, s)
            saida[c] = grupo
        elif grupo and s and not s.startswith(("-", "avg")):
            grupo = None
    return saida


# ---------------------------------------------------------------- Wikipédia ({{Partido}})
_MESES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                                      "septiembre", "octubre", "noviembre", "diciembre"], 1)}


def _limpa(s: str) -> str:
    s = re.sub(r"\{\{[Bb]andera[^{}]*\}\}", " ", s)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s.replace("'''", "").replace("''", ""))
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _partido_wiki(slug: str, chave: str, ano: int, titulo: str | None = None, nota: str = "") -> list:
    """O 1º modelo {{Partido}} da página (depois do título de seção `titulo`, se dado) como rsssf_sul.Jogo (texto
    "wiki-es_<chave>:<linha>"): mandante, visitante, placar, data, estádio e autores dos gols ("; Lutiger 94, González 117",
    no formato da RSSSF)."""
    ls = (RAIZ / "data" / "coleta" / slug / "wikipedia" / f"es_{chave}.txt").read_text(encoding="utf-8").splitlines()
    ini = next(i for i, l in enumerate(ls) if l.strip() == titulo) if titulo else 0
    k = next(i for i in range(ini, len(ls)) if ls[i].strip().startswith("{{Partido"))
    campos: dict[str, str] = {}
    for l in ls[k + 1:]:
        if l.strip().startswith("}}"):
            break
        if m := re.match(r"^\|\s*([^=]+?)\s*=\s*(.*)$", l.strip()):
            campos[m.group(1).lower()] = m.group(2).strip()
    gm, gv = map(int, re.match(r"(\d+)\s*[:–-]\s*(\d+)", _limpa(campos["resultado"])).groups())
    f = campos["fecha"]
    if m := re.search(r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})?", f):
        data = f"{int(m.group(3) or ano):04d}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    else:
        m = re.search(r"(\d{1,2}) de (\w+)(?: de (\d{4}))?", f)
        data = f"{int(m.group(3) or ano):04d}-{_MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"

    def gols(c: str) -> str:
        return ", ".join(f"{_limpa(n)} {mi}" for n, mi in re.findall(r"(\[\[[^\]]+\]\])\s*\{\{gol\|(\d+)\}\}", c))
    gt = f"{gols(campos.get('goleslocal', ''))}; {gols(campos.get('golesvisita', ''))}".strip("; ")
    gt = ("; " + gt) if not gols(campos.get("goleslocal", "")) and gt else gt
    estadio = ", ".join(x for x in (_limpa(campos.get("estadio", "")), _limpa(campos.get("ciudad", ""))) if x)
    return [rsssf_sul.Jogo(k, _limpa(campos["local"]), _limpa(campos["visita"]), gm, gv, data=data, fase=FIN,
                           local=estadio or None, nota=nota, gols_texto=gt, texto=f"wiki-es_{chave}:{k}",
                           prorrogacao=campos.get("prórroga", "").lower().startswith("s"))]


def _autores_en(slug: str, chave: str) -> list[dict]:
    """Autores dos gols da Wikipédia em inglês (data/coleta/<slug>/wikipedia/en_<chave>.txt; PERCL-002, parte 3b do parecer
    de 23/12/2026), um item por {{Football box collapsible}}: mandante, visitante, placar e os autores no formato da RSSSF
    ("Fulano 12, Beltrano 45+2pen; Sicrano 80og"), para o EdicaoCopa.autores_fonte do importador comum. Os gols de cada lado
    vêm dos parâmetros goals1/goals2 (as linhas "* Nome {{goal|12}}" logo abaixo deles); a disputa de pênaltis
    (penalties1/2, {{pengoal}}) não entra. O gol contra fica do lado de quem ganhou o gol, como a Wikipédia o escreve (o
    separar() da per-1 lê "og" desse jeito). O importador só usa o item quando casa um jogo só sem autor e quando o
    separar() fecha com o placar."""
    ls = (RAIZ / "data" / "coleta" / slug / "wikipedia" / f"en_{chave}.txt").read_text(encoding="utf-8").splitlines()
    saida, caixa, param = [], None, None
    for k, l in enumerate(ls):
        s = l.strip()
        if s.lower().startswith("{{football box"):
            caixa, param = {"linha": k, "goals1": [], "goals2": []}, None
            continue
        if caixa is None:
            continue
        if s.startswith("}}"):
            m_ = re.match(r"(\d+)\s*[–-]\s*(\d+)", _limpa(caixa.get("score", "")))
            if m_ and caixa.get("team1") and caixa.get("team2"):
                lados = []
                for g in ("goals1", "goals2"):
                    itens = []
                    for nome, gols_ in caixa[g]:
                        for mi, tp in gols_:
                            itens.append(f"{nome} {mi}{'pen' if tp.startswith('pen') else 'og' if tp.startswith('o') else ''}")
                    lados.append(", ".join(itens))
                saida.append({"m": caixa["team1"], "v": caixa["team2"], "gm": int(m_.group(1)), "gv": int(m_.group(2)),
                              "gols": f"{lados[0]}; {lados[1]}" if lados[0] or lados[1] else "",
                              "fonte": f"Wikipédia (en), en_{chave}:{caixa['linha']}"})
            caixa = None
            continue
        if m := re.match(r"^\|\s*([a-z0-9_]+)\s*=\s*(.*)$", s):
            param = m.group(1)
            if param in ("team1", "team2"):
                caixa[param] = _time_en(m.group(2), int(chave[:4]))
            elif param == "score":
                caixa["score"] = m.group(2)
            if not (param in ("goals1", "goals2") and m.group(2).strip()):
                continue
            s = m.group(2).strip()   # autor na mesma linha do parâmetro ("| goals1 = Fulano {{goal|16|o.g.}}")
        if (s.startswith("*") or "{{goal" in s.lower()) and param in ("goals1", "goals2"):
            for p_ in re.split(r"<br\s*/?>", s, flags=re.I):   # "Fulano {{goal|19}}<br>Beltrano {{goal|45}} {{goal|86}}"
                gols_ = [(f"{a}+{b}" if b else a, (t or "").lower())
                         for a, b, t in re.findall(r"\{\{goal\|(\d{1,3})(?:\+(\d))?(?:\|([^}|]*))?\}\}", p_, re.I)]
                nome = _limpa(re.sub(r"\{\{[^{}]*\}\}", " ", p_.strip().lstrip("* ")))
                assert gols_ and nome, (chave, k, s)
                assert all(t in ("", "pen.", "o.g.") for _, t in gols_), (chave, k, s)
                caixa[param].append((nome, gols_))
    return saida


# nomes da Wikipédia em inglês que o clube() não resolve (nem pelo artigo do link nem pelo rótulo)
_NOMES_EN = {"AD Comerciantes FC": "Comerciantes FC", "Santos de Nasca": "Santos FC"}


def _time_en(valor: str, ano: int) -> str:
    """Nome do time de um {{Football box}} que o clube() reconhece: o artigo do link ("[[FC Cajamarca|Cajamarca]]"), depois
    o rótulo, depois _NOMES_EN; sem nenhum, o rótulo (o jogo não casa e fica sem autor)."""
    alvo = re.search(r"\[\[([^\]|]+)", valor)
    for n in ([alvo.group(1).strip()] if alvo else []) + [_limpa(valor)]:
        if clube(n, ano):
            return n
        if n in _NOMES_EN:
            return _NOMES_EN[n]
    return _limpa(valor)


# ---------------------------------------------------------------- edições
def _ed(temporada: str, nome: str, trechos: list, fases: list, padrao: str, obs: str, **kw) -> EdicaoCopa:
    ano = int(temporada[:4])
    return EdicaoCopa(temporada, ano, ano, nome, trechos, fases=fases, fase_padrao=padrao, obs=obs, **kw)


_G14 = ("peru2014", 365, 388)   # tabelas finais dos grupos do Torneo del Inca 2014 (repetidas nas linhas 37-59)
_G15 = ("peru2015", 291, 321)   # idem 2015 (repetidas nas linhas 39-69)
_TROCA_GRUPO = [(r"^Group [“\"]([A-C])[”\"]$", r"Group \1")]
# Copa Federación 2012: a data pela Wikipédia em espanhol (9/9/2012, com RPP e Líbero de 09/09/2012 e a ficha da
# DeChalaca); a RSSSF dá 9/8/2012. O autor do gol vem da mesma página (linha 1164: "goal: 1-0 Junior Aliberti 44’").
_TROCAS_2012 = [(r"^\[Aug 9, 2012\]$", "[Sep 9, 2012]"),
                (r"^(Jose Galvez FBC\s+1-0\s+Juan Aurich)\s*$",
                 r"\1  [data pela Wikipédia em espanhol, RPP e Líbero (9 de setembro de 2012); a RSSSF dá 9 de agosto; "
                 r"Estadio Manuel Rivera Sánchez, Chimbote]"),
                (r"^$", "  [Junior Aliberti 44]")]

EDICOES = {
    "per-copa-liga": [
        _ed("2026", "Copa de la Liga 2026 (Copa Caliente de la Liga)", [("peru2026", 937, 1189)], _F_GRUPOS_MM, GRU,
            "34 clubes (os 18 da Liga1 e os 16 da Liga2 de 2026) em 10 grupos regionais de 3 ou 4 (turno único); os 1ºs e os 6 "
            "melhores 2ºs às oitavas; oitavas, quartas e final em jogo único, semifinais em ida e volta. Jogos da RSSSF, "
            "menos a final (15/11, Estadio Mansiche, Trujillo, campo neutro), que vem da Wikipédia em espanhol: Alianza "
            "Atlético 0-2 Sporting Cristal na prorrogação (gols aos 94 e 117 min); a RSSSF a dá como \"Sporting Cristal 2-0 "
            "Alianza Atlético\", com o mando invertido e sem a prorrogação. O 2º gol da final fica aos 117 min (Wikipédia em "
            "espanhol e o jornal El Peruano, \"La Copa Caliente de la Liga 2026 fue para Sporting Cristal\"); a Wikipédia em "
            "inglês dá 114 (PERCL-003). A RSSSF não traz os autores dos gols: vêm da Wikipédia em inglês (página da edição, "
            "jogo a jogo, só onde mandante, visitante e placar casam e a conta dos gols fecha com o placar: 166 gols em 50 "
            "jogos; os 2 da final, da Wikipédia em espanhol; PERCL-002). Sem artilheiro: a contagem dá Fernando López "
            "(Bentín Tacna Heroica) e David Camacho (UTC) com 4 gols, como a tabela da Wikipédia em inglês, mas a tabela "
            "da Wikipédia em espanhol (Flashscore) dá 3 aos dois: as fontes não se conferem (D-75). As tabelas dos "
            "grupos fecham com os jogos, menos a linha da Universidad San Martín no grupo I (4-5 nos gols; os jogos, 2-2 com o "
            "Sport Boys e 3-4 com a Academia Cantolao, dão 5-6, como a tabela da Wikipédia): erro de digitação da tabela. Os "
            "59 jogos batem com a Wikipédia (59 jogos, 168 gols). A volta da semifinal Alianza Atlético 3-0 Sport Boys fica em "
            "6/10 (RSSSF e Wikipédia em espanhol; a Wikipédia em inglês dá 5/10: PERCL-001)",
            extras=lambda: _partido_wiki("per-copa-liga", "2026", 2026, "=== Final ===",
                                         "prorrogação (0-0 no tempo normal); campo neutro: Estadio Mansiche, Trujillo"),
            autores_fonte=lambda: _autores_en("per-copa-liga", "2026")),
    ],
    "per-copa-bicentenario": [
        _ed("2019", "Copa Bicentenario 2019", [("peru2019", 495, 786)], _F_GRUPOS_MM, GRU,
            "a RSSSF a chama de \"Torneo Intermedio (Copa Bicentenario)\": entre o Apertura e o Clausura da Liga1. 30 clubes "
            "(os 18 da Liga1 e 12 da Liga2) em 8 grupos regionais de 3 ou 4, em turno único; os 2 primeiros às oitavas; oitavas e quartas em jogo único, semifinais em ida e volta, final em jogo único no Callao (Estadio "
            "Miguel Grau), 0-0 e Atlético Grau nos pênaltis (4-3); a Wikipédia põe o Atlético Grau como mandante da final "
            "(campo neutro): fica o mando da RSSSF. As tabelas dos grupos fecham com os jogos (a do grupo F traz as posições "
            "fora de ordem: 1, 4, 2, 3); os 59 jogos e os 161 gols batem com a Wikipédia"),
        _ed("2021", "Copa Bicentenario 2021", [("peru2021", 858, 948)], _F_GRUPOS_MM, D16,
            "30 clubes (os 18 da Liga1 e 12 da Liga2), só mata-mata em jogo único, todos os jogos em Lima e Callao (a RSSSF dá o estádio de cada um; aqui fica só na "
            "fonte); Sporting Cristal (campeão nacional de 2020) e Atlético Grau (campeão da Copa Bicentenario 2019) "
            "entraram nas oitavas. A ficha da Wikipédia diz 30 jogos, mas a página e a RSSSF têm 29. Dois consertos na RSSSF, "
            "pela Wikipédia em espanhol com uma 3ª fonte: semifinal Atlético Grau x Carlos A. Mannucci (4/7) 2-2, e não 0-0 "
            "(gols de Gaona 46 e Benites 90+1; Dioses 19 e Fuentes 53, na Wikipédia; worldfootball.net e Líbero também dão "
            "2-2), Mannucci nos pênaltis (5-3, como na RSSSF); 16-avos Cusco FC 1-1 Binacional (11/6) com pênaltis 5-3, e não "
            "5-4 (footballacrossnations: \"5-3 at penalties\"). Mando diferente na Wikipédia, mantido o da RSSSF (campo "
            "neutro): oitavas UTC 1-0 Pirata FC (a Wikipédia põe o Pirata FC como mandante). O Cultural Santa Rosa "
            "(Andahuaylas) é o Los Chankas (renomeado em 19/8/2021; a Wikipédia liga o nome ao artigo do Los Chankas), como na "
            "per-2. Os 4 gols da "
            "semifinal ficam sem autor (a linha da RSSSF não os tem): 58 de 62 com autor, abaixo dos 95%, e a contagem não vale; "
            "o artilheiro (Yorleys Mena, César Vallejo, 3 gols) vem da lista da RSSSF (\"Topscorers Copa Bicentenario 2021\", "
            "peru2021) e da ficha da Wikipédia em espanhol, duas fontes que se conferem (D-75; PERCB-001)",
            trocas=[(r"^(Cusco FC\s+1-1\s+EMD Binacional\s+)\[5-4 pen\]", r"\1[5-3 pen]"),
                    (r"^(Atlético Grau\s+)0-0(\s+Carlos A\. Mannucci\s+\[3-5 pen\])", r"\g<1>2-2\2")]),
    ],
    "per-torneo-inca": [
        _ed("2011", "Copa del Inca 2011 (Torneo Intermedio)", [("peru2011", 1357, 1533)], _F_2011, D16,
            "oficialmente \"Torneo Intermedio\": 32 clubes (os 16 da 1ª divisão, 5 da Segunda e 11 da Copa Perú), com 3 jogos "
            "preliminares (Arequipa, Cusco e Puno) entre os convidados da mesma cidade; 16-avos em jogo único, oitavas, quartas, "
            "semifinais e final em ida e volta. \"Bolognesi FC\" (Tacna) na RSSSF é o Coronel Bolognesi (a Wikipédia liga o "
            "jogo ao Coronel Bolognesi Fútbol Club); o Alianza Unicachi é o da Segunda División 2011 (per-2). Os 49 jogos batem "
            "com a Wikipédia; só o mando do jogo preliminar de Arequipa (FBC Aurora 1-2 Sportivo Huracán) difere (a Wikipédia "
            "põe o Sportivo Huracán em casa): fica o da RSSSF. A ficha da Wikipédia dá 112 gols, sem os 6 da fase preliminar. "
            "O pacote tem 35 clubes: os 32 e os 3 que caíram na fase preliminar (FBC Aurora, Deportivo Garcilaso e Alfonso "
            "Ugarte)",
            anos_leitura=(2011, 2011)),
        _ed("2014", "Torneo del Inca 2014", [("peru2014", 69, 405)], _F_INCA, GRU,
            "1ª etapa do Descentralizado 2014 (a RSSSF a põe na página da 1ª divisão; a per-1 a deixa de fora e a Wikipédia "
            "conta o título à parte): 16 clubes em dois grupos de 8, em turno e returno (os jogos dos dois grupos vêm juntos em "
            "cada rodada; o grupo sai das tabelas da página), e final em jogo único no Callao (3-3 na prorrogação, 2-2 no "
            "tempo normal, Alianza Lima nos pênaltis, 5-3). Na tabela, o Cienciano perdeu 4 pontos (dívidas com o sindicato "
            "dos jogadores). Dois jogos diferem na lista da Wikipédia (San Simón 0-1 Juan Aurich em 16/3 e Inti Gas 1-2 Juan "
            "Aurich em 5/4); fica a RSSSF (1-3 e 3-2), que fecha com as tabelas das duas fontes e com os 299 gols da ficha da "
            "Wikipédia", trocas=_TROCA_GRUPO, grupos_clubes={GRU: _grupos(*_G14, 2014)}),
        _ed("2015", "Torneo del Inca 2015", [("peru2015", 74, 351)], _F_INCA, GRU,
            "1ª etapa do Descentralizado 2015 (a ficha da Wikipédia o chama de \"torneo corto\"; a lista dela conta o título à "
            "parte): 17 clubes em três grupos (6, 6 e 5), em turno e returno (o grupo sai das tabelas da página); os três "
            "1ºs e o melhor 2º às semifinais (ida e volta), final em jogo único no Estadio Nacional. O campeão foi às "
            "semifinais do Descentralizado. Os 85 jogos batem com a Wikipédia (a ficha dela diz 229 gols; a soma dos jogos das "
            "duas fontes dá 230)", trocas=_TROCA_GRUPO, grupos_clubes={GRU: _grupos(*_G15, 2015)}),
    ],
    "per-supercopa": [
        _ed("2012", "Copa Federación 2012", [("peru2012", 1153, 1156)], [], FIN,
            "Copa Federación (a \"II Supercopa Peruana\" da Wikipédia): o campeão da Copa del Inca 2011 (José Gálvez) x o "
            "campeão da 1ª divisão de 2011 (Juan Aurich), jogo único em Chimbote. A RSSSF a chama de \"Copa Federación "
            "(2011/12)\" e dá o jogo em 9/8/2012; a data aqui é a da Wikipédia em espanhol (9/9/2012, às 16h), que as "
            "notícias da RPP e do Líbero de 09/09/2012 confirmam", trocas=_TROCAS_2012),
        EdicaoCopa("2020", 2020, 2020, "Supercopa Peruana 2020", [], fase_padrao=FIN,
                   extras=lambda: _partido_wiki("per-supercopa", "2020", 2020, nota="Estadio Miguel Grau, Callao"),
                   obs="Supercopa Peruana (a \"III\" da Wikipédia): o campeão da Liga1 2019 (Binacional) x o campeão da Copa "
                       "Bicentenario 2019 (Atlético Grau), em 23/1/2020 no Callao. A página da RSSSF de 2020 não tem o jogo: vem "
                       "só da Wikipédia em espanhol (fonte única, como o Trofeo de Campeones 2026 da Argentina)"),
    ],
}
_COMUM = {"tipo": "copa", "nivel": None, "pais": "PER", "pais_nome": "Peru", "regiao": None, "confederacao": "CONMEBOL"}
COMPETICAO = {
    "per-copa-liga": {
        "nome": "Copa da Liga Peruana", "nome_curto": "Copa da Liga", "rotulo_painel": "Copa da Liga Peruana",
        "menu_painel": "Peru · Copa da Liga", "do_painel": "da Copa da Liga Peruana", "o_painel": "a Copa da Liga Peruana",
        "observacao": "Copa de la Liga (Copa Caliente de la Liga), da Liga de Fútbol Profesional com a FPF, para os clubes da "
                      "Liga1 e da Liga2: grupos regionais e mata-mata. 1ª edição em 2026 (a de 2025 foi cancelada); o "
                      "campeão ganhou 2 pontos na tabela geral da Liga1 2027 e vaga na Recopa de la Liga 2027."},
    "per-copa-bicentenario": {
        "nome": "Copa Bicentenario", "nome_curto": "Copa Bicentenario", "rotulo_painel": "Copa Bicentenario",
        "menu_painel": "Peru · Copa Bicentenario", "do_painel": "da Copa Bicentenario", "o_painel": "a Copa Bicentenario",
        "observacao": "Copa da FPF para os clubes da Liga1 e da Liga2, com vaga na Copa Sul-Americana e na Supercopa Peruana: "
                      "2019 (grupos e mata-mata) e 2021 (só mata-mata, em Lima e Callao). A de 2020 e a de 2022 foram "
                      "canceladas, e a FPF a encerrou em 2023. Não é copa aberta (só Liga1 e Liga2): fica como copa da liga."},
    "per-torneo-inca": {
        "nome": "Torneo del Inca", "nome_curto": "Torneo del Inca", "rotulo_painel": "Torneo del Inca",
        "menu_painel": "Peru · Torneo del Inca", "do_painel": "do Torneo del Inca", "o_painel": "o Torneo del Inca",
        "observacao": "Copa da ADFP com aprovação da FPF: 2011 (Copa del Inca, mata-mata com clubes da 1ª divisão, da Segunda "
                      "e da Copa Perú), 2014 e 2015 (a 1ª etapa do Descentralizado, só a 1ª divisão, com grupos e final). A de "
                      "2012 foi cancelada e o torneio acabou em 2016. O Torneo Intermedio de 1993, antecessor, fica para depois."},
    "per-supercopa": {
        "nome": "Supercopa Peruana", "nome_curto": "Supercopa Peruana", "rotulo_painel": "Supercopa Peruana",
        "menu_painel": "Peru · Supercopa", "do_painel": "da Supercopa Peruana", "o_painel": "a Supercopa Peruana",
        "observacao": "Supercopas oficiais em jogo único, como a Wikipédia em espanhol as numera: a Copa Federación 2012 (o "
                      "campeão da Copa del Inca 2011 x o da 1ª divisão de 2011) e a Supercopa Peruana 2020 (o campeão da Liga1 "
                      "2019 x o da Copa Bicentenario 2019). A Copa de Campeones de 1919 (a 1ª) fica com as copas antigas; a "
                      "Supercopa Movistar 2018, amistosa, fica de fora; as de 2021 a 2024 foram canceladas."},
}

# Wikipédia em espanhol: palmarés de "Copa de la Liga (Perú)", "Copa Bicentenario (Perú)", "Torneo del Inca", "Copa
# Federación (Perú)" e "Supercopa Peruana" (data/coleta/<slug>/wikipedia/es_lista.txt e es_federacion.txt)
# PERCB-001 (parecer de 23/12/2026, parte 2b): artilheiro dado por duas fontes que se conferem (D-75), quando a contagem
# dos gols com autor não vale (menos de 95% dos gols com autor); vai pelo Copa.artilheiros_fontes do importador comum
# (parte 3a, 25/12/2026; antes era acrescentado ao artilheiros.csv depois dele)
ARTILHEIROS_FONTES = {
    "per-copa-bicentenario": [("2021", "Yorleys Mena", "César Vallejo", 3,
                               "RSSSF (peru2021, Topscorers Copa Bicentenario 2021) e Wikipédia (es), ficha da edição")],
}
CAMPEOES_WIKI = {
    "per-copa-liga": {"2026": "Sporting Cristal"},
    "per-copa-bicentenario": {"2019": "Atlético Grau", "2021": "Sporting Cristal"},
    "per-torneo-inca": {"2011": "José Gálvez", "2014": "Alianza Lima", "2015": "Universidad César Vallejo"},
    "per-supercopa": {"2012": "José Gálvez", "2020": "Atlético Grau"},
}


def copa(slug: str) -> Copa:
    return Copa(slug=slug, competicao={"slug": slug, **COMPETICAO[slug], **_COMUM}, edicoes=EDICOES[slug], fases=FASES,
                linhas=linhas, clube=clube, clubes=CLUBES, autores=autores, campeoes_wiki=CAMPEOES_WIKI[slug],
                fonte_pagina="https://www.rsssf.org/tablesp/{pagina}.html", trocas=_TROCAS,
                artilheiros_fontes={t: [x[1:] for x in ARTILHEIROS_FONTES.get(slug, []) if x[0] == t]
                                    for t in {x[0] for x in ARTILHEIROS_FONTES.get(slug, [])}})


def rodar(slug: str) -> None:
    importar(copa(slug), RAIZ / "docs" / "coleta" / f"{slug}.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in sys.argv[1:] or list(EDICOES):
        rodar(s)
