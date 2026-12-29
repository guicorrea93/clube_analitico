"""Copas da liga boliviana (fase 4 do plano único, letra b; escopo aprovado pelo Guilherme em 23/12/2026, opção B: uma
competição por troféu, como no precedente argentino). Configuração comum das duas, cada uma importada pelo seu importar.py:

- bol-copa-liga: Copa de la División Profesional ("Copa DivPro"; nome comercial "Copa Tigo" em 2023 e "Copa Paceña" em
  2025 e 2026), 2023, 2025 e 2026: só os clubes da 1ª divisão, fase de grupos e mata-mata em ida e volta. O nome do slug
  fica "copa-liga" e a decisão de 24/11/2026 ("Bolívia sem copa") continua: a Wikipédia em espanhol a trata como a "Copa
  Bolivia", mas só jogam os clubes da 1ª divisão (a RSSSF: "league cup tournament between 16 top level clubs");
- bol-torneo-play-off: Torneo Play Off de la Liga (2008 e 2009) e Torneo de Invierno (2010, o "Torneo Play Off de la Liga
  2010" da RSSSF), o terceiro torneio curto da LFPB, todo em mata-mata, com vaga continental (Libertadores em 2008 e 2009,
  Sul-Americana em 2010); não dá título de campeão boliviano.

Fontes (o importador comum das copas: coleta/comum-sulamerica/copa_rsssf.py):
- RSSSF: a seção da copa nas páginas do ano da bol-1 (data/coleta/bol-1/rsssf/, só leitura): bol2023 ("Copa de la División
  Profesional"), bol2025 ("Copa Paceña"), bol08, bol09 e bol2010 ("Torneo Play Off de la Liga");
- 2026: os 78 jogos da Wikipédia em espanhol (wiki_copa.py; a página local bol2026 da bol-1 não tem a copa e a atual da
  RSSSF só tem 10 dos 64 jogos da fase de grupos); da página atual da RSSSF (cópia de 23/12/2026 em
  data/coleta/bol-copa-liga/rsssf/bol2026.html, atualizada em 19/12/2026) só as tabelas finais dos grupos;
- campeões conferidos com a Wikipédia em espanhol: "Copa Bolivia de Fútbol" (palmarés de 2023, 2025 e 2026) e "Torneos
  cortos de la Primera División de Bolivia" (historial do Torneo Play Off e do Torneo de Invierno).

Os clubes são os da bol-1 (coleta/bol-1/clubes_bol.py), com um nome a mais da Wikipédia ("GV San José" = Gualberto
Villarroel). Nenhum clube novo.

Uso: python coleta/<slug>/importar.py   (ou python coleta/bol-copa-liga/copas_bol.py [slug ...])
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
sys.path.insert(1, str(AQUI.parent / "bol-1"))
import autores  # noqa: E402  (o da bol-1)
import ler_rsssf  # noqa: E402  (o da bol-1: páginas em data/coleta/bol-1/rsssf)
import rsssf_sul  # noqa: E402
import wiki_copa  # noqa: E402
from clubes_bol import CLUBES, clube as clube_bol  # noqa: E402
from copa_rsssf import Copa, EdicaoCopa, importar  # noqa: E402

PASTA_PROPRIA = RAIZ / "data" / "coleta" / "bol-copa-liga" / "rsssf"   # bol2026.html: cópia da página atual da RSSSF

# nomes que a bol-1 não conhece (só a Wikipédia de 2026 os usa)
_ALIAS = {"gv san jose": "Gualberto Villarroel"}


def clube(nome: str, ano: int) -> str | None:
    return _ALIAS.get(rsssf_sul.chave(nome)) or clube_bol(nome, ano)


# erros de digitação nos autores dos gols, nos trechos destas copas: (página, linha) -> (trecho, troca, motivo)
CONSERTA_TEXTO = {
    ("bol2023", 975): ("Osorio 70pen, Dorny", "Osorio 70pen; Dorny",
                       "Indep. Petrolero 1-4 Always Ready: vírgula no lugar do ponto e vírgula depois do gol do mandante"),
    ("bol2010", 564): ("Christian Maciel Ruiz, 26,", "Christian Maciel Ruiz 26,",
                       "Real Potosí 3-0 Universitario Sucre: vírgula a mais entre o nome e o minuto"),
    # BOLCL-001 (23/12/2026): a marca de nota da página ("*League Cup") grudada no fim da linha de autores virava parte do
    # nome do autor ("Dennis Franklin Pinto 84pen] *League Cup")
    ("bol2023", 1050): ("84pen] *League Cup", "84pen]",
                        "Always Ready 3-1 Vaca Díez: a marca de nota \"*League Cup\" grudada no fim da linha de autores"),
}


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto da página: a cópia própria (bol2026, a página atual da RSSSF) ou a da bol-1 (com os consertos dela), com os
    consertos de CONSERTA_TEXTO."""
    arq = PASTA_PROPRIA / f"{pagina}.html"
    if arq.exists():
        ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_sul.texto(arq)]
    else:
        ls = list(ler_rsssf.linhas(pagina))
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    return tuple(ls)


