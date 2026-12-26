import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
pref, lang, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
for t in sys.argv[4:]:
    w = wikitext(pref, t, lang)
    print('=====', t, len(w or ''))
    print((w or '')[:n])
