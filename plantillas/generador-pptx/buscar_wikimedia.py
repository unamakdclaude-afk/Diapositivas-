import json, re, subprocess, sys, time, urllib.parse
UA = "DiapositivasUNAM/1.0 (https://github.com/unamakdclaude-afk/Diapositivas-; material educativo)"
out = {}
for q in sys.argv[2:]:
    p = {"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
         "gsrlimit": 8, "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 330, "format": "json"}
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for t in range(3):
        r = subprocess.run(["curl", "-sS", "-f", "-A", UA, url], capture_output=True)
        if r.returncode == 0: break
        print("429", q, flush=True); time.sleep(20)
    else: continue
    pages = sorted(json.loads(r.stdout).get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0))
    out[q] = []
    for pg in pages:
        ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
        d = {"title": pg["title"][5:], "w": ii["width"], "h": ii["height"], "url": ii["url"], "thumb": ii.get("thumburl"),
             "license": m.get("LicenseShortName", {}).get("value", ""),
             "artist": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip()[:80],
             "desc": re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", "")).strip()[:140],
             "date": re.sub("<[^>]+>", "", m.get("DateTimeOriginal", {}).get("value", ""))[:10]}
        out[q].append(d)
        print(f"[{q[:18]}] {d['title'][:60]} | {d['w']}x{d['h']} | {d['license']} | {d['artist'][:25]} | {d['desc'][:70]}", flush=True)
    time.sleep(8)
json.dump(out, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
