"""Revisão CHN1: o pacote revisado é o do commit eaf5088a (a coleta já mexe na árvore para a parte 2, 1951-1993).
Exporte antes (raiz):  for f in $(git ls-tree --name-only eaf5088a data/coleta/chn-1/pacote/); do git show eaf5088a:$f > SCRATCH/CHN1/pacote/$(basename $f); done
(verificado em 16/12: as linhas de 1994 a 2026 da árvore são iguais às do commit)."""
import os
PAC = os.environ.get('CHN1_PAC', r'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/CHN1/pacote/')
