import json, sys
sys_ = __import__("sys"); sys_.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8"))
if "error" in d: print(d["error"]); sys.exit()
t = d["parse"]["wikitext"]["*"]
if len(sys.argv) > 2:
    i = t.find(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
    print(t[i:i+n])
else:
    print(t)
