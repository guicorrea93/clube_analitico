"""Lê os jogos e as tabelas de cada edição da liga de Port Vila (van-2) nas páginas da RSSSF da van-1 (data/coleta/van-1/
rsssf/), trecho a trecho (edicoes.py), com o leitor comum (rsssf_oce.ler), e confere a soma dos jogos com as tabelas.

- "A bt B" / "A lt B" (só o vencedor) e "A drw B" (empate sem placar): o leitor comum não lê; viram "w-l" / "l-w" (vitória
  sem gols conhecidos, como a tabela conta: "[*] missing goals") e "0-0 [drw]" (empate sem placar), como na tuv-1;
- jogos sem placar ("-", "n/p", "bye") ficam de fora, salvo os de explicacoes.CORRIGE;
- a mesma tabela repetida no topo e no fim do trecho entra uma vez; a do meio da temporada ("Halfway Table") não;
- o ano das datas: julho a dezembro no ano inicial, janeiro a junho no final; nas temporadas de mais de um ano civil, da
  linha de edicoes.LINHA_ANO_FIM em diante tudo é do ano final;
- no Top-4 em mata-mata (2017 a 2019/20), a etapa ("Grand Final Qualifier", "Semifinal"...) vai na observação do jogo.

Uso como biblioteca: conferir(edicao) -> (jogos, tabelas, tabelas conferidas, divergências, nomes sem clube).
Uso direto: python coleta/van-2/ler.py [-v] [temporada ...]
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
sys.path.insert(0, str(AQUI))
import rsssf_oce  # noqa: E402
from clubes_van2 import clube  # noqa: E402
from edicoes import EDICOES, LINHA_ANO_FIM, PASTA_RSSSF, TOP4, UNICA, Edicao  # noqa: E402

ETAPAS = {"grand final qualifier": "Top-4, qualificatória da final (o vencedor vai direto à final)",
          "semifinal qualifier": "Top-4, qualificatória da semifinal",
          "semifinal qualifier replay": "Top-4, qualificatória da semifinal, jogo repetido depois do empate",
          "semifinal": "Top-4, semifinal", "grand final": "Top-4, final"}


@dataclass
class J:
    pagina: str
    linha: int
    fase: str
    grupo: str
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    rodada: int | None = None
    data: str | None = None
    especial: str = ""
    nota: str = ""
    gols_texto: str = ""
    pen_m: int | None = None
    pen_v: int | None = None
    prorrogacao: bool = False
    gm_of: int | None = None
    gv_of: int | None = None
    correcao: str = ""
    etapa: str = ""
    sem_placar: str = ""   # "bt"/"lt" (só o vencedor) ou "drw" (empate sem placar)
    nome_m: str = ""
    nome_v: str = ""


@dataclass
class T:
    pagina: str
    linha: int
    fase: str
    grupo: str
    linhas: list[dict] = field(default_factory=list)
    titulo: str = ""
    usada: bool = False


@lru_cache(maxsize=None)
def linhas(pagina: str) -> tuple[str, ...]:
    """Texto puro da página, com as trocas de explicacoes.CONSERTA_TEXTO (cada uma com o motivo). Nenhuma troca muda o
    número de linhas: a numeração é a do rsssf_oce.texto."""
    from explicacoes import CONSERTA_TEXTO
    ls = [l.replace("–", "-").replace("—", "-") for l in rsssf_oce.texto(PASTA_RSSSF / f"{pagina}.html")]
    for (pg, n), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if pg == pagina:
            assert antes in ls[n], f"{pagina}:{n} mudou: {ls[n]!r}"
            ls[n] = ls[n].replace(antes, depois)
    # data com estádio e cidade ("[Jun 9, Luganville Soccer City Stadium]"): fica só a data
    # o intervalo fica inteiro ("[Nov 18,19]", "[Sep 30, Oct 1]"; antes virava "[Nov 18]", com o 1º dia: revisão de
    # 26/12/2026, RC5-210), para o leitor comum deixar o jogo sem data, com a nota (D-228)
    _m = "(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
    ls = [re.sub(r"\[(" + _m + r" \d{1,2}(?:\s*[,/&-]\s*(?:" + _m + r" )?\d{1,2}\b)*\??)(?:,[^\]]*)?\]", r"[\1]", l) for l in ls]
    # "A bt B" / "A lt B" / "A drw B": como na tuv-1 (o leitor comum não lê)
    ls = [re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}  [{m[2]}]", l)
          for l in ls]
    ls = [re.sub(r"^(\S.*?)\s+drw\s+(\S.*?)\s*$", r"\1  0-0  \2  [drw]", l) for l in ls]
    # nota que continua na linha de baixo, à direita da data ("[Mar 31]          to waterlogged pitch]"): o pedaço volta
    # para a linha de cima, e a data fica sozinha
    for k in range(1, len(ls)):
        m = re.match(r"^((?:Round \d+\s*)?\[[A-Z][a-z]{2} \d{1,2}\]|Round \d+)\s{5,}(\S.*\])\s*$", ls[k])
        if m and "[" in ls[k - 1] and not ls[k - 1].rstrip().endswith("]"):
            ls[k - 1] = ls[k - 1].rstrip() + " " + m.group(2)
            ls[k] = m.group(1)
    # nota que continua na linha de baixo ("[awarded 0-3; originally 2-0," + "   Mauwia fielded ...]"): numa linha só. A
    # linha de baixo sem jogo fica vazia; se for outro jogo, só o pedaço da direita ("Erakor Golden Star  1-1 Shepherds
    # United       fielded ineligible players]") volta para cima e o jogo fica
    for k, l in enumerate(ls):
        if rsssf_oce._jogo(l) and "[" in l and "]" not in l.split("[", 1)[1]:
            n = k + 1
            while n < len(ls) and n <= k + 3 and ls[n].strip():
                if rsssf_oce._jogo(ls[n]):
                    mt = re.match(r"^(\S.*\S)\s{3,}([^\[\]\s][^\[\]]*?\]?)\s*$", ls[n])
                    if not (mt and rsssf_oce._jogo(mt.group(1)) and re.search(r"\b[a-z]{3,}\b", mt.group(2))
                            and not re.match(r"^\d", mt.group(2))):
                        break
                    pedaco, ls[n] = mt.group(2), mt.group(1)
                else:
                    pedaco, ls[n] = ls[n].strip(), ""
                ls[k] = ls[k].rstrip() + " " + pedaco
                n += 1
                if "]" in pedaco:
                    break
    # autores que continuam na linha de baixo: numa linha só
    for k, l in enumerate(ls):
        s = l.strip()
        if s.startswith("[") and "]" not in s and re.search(r"\d'?\s*(,|-)?\s*$|\s-\s*$|,\s*$|[A-Za-z]\s*$", s):
            n = k + 1
            while n < len(ls) and n <= k + 4 and ls[n].strip() and not rsssf_oce._jogo(ls[n]):
                ls[k] = ls[k].rstrip() + " " + ls[n].strip()
                fecha = "]" in ls[n]
                ls[n] = ""
                n += 1
                if fecha:
                    break
    return tuple(ls)


OGOL = {"2011/12": "2011-12.json"}   # temporada -> arquivo de data/coleta/van-2/ogol/ (baixar_ogol.py)
_TAB_PARCIAL = re.compile(r"halfway|top of table|half-way|after round|\(\w{3} \d", re.I)


def _ano(e: Edicao, pg: str, linha: int, data: str) -> str:
    """Data AAAA-MM-DD com o ano da temporada."""
    mes = int(data[5:7])
    corte = LINHA_ANO_FIM.get(e.temporada)
    if corte and (pg, linha) >= corte:
        ano = e.ano_fim
    elif e.ano_fim > e.ano_inicio:
        ano = e.ano_inicio if mes >= 7 else e.ano_fim
    else:
        ano = e.ano_inicio
    return f"{ano}{data[4:]}"


def ler(e: Edicao) -> tuple[list[J], list[T]]:
    from explicacoes import CORRIGE
    jogos: list[J] = []
    tabelas: list[T] = []
    for pg, ini, fim, fase, grupo in e.trechos:
        trecho = list(linhas(pg)[ini:fim])
        lidos, tabs = rsssf_oce.ler(trecho, e.ano_inicio, e.ano_fim)
        vistos = set()
        for tb in tabs:
            chave_tb = tuple((r["nome"], r["j"], r["gp"], r["gc"]) for r in tb.linhas)
            if chave_tb in vistos or _TAB_PARCIAL.search(tb.secao or "") or len(tb.linhas) < 3:
                continue
            vistos.add(chave_tb)
            tabelas.append(T(pg, ini + tb.linha, fase, grupo or tb.grupo, tb.linhas, tb.secao))
        for j in lidos:
            chave = (pg, ini + j.linha)
            sem = ""
            if m := re.search(r"\[(bt|lt|drw)\]", j.texto):
                sem = m.group(1)
                j.nota = re.sub(r"\s*\b(bt|lt|drw)\b\s*", " ", j.nota).strip(" ;")
                if sem == "drw":
                    j.gm = j.gv = None
            mo = re.search(r"originally (\d{1,2})-(\d{1,2})", j.nota)
            if j.gm is None and mo and j.gm_of is not None:   # "awarded 0-3; originally 2-1": o placar de campo vem da nota
                j.gm, j.gv = int(mo.group(1)), int(mo.group(2))
            if j.gm is None and j.especial not in (*rsssf_oce.COM_VENCEDOR, "awd", "abd", "anulado") and not sem and chave not in CORRIGE:
                continue   # sem placar ("-", "n/p"), salvo os de explicacoes.CORRIGE
            gt, nota = j.gols_texto, j.nota
            if re.fullmatch(r"\s*\[?\s*(date|[A-Z][a-z]{2} \d{1,2})\?\s*\]?\s*|\s*\[?penalties:?\s*|\s*\[?tba\]?\s*", gt or ""):
                gt = ""
            etapa = ""
            if fase == TOP4 and not j.rodada:
                tit = re.sub(r"\s*\[.*$", "", j.secao or "").strip().lower()
                etapa = ETAPAS.get(tit, "")
                assert etapa, (e.temporada, j.secao)
            jogos.append(J(pg, ini + j.linha, fase, grupo or j.grupo, j.mandante, j.visitante, j.gm, j.gv, j.rodada if fase == UNICA or fase == TOP4 else None,
                           j.data, j.especial, nota, gt, j.pen_m, j.pen_v, j.prorrogacao, j.gm_of, j.gv_of, etapa=etapa, sem_placar=sem))
    if e.temporada in OGOL:   # a RSSSF só tem a tabela final: os jogos vêm do ogol (revisão de 23/12/2026, VAN2-002)
        import json
        for x in json.loads((Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "van-2" / "ogol" / OGOL[e.temporada]).read_text(encoding="utf-8")):
            if x["gols_mandante"] is not None:
                jogos.append(J("ogol", int(x["id"]), UNICA, "", x["mandante"], x["visitante"], x["gols_mandante"],
                               x["gols_visitante"], x["rodada"], x["data"]))
    saida = []
    for j in jogos:
        c = CORRIGE.get((j.pagina, j.linha), ...)
        if c is None:
            continue
        if c is not ...:
            for campo, valor in c[0].items():
                setattr(j, campo, valor)
            j.correcao = c[1]
        if j.data and not (c is not ... and "data" in c[0]):
            j.data = _ano(e, j.pagina, j.linha, j.data)
        if j.rodada == 99:   # "Round 99": rodada desconhecida (troca de explicacoes.CONSERTA_TEXTO)
            j.rodada = None
        saida.append(j)
    return saida, tabelas


# conferência --------------------------------------------------------------------------------------------------------------
CONTA = ("j", "v", "e", "d", "gp", "gc")


def soma(jogos: list[J]) -> dict[str, dict[str, int]]:
    s: dict[str, dict[str, int]] = defaultdict(lambda: dict.fromkeys(CONTA, 0))
    for j in jogos:
        if j.especial in ("anulado", "abd", "n/p"):
            continue   # anulado (e jogado de novo) ou abandonado: não conta
        if j.especial in rsssf_oce.COM_VENCEDOR:   # vitória sem gols conhecidos ("bt"/"lt"): conta só o resultado
            for c, venceu in ((j.mandante, j.especial[-1] == "m"), (j.visitante, j.especial[-1] == "v")):
                s[c]["j"] += 1
                s[c]["v" if venceu else "d"] += 1
            continue
        if j.sem_placar == "drw":
            for c in (j.mandante, j.visitante):
                s[c]["j"] += 1
                s[c]["e"] += 1
            continue
        gm, gv = (j.gm_of, j.gv_of) if j.gm_of is not None else (j.gm, j.gv)
        if gm is None:
            continue
        for c, a, b in ((j.mandante, gm, gv), (j.visitante, gv, gm)):
            r = s[c]
            r["j"] += 1
            r["v" if a > b else "e" if a == b else "d"] += 1
            r["gp"] += a
            r["gc"] += b
    return s


def conferir(e: Edicao) -> tuple[list[J], list[T], list[T], list[tuple], set[str]]:
    jogos, tabelas = ler(e)
    falta = set()
    for j in jogos:
        j.nome_m, j.nome_v = j.mandante, j.visitante
        for campo in ("mandante", "visitante"):
            n = clube(getattr(j, campo), e.ano_inicio)
            if n is None:
                falta.add(getattr(j, campo))
            else:
                setattr(j, campo, n)
    for t in tabelas:
        for r in t.linhas:
            r["clube"] = clube(r["nome"], e.ano_inicio)
            if r["clube"] is None:
                falta.add(r["nome"])
    usadas, difs = [], []
    for t in tabelas:
        js = [j for j in jogos if j.fase == t.fase]
        nos_jogos = {j.mandante for j in js} | {j.visitante for j in js}
        if not js or e.incompleta or any(r["clube"] not in nos_jogos for r in t.linhas):
            continue
        t.usada = True
        usadas.append(t)
        s = soma(js)
        for r in t.linhas:
            for c in CONTA:
                if r[c] != s[r["clube"]][c]:
                    difs.append((t, r["clube"], c, r[c], s[r["clube"]][c]))
    return jogos, tabelas, usadas, difs, falta


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    verbose = "-v" in sys.argv
    pedidas = {a for a in sys.argv[1:] if a != "-v"}
    for e in EDICOES:
        if pedidas and e.temporada not in pedidas:
            continue
        jogos, tabelas, usadas, difs, falta = conferir(e)
        por_fase: dict[str, int] = defaultdict(int)
        for j in jogos:
            por_fase[j.fase] += 1
        print(f"{e.temporada}: {dict(por_fase)}, tabelas {[(t.fase, len(t.linhas), t.linha) for t in tabelas]}, "
              f"{len(usadas)} conferidas, {len(difs)} divergências" + (f", SEM NOME: {sorted(falta)}" if falta else ""))
        if difs and (verbose or pedidas):
            for t, c, campo, vt, vj in difs:
                print(f"   {t.pagina}:{t.linha} {t.fase} {c}: {campo} tabela {vt} x jogos {vj}")
        if verbose:
            for j in jogos:
                print(f"   {j.linha} r{j.rodada} {j.data} {j.mandante} {j.gm}-{j.gv} {j.visitante} {j.especial} {j.sem_placar} "
                      f"| {j.nota} | {j.etapa} | {j.gols_texto}")


if __name__ == "__main__":
    main()
