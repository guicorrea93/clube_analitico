"""Ogol da Índia, para data/coleta/ind-1/ogol/. Duas competições:
- "i-league" (id 643): a NFL de 1996/97 a 2006/07 e a I-League de 2007/08 em diante (2ª divisão desde 2022/23);
- "liga-indiana" (id 2732): a Indian Super League, de "2014/15" (a ISL de 2014) em diante.
Guarda a página de cada competição (competicao_<nome>.html) e o seletor de edições
(<option value="id">rótulo</option>) em edicoes_<nome>.json ([{id, rotulo}]).

Baixa o calendário de cada edição para ogol/<id>.json: sem ids, as 38 edições do escopo (o "ogol" de
edicoes.EDICOES; os ids pelo rótulo do seletor: na I-League o rótulo é a temporada, na ISL "2014/15" é a de 2014,
"2015/16" a de 2015 e "2016/17" a de 2016). As páginas de calendário ficam em
data/cache/ogol-ind-1/calendario_<id>_p<n>.html. O ogol às vezes não devolve a página (limite de ritmo): a edição fica
vazia e basta rodar de novo com o id (um .json vazio é apagado antes).

Uso: python coleta/ind-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ind-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-ind-1"
COMPETICOES = {"i-league": "https://www.ogol.com.br/competicao/i-league/643",
               "liga-indiana": "https://www.ogol.com.br/competicao/liga-indiana/2732"}
# página com o seletor de edições: a de uma edição (I-League) ou a da competição sem o id, que abre a edição atual
# (ISL; a página da edição 2025/26 da ISL veio com o conteúdo de outra competição)
SELETOR = {"i-league": "https://www.ogol.com.br/edicao/i-league-2026-27/227988",
           "liga-indiana": "https://www.ogol.com.br/competicao/liga-indiana"}
# as amostras da pesquisa de escopo (NFL 1996/97, I-League 2010/11 e ISL 2025/26; as duas últimas sem jogos na RSSSF)
AMOSTRAS = [180949, 53098, 214629]


def edicoes(nome: str) -> list[dict]:
    """O perfil da competição não tem o seletor; a página de uma edição tem. O ogol às vezes devolve a página de outra
    competição (vieram a AF Coimbra e a Bundesliga): confere o título, apaga e tenta de novo."""
    pegar(COMPETICOES[nome], PASTA / f"competicao_{nome}.html")
    arq = PASTA / f"temporadas_{nome}.html"
    titulo = {"i-league": "<title>I-League ", "liga-indiana": "<title>Liga Indiana "}[nome]
    for tentativa in range(5):
        t = pegar(SELETOR[nome], arq).decode("utf-8", "replace")
        if titulo in t:
            break
        arq.unlink()
        time.sleep(20 * (tentativa + 1))
    else:
        raise SystemExit(f"ogol não devolveu a página de {nome}")
    eds = [{"id": int(i), "rotulo": r.strip()}
           for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}/\d{2})<', t)]
    (PASTA / f"edicoes_{nome}.json").write_text(json.dumps(eds, ensure_ascii=False, indent=0), encoding="utf-8")
    return eds


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    for nome in COMPETICOES:
        eds = edicoes(nome)
        print(nome, len(eds), "edições:", eds[-1]["rotulo"], "a", eds[0]["rotulo"], flush=True)
    sys.path.insert(0, str(AQUI))
    from edicoes import EDICOES
    for ed in [int(a) for a in sys.argv[1:]] or [e["ogol"] for e in EDICOES if e["ogol"]]:
        arq = PASTA / f"{ed}.json"
        if arq.exists() and arq.read_text(encoding="utf-8").strip() in ("[]", ""):
            arq.unlink()
        if not arq.exists():
            arq.write_text(json.dumps(calendario(ed, CACHE, "calendario"), ensure_ascii=False, indent=0),
                           encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[0] if datas else None, datas[-1] if datas else None, flush=True)
