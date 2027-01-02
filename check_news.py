"""檢查 news.json：python3 check_news.py YYYY-MM-DD"""
import json, re, sys
d = json.load(open("news.json", encoding="utf-8")); L = d["items"]
assert d["date"] == sys.argv[1], "日期不對"
assert len(L) == 10, "要剛好 10 則"
for n, x in enumerate(L, 1):
    assert set(x) == {"place", "title", "text", "pray", "source", "url"}, f"第 {n} 則欄位不對"
    assert all(isinstance(v, str) and v.strip() for v in x.values()), f"第 {n} 則有空白"
    assert x["url"].startswith("https://") and " " not in x["url"], f"第 {n} 則網址不對"
    for k, m in (("place", 14), ("title", 28), ("text", 90), ("pray", 150), ("source", 24)):
        assert len(x[k]) <= m, f"第 {n} 則 {k} 太長（{len(x[k])} 字，上限 {m}）"
# 禱告：80 到 150 字，要有一處經文出處，「」裡只能放和合本原文
B = json.load(open("bible/all.json", encoding="utf-8")); K = "創世記 出埃及記 利未記 民數記 申命記 約書亞記 士師記 路得記 撒母耳記上 撒母耳記下 列王紀上 列王紀下 歷代志上 歷代志下 以斯拉記 尼希米記 以斯帖記 約伯記 詩篇 箴言 傳道書 雅歌 以賽亞書 耶利米書 耶利米哀歌 以西結書 但以理書 何西阿書 約珥書 阿摩司書 俄巴底亞書 約拿書 彌迦書 那鴻書 哈巴谷書 西番雅書 哈該書 撒迦利亞書 瑪拉基書 馬太福音 馬可福音 路加福音 約翰福音 使徒行傳 羅馬書 哥林多前書 哥林多後書 加拉太書 以弗所書 腓立比書 歌羅西書 帖撒羅尼迦前書 帖撒羅尼迦後書 提摩太前書 提摩太後書 提多書 腓利門書 希伯來書 雅各書 彼得前書 彼得後書 約翰一書 約翰二書 約翰三書 猶大書 啟示錄".split()
bare = lambda s: re.sub(r"[^\u4e00-\u9fff]", "", s)
used = []
for n, x in enumerate(L, 1):
    p = x["pray"]; r = re.findall(r"（([\u4e00-\u9fff]+) (\d+):(\d+)(?:-(\d+))?）", p)
    assert len(p) >= 80, f"第 {n} 則 pray 太短（{len(p)} 字）"
    assert len(r) == 1 and r[0][0] in K, f"第 {n} 則要剛好一處經文出處，例如（詩篇 46:9）"
    b, c, v, w = r[0]; verse = "".join(B[K.index(b)][int(c) - 1][int(v) - 1:int(w or v)]); assert verse, f"第 {n} 則查不到 {b} {c}:{v}"
    for q in re.findall(r"「([^」]*)」", p): assert bare(q) in bare(verse), f"第 {n} 則引文和和合本不同：{q}"
    used.append((b, c, v))
assert len(set(used)) == 10, "經文重複"
assert len({x["url"] for x in L}) == 10, "網址重複"
print("OK")
