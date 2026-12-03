import sys
sys.path.insert(0, "revisao/SAC")
from baixar import wiki
for lang, pags in {"en": ["Copa Argentina","Copa Chile","Copa Colombia","Copa Ecuador","Copa Paraguay","Copa AUF Uruguay","Copa Venezuela"],
                   "es": ["Copa Argentina","Copa Chile","Copa Colombia","Copa Ecuador","Copa Paraguay","Copa AUF Uruguay","Copa Venezuela"]}.items():
    for p in pags:
        t = wiki(lang, p); print(lang, p, len(t) if t else None)