def _linha(pagina: str, inicio: str, depois: int = 0, igual: bool = True) -> int:
    """Primeira linha (a partir de `depois`) igual a `inicio` (ou que começa com ele, igual=False)."""
    ls = linhas(pagina)
    return next(i for i in range(depois, len(ls)) if (ls[i].strip() == inicio if igual else ls[i].strip().startswith(inicio)))


def _grupos(pagina: str, ini: int, fim: int, ano: int) -> dict[str, str]:
    """Clube -> grupo pelas tabelas finais ("Grupo A" / "Group A" e as linhas " 1.Bolívar  10 ..."): os jogos da fase de
    grupos vêm por rodada, sem o título do grupo (e, em 2025 e 2026, com jogos entre clubes de grupos diferentes, que
    ficam sem grupo)."""
    saida, grupo = {}, None
    for l in linhas(pagina)[ini:fim]:
        s = l.strip()
        if m := re.match(r"^(?:Grupo|Group) ([A-D])$", s):
            grupo = m.group(1)
            continue
        if not s:
            grupo = None
            continue
        if grupo and (m := re.match(r"^\d+\.\s*(.+?)\s{2,}\d+\s", s)):
            c = clube(m.group(1), ano)
            assert c, (pagina, s)
            saida[c] = grupo
    return saida


# ------------------------------------------------------------------------------------------------ bol-copa-liga
GRU, REP, QUA, SEM, FIN = "Fase de grupos", "Repescagem", "Quartas de final", "Semifinal", "Final"
FASES_COPA = [(r"^NUNCA$", f) for f in (GRU, REP, QUA, SEM)] + [(r"^Final$", FIN)]
_F_COPA = [(r"^Group Stage$", GRU), (r"^Playoff Round$", REP), (r"^Quarterfinals$", QUA), (r"^Semifinals$", SEM),
           (r"^Final$", FIN)]


def _ed_copa(ano: int, nome: str, pagina: str, titulo: str, ate: str, obs: str, **kw) -> EdicaoCopa:
    """Edição da RSSSF: do "Round 1" (depois do título da copa e da 1ª cópia das tabelas finais, que a página repete no
    fim da fase de grupos) até o título da competição seguinte."""
    secao = _linha(pagina, titulo, depois=300)
    ini = _linha(pagina, "Round 1", depois=secao)
    fim = _linha(pagina, ate, depois=ini, igual=False)
    return EdicaoCopa(str(ano), ano, ano, nome, [(pagina, ini, fim)], fases=_F_COPA, fase_padrao=GRU,
                      grupos_clubes={GRU: _grupos(pagina, ini, fim, ano)}, obs=obs, **kw)


# 2023: duas datas da RSSSF contra a Wikipédia em espanhol e a ESPN (data/coleta/bol-1/espn/bol1_2023.json), que concordam
# entre si: vale a data delas, com a da RSSSF na observação do jogo (a data no começo da linha vale só para o jogo)
_NOTA_DATA = "  [data pela Wikipédia em espanhol e pela ESPN; a RSSSF dá {}]"
_TROCAS_2023 = [
    # a ESPN dá 0-0 neste jogo (placar não atualizado); a RSSSF e a Wikipédia dão 2-2
    (r"^(Nacional Potosí   2-2 Univ\. de Vinto)$", "Mar 19  \\1" + _NOTA_DATA.format("13/03")),
    (r"^(Libertad          2-1 Royal Pari)$", "Aug 16  \\1" + _NOTA_DATA.format("15/08")),
]


