import json, pathlib
src = json.load(open('/home/hatch/workspace/uranai-project/traits-v1.json'))
days, months = src['days'], src['months']
for k in ('31',):
    print('DAY', k, days[k]['status'], days[k]['traits'])
for k in ('9','12'):
    print('MONTH', k, months[k]['status'], months[k]['traits'])
def clean(t):
    t = t.replace('（データ不足）', '').replace('（暫定）', '').replace('（弱い）', '').replace('の兆しのみ', '')
    return t.strip('・') or 'バランス感覚'
data = {'days': {k: clean(v['traits']) for k, v in days.items()},
        'months': {k: clean(v['traits']) for k, v in months.items()}}
print('M9:', data['months']['9'], '| M12:', data['months']['12'], '| D31:', data['days']['31'])
html = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>誕生日占い｜生まれた「日」と「月」でわかる、あなたの核</title>
<meta name="description" content="生まれた日が性格の核、生まれた月がその色づけ。複数の誕生日占いの傾向を集計して作った、372通りの独自占い。月と日を入れるだけ。">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif; background: #f7f3ea; color: #26221a; line-height: 1.7; }
  .wrap { max-width: 560px; margin: 0 auto; padding: 32px 18px 56px; }
  header { text-align: center; margin-bottom: 28px; }
  .kicker { font-size: 12px; letter-spacing: .25em; color: #8a6d2f; margin-bottom: 8px; }
  h1 { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 30px; font-weight: 700; color: #1d2a4a; }
  .sub { margin-top: 10px; font-size: 14px; color: #5c5546; }
  .panel { background: #fff; border: 1px solid #e3dac6; border-radius: 14px; padding: 22px 18px; box-shadow: 0 2px 10px rgba(60,50,20,.06); }
  .inputs { display: flex; gap: 10px; justify-content: center; align-items: center; }
  select { font-size: 20px; padding: 10px 8px; border: 1.5px solid #c9bfa5; border-radius: 10px; background: #fffdf7; color: #26221a; }
  .unit { font-size: 15px; color: #5c5546; }
  button.go { display: block; width: 100%; margin-top: 18px; padding: 14px; font-size: 18px; font-weight: 700; color: #fff; background: #1d2a4a; border: none; border-radius: 10px; cursor: pointer; }
  button.go:active { opacity: .85; }
  #result { display: none; margin-top: 22px; }
  .r-title { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 22px; color: #1d2a4a; text-align: center; margin-bottom: 14px; }
  .sec { margin-top: 14px; }
  .sec-label { font-size: 12px; letter-spacing: .15em; color: #8a6d2f; margin-bottom: 6px; }
  .chips { display: flex; flex-wrap: wrap; gap: 6px; }
  .chip { background: #eef0f6; color: #1d2a4a; border-radius: 999px; padding: 4px 12px; font-size: 14px; font-weight: 600; }
  .chip.m { background: #f6efe0; color: #7a5c14; }
  .sec p { font-size: 15px; margin-top: 8px; }
  .share { display: block; text-align: center; margin-top: 20px; padding: 12px; background: #000; color: #fff; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 15px; }
  footer { margin-top: 30px; font-size: 12px; color: #8b8474; text-align: center; }
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="kicker">誕生日占い</div>
    <h1>生まれた日が、あなたの核。</h1>
    <p class="sub">生まれた「日」が性格の核、「月」がその色づけ。<br>月と日を入れるだけで、372通りからあなたのタイプが出ます。</p>
  </header>
  <div class="panel">
    <div class="inputs">
      <select id="month"></select><span class="unit">月</span>
      <select id="day"></select><span class="unit">日</span>
    </div>
    <button class="go" id="go">占う</button>
    <div id="result">
      <div class="r-title" id="rTitle"></div>
      <div class="sec">
        <div class="sec-label">あなたの核（生まれた日）</div>
        <div class="chips" id="dayChips"></div>
        <p id="dayText"></p>
      </div>
      <div class="sec">
        <div class="sec-label">色づけ（生まれた月）</div>
        <div class="chips" id="monthChips"></div>
        <p id="monthText"></p>
      </div>
      <a class="share" id="share" href="#" target="_blank" rel="noopener">結果をXでシェア</a>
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
  const dt = DATA.days[d], mt = DATA.months[m];
  document.getElementById('rTitle').textContent = m + '月' + d + '日生まれのあなた';
  chips(document.getElementById('dayChips'), dt);
  document.getElementById('dayText').textContent = 'あなたの核は「' + dt.replace(/・/g, '、') + '」。これは生まれた日で決まる、変わりにくい部分です。';
  chips(document.getElementById('monthChips'), mt, 'm');
  document.getElementById('monthText').textContent = m + '月生まれの色づけとして「' + mt.replace(/・/g, '、') + '」が加わります。';
  const text = m + '月' + d + '日生まれの私の核は「' + dt + '」でした。 #誕生日占い';
  document.getElementById('share').href = 'https://x.com/intent/post?text=' + encodeURIComponent(text) + '&url=' + encodeURIComponent(location.href);
  const r = document.getElementById('result'); r.style.display = 'block';
  r.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
});
</script>
</body>
</html>
'''
out = html.replace('__DATA__', json.dumps(data, ensure_ascii=False))
pathlib.Path('/home/hatch/workspace/uranai-site/index.html').write_text(out, encoding='utf-8')
print('written', len(out))
