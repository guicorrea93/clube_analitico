"""Gols de pênalti e autor do gol contra na J1, pelos lances da ESPN (liga jpn.1; data/coleta/jpn-1/espn/).

A J.League (página do jogo, em inglês e em japonês, e o jleague.jp) não marca o gol de pênalti e escreve o gol contra
sem o nome ("Own-Goal"; no jleague.jp, "不明"). Os lances da ESPN marcam os dois ("Penalty - Scored" e "Own Goal", com o
jogador). Pendência de fonte de 25/12/2026.

Regra: só num jogo com o mesmo placar nas duas e em que a lista de gols da ESPN fecha com a da J.League: o mesmo número
de gols de cada lado e, na ordem do jogo, cada gol da ESPN no mesmo minuto do da J.League ou a 1 minuto dele (a ESPN
arredonda o minuto de outro jeito em ~10% dos gols; o acréscimo conta como minuto: 90'+2 = 92). Então, gol a gol:
- ESPN "Penalty - Scored" e gol normal na J.League, do mesmo jogador (um pedaço do nome igual, sem acento, ou o nome
  inteiro sem espaço) -> `tipo` = `penalti`;
- ESPN "Own Goal" e "Own-Goal" na J.League -> `jogador` = o nome da ESPN (quem fez o gol contra);
- quando as duas discordam (gol contra numa e gol normal na outra), fica a J.League (a súmula oficial) e conta em
  `discorda`; pênalti de outro jogador na ESPN conta em `nome_diferente` e não marca.
O autor dos gols normais, o minuto e o placar não mudam (valem os da J.League). O gol marcado assim fica com `fonte` =
"J.League Data Site; ESPN (...)". Na ESPN o gol contra vem do lado do time que ganhou o gol, como na J.League.

A ESPN só marca o pênalti de 2016 em diante (de 2006 a 2015 marca poucos, 0 a 10 por ano): antes de 2016, quase todos os
pênaltis seguem como `normal`. De 1993 a 2005 a ESPN não tem lances.
"""
from __future__ import annotations

import re
import unicodedata
from collections import Counter


def _minuto(s: str | None) -> tuple[int | None, int | None]:
    """"14'" -> (14, None); "90'+5'" -> (90, 5)."""
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?$", (s or "").strip())
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


_LIGA = {"de", "da", "do", "dos", "das", "e", "jr", "junior"}
# o mesmo jogador com outro nome (J.League -> ESPN): o coreano Chong Tese/Jong Tae-se, o apelido Papagaio do Rafael
# Elias (Kyoto Sanga) e o Lucão (Lucas Marcos Meireles, Fagiano Okayama)
MESMO_JOGADOR = {("Chong Tese", "Jong Tae-Se"), ("Rafael Elias", "Papagaio"), ("Lucao", "Lucas Marcos Meireles")}


def _pedacos(nome: str) -> set[str]:
    """Pedaços do nome sem acento ("Jô" -> {"jo"}; "Na Sang-Ho" -> {"na", "sang", "ho", "nasangho"}), para ver se a ESPN
    e a J.League falam do mesmo jogador."""
    s = unicodedata.normalize("NFKD", nome or "").encode("ascii", "ignore").decode().lower()
    pedacos = {p for p in re.split(r"[^a-z]+", s) if len(p) >= 2 and p not in _LIGA}
    return pedacos | {re.sub(r"[^a-z]", "", s)}


def _ordem(minuto: int | None, acrescimo: int | None) -> tuple[int, int]:
    """Ordem no jogo: o tempo (45'+2 ainda é o 1º tempo) e o minuto com o acréscimo."""
    m = minuto or 0
    return (0 if m <= 45 else 1, m + (acrescimo or 0))


def marcar(j: dict, lances: list[dict], conta: Counter) -> None:
    """Marca em j["gols"] (da J.League, com "lado" m/v) os pênaltis e os autores dos gols contra da ESPN."""
    esp = [l for l in lances if l["gol"]]
    if not j["gols"]:   # 0 a 0 (ou jogo sem os autores)
        return
    if not esp:
        conta["jogos_sem_lances"] += 1
        return
    lado = {"home": "m", "away": "v"}
    pares = []
    for ld in ("m", "v"):
        es = sorted((l for l in esp if lado.get(l["lado"]) == ld), key=lambda l: _ordem(*_minuto(l["minuto"])))
        js = sorted((g for g in j["gols"] if g["lado"] == ld), key=lambda g: _ordem(g["minuto"], g["acrescimo"]))
        if len(es) != len(js):
            conta["jogos_sem_fechar"] += 1
            return
        for l, g in zip(es, js):
            me = _minuto(l["minuto"])
            if me[0] is None or g["minuto"] is None or abs(sum(v or 0 for v in me) - g["minuto"] - (g["acrescimo"] or 0)) > 1:
                conta["jogos_sem_fechar"] += 1
                return
            pares.append((l, g))
    if len(pares) != len(esp):   # lance sem lado
        conta["jogos_sem_fechar"] += 1
        return
    conta["jogos_fecham"] += 1
    for l, g in pares:
        if l["contra"] != (g["tipo"] == "contra"):
            conta["discorda"] += 1
            continue
        if l["penalti"] and g["tipo"] == "normal":
            if not any(_pedacos(n) & _pedacos(g["jogador"]) or (g["jogador"], n) in MESMO_JOGADOR for n in l["jogadores"]):
                conta["nome_diferente"] += 1
                continue
            g["tipo"], g["espn"] = "penalti", "pênalti"
            conta["penaltis"] += 1
        if l["contra"] and g["tipo"] == "contra" and not g["jogador"]:
            nomes = [n for n in l["jogadores"] if n]
            if nomes:
                g["jogador"], g["espn"] = nomes[0], "autor do gol contra"
                conta["contra_com_nome"] += 1
