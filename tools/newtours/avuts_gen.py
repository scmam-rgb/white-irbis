"""Builds avuts-tar/index.html (13 Dec snowshoe walk to Havuts Tar + khinkali) from the dolmatur page shell.
Run: python3 tools/newtours/snegostupy_gen.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
src = (R / 'dolmatur/index.html').read_text(encoding='utf-8')

def t(ru, en, hy):
    return f'<span lang="ru">{ru}</span><span lang="en">{en}</span><span lang="hy">{hy}</span>'

head = src[:src.find('<body')]
desc = 'Снегоступы и хинкали, 13 декабря: от Симфонии камней через Азат к монастырю Авуц Тар в Хосровском заповеднике. Дорога, билеты в заповедник, снегоступы, чай, проводник и хинкали, 28 000 ֏.'
head = re.sub(r'<title>.*?</title>', '<title>Снегоступы и хинкали · Авуц Тар — White Irbis</title>', head)
head = re.sub(r'(og:title" content=")[^"]*', r'\1Снегоступы и хинкали · 13 декабря — White Irbis', head)
head = re.sub(r'(og:description" content=")[^"]*', r'\1' + desc, head)
head = head.replace('https://whiteirbis.am/dolmatur/', 'https://whiteirbis.am/avuts-tar/')
head = re.sub(r'(apple-mobile-web-app-title" content=")[^"]*', r'\1Авуц Тар', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\1' + desc, head)
extra = '<style id="av">@media(min-width:901px){html .hero h1{font-size:min(5.6vw,78px)!important}}@media(max-width:900px){html .hero h1{font-size:11.5vw!important}}</style><style id="gl">.plan li{grid-template-columns:104px 1fr}.hero-media video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}.hero.on .hero-media video{opacity:1}.svids{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}.svids figure{margin:0}.hv{position:relative;display:block;overflow:hidden;border-radius:14px;cursor:pointer}.hv img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}.hv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .45s;pointer-events:none}.hv.on video{opacity:1}.hv i{position:absolute;right:10px;bottom:10px;width:34px;height:34px;border-radius:50%;background:rgba(18,18,18,.62);transition:opacity .3s}.hv i::after{content:"";position:absolute;left:13px;top:10px;border-left:11px solid #FAEB0F;border-top:7px solid transparent;border-bottom:7px solid transparent}.hv.on i{opacity:0}.svids figcaption{font-size:15px;margin-top:8px;opacity:.85}@media(max-width:700px){.svids{grid-template-columns:1fr}}.reel{margin:0;display:flex;justify-content:center}.reel video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:18px;background:#121212;display:block;box-shadow:0 10px 40px rgba(0,0,0,.25)}</style>'
head = head.replace('</head>', extra + '</head>')

body_start = src[src.find('<body'):src.find('<section class="hero"')]
tail = src[src.find('<footer>'):]
script = tail[tail.find('<script>'):]

price = '<span lang="ru">28 000 ֏</span><span lang="en">28,000 AMD</span><span lang="hy">28 000 ֏</span>'
WA = src[src.find('<div class="msg">'):src.find('</dl>', src.find('<div class="msg">')) + 5]

body = f"""
<section class="hero" id="top">
  <div class="hero-media" aria-hidden="true"><img src="../snegostupy/img/duo_snowshoes.jpg" alt="" style="object-position:62% 50%"><video src="../snegostupy/vid/redjacket.mp4" muted loop playsinline preload="metadata"></video></div>
  <div class="wrap">
    <span class="alt">{t("Воскресенье, 13 декабря · из Еревана · 1 день", "Sunday 13 December · from Yerevan · 1 day", "Կիրակի, դեկտեմբերի 13 · Երևանից · 1 օր")}</span>
    <h1>{t("Снегоступы <em>и хинкали</em>", "Snowshoes <em>and khinkali</em>", "Ձնաքայլեր <em>և խինկալի</em>")}</h1>
    <p class="sub">{t("Идём на снегоступах из Гарни к старому монастырю Авуц Тар, по краю ущелья Азата. На привале горячий чай, а после спуска едем есть хинкали.",
                    "A snowshoe walk from Garni to the old Havuts Tar monastery along the rim of the Azat gorge. Hot tea at the stop, and khinkali once we are back down.",
                    "Ձնաքայլերով Գառնիից գնում ենք Հավուց Թառ հին վանք՝ Ազատի կիրճի եզրով։ Դադարին տաք թեյ, իջնելուց հետո՝ խինկալի։")}</p>
    <div class="row"><a class="cta" href="#price">{t("Записаться", "Book a spot", "Գրանցվել")}</a><span class="price-chip">{price}<small lang="ru">с человека</small><small lang="en">per person</small><small lang="hy">մեկ անձի համար</small></span></div>
  </div>
