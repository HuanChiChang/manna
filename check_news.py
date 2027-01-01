"""檢查 news.json：python3 check_news.py YYYY-MM-DD"""
import json, sys
d = json.load(open("news.json", encoding="utf-8")); L = d["items"]
assert d["date"] == sys.argv[1], "日期不對"
assert len(L) == 10, "要剛好 10 則"
for n, x in enumerate(L, 1):
    assert set(x) == {"place", "title", "text", "pray", "source", "url"}, f"第 {n} 則欄位不對"
    assert all(isinstance(v, str) and v.strip() for v in x.values()), f"第 {n} 則有空白"
    assert x["url"].startswith("https://") and " " not in x["url"], f"第 {n} 則網址不對"
    for k, m in (("place", 14), ("title", 28), ("text", 90), ("pray", 50), ("source", 24)):
        assert len(x[k]) <= m, f"第 {n} 則 {k} 太長（{len(x[k])} 字，上限 {m}）"
assert len({x["url"] for x in L}) == 10, "網址重複"
print("OK")
