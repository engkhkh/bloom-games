# Writes app-store-listing.md and checks every field against App Store Connect limits.
A={
'en':{
'name':'Bloom Games: Garden Arcade',
'subtitle':'12 cosy games, no ads',
'promo':'New: 🎵 Bee Dance, a memory tune game, and 🍯 Nectar Sort, a colour-sorting puzzle. 17 trophies to collect. Snake, 2048 and more in one cosy garden.',
'keywords':'water sort,block puzzle,snake,2048,minesweeper,connect four,tic tac toe,memory,whack a mole',
'description':open('google-play-listing.md').read().split('### Full description')[1].split('```')[1].strip()},
'ar':{
'name':'ألعاب بلوم: ألعاب الحديقة',
'subtitle':'12 لعبة لطيفة بلا إعلانات',
'promo':'جديد: 🎵 رقصة النحلة لعبة ذاكرة وألحان، و🍯 فرز الرحيق لعبة فرز ألوان. 17 كأسًا لتجمعها. الثعبان و2048 وأربعة في صف وكاشف الألغام وغيرها في حديقة واحدة.',
'keywords':'فرز,مكعبات,ثعبان,2048,اكس او,ذاكرة,خلد,نحلة,اطفال,العاب',
'description':open('google-play-listing.md').read().split('### Full description')[2].split('```')[1].strip()}}
LIM={'name':30,'subtitle':30,'promo':170,'keywords':100,'description':4000}
out=["# Bloom Games – App Store listing (iPhone and iPad)","","Paste each field into App Store Connect. Lengths are checked against Apple's limits.","",
"## App information","","- Bundle ID: com.bloomgames.app","- Primary category: Games → Casual. Secondary: Games → Puzzle","- Price: Free. No in-app purchases.","- Age rating: 4+ (answer \"None\" to every content question)","- Privacy policy URL: https://engkhkh.github.io/bloom-games/privacy.html","- Support URL: https://github.com/engkhkh/bloom-games (or mailto: khilel208@gmail.com)","- App Privacy: \"Data Not Collected\"","- Copyright: © 2026 Khalil saadawy",""]
for lang,label in [('en','English (U.S.) – primary'),('ar','Arabic')]:
  out+=[f"## {label}",""]
  for k,l in [('name','Name'),('subtitle','Subtitle'),('promo','Promotional text'),('keywords','Keywords'),('description','Description')]:
    v=A[lang][k];n=len(v.encode('utf-8')) if k=='keywords' else len(v);assert n<=LIM[k],(lang,k,n)
    unit=' bytes' if k=='keywords' else ''
    out+=[f"### {l} ({n}/{LIM[k]}{unit})","","```",v,"```",""]
out+=["## Screenshots","","- iPhone 6.9\" (1320×2868): `marketing/app-store/iphone-*.png`","- iPad 13\" (2064×2752): `marketing/app-store/ipad-*.png`","",
"## Review notes (paste into App Review Information)","","```","Bloom Games is a collection of 11 small games built into the app that work offline (no account or login needed). The twelfth tile, Bloom Merge, opens our separate web game and needs internet. The app collects no data and has no ads or purchases.","```",""]
open('app-store-listing.md','w').write("\n".join(out))
for l in A: print(l,{k:(len(A[l][k].encode()) if k=='keywords' else len(A[l][k])) for k in LIM})
