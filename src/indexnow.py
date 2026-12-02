"""IndexNow で Bing などに更新を知らせる。
使い方: python3 src/indexnow.py [site/ 以下の変更ファイル ...]
引数なしなら sitemap.xml の全URLを送る。鍵ファイルは site/<鍵>.txt（公開してよい値）。"""
import json, pathlib, re, sys, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent / "site"
HOST = "tetsuzukinavi.org"
BASE = f"https://{HOST}"
keys = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
if len(keys) != 1: sys.exit("鍵ファイルが見つからない")
key = keys[0].stem
sitemap = set(re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8")))
def to_url(path):
    m = re.fullmatch(r"site/(ja|id)/(.+)\.html", path)
    if not m: return None
    u = f"{BASE}/{m[1]}/" if m[2] == "index" else f"{BASE}/{m[1]}/{m[2]}"
    return u if u in sitemap else None  # noindex のページは送らない
args = sys.argv[1:]
urls = sorted({u for u in map(to_url, args) if u} | ({f"{BASE}/"} if "site/index.html" in args else set())) if args else sorted(sitemap)
if not urls: print("送るURLなし"); sys.exit()
body = json.dumps({"host": HOST, "key": key, "keyLocation": f"{BASE}/{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r: print(r.status, len(urls), "urls")
