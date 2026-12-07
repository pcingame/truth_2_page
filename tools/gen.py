import os, html, json
BASE='https://truth-2-page.vercel.app/'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ISSUES='https://github.com/pcingame/truth_2_page/issues'
MAIL='phuongtdoan2008@gmail.com'
UPDATED={'vi':'4 tháng 12, 2026','en':'December 4, 2026'}
T={
'vi':dict(lang='vi',home='Trang chủ',support='Hỗ trợ',privacy='Quyền riêng tư',terms='Điều khoản',other='EN',otherlabel='English',
 name='Sự Thật Thứ 2',
 foot='© 2026 Sự Thật Thứ 2. Mọi nhân vật và sự kiện trong game đều hư cấu. “App Store” và “iPhone” là nhãn hiệu của Apple Inc.',
 updated='Cập nhật lần cuối'),
'en':dict(lang='en',home='Home',support='Support',privacy='Privacy',terms='Terms',other='VI',otherlabel='Tiếng Việt',
 name='The Second Truth',
 foot='© 2026 Sự Thật Thứ 2 (The Second Truth). All characters and events in the game are fictional. “App Store” and “iPhone” are trademarks of Apple Inc.',
 updated='Last updated'),
}
JS='''(function(d){d.documentElement.classList.add('js');var h=d.querySelector('header.top'),
els=d.querySelectorAll('.card,.shots figure,.paper,main h2,.steps li,.cast figure,.tier,.try');
els.forEach(function(e){e.classList.add('rv')});
if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')})}else{
var o=new IntersectionObserver(function(a){a.forEach(function(x){if(x.isIntersecting){var e=x.target,i=[].indexOf.call(e.parentNode.children,e);e.style.transitionDelay=Math.min(i,4)*70+'ms';e.classList.add('in');o.unobserve(e)}})},{threshold:.12});
els.forEach(function(e){o.observe(e)})}
addEventListener('scroll',function(){h.classList.toggle('scrolled',scrollY>8)},{passive:true});
var hero=d.querySelector('.hero');if(hero){var l=d.createElement('div');l.className='light';hero.appendChild(l);
hero.addEventListener('pointermove',function(e){var r=hero.getBoundingClientRect();l.style.setProperty('--mx',e.clientX-r.left+'px');l.style.setProperty('--my',e.clientY-r.top+'px')})}
})(document);
'''
CSS='''
:root{--bg:#10151a;--surface:#1b242a;--elev:#29343a;--amber:#d4b47d;--paper:#e1d5ba;--ink:#f1f0ec;--muted:#9aa3af;--line:#344047}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;overflow-x:hidden;overflow-wrap:break-word;background:var(--bg);color:var(--ink);font:16px/1.75 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:var(--amber)}a:hover{color:var(--paper)}
.wrap{max-width:980px;margin:0 auto;padding:0 22px}
header.top{position:sticky;top:0;z-index:5;background:rgba(16,21,26,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:18px;min-height:58px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:.22em;font-size:14px;color:var(--ink);text-decoration:none;text-transform:uppercase}
nav{display:flex;gap:16px;margin-left:auto;flex-wrap:wrap;align-items:center}
nav a{color:var(--muted);text-decoration:none;font-size:14px}nav a:hover,nav a[aria-current]{color:var(--amber)}
nav .lang{border:1px solid var(--line);border-radius:3px;padding:4px 12px;font-size:12px;letter-spacing:.08em}
.hero{position:relative;overflow:hidden;min-height:520px;display:flex;align-items:flex-end;background:#0b0f12}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(16,21,26,0) 20%,rgba(16,21,26,.85) 75%,#10151a)}
.hero .wrap{position:relative;z-index:1;padding-bottom:42px;padding-top:120px}
.eyebrow{color:var(--amber);font-size:12px;letter-spacing:.2em;font-weight:700;text-transform:uppercase;margin:0 0 10px}
h1{font-size:clamp(34px,6vw,58px);line-height:1.12;margin:0 0 14px}
h2{font-size:26px;margin:46px 0 14px;line-height:1.3}h3{font-size:18px;margin:26px 0 6px}
.lead{font-size:19px;color:var(--paper);max-width:640px;margin:0 0 22px}
.btn{display:inline-block;background:var(--amber);color:#10151a;font-weight:800;padding:12px 22px;border-radius:6px;text-decoration:none;border:2px solid var(--amber);box-shadow:0 4px 0 rgba(0,0,0,.6)}
.btn.ghost{background:transparent;color:var(--amber);box-shadow:none}
.soon{display:inline-block;border:1px dashed var(--amber);color:var(--amber);padding:11px 18px;border-radius:6px;font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr));gap:16px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:20px}
.card h3{margin-top:0;color:var(--amber)}
.paper{background:var(--paper);color:#342e25;border-radius:6px;padding:18px 20px;transform:rotate(-.4deg);box-shadow:0 8px 24px rgba(0,0,0,.4)}
.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px;margin-top:10px}
.shots img{width:100%;height:auto;border-radius:10px;border:1px solid var(--line);display:block}
.shots figcaption{color:var(--muted);font-size:13px;margin-top:6px}.shots figure{margin:0}
main.doc{padding:34px 0 20px}main.doc h1{font-size:clamp(30px,5vw,42px)}
.doc p,.doc li{color:#d6d9de}.doc li{margin:5px 0}.muted{color:var(--muted);font-size:14px}
table{width:100%;border-collapse:collapse;margin:12px 0;display:block;overflow-x:auto}th,td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top;font-size:15px}th{background:var(--surface)}
details{background:var(--surface);border:1px solid var(--line);border-radius:10px;margin:10px 0;padding:4px 16px}
summary{cursor:pointer;padding:12px 0;font-weight:700}
footer{margin-top:60px;border-top:1px solid var(--line);padding:26px 0;color:var(--muted);font-size:13px}
footer .links{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:10px}
@media(max-width:560px){nav{margin-left:0}.hero{min-height:460px}}
.hero img{transform:scale(1.08);animation:kb 22s ease-in-out infinite alternate}
@keyframes kb{to{transform:scale(1.18) translate(-1.5%,-1%)}}
.hero .light{position:absolute;inset:0;z-index:1;pointer-events:none;background:radial-gradient(circle 230px at var(--mx,70%) var(--my,35%),rgba(212,180,125,.22),transparent 70%);transition:background .08s}
.hero .wrap>*{opacity:0;transform:translateY(18px);animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}
.hero .wrap>:nth-child(2){animation-delay:.12s}.hero .wrap>:nth-child(3){animation-delay:.24s}.hero .wrap>:nth-child(4){animation-delay:.36s}
@keyframes up{to{opacity:1;transform:none}}
.hero .wrap>:nth-child(5){animation-delay:.48s}
.stats{list-style:none;display:flex;flex-wrap:wrap;gap:8px 22px;padding:0;margin:0 0 22px;color:var(--muted);font-size:14px}
.stats b{color:var(--amber);font-size:17px;margin-right:4px}
.actions{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.actions .soon{animation:pulse 2.6s 1.4s ease-in-out infinite}
h2[id]{scroll-margin-top:76px}
.shots{grid-template-columns:repeat(auto-fit,minmax(min(215px,100%),1fr))}
.steps{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:22px;padding:0;margin:18px 0 0}
.steps li{position:relative;display:flex;flex-direction:column}
.phone{border:6px solid #05080a;border-radius:30px;overflow:hidden;background:#05080a;box-shadow:0 0 0 1px var(--line),0 16px 34px rgba(0,0,0,.55);aspect-ratio:560/1218}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.steps .n{position:absolute;top:-10px;left:-8px;width:34px;height:34px;border-radius:50%;background:var(--amber);color:#10151a;font-weight:800;display:grid;place-items:center;box-shadow:0 3px 0 rgba(0,0,0,.6)}
.steps h3{color:var(--amber);margin:16px 0 4px;font-size:17px}.steps p{margin:0;color:#d6d9de;font-size:15px;line-height:1.6}
.cast{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-top:10px}
.cast figure{margin:0}.cast img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:10px;border:1px solid var(--line);display:block}
.cast figcaption{font-size:13px;color:var(--muted);line-height:1.4;margin-top:6px}.cast figcaption b{display:block;color:var(--ink);font-size:15px}
.try{background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--amber);border-radius:10px;padding:20px 24px;max-width:720px}
.try h3{margin:0 0 8px;font-size:24px}.try p{margin:0 0 10px}.try .eyebrow{margin-bottom:6px}
.tiers{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:18px}
.tier{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:20px}
.tier b{display:block;font-size:42px;line-height:1;color:var(--amber)}.tier h3{margin:8px 0 6px}.tier p{margin:0;color:#d6d9de;font-size:15px}
@media(max-width:900px){.steps{grid-template-columns:repeat(2,1fr)}.cast{grid-template-columns:repeat(3,1fr)}}
@media(max-width:700px){.steps{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:16px;padding:12px 4px 10px;margin-right:-16px;scrollbar-width:none}
.steps::-webkit-scrollbar{display:none}.steps li{flex:0 0 62%;scroll-snap-align:start}.tiers{grid-template-columns:1fr}}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--amber);outline-offset:3px;border-radius:4px}

.soon{animation:up .8s .36s forwards,pulse 2.6s 1.4s ease-in-out infinite}
@keyframes pulse{50%{box-shadow:0 0 0 7px rgba(212,180,125,.12)}}
.card{transition:transform .25s,border-color .25s,box-shadow .25s}
.card:hover{transform:translateY(-4px);border-color:var(--amber);box-shadow:0 12px 28px rgba(0,0,0,.4)}
.shots img{transition:transform .35s,filter .35s}.shots figure:hover img{transform:scale(1.03);filter:brightness(1.1)}
.shots figure{overflow:hidden;border-radius:10px}
.btn{transition:transform .12s,box-shadow .12s}.btn:hover{transform:translateY(2px);box-shadow:0 2px 0 rgba(0,0,0,.6);color:#10151a}
details{transition:border-color .2s}details[open],details:hover{border-color:var(--amber)}
summary{list-style:none;display:flex;justify-content:space-between;gap:12px}summary::-webkit-details-marker{display:none}
summary:after{content:"+";color:var(--amber);font-size:22px;line-height:1.3;transition:transform .25s}details[open] summary:after{transform:rotate(45deg)}
header.top{transition:box-shadow .25s}header.top.scrolled{box-shadow:0 6px 18px rgba(0,0,0,.5)}
.js .rv{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
.js .rv.in.card:hover{transform:translateY(-4px)}
@media(max-width:700px){
.wrap{padding:0 16px}h2{font-size:22px;margin-top:36px}.lead{font-size:17px}
header.top .wrap{gap:6px 12px;padding-top:6px;padding-bottom:6px}
nav{width:100%;flex-wrap:nowrap;overflow-x:auto;gap:14px;padding-bottom:4px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
nav::-webkit-scrollbar{display:none}nav a{white-space:nowrap}
.brand{font-size:13px}.hero .light{display:none}.card{padding:16px}
.btn,.soon{display:block;text-align:center}.actions{display:grid}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
.hero .wrap>*,.js .rv{opacity:1!important;transform:none!important}}
'''
def page(lang,slug,title,desc,body,hero=False):
    jsonld=''
    if slug=='index':
        jsonld='<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@type':'VideoGame','name':T[lang]['name'],'description':desc,'genre':['Mystery','Detective'],'inLanguage':['vi','en'],'gamePlatform':'iOS','applicationCategory':'Game','image':BASE+'assets/og.jpg','url':BASE+('en/' if lang=='en' else '')},ensure_ascii=False)+'</script>'
    t=T[lang]; base='' if lang=='vi' else ''
    pre='../' if lang=='en' else ''
    file={'index':'index.html','support':'support.html','privacy':'privacy.html','terms':'terms.html'}
    def nav(s,label):
        cur=' aria-current="page"' if s==slug else ''
        return f'<a href="{file[s]}"{cur}>{label}</a>'
    other_href=('en/' if lang=='vi' else '../')+file[slug]
    h=f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#10151a">
