"""Baixa o calendário das edições do campeonato da República Centro-Africana no ogol ("Campeonato da Rep. Centro
Africana") que têm jogos da liga para data/coleta/cta-1/ogol/<id>.json.

As edições vêm do menu da página da competição (ogol.com.br/competicao/campeonato-da-rep-centro-africana; a página do
país não lista a competição), guardada em data/coleta/cta-1/ogol/competicao.html. O menu tem 46 edições, de "1967/68" a
"2022", com os rótulos deslocados (o "1967/68" é o 1968 da RSSSF, o "2014/15" a 2015/16, o "2015/16" a 2016). Só a
edição "2004" (id 91777; o endereço diz "2003-04") tem jogos da liga: os 3 da fase final de 2003. As edições "2021" e
"2022" são o Championnat National (fora da cta-1) e as outras não têm jogos (visto em 24/12/2026).

O ogol devolve com frequência a página de outra competição (Myanmar, Gaúcho 2ª divisão, Conference League) e o formato
/edicao/-/<id>/calendario não funciona: o calendário é pedido pela URL com o slug, conferindo o canonical (o id da
edição), com pausa e nova tentativa. As páginas ficam em data/cache/ogol-cta-1/calendario_<rótulo>_<id>_p<n>.html (o
agente 1 tira os caches do git).

Uso: python coleta/cta-1/baixar_ogol.py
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
PASTA = RAIZ / "data" / "coleta" / "cta-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-cta-1"
MENU = "https://www.ogol.com.br/competicao/campeonato-da-rep-centro-africana"
# as edições do ogol com jogos da liga e o slug do endereço de cada uma (o slug não segue o rótulo do menu)
COM_JOGOS = {"2004": "campeonato-da-rep-centro-africana-2003-04"}


def _certa(t: bytes | None, alvo: bytes) -> bool:
    """A página é a pedida (o canonical tem o id da edição, ou o slug da competição)?"""
    if not t:
        return False
    c = re.search(rb'<link rel="canonical" href="([^"]+)"', t)
    return bool(c and re.search(rb"/" + re.escape(alvo) + rb"(?:/|$|\?)", c.group(1)))


def pegar_certa(url: str, arq: Path, alvo: str, tentativas: int = 6) -> bytes | None:
    for k in range(tentativas):
        t = pegar(url, arq, espera=3.0)
        if _certa(t, alvo.encode()):
            return t
        arq.unlink(missing_ok=True)   # outra competição: apaga, espera e tenta de novo
        time.sleep(10 * (k + 1))
    print(f"AVISO: o ogol não devolveu a página certa ({alvo}): {url}", flush=True)
    return None


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do ogol)] do menu (todas as edições)."""
    arq = PASTA / "competicao.html"
    t = pegar_certa(MENU, arq, "campeonato-da-rep-centro-africana") if not arq.exists() else arq.read_bytes()
    sel = re.findall(r"<select\b.*?</select>", (t or b"").decode("utf-8", "ignore"), flags=re.S)[0]
    return [(int(i), nome) for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)]


def calendario(ed: int, rotulo: str) -> list[dict]:
    """Jogos da edição (o mesmo formato do coleta/comum-africa/ogol.calendario)."""
    lb = rotulo.replace("/", "-")
    jogos, vistos = [], set()
    for pagina in range(1, 60):
        arq = CACHE / f"calendario_{lb}_{ed}_p{pagina}.html"
        t = pegar_certa(f"{BASE}/edicao/{COM_JOGOS[rotulo]}/{ed}/calendario?page={pagina}", arq, str(ed))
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
    print(len(lista), "edições no menu", flush=True)
    for i, nome in lista:
        if nome not in COM_JOGOS or (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, nome)
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
