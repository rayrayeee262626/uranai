import json, pathlib
from html import escape as hesc
BASE = pathlib.Path('/home/hatch/workspace')
src = json.load(open(BASE / 'uranai-project/traits-v1.json'))
names = json.load(open(BASE / 'uranai-project/type-names.json'))

# ---- affiliate slots (収益化の受け皿) ----
# affiliate.json の services に有効なURLがある場合のみセクションを表示する。
try:
    aff_cfg = json.load(open(BASE / 'uranai-site/affiliate.json'))
except Exception:
    aff_cfg = {}
aff_services = [s for s in aff_cfg.get('services', [])
                if isinstance(s, dict) and str(s.get('url', '')).strip().startswith('http')]

def build_aff_block():
    if not aff_services:
        return ''
    btns = ''
    for s in aff_services:
        name = hesc(str(s.get('name', '')), quote=True)
        label = hesc(str(s.get('label', '')), quote=True)
        url = hesc(str(s.get('url', '')).strip(), quote=True)
        lab = f'<span class="aff-label">{label}</span>' if label else ''
        btns += f'<a class="aff-btn" href="{url}" target="_blank" rel="nofollow sponsored noopener">{name}{lab}</a>'
    return ('<div class="sec aff-sec">'
            '<div class="sec-label">さらに占いたい方はこちら</div>'
            '<p class="aff-intro">妖怪占いはここまで。もっと深く知りたい方は、プロの占い師に聞くこともできます。</p>'
            + btns +
            '<p class="aff-note">※このセクションは広告（アフィリエイトリンク）を含みます</p>'
            '</div>')

AFF = build_aff_block()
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

CSS = r'''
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
  .aff-sec { margin-top: 22px; border-top: 1px solid rgba(217,182,74,.3); padding-top: 18px; }
  .aff-intro { font-size: 14px; color: #c9bfe8; margin-bottom: 12px; }
  .aff-btn { display: block; text-align: center; margin-bottom: 10px; padding: 13px; background: linear-gradient(180deg, #ecd27a, #c39a2e); color: #241a04; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 15.5px; box-shadow: 0 4px 14px rgba(217,182,74,.3); }
  .aff-label { display: block; font-size: 12.5px; font-weight: 600; opacity: .75; margin-top: 2px; }
  .aff-note { font-size: 11.5px; color: #8f83b3; margin-top: 4px; }
  .daily-date { text-align: center; font-size: 13px; color: #c9bfe8; }
  .daily-fortune { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 46px; font-weight: 700; text-align: center; color: #ffd977; letter-spacing: .18em; margin: 2px 0 6px; text-shadow: 0 0 22px rgba(217,182,74,.45); }
  .daily-word { font-size: 14.5px; color: #efeafd; text-align: center; margin-bottom: 10px; }
  .star-row { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 10px; padding: 8px 0; border-top: 1px dashed rgba(170,140,255,.25); }
  .star-label { font-size: 13px; letter-spacing: .12em; color: #d9b64a; width: 52px; flex: none; }
  .stars { color: #ffd977; font-size: 16px; letter-spacing: .08em; flex: none; }
  .star-comment { font-size: 13.5px; color: #cfc4ee; flex: 1; min-width: 170px; }
  .daily-sub { margin-top: 15px; }
  .action-text { font-size: 16.5px; font-weight: 600; color: #f0dfa0; }
  .guardian-main { text-align: center; }
  .guardian-main .g-name { font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 32px; font-weight: 700; color: #ffd977; letter-spacing: .06em; margin: 4px 0 10px; text-shadow: 0 0 24px rgba(217,182,74,.4); }
  .guardian-main img { display: block; width: 100%; max-width: 300px; margin: 0 auto; border-radius: 14px; border: 1px solid rgba(217,182,74,.5); box-shadow: 0 8px 30px rgba(0,0,0,.5); }
  .guardian-note { font-size: 13px; color: #cfc4ee; text-align: center; margin-top: 10px; }
  .diag-banner { display: block; margin-top: 24px; border: 1px solid rgba(217,182,74,.55); border-radius: 14px; padding: 20px 16px; text-decoration: none; background: rgba(150,110,255,.10); text-align: center; box-shadow: inset 0 0 40px rgba(120,80,220,.10); }
  .diag-banner .db-lead { display: block; font-size: 15.5px; font-weight: 600; color: #efeafd; }
  .diag-banner .db-cta { display: block; margin-top: 6px; font-family: "Hiragino Mincho ProN", "Yu Mincho", serif; font-size: 20px; font-weight: 700; color: #ffd977; letter-spacing: .08em; }
  .back-link { display: inline-block; margin-bottom: 20px; color: #d9b64a; text-decoration: none; font-size: 14px; letter-spacing: .08em; }
'''