</section>

<section class="facts"><div class="wrap"><dl>
  <div><dt>{t("Когда", "When", "Երբ")}</dt><dd>{t("Вс, 13 декабря", "Sun, 13 Dec", "Կիր., դեկտ. 13")}</dd></div>
  <div><dt>{t("Время", "Time", "Ժամ")}</dt><dd>{t("С 9:00 до 18:00", "9:00 to 18:00", "9:00-ից 18:00")}</dd></div>
  <div><dt>{t("Маршрут", "Route", "Երթուղի")}</dt><dd>{t("Простой", "Easy", "Հեշտ")}</dd></div>
  <div><dt>{t("Опыт", "Experience", "Փորձ")}</dt><dd>{t("Не нужен", "Not needed", "Պետք չէ")}</dd></div>
</dl></div></section>

<section class="next" id="video"><div class="wrap">
  <figure class="reel"><video src="../snegostupy/vid/walk2.mp4" poster="../snegostupy/img/walk2_p.jpg" controls muted playsinline loop preload="metadata"></video></figure>
  <div>
    <span class="eyebrow">{t("Маршрут", "The route", "Երթուղին")}</span>
    <h2 class="h2">{t("По краю ущелья Азата", "Along the rim of the Azat gorge", "Ազատի կիրճի եզրով")}</h2>
    <p class="lead">{t("Спускаемся к Симфонии камней под храмом Гарни и по мосту переходим Азат. Дальше подъём в Хосровский заповедник и тропа по краю ущелья, высоко над рекой. Идём до руин монастыря Авуц Тар: его видно даже от храма Гарни, а оттуда, сверху, открывается всё ущелье.",
                     "We walk down to the Symphony of Stones below Garni temple and cross the Azat by the bridge. Then up into the Khosrov reserve and along the rim of the gorge, high above the river, to the ruins of Havuts Tar. You can see the monastery from Garni temple, and from up there the whole gorge opens out.",
                     "Իջնում ենք Քարերի սիմֆոնիա՝ Գառնիի տաճարի տակ, և կամրջով անցնում Ազատը։ Հետո բարձրանում ենք Խոսրովի արգելոց և կիրճի եզրով, գետից բարձր, քայլում մինչև Հավուց Թառ վանքի ավերակները։ Վանքը երևում է նույնիսկ Գառնիի տաճարից, իսկ այնտեղից բացվում է ամբողջ կիրճը։")}</p>
  </div>
</div></section>

<section id="program"><div class="wrap">
  <span class="eyebrow">{t("План дня", "The day", "Օրվա ծրագիրը")}</span>
  <h2 class="h2">{t("Воскресенье, 13 декабря", "Sunday, 13 December", "Կիրակի, դեկտեմբերի 13")}</h2>
  <ul class="plan">
    <li><b>09:00</b><span>{t("Сбор и выезд от Megamall Armenia (проспект Гая, 16, Нор-Норк), дорога до Гарни около 45 минут", "Meet and leave from Megamall Armenia (16 Gai Ave, Nor Nork), about 45 minutes' drive to Garni", "Հավաք և մեկնում Megamall Armenia-ից (Գայի պողոտա 16, Նոր Նորք), մինչև Գառնի՝ մոտ 45 րոպե")}</span></li>
    <li><b>{t("Утро", "Morning", "Առավոտ")}</b><span>{t("В Гарни спускаемся к Симфонии камней, переходим Азат по мосту и надеваем снегоступы", "In Garni we walk down to the Symphony of Stones, cross the Azat and put on snowshoes", "Գառնիում իջնում ենք Քարերի սիմֆոնիա, կամրջով անցնում Ազատը և հագնում ձնաքայլերը")}</span></li>
    <li><b>{t("День", "Midday", "Ցերեկ")}</b><span>{t("Поднимаемся в Хосровский заповедник и идём над ущельем до монастыря Авуц Тар. По дороге привал с горячим чаем", "We climb into the Khosrov reserve and walk above the gorge to Havuts Tar, with a hot tea stop on the way", "Բարձրանում ենք Խոսրովի արգելոց և կիրճի վերևով գնում մինչև Հավուց Թառ վանք։ Ճանապարհին դադար ենք անում տաք թեյով")}</span></li>
    <li><b>{t("После", "After", "Հետո")}</b><span>{t("Спускаемся и едем есть хинкали", "Back down and off for khinkali", "Իջնում ենք և գնում խինկալի ուտելու")}</span></li>
    <li><b>18:00</b><span>{t("Примерно к этому времени возвращаемся в Ереван", "Around this time we are back in Yerevan", "Մոտավորապես այս ժամին վերադառնում ենք Երևան")}</span></li>
  </ul>
  <div class="gal">
    <img src="../snegostupy/img/putting_on.jpg" alt="Проводник помогает надеть снегоступы" loading="lazy">
    <img src="../snegostupy/img/tea_stop.jpg" alt="Привал с чаем на снегу" loading="lazy">
    <img src="../snegostupy/img/group_selfie.jpg" alt="Группа White Irbis на зимнем маршруте" loading="lazy">
  </div>
  <p class="credit">Фото / Photo: White Irbis</p>
