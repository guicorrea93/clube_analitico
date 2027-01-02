"""RC6 / CC21: leitura comum dos 41 pacotes da CONCACAF (pacote atual no disco = origin/main 430c1fe4b)."""
import csv
SLUGS = ["mex-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "jam-1", "tri-1", "hai-1", "sur-1", "cuw-1",
         "dom-1", "cub-1", "guy-1", "pur-1", "lca-1", "atg-1", "vin-1", "usa-1", "can-1",
         "aru-1", "bon-1", "sxm-1", "smn-1", "tca-1", "vir-1", "bah-1", "vgb-1", "aia-1", "msr-1", "mtq-1", "glp-1",
         "guf-1", "cay-1", "nca-1", "blz-1", "skn-1", "ber-1", "brb-1", "grn-1", "dma-1"]


def ler(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []
