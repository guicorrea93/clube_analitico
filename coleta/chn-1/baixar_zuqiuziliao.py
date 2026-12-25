"""Baixa do Web Archive as páginas da 1ª divisão chinesa do 中文足球资料大全 (zuqiuziliao.cn, "Chinese football data",
fora do ar; site citado como link externo nos artigos zh das temporadas, ex. 1991年中国足球甲A联赛), para
data/cache/zuqiuziliao-chn-1/<ano>a.htm (fora do git).

Pendência de fonte de 25/12/2026 (de 1951 a 1993 a RSSSF quase só tem as tabelas). A página "<ano>a.htm" é a do
campeonato principal (全国足球甲级联赛 / 全国足球联赛) de cada ano: a tabela de cada grupo e, em muitos anos, o quadro de
resultados (战绩表; cada célula com os jogos do time da linha contra o da coluna, sem o mando nem a data).

A lista das páginas guardadas sai da busca do Web Archive (CDX), em data/cache/zuqiuziliao-chn-1/cdx_china.txt; baixa
a captura mais antiga de cada uma, sem a barra do arquivo ("id_").

Uso: python coleta/chn-1/baixar_zuqiuziliao.py [ano ...]   (sem argumento: os anos de 1951 a 1993 do pacote)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "zuqiuziliao-chn-1"
CDX = ("https://web.archive.org/cdx/search/cdx?url=zuqiuziliao.cn/china/*&output=txt&fl=original,timestamp,statuscode"
       "&collapse=urlkey&limit=2000")
ANOS = [1951, 1953, 1954, 1955, 1956, 1957, 1958, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1973, 1974, 1976, 1977,
        *range(1978, 1994)]


def capturas() -> dict[str, tuple[str, str]]:
    """{"1953a.htm": (url original, carimbo)} da lista do Web Archive."""
    b = pegar(CDX, CACHE / "cdx_china.txt", espera=2.0) or b""
    saida = {}
    for linha in b.decode("utf-8", "replace").splitlines():
        partes = linha.split()
        if len(partes) == 3 and partes[2] == "200":
            m = re.search(r"/china/([^/?#]+)$", partes[0])
            if m:
                saida.setdefault(m.group(1), (partes[0], partes[1]))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cap = capturas()
    for ano in [int(a) for a in sys.argv[1:]] or ANOS:
        nome = f"{ano}a.htm"
        if nome not in cap:
            print(ano, "sem página no Web Archive", flush=True)
            continue
        url, ts = cap[nome]
        b = pegar(f"https://web.archive.org/web/{ts}id_/{url}", CACHE / nome, espera=3.0)
        print(ano, nome, len(b) if b else "404", flush=True)
