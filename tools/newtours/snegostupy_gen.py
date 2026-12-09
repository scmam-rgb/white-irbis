"""Builds snegostupy/index.html (one-day snowshoe walk) from the dolmatur page shell.
Run: python3 tools/newtours/snegostupy_gen.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[2]
src = (R / 'dolmatur/index.html').read_text(encoding='utf-8')

def t(ru, en, hy):
    return f'<span lang="ru">{ru}</span><span lang="en">{en}</span><span lang="hy">{hy}</span>'

head = src[:src.find('<body')]
desc = 'Мы и снегоступы: один день в зимних горах Армении из Еревана. Снегоступы, палки, трансфер, чай с сухофруктами и проводник, 30 000 ֏. Группы от 2 человек.'
head = re.sub(r'<title>.*?</title>', '<title>Мы и снегоступы — White Irbis</title>', head)
head = re.sub(r'(og:title" content=")[^"]*', r'\1Мы и снегоступы — White Irbis', head)
head = re.sub(r'(og:description" content=")[^"]*', r'\1' + desc, head)
head = head.replace('https://whiteirbis.am/dolmatur/', 'https://whiteirbis.am/snegostupy/')
head = re.sub(r'(apple-mobile-web-app-title" content=")[^"]*', r'\1Снегоступы', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\1' + desc, head)
extra = '<style id="soon-css">.soon{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:0;margin-top:14px;border-radius:18px;overflow:hidden;background:#121212;color:#f4ede6;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.18)}.soon img{width:100%;height:100%;object-fit:cover;display:block}.soon .sb{display:flex;flex-direction:column;justify-content:center;gap:12px;padding:24px 26px}.soon b{font-family:var(--display,Oswald),sans-serif;text-transform:uppercase;font-size:26px;line-height:1.1;color:#FAEB0F}.soon .sp{font-weight:700;font-size:18px}.soon-n{margin-top:12px;opacity:.8}@media(max-width:760px){.soon{grid-template-columns:1fr}.soon img{aspect-ratio:1200/630;height:auto}}</style><style id="gl">.plan li{grid-template-columns:104px 1fr}@media(min-width:901px){html .hero h1{font-size:min(7.4vw,96px)!important}}.hero-media video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s}.hero.on .hero-media video{opacity:1}.svids{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}.svids figure{margin:0}.hv{position:relative;display:block;overflow:hidden;border-radius:14px;cursor:pointer}.hv img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block}.hv video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .45s;pointer-events:none}.hv.on video{opacity:1}.hv i{position:absolute;right:10px;bottom:10px;width:34px;height:34px;border-radius:50%;background:rgba(18,18,18,.62);transition:opacity .3s}.hv i::after{content:"";position:absolute;left:13px;top:10px;border-left:11px solid #FAEB0F;border-top:7px solid transparent;border-bottom:7px solid transparent}.hv.on i{opacity:0}.svids figcaption{font-size:15px;margin-top:8px;opacity:.85}@media(max-width:700px){.svids{grid-template-columns:1fr}}.reel{margin:0;display:flex;justify-content:center}.reel video{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:18px;background:#121212;display:block;box-shadow:0 10px 40px rgba(0,0,0,.25)}</style>'
head = head.replace('</head>', extra + '</head>')

body_start = src[src.find('<body'):src.find('<section class="hero"')]
tail = src[src.find('<footer>'):]
script = tail[tail.find('<script>'):]

price = '<span lang="ru">30 000 ֏</span><span lang="en">30,000 AMD</span><span lang="hy">30 000 ֏</span>'
WA = src[src.find('<div class="msg">'):src.find('</dl>', src.find('<div class="msg">')) + 5]

body = f"""
<section class="hero" id="top">
  <div class="hero-media" aria-hidden="true"><img src="img/duo_snowshoes.jpg" alt="" style="object-position:62% 50%"><video src="vid/redjacket.mp4" muted loop playsinline preload="metadata"></video></div>
  <div class="wrap">
    <span class="alt">{t("Из Еревана · 1 день · зимний сезон", "From Yerevan · 1 day · winter season", "Երևանից · 1 օր · ձմեռային սեզոն")}</span>
    <h1>{t("Мы и <em>снегоступы</em>", "Us and <em>snowshoes</em>", "Մենք և <em>ձնաքայլեր</em>")}</h1>
    <p class="sub">{t("Один день в зимних горах Армении. На снегоступах идём по глубокому снегу и не проваливаемся, поднимаемся в горы, а на привале пьём горячий травяной чай с армянскими сухофруктами.",
                    "A day in Armenia's winter mountains. On snowshoes we walk over deep snow without sinking, climb into the hills and stop for hot herbal tea with Armenian dried fruit.",
                    "Մեկ օր Հայաստանի ձմեռային լեռներում։ Ձնաքայլերով քայլում ենք խորը ձյան վրայով՝ առանց խրվելու, բարձրանում ենք լեռներ, իսկ դադարին խմում ենք տաք բուսական թեյ հայկական չրերով։")}</p>
    <div class="row"><a class="cta" href="#price">{t("Хочу в горы", "Book a spot", "Գրանցվել")}</a><span class="price-chip">{price}<small lang="ru">с человека</small><small lang="en">per person</small><small lang="hy">մեկ անձի համար</small></span></div>
  </div>