MOON_SVG = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none"><path d="M20.6 14.5A8.8 8.8 0 1 1 9.5 3.4a7.2 7.2 0 1 0 11.1 11.1Z" fill="#d9b64a"/></svg>'

# ================= index.html : 今日の運勢（メイン） =================
index_html = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>妖怪占い｜今日の運勢と守り妖怪</title>
<meta name="description" content="生まれた月と日を入れるだけ、今日の運勢と守り妖怪が分かります。毎日チェックできる妖怪占い。">
<meta property="og:title" content="妖怪占い｜今日の運勢と守り妖怪">
<meta property="og:description" content="生まれた月と日を入れるだけ、今日の運勢と守り妖怪が分かります。毎日チェックできる妖怪占い。">
<meta property="og:type" content="website">
<meta property="og:url" content="https://rayrayeee262626.github.io/uranai/">
<meta property="og:image" content="https://rayrayeee262626.github.io/uranai/img/day15.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="妖怪占い｜今日の運勢と守り妖怪">
<meta name="twitter:description" content="生まれた月と日を入れるだけ、今日の運勢と守り妖怪が分かります。毎日チェックできる妖怪占い。">
<meta name="twitter:image" content="https://rayrayeee262626.github.io/uranai/img/day15.webp">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="moon">__MOON__</div>
    <div class="kicker">妖怪占い</div>
    <h1>妖怪占い</h1>
    <p class="sub">〜今日の運勢と、あなたの守り妖怪〜</p>
  </header>
  <div class="panel">
    <div class="inputs">
      <select id="month"></select><span class="unit">月</span>
      <select id="day"></select><span class="unit">日</span>
    </div>
    <button class="go" id="go">今日の運勢を占う</button>
    <div id="result">
      <div class="daily-date" id="dailyDate"></div>
      <div class="sec">
        <div class="sec-label" style="text-align:center;">今日の守り妖怪</div>
        <div class="guardian-main">
          <div class="g-name" id="guardianName"></div>
          <img id="guardianImg" src="" alt="">
        </div>
        <p class="guardian-note">今日一日、そっと見守ってくれる妖怪です。</p>
      </div>
      <div class="sec">
        <div class="sec-label" style="text-align:center;">総合運</div>
        <div class="daily-fortune" id="dailyFortune"></div>
        <p class="daily-word" id="dailyWord"></p>
      </div>
      <div class="star-row"><span class="star-label">恋愛運</span><span class="stars" id="loveStars"></span><span class="star-comment" id="loveComment"></span></div>
      <div class="star-row"><span class="star-label">仕事運</span><span class="stars" id="workStars"></span><span class="star-comment" id="workComment"></span></div>
      <div class="star-row"><span class="star-label">金運</span><span class="stars" id="moneyStars"></span><span class="star-comment" id="moneyComment"></span></div>
      <div class="daily-sub">
        <div class="sec-label">今日のラッキーアクション</div>
        <div class="action-text" id="luckyAction"></div>
      </div>
      <a class="share" id="dailyShare" href="#" target="_blank" rel="noopener">今日の運勢をXにポストする</a>
      __AFF__
    </div>
    <a class="diag-banner" id="diagBanner" href="diagnosis.html">
      <span class="db-lead" id="diagLead">生まれた月日で、あなたは何の妖怪？</span>
      <span class="db-cta">→ 詳しく見る</span>
    </a>
  </div>
  <footer>この占いは、複数の誕生日占いの記述傾向を統計的に集計し、独自に組み立てたものです。<br>© らりるれろ</footer>
