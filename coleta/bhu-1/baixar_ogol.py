"""Baixa do ogol a liga do Butão ("liga-butanesa", id 2084) para data/coleta/bhu-1/ogol/: a página da competição, o
seletor de edições (temporadas_liga-butanesa.html, a página da edição 2026, id 218527: "<option value="id">2026</option>"),
o calendário de cada edição (<id>.json) e o índice ogol/edicoes.json ([{id, rotulo, nome, jogos, primeira, ultima}]).

Cuidados do ogol no Butão:
- os rótulos do seletor estão deslocados: 51571 ("2013") é a A-Division 2012 e 62524 ("2014") é a National League de
  2013; a temporada de cada edição sai da data dos jogos (fontes.OGOL_TEMPORADA);
- o endereço sem o nome ("/edicao/-/<id>/calendario") devolve às vezes o calendário de outra competição: aqui o
  endereço leva o nome da edição ("/edicao/bhutan-premier-league-2019/140550/calendario"), tirado dos links da página
  da competição; a leitura das linhas é a do comum (coleta/comum-asia/ogol.py), copiada em `_linhas`;
- as edições de 1985 a 2009 não têm jogos (não são baixadas).
As páginas de calendário ficam em data/cache/ogol-bhu-1/calendario_<id>_p<n>.html.

Uso: python coleta/bhu-1/baixar_ogol.py [id ...]   (sem ids: todas as edições de 2010 em diante)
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
PASTA = RAIZ / "data" / "coleta" / "bhu-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-bhu-1"
SELETOR = PASTA / "temporadas_liga-butanesa.html"
COMPETICAO = PASTA / "competicao_liga-butanesa.html"


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, rótulo do seletor, nome da edição no endereço)], em ordem de rótulo."""
    pegar("https://www.ogol.com.br/edicao/bank-of-bhutan-premier-league-2026/218527", SELETOR)
    pegar("https://www.ogol.com.br/competicao/liga-butanesa/2084", COMPETICAO)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)\s*<', t)}
    nomes = {int(i): n for n, i in re.findall(r'href="/edicao/([^"/]+)/(\d+)"', COMPETICAO.read_text(encoding="utf-8", errors="replace"))}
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
    pedidos = {int(a) for a in sys.argv[1:]}
    indice = []
    antigo = {e["id"]: e for e in json.loads((PASTA / "edicoes.json").read_text(encoding="utf-8"))} \
        if (PASTA / "edicoes.json").exists() else {}
    for ed, rot, nome in edicoes():
        arq = PASTA / f"{ed}.json"
        quer = (ed in pedidos) if pedidos else rot >= "2010"
        inteiro = antigo.get(ed, {}).get("inteiro", True)
        if quer and (not arq.exists() or not inteiro):
            jogos, inteiro = calendario(ed, nome)
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if not arq.exists():
            indice.append({"id": ed, "rotulo": rot, "nome": nome, "jogos": None, "primeira": None, "ultima": None})
            print(ed, rot, nome, "(sem calendário)", flush=True)
            continue
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "nome": nome, "jogos": len(jogos), "inteiro": inteiro,
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, rot, nome, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"],
              "" if inteiro else "(incompleta)", flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