</section>

<section class="facts"><div class="wrap"><dl>
  <div><dt>{t("Когда", "When", "Երբ")}</dt><dd>{t("Зимой, по запросу", "Winter, on request", "Ձմռանը՝ ըստ հարցման")}</dd></div>
  <div><dt>{t("Маршрут", "Route", "Երթուղի")}</dt><dd>{t("5–8 км · ↑ 300–500 м", "5–8 km · ↑ 300–500 m", "5–8 կմ · ↑ 300–500 մ")}</dd></div>
  <div><dt>{t("Группа", "Group", "Խումբ")}</dt><dd>{t("от 2 человек", "2+ people", "2 հոգուց")}</dd></div>
  <div><dt>{t("Опыт", "Experience", "Փորձ")}</dt><dd>{t("Не нужен", "Not needed", "Պետք չէ")}</dd></div>
</dl></div></section>

<section id="soon" style="padding:40px 0 8px"><div class="wrap">
  <span class="eyebrow">{t("Ближайшие выходы", "Upcoming trips", "Մոտակա արշավները")}</span>
  <a class="soon" href="../avuts-tar/" data-end="2026-12-13">
    <img src="../img/cards/avuts-tar-ru.jpg" lang="ru" alt=""><img src="../img/cards/avuts-tar-en.jpg" lang="en" alt=""><img src="../img/cards/avuts-tar-hy.jpg" lang="hy" alt="">
    <span class="sb"><b>{t("Вс, 13 декабря · Снегоступы и хинкали", "Sun, 13 December · Snowshoes and khinkali", "Կիր., դեկտեմբերի 13 · Ձնաքայլեր և խինկալի")}</b>
    <span>{t("Идём из Гарни по краю ущелья Азата к монастырю Авуц Тар, а после спуска едим хинкали. Сбор в 9:00 у Мегамолла в Нор-Норке.", "We walk from Garni along the rim of the Azat gorge to Havuts Tar monastery, and have khinkali once we are back down. Meet at 9:00 at Megamall in Nor Nork.", "Գառնիից Ազատի կիրճի եզրով գնում ենք Հավուց Թառ վանք, իսկ իջնելուց հետո խինկալի ենք ուտում։ Հավաքը 9:00-ին Մեգամոլի մոտ է, Նոր Նորքում։")}</span>
    <span class="sp">28 000 ֏ · {t("подробнее →", "details →", "մանրամասն →")}</span></span>
  </a>
  <p class="soon-n">{t("Хотите в другой день или по другому маршруту? Напишите нам, соберём группу.", "Want another day or another route? Message us and we'll put a group together.", "Ուզո՞ւմ եք այլ օր կամ այլ երթուղի։ Գրեք մեզ, խումբ կհավաքենք։")}</p>
