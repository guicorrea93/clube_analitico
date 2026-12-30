"""As temporadas em fases da 1ª divisão da Índia (o "parte2" dos modelos; aqui as fases saem de edicoes.EDICOES e este
módulo só monta a classificação e a conta dos jogos esperados de cada fase):
- NFL 1996/97: dois grupos de 6 em turno único e a segunda fase com os 8 primeiros em turno e returno (sem os pontos da
  primeira);
- NFL 1998/99: dois grupos de 6 em turno e returno e a "Super League" com os 3 primeiros de cada, em turno e returno
  (sem os pontos da primeira);
- I-League 2020/21 e 2021/22: a primeira fase em turno único e a segunda em dois grupos (o do título e o do
  rebaixamento), com os pontos acumulados da primeira ("acumulada": a tabela da segunda fase da RSSSF já soma as duas);
- ISL: a fase de liga e o playoff (semifinais em ida e volta e final; de 2022/23 em diante com a eliminatória do 3º ao
  6º), em importar.py.

classificacao_fases(partes) -> [linhas]: a tabela da última fase (nas acumuladas, o grupo do título e depois o do
rebaixamento, com as posições da RSSSF) e, abaixo, os eliminados de cada fase anterior (D-02, D-263): pelos pontos da
fase (por jogo só entre grupos de tamanhos diferentes, D-247), pelo saldo e pelos gols pró, não pela posição no grupo
(a opção C, recusada). Nas fases sem pontos acumulados os números somam as tabelas das fases (os jogos
todos da edição); nas acumuladas, os da tabela da segunda fase.
"""
from __future__ import annotations


def _soma(linhas: list[dict]) -> dict:
    s = {k: 0 for k in ("jogos", "v", "e", "d", "gp", "gc", "pontos")}
    for x in linhas:
        for k in s:
            s[k] += x[k]
    return s


def _ordem_eliminados(bloco: list[tuple[dict, str, int]]) -> list[dict]:
    """Os eliminados na mesma fase (D-02, D-263): num grupo só, a ordem da tabela; entre grupos em paralelo, pelos pontos
    da fase (por jogo, com o saldo e os gols pró por jogo, só quando os grupos têm tamanhos diferentes, D-247), depois o
    saldo e os gols pró; no mesmo grupo e com os mesmos números, a ordem da tabela. A posição no grupo antes dos pontos
    (opção C da D-247) foi recusada."""
    if len({g for _, g, _ in bloco}) <= 1:
        return [x for x, _, _ in sorted(bloco, key=lambda b: b[0]["pos"])]
    por_jogo = len({n for _, _, n in bloco}) > 1
    val = lambda x, v: v / (x["jogos"] or 1) if por_jogo else v
    return [x for x, _, _ in sorted(bloco, key=lambda b: (-val(b[0], b[0]["pontos"]), -val(b[0], b[0]["gp"] - b[0]["gc"]),
                                                           -val(b[0], b[0]["gp"]), b[0]["pos"]))]


def classificacao_fases(partes: list[tuple[dict, dict]]) -> list[dict]:
    com_tab = [(f, d) for f, d in partes if d["tabelas"] and f["tipo"] != "mata_mata"]
    if not com_tab:
        return []
    acumulada = any(f.get("acumulada") for f, _ in com_tab)
    if acumulada:   # o grupo do título e o do rebaixamento, com as posições da RSSSF (7., 8., ...)
        linhas = []
        for f, d in com_tab:
            if f.get("acumulada"):
                for x in d["tabelas"][f["grupo"]]:
                    linhas.append(dict(x, fase_final=f["grupo"]))
        return sorted(linhas, key=lambda x: x["pos"])
    # sem pontos acumulados: a última fase em cima, os eliminados abaixo; os números somam as fases
    por_clube: dict[str, list[dict]] = {}
    for f, d in com_tab:
        for g, ls in d["tabelas"].items():
            for x in ls:
                por_clube.setdefault(x["clube"], []).append(x)
    vistos, saida = set(), []
    for f, d in reversed(com_tab):
        bloco = []
        for g, ls in d["tabelas"].items():
            for x in ls:
                if x["clube"] not in vistos:
                    bloco.append((x, g, len(ls)))
        for x in _ordem_eliminados(bloco):
            vistos.add(x["clube"])
            s = _soma(por_clube[x["clube"]])
            saida.append(dict(x, **s, fase_final=f["nome"]))
    return saida
