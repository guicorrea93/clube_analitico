"""Baixa o calendário de cada edição do campeonato nacional de Comores no ogol ("Campeonato das Ilhas Comores") para
data/coleta/com-1/ogol/<id>.json.

As edições vêm do seletor da página da edição 2023 (ogol.com.br/edicao/-/184181; a página da competição,
/competicao/campeonato-das-ilhas-comores/3262, não tem o seletor), guardada em data/coleta/com-1/ogol/edicao_184181.html.
O seletor vai de 1979/80 a 2023 (32 edições; visto em 23/12/2026), com os rótulos da RSSSF até 2019 e o ano do fim de
2020 em diante ("2020" é a 2019/20, ... "2023" é a 2022/23); não tem 2024, 2025 nem 2026. Há duas entradas "2020": a
154181 é a liga da Somália (na galeria de vencedores, o Mogadishu City) e fica de fora; a de Comores é a 154082. O ogol
só tem jogos de 2016 em diante (de 1979/80 a 2015 as edições existem, sem nenhum jogo; visto em 23/12/2026). As páginas
de calendário ficam em data/cache/ogol-com-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git); o
comum (ogol.calendario) confere que a página devolvida é o calendário da edição pedida (o ogol às vezes devolve outra
competição: Hong Kong, Venezuela, AF Braga...) e tenta de novo com pausa.

Uso: python coleta/com-1/baixar_ogol.py [rótulo ...]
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
PASTA = RAIZ / "data" / "coleta" / "com-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-com-1"
PRIMEIRO = 2016   # o primeiro ano (do fim) com jogos no ogol
FORA = {154181}   # a "2020" que é a liga da Somália


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, rótulo no menu, ano do fim)] das edições de Comores com jogos."""
    arq = PASTA / "edicao_184181.html"
    for tentativa in range(5):
        t = (pegar("https://www.ogol.com.br/edicao/-/184181", arq, espera=2.5) or b"").decode("utf-8", "ignore")
        # (o ogol às vezes responde com a página "Competições" (limite de ritmo) ou com outra competição: apaga, espera e
        # tenta de novo)
        if "Championnat des Comores 2023" in t and re.search(r'<option value="184181"', t):
            break
        arq.unlink(missing_ok=True)
        time.sleep(20 * (tentativa + 1))
    else:
        raise SystemExit("o ogol não devolveu a página da edição 184181 (Championnat des Comores 2023)")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome[:2] + nome[-2:]) if "/" in nome else int(nome)
        if ano >= PRIMEIRO and int(i) not in FORA:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    pedidos = set(sys.argv[1:])
    for i, nome, ano in lista:
        if pedidos and nome not in pedidos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
