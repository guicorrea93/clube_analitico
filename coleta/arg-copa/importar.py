"""Copa Argentina (arg-copa): copa nacional da AFA. Quinta das sete copas da América do Sul (decisões do Guilherme de
24/11/2026 em coleta/comum-sulamerica/copas-nacionais.md): contagem da Wikipédia em espanhol, que conta 1969, 1970
(inacabada: a final de volta nunca foi jogada, sem campeão) e de 2011/12 em diante (2021 não houve: a de 2019/20 terminou
em dezembro de 2021). Das edições modernas entra só a fase final (decisão de 24/11): dos 32-avos de final em diante; as
fases regionais e preliminares do interior ficam de fora (2012/13 e 2013/14 entram como a RSSSF chama a "Final phase",
com uma fase preliminar e uma primeira fase antes dos 16-avos).

Fontes (um importador comum: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF: argcup69.html e argcup70.html (em data/coleta/arg-copa/rsssf/) e a seção da copa nas páginas do ano do arg-1
  (arg2012 ... arg2025, em data/coleta/arg-1/rsssf/);
- campeão conferido com a Wikipédia em espanhol ("Copa Argentina"); as páginas de 2016-17, 2022, 2024 e 2025 (em
  data/coleta/arg-copa/wikipedia/) desfazem homônimos (clubes_copa.py).

Uso: python coleta/arg-copa/importar.py
"""
from __future__ import annotations

import sys
from datetime import timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "arg-1"))
import autores  # noqa: E402  (o do arg-1)
import ler_rsssf  # noqa: E402  (o do arg-1: páginas em data/coleta/arg-1/rsssf)
import rsssf_sul  # noqa: E402
from clubes_copa import CLUBES, clube  # noqa: E402
import copa_rsssf as _copa_rsssf  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, espn_arquivos, importar  # noqa: E402

SLUG = "arg-copa"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
PASTA = RAIZ / "data" / "coleta" / SLUG / "rsssf"


def linhas(pagina: str) -> tuple[str, ...]:
    return tuple(rsssf_sul.texto(PASTA / f"{pagina}.html")) if pagina.startswith("argcup") else ler_rsssf.linhas(pagina)


T32, T24, T16 = "Trinta-e-dois-avos de final", "Vinte-e-quatro-avos de final", "Dezesseis-avos de final"
OIT, QUA, SEM, FIN = "Oitavas de final", "Quartas de final", "Semifinal", "Final"
# ordem geral das fases (a última é a final); os títulos de cada página estão nas listas por edição, abaixo
FASES = [(r"^NUNCA$", f) for f in ("Fase regional", "Fase preliminar", "Primeira fase", "Segunda fase", T32, T24, T16, OIT, QUA, SEM)]
FASES.append((r"^Final\b", FIN))
F_1969 = [(r"^Region [B-D]:", "Fase regional"), (r"^Group [A-H]:", "Segunda fase"), (r"^Quarter-finals", QUA),
          (r"^Semi-finals", SEM), (r"^Final:", FIN)]
F_1970 = [(r"^1st Round", "Primeira fase"), (r"^2nd Round", "Segunda fase"), (r"^Quarterfinals", QUA), (r"^Semifinals", SEM),
          (r"^Final:", FIN)]