</div></section>

<section class="next" id="video"><div class="wrap">
  <figure class="reel"><video src="vid/walk2.mp4" poster="img/walk2_p.jpg" controls muted playsinline loop preload="metadata"></video></figure>
  <div>
    <span class="eyebrow">{t("Как это", "What it's like", "Ինչպես է")}</span>
    <h2 class="h2">{t("Идём по снегу, а не в снегу", "Walking on the snow, not in it", "Քայլում ենք ձյան վրայով, ոչ թե ձյան մեջ")}</h2>
    <p class="lead">{t("Снегоступы распределяют вес, и там, где без них проваливаешься по колено, вы спокойно идёте вверх. По пути проводник рассказывает о местах, людях и истории Армении, о том, как устроены эти горы.",
                     "Snowshoes spread your weight, so where you'd sink to the knee you simply walk on. Along the way the guide tells you about the places, people and history of Armenia and how these mountains came to be.",
                     "Ձնաքայլերը բաշխում են քաշը, և այնտեղ, որտեղ առանց դրանց մինչև ծնկները կխրվեիք, դուք հանգիստ քայլում եք վեր։ Ճանապարհին գիդը պատմում է վայրերի, մարդկանց և Հայաստանի պատմության մասին։")}</p>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <span class="eyebrow">{t("Как это происходит", "How it goes", "Ինչպես է անցնում")}</span>
  <h2 class="h2">{t("Без постановки, как есть", "No staging, just as it is", "Առանց բեմադրության՝ ինչպես կա")}</h2>
  <div class="svids"><figure><span class="hv"><img src="img/deep_snow.jpg" alt="" loading="lazy"><video src="vid/deep.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Свежий снег по колено, идём своей тропой", "Knee-deep fresh snow, breaking our own trail", "Թարմ ձյուն մինչև ծնկներ՝ բացում ենք մեր արահետը")}</figcaption></figure><figure><span class="hv"><img src="img/putting_on.jpg" alt="" loading="lazy"><video src="vid/redjacket.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Надеваем снегоступы и вперёд", "Snowshoes on and off we go", "Հագնում ենք ձնաքայլերը և առաջ")}</figcaption></figure><figure><span class="hv"><img src="img/group_selfie.jpg" alt="" loading="lazy"><video src="vid/guide.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Гид всё время с группой", "The guide is with the group all the way", "Գիդը միշտ խմբի հետ է")}</figcaption></figure><figure><span class="hv"><img src="img/plateau_trio.jpg" alt="" loading="lazy"><video src="vid/walk2.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Идём цепочкой по тропе", "Single file along the trail", "Քայլում ենք շարքով արահետով")}</figcaption></figure><figure><span class="hv"><img src="img/clouds.jpg" alt="" loading="lazy"><video src="vid/view.mp4" muted loop playsinline preload="none" aria-hidden="true"></video><i aria-hidden="true"></i></span><figcaption>{t("Привал: дышим и смотрим вокруг", "A stop to breathe and look around", "Դադար՝ շնչում ենք և նայում շուրջը")}</figcaption></figure></div>
</div></section>

