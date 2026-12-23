"""Baixa do ogol a liga da Palestina ("liga-da-palestina", id 2999: é a liga da Cisjordânia, a West Bank League; a de
Gaza não está no ogol) para data/coleta/ple-1/ogol/: a página da competição, a do país, o seletor de edições
(temporadas_liga-da-palestina.html, a página da edição 2023/24, id 177586: "<option value="id">2023/24</option>"), o
calendário das edições pedidas (<id>.json) e o índice ogol/edicoes.json ([{id, rotulo, nome, jogos, primeira, ultima}]).

Sem argumentos, baixa as edições de 2005/06 a 2023/24 (PEDIDAS; as de 2005/06 a 2013/14, 2015/16 e 2016/17 vêm sem
jogos; as com jogos estão em fontes.OGOL_ID). Com ids na linha de comando, baixa esses. O endereço do calendário leva o
nome da edição, tirado dos links da página da competição (como no bhu-1); a leitura das linhas é a do comum (coleta/comum-asia/ogol.py), copiada em `_linhas`.
As páginas de calendário ficam em data/cache/ogol-ple-1/calendario_<id>_p<n>.html.

Uso: python coleta/ple-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

BASE = "https://www.ogol.com.br"
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ple-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-ple-1"
SELETOR = PASTA / "temporadas_liga-da-palestina.html"
COMPETICAO = PASTA / "competicao_liga-da-palestina.html"
# as edições do escopo (de 2005/06 a 2023/24); as de 1976/77 a 1999/00 do seletor não têm calendário
PEDIDAS = {83117, 83116, 83115, 83114, 83113, 83112, 83111, 83110, 82949, 97208, 125016, 125239, 129043, 150978,
           154084, 159680, 167902, 177586}


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, rótulo do seletor, nome da edição no endereço)], em ordem de rótulo."""
    pegar(BASE + "/edicao/west-bank-league-23-24/177586", SELETOR, espera=3.0)
    pegar(BASE + "/competicao/liga-da-palestina/2999", COMPETICAO, espera=3.0)
    pegar(BASE + "/pais/palestina", PASTA / "pais_palestina.html", espera=3.0)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    # o rótulo traz o nome da edição ("West Bank League 23/24", "Liga da Palestina 2015/16"): fica só a temporada,
    # com o ano inteiro ("23/24" vira "2023/24")
    rot = {}
    for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*[^<]*?(\d{2,4}/\d{2,4})\s*<', t):
        rot[int(i)] = ("20" + r) if len(r.split("/")[0]) == 2 else r
    nomes = {int(i): n for n, i in re.findall(r'href="/edicao/([^"/]+)/(\d+)"', COMPETICAO.read_text(encoding="utf-8", errors="replace"))}
    for i, n in nomes.items():   # edição que o seletor não lista: rótulo pelo nome
        if i not in rot:
            m = re.search(r"(\d{2,4})-(\d{2,4})$", n)
            rot[i] = f"{m.group(1)}/{m.group(2)}" if m else "?"
    return sorted(((i, r, nomes.get(i, "-")) for i, r in rot.items()), key=lambda x: x[1])


def _texto(v: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", v))).strip()


def _linhas(t: str, vistos: set) -> list[dict]:
    """Os jogos de uma página do calendário (cópia da leitura de coleta/comum-asia/ogol.calendario)."""
    jogos = []
    for linha in re.findall(r"<tr\b.*?</tr>", t, flags=re.S | re.I):
        link = re.search(r'href="(/jogo/(\d{4}-\d{2}-\d{2})-[^"]+/(\d+))"', linha)
        if not link or link.group(3) in vistos:
            continue
        casa = re.search(r'class="text home"[^>]*>(.*?)</td>', linha, flags=re.S)
        fora = re.search(r'class="text away"[^>]*>(.*?)</td>', linha, flags=re.S)
        placar = re.search(r'class="result"[^>]*>(.*?)</td>', linha, flags=re.S)
        fase = re.search(r'class="phase"[^>]*>(.*?)</td>', linha, flags=re.S)
        hora = re.search(r'<td>\s*(\d{1,2}:\d{2})\s*</td>', linha)
        if not (casa and fora):
            continue
        vistos.add(link.group(3))
        res = _texto(placar.group(1)) if placar else ""
        mp = re.search(r"(\d+)\s*-\s*(\d+)", res)
        f = _texto(fase.group(1)) if fase else ""
        id_casa = re.search(r'/equipe/([^/"?]+)(?:/(\d+))?', casa.group(1))
        id_fora = re.search(r'/equipe/([^/"?]+)(?:/(\d+))?', fora.group(1))
        m = re.match(r"^R(\d+)$", f)
        jogos.append({"id": link.group(3), "data": link.group(2), "hora": hora.group(1) if hora else None,
                      "mandante": _texto(casa.group(1)), "visitante": _texto(fora.group(1)),
                      "mandante_id": (id_casa.group(2) or id_casa.group(1)) if id_casa else None,
                      "visitante_id": (id_fora.group(2) or id_fora.group(1)) if id_fora else None,
                      "gols_mandante": int(mp.group(1)) if mp else None, "gols_visitante": int(mp.group(2)) if mp else None,
                      "resultado": res, "fase": f, "rodada": int(m.group(1)) if m else None,
                      "url": BASE + link.group(1)})
    return jogos


def calendario(ed: int, nome: str) -> tuple[list[dict], bool]:
    """Os jogos da edição e se o calendário veio inteiro."""
    jogos, vistos, inteiro = [], set(), True
    for pagina in range(1, 30):
        arq = CACHE / f"calendario_{ed}_p{pagina}.html"
        url = f"{BASE}/edicao/{nome}/{ed}/calendario" + (f"?fase_in=0&equipa=0&estado=&filtro=&op=calendario&page={pagina}"
                                                         if pagina > 1 else "")
        t = None
        for tentativa in range(4):
            t = pegar(url, arq, espera=3.0)
            if t and b"<title>Calend" in t and re.search(rb'href="/edicao/[^"/]*/' + str(ed).encode() + rb'/calendario', t):
                break
            arq.unlink(missing_ok=True)   # limite de ritmo ou outra página: espera e tenta de novo
            t = None
            time.sleep(20 * (tentativa + 1))
        if t is None:
            print(f"AVISO: ogol não devolveu o calendário da edição {ed}, página {pagina}; edição incompleta", flush=True)
            inteiro = False
            break
        novos = _linhas(t.decode("utf-8", "ignore"), vistos)
        if not novos:
            break
        jogos += novos
        if b"page=" + str(pagina + 1).encode() not in t:   # sem link para a próxima página
            break
    return jogos, inteiro


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    pedidos = {int(a) for a in sys.argv[1:]} or PEDIDAS
    indice = []
    antigo = {e["id"]: e for e in json.loads((PASTA / "edicoes.json").read_text(encoding="utf-8"))} \
        if (PASTA / "edicoes.json").exists() else {}
    for ed, rot, nome in edicoes():
        arq = PASTA / f"{ed}.json"
        inteiro = antigo.get(ed, {}).get("inteiro", True)
        if ed in pedidos and (not arq.exists() or not inteiro):
            jogos, inteiro = calendario(ed, nome)
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if not arq.exists():
            indice.append({"id": ed, "rotulo": rot, "nome": nome, "jogos": None, "primeira": None, "ultima": None})
            print(ed, rot, nome, "(sem calendário baixado)", flush=True)
            continue
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "nome": nome, "jogos": len(jogos), "inteiro": inteiro,
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, rot, nome, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"],
              "" if inteiro else "(incompleta)", flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
