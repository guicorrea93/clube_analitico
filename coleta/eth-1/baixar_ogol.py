"""Baixa o calendário de cada edição do campeonato da Etiópia no ogol ("Campeonato da Etiópia", id 3445) para
data/coleta/eth-1/ogol/<id>.json.

As edições vêm do seletor da página da competição (ogol.com.br/competicao/campeonato-da-etiopia), guardada em
data/coleta/eth-1/ogol/competicao.html. O seletor vai de "1943/44" a "2026/27", sempre com rótulos de duas metades: até
"1996/97" o ano do fim é o ano civil da RSSSF ("1943/44" é a 1944, "1952/53" a 1953, "1996/97" a 1997, o playoff); de
"1997/98" em diante os rótulos são os da RSSSF. Faltam o "1977/78" (o 1978 da RSSSF) e o "2019/20". O ogol só tem jogos
de 2015/16 a 2018/19 e de 2020/21 a 2025/26, mais 1 jogo em 1952/53 (a final de 1953) e 1 em 1996/97 (a final de 1997)
(visto em 23/12/2026); as outras edições existem, sem jogo nenhum. A 2026/27 (em andamento) fica de fora. As páginas de
calendário ficam em data/cache/ogol-eth-1/calendario_<temporada>_<id>_p<n>.html (o agente 1 tira os caches do git). O
ogol às vezes devolve a página de outra competição: o comum (ogol.calendario) confere o link da edição e tenta de novo
com pausa.

Uso: python coleta/eth-1/baixar_ogol.py [temporada ...]   (ex.: 2015/16 1953)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eth-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-eth-1"
ULTIMO = 2026   # a última temporada terminada (2025/26)
URL = "https://www.ogol.com.br/competicao/campeonato-da-etiopia"


def temporada(nome: str) -> str | None:
    """Rótulo do seletor -> temporada do pacote ("1943/44" -> "1944", "1996/97" -> "1997", "1997/98" -> "1997/98");
    fora do escopo (1945 a 1947 não houve; a 2026/27 em andamento): None."""
    m = re.search(r"(\d{4})/(\d{2})$", nome)
    if not m:
        return None
    a0 = int(m.group(1))
    a1 = a0 + 1
    if a1 > ULTIMO or 1945 <= a1 <= 1947:
        return None
    return str(a1) if a1 <= 1997 else f"{a0}/{a1 % 100:02d}"


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome no seletor, temporada)] até a última temporada terminada."""
    arq = PASTA / "competicao.html"
    t = (pegar(URL, arq) or b"").decode("utf-8", "ignore")
    if f'rel="canonical" href="{URL}"' not in t:
        arq.unlink(missing_ok=True)
        raise SystemExit("o ogol não devolveu a página do Campeonato da Etiópia: rode de novo daqui a pouco")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if (tp := temporada(nome)):
            saida.append((int(i), nome, tp))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": tp, "ano_inicio": int(tp[:4])}
                                                    for i, n, tp in lista], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    pedidas = set(sys.argv[1:])
    for i, nome, tp in lista:
        if pedidas and tp not in pedidas:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{tp.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{tp} {nome} ({i}): {len(js)} jogos", flush=True)