<section id="program"><div class="wrap">
  <div class="gal" style="margin:0 0 48px">
    <img src="img/deep_snow.jpg" alt="Без снегоступов по колено в снегу" loading="lazy" style="object-position:50% 70%">
    <img src="img/putting_on.jpg" alt="Проводник помогает надеть снегоступы" loading="lazy">
    <img src="img/group_selfie.jpg" alt="Группа White Irbis на зимнем маршруте" loading="lazy">
  </div>
  <span class="eyebrow">{t("Маршруты", "Routes", "Երթուղիներ")}</span>
  <h2 class="h2">{t("Куда идём — решает снег", "The snow picks the route", "Երթուղին ընտրում է ձյունը")}</h2>
  <p class="lead">{t("Маршрут выбираем по погоде и состоянию снега в горах: склоны Арагаца, хребты, вершины Тегенис, Атис и другие. Панорамы зимней Армении будут на любом из них.", "We choose the route by the weather and snow: the Aragats slopes, the ridges, Teghenis, Atis and other peaks. Every option comes with wide views of winter Armenia.", "Երթուղին ընտրում ենք ըստ եղանակի և ձյան վիճակի՝ Արագածի լանջեր, լեռնաշղթաներ, Թեղենիս, Աթիս և այլ գագաթներ։ Ձմեռային Հայաստանի համայնապատկերները կլինեն ցանկացածում։")}</p>
  <div class="who">
    <div><h3>{t("Склоны Арагаца", "Aragats slopes", "Արագածի լանջեր")}</h3><p>{t("Высокогорное плато и широкие снежные склоны самой высокой горы Армении.", "High plateau and wide snowy slopes of Armenia's highest mountain.", "Հայաստանի ամենաբարձր լեռան բարձրադիր սարահարթն ու լայն ձյունապատ լանջերը։")}</p></div>
    <div><h3>{t("Цахкуняцский хребет", "Tsaghkunyats ridge", "Ծաղկունյաց լեռնաշղթա")}</h3><p>{t("Мягкие хребты над Цахкадзором, вершина Тегенис.", "Gentle ridges above Tsaghkadzor and Mount Teghenis.", "Մեղմ լեռնաշղթաներ Ծաղկաձորի վերևում, Թեղենիս գագաթ։")}</p></div>
    <div><h3>{t("Гегамский хребет", "Geghama ridge", "Գեղամա լեռնաշղթա")}</h3><p>{t("Вулканические вершины и снежные поля к востоку от Еревана.", "Volcanic summits and snowfields east of Yerevan.", "Հրաբխային գագաթներ և ձնադաշտեր Երևանից արևելք։")}</p></div>
  </div>
  <div class="gal">
    <img src="img/clouds.jpg" alt="Снежные холмы над морем облаков, вдали Арарат" loading="lazy">
    <img src="img/sun_duo.jpg" alt="Двое на зимней вершине, вдали Арарат" loading="lazy">
    <img src="img/plateau_trio.jpg" alt="Группа на снежном плато Арагаца" loading="lazy">
  </div>
  <p class="credit">Фото / Photo: White Irbis</p>
</div></section>

<section class="inc" id="included"><div class="wrap">
  <span class="eyebrow">{t("Что входит", "What's included", "Ինչ է ներառված")}</span>
  <h2 class="h2">{t("Снаряжение наше, одежда ваша", "Our gear, your clothes", "Սարքավորումը մերն է, հագուստը՝ ձերը")}</h2>
  <div class="inc-grid">
    <div><h3>{t("Входит в 30 000 ֏", "Included", "Ներառված է")}</h3><ul>
      <li>{t("Трансфер из Еревана и обратно", "Transfer from Yerevan and back", "Տրանսֆեր Երևանից և հետ")}</li>
      <li>{t("Снегоступы и треккинговые палки", "Snowshoes and trekking poles", "Ձնաքայլեր և արշավային ձողեր")}</li>
      <li>{t("Горячий травяной чай, перекус и армянские сухофрукты на привале", "Hot herbal tea, snacks and Armenian dried fruit at the stop", "Տաք բուսական թեյ, թեթև նախուտեստ և հայկական չրեր դադարին")}</li>
      <li>{t("Проводник White Irbis на всём маршруте", "A White Irbis guide for the whole route", "White Irbis-ի գիդը ամբողջ երթուղում")}</li>
    </ul></div>
    <div class="no"><h3>{t("Взять с собой", "Bring", "Վերցրեք ձեզ հետ")}</h3><ul>
      <li>{t("Тёплую одежду, защищающую от снега и ветра", "Warm clothes that keep out snow and wind", "Տաք հագուստ՝ ձյունից և քամուց պաշտպանող")}</li>
      <li>{t("Непромокаемые ботинки и гамаши (бахилы) от снега", "Waterproof boots and snow gaiters", "Անջրանցիկ կոշիկներ և ձյան գետրեր")}</li>
      <li>{t("Шапку, перчатки, солнцезащитные очки, бафф", "Hat, gloves, sunglasses, buff", "Գլխարկ, ձեռնոցներ, արևային ակնոց, բաֆ")}</li>
      <li>{t("По желанию: запасные носки и тёплый слой. Полный список пришлём при записи", "Optional: spare socks and a warm layer. Full list sent when you book", "Ցանկությամբ՝ պահեստային գուլպաներ և տաք շերտ։ Ամբողջական ցանկը կուղարկենք գրանցվելիս")}</li>
    </ul></div>
  </div>
