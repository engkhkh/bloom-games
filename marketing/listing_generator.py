F={
'en':{
'title':'Bloom Games: 12 Garden Games',
'short':'Colour sort, block puzzle, Snake, 2048 and more. Free, no ads, works offline.',
'full':"""Bloom Games is a cosy little arcade of 12 garden-themed games in one app. No ads, no accounts, no in-app purchases, and most games work without internet.

THE GAMES
🎵 Bee Dance – watch the flowers light up and play the tune back. Each round adds a step.
🍯 Nectar Sort – pour the colours between jars until each jar holds one colour. New levels get harder.
🧱 Bloom Blocks – drag pieces onto the board and fill rows and columns to clear them.
🐹 Mole Patch – tap the hamsters before they hide. Stars give +3, but don't tap the bees!
🌺 Four in a Row – drop flowers and get four in a row before the computer does.
🐍 Garden Snake – eat flowers and grow longer. It gets faster as you go.
🌼 Petal 2048 – slide and merge petals to reach 2048.
🃏 Flower Pairs – find all 8 pairs in as few moves as you can.
🌻 Bee Tac Toe – classic tic-tac-toe against a clever (but beatable) flower.
🕳️ Mole Sweeper – a gentle Minesweeper: dig safe squares and flag the moles.
🐝 Flappy Bee – tap to fly the bee between the flower stems.
🌷 Bloom Merge – our garden puzzle with 100 levels (needs internet).

MADE FOR EVERYONE
• English and Arabic
• Touch, swipe and keyboard controls
• Sound effects and vibration you can turn off
• Light and dark theme
• Your best score for every game, saved on your phone
• 17 trophies to collect
• A daily challenge with a streak to keep
• Share your score with friends
• Games pause when you leave the app

PRIVACY
Bloom Games collects no data at all. Your scores and settings stay on your device.

Also on the web at engkhkh.github.io/bloom-games and for Windows."""},
'ar':{
'title':'ألعاب بلوم: ألعاب الحديقة',
'short':'فرز الألوان والمكعبات والثعبان و2048. مجانية بلا إعلانات وتعمل بلا إنترنت.',
'full':"""ألعاب بلوم مجموعة لطيفة من 12 لعبة بطابع الحديقة في تطبيق واحد. بلا إعلانات ولا حسابات ولا مشتريات داخل التطبيق، ومعظم الألعاب تعمل بدون إنترنت.

الألعاب
🎵 رقصة النحلة – راقب الزهور وهي تضيء وأعد اللحن. كل جولة تضيف خطوة.
🍯 فرز الرحيق – صُبّ الألوان بين الجرار حتى تحمل كل جرة لونًا واحدًا. المراحل تزداد صعوبة.
🧱 مكعبات بلوم – اسحب القطع إلى اللوحة واملأ الصفوف والأعمدة لمسحها.
🐹 حقل الخُلد – المس الهامستر قبل أن يختبئ. النجمة تعطيك 3 نقاط، لكن لا تلمس النحل!
🌺 أربعة في صف – أسقط الزهور واجمع أربعًا في صف قبل الكمبيوتر.
🐍 ثعبان الحديقة – كُل الزهور ليطول الثعبان، وتزداد السرعة كلما تقدمت.
🌼 بتلات 2048 – اسحب وادمج البتلات حتى تصل إلى 2048.
🃏 أزواج الزهور – اعثر على 8 أزواج بأقل عدد من الحركات.
🌻 إكس أو النحلة – لعبة إكس أو ضد زهرة ذكية يمكنك هزيمتها.
🕳️ كاشف الخُلد – كاشف ألغام هادئ: احفر المربعات الآمنة وضع علَمًا على الخُلد.
🐝 النحلة الطائرة – المس الشاشة لتطير النحلة بين سيقان الزهور.
🌷 حديقة الدمج – لعبة ألغاز الحديقة مع 100 مرحلة (تحتاج إنترنت).

مناسبة للجميع
• العربية والإنجليزية
• تحكم باللمس والسحب ولوحة المفاتيح
• مؤثرات صوتية واهتزاز يمكنك إيقافها
• مظهر فاتح وداكن
• أفضل نتيجة لكل لعبة محفوظة على جهازك
• 17 كأسًا لتجمعها
• تحدٍّ يومي وسلسلة أيام تحافظ عليها
• شارك نتيجتك مع أصدقائك
• تتوقف اللعبة مؤقتًا عند الخروج من التطبيق

الخصوصية
ألعاب بلوم لا تجمع أي بيانات. نتائجك وإعداداتك تبقى على جهازك.

متوفرة أيضًا على الويب engkhkh.github.io/bloom-games ولنظام ويندوز."""}}
LIM={'title':30,'short':80,'full':4000}
out=["# Bloom Games – Google Play listing","","Copy each field exactly (plain text). Lengths are checked against Play's limits.",""]
out+=["## App details","","Package name: com.bloomgames.app","App or game: Game. Category: Casual. Free.","Developer: Khalil saadawy · khilel208@gmail.com","Privacy policy: https://engkhkh.github.io/bloom-games/privacy.html","Website: https://engkhkh.github.io/bloom-games/",""]
for lang,name in [('en','English (en-US) – default'),('ar','Arabic (ar)')]:
  out+=[f"## {name}",""]
  for k,label in [('title','App name'),('short','Short description'),('full','Full description')]:
    v=F[lang][k];n=len(v);assert n<=LIM[k],(lang,k,n)
    out+=[f"### {label} ({n}/{LIM[k]})","","```",v,"```",""]
  assert F[lang]['title']!=F[lang]['short']
out+=["## App content answers","","- Ads: No, my app does not contain ads.","- Data safety: No data collected, no data shared.","- Target audience: 13 and over (avoids the extra rules for apps aimed at children; the games suit all ages).","- Content rating questionnaire: Casual game; no violence, fear, gambling, user chat, or purchases → expected rating Everyone / PEGI 3.","- Government apps / financial features / health: No.","- News app: No.","",
"## Graphics","","- App icon 512×512: `marketing/icon-512.png`","- Feature graphic 1024×500: `marketing/feature-graphic.png`","- Phone screenshots 1080×1920: `marketing/screenshots/01-…08-…png` (01–06 English, 07–08 Arabic)",""]
open('google-play-listing.md','w').write("\n".join(out))
for l in ['en','ar']:
  print(l,{k:len(F[l][k]) for k in LIM})