</div>
<script>
const DATA = __DATA__;
const FORTUNES = ['大吉','大吉','中吉','中吉','中吉','小吉','小吉','吉','吉','末吉'];
const STAR_TABLE = [3,4,4,5,3,4,5,2,4,5];
const DAILY_WORDS = [
  'ゆっくり深呼吸して始めるのが吉。焦らなくても、物事はちゃんと進んでいく日です。',
  '小さな親切が、思わぬ形で返ってくるかも。笑顔を少し多めに過ごしてみて。',
  '気になっていたことに手をつけるなら今日。最初の一歩が軽い日です。',
  '人との何気ない会話の中に、ヒントが隠れていそう。よく聞くのがコツ。',
  '無理に頑張るより、整える日。身の回りを整えると、気持ちも整います。',
  '好きなものに触れる時間が運を呼びます。寄り道も悪くない日。',
  '言いかけた言葉は、今日は一度飲み込むと吉。穏やかさが味方します。',
  '新しいことを1つだけ試すと、流れが変わるかも。小さな挑戦の日。',
  '誰かの役に立つ場面がありそう。頼まれたら笑顔で引き受けてみて。',
  '午前中の直感が冴える日。大事な判断は、早めの時間がおすすめです。',
  '懐かしい人や場所に縁があるかも。思い出がそっと力をくれる日です。',
  '頑張りすぎには注意。休むことも、今日の大事な仕事です。',
  '言葉にして伝えることで、誤解がほどける日。素直さが鍵になります。',
  '偶然の出会いや発見がありそう。いつもと違う道を選んでみて。',
  '今日蒔いた小さな種が、後で大きく育つかも。丁寧に過ごしたい日です。'
];
const LOVE_COMMENTS = [
  '素直な一言が距離を縮めてくれそう。照れずに伝えてみて。',
  '相手の話を最後まで聞くことが、今日のモテ行動かも。',
  '懐かしい人との再会や連絡に、ちょっとしたときめきの予感。',
  '無理に盛り上げなくて大丈夫。穏やかな時間が心地いい日。',
  '好きな人とは共通の話題で盛り上がれそう。趣味の話が吉。',
  '少しだけおしゃれを意識すると、視線を集めるかも。',
  '不安な気持ちは深呼吸でリセット。信じる心が運を呼びます。',
  'さりげない気遣いが相手の心に残る日。小さな親切をどうぞ。',
  '今日は聞き役に回ると好印象。相手のペースを大切に。',
  '自分磨きに時間を使うと、魅力が増して見えるかも。'
];
const WORK_COMMENTS = [
  '段取りを先に決めると、驚くほどスムーズに進む日。',
  '確認をひとつ増やすだけで、うっかりを防げるかも。丁寧さが吉。',
  '頼まれごとは早めに返すと、信頼が積み上がる日です。',
  'アイデアが浮かびやすい日。メモに残すのを忘れずに。',
  '苦手な作業は午前中に片付けると、午後が楽になります。',
  '周りへの声かけが、場の空気を良くしてくれそう。',
  '焦って結論を出さず、一晩置く判断が正解かも。',
  '小さな改善の積み重ねが、評価につながる日。コツコツと。',
  '新しい道具ややり方を試すと、効率が上がる予感。',
  '感謝を言葉にすると、仕事運がぐっと上向くかも。'
];
const MONEY_COMMENTS = [
  '衝動買いは一呼吸おいてから。本当に欲しいものだけを。',
  '小さな節約が気持ちを整えてくれる日。お財布の整理も吉。',
  '思いがけないところで、ささやかな得があるかも。',
  'お金より時間への投資が実りやすい日。学びに使うのもおすすめ。',
  '買い物の前にリストを作ると、無駄遣いを防げそうです。',
  '誰かへの小さな贈り物が、巡り巡って福を呼ぶかも。',
  'セールや特典は要チェック。ただし、必要なものだけ。',
  '財布の中を整えると、金運の流れも整うと言われます。',
  '今日は大きな買い物より情報収集の日。比較検討が吉。',
  '感謝してお金を使うと、気持ちよく循環しそうな日。'
];
const LUCKY_ACTIONS = [
  '朝、窓を開けて深呼吸する',
  '机の上を5分だけ片付ける',
  '温かい飲み物をゆっくり飲む',
  '誰かに「ありがとう」と言う',
  'いつもと違う道を歩いてみる',
  '好きな音楽を1曲じっくり聴く',
  'メモに今日の目標を1つ書く',
  '靴を磨く・揃える',
  '緑のある場所に立ち寄る',
  'スマホを置いて空を眺める',
  '読みかけの本を1ページ読む',
  '部屋の空気を入れ替える',
  'お気に入りの服や小物を身につける',
  '早めにお風呂に入って温まる',
  '寝る前に、今日良かったことを1つ思い出す'
];
function mixHash(n) {
  let x = n >>> 0;
  x = Math.imul(x ^ (x >>> 16), 0x45d9f3b);
  x = Math.imul(x ^ (x >>> 16), 0x45d9f3b);
  return (x ^ (x >>> 16)) >>> 0;
}
function pick(seed, salt, len) { return mixHash(seed + salt * 7919) % len; }
const mSel = document.getElementById('month'), dSel = document.getElementById('day');
for (let m = 1; m <= 12; m++) mSel.add(new Option(m, m));
function fillDays() {
  const m = +mSel.value, max = [31,29,31,30,31,30,31,31,30,31,30,31][m-1], cur = +dSel.value || 1;
  dSel.innerHTML = '';
  for (let d = 1; d <= max; d++) dSel.add(new Option(d, d));
  dSel.value = Math.min(cur, max);
}
let birthdayKnown = false;
function updateBanner() {
  if (!birthdayKnown) return;
  const m = mSel.value, d = dSel.value;
  document.getElementById('diagLead').textContent = m + '月' + d + '日生まれのあなたは、何の妖怪？';
  document.getElementById('diagBanner').href = 'diagnosis.html?m=' + m + '&d=' + d;
}
mSel.addEventListener('change', () => { fillDays(); updateBanner(); });
fillDays();
try {
  const saved = JSON.parse(localStorage.getItem('yokai-birthday') || 'null');
  if (saved && +saved.m >= 1 && +saved.m <= 12) {
    mSel.value = saved.m; fillDays();
    if (+saved.d >= 1 && +saved.d <= dSel.options.length) dSel.value = saved.d;
    birthdayKnown = true; updateBanner();
  }
} catch (e) {}
dSel.addEventListener('change', updateBanner);
document.getElementById('go').addEventListener('click', () => {
  const m = mSel.value, d = dSel.value;
  birthdayKnown = true; updateBanner();
  try { localStorage.setItem('yokai-birthday', JSON.stringify({ m: +m, d: +d })); } catch (e) {}
  const now = new Date();
  const ymd = now.getFullYear() * 10000 + (now.getMonth() + 1) * 100 + now.getDate();
  const seed = ymd * 31 + (+m) * 100 + (+d);
  const fortune = FORTUNES[pick(seed, 1, FORTUNES.length)];
  document.getElementById('dailyDate').textContent = now.getFullYear() + '年' + (now.getMonth() + 1) + '月' + now.getDate() + '日の運勢';
  const gDay = pick(seed, 10, 31) + 1;
  const gName = DATA.days[gDay].yokai;
  const gImg = document.getElementById('guardianImg');
  gImg.src = 'img/day' + String(gDay).padStart(2, '0') + '.webp';
  gImg.alt = gName + 'のイラスト';
  document.getElementById('guardianName').textContent = gName;
  document.getElementById('dailyFortune').textContent = fortune;
  document.getElementById('dailyWord').textContent = DAILY_WORDS[pick(seed, 2, DAILY_WORDS.length)];
  const starStr = n => '★'.repeat(n) + '☆'.repeat(5 - n);
  document.getElementById('loveStars').textContent = starStr(STAR_TABLE[pick(seed, 3, STAR_TABLE.length)]);
  document.getElementById('workStars').textContent = starStr(STAR_TABLE[pick(seed, 4, STAR_TABLE.length)]);
  document.getElementById('moneyStars').textContent = starStr(STAR_TABLE[pick(seed, 5, STAR_TABLE.length)]);
  document.getElementById('loveComment').textContent = LOVE_COMMENTS[pick(seed, 6, LOVE_COMMENTS.length)];
  document.getElementById('workComment').textContent = WORK_COMMENTS[pick(seed, 7, WORK_COMMENTS.length)];
  document.getElementById('moneyComment').textContent = MONEY_COMMENTS[pick(seed, 8, MONEY_COMMENTS.length)];
  document.getElementById('luckyAction').textContent = LUCKY_ACTIONS[pick(seed, 9, LUCKY_ACTIONS.length)];
  const dText = '今日の運勢は' + fortune + 'でした。守り妖怪は' + gName + '。 #妖怪占い';
  document.getElementById('dailyShare').href = 'https://x.com/intent/post?text=' + encodeURIComponent(dText) + '&url=' + encodeURIComponent('https://rayrayeee262626.github.io/uranai/r/' + m + '-' + d + '.html');
  const r = document.getElementById('result'); r.style.display = 'block';
  r.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
});
</script>
</body>
</html>
'''

# ================= diagnosis.html : 妖怪タイプ診断 =================
diag_html = r'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>妖怪タイプ診断｜妖怪占い</title>
<meta name="description" content="生まれた月と日を入れるだけ、372通りの妖怪タイプからあなたの正体が出ます。あなたは一体、何の妖怪？">
<meta property="og:title" content="妖怪タイプ診断｜妖怪占い">
<meta property="og:description" content="生まれた月と日を入れるだけ、372通りの妖怪タイプからあなたの正体が出ます。あなたは一体、何の妖怪？">
<meta property="og:type" content="website">
<meta property="og:url" content="https://rayrayeee262626.github.io/uranai/diagnosis.html">
<meta property="og:image" content="https://rayrayeee262626.github.io/uranai/img/day15.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="妖怪タイプ診断｜妖怪占い">
<meta name="twitter:description" content="生まれた月と日を入れるだけ、372通りの妖怪タイプからあなたの正体が出ます。あなたは一体、何の妖怪？">
<meta name="twitter:image" content="https://rayrayeee262626.github.io/uranai/img/day15.webp">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">
  <a class="back-link" href="index.html">← 今日の運勢へ戻る</a>
  <header>
    <div class="moon">__MOON__</div>
    <div class="kicker">妖怪占い</div>
    <h1>妖怪タイプ診断</h1>
    <p class="sub">〜あなたは一体、何の妖怪？〜</p>
  </header>
  <div class="panel">
    <div class="inputs">
      <select id="month"></select><span class="unit">月</span>
      <select id="day"></select><span class="unit">日</span>
    </div>
    <button class="go" id="go">診断する</button>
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
function diagnose() {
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
  try { localStorage.setItem('yokai-birthday', JSON.stringify({ m: +m, d: +d })); } catch (e) {}
  const text = m + '月' + d + '日生まれの私は「' + typeName + '」でした。あなたは何タイプ？ #妖怪占い';
  document.getElementById('share').href = 'https://x.com/intent/post?text=' + encodeURIComponent(text) + '&url=' + encodeURIComponent('https://rayrayeee262626.github.io/uranai/r/' + m + '-' + d + '.html');
  const r = document.getElementById('result'); r.style.display = 'block';
}
document.getElementById('go').addEventListener('click', () => {
  diagnose();
  document.getElementById('result').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
});
(function initFromBirthday() {
  let bm = null, bd = null;
  try {
    const q = new URLSearchParams(location.search);
    if (q.get('m')) { bm = +q.get('m'); bd = +q.get('d'); }
  } catch (e) {}
  if (!(bm >= 1 && bm <= 12)) {
    try {
      const saved = JSON.parse(localStorage.getItem('yokai-birthday') || 'null');
      if (saved && +saved.m >= 1 && +saved.m <= 12) { bm = +saved.m; bd = +saved.d; }
    } catch (e) {}
  }
  if (bm >= 1 && bm <= 12) {
    mSel.value = bm; fillDays();
    if (bd >= 1 && bd <= dSel.options.length) dSel.value = bd;
    diagnose();
  }
})();
</script>
</body>
</html>
'''