<link rel="alternate" hreflang="{'en' if lang=='vi' else 'vi'}" href="{other_href}">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{pre}assets/icon-180.png">
<link rel="canonical" href="{BASE}{'en/' if lang=='en' else ''}{file[slug]}">
<meta property="og:url" content="{BASE}{'en/' if lang=='en' else ''}{file[slug]}">
<meta property="og:locale" content="{'vi_VN' if lang=='vi' else 'en_US'}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{BASE}assets/og.jpg">
{jsonld}
<link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{file['index']}">Truth II</a>
<nav aria-label="{t['name']}">
{nav('index',t['home'])}{nav('support',t['support'])}{nav('privacy',t['privacy'])}{nav('terms',t['terms'])}
<a class="lang" href="{other_href}" hreflang="{'en' if lang=='vi' else 'vi'}" lang="{'en' if lang=='vi' else 'vi'}">{t['other']}</a>
</nav></div></header>
{body}
<footer><div class="wrap">
<div class="links"><a href="{file['support']}">{t['support']}</a><a href="{file['privacy']}">{t['privacy']}</a><a href="{file['terms']}">{t['terms']}</a><a href="{ISSUES}">GitHub</a></div>
<div>{t['foot']}</div></div></footer>
<script src="{pre}assets/site.js"></script>
</body></html>
'''
    d=ROOT if lang=='vi' else ROOT+'/en'
    os.makedirs(d,exist_ok=True)
    open(f'{d}/{file[slug]}','w').write(h)

# ---------------- VIETNAMESE ----------------

def home(lang):
    vi=lang=='vi'; pre='' if vi else '../'
    L=dict(
     alt_hero='Tiệm ảnh cũ trong đêm mưa, đèn vàng soi lên bàn làm việc' if vi else 'An old photo studio on a rainy night with a warm lamp over the desk',
     eyebrow='Mỗi chi tiết đều có một câu chuyện' if vi else 'Every detail has a story',
     h1='Sự Thật Thứ 2' if vi else 'The Second Truth',
     lead='Game điều tra phá án chơi hoàn toàn offline. Khám phá hiện trường, hỏi nhân chứng, nối các manh mối và vạch trần lời khai dối. Đừng tin vào sự thật đầu tiên.' if vi else "An offline detective game. Explore the scene, question witnesses, connect clues and break false statements. Don't trust the first truth.",
     stats=[('43','vụ án'),('Offline','không cần mạng'),('VI · EN','hai ngôn ngữ'),('0','tài khoản')] if vi else [('43','cases'),('Offline','no internet needed'),('VI · EN','two languages'),('0','accounts')],
     b1='Xem hình ảnh' if vi else 'See the game', b2='Cách chơi' if vi else 'How to play',
     soon='Sắp ra mắt trên App Store (iPhone)' if vi else 'Coming soon to the App Store (iPhone)',
     how='Cách phá một vụ án' if vi else 'How to solve a case',
     steps=[('Khám phá hiện trường','Chạm vào từng vật chứng trong ảnh hiện trường, dùng đèn soi để thấy chi tiết ẩn.','explore','Hiện trường nhà ông Thạch với ba nén hương trên bàn thờ'),
            ('Hỏi nhân chứng','Nghe lời khai, rồi hỏi về từng chứng cứ bạn đã thu thập.','interview','Phỏng vấn bà Út, hàng xóm đối diện'),
            ('Suy luận','Chọn chứng cứ trực tiếp, nối manh mối trên bảng dây đỏ, điền bảng suy luận.','deduction','Bảng dây đỏ nối các chứng cứ'),
            ('Đối chất và dựng lại đêm đó','Đưa chứng cứ ra bẻ gãy từng lời khai, rồi sắp xếp hoặc chỉnh đồng hồ cho đúng trình tự sự kiện.','confront','Đối chất với nghi phạm')] if vi else
           [('Explore the scene','Tap every piece of evidence in the scene art and use the lens to reveal hidden detail.','explore','The scene at Mr. Thạch\'s house with three incense sticks on the altar'),
            ('Question the witness','Hear the statement, then ask about each piece of evidence you have collected.','interview','Questioning Mrs. Út, the neighbour across the street'),
            ('Deduce','Pick direct evidence, connect clues on the red-string board, fill in the deduction grid.','deduction','The red-string board linking the evidence'),
            ('Confront and rebuild the night','Break each false claim with evidence, then order the events or set the clock to rebuild what happened.','confront','Confronting the suspect')],
     feat='Điểm nổi bật' if vi else 'Highlights',
     feats=[('43 vụ án','Bối cảnh Việt Nam: tiệm ảnh, chợ đầu mối, nhà thờ họ, văn phòng quỹ hụi… từ nhập môn đến thử thách, kèm loạt vụ liên quan đến tâm linh mà mọi hiện tượng đều có lời giải hợp lý.'),
            ('Chơi offline','Không cần tài khoản, không cần mạng để chơi. Tiến trình lưu ngay trên máy.'),
            ('Công bằng','Mọi đáp án đều có thể suy ra từ chứng cứ. Gợi ý nhiều bước, bạn tự chọn khi nào mở.'),
            ('Nhạc nền','Âm nhạc ambient riêng cho lúc điều tra và lúc đối chất, có công tắc tắt riêng, tôn trọng công tắc im lặng của iPhone.'),
            ('Thư viện gọn gàng','Lọc vụ án theo “Chơi được ngay”, “Chưa khép” hay “Đã khép”; khép hồ sơ xong, game gợi ý vụ tiếp theo.'),
            ('Tiếng Việt và English','Chuyển ngôn ngữ ngay trong game.')] if vi else
           [('43 cases','Set in Vietnam: a photo studio, a wholesale market, a clan hall, a rotating-savings office… from beginner to challenge, plus a run of spiritual-themed cases where every apparent phenomenon has a rational explanation.'),
            ('Plays offline','No account and no internet needed to play. Progress is saved on your device.'),
            ('Fair play','Every answer can be deduced from the evidence. Hints come in steps and you choose when to open them.'),
            ('Background music','Ambient music for investigating and a tenser track for confrontations, with its own switch, and it respects the iPhone silent switch.'),
            ('A tidy library','Filter cases by “Playable now”, “Not closed” or “Closed”; once a file is closed, the game suggests the next case.'),
            ('Vietnamese and English','Switch language inside the game.')],
     cast='Những người bạn sẽ gặp' if vi else 'People you will meet',
     cast_note='Nhân chứng ở một số vụ án. Mỗi người đều có điều muốn nói, hoặc muốn giấu.' if vi else 'Witnesses from some of the cases. Each has something to say, or something to hide.',
     people=[('036','Thầy Sáu','Người dẫn cầu cơ','Master Sáu','Séance leader'),('037','Bà Út','Hàng xóm đối diện','Mrs. Út','Neighbour across the street'),('039','Cô Hoa','Hàng xóm nhà số 14','Ms. Hoa','Neighbour at no. 14'),('040','Cô Tư','Cô đồng','Cô Tư','The medium'),('041','Anh Sơn','Thợ điện','Mr. Sơn','Electrician'),('043','Thợ Lực','Thợ đá khắc bia','Lực','Stonemason')],
     shots='Hình ảnh' if vi else 'Screenshots',
     scenes=[('scene-photo-shop','Hiện trường tiệm ảnh','Hiện trường: tiệm ảnh đêm mưa','Photo studio crime scene','The scene: a photo studio on a rainy night'),
             ('scene-print-shop','Phố Lò Rèn về đêm với cửa sổ có bóng người sau rèm','Bóng người trên rèm','Lò Rèn street at night with a silhouette behind a curtain','The shadow on the curtain'),
             ('scene-market','Khu chợ đầu mối ven sông lúc chạng vạng','Người bị bịt mắt','Riverside wholesale market at dusk','The blindfolded man'),
             ('scene-incense','Phòng thờ gia tiên với ba nén hương cháy dở','Phòng thờ: nén hương cháy dở','Ancestral altar room with three half-burned incense sticks','The altar room: the half-burned incense')],
     try_h='Thử một vụ' if vi else 'Try a case',
     try_eyebrow='VỤ MIỄN PHÍ · 036 · TRUNG BÌNH' if vi else 'FREE CASE · 036 · INTERMEDIATE',
     try_title='Đêm cầu cơ' if vi else 'The Séance Night',
     try_text='Tối rằm, nhà ông Hạnh cầu cơ trong phòng khách tắt đèn. Năm người cùng đặt ngón tay lên một chiếc ly. Ông hỏi “Ai muốn hại tôi?”, chiếc ly trượt viết ra ba chữ M-A-I. Đèn bật lên lúc 21:17 thì ông đã gục. Chiếc ly có thật sự tự di chuyển?' if vi else 'On the full-moon night, Mr. Hạnh holds a séance in his darkened living room. Five people rest a finger on a glass. He asks “Who wants to hurt me?” and the glass slides to spell M-A-I. When the lights come on at 21:17 he has collapsed. Did the glass really move by itself?',
     try_loc='Nhà ông Hạnh · phòng khách' if vi else 'Mr. Hạnh\'s house · living room',
     unlock='Mở khóa vụ án' if vi else 'Unlocking cases',
     tiers=[('7','Miễn phí','Vụ 001–006 và 036. Chơi ngay, không cần xem gì.'),('10','Xem quảng cáo','Vụ 007–015 và 037. Xem 3 quảng cáo ngắn cho mỗi vụ, mở vĩnh viễn.'),('26','Mua một lần','Mở toàn bộ vụ án, không cần xem quảng cáo.')] if vi else
            [('7','Free','Cases 001–006 and 036. Play right away.'),('10','Watch ads','Cases 007–015 and 037. Watch 3 short ads per case to unlock it for good.'),('26','One-time purchase','Unlocks every case, no ads.')],
     paper='Gói “Mở toàn bộ vụ án” là giao dịch <strong>mua một lần</strong>, không phải thuê bao và không tự gia hạn. Quảng cáo chỉ hiện khi bạn tự bấm xem, không bao giờ xen giữa lúc điều tra.' if vi else 'The “Unlock all cases” pack is a <strong>one-time purchase</strong>. It is not a subscription and never renews. Ads only play when you choose to watch one, never in the middle of an investigation.',
     faq='Câu hỏi thường gặp' if vi else 'Frequently asked questions',
     faqs=[('Chơi có tốn tiền không?','7 vụ đầu miễn phí. 10 vụ tiếp theo mở bằng cách xem quảng cáo do bạn chủ động bấm. Muốn mở tất cả thì mua một lần, không thuê bao.'),
           ('Có cần mạng không?','Không. Toàn bộ vụ án nằm trong máy. Chỉ cần mạng khi xem quảng cáo hoặc mua gói.'),
           ('Dữ liệu của tôi lưu ở đâu?','Tiến trình, ghi chú và cài đặt lưu ngay trên máy của bạn. Xem Chính sách quyền riêng tư để biết chi tiết.'),
           ('Các vụ tâm linh có phải chuyện có thật không?','Không. Mọi vụ đều hư cấu và luôn có lời giải hợp lý từ chứng cứ. Game không khẳng định hay phủ nhận niềm tin của ai.')] if vi else
          [('Does it cost anything to play?','The first 7 cases are free. The next 10 unlock by watching ads you choose to watch. To open everything, make a one-time purchase, no subscription.'),
           ('Do I need an internet connection?','No. Every case is stored on your device. You only need a connection to watch an ad or buy the pack.'),
           ('Where is my data stored?','Your progress, notes and settings stay on your device. See the Privacy Policy for details.'),
           ('Are the spiritual cases based on real events?','No. Every case is fiction and always has a rational explanation that follows from the evidence. The game neither affirms nor denies anyone\'s beliefs.')],
     info='Thông tin' if vi else 'Information',
     infot='Dành cho người chơi từ 13 tuổi. Nội dung có vụ án mạng được kể bằng chữ, không có hình ảnh máu me. Xem <a href="privacy.html">Chính sách quyền riêng tư</a>, <a href="terms.html">Điều khoản sử dụng</a> và <a href="support.html">Hỗ trợ</a>.' if vi else 'For players aged 13 and over. Some cases involve a murder told in text, with no graphic imagery. See the <a href="privacy.html">Privacy Policy</a>, <a href="terms.html">Terms of Use</a> and <a href="support.html">Support</a>.')
    e=html.escape
    stats=''.join(f'<li><b>{a}</b> {b}</li>' for a,b in L['stats'])
    steps=''.join(f'<li><div class="phone"><img src="{pre}assets/shots/{lang}_{k}.webp" alt="{e(alt)}" loading="lazy" width="560" height="1218"></div><span class="n">{i+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i,(t,d,k,alt) in enumerate(L['steps']))
    feats=''.join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d in L['feats'])
    cast=''.join(f'<figure><img src="{pre}assets/chars/{n}.webp" alt="{e(nv if vi else ne)}" loading="lazy" width="360" height="450"><figcaption><b>{e(nv if vi else ne)}</b>{e(rv if vi else re_)}</figcaption></figure>' for n,nv,rv,ne,re_ in L['people'])
    shots=''.join(f'<figure><img src="{pre}assets/{f}.webp" alt="{e(av if vi else ae)}" loading="lazy" width="1000" height="667"><figcaption>{e(cv if vi else ce)}</figcaption></figure>' for f,av,cv,ae,ce in L['scenes'])
    tiers=''.join(f'<div class="tier"><b>{n}</b><h3>{e(t)}</h3><p>{e(d)}</p></div>' for n,t,d in L['tiers'])
    faq=''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in L['faqs'])
    return f'''
