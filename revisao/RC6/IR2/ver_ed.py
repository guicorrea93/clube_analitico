"""IR2: mostra edições de um pacote que contenham um termo (nome_oficial ou observacao) ou de anos dados."""
import csv, sys
REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
s, termo = sys.argv[1], sys.argv[2].lower()
with open(fr"{REPO}\data\coleta\{s}\pacote\edicoes.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if termo in (r["nome_oficial"]+" "+r["observacao"]).lower() or termo == r["ano_inicio"]:
            print(s, r["temporada"], "|", r["nome_oficial"], "|", r["campeao"], "|", r["observacao"][:220])