def _ed_2026() -> EdicaoCopa:
    ini = _linha("bol2026", "Final Tables:", depois=_linha("bol2026", "Copa Paceña", depois=300))
    fim = _linha("bol2026", "Quarterfinals", depois=ini)
    grupos = _grupos("bol2026", ini, fim, 2026)

    def extras() -> list:
        js = wiki_copa.jogos(2026)
        for j in js:
            if j.fase == GRU and grupos.get(clube(j.mandante, 2026)) == grupos.get(clube(j.visitante, 2026)):
                j.grupo = grupos[clube(j.mandante, 2026)]
            # BOLCL-002 (23/12/2026): ida das quartas, Always Ready 1-1 The Strongest: a Wikipédia em espanhol dá 21/10; a
            # RSSSF (bol2026, "[Oct 22]") e a Wikipédia em inglês ("2026 Copa Bolivia", Villa Ingenio) dão 22/10: vale 22/10
            if j.fase == QUA and (clube(j.mandante, 2026), clube(j.visitante, 2026)) == ("Always Ready", "The Strongest"):
                assert j.data == "2026-10-21", j.data
                j.data = "2026-10-22"
                j.nota = "; ".join(x for x in (j.nota, "data pela RSSSF e pela Wikipédia em inglês (22/10); a Wikipédia em "
                                               "espanhol dá 21/10") if x)
        return js
    return EdicaoCopa("2026", 2026, 2026, "Copa de la División Profesional 2026 (Copa Paceña)", [("bol2026", ini, fim)],
                      fases=_F_COPA, fase_padrao=GRU, extras=extras, grupos_clubes={GRU: grupos},
                      obs="16 clubes em 4 grupos de 4, 8 jogos por clube (os 6 do grupo, em ida e volta, e 2 contra clubes "
                          "de outros grupos, que ficam sem grupo); os 2 primeiros de cada grupo às quartas; quartas, "
                          "semifinal e final em ida e volta. Os 78 jogos são da Wikipédia em espanhol (\"Copa de la División "
                          "Profesional 2026\": as tabelas Fixture e os {{Partido}} do mata-mata, com os autores dos gols só "
                          "do mata-mata): a página da RSSSF de 2026 só tem 10 dos 64 jogos da fase de grupos; dela vêm só "
                          "as tabelas finais dos grupos (cópia de 23/12/2026, atualizada em 19/12/2026). Os 10 jogos de "
                          "grupo e os 14 do mata-mata que a RSSSF tem batem em placar e mando; uma data diverge: Always "
                          "Ready x The Strongest, ida das quartas, 21/10 na Wikipédia em espanhol e 22/10 na RSSSF e na "
                          "Wikipédia em inglês (vale 22/10; BOLCL-002). "
                          "As tabelas da RSSSF fecham com os jogos, menos os pontos do Nacional Potosí (16 na tabela; 5 "
                          "vitórias e 2 empates dão 17, como na Wikipédia); as da Wikipédia têm 3 erros de gols (San Antonio "
                          "Bulo Bulo, ABB e Blooming) que a RSSSF não tem. Os autores dos gols do mata-mata vêm da Wikipédia "
                          "(o gols.csv do importador comum marca a fonte como RSSSF)")


EDICOES_COPA = [
    _ed_copa(2023, "Copa de la División Profesional 2023 (Copa Tigo)", "bol2023", "Copa de la División Profesional",
             "Copa Simón Bolívar",
             "17 clubes em 3 grupos (A e C com 6, B com 5), em ida e volta dentro do grupo, com uma folga por rodada; os 3 "
             "primeiros dos grupos A e C e os 2 primeiros do B às quartas; quartas, semifinal e final em ida e volta. "
             "A RSSSF e a Wikipédia em espanhol batem no campeão, no vice e nos 94 jogos (a Wikipédia chama esta edição "
             "de \"III\" porque conta a Copa Liga de 1979, que fica para as copas antigas). Duas datas da RSSSF trocadas "
             "pela da Wikipédia e da ESPN, que concordam: Nacional Potosí x Universitario de Vinto 19/03 (RSSSF 13/03) e "
             "Libertad Gran Mamoré x Royal Pari 16/08 (RSSSF 15/08)", trocas=_TROCAS_2023),
    _ed_copa(2025, "Copa de la División Profesional 2025 (Copa Paceña)", "bol2025", "Copa Paceña", "Copa Simón Bolívar",
             "16 clubes em 4 grupos de 4, 14 jogos por clube (os 6 do grupo, em ida e volta, e 8 contra clubes de outros "
             "grupos, que ficam sem grupo); o 1º de cada grupo às quartas, o 2º e o 3º à repescagem (\"Playoff Round\", ida e "
             "volta); quartas, semifinal e final em ida e volta. A RSSSF e a Wikipédia em espanhol (\"Copa Bolivia 2025\") "
             "batem no campeão, no vice e nos 134 jogos"),
    _ed_2026(),
]