<section class="hero"><img src="{pre}assets/scene-photo-shop.webp" alt="{e(L['alt_hero'])}" width="1000" height="667">
<div class="wrap"><p class="eyebrow">{e(L['eyebrow'])}</p>
<h1>{e(L['h1'])}</h1>
<p class="lead">{e(L['lead'])}</p>
<ul class="stats">{stats}</ul>
<div class="actions"><a class="btn" href="#screens">{e(L['b1'])}</a><a class="btn ghost" href="#how">{e(L['b2'])}</a><span class="soon">{e(L['soon'])}</span></div></div></section>
<main class="wrap">
<h2 id="how">{e(L['how'])}</h2>
<ol class="steps">{steps}</ol>
<h2>{e(L['feat'])}</h2>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(270px,100%),1fr))">{feats}</div>
<h2>{e(L['cast'])}</h2>
<p class="muted">{e(L['cast_note'])}</p>
<div class="cast">{cast}</div>
<h2 id="screens">{e(L['shots'])}</h2>
<div class="shots">{shots}</div>
<h2>{e(L['try_h'])}</h2>
<div class="try"><p class="eyebrow">{e(L['try_eyebrow'])}</p><h3>{e(L['try_title'])}</h3><p>{e(L['try_text'])}</p><p class="muted">{e(L['try_loc'])}</p></div>
<h2>{e(L['unlock'])}</h2>
<div class="tiers">{tiers}</div>
<div class="paper"><p>{L['paper']}</p></div>
<h2>{e(L['faq'])}</h2>
{faq}
<h2>{e(L['info'])}</h2>
<p>{L['infot']}</p>
</main>
'''

home_vi=home('vi')
page('vi','index','Sự Thật Thứ 2 — Game điều tra phá án offline cho iPhone','Sự Thật Thứ 2: game điều tra phá án offline với 43 vụ án bối cảnh Việt Nam. Khám phá hiện trường, hỏi nhân chứng, nối manh mối và vạch trần lời khai dối.',home_vi)

privacy_vi=f'''<main class="wrap doc">
<p class="eyebrow">Chính sách quyền riêng tư</p>
<h1>Chính sách quyền riêng tư của Sự Thật Thứ 2</h1>
<p class="muted">{UPDATED['vi']}</p>
<p>Sự Thật Thứ 2 (“game”) là game điều tra phá án chơi trên iPhone. Chính sách này nói rõ game lưu gì trên máy bạn và dữ liệu nào có thể do các dịch vụ bên thứ ba xử lý. Chúng tôi không yêu cầu tạo tài khoản. Bảng xếp hạng online là tùy chọn và chỉ hoạt động khi bạn bật.</p>

