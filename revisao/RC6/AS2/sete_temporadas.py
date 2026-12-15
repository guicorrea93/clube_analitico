"""RC6 (AS2): nas 7 temporadas da regressão RC5-051 a 053 (e na 2002/03 da Arábia), jogo a jogo 03/12 (fd10782e) -> atual:
lista toda data diferente. Só leitura. Uso: python -I revisao/RC6/AS2/sete_temporadas.py > revisao/RC6/AS2/sete_temporadas.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from regressao import ler, jogo_a_jogo  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
ALVO = {"ksa-1": ["1974/75", "1999/00", "2000/01", "2002/03", "2005/06"], "uae-1": ["2005/06"], "irn-1": ["1998/99", "2000/01"]}
for slug, ts in ALVO.items():
    a = [p for p in ler(slug, "partidas", "fd10782e") if p["temporada"] in ts]
    b = [p for p in ler(slug, "partidas") if p["temporada"] in ts]
    mud = jogo_a_jogo(a, b, [])
    for t in ts:
        print(f"{slug} {t}: jogos {sum(p['temporada']==t for p in a)} -> {sum(p['temporada']==t for p in b)}; mudanças 03/12 -> atual: {len(mud.get(t, []))}")
        for m in mud.get(t, []):
            print("    ", m)