# Wikipédia em espanhol, "Copa Bolivia de Fútbol" (palmarés) e "Copa de la División Profesional" (ediciones)
CAMPEOES_COPA = {"2023": "Bolívar", "2025": "Nacional Potosí", "2026": "Always Ready"}

COMP_COPA = {
    "slug": "bol-copa-liga", "nome": "Copa da Liga Boliviana", "nome_curto": "Copa da Liga", "tipo": "copa", "nivel": None,
    "pais": "BOL", "pais_nome": "Bolívia", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Copa da Liga Boliviana", "menu_painel": "Bolívia · Copa da Liga", "do_painel": "da Copa da Liga Boliviana",
    "o_painel": "a Copa da Liga Boliviana",
    "observacao": "Copa de la División Profesional (Copa DivPro; \"Copa Tigo\" em 2023, \"Copa Paceña\" em 2025 e 2026), a "
                  "copa da 1ª divisão boliviana organizada pela FBF dentro da temporada desde 2023 (2024 sem edição): só os "
                  "clubes da 1ª divisão, fase de grupos e mata-mata; o campeão vai à Libertadores e o vice à Sul-Americana. "
                  "A Wikipédia em espanhol a trata como a \"Copa Bolivia\"; fica como copa da liga (como a RSSSF), e a "
                  "Bolívia continua sem copa nacional (decisão de 24/11/2026)."}

# ------------------------------------------------------------------------------------------------ bol-torneo-play-off
PRI, RSF, RFI, QUA_P = "Primeira fase", "Repescagem: semifinal", "Repescagem: final", "Quartas de final"
FASES_PO = [(r"^NUNCA$", f) for f in (PRI, RSF, RFI, QUA_P, SEM)] + [(r"^Final$", FIN)]
_F_2008 = [(r"^First Round$", PRI), (r"^Losers Round Semifinals$", RSF), (r"^Losers Round Final$", RFI),
           (r"^Winners Round \(Quarterfinals\)$", QUA_P), (r"^Semifinals$", SEM), (r"^Final$", FIN)]
_F_2009 = [(r"^Round 1$", PRI), (r"^Round 2 Losers Playoff$", RSF), (r"^Round 3 Losers Playoff$", RFI),
           (r"^Round 2 Winners Playoff$", QUA_P), (r"^Semifinals$", SEM), (r"^Final$", FIN)]
_F_2010 = [(r"^First Round$", PRI), (r"^Second Round$", QUA_P), (r"^Semifinals$", SEM), (r"^Final$", FIN)]


def _ed_po(ano: int, nome: str, pagina: str, fases: list, ate: str, obs: str, **kw) -> EdicaoCopa:
    ini = _linha(pagina, f"Torneo Play Off de la Liga {ano}", depois=300)
    fim = _linha(pagina, ate, depois=ini, igual=False)
    return EdicaoCopa(str(ano), ano, ano, nome, [(pagina, ini, fim)], fases=fases, fase_padrao=PRI, obs=obs, **kw)