<h2>1. Tóm tắt</h2>
<ul>
<li>Không có tài khoản, không đăng nhập. Chỉ khi bạn bật bảng xếp hạng online, biệt danh ngẫu nhiên và điểm từng vụ mới được gửi lên máy chủ (xem mục “Bảng xếp hạng online”).</li>
<li>Tiến trình chơi, ghi chú và cài đặt nằm trên thiết bị của bạn.</li>
<li>Quảng cáo thưởng do Google AdMob cung cấp, chỉ chạy khi bạn chủ động bấm xem.</li>
<li>Thanh toán do Apple xử lý. Chúng tôi không nhận thông tin thẻ hay thanh toán của bạn.</li>
<li>Game dành cho người từ 13 tuổi trở lên.</li>
</ul>

<h2>2. Dữ liệu lưu trên thiết bị của bạn</h2>
<p>Game lưu các thông tin sau trong bộ nhớ của ứng dụng: tiến trình từng vụ án (chứng cứ đã thu thập, câu trả lời, ghi chú bạn viết, số gợi ý và lần đoán sai), cài đặt (ngôn ngữ, âm thanh, giảm chuyển động) và quyền mở khóa vụ án (đã mua hay đã xem quảng cáo). Dữ liệu này không được gửi cho chúng tôi và bị xóa khi bạn gỡ game khỏi thiết bị.</p>

