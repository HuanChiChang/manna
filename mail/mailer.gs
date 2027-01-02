// 小鵪鶉的提醒信。Manna 是「今天的嗎哪」主程式（程式庫），誰該收信由它決定
const SITE = 'https://woc.tw/', OPEN = 'https://liff.line.me/2013516717-Mb9B4mZy', FROM = '小鵪鶉｜今天的嗎哪';
const LETTER = {
  "1": {
    "s": "昨天你的嗎哪化掉了",
    "a": "我早上去營地走了一圈，看到你那一份還在地上。<br>太陽一出來，就化了。",
    "b": "沒關係，今天又下新的了。禱告 15 秒就有 1 個，先收一個也好。<br>我幫你拿盤子。",
    "v": "他們每日早晨，按著各人的飯量收取，日頭一發熱，就消化了。",
    "r": "出埃及記 16:21",
    "c": "收今天的嗎哪"
  },
  "3": {
    "s": "我把你的罐子擦了三天",
    "a": "罐子現在很亮，亮到照得出我的臉。<br>只是裡面還是空的。",
    "b": "這幾天還好嗎？如果是太累，坐下來安靜兩分鐘就好。<br>有事想請人代禱，寫在「肢體」，弟兄姐妹會為你禱告。",
    "v": "凡勞苦擔重擔的人可以到我這裡來，我就使你們得安息。",
    "r": "馬太福音 11:28",
    "c": "坐下來兩分鐘"
  },
  "7": {
    "s": "我提著燈出來找你了",
    "a": "一個禮拜沒看到你，我包袱收一收就出門了。<br>腿短，走得慢，不過還在走。",
    "b": "這是最後一封，之後我不再寄信吵你。<br>你哪一天回來都可以，位子還在，嗎哪也照常下。回來那天，我送你「歸隊」徽章。",
    "v": "每早晨，這都是新的；你的誠實極其廣大！",
    "r": "耶利米哀歌 3:23",
    "c": "我回來了"
  }
};
function letter(k, name) {
  const L = LETTER[k], n = String(name).replace(/[&<>"]/g, '');
  return { subject: n + '，' + L.s, body: [n + '，' + L.s, L.a, L.b, '「' + L.v + '」' + L.r, L.c + '：' + OPEN, '不想收到提醒，可以到網站的個人頁關掉。'].join('\n\n').replace(/<br>/g, '\n'), htmlBody: `<div style="max-width:480px;margin:0 auto;background:#fbf9f3;border:2px solid #161616;font-family:'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif;color:#161616"><img src="${SITE}mail/${k}.png" width="480" alt="小鵪鶉" style="display:block;width:100%;height:auto;border-bottom:2px solid #161616"><div style="padding:22px 24px 24px"><p style="margin:0 0 12px;font-size:22px;font-weight:700;line-height:1.4">${n}，${L.s}</p><p style="margin:0 0 12px;font-size:16px;line-height:1.75">${L.a}</p><p style="margin:0 0 18px;font-size:16px;line-height:1.75">${L.b}</p><p style="margin:0 0 20px;padding:12px 14px;background:#ece7da;font-size:15px;line-height:1.7">「${L.v}」<br><span style="color:#5a554b;font-size:14px">${L.r}</span></p><a href="${OPEN}" style="display:block;padding:15px;background:#cf2a1c;color:#ffffff;text-align:center;font-size:18px;font-weight:700;text-decoration:none">${L.c}</a><p style="margin:18px 0 0;font-size:13px;line-height:1.6;color:#5a554b">小鵪鶉，在營地等你<br>不想收到提醒，可以到網站的<a href="${SITE}?go=me" style="color:#1b4c9a">個人頁</a>關掉。</p></div></div>` };
}
function send(to, k, name) { const x = letter(k, name); MailApp.sendEmail({ to: to, subject: x.subject, body: x.body, htmlBody: x.htmlBody, name: FROM }); }
// 每天早上執行
function run() {
  const P = PropertiesService.getScriptProperties(), now = Date.now(); let n = 0;
  Manna.mailDue().forEach(x => {
    // 像多鄰國一樣不嘮叨：一天沒來的信，七天內最多一封
    if (x.k === 1 && now - Number(P.getProperty('last-' + x.n) || 0) < 6.5 * 864e5) return;
    try { send(x.to, x.k, x.n); P.setProperty('last-' + x.n, String(now)); Manna.mailDone(x.n, x.id); n++; } catch (e) { console.error(x.n + ' 沒寄成功：' + e); }
  });
  console.log('今天寄出 ' + n + ' 封');
}
// 試寄：三封都只寄給煥基
function preview() { const to = Manna.mailAdmin(); [1, 3, 7].forEach(k => send(to, k, '煥基')); console.log('寄了三封試看信'); }
// 執行一次：每天早上 8 點寄。重複執行不會多建
function setup() {
  ScriptApp.getProjectTriggers().forEach(t => { if (t.getHandlerFunction() === 'run') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('run').timeBased().everyDays(1).atHour(8).inTimezone('Asia/Taipei').create();
  console.log('排好了，每天早上 8 點');
}