F_PAG = {
    "arg2012": [(r"^32° Final", T32), (r"^16° Final", T16), (r"^8° Final", OIT), (r"^Quarterfinals", QUA), (r"^Semifinals", SEM),
                (r"^Final$", FIN)],
    "arg2013": [(r"^Preliminary round", "Fase preliminar"), (r"^1/24 final", T24), (r"^1/16 final", T16), (r"^1/8 final", OIT),
                (r"^Quarterfinal", QUA), (r"^Semifinal", SEM), (r"^Final$", FIN)],
    "arg2014": [(r"^I Round", "Primeira fase"), (r"^II Round", "Segunda fase"), (r"^16ths final", T16), (r"^8ths final", OIT),
                (r"^Quarter finals", QUA), (r"^Semi finals", SEM), (r"^Final \[", FIN)],
    "arg2015": [(r"^1/32 Finals", T32), (r"^1/16 Finals", T16), (r"^1/8 finals", OIT), (r"^Quarterfinals", QUA),
                (r"^Semi-finals", SEM), (r"^Final\.", FIN)],
    "arg2016": [(r"^Round 3:", T32), (r"^Round 4:", T16), (r"^Round 5:", OIT), (r"^Round 6:", QUA), (r"^Round 7", SEM),
                (r"^Round 8", FIN)],
    "arg2017": [(r"^3\.1\.", T32), (r"^3\.2\.", T16), (r"^3\.3\.", OIT), (r"^3\.4\.", QUA), (r"^3\.5\.", SEM), (r"^3\.6\.", FIN)],
    "arg2018": [(r"^32nd-finals", T32), (r"^16th-finals", T16), (r"^8th-finals", OIT), (r"^Quarter ?-finals", QUA),
                (r"^Semi-finals", SEM), (r"^Final$", FIN)],
}
F_ROUND = [(r"^Round of 64", T32), (r"^Round of 32", T16), (r"^Round of 16", OIT), (r"^Quarter[- ]?finals", QUA),
           (r"^Semi[- ]?finals", SEM), (r"^Final:?$", FIN)]

# (página, 1ª linha (título da 1ª fase), linha final (exclusiva: antes das escalações da final ou das tabelas), título esperado)
TRECHOS = {
    "arg2012": (1017, 1130, "32° Final"), "arg2013": (1037, 1161, "Preliminary round"), "arg2014": (1226, 1326, "I Round"),
    "arg2015": (1001, 1188, "1/32 Finals"), "arg2016": (807, 929, "Round 3:"), "arg2017": (981, 1097, "3.1. Round of 64"),
    "arg2018": (805, 929, "32nd-finals"), "arg2019": (788, 908, "Round of 64"), "arg2020": (1206, 1335, "Round of 64"),
    "arg2022": (1112, 1228, "Round of 64"), "arg2023": (1200, 1317, "Round of 64"), "arg2024": (1162, 1285, "Round of 64"),
    "arg2025": (1111, 1232, "Round of 64"),
}


def _trecho(pagina: str) -> tuple[str, int, int]:
    ini, fim, titulo = TRECHOS[pagina]
    assert linhas(pagina)[ini].strip().startswith(titulo), (pagina, linhas(pagina)[ini])
    return pagina, ini, fim


def _ate(pagina: str, fim: str) -> tuple[str, int, int]:
    ls = linhas(pagina)
    return pagina, 0, next(i for i, l in enumerate(ls) if l.strip().startswith(fim))


def _partes_69() -> list[tuple[str, int, int]]:
    """1969 em trechos: cada região volta a dezembro (a página não está em ordem de data) e o leitor só vira o ano para
    a frente; lidas em separado, dezembro fica em 1968 e janeiro a julho em 1969 (anos_leitura da edição)."""
    _, _, fim = _ate("argcup69", "Atlanta, as runner-up")
    ls = linhas("argcup69")
    cortes = [0] + [next(i for i, l in enumerate(ls) if l.strip() == t) for t in ("Region B:", "Region C:", "Region D:", "Group A:")]
    return [("argcup69", a, b) for a, b in zip(cortes, cortes[1:] + [fim])]


_SO_FINAL = "só a fase final (dos 32-avos em diante); as fases regionais e preliminares do interior ficam de fora"
_REGIOES_69 = [(r"^Argentina - Copa", "A"), (r"^Region B:", "B"), (r"^Region C:", "C"), (r"^Region D:", "D")] + [
    (rf"^Group {g}:", g) for g in "ABCDEFGH"]
