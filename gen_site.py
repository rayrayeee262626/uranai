import json, pathlib
BASE = pathlib.Path('/home/hatch/workspace')
src = json.load(open(BASE / 'uranai-project/traits-v1.json'))
names = json.load(open(BASE / 'uranai-project/type-names.json'))
days_raw, months_raw = src['days'], src['months']

def clean(t):
    t = t.replace('（データ不足）', '').replace('（暫定）', '').replace('（弱い）', '').replace('の兆しのみ', '')
    return t.strip('・') or 'バランス感覚'

data = {
  'days': {k: {'traits': clean(v['traits']), 'yokai': names['days_yokai'][k],
               'jobs': names['days_detail'][k]['jobs'],
               'lucky_item': names['days_detail'][k]['lucky_item'],
               'lucky_reason': names['days_detail'][k]['lucky_reason']} for k, v in days_raw.items()},
  'months': {k: {'traits': clean(v['traits']), 'modifier': names['months_modifier'][k]} for k, v in months_raw.items()},
}
assert len(data['days']) == 31 and len(data['months']) == 12

html = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>妖怪占い｜あなたは一体、何の妖怪？</title>
<meta name="description" content="生まれた月と日を入れるだけ、372通りの妖怪タイプからあなたの正体が出ます。あなたは一体、何の妖怪？">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif; color: #efeafd; line-height: 1.7; min-height: 100vh;
    background:
      radial-gradient(1.5px 1.5px at 12% 18%, rgba(255,255,255,.9) 50%, transparent 51%),
      radial-gradient(1px 1px at 78% 8%, rgba(255,255,255,.7) 50%, transparent 51%),
      radial-gradient(1.2px 1.2px at 88% 34%, rgba(255,255,255,.8) 50%, transparent 51%),
      radial-gradient(1px 1px at 30% 6%, rgba(255,255,255,.6) 50%, transparent 51%),
      radial-gradient(1.4px 1.4px at 55% 14%, rgba(255,255,255,.75) 50%, transparent 51%),
      radial-gradient(1px 1px at 6% 46%, rgba(255,255,255,.55) 50%, transparent 51%),
      radial-gradient(1px 1px at 94% 62%, rgba(255,255,255,.5) 50%, transparent 51%),
      radial-gradient(1.2px 1.2px at 68% 44%, rgba(255,255,255,.45) 50%, transparent 51%),
      radial-gradient(700px 420px at 50% -80px, rgba(150,110,255,.28), transparent 70%),
      linear-gradient(180deg, #1b0f38 0%, #150a2c 55%, #0f0620 100%);
    background-color: #0f0620; }
  .wrap { max-width: 560px; margin: 0 auto; padding: 40px 18px 56px; }
  header { text-align: center; margin-bottom: 30px; }
  .moon { margin-bottom: 10px; }
  .kicker { font-size: 12px; letter-spacing: .35em; color: #d9b64a; margin-bottom: 10px; }
  h1 { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 31px; font-weight: 700; color: #f6f1ff; text-shadow: 0 0 24px rgba(160,120,255,.45); }
  .sub { margin-top: 12px; font-size: 14px; color: #c9bfe8; }
  .panel { background: rgba(38,22,78,.72); border: 1px solid rgba(217,182,74,.45); border-radius: 16px; padding: 24px 18px; box-shadow: 0 10px 40px rgba(0,0,0,.45), inset 0 0 60px rgba(120,80,220,.08); }
  .inputs { display: flex; gap: 10px; justify-content: center; align-items: center; }
  select { font-size: 20px; padding: 10px 8px; border: 1.5px solid rgba(217,182,74,.55); border-radius: 10px; background: #1d113f; color: #f6f1ff; }
  .unit { font-size: 15px; color: #c9bfe8; }
  button.go { display: block; width: 100%; margin-top: 20px; padding: 15px; font-size: 18px; font-weight: 700; letter-spacing: .2em; color: #241a04; background: linear-gradient(180deg, #ecd27a, #c39a2e); border: none; border-radius: 10px; cursor: pointer; box-shadow: 0 4px 18px rgba(217,182,74,.35); }
  button.go:active { opacity: .85; }
  #result { display: none; margin-top: 24px; border-top: 1px solid rgba(217,182,74,.3); padding-top: 20px; }
  .r-lead { text-align: center; font-size: 15px; color: #c9bfe8; }
  .type-name { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 37px; font-weight: 700; text-align: center; color: #ecd27a; letter-spacing: .06em; margin: 6px 0 18px; text-shadow: 0 0 26px rgba(217,182,74,.4); }
  .yokai-img { display: block; width: 100%; max-width: 430px; margin: 0 auto; border-radius: 14px; border: 1px solid rgba(217,182,74,.5); box-shadow: 0 8px 30px rgba(0,0,0,.5); }
  .reading { font-size: 15.5px; margin-top: 18px; color: #efeafd; }
  .sec { margin-top: 16px; }
  .sec-label { font-size: 12px; letter-spacing: .18em; color: #d9b64a; margin-bottom: 7px; }
  .chips { display: flex; flex-wrap: wrap; gap: 6px; }
  .chip { background: rgba(150,110,255,.16); border: 1px solid rgba(170,140,255,.5); color: #e6dcff; border-radius: 999px; padding: 4px 12px; font-size: 14px; font-weight: 600; }
  .chip.m { background: rgba(217,182,74,.12); border-color: rgba(217,182,74,.55); color: #f0dfa0; }
  .share { display: block; text-align: center; margin-top: 22px; padding: 12px; background: #f6f1ff; color: #150a2c; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 15px; }
  footer { margin-top: 32px; font-size: 12px; color: #8f83b3; text-align: center; }
  .lucky-name { font-size: 20px; font-weight: 700; color: #ffd977; }
  .lucky-reason { font-size: 14px; color: #cfc4ee; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="moon"><svg width="44" height="44" viewBox="0 0 24 24" fill="none"><path d="M20.6 14.5A8.8 8.8 0 1 1 9.5 3.4a7.2 7.2 0 1 0 11.1 11.1Z" fill="#d9b64a"/></svg></div>
    <div class="kicker">妖怪占い</div>
    <h1>妖怪占い</h1>
    <p class="sub">〜あなたは一体、何の妖怪？〜</p>
  </header>
  <div class="panel">
    <div class="inputs">
      <select id="month"></select><span class="unit">月</span>
      <select id="day"></select><span class="unit">日</span>
    </div>
    <button class="go" id="go">占う</button>
    <div id="result">
      <div class="r-lead" id="rLead"></div>
      <div class="type-name" id="typeName"></div>
      <img class="yokai-img" id="yokaiImg" src="" alt="">
      <p class="reading" id="reading"></p>
      <div class="sec">
        <div class="sec-label">あなたの核（生まれた日）</div>
        <div class="chips" id="dayChips"></div>
      </div>
      <div class="sec">
        <div class="sec-label">色づけ（生まれた月）</div>
        <div class="chips" id="monthChips"></div>
      </div>
      <div class="sec">
        <div class="sec-label">向いている職業</div>
        <div class="chips" id="jobChips"></div>
      </div>
      <div class="sec">
        <div class="sec-label">ラッキーアイテム</div>
        <div class="lucky-name" id="luckyName"></div>
        <div class="lucky-reason" id="luckyReason"></div>
      </div>
      <a class="share" id="share" href="#" target="_blank" rel="noopener">Xに結果をポストする</a>
    </div>
  </div>
  <footer>この占いは、複数の誕生日占いの記述傾向を統計的に集計し、独自に組み立てたものです。<br>© らりるれろ</footer>
</div>
<script>
const DATA = __DATA__;
const mSel = document.getElementById('month'), dSel = document.getElementById('day');
for (let m = 1; m <= 12; m++) mSel.add(new Option(m, m));
function fillDays() {
  const m = +mSel.value, max = [31,29,31,30,31,30,31,31,30,31,30,31][m-1], cur = +dSel.value || 1;
  dSel.innerHTML = '';
  for (let d = 1; d <= max; d++) dSel.add(new Option(d, d));
  dSel.value = Math.min(cur, max);
}
mSel.addEventListener('change', fillDays); fillDays();
function chips(el, s, cls) {
  el.innerHTML = '';
  s.split('・').forEach(w => { const c = document.createElement('span'); c.className = 'chip' + (cls ? ' ' + cls : ''); c.textContent = w; el.appendChild(c); });
}
document.getElementById('go').addEventListener('click', () => {
  const m = mSel.value, d = dSel.value;
  const dd = DATA.days[d], mm = DATA.months[m];
  const typeName = mm.modifier + dd.yokai;
  document.getElementById('rLead').textContent = m + '月' + d + '日生まれのあなたは…';
  document.getElementById('typeName').textContent = typeName;
  const img = document.getElementById('yokaiImg');
  img.src = 'img/day' + String(d).padStart(2, '0') + '.webp';
  img.alt = dd.yokai + 'のイラスト';
  const mtJ = mm.traits.replace(/・/g, '、'), dtJ = dd.traits.replace(/・/g, '、');
  document.getElementById('reading').textContent =
    m + '月生まれの色づけは、' + mtJ + '。表ににじむ雰囲気や人との関わり方は、この月の色で決まります。' +
    'そして核にあるのは、' + dtJ + '。生まれた日で決まる、変わりにくいあなたの本質です。' +
    '月の色と日の核が重なって生まれるのが、「' + typeName + '」というタイプです。';
  chips(document.getElementById('dayChips'), dd.traits);
  chips(document.getElementById('monthChips'), mm.traits, 'm');
  chips(document.getElementById('jobChips'), dd.jobs.join('・'), 'm');
  document.getElementById('luckyName').textContent = dd.lucky_item;
  document.getElementById('luckyReason').textContent = dd.lucky_reason;
  const text = m + '月' + d + '日生まれの私は「' + typeName + '」でした。あなたは何タイプ？ #妖怪占い';
  document.getElementById('share').href = 'https://x.com/intent/post?text=' + encodeURIComponent(text) + '&url=' + encodeURIComponent('https://rayrayeee262626.github.io/uranai/r/' + m + '-' + d + '.html');
  const r = document.getElementById('result'); r.style.display = 'block';
  r.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
});
</script>
</body>
</html>
'''
out = html.replace('__DATA__', json.dumps(data, ensure_ascii=False))
path = BASE / 'uranai-site/index.html'
path.write_text(out, encoding='utf-8')
print('written', path, len(out))


# ---- result pages for X cards (OGP) ----
import os
BASE_URL = 'https://rayrayeee262626.github.io/uranai/'
rdir = BASE / 'uranai-site/r'
os.makedirs(rdir, exist_ok=True)
dim = [31,29,31,30,31,30,31,31,30,31,30,31]
page_tpl = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tn}｜妖怪占い</title>
<meta name="description" content="{m}月{d}日生まれの妖怪タイプは「{tn}」。あなたは一体、何の妖怪？">
<meta property="og:title" content="{tn}｜妖怪占い">
<meta property="og:description" content="{m}月{d}日生まれの妖怪タイプは「{tn}」。向いている職業：{jobs}。ラッキーアイテム：{li}。">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img_abs}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{tn}｜妖怪占い">
<meta name="twitter:description" content="{m}月{d}日生まれの妖怪タイプは「{tn}」。あなたは一体、何の妖怪？">
<meta name="twitter:image" content="{img_abs}">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif; color: #efeafd; line-height: 1.7; min-height: 100vh; background: linear-gradient(180deg, #0f0620, #1b0f38); padding: 28px 16px 48px; }}
  .wrap {{ max-width: 560px; margin: 0 auto; text-align: center; }}
  .kicker {{ color: #d9b64a; letter-spacing: .35em; font-size: 12px; margin-bottom: 8px; }}
  .lead {{ font-size: 15px; color: #cfc4ee; }}
  .tn {{ font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 37px; font-weight: 700; color: #ffd977; margin: 6px 0 16px; }}
  img {{ width: 100%; border-radius: 14px; border: 1px solid rgba(217,182,74,.5); }}
  .reading {{ text-align: left; font-size: 15.5px; margin: 18px 0; }}
  .sec {{ text-align: left; margin: 14px 0; }}
  .sec-label {{ color: #d9b64a; font-size: 13.5px; margin-bottom: 6px; }}
  .chips span {{ display: inline-block; border: 1px solid rgba(217,182,74,.55); border-radius: 999px; padding: 3px 12px; margin: 0 6px 6px 0; font-size: 14px; }}
  .lucky-name {{ font-size: 20px; font-weight: 700; color: #ffd977; }}
  .lucky-reason {{ font-size: 14px; color: #cfc4ee; }}
  .cta {{ display: block; margin: 28px 0 10px; background: #efeafd; color: #241243; font-weight: 700; text-decoration: none; padding: 15px; border-radius: 12px; font-size: 16.5px; }}
  footer {{ color: #8d81b8; font-size: 12px; margin-top: 26px; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="kicker">妖怪占い</div>
  <div class="lead">{m}月{d}日生まれのあなたは…</div>
  <div class="tn">{tn}</div>
  <img src="../img/day{dz}.webp" alt="{yokai}のイラスト">
  <p class="reading">{reading}</p>
  <div class="sec"><div class="sec-label">向いている職業</div><div class="chips">{job_chips}</div></div>
  <div class="sec"><div class="sec-label">ラッキーアイテム</div><div class="lucky-name">{li}</div><div class="lucky-reason">{lr}</div></div>
  <a class="cta" href="../index.html">あなたも占う</a>
  <footer>© らりるれろ</footer>
</div>
</body>
</html>
"""
count = 0
for mk, mm in data['months'].items():
    for dk, dd in data['days'].items():
        m, d = int(mk), int(dk)
        if d > dim[m-1]:
            continue
        tn = mm['modifier'] + dd['yokai']
        mtJ = mm['traits'].replace('・', '、')
        dtJ = dd['traits'].replace('・', '、')
        reading = (f"{m}月生まれの色づけは、{mtJ}。表ににじむ雰囲気や人との関わり方は、この月の色で決まります。"
                   f"そして核にあるのは、{dtJ}。生まれた日で決まる、変わりにくいあなたの本質です。"
                   f"月の色と日の核が重なって生まれるのが、「{tn}」というタイプです。")
        job_chips = ''.join(f"<span>{j}</span>" for j in dd['jobs'])
        page = page_tpl.format(tn=tn, m=m, d=d, jobs='、'.join(dd['jobs']),
                               li=dd['lucky_item'], lr=dd['lucky_reason'],
                               url=BASE_URL + f"r/{m}-{d}.html",
                               img_abs=BASE_URL + f"img/day{dk.zfill(2)}.webp",
                               dz=dk.zfill(2), yokai=dd['yokai'],
                               reading=reading, job_chips=job_chips)
        (rdir / f"{m}-{d}.html").write_text(page, encoding='utf-8')
        count += 1
print('result pages:', count)
