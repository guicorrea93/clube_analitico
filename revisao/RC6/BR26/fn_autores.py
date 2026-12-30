"""RC5-429: o Futebol Nacional (cache da revisão) traz os autores dos jogos com letra perdida (GO 2001, RJ 2003, BA 2004)?"""
import sys, json, re, html
from pathlib import Path
sys.path.insert(0, "revisao/BRB")
from fn_jogos import ler  # noqa
sys.stdout.reconfigure(encoding="utf-8")
C = {"GO": "data/cache/revisao/BRB/futebolnacional.com.br_siteapp_controller.jsp_module_championship_code_0A30072385FA2ABF0AC709082BE5639E_lang_pt-br_056904d7.html",
     "RJ": "data/cache/revisao/QS/futebolnacional.com.br_siteapp_controller.jsp_module_championship_code_455889CCB44E48D2119BC45E10BBDB55_lang_pt-br_5785eb93.html",
     "BA": "data/cache/revisao/BRB/futebolnacional.com.br_siteapp_controller.jsp_module_championship_code_3A2831BB5DF91F18C08BA58AA0DB979C_lang_pt-br_7ba5831a.html"}
J = {"GO": [("Rioverdense", "Goian"), ("Vila Nova", "Rioverdense"), ("Goiás", "Goian"), ("Inhumas", "Rioverdense"), ("Goiânia", "Santa Helena"),
            ("Goian", "Atlético"), ("Inhumas", "Caldas"), ("Rioverdense", "Santa Helena"), ("Santa Helena", "Novo Horizonte"), ("Anápolis", "Rioverdense"),
            ("Santa Helena", "Real"), ("Anápolis", "Santa Helena"), ("Santa Helena", "Vila Nova")],
     "RJ": [("Americano", "Flamengo"), ("Americano", "Bangu"), ("Friburguense", "Cabofriense")], "BA": [("Vitória", "Bahia")]}
for k, f in C.items():
    raw = Path(f).read_bytes().decode("latin-1")
    info = ler(raw)
    print("==", k, {a: b for a, b in info.items() if a != "jogos"}, len(info["jogos"]), "| chaves de um jogo:", list(info["jogos"][0].keys()) if info["jogos"] else None)
    for m, v in J[k]:
        for j in info["jogos"]:
            if m in j["mandante"] and v in j["visitante"]: print("  ", json.dumps(j, ensure_ascii=False)[:300])
    txt = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    for nome in ["Téo", "Cacá", "Núbio", "Clésio", "Nélson", "Nilson", "Alê", "Edílson", "Arivélton", "Arivaldo", "Oréquio"]:
        if nome in txt: print("   contém", nome)
