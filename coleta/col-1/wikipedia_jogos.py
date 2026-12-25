"""Jogos da Wikipédia em espanhol (data/coleta/col-1/wikipedia/es_<chave>.txt), para os anos que a RSSSF não tem.

As páginas não têm modelo único; o leitor aceita os dois formatos que aparecem:
- lista: tabela com colunas "Local / Resultado / Visitante" (às vezes "Equipo Local"), com "Fecha N" no título da tabela
  ou da seção (a data da rodada vem no título da seção: "Fecha 3 — 18 de febrero de 1962");
- matriz: tabela de confrontos, com as siglas dos clubes no cabeçalho ("[[América de Cali|AME]]") e o mandante na linha.
Numa mesma seção com lista e matriz, fica a lista (a matriz repete os jogos).

A fase vem do título de seção de nível 2 ("Torneo Apertura", "Cuadrangulares semifinales", "Hexagonal final"), o grupo do
título "Grupo A". Placar com o do tribunal entre parênteses ("2 - 2 (0-1)") vale o do tribunal (awd), com o de campo na nota.
Devolve rsssf_sul.Jogo com texto "wiki-es_<chave>:<linha>".

Desde 24/12/2026 (item 5 do parecer da revisão de 23/12) a leitura é a do leitor comum
(coleta/comum-sulamerica/wikipedia_jogos_sul.py, modo "col1"); aqui ficam as fases, os anos com formatos próprios
(ANOS_LISTAS, ANOS_TEXTO, ANOS_COMPLEMENTO) e o que é só da col-1: o complemento de 1966 pela tabela de confrontos
(CO-004) e as datas e rodadas tiradas das listas (CO-020). A col-copa usa este leitor trocando o PASTA.

Uso: jogos(chave) -> list[Jogo]; python coleta/col-1/wikipedia_jogos.py <chave> ... (resumo)
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
import wikipedia_jogos_sul as _wjs  # noqa: E402
from rsssf_sul import Jogo  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "col-1" / "wikipedia"
MESES = _wjs.MESES
_SCORE = _wjs._SCORE
_FORA = _wjs.FORA_PADRAO


# título de seção -> fase do pacote ("" = fase de pontos corridos)
FASES = [
    (r"todos contra todos|^resultados|primera vuelta|segunda vuelta|fase regular|campeonato$|^torneo$", ""),
    (r"^torneo apertura|^apertura", "Apertura"), (r"^torneo finalizaci[oó]n|^finalizaci[oó]n", "Finalización"),
    (r"octavos", "Oitavas de final"), (r"cuartos", "Quartas de final"), (r"^semifinal", "Semifinal"),
    (r"cuadrangulares semifinales|cuadrangulares$", "Quadrangulares semifinais"), (r"cuadrangular final", "Quadrangular final"),
    (r"hexagonal", "Hexagonal final"), (r"octogonal", "Octogonal final"), (r"pentagonal", "Pentagonais"),
    (r"triangular", "Triangulares"), (r"desempate", "Desempate do título"), (r"^final|gran final", "Final"),
]


# CO-004: anos com a 3ª e a 4ª volta em listas sem cabeçalho (4 células: "América | 1 | 0 | Medellín"; 3 células: "Quindío ||
# 2–1 || América") ou com o cabeçalho "Res." (1963)
# 1953 (CO-022, 23/12/2026): a leitura das listas pega o Quindío 1-0 Santa Fe da fecha 19, que a da matriz perdia e com o
# qual a tabela da RSSSF (col53:14) fecha
ANOS_LISTAS = {1953, 1954, 1955, 1958, 1959, 1960, 1961, 1963, 1974}   # 1954 e 1974: datas dos títulos das rodadas (CO-020)
ANOS_TEXTO = {1989}   # CO-006: jogos em texto solto sob os títulos das rodadas
# CO-004 (23/12/2026): a lista por rodada de 1966 tem 350 dos 364 jogos (fechas 11, 15, 22 e 46 incompletas); a tabela de
# confrontos no fim da página (dois placares por célula, um por linha) tem os 364: os jogos que faltam na lista saem dela
ANOS_COMPLEMENTO = {1966}


def _matriz_multilinha(ls: list[str], ano: int) -> list[tuple[str, str, int, int, int]]:
    """Tabela de confrontos com os placares de cada célula em linhas seguidas ("|1:1" e "2:1" na linha de baixo): devolve
    [(mandante, visitante, gm, gv, nº da linha do placar)]. Mandante é o clube da linha; visitante, a sigla da coluna."""
    saida, siglas, mand, col, dentro = [], [], None, -1, False
    for i, l in enumerate(ls):
        s = l.strip()
        if s.startswith("!") and (a := _alvo(s)):
            if not dentro:
                siglas = []
            dentro = True
            siglas.append(a)
            continue
        if not dentro:
            continue
        if s.startswith("|}"):
            dentro = False
            continue
        if s.startswith("|-"):
            mand, col = None, -1
            continue
        if s.startswith("|") and mand is None and (ma := re.search(r"\[\[([^\]|]+)", s)):
            mand = ma.group(1).strip()
            continue
        if s.startswith("|") and mand:
            col += 1
            cel = s[1:]
        elif mand and s:
            cel = s   # 2º placar da célula, na linha de baixo
        else:
            continue
        for ms in _SCORE.finditer(_limpa(cel)):
            if 0 <= col < len(siglas):
                saida.append((mand, siglas[col], int(ms.group(1)), int(ms.group(2)), i))
    return saida


def _complemento(js: list[Jogo], ls: list[str], chave: str, ano: int) -> list[Jogo]:
    """CO-004 (1966): jogos da tabela de confrontos que a lista por rodada não tem (por par mandante x visitante e placar;
    o que a lista já tem fica como está; jogo com o mando trocado entre a lista e a tabela de confrontos, o mesmo placar
    visto do outro lado, conta como o mesmo jogo e fica o da lista). Sem rodada nem data: a tabela de confrontos não diz."""
    from clubes_col import clube
    tem = Counter((clube(j.mandante, ano), clube(j.visitante, ano), j.gm, j.gv) for j in js)
    resto = []
    for m, v, gm, gv, i in _matriz_multilinha(ls, ano):
        k = (clube(m, ano), clube(v, ano), gm, gv)
        if tem[k] > 0:
            tem[k] -= 1
        else:
            resto.append((m, v, gm, gv, i))
    novos = []
    for m, v, gm, gv, i in resto:
        trocado = (clube(v, ano), clube(m, ano), gv, gm)
        if tem[trocado] > 0:   # Medellín x Nacional (fechas 12 e 25): a lista e a tabela de confrontos trocam o mando
            tem[trocado] -= 1
            continue
        novos.append(Jogo(linha=i, mandante=m, visitante=v, gm=gm, gv=gv, fase="",
                          nota="jogo da tabela de confrontos da Wikipédia em espanhol (falta na lista por rodada; sem data) (CO-004)",
                          texto=f"wiki-es_{chave.replace(' ', '_')}:{i}"))
    return novos


def jogos(chave: str) -> list[Jogo]:
    js = _jogos(chave)
    ano = int(chave[:4])
    if ano in ANOS_COMPLEMENTO:
        ls = (PASTA / f"es_{chave.replace(' ', '_')}.txt").read_text(encoding="utf-8").splitlines()
        js += _complemento(js, ls, chave, ano)
    if ano <= 1990 and any(j.data is None or j.rodada is None for j in js):
        _datas_das_listas(js, chave, ano)
    return js


def _datas_das_listas(js: list[Jogo], chave: str, ano: int) -> None:
    """CO-020 (23/12/2026): jogos sem data ou sem rodada (lidos da tabela de confrontos, ou de anos em que a lista só é lida
    para isto) recebem a data e a rodada do mesmo jogo (mandante, visitante e placar) na leitura das listas por rodada da
    mesma página. Só preenche o que está vazio; nenhum jogo entra nem sai."""
    from clubes_col import clube
    k = lambda j: (clube(j.mandante, ano), clube(j.visitante, ano), j.gm, j.gv)
    torneio = {"", "Apertura", "Finalización"}   # 1968: a lista por rodada cobre o ano todo (fase "") e a matriz, os dois torneios
    pool: dict[tuple, list[Jogo]] = {}
    for a in _jogos(chave, forca_listas=True):
        if a.data or a.rodada is not None:
            pool.setdefault(k(a), []).append(a)
    for j in js:
        if (j.data is None or j.rodada is None) and pool.get(k(j)):
            # com rodada conhecida, só o jogo da mesma rodada (o mesmo par pode repetir o placar em outra volta)
            cands = [a for a in pool[k(j)] if (j.rodada is None or a.rodada == j.rodada)
                     and (a.fase == j.fase or ("" in {a.fase, j.fase} and {a.fase, j.fase} <= torneio))]
            if not cands:
                continue
            a = cands[0]
            pool[k(j)].remove(a)
            j.data = j.data or a.data
            j.rodada = j.rodada if j.rodada is not None else a.rodada


_L = _wjs.Leitor("col-1", PASTA, FASES, (), modo="col1", fora=_FORA, limpa_rsplit=False, tpl_fecha_na_linha=False,
                 pilha=False, lista_tira_matriz="1964", data_titulo_so_rodada=True, col1_texto=True,
                 anos_listas=ANOS_LISTAS, anos_texto=ANOS_TEXTO)


def _fase(titulo: str) -> str:
    return _L._fase(titulo)


def _limpa(c: str) -> str:
    return _L._limpa(c)


def _alvo(c: str) -> str | None:
    return _L._alvo(c)


def _celulas(linha: str) -> list[str]:
    return _L._celulas(linha)


def _jogos(chave: str, forca_listas: bool = False) -> list[Jogo]:
    _L.pasta = PASTA   # (a col-copa troca o PASTA do módulo)
    return _L.jogos(chave, forca_listas=forca_listas)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(a)
        print(a, len(js), "jogos", dict(Counter((j.fase, j.grupo) for j in js)))
