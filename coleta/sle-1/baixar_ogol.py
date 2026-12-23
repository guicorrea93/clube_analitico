"""Baixa o calendário de cada edição do campeonato de Serra Leoa no ogol ("Liga da Serra Leoa") para
data/coleta/sle-1/ogol/<id>.json.

As edições vêm da página da competição (ogol.com.br/competicao/liga-da-serra-leoa/4267, canonical conferido), guardada
em data/coleta/sle-1/ogol/competicao_lsl.html: os links "/edicao/liga-da-serra-leoa-1980/112707" ... e, de 2019 em
diante, "/edicao/premier-league-2019/154180", "/edicao/premier-league-2021-22/166147" ... O ogol só tem os jogos de 2019
e de 2021/22 em diante (de 1981 a 2013 nenhum jogo; 1980 só a final, sem placar; visto em 23/12/2026); a 2026/27 (em
andamento) fica de fora. O endereço curto do calendário ("/edicao/-/<id>/calendario") devolve uma página cortada: as
páginas são pedidas pelo endereço com o nome da edição (pre_cache) e o calendario() do comum lê o cache (ele confere o id
da edição no link e tenta de novo, com pausa, quando o ogol devolve outra competição). As páginas ficam em
data/cache/ogol-sle-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/sle-1/baixar_ogol.py [rótulo ...]   (ex.: 2019 2021/22)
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
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sle-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-sle-1"
COMPETICAO = "https://www.ogol.com.br/competicao/liga-da-serra-leoa/4267"
PRIMEIRO = 2019   # a primeira com os jogos
ULTIMO = "2025/26"   # a última temporada terminada


def edicoes() -> list[tuple[int, str, int, str]]:
    """[(id, rótulo, ano de início, nome da edição no endereço)] de 2019 a ULTIMO, da página da competição."""
    arq = PASTA / "competicao_lsl.html"
    if not arq.exists():
        pegar(COMPETICAO, arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    assert 'href="https://www.ogol.com.br/competicao/liga-da-serra-leoa/4267"' in t, "o ogol devolveu outra página"
    saida = {}
    for nome, i in re.findall(r'href="/edicao/([a-z0-9-]+)/(\d+)"', t):
        # (só as "premier-league-...": as "liga-da-serra-leoa-2020" e "-2021" são as "Não Disputada" do ogol, sem jogos;
        # a 2019/20 da RSSSF não está no ogol)
        m = re.search(r"^premier-league-(\d{4})(?:-(\d{2}))?$", nome)
        if not m or int(m.group(1)) < PRIMEIRO:
            continue
        rot = f"{m.group(1)}/{m.group(2)}" if m.group(2) else m.group(1)
        if rot > ULTIMO:
            continue
        saida[int(i)] = (int(i), rot, int(m.group(1)), nome)
    return sorted(saida.values(), key=lambda x: x[1])


def pre_cache(ed: int, nome: str, prefixo: str) -> None:
    """Baixa as páginas do calendário pelo endereço com o nome da edição ("/edicao/premier-league-2022-23/184231/
    calendario?page=3") para o cache que o calendario() do comum lê. Página que não vem certa (outra competição, a página
    "Competições") é apagada e pedida de novo, com pausa; sem ela, para (o calendario() tenta pelo endereço curto)."""
    for pagina in range(1, 60):
        arq = CACHE / f"{prefixo}_{ed}_p{pagina}.html"
        if not arq.exists():
            for tentativa in range(5):
                t = pegar(f"https://www.ogol.com.br/edicao/{nome}/{ed}/calendario?page={pagina}", arq, espera=3)
                if t and b"<title>Calend" in t and re.search(rb'href="/edicao/[^"/]*/' + str(ed).encode() + rb'/calendario', t):
                    break
                arq.unlink(missing_ok=True)
                time.sleep(20 * (tentativa + 1))
            else:
                print(f"AVISO: ogol não devolveu a página {pagina} da edição {ed}", flush=True)
                return
        if b"/jogo/" not in arq.read_bytes():
            return


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": r, "ano_inicio": a} for i, r, a, _ in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, rot, ano, nome in lista:
        if alvo and rot not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        prefixo = f"calendario_{rot.replace('/', '-')}"
        pre_cache(i, nome, prefixo)
        js = calendario(i, CACHE, prefixo)
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{rot} ({i}): {len(js)} jogos", flush=True)
