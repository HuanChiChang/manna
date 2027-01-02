"""把何玉峰長老的新講道加進 sermons.json：python3 add_sermons.py new.json
new.json：[{"date","title","ref","venue","cat","ver","src","seconds"}]
date YYYY-MM-DD（講道那天）；title 題目；ref 經文，書卷用全名，例如「以賽亞書 26:1-10」；
venue 例如「台北信友堂」；cat 0 主日、1 查經、2 特會；ver 版本，例如「證道」「第二堂」「全程」，只有一個版本就留空；
src 台北信友堂 podcast 是 "t"＋SoundCloud 編號（seconds 填長度秒數）；YouTube 影片是 "y"＋11 碼影片編號；
板新信友堂官網的錄音是 "w"＋分類編號＋":"＋官網搜得到的題目，例如 "w14:當潔淨自己"（官網說教會團體轉播要先取得許可，所以只放連結）。後兩種 seconds 填 0"""
import json, re, sys
from datetime import date
L = json.load(open("sermons.json", encoding="utf-8")); N = json.load(open(sys.argv[1], encoding="utf-8"))
BOOKS = "創世記 出埃及記 利未記 民數記 申命記 約書亞記 士師記 路得記 撒母耳記上 撒母耳記下 列王紀上 列王紀下 歷代志上 歷代志下 以斯拉記 尼希米記 以斯帖記 約伯記 詩篇 箴言 傳道書 雅歌 以賽亞書 耶利米書 耶利米哀歌 以西結書 但以理書 何西阿書 約珥書 阿摩司書 俄巴底亞書 約拿書 彌迦書 那鴻書 哈巴谷書 西番雅書 哈該書 撒迦利亞書 瑪拉基書 馬太福音 馬可福音 路加福音 約翰福音 使徒行傳 羅馬書 哥林多前書 哥林多後書 加拉太書 以弗所書 腓立比書 歌羅西書 帖撒羅尼迦前書 帖撒羅尼迦後書 提摩太前書 提摩太後書 提多書 腓利門書 希伯來書 雅各書 彼得前書 彼得後書 約翰一書 約翰二書 約翰三書 猶大書 啟示錄".split()
have = {v[1] for x in L for v in x[5]}; key = lambda t: re.sub(r"[^\u4e00-\u9fff]", "", t); added = merged = 0
for n in N:
    assert set(n) == {"date", "title", "ref", "venue", "cat", "ver", "src", "seconds"}, f"欄位不對：{n}"
    assert "2005-01-01" <= n["date"] and date.fromisoformat(n["date"]) <= date.today(), f"日期不對：{n}"
    assert n["title"].strip() and len(n["title"]) <= 40 and n["venue"].strip() and len(n["venue"]) <= 20 and len(n["ver"]) <= 6, f"文字不對：{n}"
    assert not re.search(r"[<>&\"]|何玉", n["title"] + n["ref"] + n["venue"] + n["ver"]), f"題目不用寫講員，也不能有符號：{n}"
    assert n["ref"] == "" or n["ref"].split(" ")[0] in BOOKS, f"書卷要用全名：{n}"
    assert n["cat"] in (0, 1, 2) and isinstance(n["seconds"], int) and (300 <= n["seconds"] <= 14400 if n["src"][0] == "t" else n["seconds"] == 0), f"類別或長度不對：{n}"
    assert re.fullmatch(r"t\d{6,}|y[\w-]{11}|w(1|2|10|14):[^<>&\"|]{1,40}", n["src"]), f"來源不對：{n}"
    if n["src"] in have: continue
    if n["src"][0] != "t" and any(x[0] == n["date"] and x[3] == n["venue"] and (key(x[1]) == key(n["title"]) or n["ref"] and x[2] == n["ref"]) for x in L): continue  # 已經有這一篇
    have.add(n["src"]); v = [n["ver"], n["src"], n["seconds"]]
    same = next((x for x in L if x[0] == n["date"] and key(x[1]) == key(n["title"]) and x[3] == n["venue"]), None)
    if same:
        same[5][0][0] = same[5][0][0] or "證道"; v[0] = v[0] or "另一版"; same[5].append(v); merged += 1
    else:
        L.append([n["date"], n["title"].strip(), n["ref"].strip(), n["venue"].strip(), n["cat"], [v]]); added += 1
L.sort(key=lambda x: x[0]); json.dump(L, open("sermons.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"OK 新增 {added} 篇，併入 {merged} 個版本，共 {len(L)} 篇")