<h2>3. Quảng cáo (Google AdMob)</h2>
<p>Một số vụ án có thể mở bằng cách xem quảng cáo thưởng do Google AdMob (Google LLC) cung cấp. Khi bạn bấm xem quảng cáo, Google có thể thu thập và sử dụng các thông tin sau theo chính sách của họ:</p>
<table>
<tr><th>Loại dữ liệu</th><th>Mục đích</th></tr>
<tr><td>Mã định danh thiết bị (mã định danh quảng cáo IDFA khi bạn cho phép theo dõi)</td><td>Hiển thị và đo lường quảng cáo, chống gian lận</td></tr>
<tr><td>Địa chỉ IP, thông tin thiết bị và hệ điều hành</td><td>Phân phối quảng cáo, bảo mật, phân tích</td></tr>
<tr><td>Tương tác với quảng cáo (đã xem, bấm)</td><td>Đo lường hiệu quả quảng cáo, xác nhận bạn đã xem để mở vụ án</td></tr>
</table>
<ul>
<li><strong>Theo dõi (App Tracking Transparency):</strong> trước khi tải quảng cáo, game hiển thị hộp thoại của Apple hỏi bạn có cho phép theo dõi không. Nếu bạn từ chối, game chỉ yêu cầu quảng cáo <em>không cá nhân hóa</em> và bạn vẫn xem quảng cáo, chơi bình thường. Bạn có thể đổi lựa chọn bất cứ lúc nào trong Cài đặt iOS → Quyền riêng tư và bảo mật → Theo dõi.</li>
<li><strong>Đồng ý (Google UMP):</strong> ở những khu vực pháp luật yêu cầu (ví dụ Khu vực Kinh tế châu Âu, Vương quốc Anh), game hiển thị biểu mẫu đồng ý trước khi tải quảng cáo. Nếu bạn không đồng ý, game không tải quảng cáo.</li>
<li>Nội dung quảng cáo được giới hạn ở mức phù hợp từ 13 tuổi (mức T). Game không dành cho trẻ em dưới 13 tuổi.</li>
<li>Cách Google sử dụng dữ liệu: <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a> và <a href="https://policies.google.com/privacy">Chính sách quyền riêng tư của Google</a>.</li>
</ul>

<h2>4. Mua trong ứng dụng</h2>
<p>Gói “Mở toàn bộ vụ án” là giao dịch mua một lần (không tiêu thụ, không phải thuê bao) được xử lý hoàn toàn bởi Apple. Chúng tôi không nhận tên, thẻ hay thông tin thanh toán của bạn. Game chỉ nhận xác nhận giao dịch từ App Store để mở khóa vụ án. Bạn có thể dùng nút “Khôi phục mua hàng” trong game để lấy lại quyền đã mua trên thiết bị khác.</p>

<h2>5. Cảm biến chuyển động</h2>
<p>Game đọc gia tốc kế của thiết bị để đèn soi di chuyển khi bạn nghiêng điện thoại (tính năng phụ, game vẫn chơi được nếu không có cảm biến). Dữ liệu này được xử lý tức thời trên máy, không lưu và không gửi đi. Game không dùng camera, micro, vị trí, danh bạ hay ảnh của bạn.</p>

<h2>6. Chia sẻ</h2>
<p>Khi bạn chọn chia sẻ thẻ kết quả vụ án, game mở bảng chia sẻ của iOS để bạn tự chọn ứng dụng và người nhận. Game không tự chia sẻ gì.</p>

<h2>Bảng xếp hạng online (tùy chọn)</h2>
<p>Tính năng này tắt mặc định. Khi bạn bật trong tab <strong>Hồ sơ</strong>, game tạo một tài khoản ẩn danh (mã ngẫu nhiên, không gắn với tên hay thiết bị của bạn) và một biệt danh tự sinh dạng “Thám tử 1234”, rồi gửi kèm điểm, số gợi ý và số lần đoán sai của từng vụ đã khép tới cơ sở dữ liệu do chúng tôi quản lý trên dịch vụ Supabase. Bạn có thể đổi biệt danh (mỗi lần đổi cần xem 3 quảng cáo thưởng). Biệt danh hiển thị công khai trên bảng xếp hạng nên đừng dùng tên thật hay thông tin cá nhân. Tên được lọc từ ngữ không phù hợp khi đặt; bạn có thể báo cáo tên của người khác ngay trên bảng (nút cờ) và tên bị báo cáo nhiều sẽ bị ẩn. Bạn có thể gửi báo cáo hoặc yêu cầu gỡ tên qua email ở mục Liên hệ.</p>
<p>Bạn có thể <strong>liên kết tài khoản Apple hoặc Google</strong> (không bắt buộc) để giữ điểm khi đổi máy hoặc cài lại game. Khi đó chúng tôi nhận mã định danh và, nếu nhà cung cấp cung cấp, địa chỉ email của tài khoản đó; email chỉ dùng để nhận diện đăng nhập, không hiển thị cho người chơi khác và không dùng để liên hệ quảng cáo. Dữ liệu dùng để hiển thị thứ hạng; chúng tôi không dùng để theo dõi hay quảng cáo và không bán.</p>
<p>Khi bạn tắt tính năng, tài khoản, biệt danh, email liên kết (nếu có) và toàn bộ điểm của bạn trên máy chủ bị xóa (cần có kết nối mạng; nếu đang offline, hãy tắt lại khi có mạng).</p>
<h2>7. Phân tích và theo dõi của chúng tôi</h2>
<p>Game không tích hợp công cụ phân tích hay báo lỗi riêng, và chúng tôi không bán hay chia sẻ dữ liệu cá nhân của bạn. Dữ liệu rời khỏi thiết bị gồm dữ liệu quảng cáo và thanh toán nêu ở mục 3 và 4 (do Google và Apple xử lý theo chính sách của họ) và, nếu bạn bật, dữ liệu bảng xếp hạng nêu trên.</p>

<h2>8. Quyền của bạn</h2>
<ul>
<li>Xóa dữ liệu trong game: gỡ game khỏi thiết bị, hoặc dùng “Chơi lại vụ án” để xóa tiến trình một vụ.</li>
<li>Từ chối theo dõi quảng cáo: Cài đặt iOS → Quyền riêng tư và bảo mật → Theo dõi.</li>
<li>Đặt lại mã định danh quảng cáo hoặc giới hạn quảng cáo trong cài đặt iOS.</li>
<li>Bảng xếp hạng online: tắt công tắc trong Hồ sơ để xóa dữ liệu của bạn khỏi máy chủ, hoặc email cho chúng tôi để được xóa.</li>
<li>Các yêu cầu về dữ liệu quảng cáo gửi tới Google, về giao dịch gửi tới Apple.</li>
</ul>