</div></section>

<section class="inc" id="included"><div class="wrap">
  <span class="eyebrow">{t("Что входит", "What's included", "Ինչ է ներառված")}</span>
  <h2 class="h2">{t("С вас только тёплая одежда", "You just bring warm clothes", "Ձեզնից միայն տաք հագուստ")}</h2>
  <div class="inc-grid">
    <div><h3>{t("Входит в 28 000 ֏", "Included", "Ներառված է")}</h3><ul>
      <li>{t("Трансфер из Еревана и обратно", "Transfer from Yerevan and back", "Տրանսֆեր Երևանից և հետ")}</li>
      <li>{t("Снегоступы и треккинговые палки", "Snowshoes and trekking poles", "Ձնաքայլեր և արշավային ձողեր")}</li>
      <li>{t("Билеты в Хосровский заповедник", "Khosrov reserve entry tickets", "Խոսրովի արգելոցի մուտքի տոմսեր")}</li>
      <li>{t("Горячий чай на маршруте", "Hot tea on the trail", "Տաք թեյ երթուղում")}</li>
      <li>{t("Хинкали после маршрута", "Khinkali after the walk", "Խինկալի երթուղուց հետո")}</li>
      <li>{t("Проводник White Irbis, который весь день с группой", "A White Irbis guide with the group all day", "White Irbis-ի գիդը, որը ամբողջ օրը խմբի հետ է")}</li>
    </ul></div>
    <div class="no"><h3>{t("Взять с собой", "Bring", "Վերցրեք ձեզ հետ")}</h3><ul>
      <li>{t("Тёплую одежду, защищающую от снега и ветра", "Warm clothes that keep out snow and wind", "Տաք հագուստ՝ ձյունից և քամուց պաշտպանող")}</li>
      <li>{t("Непромокаемые ботинки и гамаши (бахилы) от снега", "Waterproof boots and snow gaiters", "Անջրանցիկ կոշիկներ և ձյան գետրեր")}</li>
      <li>{t("Шапку, перчатки, солнцезащитные очки", "Hat, gloves, sunglasses", "Գլխարկ, ձեռնոցներ, արևային ակնոց")}</li>
      <li>{t("Паспорт или ID, на входе в заповедник записывают группу", "Passport or ID, the reserve registers groups at the entrance", "Անձնագիր կամ ID, արգելոցի մուտքի մոտ խումբը գրանցում են")}</li>
    </ul></div>
  </div>
</div></section>

<section class="price" id="price"><div class="wrap">
  <div>
    <span class="eyebrow" style="color:var(--eye-ink)">{t("Цена", "Price", "Գին")}</span>
    <div class="big">{price}<small>{t("с человека", "per person", "մեկ անձի համար")}<span class="fx" style="display:block;font-family:var(--body);font-size:16px;font-weight:500;letter-spacing:0;text-transform:none;opacity:.8;margin-top:8px">{t("≈ 6 400 ₽ · ≈ €65", "≈ €65 · ≈ 6,400 ₽", "≈ 6 400 ₽ · ≈ €65")}</span></small></div>
    <ul>
      <li><b>{t("Воскресенье, 13 декабря, с 9 утра примерно до 6 вечера", "Sunday 13 December, from 9 am to about 6 pm", "Կիրակի, դեկտեմբերի 13, առավոտյան 9-ից մինչև երեկոյան մոտ 6-ը")}</b></li>
      <li>{t("В цену уже входят дорога, билеты в заповедник, снегоступы с палками, чай, хинкали и проводник", "The price already covers transport, reserve tickets, snowshoes and poles, tea, khinkali and the guide", "Գնի մեջ արդեն ներառված են ճանապարհը, արգելոցի տոմսերը, ձնաքայլերն ու ձողերը, թեյը, խինկալին և գիդը")}</li>
      <li>{t("Старт от Megamall Armenia, Нор-Норк", "Start at Megamall Armenia, Nor Nork", "Մեկնարկ Megamall Armenia-ից, Նոր Նորք")}</li>
    </ul>
  </div>
  <div class="contact">
    <h3>{t("Идёте с нами?", "Coming along?", "Գալի՞ս եք մեզ հետ")}</h3>
    <p>{t("Пишите, запишем и ответим на вопросы.", "Message us to book or ask anything.", "Գրեք մեզ՝ կգրանցենք և կպատասխանենք հարցերին։")}</p>
    {WA}
    <p style="margin-top:16px;font-size:15px;opacity:.85">{t("Не подходит дата? Соберём группу на другой день:", "Date doesn't work? We'll put a group together on another day:", "Ամսաթիվը չի՞ համապատասխանում։ Կհավաքենք խումբ այլ օրով՝")} <a href="../snegostupy/" style="color:#FAEB0F">{t("Мы и снегоступы →", "Us and snowshoes →", "Մենք և ձնաքայլեր →")}</a></p>
  </div>
