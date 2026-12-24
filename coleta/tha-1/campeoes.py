"""Campeão, vice e 3º de cada temporada da liga tailandesa pela Wikipédia em inglês ("List of Thai football champions",
data/coleta/tha-1/wikipedia/en_campeoes.txt), da era da liga (1996/97 em diante; a Kor Royal Cup de antes fica de fora,
escopo de 16/12/2026).

A tabela tem uma linha por temporada: "|align=center|[[1996–97 Thailand Soccer League|1996–97]]", depois uma célula por
linha (campeão, vice, 3º, artilheiro, gols). 1996/97 não tem 3º (a decisão foi no mata-mata dos 4 primeiros).

Uso como biblioteca: lista() -> [{"temporada": "1996/97", "campeao", "vice", "terceiro": nome de exibição ou None,
"artilheiros": [{"jogador", "clube", "gols"}] (as colunas 4 e 5; só entram no pacote onde uma 2ª fonte confere,
explicacoes.ARTILHEIROS)}];
para conferir: python coleta/tha-1/campeoes.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tha import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tha-1"


def _limpa(cel: str) -> str:
    cel = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", cel, flags=re.S)
    cel = re.sub(r'^\s*(align|style|bgcolor)="?[^|"]*"?\s*\|', "", cel)
    cel = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"'''?|\{\{[^}]*\}\}|\(\d+\)", "", cel)
    return cel.strip()


def lista() -> list[dict]:
    t = (DADOS / "wikipedia" / "en_campeoes.txt").read_text(encoding="utf-8")
    t = t[t.find("=== Early Professional era"):t.find("==Total titles")]
    saida = []
    for bloco in re.split(r"\n\|-[^\n]*", t):
        m = re.search(r"\[\[[^|\]]*\|(\d{4})(?:[–-](\d{2}))?\]\]", bloco)
        if not m:
            continue
        tp = m.group(1) + (f"/{m.group(2)}" if m.group(2) else "")
        cel = [_limpa(c) for c in re.split(r"\n\|", bloco[m.end():])]
        cel = [c for c in cel if c]
        nomes = []
        for c in cel[:3]:
            nomes.append(None if c in ("-", "—", "–") else clube(c, tp))
            if c not in ("-", "—", "–") and nomes[-1] is None:
                raise SystemExit(f"clube sem regra na lista de campeões: {c!r} ({tp}; acrescente em clubes_tha.REGRAS)")
        art = []
        if len(cel) > 4 and cel[4].isdigit():   # artilheiro(s) e gols: "Ampon Ampansuwan (TOT)", "21"
            for p in re.split(r"<br\s*/?>", cel[3]):
                ma = re.fullmatch(r"\s*\|?\s*(.+?)\s*\(([^()]+)\)\s*", p)
                if not ma or clube(ma.group(2), tp) is None:
                    raise SystemExit(f"artilheiro sem clube na lista de campeões: {p!r} ({tp})")
                art.append({"jogador": ma.group(1), "clube": clube(ma.group(2), tp), "gols": int(cel[4])})
        saida.append({"temporada": tp, "campeao": nomes[0], "vice": nomes[1], "terceiro": nomes[2], "artilheiros": art})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["terceiro"], "|", x["artilheiros"])
