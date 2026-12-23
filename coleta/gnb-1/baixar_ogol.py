"""Baixa o calendário de cada edição do campeonato da Guiné-Bissau no ogol ("Liga Guiné-Bissau") para
data/coleta/gnb-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2025/26 (ogol.com.br/edicao/liga-guine-bissau-2025-26/207880), guardada em
data/coleta/gnb-1/ogol/competicao_lgb.html (a competição é ogol.com.br/competicao/liga-guine-bissau/2733; a página do
país não lista a liga). O menu vai de 1974/75 a 2025/26, tudo em duas metades (o "2014/15" do ogol é a "2015" da RSSSF);
o ogol só tem os jogos de 2014/15 em diante, menos a 2019/20 (visto em 23/12/2026). O ogol às vezes devolve a página de
outra competição: o calendario() do comum confere o id da edição no link e tenta de novo, com pausa. As páginas de
calendário ficam em data/cache/ogol-gnb-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/gnb-1/baixar_ogol.py [rótulo ...]   (ex.: 2014/15 2025/26)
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
PASTA = RAIZ / "data" / "coleta" / "gnb-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-gnb-1"
PRIMEIRO = "2014/15"   # a primeira com os jogos
ULTIMO = "2025/26"     # a última temporada terminada
FORA = {"2015/16", "2019/20"}   # sem a 2015/16 no menu; 2019/20 sem jogos no ogol


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano de início)] de PRIMEIRO a ULTIMO."""
    arq = PASTA / "competicao_lgb.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/liga-guine-bissau-2025-26/207880", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "2025/26" in s)
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if PRIMEIRO <= nome <= ULTIMO and nome not in FORA:
            saida.append((int(i), nome, int(nome[:4])))
    return saida


def pre_cache(ed: int, nome: str, prefixo: str) -> None:
    """Baixa as páginas do calendário pelo endereço com o nome da edição ("/edicao/liga-guine-bissau-2022-23/184213/
    calendario?page=3") para o cache que o calendario() do comum lê: pelo endereço curto ("/edicao/-/184213/...") o ogol
    devolveu várias vezes a página "Competições" (visto em 23/12/2026, na 2022/23 página 3). Página que não vem certa
    fica de fora (o calendario() tenta de novo pelo endereço curto)."""
    import time
    for pagina in range(1, 60):
        arq = CACHE / f"{prefixo}_{ed}_p{pagina}.html"
        if not arq.exists():
            for tentativa in range(4):
                t = pegar(f"https://www.ogol.com.br/edicao/liga-guine-bissau-{nome.replace('/', '-')}/{ed}/calendario"
                          f"?page={pagina}", arq, espera=2.5)
                if t and b"<title>Calend" in t and re.search(rb'href="/edicao/[^"/]*/' + str(ed).encode() + rb'/calendario', t):
                    break
                arq.unlink(missing_ok=True)
                time.sleep(15 * (tentativa + 1))
            else:
                return
        if b"/jogo/" not in arq.read_bytes():
            return


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, ano in lista:
        if alvo and nome not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        pre_cache(i, nome, f"calendario_{nome.replace('/', '-')}")
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