</div></section>

<section id="who"><div class="wrap">
  <span class="eyebrow">{t("Для кого", "Who it's for", "Ում համար է")}</span>
  <h2 class="h2">{t("Зима, которую видно не из окна", "Winter seen from outside the window", "Ձմեռ, որը տեսնում եք ոչ պատուհանից")}</h2>
  <div class="who">
    <div><h3>{t("Новичкам", "Beginners", "Սկսնակներին")}</h3><p>{t("Опыт ходьбы на снегоступах не нужен, научим за пять минут.", "No snowshoe experience needed, we'll show you in five minutes.", "Ձնաքայլերով քայլելու փորձ պետք չէ. կսովորեցնենք հինգ րոպեում։")}</p></div>
    <div><h3>{t("Путешественникам", "Travellers", "Ճանապարհորդներին")}</h3><p>{t("Тем, кто ходил в походы летом и хочет увидеть те же горы под снегом.", "If you've hiked in summer and want to see the same mountains under snow.", "Նրանց, ովքեր ամռանը արշավների են գնացել և ուզում են նույն լեռները տեսնել ձյան տակ։")}</p></div>
    <div><h3>{t("Важно", "Note", "Կարևոր է")}</h3><p>{t("Нужна неплохая физическая форма и готовность к небольшой нагрузке.", "You need reasonable fitness and to be ready for some effort.", "Անհրաժեշտ է լավ ֆիզիկական վիճակ և պատրաստ լինել փոքր ծանրաբեռնվածության։")}</p></div>
  </div>
  <div class="gal">
    <img src="img/group_santa.jpg" alt="Новогодняя группа White Irbis в снегу" loading="lazy" style="object-position:50% 60%">
    <img src="img/tea_stop.jpg" alt="Привал с чаем на снегу" loading="lazy">
    <img src="img/duo_snowshoes.jpg" alt="Двое на снегоступах у вершины" loading="lazy">
  </div>
  <p class="credit">Фото / Photo: White Irbis</p>
</div></section>

<section class="price" id="price"><div class="wrap">
  <div>
    <span class="eyebrow" style="color:var(--eye-ink)">{t("Цена", "Price", "Գին")}</span>
    <div class="big">{price}<small>{t("с человека", "per person", "մեկ անձի համար")}<span class="fx" style="display:block;font-family:var(--body);font-size:16px;font-weight:500;letter-spacing:0;text-transform:none;opacity:.8;margin-top:8px">{t("≈ 6 800 ₽ · ≈ €70", "≈ €70 · ≈ 6,800 ₽", "≈ 6 800 ₽ · ≈ €70")}</span></small></div>
    <ul>
      <li><b>{t("Зимний сезон, даты по запросу", "Winter season, dates on request", "Ձմեռային սեզոն, ամսաթվերը՝ ըստ հարցման")}</b></li>
      <li>{t("Трансфер, снегоступы, палки, чай с перекусом и проводник включены", "Transfer, snowshoes, poles, tea with snacks and guide included", "Տրանսֆերը, ձնաքայլերը, ձողերը, թեյը և գիդը ներառված են")}</li>
      <li>{t("Группа от 2 человек", "Groups of 2 or more", "Խումբ՝ 2 հոգուց")}</li>
    </ul>
  </div>
  <div class="contact">
    <h3>{t("Идём в горы?", "Coming along?", "Գնո՞ւմ ենք լեռներ")}</h3>
    <p>{t("Напишите — подберём день и маршрут под вашу группу.", "Message us and we'll pick a day and route for your group.", "Գրեք մեզ՝ կընտրենք օր և երթուղի ձեր խմբի համար։")}</p>
    {WA}
  </div>