EDICOES = [
    # anos_leitura (24/12/2026, item 6 da revisão de 23/12): os 68 dias da semana da página ("[Dec 15, Sun]", "[Feb 6, Thu]")
    # só batem com dezembro de 1968 e janeiro a julho de 1969; antes tudo ia um ano depois (dez/1969 a jul/1970)
    # RC5-419 (revisão de 29/12/2026): a edição é de um ano, 1969, como a página ("Copa de Argentina - 1969"), não 1969 a
    # 1970: os jogos vão de 15/12/1968 (fase regional, que começou antes do ano, como o testar_carga já aceita) a
    # 27/07/1969. O ano_inicio fica 1969 (o clube() reconhece os nomes da página por ele) e a temporada "1969" (ids iguais)
    EdicaoCopa("1969", 1969, 1969, "Copa Argentina 1969", _partes_69(), fases=F_1969, anos_leitura=(1968, 1969),
               regioes=_REGIOES_69, fim_regiao=r"^Quarter-finals", fase_padrao="Fase regional",
               obs="vaga na Recopa Sudamericana 1970; sem os três clubes da Libertadores de 1969 (Estudiantes, River Plate e "
                   "Vélez Sarsfield); fase regional do interior (regiões A a D) e segunda fase em chaves A a H, todas em mata-mata"),
    EdicaoCopa("1970", 1970, 1971, "Copa Argentina 1970", [_ate("argcup70", "This cup was disputed")], fases=F_1970,
               anos_leitura=(1970, 1970),
               obs="inacabada: a final de volta (San Lorenzo x Vélez Sarsfield) nunca foi jogada; sem campeão"),
]
# ARGCOPA-001 (08/12/2026): placares da RSSSF corrigidos pela Wikipédia em espanhol e pela ESPN, que concordam:
# {página: ([(regex da linha, troca)], observação da edição)}
_CORRIGE_RSSSF = {
    "arg2014": ([(r"^(San Lorenzo de Almagro\s+)1-0(\s+Defensa y Justicia)", r"\g<1>1-2\2")],
                "San Lorenzo 1-2 Defensa y Justicia (oitavas): a RSSSF dá 1-0, mas o Defensa segue nas quartas; a Wikipédia em "
                "espanhol e a ESPN dão 1-2"),
    "arg2019": ([(r"^(CA Patronato dlJC\s+\[2\] )1-2( \s*\[1\] CS Dock Sud)", r"\g<1>1-1\2")],
                "Patronato 1-1 Dock Sud, pênaltis 2-1 (32-avos): a RSSSF dá 1-2 com os pênaltis; a Wikipédia em espanhol e a "
                "ESPN dão 1-1"),
    "arg2022": ([(r"^(AA Argentinos Juniors\s+)0- 2(\s+CSyD Defensa y Justicia)", r"\g<1>0- 1\2")],
                "Argentinos Juniors 0-1 Defensa y Justicia (16-avos): a RSSSF dá 0-2; a Wikipédia em espanhol e a ESPN, 0-1"),
}
for _p, (_a, _ob) in {"arg2012": (2011, ""), "arg2013": (2012, "a fase final da RSSSF começa com uma fase preliminar e "
                                                         "os 24-avos de final"),
                      "arg2014": (2013, "a fase final da RSSSF começa com duas rodadas antes dos 16-avos de final"),
                      "arg2015": (2014, ""), "arg2016": (2015, ""), "arg2017": (2016, ""), "arg2018": (2017, ""),
                      "arg2019": (2018, ""), "arg2020": (2019, "jogada de fevereiro de 2020 a dezembro de 2021 (parada pela "
                                                              "pandemia); não houve edição de 2021")}.items():
    _tr, _cor = _CORRIGE_RSSSF.get(_p, ([], ""))
    EDICOES.append(EdicaoCopa(f"{_a}/{(_a + 1) % 100:02d}", _a, _a + 1 if _a != 2019 else 2021,
                              f"Copa Argentina {_a}-{(_a + 1) % 100:02d}", [_trecho(_p)], fases=F_PAG.get(_p, F_ROUND),
                              obs="; ".join(o for o in (_SO_FINAL, _ob, _cor) if o), trocas=_tr,
                              anos_leitura=(2019, 2020) if _a == 2019 else None))
for _a in (2022, 2023, 2024, 2025):
    _tr, _cor = _CORRIGE_RSSSF.get(f"arg{_a}", ([], ""))
    EDICOES.append(EdicaoCopa(str(_a), _a, _a, f"Copa Argentina {_a}", [_trecho(f"arg{_a}")], fases=F_ROUND, trocas=_tr,
                              obs="; ".join(o for o in (_SO_FINAL, _cor) if o)))