<h2>9. Trẻ em</h2>
<p>Game dành cho người từ 13 tuổi trở lên và không cố ý thu thập thông tin từ trẻ dưới 13 tuổi. Nếu bạn là phụ huynh và cho rằng con bạn đã cung cấp dữ liệu, hãy liên hệ để chúng tôi hỗ trợ.</p>

<h2>10. Thay đổi chính sách</h2>
<p>Khi chính sách thay đổi, chúng tôi cập nhật trang này và ngày cập nhật ở đầu trang. Thay đổi quan trọng sẽ được nêu trong ghi chú phát hành của game.</p>

<h2>11. Liên hệ</h2>
<p>Câu hỏi về quyền riêng tư: gửi email tới <a href="mailto:{MAIL}">{MAIL}</a>, mở một yêu cầu tại <a href="{ISSUES}">{ISSUES}</a> hoặc xem trang <a href="support.html">Hỗ trợ</a>. Vui lòng không đăng thông tin cá nhân nhạy cảm trong yêu cầu công khai.</p>
</main>'''
page('vi','privacy','Chính sách quyền riêng tư — Sự Thật Thứ 2','Chính sách quyền riêng tư của Sự Thật Thứ 2: dữ liệu lưu trên máy, quảng cáo Google AdMob, theo dõi ATT, mua trong ứng dụng và quyền của bạn.',privacy_vi)

terms_vi=f'''<main class="wrap doc">
<p class="eyebrow">Điều khoản sử dụng</p>
<h1>Điều khoản sử dụng</h1>
<p class="muted">{UPDATED['vi']}</p>
<p>Khi tải và chơi Sự Thật Thứ 2 bạn đồng ý với các điều khoản dưới đây.</p>
<h2>1. Giấy phép</h2>
<p>Game được cấp phép cho bạn dùng cho mục đích cá nhân, phi thương mại, trên các thiết bị Apple do bạn sở hữu hoặc kiểm soát. Ngoài các điều khoản này, <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Thỏa thuận cấp phép người dùng cuối tiêu chuẩn của Apple (Standard EULA)</a> áp dụng cho game. Nếu có mâu thuẫn, Standard EULA ưu tiên.</p>
<h2>2. Nội dung hư cấu</h2>
<p>Mọi vụ án, nhân vật, địa điểm, tổ chức và sự kiện trong game đều hư cấu. Nếu có điểm trùng với người hoặc việc có thật thì đó là ngẫu nhiên. Một số vụ án có nội dung án mạng được kể bằng chữ; game dành cho người từ 13 tuổi trở lên.</p>
<h2>3. Mở khóa, quảng cáo và mua hàng</h2>
<ul>
<li>7 vụ miễn phí (001–006 và 036).</li>
<li>Mỗi vụ trong nhóm xem quảng cáo (007–015 và 037) mở vĩnh viễn sau khi bạn xem đủ 3 quảng cáo thưởng cho vụ đó. Quảng cáo chỉ chạy khi bạn chủ động bấm.</li>
<li>Gói “Mở toàn bộ vụ án” là giao dịch mua một lần, không tự gia hạn, mở mọi vụ án hiện có trong game. Các vụ án mới thêm trong các bản cập nhật có thể nằm trong gói này hoặc được bán riêng; chúng tôi sẽ nêu rõ khi phát hành.</li>
<li>Việc thanh toán, hóa đơn và hoàn tiền do Apple xử lý. Để yêu cầu hoàn tiền, truy cập <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Chúng tôi không thể tự hoàn tiền giao dịch qua App Store.</li>
<li>Quyền mua được gắn với tài khoản Apple của bạn. Dùng “Khôi phục mua hàng” để lấy lại trên thiết bị mới.</li>
<li>Quảng cáo phụ thuộc vào kết nối mạng và nguồn quảng cáo; đôi khi không có quảng cáo để xem.</li>
</ul>
<h2>4. Hành vi không được phép</h2>
<p>Bạn không được sao chép, dịch ngược, trích xuất nội dung để phân phối lại, hoặc cố gian lận quyền mua và quảng cáo. Hình ảnh, văn bản và thiết kế của game thuộc quyền của người phát triển.</p>
<h2>5. Cập nhật và dừng dịch vụ</h2>
<p>Game có thể được cập nhật, sửa lỗi hoặc thay đổi nội dung. Chúng tôi cố gắng giữ tiến trình của bạn khi cập nhật nhưng không đảm bảo trong mọi trường hợp; hãy giữ bản sao lưu thiết bị của bạn.</p>
<h2>6. Giới hạn trách nhiệm</h2>
<p>Game được cung cấp “nguyên trạng”. Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm cho thiệt hại gián tiếp phát sinh từ việc sử dụng game. Điều này không ảnh hưởng đến quyền của người tiêu dùng mà pháp luật bắt buộc.</p>
<h2>7. Thay đổi điều khoản và liên hệ</h2>
<p>Chúng tôi có thể cập nhật điều khoản này; bản mới có hiệu lực khi đăng tại trang này. Liên hệ: <a href="support.html">trang Hỗ trợ</a>.</p>
</main>'''
page('vi','terms','Điều khoản sử dụng — Sự Thật Thứ 2','Điều khoản sử dụng Sự Thật Thứ 2: giấy phép, nội dung hư cấu, quảng cáo, mua một lần và hoàn tiền qua Apple.',terms_vi)

support_vi=f'''<main class="wrap doc">
<p class="eyebrow">Hỗ trợ</p>
<h1>Hỗ trợ Sự Thật Thứ 2</h1>
<p>Cần giúp đỡ hay muốn báo lỗi? Xem các câu hỏi thường gặp bên dưới. Nếu vẫn chưa giải quyết được, hãy gửi email tới <a href="mailto:{MAIL}">{MAIL}</a> hoặc <a href="{ISSUES}">mở một yêu cầu trên GitHub</a> và cho chúng tôi biết: kiểu iPhone, phiên bản iOS, phiên bản game, vụ án gặp lỗi và các bước làm lỗi xảy ra. Vui lòng không đăng thông tin cá nhân nhạy cảm.</p>
<h2>Câu hỏi thường gặp</h2>
<details><summary>Làm sao khôi phục gói đã mua trên máy mới?</summary><p>Mở tab <strong>Hồ sơ</strong> trong game và bấm <strong>Khôi phục mua hàng</strong>. Bạn cần đăng nhập cùng tài khoản Apple đã mua. Game chỉ hỏi Apple khi bạn bấm nút này.</p></details>
<details><summary>Tôi đã mua nhưng vụ án vẫn bị khóa.</summary><p>Giao dịch có thể đang chờ xác nhận (ví dụ “Hỏi để mua” của Chia sẻ trong gia đình). Chờ giao dịch hoàn tất rồi mở lại game, hoặc bấm “Khôi phục mua hàng”. Nếu bị trừ tiền mà vẫn không mở được, hãy báo cho chúng tôi kèm thời điểm mua.</p></details>
<details><summary>Không thấy quảng cáo để mở vụ án.</summary><p>Quảng cáo cần kết nối mạng và không phải lúc nào cũng có sẵn. Kiểm tra mạng rồi thử lại sau ít phút. Mỗi vụ trong nhóm xem quảng cáo (007–015 và 037) cần xem 3 quảng cáo; tiến độ (ví dụ 1/3) được lưu lại. Bạn phải xem hết quảng cáo mới được tính.</p></details>
<details><summary>Tại sao game hỏi về “theo dõi”?</summary><p>Đó là hộp thoại bắt buộc của Apple trước khi quảng cáo dùng mã định danh thiết bị. Bạn có thể từ chối: quảng cáo vẫn hiện nhưng không cá nhân hóa, và bạn vẫn chơi bình thường. Xem <a href="privacy.html">Chính sách quyền riêng tư</a>.</p></details>
<details><summary>Tiến trình của tôi lưu ở đâu? Có mất khi gỡ game không?</summary><p>Tiến trình lưu trên thiết bị, không đồng bộ lên máy chủ (chỉ điểm từng vụ được gửi nếu bạn bật bảng xếp hạng online). Gỡ game sẽ xóa tiến trình. Quyền đã mua thì khôi phục lại được bằng “Khôi phục mua hàng”, còn tiến trình từng vụ thì không.</p></details>
<details><summary>Tôi muốn chơi lại một vụ từ đầu.</summary><p>Khi đã khép hồ sơ, vào màn báo cáo của vụ đó và chọn <strong>Chơi lại vụ án</strong>.</p></details>
<details><summary>Đổi ngôn ngữ sang tiếng Anh thế nào?</summary><p>Vào tab <strong>Hồ sơ</strong> → mục Ngôn ngữ / Language.</p></details>
<details><summary>Tôi bị kẹt ở một vụ án.</summary><p>Mỗi bước điều tra có gợi ý nhiều mức; bạn tự chọn khi nào mở (mở gợi ý chỉ ảnh hưởng điểm xếp hạng của vụ đó). Mọi đáp án đều suy ra được từ chứng cứ. Nếu bạn nghĩ có vụ án sai logic hoặc thiếu chứng cứ, hãy báo cho chúng tôi kèm tên vụ án.</p></details>
<details><summary>Hoàn tiền.</summary><p>Hoàn tiền do Apple quyết định. Truy cập <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> để gửi yêu cầu.</p></details>
<h2>Liên hệ</h2>
<p>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<p>Yêu cầu hỗ trợ và báo lỗi công khai: <a href="{ISSUES}">{ISSUES}</a></p>
</main>'''
page('vi','support','Hỗ trợ — Sự Thật Thứ 2','Hỗ trợ Sự Thật Thứ 2: khôi phục mua hàng, quảng cáo, lưu tiến trình, chơi lại và liên hệ báo lỗi.',support_vi)

# ---------------- ENGLISH ----------------
home_en=home('en')
page('en','index','The Second Truth — An offline detective game for iPhone','The Second Truth (Sự Thật Thứ 2): an offline detective game with 43 cases set in Vietnam. Explore scenes, question witnesses, connect clues and break false statements.',home_en)

privacy_en=f'''<main class="wrap doc">
<p class="eyebrow">Privacy policy</p>
<h1>Privacy Policy for The Second Truth (Sự Thật Thứ 2)</h1>
<p class="muted">{UPDATED['en']}</p>
<p>The Second Truth (“the game”) is a detective game for iPhone. This policy explains what the game stores on your device and which data may be handled by third-party services. We do not require an account. The online ranking is optional and only works if you turn it on.</p>