</div></section>

<footer><div class="wrap">White Irbis · whiteirbis.am · +374 91 470 331<br>{t("Ещё у нас: ", "Also from us: ", "Նաև մեզ մոտ՝ ")}<a href="../gornolyzhka/">{t("Горнолыжка в субботу", "Saturday ski day", "Դահուկներ շաբաթ օրը")}</a> · <a href="../aragats-yug/">{t("Арагац, Южная вершина", "Aragats, South peak", "Արագած, Հարավային գագաթ")}</a><br>{t("Фото и видео из архива White Irbis.", "Photos and video from the White Irbis archive.", "Լուսանկարներն ու տեսանյութը White Irbis-ի արխիվից են։")}</div></footer>

"""
script = script.replace("{ru:'Здравствуйте! Хочу на Долма-тур 15 ноября',en:'Hi! I would like to join the Dolma tour on 15 November',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել Տոլմա-տուրին նոյեմբերի 15-ին'}",
  "{ru:'Здравствуйте! Хочу на «Мы и снегоступы»',en:'Hi! I would like to join the snowshoe walk',hy:'Բարև Ձեզ։ Ուզում եմ մասնակցել ձնաքայլերով արշավին'}")
script = script.replace("{ru:'Долма-тур — White Irbis',en:'Dolma tour — White Irbis',hy:'Տոլմա-տուր — White Irbis'}",
  "{ru:'Мы и снегоступы — White Irbis',en:'Us and snowshoes — White Irbis',hy:'Մենք և ձնաքայլեր — White Irbis'}")
assert 'Долма' not in script and 'Dolma' not in script
SV_JS = "<script>(function(){var hover=window.matchMedia('(hover:hover)').matches,reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;function play(el,v){var p=v.play();if(p&&p.catch)p.catch(function(){});el.classList.add('on')}function stop(el,v){v.pause();el.classList.remove('on')}[].forEach.call(document.querySelectorAll('.hv'),function(el){var v=el.querySelector('video');el.addEventListener('mouseenter',function(){play(el,v)});el.addEventListener('mouseleave',function(){stop(el,v)});el.addEventListener('click',function(){el.classList.contains('on')?stop(el,v):play(el,v)});if(!hover&&!reduce&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){e.intersectionRatio>.6?play(el,v):stop(el,v)})},{threshold:[0,.6]}).observe(el)}})})();</script>"
HERO_JS = "<script>(function(){var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches,hover=window.matchMedia('(hover:hover)').matches;var h=document.querySelector('.hero'),v=h&&h.querySelector('.hero-media video'),m=h&&h.querySelector('.hero-media');if(!v)return;function play(){var p=v.play();if(p&&p.catch)p.catch(function(){});h.classList.add('on')}function stop(){v.pause();h.classList.remove('on')}if(hover){h.addEventListener('mousemove',function(e){var r=m.getBoundingClientRect();if(e.clientX>=r.left){h.classList.contains('on')||play()}else if(h.classList.contains('on'))stop()});h.addEventListener('mouseleave',stop)}else if(!reduce){setTimeout(play,2500)}})();</script>"
out = head + body_start + body + script.replace('</body>', HERO_JS + SV_JS + '<script>(function(){var d=new Date().toISOString().slice(0,10);[].forEach.call(document.querySelectorAll(\'.soon[data-end]\'),function(a){if(a.dataset.end<d){var s=a.closest(\'section\');if(s)s.remove()}})})();</script>' + '</body>')
(R / 'snegostupy/index.html').write_text(out, encoding='utf-8')
print('ok', len(out))