</div></section>

<footer><div class="wrap">White Irbis · whiteirbis.am · +374 91 470 331<br>{t("Ещё у нас: ", "Also from us: ", "Նաև մեզ մոտ՝ ")}<a href="../snegostupy/">{t("Мы и снегоступы", "Us and snowshoes", "Մենք և ձնաքայլեր")}</a> · <a href="../gornolyzhka/">{t("Горнолыжка в субботу", "Saturday ski day", "Դահուկներ շաբաթ օրը")}</a><br>{t("Фото и видео из архива White Irbis.", "Photos and video from the White Irbis archive.", "Լուսանկարներն ու տեսանյութը White Irbis-ի արխիվից են։")}</div></footer>

"""
script = script.replace("{ru:'Здравствуйте! Хочу на Долма-тур 15 ноября',en:'Hi! I would like to join the Dolma tour on 15 November',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել Տոլմա-տուրին նոյեմբերի 15-ին'}",
  "{ru:'Здравствуйте! Хочу на «Снегоступы и хинкали» 13 декабря',en:'Hi! I would like to join the snowshoe and khinkali walk on 13 December',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել դեկտեմբերի 13-ի ձնաքայլերով արշավին'}")
script = script.replace("{ru:'Долма-тур — White Irbis',en:'Dolma tour — White Irbis',hy:'Տոլմա-տուր — White Irbis'}",
  "{ru:'Снегоступы и хинкали — White Irbis',en:'Snowshoes and khinkali — White Irbis',hy:'Ձնաքայլեր և խինկալի — White Irbis'}")
assert 'Долма' not in script and 'Dolma' not in script
SV_JS = "<script>(function(){var hover=window.matchMedia('(hover:hover)').matches,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;function play(el,v){var p=v.play();if(p&&p.catch)p.catch(function(){});el.classList.add('on')}function stop(el,v){v.pause();el.classList.remove('on')}[].forEach.call(document.querySelectorAll('.hv'),function(el){var v=el.querySelector('video');el.addEventListener('mouseenter',function(){play(el,v)});el.addEventListener('mouseleave',function(){stop(el,v)});el.addEventListener('click',function(){el.classList.contains('on')?stop(el,v):play(el,v)});if(!hover&&!reduce&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){e.intersectionRatio>.6?play(el,v):stop(el,v)})},{threshold:[0,.6]}).observe(el)}})})();</script>"
HERO_JS = "<script>(function(){var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches,hover=window.matchMedia('(hover:hover)').matches;var h=document.querySelector('.hero'),v=h&&h.querySelector('.hero-media video'),m=h&&h.querySelector('.hero-media');if(!v)return;function play(){var p=v.play();if(p&&p.catch)p.catch(function(){});h.classList.add('on')}function stop(){v.pause();h.classList.remove('on')}if(hover){h.addEventListener('mousemove',function(e){var r=m.getBoundingClientRect();if(e.clientX>=r.left){h.classList.contains('on')||play()}else if(h.classList.contains('on'))stop()});h.addEventListener('mouseleave',stop)}else if(!reduce){setTimeout(play,2500)}})();</script>"
out = head + body_start + body + script.replace('</body>', HERO_JS + SV_JS + '</body>')
(R / 'avuts-tar').mkdir(exist_ok=True); (R / 'avuts-tar/index.html').write_text(out, encoding='utf-8')
print('ok', len(out))
