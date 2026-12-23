"""Identidade dos clubes da 2ª divisão de Tahiti (tah-2): os da tah-1 e da tah-copa com o mesmo nome (coleta/tah-copa/
clubes_copa.py, que já carrega coleta/tah-1/clubes_tah.py; os dois pelo caminho do arquivo, com importlib) e os que só
aparecem aqui (EXTRA), com cidade e ilha; também as grafias do calendário da FTF ("AS JT", "AS OL.MAHINA", "AS OM 2",
"AS TFC", "AS TAC", "AS EXCLESIOR").

Decisões (escopo aprovado pelo Guilherme em 23/12/2026, com a recomendação da pesquisa de 22/12):
- times B, 2 e reservas são clubes à parte, com o sufixo "B" sempre (o "2" da FTF e da RSSSF dos anos 2020 e o "B" dos
  anos 2010 são o mesmo time reserva): "AS Tefana B" (o nome que a tah-copa já usa), "AS Taiarapu B", "AS Pirae B",
  "AS Vénus B", "Central Sport B", "AS Dragon B", "AS Excelsior B", "AS Manu-Ura B", "AS Mataiea B", "AS Olympic Mahina B",
  "AS Tamarii Punaruu B";
- no calendário da FTF de 2016/17, 2018/19 e 2019/20, "AS TEFANA" é o time B (a RSSSF escreve "AS Tefana B"; o AS Tefana
  jogava a 1ª divisão); em 2016/17 também "TAIARAPU FC" = AS Taiarapu B; em 2015/16 "AS PUEU" = AS Taravao AC (os mesmos
  números da RSSSF, 12-7-5, 83-35 e a punição de 2; manda os jogos no estádio de Pueu, como o "AS TAC" de 2018/19);
- "A.S.P.T." (1969-1971) = AS PTT: a própria RSSSF diz "A.S.P.T. aka A.S. Postes" (tahiti69, tahiti70, tahiti71), e a
  tah-copa já liga "Postes" ao AS PTT; o "Postes" de 1965 também. Achado para a tah-copa (não mexido): lá o "ASPT" de
  1969/70 ficou como clube à parte;
- "Paea" (1969-1971) = AS Manu-Ura ("A.S. Manu Ura de Paea", como na tah-1 e na tah-copa);
- "Hitia'a" / "AS HITIA'A FC" = AS Hitiaa (o da tah-copa); "Vaiarii Nui" = AS Vaiari Nui (tah-copa);
- "AS Toanui" (2012/13) e "Central Sport B" (2016/17, barragem com a 3ª divisão) só aparecem aqui.

Uso: clube(nome, ano) -> nome de exibição (ou None). ano = ano de início da temporada.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("clubes_copa", AQUI.parent / "tah-copa" / "clubes_copa.py")
clubes_copa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_copa)
chave = clubes_copa.chave

T = "Tahiti"
EXTRA: dict[str, tuple[str, str]] = {
    "AS Toanui": ("", T),
    "AS Taiarapu B": ("Taiarapu", T), "AS Pirae B": ("Pirae", T), "AS Vénus B": ("Mahina", T),
    "Central Sport B": ("Papeete", T), "AS Dragon B": ("Papeete", T), "AS Excelsior B": ("Papeete", T),
    "AS Manu-Ura B": ("Paea", T), "AS Mataiea B": ("Mataiea", T), "AS Olympic Mahina B": ("Mahina", T),
    "AS Tamarii Punaruu B": ("Punaauia", T),
}
CLUBES = {**clubes_copa.CLUBES, **EXTRA}

# (regex sobre chave(nome) sem "as " e sem parênteses, nome, ano inicial, ano final); antes das regras da tah-copa
REGRAS: list[tuple[str, str, int, int]] = [
    (r"^tefana$", "AS Tefana B", 2016, 2016),   # FTF 2016/17: o time B (o AS Tefana jogava a 1ª divisão)
    (r"^tefana$", "AS Tefana B", 2018, 2019),   # FTF 2018/19 e 2019/20: o time B (a RSSSF escreve "AS Tefana B")
    (r"^taiarapu fc$", "AS Taiarapu B", 2016, 2016),   # FTF 2016/17: o time B (o AS Taiarapu jogava a 1ª divisão)
    (r"^pueu$", "AS Taravao AC", 2015, 2015),   # FTF 2015/16: o Taravao AC, que manda no estádio de Pueu (RSSSF)
    (r"^tefana (b|2)$", "AS Tefana B", 1900, 2100),
    (r"^(taiarapu|tfc)( fc)? (b|2)$|^taiarapu (b|2)$", "AS Taiarapu B", 1900, 2100),
    (r"^pirae (b|2)$", "AS Pirae B", 1900, 2100),
    (r"^venus (b|2)$", "AS Vénus B", 1900, 2100),
    (r"^central( sports?)? (b|2)$", "Central Sport B", 1900, 2100),
    (r"^dragons? (b|2)$", "AS Dragon B", 1900, 2100),
    (r"^excelsior (b|2)$", "AS Excelsior B", 1900, 2100),
    (r"^manu ura (b|2)$", "AS Manu-Ura B", 1900, 2100),
    (r"^mataiea (b|2)$", "AS Mataiea B", 1900, 2100),
    (r"^(olympic|ol|o)( de)?( mahina)? (b|2)$|^om (b|2)$|^olympique( de)? mahina (b|2)$", "AS Olympic Mahina B", 1900, 2100),
    (r"^(tamarii |tam |t )?punaruu (b|2)$", "AS Tamarii Punaruu B", 1900, 2100),
    (r"^a s p t$|^aspt$|^postes$", "AS PTT", 1900, 2100),
    (r"^(ent|entente) tefana c s a$", "Entente Tefana/CSA", 1900, 2100),
    (r"^exclesior$", "AS Excelsior", 1900, 2100),
    (r"^(ol|olympic|olympique)( de)? mahina$|^ol mahina$", "AS Olympic Mahina", 1900, 2100),
    (r"^hitia a( fc)?$|^hitiaa( fc)?$", "AS Hitiaa", 1900, 2100),
    (r"^vaiarii nui$", "AS Vaiari Nui", 1900, 2100),
    (r"^toanui$", "AS Toanui", 1900, 2100),
    (r"^taravao athletic club$", "AS Taravao AC", 1900, 2100),
    (r"^papenoo fc$|^papeeno$", "AS Papenoo", 1900, 2100),          # "AS Papeeno": erro de digitação (tahiti07)
    (r"^vaihotaha$", "AS Vaiotaha", 1900, 2100),                     # "AS Vaihotaha": idem
    (r"^(js|jeunes) tahitiens$|^js tahitiens$|^j tahitiens$", "AS Jeunes Tahitiens", 1900, 2100),
    (r"^tamarii temanava$|^temanava$", "AS Tamarii Temanava", 1900, 2100),
    (r"^tam punaruu$", "AS Tamarii Punaruu", 1900, 2100),
    (r"^venus$", "AS Vénus", 1900, 2100),
]


def clube(nome: str, ano: int) -> str | None:
    n = clubes_copa.limpa(nome.replace("\x92", "'"))
    k = re.sub(r"^as ", "", chave(n))
    for rx, ex, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx, k):
            return ex
    return clubes_copa.clube(n, ano)
