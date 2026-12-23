"""Baixa os calendários do ogol de todas as temporadas de uma liga (revisão de 03/12/2026, item 9 de "Antes da próxima
coleta"; CL4-035): os escudos dos clubes saem deles (o agente 1 roda baixar_escudos.py --ogol).

- Tudo fica em data/cache/ogol-<slug>/: o menu de temporadas (edicoes.json, da página de uma edição da liga,
  EDICAO_ATUAL abaixo), as páginas de calendário calendario_<ano_inicio>_<id>_p<n>.html (o formato que o
  baixar_escudos.py procura) e o calendário lido de cada temporada (<id>.json). Não vai para data/coleta/<slug>/ogol/:
  lá o outras_fontes.py da liga usaria o ogol como 2ª fonte dos jogos, o que muda o pacote (aqui é só para os escudos).
- Temporada em andamento (2026/27) fica de fora. Rodar de novo não baixa o que já tem.

Uso (da raiz do clube_analitico): python coleta/comum-concacaf/baixar_ogol.py <slug> [<slug> ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from ogol import BASE, calendario  # noqa: E402

RAIZ = AQUI.parent.parent

# página de uma edição de cada liga no ogol (achada pela página do país, /pais/<país>, em 09/12/2026)
EDICAO_ATUAL = {
    "jam-1": "/edicao/jamaica-premier-league-2026-27/224527",
    "hai-1": "/edicao/ligue-haitienne-2026-27/228114",
    "pan-1": "/edicao/liga-panama-apertura-2026-27/220930",
    "sur-1": "/edicao/suriname-major-league-2026-27/226175",
    "tri-1": "/edicao/liga-trinidad-e-tobago-2026-27/229494",
    "cuw-1": "/edicao/liga-curacau-2026-2027/227512",
    "can-1": "/edicao/canadian-premier-league-2026/213365",
    "crc-1": "/edicao/liga-costa-rica-apertura-2026/219606",   # CRC1-015 (10/12/2026)
    "gua-1": "/edicao/liga-guatemala-apertura-2026-27/224526",   # GUA1-010 (10/12/2026)
    "slv-1": "/edicao/liga-el-salvador-apertura-2026/221184",   # SLV1-011 (10/12/2026)
    "hon-1": "/edicao/liga-honduras-apertura-2026-27/220960",   # HON1-007 (10/12/2026)
    "mex-1": "/edicao/liga-mexicana-apertura-2026-27/219765",   # MEX1-009 (10/12/2026)
    "nca-1": "/edicao/liga-primera-nicaragua-apertura-2026/220690",   # 15/12/2026
    "dom-1": "/edicao/liga-da-republica-dominicana-2026-27/222068",   # 16/12/2026
    "guy-1": "/edicao/elite-league-2026/223288",   # 16/12/2026
    "pur-1": "/edicao/liga-porto-rico-apertura-2026-27/224534",   # 16/12/2026
    "cub-1": "/edicao/liga-cuba-2025/195861",   # 16/12/2026
    "lca-1": "/edicao/slfa-first-division-2019/133407",   # 16/12/2026 (achada por busca na web: o ogol não tem a página do país)
    "atg-1": "/edicao/abfa-premier-league-2026-27/226461",   # 16/12/2026 (da página da liga, /competicao/liga-antigua-e-barbuda)
    "vin-1": "/edicao/liga-sao-vicente-e-granadinas-2022-23/183120",   # 16/12/2026 (da página da liga, /competicao/liga-sao-vicente-e-granadinas/2862)
    "grn-1": "/edicao/liga-grenada-2026/227082",   # 16/12/2026 (pela página do FC Camerhogne: o ogol não acha a liga pela busca)
    "ber-1": "/edicao/digicel-premier-division-2026-27/225027",   # 22/12/2026 (da página da liga, /competicao/liga-bermuda)
    "brb-1": "/edicao/liga-barbados-2026/211640",   # 22/12/2026 (da página da liga, /competicao/liga-barbados)
    "blz-1": "/edicao/belize-league-opening-2026-27/222521",   # 22/12/2026 (da página do país, /pais/belize; o Closing é
    # outra competição no ogol, /competicao/belize-league-closing/4940: os escudos saem do Opening)
    # 22/12/2026, achadas pela página do país (/pais/<país>) na etapa 1 do multiagente; a vir-1 e a aia-1 não estão no ogol, e
    # a aru-1 só tem a 2026/27, em andamento (a página dela no ogol traz o menu de temporadas de outra liga, a alemã)
    "dma-1": "/edicao/liga-dominica-2026/212927",
    "cay-1": "/edicao/liga-ilhas-caimao-2026-27/225028",
    "tca-1": "/edicao/liga-ilhas-turcas-e-caicos-2026-27/228475",
    "bah-1": "/edicao/liga-bahamas-2023/179277",
    "vgb-1": "/edicao/bvifa-national-league-2026-27/228095",
    # 23/12/2026, os 6 territórios fora do ranking (etapa 1 do multiagente; o ogol às vezes devolve outra liga no mesmo endereço:
    # conferir o <title> de edicao_atual.html)
    "guf-1": "/edicao/liga-da-guiana-francesa-2026-27/222067",
    "glp-1": "/edicao/division-d-honneur-2026-27/223631",
    "mtq-1": "/edicao/liga-martinica-2025-26/206445",
    "sxm-1": "/edicao/sxmff-league-2020-21/163993",   # a de 2022 (181761) às vezes cai na lista de competições (23/12)
    "smn-1": "/edicao/saint-martin-ligue-2020-21/163996",
    "bon-1": "/edicao/kampionato-2021/165052",
    "usa-1": "/edicao/major-league-soccer-2026/210285",   # USA1-015 (10/12/2026; só a MLS: a NASL e a ASL não estão no ogol)
}
ULTIMO = 2026   # ano em que termina a última temporada terminada (2025/26; a CPL de 2026)


def temporadas(slug: str) -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano de início)] do menu de temporadas, só as terminadas."""
    pasta = RAIZ / "data" / "cache" / f"ogol-{slug}"
    pasta.mkdir(parents=True, exist_ok=True)
    t = pegar(BASE + EDICAO_ATUAL[slug], pasta / "edicao_atual.html", espera=2.5).decode("utf-8", "ignore")
    ops: list[tuple[str, str]] = []
    sels = re.findall(r"<select\b.*?</select>", t, flags=re.S)
    # o menu de temporadas é o name="id" (El Salvador: "id_edicao"; a Guatemala tem também o das rodadas, maior); sem ele,
    # o maior
    for sel in [x for x in sels if re.match(r'<select[^>]*name="id(_edicao)?"', x)] or sels:
        o = re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)
        if len(o) > len(ops):
            ops = o
    saida = []
    for i, nome in ops:
        anos = [int(a) for a in re.findall(r"\d{4}", nome)]
        if not anos:   # opção do menu sem ano (Curaçao)
            continue
        fim = anos[0] + 1 if re.search(r"\d{4}/\d{2}\b", nome) else anos[-1]
        if fim <= ULTIMO:
            saida.append((int(i), nome, anos[0]))
    (pasta / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in saida],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    return saida


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for slug in sys.argv[1:]:
        pasta = cache = RAIZ / "data" / "cache" / f"ogol-{slug}"
        cache.mkdir(parents=True, exist_ok=True)
        lista = temporadas(slug)
        print(f"{slug}: {len(lista)} temporadas no menu", flush=True)
        for i, nome, ano in lista:
            if (pasta / f"{i}.json").exists():
                continue
            js = calendario(i, cache, f"calendario_{ano}")
            (pasta / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
            print(f"   {slug} {nome} ({i}): {len(js)} jogos", flush=True)


if __name__ == "__main__":
    main()