data_json = json.dumps(data, ensure_ascii=False)
out = (index_html.replace('__CSS__', CSS).replace('__MOON__', MOON_SVG)
       .replace('__DATA__', data_json).replace('__AFF__', AFF))
path = BASE / 'uranai-site/index.html'
path.write_text(out, encoding='utf-8')
print('written', path, len(out))

diag_out = (diag_html.replace('__CSS__', CSS).replace('__MOON__', MOON_SVG)
            .replace('__DATA__', data_json))
dpath = BASE / 'uranai-site/diagnosis.html'
dpath.write_text(diag_out, encoding='utf-8')
print('written', dpath, len(diag_out))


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
  .aff-sec {{ margin-top: 22px; border-top: 1px solid rgba(217,182,74,.3); padding-top: 16px; }}
  .aff-intro {{ font-size: 14px; color: #cfc4ee; margin-bottom: 12px; }}
  .aff-btn {{ display: block; text-align: center; margin-bottom: 10px; padding: 13px; background: linear-gradient(180deg, #ecd27a, #c39a2e); color: #241a04; border-radius: 10px; text-decoration: none; font-weight: 700; font-size: 15.5px; }}
  .aff-label {{ display: block; font-size: 12.5px; font-weight: 600; opacity: .75; margin-top: 2px; }}
  .aff-note {{ font-size: 11.5px; color: #8d81b8; margin-top: 4px; }}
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
  {aff}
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
                               reading=reading, job_chips=job_chips, aff=AFF)
        (rdir / f"{m}-{d}.html").write_text(page, encoding='utf-8')
        count += 1
print('result pages:', count)