<h2>1. Summary</h2>
<ul>
<li>No accounts, no sign-in. Only if you turn on the online ranking are a random nickname and your per-case scores sent to a server (see “Online ranking”).</li>
<li>Your progress, notes and settings stay on your device.</li>
<li>Rewarded ads are provided by Google AdMob and only play when you choose to watch one.</li>
<li>Payments are handled by Apple. We never receive your card or payment details.</li>
<li>The game is intended for players aged 13 and over.</li>
</ul>

<h2>2. Data stored on your device</h2>
<p>The game stores the following in the app's storage: progress in each case (evidence collected, answers, notes you write, hints used and wrong guesses), settings (language, sound, reduced motion) and your unlock entitlements (purchase or ads watched). This data is not sent to us and is deleted when you remove the game from your device.</p>

<h2>3. Advertising (Google AdMob)</h2>
<p>Some cases can be unlocked by watching a rewarded ad provided by Google AdMob (Google LLC). When you choose to watch an ad, Google may collect and use the following under its own policies:</p>
<table>
<tr><th>Data type</th><th>Purpose</th></tr>
<tr><td>Device identifiers (the advertising identifier, IDFA, when you allow tracking)</td><td>Showing and measuring ads, fraud prevention</td></tr>
<tr><td>IP address, device and operating-system information</td><td>Ad delivery, security, analytics</td></tr>
<tr><td>Ad interactions (viewed, tapped)</td><td>Measuring ad performance and confirming you watched it so a case can unlock</td></tr>
</table>
<ul>
<li><strong>Tracking (App Tracking Transparency):</strong> before loading an ad, the game shows Apple's prompt asking whether you allow tracking. If you decline, the game requests only <em>non-personalized</em> ads and you can still watch ads and play normally. You can change your choice any time in iOS Settings → Privacy &amp; Security → Tracking.</li>
<li><strong>Consent (Google UMP):</strong> where the law requires it (for example the European Economic Area and the United Kingdom), the game shows a consent form before loading ads. If you do not consent, the game does not load ads.</li>
<li>Ad content is limited to a level suitable for ages 13 and over (rating T). The game is not directed at children under 13.</li>
<li>How Google uses data: <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a> and <a href="https://policies.google.com/privacy">Google's Privacy Policy</a>.</li>
</ul>

<h2>4. In-app purchases</h2>
<p>“Unlock all cases” is a one-time purchase (non-consumable, not a subscription) processed entirely by Apple. We do not receive your name, card or payment details. The game only receives a confirmation of the transaction from the App Store in order to unlock cases. You can use “Restore purchases” in the game to recover a purchase on another device.</p>

<h2>5. Motion sensors</h2>
<p>The game reads the device accelerometer so the lens can move as you tilt the phone (an optional extra; the game works without a sensor). This is processed instantly on the device, is not stored and is not sent anywhere. The game does not use your camera, microphone, location, contacts or photos.</p>

<h2>6. Sharing</h2>
<p>When you choose to share a case result card, the game opens the iOS share sheet so you pick the app and recipient yourself. The game never shares anything automatically.</p>

<h2>Online ranking (optional)</h2>
<p>This feature is off by default. When you turn it on in the <strong>Profile</strong> tab, the game creates an anonymous account (a random ID, not tied to your name or device) and a generated nickname such as “Detective 1234”, and sends it with the score, hints used and wrong guesses of each closed case to a database we run on Supabase. You may change the nickname (each change needs 3 rewarded ads). The nickname is shown publicly on the ranking, so do not use your real name or personal information. Names are filtered for inappropriate words when set; you can report another player's name on the board itself (flag button) and names reported several times are hidden. You can also report a name or ask for removal by email (see Contact).</p>
<p>You may <strong>link an Apple or Google account</strong> (optional) to keep your scores when you change device or reinstall. We then receive that account's identifier and, if the provider shares it, its email address; the email is used only to recognise your sign-in, is never shown to other players and is not used for marketing. The data is used only to show rankings; we do not use it for tracking or advertising and do not sell it.</p>
<p>When you turn the feature off, your account, nickname, linked email (if any) and all your scores are erased from the server (this needs a connection; if you are offline, switch it off again once online).</p>
<h2>7. Our analytics and tracking</h2>
<p>The game includes no analytics or crash-reporting tools of its own, and we do not sell or share your personal data. Data that leaves the device is the advertising and payment data in sections 3 and 4 (handled by Google and Apple under their policies) and, if you turn it on, the ranking data above.</p>

