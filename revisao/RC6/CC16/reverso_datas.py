"""RC6/CC16 (copiado do CC14): jogos COM data cujo cabeçalho de data em vigor é um intervalo ou uma lista de meses (RC5-159), usando as
funções do script do CC6 (revisao/RC6/CC6/datas_intervalo.py, só leitura). Saída: revisao/RC6/CC16/reverso_datas_saida.txt
Uso: python -I revisao/RC6/CC16/reverso_datas.py"""
import os, sys, importlib.util
RAIZ = os.getcwd()
spec = importlib.util.spec_from_file_location("cc6", os.path.join(RAIZ, "revisao", "RC6", "CC6", "datas_intervalo.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
S = ["guf-1", "mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1", "cuw-1", "dom-1", "cub-1",
     "guy-1", "pur-1", "lca-1", "atg-1", "vin-1", "usa-1", "can-1", "blz-1", "cay-1"]
L = m.reverso2(S)
open(os.path.join(RAIZ, "revisao", "RC6", "CC16", "reverso_datas_saida.txt"), "w", encoding="utf-8").write("\n".join(L) + "\n")
