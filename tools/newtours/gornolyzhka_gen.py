"""Builds gornolyzhka/index.html (one-day weekend ski trip to Myler) from the dolmatur page shell.
Run: python3 tools/newtours/gornolyzhka_gen.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
src = (R / 'dolmatur/index.html').read_text(encoding='utf-8')

def t(ru, en, hy):
    return f'<span lang="ru">{ru}</span><span lang="en">{en}</span><span lang="hy">{hy}</span>'

head = src[:src.find('<body')]
desc = 'Выхи на лыжах: один день в Myler из Еревана. Трансфер, гид White Irbis весь день, поможем со снаряжением и запишем к инструктору. 20 000 ֏. Ближайший выезд в воскресенье, 27 декабря.'
head = re.sub(r'<title>.*?</title>', '<title>Выхи на лыжах · White Irbis</title>', head)
head = re.sub(r'(og:title" content=")[^"]*', r'\1Выхи на лыжах · White Irbis', head)
head = re.sub(r'(og:description" content=")[^"]*', r'\1' + desc, head)
head = head.replace('https://whiteirbis.am/dolmatur/', 'https://whiteirbis.am/gornolyzhka/')
head = re.sub(r'(apple-mobile-web-app-title" content=")[^"]*', r'\1Выхи на лыжах', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\1' + desc, head)
extra = '<style id="gl">.plan li{grid-template-columns:104px 1fr}@media(min-width:901px){html .hero h1{font-size:min(7.4vw,96px)!important}}.hero-media video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}.hero.on .hero-media video{opacity:1}.svids{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}.svids figure{margin:0}.hv{position:relative;display:block;overflow:hidden;border-radius:14px;cursor:pointer}.hv img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}.hv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .45s;pointer-events:none}.hv.on video{opacity:1}.hv i{position:absolute;right:10px;bottom:10px;width:34px;height:34px;border-radius:50%;background:rgba(18,18,18,.62);transition:opacity .3s}.hv i::after{content:"";position:absolute;left:13px;top:10px;border-left:11px solid #FAEB0F;border-top:7px solid transparent;border-bottom:7px solid transparent}.hv.on i{opacity:0}.svids figcaption{font-size:15px;margin-top:8px;opacity:.85}@media(max-width:700px){.svids{grid-template-columns:1fr}}.reel{margin:0;display:flex;justify-content:center}.reel video{width:100%;max-width:360px;aspect-ratio:9/16;border-radius:18px;background:#121212;display:block;box-shadow:0 10px 40px rgba(0,0,0,.25)}</style>'
head = head.replace('</head>', extra + '</head>')

body_start = src[src.find('<body'):src.find('<section class="hero"')]
tail = src[src.find('<footer>'):]
script = tail[tail.find('<script>'):]

price = '<span lang="ru">20 000 ֏</span><span lang="en">20,000 AMD</span><span lang="hy">20 000 ֏</span>'
WA = src[src.find('<div class="msg">'):src.find('</dl>', src.find('<div class="msg">')) + 5]

body = f'''
<section class="hero" id="top">
  <div class="hero-media" aria-hidden="true"><img src="img/hero.jpg" alt="" style="object-position:50% 50%"><video src="vid/hero.mp4" muted loop playsinline preload="metadata"></video></div>
  <div class="wrap">
    <span class="alt">{t("Из Еревана · 1 день · ближайший выезд вс, 27 декабря", "From Yerevan · 1 day · next trip Sun, 27 December", "Երևանից · 1 օր · մոտակա մեկնումը՝ կիրակի, դեկտեմբերի 27")}</span>
    <h1>{t("Выхи<br><em>на лыжах</em>", "Weekend<br><em>on skis</em>", "Հանգստյան օր<br><em>դահուկներով</em>")}</h1>
    <p class="sub">{t("Ski, Snow &amp; Sky. Утром забираем из Еревана, весь день на склоне Myler с гидом White Irbis, вечером привозим домой. Поможем со снаряжением, всё покажем и объясним, а новичков запишем к профессиональному инструктору.",
                    "Ski, Snow &amp; Sky. We pick you up in Yerevan in the morning, spend the day on the Myler slopes with a White Irbis guide and bring you home in the evening. We help with gear, show you around, and book beginners with a professional instructor.",
                    "Ski, Snow &amp; Sky։ Առավոտյան վերցնում ենք Երևանից, ամբողջ օրը Myler-ի լանջին՝ White Irbis-ի գիդի հետ, երեկոյան բերում ենք տուն։ Կօգնենք հանդերձանքի հարցում, ամեն ինչ ցույց կտանք, իսկ սկսնակներին կգրանցենք պրոֆեսիոնալ հրահանգչի մոտ։")}</p>
    <div class="row"><a class="cta" href="#price">{t("Хочу на склон", "Book a spot", "Գրանցվել")}</a><span class="price-chip">{price}<small lang="ru">с человека</small><small lang="en">per person</small><small lang="hy">մեկ անձի համար</small></span></div>
  </div>
</section>

<section class="facts"><div class="wrap"><dl>
  <div><dt>{t("Когда", "When", "Երբ")}</dt><dd>{t("Вс, 27 декабря", "Sun, 27 Dec", "Կիր., դեկտ. 27")}</dd></div>
  <div><dt>{t("Сезон", "Season", "Սեզոն")}</dt><dd>{t("По выходным до марта", "Weekends until March", "Հանգստյան օրերին մինչև մարտ")}</dd></div>
  <div><dt>{t("Группа", "Group", "Խումբ")}</dt><dd>{t("от 3 человек", "3+ people", "3 հոգուց")}</dd></div>
  <div><dt>{t("Уровень", "Level", "Մակարդակ")}</dt><dd>{t("Для новичков и тех, кто катается", "Beginners and skiers", "Սկսնակների և դահուկորդների համար")}</dd></div>
</dl></div></section>

<section class="next" id="video"><div class="wrap">
  <figure class="reel"><video src="vid/reel.mp4" poster="img/reel_poster.jpg" controls muted playsinline loop preload="metadata"></video></figure>
  <div>
    <span class="eyebrow">{t("Что входит", "What's included", "Ինչ է ներառված")}</span>
    <h2 class="h2">{t("Вам остаётся только кататься", "You just ski", "Դուք միայն սահում եք")}</h2>
    <ul class="lunch-list">
      <li>{t("Трансфер Ереван → Myler → Ереван", "Transfer Yerevan → Myler → Yerevan", "Տրանսֆեր Երևան → Myler → Երևան")}</li>
      <li>{t("Гид White Irbis весь день рядом", "A White Irbis guide with you all day", "White Irbis-ի գիդը ամբողջ օրը ձեր կողքին")}</li>
      <li>{t("Поможем подобрать и взять в прокат снаряжение", "Help choosing and renting gear", "Կօգնենք ընտրել և վարձել հանդերձանք")}</li>
      <li>{t("Покажем склоны и подъёмники, подскажем, с чего начать", "We show you the runs and lifts and where to start", "Ցույց կտանք լանջերն ու վերելակները, կասենք՝ որտեղից սկսել")}</li>
      <li>{t("Запись к профессиональному инструктору, если встаёте на лыжи впервые", "Booking with a professional instructor if you're new to skiing", "Գրանցում պրոֆեսիոնալ հրահանգչի մոտ, եթե առաջին անգամ եք դահուկ դնում")}</li>
    </ul>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <span class="eyebrow">{t("Как это происходит", "How it goes", "Ինչպես է անցնում")}</span>
  <h2 class="h2">{t("Так выглядит наш выходной", "This is our ski day", "Այսպիսին է մեր հանգստյան օրը")}</h2>
  <div class="svids"><figure><span class="hv"><img src="img/beginner.jpg" alt="" loading="lazy"><video src="vid/v_first.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Первые шаги с инструктором", "First steps with the instructor", "Առաջին քայլերը հրահանգչի հետ")}</figcaption></figure><figure><span class="hv"><img src="img/duo.jpg" alt="" loading="lazy"><video src="vid/v_guide.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Гид рядом на склоне", "The guide next to you on the slope", "Գիդը ձեր կողքին լանջին")}</figcaption></figure><figure><span class="hv"><img src="img/gondola_group.jpg" alt="" loading="lazy"><video src="vid/v_gondola.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Вместе на подъёмнике", "Together on the lift", "Միասին վերելակում")}</figcaption></figure></div>
</div></section>

<section id="program"><div class="wrap">
  <span class="eyebrow">{t("Как проходит день", "The day", "Օրը")}</span>
  <h2 class="h2">{t("Утром Ереван, днём снег, вечером дома", "Yerevan in the morning, snow by day, home by evening", "Առավոտյան Երևան, ցերեկը ձյուն, երեկոյան տանը")}</h2>
  <div class="days">
    <article class="day">
      <div class="media">
        <figure><img src="img/gondola_group.jpg" alt="Группа White Irbis в кабине подъёмника Myler" loading="lazy"><figcaption class="credit">Фото / Photo: White Irbis</figcaption></figure>
        <figure><img src="img/beginner.jpg" alt="Новичок на пологом склоне Myler" loading="lazy"><figcaption class="credit">Фото / Photo: White Irbis</figcaption></figure>
      </div>
      <div>
        <div class="num">01</div>
        <h3>{t("Утро · дорога и склон", "Morning · drive and slopes", "Առավոտ · ճանապարհ և լանջ")}</h3>
        <ul class="plan">
          <li><b>{t("Утро", "AM", "Առավ.")}</b><span>{t("Забираем группу в Ереване и едем в Myler", "We pick the group up in Yerevan and drive to Myler", "Վերցնում ենք խմբին Երևանում և գնում Myler")}</span></li>
          <li><b>{t("На месте", "On site", "Տեղում")}</b><span>{t("Ски-пасс и прокат: гид поможет подобрать снаряжение и всё оформить", "Ski pass and rental: the guide helps pick gear and sort it out", "Սքի-պաս և վարձույթ՝ գիդը կօգնի ընտրել հանդերձանքը և ձևակերպել")}</span></li>
          <li><b>{t("Новички", "Beginners", "Սկսնակներ")}</b><span>{t("Урок с инструктором, к которому мы вас записали", "A lesson with the instructor we booked for you", "Դաս այն հրահանգչի հետ, ում մոտ ձեզ գրանցել ենք")}</span></li>
        </ul>
      </div>
    </article>
    <article class="day">
      <div class="media">
        <figure><img src="img/three_top.jpg" alt="Лыжники White Irbis на вершине склона" loading="lazy"><figcaption class="credit">Фото / Photo: White Irbis</figcaption></figure>
        <figure><img src="img/terrace.jpg" alt="Отдых на террасе кафе у склона" loading="lazy"><figcaption class="credit">Фото / Photo: White Irbis</figcaption></figure>
      </div>
      <div>
        <div class="num">02</div>
        <h3>{t("День и вечер · катаемся и домой", "Afternoon · ski, then home", "Կեսօր · սահում ենք և տուն")}</h3>
        <ul class="plan">
          <li><b>{t("День", "PM", "Ցերեկ")}</b><span>{t("Катаемся: гид рядом на склоне и на подъёмнике", "Skiing, with the guide on the slope and the lift", "Սահում ենք՝ գիդը լանջին և վերելակում է")}</span></li>
          <li><b>{t("Перерыв", "Break", "Ընդմիջում")}</b><span>{t("Обед в кафе курорта по желанию, за свой счёт", "Lunch at a resort café, optional, at your own cost", "Ճաշ հանգստավայրի սրճարանում՝ ցանկությամբ, ձեր հաշվին")}</span></li>
          <li><b>{t("Вечер", "Evening", "Երեկո")}</b><span>{t("Едем обратно и развозим по Еревану", "Drive back and drop-offs in Yerevan", "Վերադառնում ենք և տեղ հասցնում Երևանում")}</span></li>
        </ul>
        <p class="credit">{t("Точное время выезда и место сбора сообщим при записи.", "Exact pickup time and meeting point are confirmed when you book.", "Մեկնման ճշգրիտ ժամը և հավաքի վայրը կհայտնենք գրանցվելիս։")}</p>
      </div>
    </article>
  </div>
</div></section>

<section class="inc" id="included"><div class="wrap">
  <span class="eyebrow">{t("Что входит", "What's included", "Ինչ է ներառված")}</span>
  <h2 class="h2">{t("Честная цена дня", "An honest day price", "Օրվա ազնիվ գին")}</h2>
  <div class="inc-grid">
    <div><h3>{t("Входит в 20 000 ֏", "Included", "Ներառված է")}</h3><ul>
      <li>{t("Трансфер Ереван → Myler → Ереван", "Transfer Yerevan → Myler → Yerevan", "Տրանսֆեր Երևան → Myler → Երևան")}</li>
      <li>{t("Гид White Irbis на весь день", "A White Irbis guide for the whole day", "White Irbis-ի գիդ ամբողջ օրով")}</li>
      <li>{t("Помощь с подбором и прокатом снаряжения", "Help with choosing and renting gear", "Օգնություն հանդերձանքի ընտրության և վարձույթի հարցում")}</li>
      <li>{t("Запись к профессиональному инструктору", "Booking with a professional instructor", "Գրանցում պրոֆեսիոնալ հրահանգչի մոտ")}</li>
    </ul></div>
    <div class="no"><h3>{t("Оплачивается на месте", "Paid on site", "Վճարվում է տեղում")}</h3><ul>
      <li>{t("Ски-пасс", "Ski pass", "Սքի-պաս")}</li>
      <li>{t("Прокат лыж или сноуборда, если нет своих", "Ski or snowboard rental if you don't have your own", "Դահուկների կամ սնոուբորդի վարձույթ, եթե սեփականը չունեք")}</li>
      <li>{t("Урок с инструктором", "The instructor lesson", "Դասը հրահանգչի հետ")}</li>
      <li>{t("Обед", "Lunch", "Ճաշ")}</li>
    </ul></div>
  </div>
</div></section>

<section id="who"><div class="wrap">
  <span class="eyebrow">{t("Для кого", "Who it's for", "Ում համար է")}</span>
  <h2 class="h2">{t("Выходной, который запомнится", "A day off to remember", "Հանգստյան օր, որը կհիշվի")}</h2>
  <div class="who">
    <div><h3>{t("Живёте в Ереване", "Living in Yerevan", "Ապրում եք Երևանում")}</h3><p>{t("Горы рядом, а вы всё не доедете. Мы всё организуем: утром выехали, вечером дома.", "The mountains are close, yet you never go. We organise it all: leave in the morning, home by evening.", "Լեռները մոտ են, բայց չեք հասնում։ Մենք ամեն ինչ կկազմակերպենք. առավոտյան մեկնեցիք, երեկոյան տանն եք։")}</p></div>
    <div><h3>{t("Ни разу не катались", "Never skied", "Երբեք չեք սահել")}</h3><p>{t("Поможем со снаряжением, всё покажем и запишем к инструктору: первые шаги на лыжах под присмотром профи.", "We help with gear, show you around and book an instructor: first steps on skis with a pro.", "Կօգնենք հանդերձանքով, ամեն ինչ ցույց կտանք և կգրանցենք հրահանգչի մոտ՝ առաջին քայլերը պրոֆեսիոնալի հսկողությամբ։")}</p></div>
    <div><h3>{t("Уже катаетесь", "Already ski", "Արդեն սահում եք")}</h3><p>{t("Едете сразу на трассы, гид рядом, компания хорошая. Без машины, без пробок, без забот.", "Straight to the runs, guide nearby, good company. No car, no traffic, no hassle.", "Անմիջապես դեպի ուղիներ՝ գիդի հետ։ Առանց մեքենայի, առանց խցանումների, առանց հոգսերի։")}</p></div>
  </div>
  <div class="gal">
    <img src="img/duo.jpg" alt="Двое лыжников White Irbis на склоне Myler" loading="lazy">
    <img src="img/gondola_group.jpg" alt="Группа в кабине подъёмника" loading="lazy">
    <img src="img/three_top.jpg" alt="Трое лыжников на склоне" loading="lazy">
  </div>
  <p class="credit">Фото / Photo: White Irbis</p>
</div></section>

<section class="price" id="price"><div class="wrap">
  <div>
    <span class="eyebrow" style="color:var(--eye-ink)">{t("Цена", "Price", "Գին")}</span>
    <div class="big">{price}<small>{t("с человека", "per person", "մեկ անձի համար")}<span class="fx" style="display:block;font-family:var(--body);font-size:16px;font-weight:500;letter-spacing:0;text-transform:none;opacity:.8;margin-top:8px">{t("≈ 4 600 ₽ · ≈ €48", "≈ €48 · ≈ 4,600 ₽", "≈ 4 600 ₽ · ≈ €48")}</span></small></div>
    <ul>
      <li><b>{t("Ближайший выезд: воскресенье, 27 декабря", "Next trip: Sunday, 27 December", "Մոտակա մեկնումը՝ կիրակի, դեկտեմբերի 27")}</b></li>
      <li>{t("Трансфер, гид, помощь со снаряжением и запись к инструктору включены", "Transfer, guide, gear help and instructor booking included", "Տրանսֆերը, գիդը, հանդերձանքի օգնությունը և հրահանգչի մոտ գրանցումը ներառված են")}</li>
      <li>{t("Ски-пасс, прокат и урок оплачиваются на месте", "Ski pass, rental and lesson paid on site", "Սքի-պասը, վարձույթը և դասը՝ տեղում")}</li>
      <li>{t("Группа от 3 человек", "Groups of 3 or more", "Խումբ՝ 3 հոգուց")}</li>
    </ul>
  </div>
  <div class="contact">
    <h3>{t("Едем кататься?", "Coming skiing?", "Գնո՞ւմ ենք սահելու")}</h3>
    <p>{t("Напишите, и мы запишем вас в группу на воскресенье.", "Message us and we'll add you to the Sunday group.", "Գրեք մեզ, և կգրանցենք կիրակնօրյա խմբում։")}</p>
    {WA}
  </div>
</div></section>

<footer><div class="wrap">White Irbis · whiteirbis.am · +374 91 470 331<br>{t("Ещё у нас: ", "Also from us: ", "Նաև մեզ մոտ՝ ")}<a href="../ski/">{t("Горные лыжи с нуля, 7 дней", "Skiing from scratch, 7 days", "Լեռնադահուկ զրոյից, 7 օր")}</a> · <a href="../dolmatur/">{t("Долма-тур", "Dolma tour", "Տոլմա-տուր")}</a><br>{t("Фото в шапке: Myler Mountain Resort. Остальные фото и видео из архива White Irbis.", "Header photo: Myler Mountain Resort. All other photos and video are from the White Irbis archive.", "Վերնագրի լուսանկարը՝ Myler Mountain Resort։ Մնացած լուսանկարներն ու տեսանյութը White Irbis-ի արխիվից են։")}</div></footer>

'''
script = script.replace("{ru:'Здравствуйте! Хочу на Долма-тур 15 ноября',en:'Hi! I would like to join the Dolma tour on 15 November',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել Տոլմա-տուրին նոյեմբերի 15-ին'}",
  "{ru:'Здравствуйте! Хочу на «Выхи на лыжах» 27 декабря',en:'Hi! I would like to join the ski day on 27 December',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել դեկտեմբերի 27-ի դահուկային օրվան'}")
script = script.replace("{ru:'Долма-тур — White Irbis',en:'Dolma tour — White Irbis',hy:'Տոլմա-տուր — White Irbis'}",
  "{ru:'Выхи на лыжах · White Irbis',en:'Weekend on skis · White Irbis',hy:'Հանգստյան օր դահուկներով · White Irbis'}")
assert 'Долма' not in script and 'Dolma' not in script
SV_JS = "<script>(function(){var hover=window.matchMedia('(hover:hover)').matches,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;function play(el,v){var p=v.play();if(p&&p.catch)p.catch(function(){});el.classList.add('on')}function stop(el,v){v.pause();el.classList.remove('on')}[].forEach.call(document.querySelectorAll('.hv'),function(el){var v=el.querySelector('video');el.addEventListener('mouseenter',function(){play(el,v)});el.addEventListener('mouseleave',function(){stop(el,v)});el.addEventListener('click',function(){el.classList.contains('on')?stop(el,v):play(el,v)});if(!hover&&!reduce&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){e.intersectionRatio>.6?play(el,v):stop(el,v)})},{threshold:[0,.6]}).observe(el)}})})();</script>"
HERO_JS = "<script>(function(){var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches,hover=window.matchMedia('(hover:hover)').matches;var h=document.querySelector('.hero'),v=h&&h.querySelector('.hero-media video'),m=h&&h.querySelector('.hero-media');if(!v)return;function play(){var p=v.play();if(p&&p.catch)p.catch(function(){});h.classList.add('on')}function stop(){v.pause();h.classList.remove('on')}if(hover){h.addEventListener('mousemove',function(e){var r=m.getBoundingClientRect();if(e.clientX>=r.left){h.classList.contains('on')||play()}else if(h.classList.contains('on'))stop()});h.addEventListener('mouseleave',stop)}else if(!reduce){setTimeout(play,2500)}})();</script>"
out = head + body_start + body + script.replace('</body>', HERO_JS + SV_JS + '</body>')
(R / 'gornolyzhka/index.html').write_text(out, encoding='utf-8')
print('ok', len(out))