EDICOES_PO = [
    _ed_po(2008, "Torneo Play Off de la Liga 2008", "bol08", _F_2008, "Second Level 2008",
           "12 clubes; 1ª fase em ida e volta; os 6 vencedores à fase dos vencedores (quartas, 3 confrontos) e os 4 "
           "melhores perdedores à repescagem (semifinal e final), cujo vencedor (San José) foi à semifinal; semifinal e "
           "final em ida e volta. O campeão foi à Libertadores 2009 (Bolivia 3). As datas da repescagem e das quartas se "
           "cruzam (a RSSSF põe a repescagem antes)"),
    _ed_po(2009, "Torneo Play Off de la Liga 2009", "bol09", _F_2009, "Copa Simón Bolívar",
           "11 clubes (o Nacional Potosí, rebaixado, não jogou; o Real Potosí folgou na 1ª rodada); confrontos decididos "
           "por pontos (empatados em pontos: pênaltis na 2ª e na 3ª rodada, 3º jogo na semifinal e na final), não pelo "
           "saldo: o Oriente Petrolero passou pelo San José nas quartas com 1-2 no agregado; os 3 vencedores das quartas e "
           "o da repescagem à semifinal; os 3º jogos da semifinal em Cochabamba. O campeão foi à Libertadores 2010 "
           "(Bolivia 3)"),
    _ed_po(2010, "Torneo de Invierno 2010 (Torneo Play Off de la Liga 2010)", "bol2010", _F_2010, "Torneo Clausura",
           "12 clubes, entre o Apertura e o Clausura; a Wikipédia em espanhol o chama de \"Torneo de Invierno 2010\". 1ª "
           "fase em ida e volta, os 6 vencedores e os 2 melhores perdedores (The Strongest e Blooming) às quartas; "
           "confrontos por pontos, com 3º jogo de desempate na semifinal (Bolívar 1-2 San José, 7/7) e na final (Oriente "
           "Petrolero 1-1 San José, 6-5 nos pênaltis, 21/7): o campeão sai do 3º jogo da final. A RSSSF e a Wikipédia batem "
           "no campeão, no vice e nos 28 jogos. A vaga na Sul-Americana 2011 foi para o San José (o Oriente já estava "
           "classificado). Bolívar x The Strongest da 1ª fase (2-0 e 0-2): pênaltis 4-3 para o Bolívar pela Wikipédia em "
           "espanhol (cobrança a cobrança) e pela em inglês (temporada e página do Bolívar); a RSSSF dá 5-4 para o The "
           "Strongest (BOLPO-001)", final_desempate=True,
           # BOLPO-001 (23/12/2026): três fontes contra a RSSSF nos pênaltis da volta da 1ª fase; desde 25/12/2026 (parte
           # 3a) pelo corrige do importador comum, sem trocar a linha, e com a fonte também na observação do jogo
           corrige=[{"jogo": r"^The Strongest\s+2-0 Bolívar\s+\[5-4 pen\]\s*$", "pen": (3, 4),
                     "obs": "pênaltis 3-4 para o Bolívar pela Wikipédia em espanhol (cobrança a cobrança) e pela em inglês "
                            "(temporada e página do Bolívar); a RSSSF dá 5-4 para o The Strongest (BOLPO-001)"}]),
]

# Wikipédia em espanhol, "Torneos cortos de la Primera División de Bolivia" (Historial Torneo Play Off / Torneo de Invierno)
CAMPEOES_PO = {"2008": "Real Potosí", "2009": "Real Potosí", "2010": "Oriente Petrolero"}

COMP_PO = {
    "slug": "bol-torneo-play-off", "nome": "Torneo Play Off da Liga Boliviana", "nome_curto": "Torneo Play Off",
    "tipo": "copa", "nivel": None, "pais": "BOL", "pais_nome": "Bolívia", "regiao": None, "confederacao": "CONMEBOL",
    "rotulo_painel": "Torneo Play Off", "menu_painel": "Bolívia · Torneo Play Off", "do_painel": "do Torneo Play Off",
    "o_painel": "o Torneo Play Off",
    "observacao": "Torneo Play Off de la Liga (2008 e 2009) e Torneo de Invierno (2010): o terceiro torneio curto da liga "
                  "profissional boliviana (LFPB), em mata-mata entre os clubes da 1ª divisão, com repescagem dos melhores "
                  "perdedores; dava vaga na Libertadores (2008 e 2009) ou na Sul-Americana (2010), não o título de campeão "
                  "boliviano (os campeonatos da temporada estão na bol-1)."}

# ------------------------------------------------------------------------------------------------ comum
CONFIG = {
    "bol-copa-liga": (COMP_COPA, EDICOES_COPA, FASES_COPA, CAMPEOES_COPA, [GRU]),
    "bol-torneo-play-off": (COMP_PO, EDICOES_PO, FASES_PO, CAMPEOES_PO, []),
}


def copa(slug: str) -> Copa:
    comp, eds, fases, camp, pontos = CONFIG[slug]
    return Copa(slug=slug, competicao=comp, edicoes=eds, fases=fases, linhas=linhas, clube=clube, clubes=CLUBES,
                autores=autores, campeoes_wiki=camp, fonte_pagina="https://www.rsssf.org/tablesb/{pagina}.html",
                fases_pontos=pontos)


def rodar(slug: str) -> None:
    importar(copa(slug), RAIZ / "docs" / "coleta" / f"{slug}.md")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in sys.argv[1:] or list(CONFIG):
        rodar(s)