<h2>8. Your rights</h2>
<ul>
<li>Delete data in the game: remove the game from your device, or use “Play again” to clear a single case's progress.</li>
<li>Decline ad tracking: iOS Settings → Privacy &amp; Security → Tracking.</li>
<li>Reset your advertising identifier or limit ad tracking in iOS settings.</li>
<li>Online ranking: turn the switch off in Profile to erase your data from the server, or email us to have it erased.</li>
<li>Requests about advertising data go to Google, about transactions to Apple.</li>
</ul>

<h2>9. Children</h2>
<p>The game is intended for players aged 13 and over and does not knowingly collect information from children under 13. If you are a parent and believe your child has provided data, contact us and we will help.</p>

<h2>10. Changes to this policy</h2>
<p>When this policy changes we update this page and the date at the top. Material changes will be mentioned in the game's release notes.</p>

<h2>11. Contact</h2>
<p>Privacy questions: email <a href="mailto:{MAIL}">{MAIL}</a>, open an issue at <a href="{ISSUES}">{ISSUES}</a> or see the <a href="support.html">Support</a> page. Please do not post sensitive personal information in a public issue.</p>
</main>'''
page('en','privacy','Privacy Policy — The Second Truth','Privacy policy for The Second Truth: data stored on device, Google AdMob ads, ATT tracking, in-app purchase and your rights.',privacy_en)

terms_en=f'''<main class="wrap doc">
<p class="eyebrow">Terms of use</p>
<h1>Terms of Use</h1>
<p class="muted">{UPDATED['en']}</p>
<p>By downloading and playing The Second Truth you agree to the terms below.</p>
<h2>1. License</h2>
<p>The game is licensed to you for personal, non-commercial use on Apple devices that you own or control. In addition to these terms, <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Apple's Standard End User License Agreement (Standard EULA)</a> applies to the game. If they conflict, the Standard EULA prevails.</p>
<h2>2. Fictional content</h2>
<p>All cases, characters, places, organizations and events in the game are fictional. Any resemblance to real people or events is coincidental. Some cases involve a murder told in text; the game is intended for players aged 13 and over.</p>
<h2>3. Unlocking, ads and purchases</h2>
<ul>
<li>7 cases are free (001–006 and 036).</li>
<li>Each case in the ad group (007–015 and 037) unlocks permanently once you have watched 3 rewarded ads for that case. Ads only play when you choose to watch one.</li>
<li>“Unlock all cases” is a one-time purchase that does not renew and opens every case currently in the game. Cases added in later updates may be included or sold separately; we will say so when they are released.</li>
<li>Payment, receipts and refunds are handled by Apple. To request a refund visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. We cannot refund App Store purchases ourselves.</li>
<li>Your purchase is tied to your Apple account. Use “Restore purchases” to recover it on a new device.</li>
<li>Ads depend on your connection and on ad supply; sometimes no ad is available.</li>
</ul>
<h2>4. Prohibited conduct</h2>
<p>You may not copy, reverse-engineer, extract content to redistribute, or attempt to cheat purchases or ads. The game's art, text and design belong to its developer.</p>
<h2>5. Updates and discontinuation</h2>
<p>The game may be updated, fixed or have its content changed. We try to keep your progress across updates but cannot guarantee it in every case; keep your device backups.</p>
<h2>6. Limitation of liability</h2>
<p>The game is provided “as is”. To the extent permitted by law, we are not liable for indirect damages arising from its use. This does not affect consumer rights that the law makes mandatory.</p>
<h2>7. Changes and contact</h2>
<p>We may update these terms; a new version takes effect when posted on this page. Contact: <a href="support.html">Support page</a>.</p>
</main>'''
page('en','terms','Terms of Use — The Second Truth','Terms of use for The Second Truth: license, fictional content, ads, one-time purchase and refunds through Apple.',terms_en)

support_en=f'''<main class="wrap doc">
<p class="eyebrow">Support</p>
<h1>The Second Truth Support</h1>
<p>Need help or want to report a bug? Check the answers below. If that does not solve it, email <a href="mailto:{MAIL}">{MAIL}</a> or <a href="{ISSUES}">open an issue on GitHub</a> and tell us: your iPhone model, iOS version, game version, the case with the problem and the steps that trigger it. Please do not post sensitive personal information.</p>
<h2>Frequently asked questions</h2>
<details><summary>How do I restore my purchase on a new device?</summary><p>Open the <strong>Profile</strong> tab in the game and tap <strong>Restore purchases</strong>. You must be signed in with the same Apple account that made the purchase. The game only asks Apple when you tap this button.</p></details>
<details><summary>I purchased but cases are still locked.</summary><p>The transaction may be pending (for example Family Sharing “Ask to Buy”). Wait for it to complete and reopen the game, or tap “Restore purchases”. If you were charged and it still does not unlock, tell us when you bought it.</p></details>
<details><summary>No ad is available to unlock a case.</summary><p>Ads need an internet connection and are not always available. Check your connection and try again in a few minutes. Each case in the ad group (007–015 and 037) needs 3 ads; your progress (for example 1/3) is saved. You must watch the ad to the end for it to count.</p></details>
<details><summary>Why does the game ask about “tracking”?</summary><p>That is Apple's required prompt before ads can use the device advertising identifier. You may decline: ads still appear but are not personalized, and you can play normally. See the <a href="privacy.html">Privacy Policy</a>.</p></details>
<details><summary>Where is my progress stored? Is it lost if I delete the game?</summary><p>Progress is stored on your device and is not synced to a server (only per-case scores are sent if you turn on the online ranking). Deleting the game removes it. Purchases can be restored with “Restore purchases”; per-case progress cannot.</p></details>
<details><summary>I want to replay a case from the start.</summary><p>Once the case file is closed, open its report screen and choose <strong>Play again</strong>.</p></details>
<details><summary>How do I switch to English?</summary><p>Open the <strong>Profile</strong> tab → Language section.</p></details>
<details><summary>I am stuck on a case.</summary><p>Each stage has hints in several levels and you choose when to open them (hints only affect that case's ranking score). Every answer can be deduced from the evidence. If you think a case has a logic error or missing evidence, tell us the case name.</p></details>
<details><summary>Refunds.</summary><p>Apple decides refunds. Visit <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a> to submit a request.</p></details>
<h2>Contact</h2>
<p>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<p>Public support requests and bug reports: <a href="{ISSUES}">{ISSUES}</a></p>
</main>'''
page('en','support','Support — The Second Truth','Support for The Second Truth: restore purchases, ads, saved progress, replaying cases and how to contact us.',support_en)

os.makedirs(ROOT+'/assets',exist_ok=True)
open(ROOT+'/assets/style.css','w').write(CSS.strip()+'\n')
open(ROOT+'/assets/site.js','w').write(JS.strip()+'\n')
open(ROOT+'/.nojekyll','w').write('')
print('ok')
open(ROOT+'/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
pages=[p for l in ('','en/') for p in (l+'index.html',l+'support.html',l+'privacy.html',l+'terms.html')]
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{q}</loc></url>\n' for q in pages)+'</urlset>\n')
