"""Baixa o calendário de cada edição do campeonato do Lesoto no ogol ("Campeonato do Lesoto", competição 3292) para
data/coleta/les-1/ogol/<id>.json.

As edições vêm do menu da página de vencedores da edição 2026/27
(ogol.com.br/edicao/lesotho-premier-league-2026-27/221068/vencedores), guardada em
data/coleta/les-1/ogol/vencedores.html. O menu vai de "1968/69" a "2026/27", sem "2021/22": o ogol rotula os anos civis
como "ano-1/ano" (o "1969/70" é o 1970 da RSSSF, o "1999/00" é o 2000) e a temporada de dez/2020 a mai/2022 como
"2020/21". Só há jogos de 2017/18 em diante (e um jogo solto em "1999/00"; visto em 23/12/2026).

O ogol devolve com frequência a página de outra competição (Coppa Italia Serie D, AF Lisboa, Holland Supercup) e o
formato /edicao/-/<id>/calendario do leitor comum (coleta/comum-africa/ogol.py) veio truncado: aqui o calendário é
pedido pela URL com o slug (/edicao/lesotho-premier-league-<temporada>/<id>/calendario?page=N), conferindo o canonical
(o id da edição), com pausa e nova tentativa. As páginas ficam em data/cache/ogol-les-1/calendario_<rótulo>_<id>_p<n>.html
(o agente 1 tira os caches do git).

Uso: python coleta/les-1/baixar_ogol.py [rótulo do ogol ...]   (ex.: 2017/18)
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import BASE, _texto  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "les-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-les-1"
MENU = "https://www.ogol.com.br/edicao/lesotho-premier-league-2026-27/221068/vencedores"
# as edições do ogol com jogos (as outras só têm o vencedor); a 2026/27 está em andamento e fica de fora
COM_JOGOS = {"1999/00", "2017/18", "2018/19", "2019/20", "2020/21", "2022/23", "2023/24", "2024/25", "2025/26"}


def _certa(t: bytes | None, ed: int) -> bool:
    """A página é da edição pedida (o canonical tem o id dela)?"""
    if not t:
        return False
    c = re.search(rb'<link rel="canonical" href="([^"]+)"', t)
    return bool(c and re.search(rb"/" + str(ed).encode() + rb"(?:/|$)", c.group(1)))


def pegar_certa(url: str, arq: Path, ed: int, tentativas: int = 6) -> bytes | None:
    for k in range(tentativas):
        t = pegar(url, arq, espera=3.0)
        if _certa(t, ed):
            return t
        arq.unlink(missing_ok=True)   # outra competição: apaga, espera e tenta de novo
        time.sleep(10 * (k + 1))
    print(f"AVISO: o ogol não devolveu a página certa da edição {ed}: {url}", flush=True)
    return None


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do ogol)] do menu (todas as edições)."""
    arq = PASTA / "vencedores.html"
    t = pegar_certa(MENU, arq, 221068) if not arq.exists() else arq.read_bytes()
    sel = re.findall(r"<select\b.*?</select>", (t or b"").decode("utf-8", "ignore"), flags=re.S)[0]
    return [(int(i), nome) for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)]


def calendario(ed: int, rotulo: str) -> list[dict]:
    """Jogos da edição (o mesmo formato do coleta/comum-africa/ogol.calendario)."""
    lb = rotulo.replace("/", "-")
    jogos, vistos = [], set()
    for pagina in range(1, 60):
        arq = CACHE / f"calendario_{lb}_{ed}_p{pagina}.html"
        t = pegar_certa(f"{BASE}/edicao/lesotho-premier-league-{lb}/{ed}/calendario?page={pagina}", arq, ed)
        if t is None:
            print(f"AVISO: edição {ed} ({rotulo}) incompleta: parou na página {pagina}", flush=True)
            break
        t = t.decode("utf-8", "ignore")
        antes = len(vistos)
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
            jogos.append({"id": link.group(3), "data": link.group(2), "hora": hora.group(1) if hora else None,
                          "mandante": _texto(casa.group(1)), "visitante": _texto(fora.group(1)),
                          "mandante_id": (id_casa.group(2) or id_casa.group(1)) if id_casa else None,
                          "visitante_id": (id_fora.group(2) or id_fora.group(1)) if id_fora else None,
                          "gols_mandante": int(mp.group(1)) if mp else None, "gols_visitante": int(mp.group(2)) if mp else None,
                          "resultado": res, "fase": f, "rodada": int(m.group(1)) if (m := re.match(r"^R(\d+)$", f)) else None,
                          "url": BASE + link.group(1)})
        if len(vistos) == antes:
            arq.unlink(missing_ok=True)   # página vazia (depois da última): não fica no cache
            break
    return jogos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n} for i, n in lista], ensure_ascii=False,
                                                   indent=0), encoding="utf-8")
    pedidos = set(sys.argv[1:])
    for i, nome in lista:
        if nome not in COM_JOGOS or (pedidos and nome not in pedidos):
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, nome)
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