COMPETICAO = {
    "slug": SLUG, "nome": "Copa Argentina", "nome_curto": "Copa Argentina", "tipo": "copa", "nivel": None, "pais": "ARG",
    "pais_nome": "Argentina", "regiao": None, "confederacao": "CONMEBOL", "rotulo_painel": "Copa Argentina",
    "menu_painel": "Argentina · Copa Argentina", "do_painel": "da Copa Argentina", "o_painel": "a Copa Argentina",
    "observacao": "Copa nacional da AFA: 1969, 1970 (inacabada, sem campeão) e de 2011/12 em diante. Das edições modernas "
                  "só a fase final (dos 32-avos de final em diante), sem as fases regionais do interior."}

# Wikipédia em espanhol, "Copa Argentina" (Palmarés)
CAMPEOES_WIKI = {"1969": "Boca Juniors", "2011/12": "Boca Juniors", "2012/13": "Arsenal de Sarandí", "2013/14": "Huracán",
                 "2014/15": "Boca Juniors", "2015/16": "River Plate", "2016/17": "River Plate", "2017/18": "Rosario Central",
                 "2018/19": "River Plate", "2019/20": "Boca Juniors", "2022": "Patronato", "2023": "Estudiantes",
                 "2024": "Central Córdoba (Santiago del Estero)", "2025": "Independiente Rivadavia"}

# Parte 3b do parecer de 23/12/2026 (resto do ARGCL-005 / ARG3-022 nesta copa): o local que a RSSSF escreve ao lado do jogo
# e que o leitor comum do local (copa_rsssf._local) não reconhece, porque vem sem a palavra "Estadio": "(Racing, Avellaneda)"
# (o campo do clube e a cidade), "(Rosario, Santa Fe)" (a cidade e a província), "at Almagro" (o campo do clube). Vai para as
# colunas estádio e cidade só onde a nota diz os dois sem dúvida (o campo de um clube, "Estádio do <clube>", como nas ligas
# argentinas; a cidade, sem a província); a nota sai da observação. Ficam na observação, sem prova da cidade: só a província
# ("(Jujuy)", "(Chaco)", "(Mendoza)": a RSSSF de 1969 escreve "(cidade, província)" quando sabe a cidade, e "(Jujuy)" é a
# província de Altos Hornos Zapla, de Palpalá), "(La Tablada, Jujuy)" e "(Godoy Cruz, Mendoza)" (campo e província, sem a
# cidade) e, em 1970, "at General San Martín", "at Bella Vista" e "at Belgrano (RSA)" (nome que pode ser de mais de um campo).
_LOCAIS = {   # nota da RSSSF (sem os parênteses) -> (estádio, cidade); "" = a nota não diz
    "Rosario, Santa Fe": ("", "Rosario"), "Santa Rosa, La Pampa": ("", "Santa Rosa"), "Posadas, Misiones": ("", "Posadas"),
    "San Francisco, Córdoba": ("", "San Francisco"), "Rawson": ("", "Rawson"), "Comodoro Rivadavia": ("", "Comodoro Rivadavia"),
    "Racing, Avellaneda": ("Estádio do Racing Club", "Avellaneda"), "Gimnasia y Tiro, Salta": ("Estádio do Gimnasia y Tiro", "Salta"),
    "Lipton, Corrientes": ("Estádio do Lipton", "Corrientes"),
    "Chaco For Ever, Resistencia": ("Estádio do Chaco For Ever", "Resistencia"),
    "Liga Riojana, La Rioja": ("Estadio Liga Riojana", "La Rioja"),   # o mesmo da linha 72 ("Estadio Liga Riojana, La Rioja")
    "Talleres, Córdoba": ("Estádio do Talleres", "Córdoba"),
    "Talleres, Remedios de Escalada": ("Estádio do Talleres de Remedios de Escalada", "Remedios de Escalada"),
    "Newell's Old Boys, Rosario": ("Estádio do Newell's Old Boys", "Rosario"),
    "Rosario Central, Rosario": ("Estádio do Rosario Central", "Rosario"),
    "Atlético Tucumán, San Miguel de Tucumán": ("Estádio do Atlético Tucumán", "San Miguel de Tucumán"),
    "Central, Santiago del Estero": ("Estádio do Central Córdoba (Santiago del Estero)", "Santiago del Estero"),
    "Parque Mayo, San Juan": ("Parque Mayo", "San Juan"), "Sporting, Punta Alta": ("Estádio do Sporting de Punta Alta", "Punta Alta"),
    "Olimpo, Bahía Blanca": ("Estádio do Olimpo", "Bahía Blanca"), "Colón, Santa Fe": ("Estádio do Colón", "Santa Fe"),
    "Unión, Santa Fe": ("Estádio do Unión", "Santa Fe"), "Atlanta, Buenos Aires": ("Estádio do Atlanta", "Buenos Aires"),
    "Deportivo Morón, Morón": ("Estádio do Deportivo Morón", "Morón"),
    "San Lorenzo de Almagro, Buenos Aires": ("Estádio do San Lorenzo", "Buenos Aires"),
    "Boca Juniors, Buennos Aires": ("Estádio do Boca Juniors", "Buenos Aires"),   # "Buennos": erro de digitação da página
    # 1970 ("at <clube>": o campo do clube; a cidade não vem)
    "at San Martín (TUC)": ("Estádio do San Martín de Tucumán", ""), "at Gimnasia y Tiro": ("Estádio do Gimnasia y Tiro", ""),
    "at Chaco For Ever": ("Estádio do Chaco For Ever", ""), "at Sportivo Estudiantes": ("Estádio do Sportivo Estudiantes", ""),
    "at Godoy Cruz": ("Estádio do Godoy Cruz", ""), "at Banfield": ("Estádio do Banfield", ""), "at Atlanta": ("Estádio do Atlanta", ""),
    "at Guaraní Antonio Franco": ("Estádio do Guaraní Antonio Franco", ""),
    "at General Belgrano": ("Estádio do General Belgrano", ""),
    "in Salta": ("", "Salta"),
    # 2011/12 e 2012/13: o campo do Almagro, que a ESPN chama "Tres de Febrero", em José Ingenieros (nos 3 jogos da copa em que
    # ela dá o estádio); nos outros 2 a ESPN não dá o estádio
    "at Almagro": ("Tres de Febrero", "José Ingenieros"),
}


def _local_da_nota(x) -> None:
    """Põe no jogo (atributos estadio/cidade do Jogo, que o copa_rsssf usa) o local de _LOCAIS e tira a nota dele."""
    n = (x.nota or "").strip()
    n = n[1:-1].strip() if n.startswith("(") and n.endswith(")") else n
    partes = [s.strip() for s in n.split(", ")]
    for k in range(len(partes)):
        cand = ", ".join(partes[k:])
        if cand in _LOCAIS:
            est, cid = _LOCAIS[cand]
            x.estadio, x.cidade = est or None, cid or None
            x.nota = ", ".join(partes[:k])   # o que vem antes ("PSO", "aet", "2-4 pen.") continua com o leitor do local
            return


_ler_edicao = _copa_rsssf.ler_edicao


def _ler_edicao_com_local(copa: Copa, ed: EdicaoCopa):
    jogos, tabelas = _ler_edicao(copa, ed)
    if copa.slug == SLUG:
        for x in jogos:
            # nas edições modernas só o "at Almagro" (a ESPN confirma o estádio); o "at Banfield" de 2011/12 a 2013/14 fica
            # na observação: num deles (Sarmiento de Resistencia x Arsenal, 21/03/2012) a ESPN dá o Tres de Febrero
            if ed.temporada in ("1969", "1970") or (x.nota or "").strip() == "at Almagro":
                _local_da_nota(x)
    return jogos, tabelas


_copa_rsssf.ler_edicao = _ler_edicao_com_local   # (o copa_rsssf.importar chama o ler_edicao do módulo)

COPA = Copa(slug=SLUG, competicao=COMPETICAO, edicoes=EDICOES, fases=FASES, linhas=linhas, clube=clube, clubes=CLUBES,
            autores=autores, campeoes_wiki=CAMPEOES_WIKI, fonte_pagina="https://www.rsssf.org/tablesa/{pagina}.html",
            trocas=[(r"^\[(\w{3} \d{1,2}),? (?:Mo|Tu|We|Th|Fr|Sa|Su)\]\s*$", r"[\1]")],   # "[Mar 18 We]" (arg2015)
            # D5b: hora, estádio, cidade e público da ESPN (arg.copa, 2011 em diante); Argentina UTC-3
            espn=espn_arquivos(SLUG, "arg.copa"), fuso=lambda utc: utc - timedelta(hours=3))

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    importar(COPA, RELATORIO)
