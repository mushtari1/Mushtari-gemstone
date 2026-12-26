"""Builds mushtarigemjewller.com: the home page and one SEO page per gemstone.
User 2026-12-26: "aisi website bana do" (layout like the shop he sent: dark header, side menu, round stone
pictures with buttons, WhatsApp button) "aur Google pe gemstone likhe to meri website top pe aani chahiye".
Own content only: our own stone photos (stones/), our own words, no prices ("Price: WhatsApp karein"),
no claims that a stone changes fate, health or money.
Run:  python3 tools/build_site.py   (from the repo root). It rewrites index.html, gemstones/*/index.html,
sitemap.xml and robots.txt. Edit the data below, then run it again."""
import json, os, datetime, html

SITE = "https://mushtarigemjewller.com"
WA = "923251556666"
PHONE = "0325-1556666"
EMAIL = "mushtrigemstone@gmail.com"
TODAY = datetime.date.today().isoformat()
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------- stone data (gemmological facts only)
# slug, English, Urdu, local name, colours, family, Mohs, sources, birth month, zodiac (traditional), care, check, about
STONES = [
 dict(slug="aqeeq", img="aqeeq", en="Aqeeq (Agate)", ur="عقیق", local="Aqeeq", color=["red", "black", "white"],
      family="Chalcedony (Quartz family)", mohs="6.5 – 7", src="Yemen, Iran, India, Brazil",
      shades="Laal, bhoora (brown), dhaaridaar (banded), kaala aur safaid",
      about="Aqeeq quartz khandan ka ek mazboot pathar hai jo hazaron saal se angoothi aur tasbeeh mein istemal hota hai. Musalman duniya mein Yemeni aur Irani aqeeq khaas tor par mashhoor hain.",
      check="Bazaar mein aksar rang charhaya hua (dyed) aqeeq milta hai. Asli aqeeq mein qudrati lakeerein aur halka sa farq hota hai, bilkul ek jaisa chamakdaar rang shak ki baat hai.",
      care="Mazboot pathar hai; sabun wale neem garam paani aur naram brush se saaf karein."),
 dict(slug="amethyst", img="amethyst", en="Amethyst", ur="ایمیتھسٹ (جمنی)", local="Jamuni Pathar", color=["purple"],
      family="Quartz", mohs="7", src="Brazil, Uruguay, Zambia", month="February",
      shades="Halka lavender se gehra jamni (purple)",
      about="Amethyst jamni rang ka quartz hai aur February ka birthstone mana jata hai. Apne khoobsurat rang ki wajah se angoothi aur pendant dono mein pasand kiya jata hai.",
      check="Gehri dhoop mein der tak rakhne se rang halka ho sakta hai. Bilkul saaf, sasta aur bohat bara pathar kabhi kabhi glass ya lab-made hota hai.",
      care="Tez dhoop aur garmi se bachayein; naram kapre se saaf karein."),
 dict(slug="aquamarine", img="aquamarine", en="Aquamarine", ur="ایکوامرین", local="Aquamarine", color=["blue"],
      family="Beryl", mohs="7.5 – 8", src="Pakistan (Gilgit-Baltistan), Brazil, Nigeria, Madagascar", month="March",
      shades="Halka aasmani se samandari neela",
      about="Aquamarine beryl khandan ka pathar hai, yani zamurrad ka rishtedaar. Pakistan ke shimali ilaqon, khaas tor par Gilgit-Baltistan, se duniya ke behtareen aquamarine nikalte hain.",
      check="Blue topaz aur glass is se milte julte hain. Gemologist refractometer se asaani se farq bata deta hai.",
      care="Achha mazboot pathar hai; jhatke aur tez chot se bachayein."),
 dict(slug="blue-sapphire", img="blue-sapphire", en="Blue Sapphire (Neelam)", ur="نیلم", local="Neelam", color=["blue"],
      family="Corundum", mohs="9", src="Sri Lanka (Ceylon), Kashmir, Myanmar, Madagascar, Thailand", month="September",
      zodiac=["Capricorn", "Aquarius"],
      shades="Halka neela se gehra shahi neela",
      about="Neelam corundum khandan ka pathar hai jo heere ke baad sab se sakht pathron mein se hai. Ceylon aur Kashmir ka neelam duniya bhar mein mashhoor hai.",
      check="Bohat se neelam garmi (heat) se treat kiye jate hain, jo aam baat hai, magar certificate mein likha hona chahiye. Glass-filled aur lab-made neelam se bachne ke liye lab certificate zaroor lein.",
      care="Bohat mazboot pathar hai; rozana pehna ja sakta hai."),
 dict(slug="cats-eye", img="cats-eye", en="Cat's Eye (Lahsunia)", ur="لہسنیا", local="Lahsunia", color=["yellow"],
      family="Chrysoberyl", mohs="8.5", src="Sri Lanka, India, Brazil",
      shades="Shehad jaisa peela, hara-peela aur bhoora",
      about="Lahsunia mein roshni ki ek patli lakeer billi ki aankh ki tarah chalti hai. Ise chatoyancy kehte hain. Asli chrysoberyl cat's eye qeemti aur mazboot hota hai.",
      check="Quartz aur glass ke sastay 'cat's eye' bhi milte hain. Asli chrysoberyl wazan mein bhaari aur lakeer bohat saaf hoti hai; certificate se tasdeeq karein.",
      care="Mazboot pathar hai; naram kapre se saaf karein."),
 dict(slug="citrine", img="citrine", en="Citrine", ur="سٹرین", local="Sunehri Pathar", color=["yellow"],
      family="Quartz", mohs="7", src="Brazil, Bolivia, Madagascar", month="November",
      shades="Halka peela, sunehra aur narangi",
      about="Citrine peele aur sunehre rang ka quartz hai aur November ka birthstone mana jata hai. Pukhraj ke muqable mein halka aur aam pathar hai.",
      check="Bazaar ka zyada tar citrine garam kiye gaye amethyst se banta hai. Isay kabhi kabhi 'pukhraj' keh kar becha jata hai; pukhraj (yellow sapphire) bilkul alag aur sakht pathar hai.",
      care="Tez dhoop aur garmi se bachayein."),
 dict(slug="diamond", img="diamond", en="Diamond (Heera)", ur="ہیرا", local="Heera", color=["white"],
      family="Carbon", mohs="10", src="Botswana, Russia, Canada, South Africa", month="April", zodiac=["Taurus", "Libra"],
      shades="Be-rang (colourless) se halka peela; nadir rangeen heere bhi hote hain",
      about="Heera duniya ka sab se sakht qudrati pathar hai. Is ki qadar 4C se tay hoti hai: cut, color, clarity aur carat.",
      check="Cubic zirconia aur moissanite heere jaise dikhte hain. Asli heere ke liye GIA ya kisi mustanad lab ka certificate aur diamond tester zaroori hai.",
      care="Sakht hai magar tez chot se kinara toot sakta hai; alag dabbi mein rakhein."),
 dict(slug="durr-e-najaf", img="durr-e-najaf", en="Durr-e-Najaf (Clear Quartz)", ur="درِ نجف", local="Durr-e-Najaf", color=["white"],
      family="Quartz (rock crystal)", mohs="7", src="Brazil, Pakistan, Madagascar (naam Najaf, Iraq se mashhoor hua)",
      shades="Shaffaf, paani jaisa saaf",
      about="Durr-e-Najaf shaffaf quartz (rock crystal) hai. Is ka naam Najaf ki nisbat se mashhoor hua aur yeh angoothi ke liye bohat pasand kiya jata hai.",
      check="Glass bhi bilkul saaf dikhta hai. Asli quartz haath mein thanda mehsoos hota hai aur andar halki qudrati nishaniyan ho sakti hain; gemologist se tasdeeq karein.",
      care="Mazboot pathar hai; sabun wale paani se saaf karein."),
 dict(slug="emerald", img="emerald", en="Emerald (Zamurrad)", ur="زمرد", local="Zamurrad / Panna", color=["green"],
      family="Beryl", mohs="7.5 – 8", src="Colombia, Zambia, Brazil, Pakistan (Swat)", month="May", zodiac=["Gemini", "Virgo"],
      shades="Halka hara se gehra hara",
      about="Zamurrad beryl khandan ka hara pathar hai. Pakistan ka Swat ka zamurrad apne gehre hare rang ki wajah se duniya mein jana jata hai.",
      check="Zamurrad mein andar qudrati nishaniyan (jardin) aam hain. Aksar is mein tail (oil) lagaya jata hai, yeh certificate mein likha hona chahiye. Bilkul saaf aur sasta zamurrad aksar glass ya lab-made hota hai.",
      care="Garam paani, ultrasonic cleaner aur jhatke se bachayein; naram kapre se saaf karein."),
 dict(slug="garnet", img="garnet", en="Garnet", ur="گارنیٹ", local="Garnet", color=["red"],
      family="Garnet group", mohs="6.5 – 7.5", src="India, Sri Lanka, Africa, Pakistan", month="January",
      shades="Gehra laal, unnabi aur narangi-laal",
      about="Garnet gehre laal rang ka pathar hai aur January ka birthstone mana jata hai. Is ki kai qismein hain jaise almandine, pyrope aur hessonite (gomed).",
      check="Laal glass is se milta hai. Asli garnet ki chamak aur wazan alag hota hai; gemologist se check karwayein.",
      care="Achha mazboot pathar hai; naram kapre se saaf karein."),
 dict(slug="opal", img="opal", en="Opal", ur="اوپل", local="Opal", color=["white"],
      family="Opal (hydrated silica)", mohs="5.5 – 6.5", src="Australia, Ethiopia, Mexico", month="October", zodiac=["Taurus", "Libra"],
      shades="Safaid, kaala aur aag jaisa narangi, andar rang barangi chamak (play of colour)",
      about="Opal ki khaas baat is ke andar ki rang barangi chamak hai jo har zaviye se badalti hai. Yeh October ka birthstone mana jata hai.",
      check="Doublet aur triplet (patli tah chipka kar banaye gaye) opal aam hain. Lab-made opal bhi hota hai; certificate aur side se dekhna zaroori hai.",
      care="Naram pathar hai; garmi, khushki aur chot se bachayein, kimiyai cheezon se door rakhein."),
 dict(slug="pearl", img="pearl", en="Pearl (Moti)", ur="موتی", local="Moti", color=["white"],
      family="Organic (nacre)", mohs="2.5 – 4.5", src="Persian Gulf (tareekhi), Japan, China, Australia", month="June", zodiac=["Cancer"],
      shades="Safaid, kreem, gulabi aur kaala",
      about="Moti pathar nahi balki seep (oyster) ke andar banne wala qudrati jauhar hai. Aaj zyada tar moti 'cultured' hain, yani insaan ki madad se seep mein banaye jate hain.",
      check="Plastic aur glass ke moti bilkul chikne hote hain; asli moti daant par halka sa khurdura (gritty) lagta hai. Natural aur cultured ka farq sirf lab bata sakti hai.",
      care="Bohat naram hai; perfume, paseene aur kimiyai cheezon se bachayein, alag kapre mein rakhein."),
 dict(slug="peridot", img="peridot", en="Peridot (Zabarjad)", ur="زبرجد", local="Zabarjad", color=["green"],
      family="Olivine", mohs="6.5 – 7", src="Pakistan (Kohistan), Myanmar, USA, China", month="August",
      shades="Zaitooni aur chamakdaar hara",
      about="Zabarjad (peridot) chamakdaar hare rang ka pathar hai. Pakistan ke Kohistan ke pahaaron se duniya ke kuch behtareen bare peridot nikle hain.",
      check="Hara glass is se milta hai. Asli peridot mein 'double refraction' ki wajah se kinare do dikhte hain; gemologist se check karwayein.",
      care="Darmiyana sakht hai; tez chot aur kimiyai cheezon se bachayein."),
 dict(slug="red-coral", img="red-coral", en="Red Coral (Moonga)", ur="مونگا", local="Moonga", color=["red"],
      family="Organic (calcium carbonate)", mohs="3 – 4", src="Mediterranean Sea (Italy), Japan", zodiac=["Aries", "Scorpio"],
      shades="Narangi-laal se gehra laal",
      about="Moonga samandar ke andar banne wala qudrati organic jauhar hai. Italy (Mediterranean) aur Japan ka moonga mashhoor hai.",
      check="Rang charha hua (dyed) bamboo coral, plastic aur glass ka nakli moonga aam hai. Lab certificate se tasdeeq karein.",
      care="Naram hai; perfume, tezab aur garam paani se bachayein."),
 dict(slug="ruby", img="ruby", en="Ruby (Yaqoot)", ur="یاقوت", local="Yaqoot / Manik", color=["red"],
      family="Corundum", mohs="9", src="Myanmar (Burma), Mozambique, Thailand, Sri Lanka, Pakistan (Hunza), Afghanistan", month="July", zodiac=["Leo"],
      shades="Gulabi-laal se gehra 'kabootar ke khoon' jaisa laal",
      about="Yaqoot (ruby) corundum khandan ka laal pathar hai, yani neelam ka bhai. Burma ka yaqoot sab se mashhoor hai aur Pakistan ki Hunza wadi se bhi achha yaqoot nikalta hai.",
      check="Bazaar mein 'glass-filled' ruby bohat aam hai jo asli yaqoot jaisa dikhta hai magar qeemat mein kuch bhi nahi. Lab certificate ke baghair mehenga yaqoot na lein.",
      care="Bohat mazboot pathar hai; rozana pehna ja sakta hai."),
 dict(slug="turquoise", img="turquoise", en="Turquoise (Feroza)", ur="فیروزہ", local="Feroza", color=["blue"],
      family="Turquoise (copper phosphate)", mohs="5 – 6", src="Iran (Nishapur), USA, China", month="December",
      shades="Aasmani neela se hara-neela, kabhi kaali ya bhoori lakeeron (matrix) ke saath",
      about="Feroza aasmani rang ka mashhoor pathar hai. Iran ke Nishapur ka Irani feroza sadiyon se duniya bhar mein sab se qeemti mana jata hai.",
      check="Rang charhaya hua howlite, plastic aur 'stabilized' feroza bohat aam hain. Asli Irani feroza ke liye bharosemand jagah aur certificate zaroori hai.",
      care="Naram aur masaam-daar (porous) hai; tail, perfume aur paani se bachayein."),
 dict(slug="yellow-sapphire", img="yellow-sapphire", en="Yellow Sapphire (Pukhraj)", ur="پکھراج", local="Pukhraj", color=["yellow"],
      family="Corundum", mohs="9", src="Sri Lanka (Ceylon), Thailand, Madagascar", zodiac=["Sagittarius", "Pisces"],
      shades="Halka nimbu jaisa peela se gehra sunehra",
      about="Pukhraj (yellow sapphire) corundum khandan ka peela pathar hai, neelam aur yaqoot ka bhai. Ceylon ka pukhraj sab se mashhoor hai.",
      check="Citrine aur yellow topaz ko aksar 'pukhraj' keh kar becha jata hai. Asli pukhraj (corundum) ki tasdeeq ke liye lab certificate zaroor lein.",
      care="Bohat mazboot pathar hai; rozana pehna ja sakta hai."),
]
COLORS = [("green", "Green", "ہرا"), ("blue", "Blue", "نیلا"), ("red", "Red", "لال"), ("yellow", "Yellow", "پیلا"),
          ("white", "White / Clear", "سفید"), ("purple", "Purple", "جامنی")]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
ZOD = [("Aries", "Hamal", "حمل"), ("Taurus", "Saur", "ثور"), ("Gemini", "Jauza", "جوزا"), ("Cancer", "Sartan", "سرطان"),
       ("Leo", "Asad", "اسد"), ("Virgo", "Sumbula", "سنبلہ"), ("Libra", "Meezan", "میزان"), ("Scorpio", "Aqrab", "عقرب"),
       ("Sagittarius", "Qaus", "قوس"), ("Capricorn", "Jadi", "جدی"), ("Aquarius", "Dalw", "دلو"), ("Pisces", "Hoot", "حوت")]
BY = {s["slug"]: s for s in STONES}
HOME_FAQ = [
 ("Kya aap ke pathar asli (natural) hain?", "Ji haan. Har pathar Muhammad Afroz (Owner & Gemologist) khud check karte hain. Order se pehle pathar ki asli photo, video, wazan aur certificate ki maloomat di jati hai."),
 ("Kya certificate milta hai?", "Qeemti pathron ke saath mustanad lab ke certificate ki rehnumai di jati hai. Jis pathar ka certificate ho, us ki copy pehle bhej di jati hai."),
 ("Price kya hai?", "Har pathar ka wazan, rang aur quality alag hoti hai, is liye price WhatsApp par batayi jati hai: 0325-1556666."),
 ("Kya aap poore Pakistan mein delivery karte hain?", "Ji haan, Karachi, Lahore, Islamabad aur Pakistan ke har shehar mein delivery hoti hai."),
 ("Kya angoothi ka custom design banta hai?", "Ji haan, mardana aur zanana angoothi aur pendant aap ki pasand aur naap ke mutabiq banaye jate hain."),
 ("Mera pathar kaun sa hai?", "Website par 'Aapka Pathar Kaun Sa Hai?' mein apni date of birth daal kar birthstone aur riwayati burj ka pathar dekhein. Yeh sirf maloomat ke liye hai; qismat ka maalik sirf Allah hai."),
]
def month_stone(m): return next(s for s in STONES if s.get("month") == m)
def zod_stone(z): return next(s for s in STONES if z in s.get("zodiac", []))
def wa(msg): return f"https://wa.me/{WA}?text=" + __import__("urllib.parse").parse.quote(msg)
E = html.escape

# ---------------------------------------------------------------- shared parts
CSS = """
:root{--ink:#1b1b1b;--muted:#6b6b6b;--bg:#faf8f4;--card:#fff;--tan:#c9a67a;--tan2:#b8915f;--gold:#d4a73a;--green:#0f5a2a;--black:#111}
*{margin:0;padding:0;box-sizing:border-box}html{scroll-behavior:smooth}
body{font-family:'Poppins',system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;padding-bottom:64px}
a{color:inherit;text-decoration:none}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1180px;margin:auto;padding:0 18px}
.ur{font-family:'Noto Nastaliq Urdu',serif;direction:rtl}
header.top{position:sticky;top:0;z-index:60;background:var(--black);height:70px;display:flex;align-items:center}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;width:100%}
.ibtn{background:none;border:0;color:#fff;cursor:pointer;width:44px;height:44px;display:flex;align-items:center;justify-content:center}
.logo{display:flex;align-items:center;gap:8px;line-height:1}
.logo b{font-family:'Cinzel',serif;font-weight:800;font-size:1.55rem;letter-spacing:1px;background:linear-gradient(180deg,#f6dc8a,#d4a73a 55%,#a8781c);-webkit-background-clip:text;background-clip:text;color:transparent}
.logo small{display:block;font-family:'Cinzel',serif;color:#d4a73a;font-size:.62rem;letter-spacing:4px;margin-top:3px}
.logo svg{width:38px;height:30px}
.dnav{display:none;gap:22px;font-size:.9rem;color:#eee}.dnav a:hover{color:var(--gold)}
@media(min-width:1000px){.dnav{display:flex}}
#drawer{position:fixed;inset:0;z-index:100;display:none}#drawer.on{display:block}
#drawer .shade{position:absolute;inset:0;background:rgba(0,0,0,.55)}
#drawer .panel{position:absolute;top:0;left:0;bottom:0;width:min(86vw,360px);background:#fff;overflow-y:auto;box-shadow:4px 0 20px rgba(0,0,0,.3)}
.search{display:flex;align-items:center;border-bottom:1px solid #eee;padding:14px 18px;gap:10px}
.search input{flex:1;border:0;font:inherit;font-size:1rem;outline:none}
.mi{display:flex;border-bottom:1px solid #eee}
.mi>a,.mi>span{flex:1;padding:15px 18px;font-weight:600}
.mi button{width:56px;border:0;border-left:1px solid #eee;background:#fff;cursor:pointer;font-size:1rem;color:#444}
.mi.open button{background:var(--tan);color:#fff}
.sub{display:none;background:#fff}.sub.on{display:block}
.sub a{display:block;padding:12px 18px 12px 30px;border-bottom:1px solid #f2f2f2;color:#666}
.sub a:hover{color:var(--tan2)}
.hero{background:radial-gradient(circle at 50% 0%,#20402b,#0b0f0c 70%);color:#fff;text-align:center;padding:46px 0 40px}
.hero h1{font-family:'Cinzel',serif;font-size:clamp(1.7rem,6vw,3rem);line-height:1.15;background:linear-gradient(180deg,#f6dc8a,#d4a73a 55%,#a8781c);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:#ddd;max-width:640px;margin:10px auto 0}.hero .ur{color:#f6dc8a;font-size:1.25rem;margin-top:8px}
.hero .gems{display:flex;justify-content:center;margin:24px 0}
.hero .gems img{width:86px;height:86px;border-radius:50%;margin:0 -8px;border:3px solid #d4a73a;object-fit:cover;box-shadow:0 8px 22px rgba(0,0,0,.6)}
.btn{display:inline-block;padding:12px 26px;border-radius:8px;font-weight:600;margin:5px;transition:.2s;cursor:pointer;border:0;font-family:inherit;font-size:.95rem}
.btn-tan{background:var(--tan);color:#1b1b1b}.btn-tan:hover{background:var(--tan2)}
.btn-wa{background:#25D366;color:#fff}.btn-line{border:1px solid #d4a73a;color:#f6dc8a;background:transparent}
.trust{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:22px auto 0;max-width:900px}
.trust div{background:#fff;border-radius:10px;padding:12px 8px;text-align:center;font-size:.8rem;box-shadow:0 2px 10px rgba(0,0,0,.06)}
.trust b{display:block;font-size:.92rem}
@media(max-width:640px){.trust{grid-template-columns:repeat(2,1fr)}}
section{padding:46px 0}
.h2{text-align:center;margin-bottom:26px}.h2 h2{font-family:'Cinzel',serif;font-size:clamp(1.4rem,4.5vw,2rem)}
.h2 p{color:var(--muted)}.h2 .ur{color:var(--tan2)}
.gridS{display:grid;grid-template-columns:repeat(2,1fr);gap:22px 18px}
@media(min-width:700px){.gridS{grid-template-columns:repeat(3,1fr)}}@media(min-width:1000px){.gridS{grid-template-columns:repeat(5,1fr)}}
.sc{text-align:center;display:block}
.sc .circ{display:block;aspect-ratio:1;border-radius:50%;background:#fff;box-shadow:0 6px 24px rgba(0,0,0,.09);overflow:hidden;padding:6px;transition:.25s}
.sc .circ img{width:100%;height:100%;object-fit:cover;border-radius:50%}
.sc:hover .circ{transform:translateY(-4px);box-shadow:0 12px 28px rgba(0,0,0,.16)}
.sc .lbl{display:block;background:var(--tan);border-radius:8px;padding:10px 6px;margin-top:12px;font-weight:600;font-size:.95rem}
.sc .lbl small{display:block;font-family:'Noto Nastaliq Urdu',serif;font-weight:500;font-size:.85rem;line-height:1.9}
.chips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.chips a,.chips span{background:#fff;border:1px solid #e5dccd;padding:8px 16px;border-radius:30px;font-size:.88rem}
.chips a:hover{border-color:var(--tan2)}
.chips a .ur{background:none;border:0;padding:0 0 0 4px;font-size:.85rem}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.box{background:#fff;border-radius:14px;padding:22px;box-shadow:0 4px 18px rgba(0,0,0,.06)}
.box h3{font-size:1.05rem;margin-bottom:6px}.box p{color:var(--muted);font-size:.9rem}
.mrow{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.mrow a{display:flex;align-items:center;gap:10px;background:#fff;border-radius:40px;padding:6px 14px 6px 6px;box-shadow:0 2px 10px rgba(0,0,0,.06);font-size:.85rem}
.mrow img{width:44px;height:44px;border-radius:50%;object-fit:cover}
.mrow b{display:block;font-size:.72rem;color:var(--tan2);letter-spacing:1px}
footer{background:var(--black);color:#ccc;padding:34px 0 20px;font-size:.88rem}
footer h4{color:#d4a73a;font-family:'Cinzel',serif;margin-bottom:10px}
footer .fc{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px}
footer a{display:block;padding:3px 0}footer a:hover{color:#d4a73a}
footer .copy{text-align:center;border-top:1px solid #333;margin-top:24px;padding-top:16px;color:#888}
.wa-float{position:fixed;right:16px;bottom:80px;width:58px;height:58px;border-radius:50%;background:#25D366;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.3);z-index:70}
.totop{position:fixed;right:22px;bottom:148px;width:46px;height:46px;border-radius:50%;background:#fff;border:0;box-shadow:0 4px 14px rgba(0,0,0,.2);cursor:pointer;z-index:70;display:none;font-size:1.2rem}
.bbar{position:fixed;left:0;right:0;bottom:0;height:64px;background:#fff;border-top:1px solid #eee;display:grid;grid-template-columns:repeat(4,1fr);z-index:80}
.bbar a{display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:.72rem;font-weight:600;color:#333;gap:2px}
.bbar svg{width:24px;height:24px}
@media(min-width:1000px){.bbar{display:none}body{padding-bottom:0}.wa-float{bottom:24px}.totop{bottom:92px}}
.hv{width:100%;border-radius:14px;display:block;box-shadow:0 8px 26px rgba(0,0,0,.18);background:#111;aspect-ratio:4/5;max-height:70vh;object-fit:cover}
.bigh{font-family:'Poppins',sans-serif;font-weight:700;font-size:clamp(1.5rem,5.5vw,2.4rem);line-height:1.25}.bigh span{color:var(--tan2)}
.hsearch{display:flex;align-items:center;background:#fff;border:1px solid #e1d8c8;border-radius:8px;padding:10px 14px;max-width:560px;margin:auto}
.hsearch input{flex:1;border:0;outline:none;font:inherit}
.stock{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.stock img{border-radius:12px;aspect-ratio:1;object-fit:cover;width:100%}
@media(min-width:900px){.stock{grid-template-columns:repeat(6,1fr)}}
  /* Rotating Mushtari (Jupiter) on both sides of the hero gems (user 2026-12-18, like the Trader site) */
  .hero{overflow-x:clip}
  .jup-row{display:flex;align-items:center;justify-content:center;gap:18px;margin:34px 0 10px}
  .jup-row .gems{margin:0}
  .jup-wing{display:flex;flex-direction:column;align-items:center;flex:0 0 auto}
  .jup-stage{position:relative;width:136px;height:136px;display:flex;align-items:center;justify-content:center}
  .jup-sphere{width:80px;height:80px;border-radius:50%;position:relative;z-index:2;
    background:repeating-linear-gradient(-18deg,#78350f 0px,#d97706 8px,#fef3c7 14px,#b45309 21px,#f59e0b 28px);
    box-shadow:inset -10px -8px 18px rgba(0,0,0,.88),0 0 30px rgba(245,158,11,.75);
    animation:jupFloat 4s ease-in-out infinite alternate,jupBands 8s linear infinite}
  .jup-sphere::after{content:'';position:absolute;width:18px;height:11px;border-radius:50%;background:#9a2d12;left:46%;top:58%;opacity:.85;box-shadow:0 0 4px #7c2d12}
  .jup-orbit{position:absolute;width:128px;height:128px;border-radius:50%;border:2px dashed rgba(251,191,36,.75);animation:jupCW 10s linear infinite;z-index:1}
  .jup-orbit::after{content:'';position:absolute;top:-5px;left:50%;width:11px;height:11px;border-radius:50%;background:#fde047;box-shadow:0 0 14px #f59e0b}
  .jup-wing.right .jup-orbit{border-color:rgba(24,160,74,.8);animation:jupCCW 9s linear infinite}
  .jup-wing.right .jup-orbit::after{top:auto;bottom:-5px;background:#4ade80;box-shadow:0 0 14px #18a04a}
  .jup-wing.right .jup-sphere{animation:jupFloat 4.5s ease-in-out infinite alternate-reverse,jupBands 8s linear infinite reverse}
  .jup-halo{position:absolute;width:136px;height:40px;border-radius:50%;border:3px solid rgba(245,158,11,.85);transform:rotate(-22deg);z-index:3;pointer-events:none;box-shadow:0 0 16px rgba(245,158,11,.55)}
  .jup-wing.right .jup-halo{transform:rotate(22deg)}
  .jup-label-old{font-family:'Cinzel',serif;font-weight:800;font-size:.8rem;color:var(--gold2);letter-spacing:1.5px;margin-top:4px}
  .jup-ur-old{font-family:'Noto Nastaliq Urdu',serif;font-size:.8rem;color:var(--yellow);line-height:1.9}
  @keyframes jupFloat{0%{transform:translateY(-3px) rotate(0deg)}100%{transform:translateY(4px) rotate(8deg)}}
  @keyframes jupBands{0%{background-position:0 0}100%{background-position:64px 0}}
  @keyframes jupCW{100%{transform:rotate(360deg)}}
  @keyframes jupCCW{100%{transform:rotate(-360deg)}}
  @media(max-width:760px){
    .jup-row{gap:2px}
    .jup-stage{transform:scale(.55);margin:-30px}
    .jup-row .gems .stone{width:62px;height:62px;margin:0 -6px}
    .jup-label-old{font-size:.6rem;letter-spacing:.5px;margin-top:0}
    .jup-ur-old{font-size:.65rem}
  }
  .ann{background:linear-gradient(90deg,#0f5a2a,#14783a,#0f5a2a);color:#f6dc8a;text-align:center;font-size:.74rem;padding:6px 8px;letter-spacing:.3px}
.kick{font-family:'Cinzel',serif;color:#d4a73a;font-size:.72rem;letter-spacing:3px;margin-bottom:8px}
.orn{display:flex;align-items:center;justify-content:center;gap:10px;margin:10px auto}.orn i{display:block;width:70px;height:1px;background:linear-gradient(90deg,transparent,#d4a73a)}
.orn i:last-child{transform:scaleX(-1)}.orn svg{width:26px;height:20px}
.owner{margin:4px 0 16px}.owner b{display:block;font-family:'Cinzel',serif;font-size:1.25rem;color:#fff}.owner span{color:#d4a73a;font-size:.85rem;letter-spacing:2px}
.trust .ti{display:flex;width:44px;height:44px;border-radius:50%;background:#111;margin:0 auto 6px;align-items:center;justify-content:center}
.trust .ti svg{width:22px;height:22px;fill:none;stroke:#d4a73a;stroke-width:1.7;stroke-linejoin:round}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.steps div{border:1px solid #3a3222;border-radius:14px;padding:20px;text-align:center}.steps em{display:inline-flex;width:38px;height:38px;border-radius:50%;background:#d4a73a;color:#111;font-style:normal;font-weight:700;align-items:center;justify-content:center;margin-bottom:8px}
.steps b{display:block;color:#f6dc8a}.steps p{color:#bbb;font-size:.88rem}
footer .logo{display:inline-flex}
.hero .jup-row{display:flex;align-items:center;justify-content:center;gap:10px;margin:20px 0}
.hero .jup-row .gems{margin:0}
.jup-label{font-family:'Cinzel',serif;font-weight:800;font-size:.75rem;color:#f6dc8a;letter-spacing:1.5px;margin-top:4px}.jup-ur{font-family:'Noto Nastaliq Urdu',serif;font-size:.78rem;color:#f5d33a;line-height:1.9}
@media(max-width:760px){.hero .gems img{width:60px;height:60px;margin:0 -6px}.hero .gems img.xs{display:none}.hero .jup-row{gap:0}}
.cardsec{display:grid;gap:22px;align-items:center}.cardsec img{width:100%;border-radius:16px}
@media(min-width:860px){.cardsec{grid-template-columns:1fr 1fr}}
.ticks{list-style:none;padding:0;margin:0 0 16px}.ticks li{padding:4px 0 4px 26px;position:relative}.ticks li:before{content:"✦";position:absolute;left:0;color:var(--tan2)}
.crumb{font-size:.82rem;color:var(--muted);padding:14px 0}.crumb a{color:var(--tan2)}
.sp{display:grid;grid-template-columns:1fr;gap:26px;align-items:start}
@media(min-width:850px){.sp{grid-template-columns:420px 1fr}}
.sp .pic{border-radius:50%;overflow:hidden;background:#fff;padding:10px;box-shadow:0 8px 30px rgba(0,0,0,.12);max-width:420px;margin:auto}
.sp .pic img{border-radius:50%;width:100%}
.sp h1{font-family:'Cinzel',serif;font-size:clamp(1.5rem,5vw,2.3rem);line-height:1.2}
.sp .urn{font-family:'Noto Nastaliq Urdu',serif;color:var(--tan2);font-size:1.5rem;line-height:2}
table.facts{width:100%;border-collapse:collapse;margin:14px 0;background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 2px 12px rgba(0,0,0,.05)}
table.facts td{padding:10px 14px;border-bottom:1px solid #f0ebe2;font-size:.92rem;vertical-align:top}
table.facts td:first-child{font-weight:600;width:38%;color:#444}
.note{background:#fff7e8;border-left:4px solid var(--tan);padding:12px 14px;border-radius:8px;font-size:.86rem;color:#5b4a2f;margin:14px 0}
.txt h2{font-size:1.15rem;margin:20px 0 6px}.txt p{color:#444}
details{background:#fff;border-radius:10px;padding:12px 16px;margin-bottom:10px;box-shadow:0 2px 10px rgba(0,0,0,.05)}
summary{font-weight:600;cursor:pointer}details p{color:#555;margin-top:8px;font-size:.92rem}
"""
FINDER_CSS = """
.finder{background:#fff;border-radius:18px;padding:22px 18px;max-width:820px;margin:auto;box-shadow:0 6px 26px rgba(0,0,0,.08)}
.ftabs{display:flex;gap:10px;justify-content:center;margin-bottom:18px;flex-wrap:wrap}
.ftabs button{flex:1 1 220px;max-width:330px;padding:12px;border-radius:10px;border:1px solid #e5dccd;background:#faf8f4;font-family:inherit;font-weight:600;cursor:pointer}
.ftabs button.on{background:var(--tan);border-color:var(--tan2)}
.fpane{display:none}.fpane.on{display:block}
.frow{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:14px}
.frow label{display:block;font-size:.8rem;color:var(--tan2);margin-bottom:4px;font-weight:600}
.frow input,.frow select{width:100%;padding:11px 12px;border-radius:8px;border:1px solid #ddd;font-family:inherit;font-size:1rem;background:#fff}
.fgo{width:100%;padding:13px;border:0;border-radius:10px;font-weight:700;font-size:1.02rem;cursor:pointer;font-family:inherit;background:var(--black);color:#f6dc8a}
.fres{margin-top:18px}.fnote{font-size:.8rem;color:var(--muted);margin-top:14px}
.rcard{display:flex;gap:14px;align-items:center;background:#faf8f4;border-radius:14px;padding:14px;margin-bottom:10px}
.rcard .stone{width:72px;height:72px;border-radius:50%;object-fit:cover;flex-shrink:0}
.rcard h4{font-size:.74rem;letter-spacing:1px;color:var(--tan2)}.rcard h3{font-size:1.25rem;line-height:1.25}
.rcard p{color:var(--muted);font-size:.86rem}.rcard .ur{font-family:'Noto Nastaliq Urdu',serif;color:var(--tan2)}
.rcard .chips span{font-size:.78rem;padding:4px 10px}
.chart{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}
.chart div{background:#faf8f4;border-radius:10px;padding:10px;text-align:center;font-size:.85rem}.chart b{display:block;font-size:.7rem;color:var(--tan2)}
.gold-text{color:#1b1b1b}.btn-gold{background:var(--tan);color:#1b1b1b}.fwa{display:block;text-align:center;margin-top:10px}
"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@700;800&family=Poppins:wght@400;600;700&family=Noto+Nastaliq+Urdu:wght@500&display=swap" rel="stylesheet">'
GA = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-EJH5STP6KK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-EJH5STP6KK');</script>"""
HTTPS = "<script>if(location.protocol==='http:'&&location.hostname!=='localhost')location.replace('https://'+location.host+location.pathname+location.search+location.hash);</script>"
DIAMOND = '<svg viewBox="0 0 64 48" aria-hidden="true"><g fill="none" stroke="#d4a73a" stroke-width="2.6" stroke-linejoin="round"><path d="M12 2h40l10 14-30 30L2 16z"/><path d="M2 16h60M22 2l-6 14 16 30 16-30-6-14M32 2l-10 14M32 2l10 14"/></g></svg>'
WA_ICON = '<svg viewBox="0 0 32 32" width="30" height="30" fill="#fff" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7a10.7 10.7 0 0 1-5.5-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.4 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.1-.3-.2-.6-.4z"/></svg>'
ICO = {
 "menu": '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
 "search": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#444" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="1.8"><path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/></svg>',
 "gem": '<svg viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="1.8"><path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21 8 9l4-6 4 6z"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="none" stroke="#333" stroke-width="1.8"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="#25D366" stroke-width="1.8"><path d="M4 20l1.2-4A8 8 0 1 1 8 18.8z"/></svg>',
}

def link(slug, base): return f"{base}gemstones/{slug}/"

def drawer(base):
    def sub(key, title, items):
        rows = "".join(f'<a href="{h}">{E(t)}</a>' for t, h in items)
        return f'<div class="mi"><span>{title}</span><button aria-label="{title}" data-s="{key}">&#8250;</button></div><div class="sub" id="s-{key}">{rows}</div>'
    gems = [(s["en"], link(s["slug"], base)) for s in sorted(STONES, key=lambda x: x["en"])]
    zod = [(f"{z} ({r}) – {zod_stone(z)['en']}", link(zod_stone(z)["slug"], base)) for z, r, u in ZOD]
    birth = [(f"{m} – {month_stone(m)['en']}", link(month_stone(m)["slug"], base)) for m in MONTHS if any(s.get("month") == m for s in STONES)]
    birth.append(("Find Your Birthstone", f"{base}#mystone"))
    col = [(t, f"{base}#color-{k}") for k, t, u in COLORS]
    serv = [("Pathar ki Tasdeeq (Authentication)", f"{base}#services"), ("Custom Ring Design", f"{base}#services"),
            ("Pathar ka Mashwara", f"{base}#mystone"), ("Pakistan bhar mein Delivery", f"{base}#services")]
    learn = [(f"{s['local']} ki pehchan", link(s["slug"], base) + "#pehchan") for s in STONES[:8]]
    return f'''<div id="drawer"><div class="shade" data-close></div><div class="panel">
<form class="search" action="{base}" onsubmit="return goSearch(this)"><input name="q" placeholder="Pathar talash karein (Search)" aria-label="Search">{ICO["search"]}</form>
<div class="mi"><a href="{base}">Home</a></div>
{sub("gems", "Gemstones", gems)}{sub("zod", "Zodiac / Burj", zod)}{sub("birth", "Birthstone", birth)}{sub("col", "Color", col)}
<div class="mi"><a href="{wa("Assalam o Alaikum, mujhe mardana (men's) angoothi ke designs dekhne hain.")}" target="_blank" rel="noopener">Men's Rings</a></div>
<div class="mi"><a href="{wa("Assalam o Alaikum, mujhe zanana (women's) angoothi ke designs dekhne hain.")}" target="_blank" rel="noopener">Women's Rings</a></div>
{sub("serv", "Services", serv)}{sub("learn", "Learn", learn)}
<div class="mi"><a href="{base}#mystone">Aapka Pathar Kaun Sa Hai?</a></div>
<div class="mi"><a href="{base}#about">About</a></div><div class="mi"><a href="{base}#contact">Contact</a></div>
</div></div>'''

def header(base):
    return f'''<div class="ann">✦ Asli pathar · Photo + Video order se pehle · Poore Pakistan mein delivery · WhatsApp {PHONE} ✦</div><header class="top"><div class="wrap">
<button class="ibtn" id="mbtn" aria-label="Menu">{ICO["menu"]}</button>
<a class="logo" href="{base}" aria-label="Mushtari Gemstone home">{DIAMOND}<span><b>MUSHTARI</b><small>GEMSTONE</small></span></a>
<nav class="dnav"><a href="{base}#gemstones">Gemstones</a><a href="{base}#mystone">Aapka Pathar</a><a href="{base}#birthstones">Birthstones</a><a href="{base}#about">About</a><a href="{base}#contact">Contact</a></nav>
<a class="ibtn" href="{wa("Assalam o Alaikum, Mushtari Gemstone, mujhe maloomat chahiye.")}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_ICON}</a>
</div></header>'''

def footer(base):
    gl = "".join(f'<a href="{link(s["slug"], base)}">{E(s["en"])}</a>' for s in STONES[:9])
    gl2 = "".join(f'<a href="{link(s["slug"], base)}">{E(s["en"])}</a>' for s in STONES[9:])
    return f'''<footer><div class="wrap"><div class="fc">
<div><a class="logo" href="{base}" style="margin-bottom:10px">{DIAMOND}<span><b>MUSHTARI</b><small>GEMSTONE</small></span></a><p>Natural gemstones aur fine jewelry. Muhammad Afroz, Owner &amp; Gemologist.</p>
<a href="tel:+{WA}">📞 {PHONE}</a><a href="mailto:{EMAIL}">✉️ {EMAIL}</a>
<a href="https://www.instagram.com/mushtarigems" target="_blank" rel="noopener">Instagram @mushtarigems</a>
<a href="https://facebook.com/MushtriGemstone" target="_blank" rel="noopener">Facebook @MushtriGemstone</a>
<a href="https://www.tiktok.com/@mushtari.gemstone" target="_blank" rel="noopener">TikTok @mushtari.gemstone</a></div>
<div><h4>Shop</h4>{gl}</div><div><h4>&nbsp;</h4>{gl2}</div>
<div><h4>Services</h4><a href="{base}#services">Pathar ki Tasdeeq</a><a href="{base}#services">Custom Ring Design</a><a href="{base}#mystone">Pathar ka Mashwara</a><a href="{base}#services">Delivery</a>
<h4 style="margin-top:14px">Help</h4><a href="{base}#faq">FAQ</a><a href="{base}#birthstones">Birthstone Guide</a><a href="{base}#contact">Contact</a></div>
</div><div class="copy">© {datetime.date.today().year} Mushtari Gemstone · mushtarigemjewller.com</div></div></footer>
<a class="wa-float" href="{wa("Assalam o Alaikum, Mushtari Gemstone, mujhe maloomat chahiye.")}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_ICON}</a>
<button class="totop" id="totop" aria-label="Upar jayein">&#8593;</button>
<nav class="bbar"><a href="{base}">{ICO["home"]}Home</a><a href="{base}#gemstones">{ICO["gem"]}Gemstones</a>
<a href="{base}#mystone">{ICO["star"]}Aapka Pathar</a><a href="{wa("Assalam o Alaikum, Mushtari Gemstone, mujhe maloomat chahiye.")}" target="_blank" rel="noopener">{ICO["wa"]}WhatsApp</a></nav>'''

UI_JS = """<script>
(function(){var d=document.getElementById('drawer');
document.getElementById('mbtn').onclick=function(){d.classList.add('on')};
d.addEventListener('click',function(e){if(e.target.hasAttribute('data-close'))d.classList.remove('on');
 var b=e.target.closest('button[data-s]');if(b){var s=document.getElementById('s-'+b.dataset.s);var o=s.classList.toggle('on');b.parentNode.classList.toggle('open',o);b.innerHTML=o?'&#8964;':'&#8250;';}
 if(e.target.closest('.sub a')||e.target.closest('.mi>a'))d.classList.remove('on');});
window.addEventListener('hashchange',function(){d.classList.remove('on')});
var t=document.getElementById('totop');window.addEventListener('scroll',function(){t.style.display=scrollY>600?'block':'none'});t.onclick=function(){scrollTo({top:0})};
window.goSearch=function(f){var q=f.q.value.trim().toLowerCase();if(!q)return false;var S=window.__STONES||[];
 var hit=S.find(function(s){return (s[1]+' '+s[2]+' '+s[3]).toLowerCase().indexOf(q)>=0});
 location.href=hit?f.getAttribute('action')+'gemstones/'+hit[0]+'/':f.getAttribute('action')+'#gemstones';return false;};
})();</script>"""

def head(title, desc, path, extra=""):
    url = SITE + path
    return f'''<!DOCTYPE html><html lang="en"><head>{HTTPS}
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="Mushtari Gemstone"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/icon-512.png">
<meta name="twitter:card" content="summary">
<link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#111111"><link rel="icon" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{GA}{FONTS}{extra}'''

STONE_LIST_JS = "<script>window.__STONES=" + json.dumps([[s["slug"], s["en"], s["local"], s["ur"]] for s in STONES], ensure_ascii=False) + ";</script>"

# ---------------------------------------------------------------- home page
def home():
    store = {"@context": "https://schema.org", "@type": "JewelryStore", "name": "Mushtari Gemstone", "url": SITE + "/",
             "logo": SITE + "/icon-512.png", "image": SITE + "/icon-512.png", "telephone": "+92-325-1556666", "email": EMAIL,
             "description": "Natural gemstones in Pakistan: Aqeeq, Feroza, Neelam, Yaqoot, Zamurrad, Pukhraj and more, with certificate guidance, custom rings and delivery across Pakistan.",
             "founder": {"@type": "Person", "name": "Muhammad Afroz", "jobTitle": "Owner & Gemologist"},
             "areaServed": {"@type": "Country", "name": "Pakistan"}, "address": {"@type": "PostalAddress", "addressCountry": "PK"},
             "sameAs": ["https://www.instagram.com/mushtarigems", "https://facebook.com/MushtriGemstone", "https://www.tiktok.com/@mushtari.gemstone"]}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "Mushtari Gemstone", "url": SITE + "/",
            "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}}
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (store, site, {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]}))
    p = head("Mushtari Gemstone | Natural Gemstones in Pakistan – Aqeeq, Feroza, Neelam, Yaqoot, Zamurrad",
             "Mushtari Gemstone: asli aur natural gemstones Pakistan mein. Aqeeq, Feroza, Neelam, Yaqoot, Zamurrad, Pukhraj, Moti aur Heera. Certificate rehnumai, custom angoothi aur poore Pakistan mein delivery. WhatsApp 0325-1556666.",
             "/", f"<style>{CSS}{FINDER_CSS}</style>{ld}")
    cards = "".join(f'''<a class="sc" href="gemstones/{s["slug"]}/" data-c="{" ".join(s["color"])}"><span class="circ"><img loading="lazy" src="stones/t/{s["img"]}.jpg" alt="{E(s["en"])} natural gemstone" width="240" height="240"></span>
<span class="lbl">{E(s["en"])}<small>{s["ur"]}</small></span></a>''' for s in STONES)
    colors = "".join(f'<a href="#color-{k}" onclick="pick(\'{k}\');return false" id="color-{k}">{t} <span class="ur">{u}</span></a>' for k, t, u in COLORS)
    months = "".join(f'<a href="gemstones/{month_stone(m)["slug"]}/"><img loading="lazy" src="stones/t/{month_stone(m)["img"]}.jpg" alt="{m} birthstone {E(month_stone(m)["en"])}"><span><b>{m.upper()}</b>{E(month_stone(m)["en"])}</span></a>' for m in MONTHS)
    zod = "".join(f'<a href="gemstones/{zod_stone(z)["slug"]}/"><img loading="lazy" src="stones/t/{zod_stone(z)["img"]}.jpg" alt="{z} stone"><span><b>{z.upper()}</b>{r} · {E(zod_stone(z)["local"])}</span></a>' for z, r, u in ZOD)
    finder = open(os.path.join(HERE, "part_finder.html")).read()
    body = f'''</head><body>
{header("/")}{drawer("/")}
<section class="hero"><div class="wrap">
<div class="kick">EST. MUSHTARI · NATURAL GEMSTONES</div><h1>Natural Gemstones in Pakistan</h1><div class="orn"><i></i>{DIAMOND}<i></i></div><div class="ur">اصلی پتھر، بھروسے کے ساتھ</div>
<p>Aqeeq, Feroza, Neelam, Yaqoot, Zamurrad, Pukhraj aur bohat se qudrati pathar, har pathar khud jaanch kar.</p>
<div class="jup-row"><div class="jup-wing left" aria-hidden="true"><div class="jup-stage"><div class="jup-orbit"></div><div class="jup-sphere"></div><div class="jup-halo"></div></div><span class="jup-label">♃ MUSHTARI</span><span class="jup-ur">مشتری</span></div><div class="gems"><img class="xs" src="stones/t/ruby.jpg" alt="Ruby Yaqoot"><img src="stones/t/blue-sapphire.jpg" alt="Blue Sapphire Neelam"><img class="mid" src="stones/t/emerald.jpg" alt="Emerald Zamurrad"><img src="stones/t/turquoise.jpg" alt="Feroza Turquoise"><img class="xs" src="stones/t/yellow-sapphire.jpg" alt="Pukhraj Yellow Sapphire"></div><div class="jup-wing right" aria-hidden="true"><div class="jup-stage"><div class="jup-orbit"></div><div class="jup-sphere"></div><div class="jup-halo"></div></div><span class="jup-label">JUPITER ♃</span><span class="jup-ur">مشتری</span></div></div>
<div class="owner"><b>Muhammad Afroz</b><span>Owner &amp; Gemologist</span></div>
<a class="btn btn-tan" href="#gemstones">Gemstones Dekhein</a><a class="btn btn-wa" href="{wa("Assalam o Alaikum, Mushtari Gemstone, mujhe pathar ka mashwara chahiye.")}" target="_blank" rel="noopener">WhatsApp par Order</a>
<a class="btn btn-line" href="#mystone">Aapka Pathar Kaun Sa Hai?</a>
</div></section>
<section id="pehchan-video" style="padding:30px 0 6px"><div class="wrap" style="max-width:460px">
<div class="h2" style="margin-bottom:14px"><h2>Asli Pathar ki Pehchan</h2><div class="orn"><i></i>{DIAMOND}<i></i></div><p>5 aasaan qadam: roshni, loupe, wazan, gem tester aur lab report (awaaz ke liye 🔊 dabayein)</p></div>
<video class="hv" src="media/hero.mp4?v=3" poster="media/hero.jpg?v=3" autoplay muted loop playsinline controls preload="metadata" aria-label="Asli pathar ki pehchan: Mushtari Gemstone ki jaanch"></video>
</div></section>
<section style="padding:20px 0"><div class="wrap" style="max-width:820px;text-align:center">
<h2 class="bigh">Buy Natural Gemstones in <span>Pakistan</span> and Custom <span>Rings</span></h2>
<p style="color:#666;margin:8px 0 14px">Mushtari Gemstone asli, qudrati pathar aur apni pasand ki angoothi banwane ki suhulat deta hai.</p>
<form class="hsearch" action="/" onsubmit="return goSearch(this)"><input name="q" placeholder="Pathar talash karein: Feroza, Neelam, Aqeeq..." aria-label="Search">{ICO["search"]}</form>
<div class="chips" style="margin-top:12px"><span>Pakistan Delivery</span><span>Verified Gemstones</span><span>Photo + Video before order</span></div>
</div></section>
<div class="wrap"><div class="trust">
<div><span class="ti"><svg viewBox="0 0 24 24"><path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M12 21 8 9l4-6 4 6z"/></svg></span><b>100% Natural</b>Qudrati pathar</div>
<div><span class="ti"><svg viewBox="0 0 24 24"><path d="M6 2h9l4 4v16H6z"/><path d="M9 11h7M9 15h7M9 7h3"/></svg></span><b>Certificate</b>Lab report ki rehnumai</div>
<div><span class="ti"><svg viewBox="0 0 24 24"><circle cx="12" cy="15" r="6"/><path d="m9 4 3 5 3-5z"/></svg></span><b>Custom Rings</b>Apni pasand ka design</div>
<div><span class="ti"><svg viewBox="0 0 24 24"><path d="M2 7h12v9H2zM14 10h4l3 3v3h-7z"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg></span><b>Delivery</b>Poore Pakistan mein</div>
</div></div>
<section id="gemstones"><div class="wrap">
<div class="h2"><h2>All Gemstones</h2><div class="orn"><i></i>{DIAMOND}<i></i></div><p class="ur">تمام پتھر</p><p>Pathar par click karein: us ki pehchan, rang, sakhti aur asli nakli ka farq.</p></div>
<div class="chips" style="margin-bottom:24px"><a href="#gemstones" onclick="pick('');return false">All</a>{colors}</div>
<div class="gridS" id="gridS">{cards}</div>
<p style="text-align:center;font-size:.8rem;color:#888;margin-top:18px">Tasveerein namoone ke liye hain. Asli pathar ki photo, video, wazan aur certificate WhatsApp par. Price: WhatsApp karein.</p>
</div></section>
<section id="birthstones" style="background:#fff"><div class="wrap">
<div class="h2"><h2>Birthstones</h2><p>Apne mahine ka pathar</p></div><div class="mrow">{months}</div>
<div class="h2" style="margin-top:34px"><h2>Zodiac / Burj Stones</h2><p>Riwayati nisbat (sirf maloomat ke liye)</p></div><div class="mrow">{zod}</div>
</div></section>
{finder}
<section id="stock" style="background:#fff"><div class="wrap">
<div class="h2"><h2>Hamara Asli Stock</h2><p>Hamari dukaan ke asli pathar, apne tarazu par tol kar</p></div>
<div class="stock">{"".join(f'<img loading="lazy" src="media/stock{i}.jpg" alt="Mushtari Gemstone ka asli pathar {i+1}" width="480" height="480">' for i in range(6))}</div>
<p style="text-align:center;margin-top:14px"><a class="btn btn-wa" href="{wa("Assalam o Alaikum, mujhe aap ke stock ke pathar dekhne hain.")}" target="_blank" rel="noopener">Aur Stock WhatsApp par Dekhein</a></p>
</div></section>
<section id="faq"><div class="wrap" style="max-width:860px"><div class="h2"><h2>Aam Sawalat (FAQ)</h2></div>{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in HOME_FAQ)}</div></section>
<section id="card" style="background:#fff"><div class="wrap" style="max-width:980px"><div class="cardsec">
<img loading="lazy" src="media/warranty-card.jpg" alt="Mushtari Gemstone Warranty and Certificate Card" width="900" height="900">
<div><div class="kick" style="color:var(--tan2)">HAR PATHAR KE SAATH</div><h2 class="bigh" style="text-align:left">Warranty &amp; <span>Certificate Card</span></h2>
<p style="color:#555;margin:10px 0">Mushtari Gemstone se liya gaya har pathar apne Warranty &amp; Certificate Card ke saath aata hai. Card par pathar ka naam, wazan (carat), shape aur rang, tareekh, aur Muhammad Afroz ke dastakhat hote hain.</p>
<ul class="ticks"><li>Card ka apna number</li><li>Pathar ki poori tafseel</li><li>Lab report ho to us ka number bhi card par</li><li>QR code se seedha website</li></ul>
<a class="btn btn-wa" href="{wa("Assalam o Alaikum, mujhe certificate card ke saath pathar chahiye.")}" target="_blank" rel="noopener">WhatsApp par Poochein</a></div></div></div></section>
<section id="how" style="background:#111;color:#eee"><div class="wrap"><div class="h2"><h2 style="color:#f6dc8a">Order Kaise Karein</h2><div class="orn"><i></i>{DIAMOND}<i></i></div></div>
<div class="steps"><div><em>1</em><b>WhatsApp karein</b><p>Pathar ka naam ya apni zaroorat batayein.</p></div>
<div><em>2</em><b>Photo + Video</b><p>Asli pathar ki photo, video, wazan aur certificate ki maloomat.</p></div>
<div><em>3</em><b>Pasand aur Design</b><p>Pathar chunein, chahein to angoothi ya pendant ka design.</p></div>
<div><em>4</em><b>Delivery</b><p>Mehfooz packing ke saath aap ke ghar tak.</p></div></div></div></section>
<section id="services"><div class="wrap"><div class="h2"><h2>Services</h2></div><div class="cols">
<div class="box"><h3>🔬 Pathar ki Tasdeeq</h3><p>Pathar ka wazan (carat), origin aur lab certificate ki poori maloomat saaf saaf.</p></div>
<div class="box"><h3>💍 Custom Ring Design</h3><p>Mardana aur zanana angoothi, pendant aur apni pasand ka design.</p></div>
<div class="box"><h3>🧭 Pathar ka Mashwara</h3><p>Date of birth aur zaroorat ke mutabiq rehnumai, aakhri faisla aap ka.</p></div>
<div class="box"><h3>🚚 Delivery</h3><p>Karachi, Lahore, Islamabad aur poore Pakistan mein delivery.</p></div>
</div></div></section>
<section id="about" style="background:#fff"><div class="wrap" style="max-width:820px;text-align:center">
<div class="h2"><h2>About Mushtari Gemstone</h2></div>
<p>Mushtari Gemstone natural gemstones, diamonds aur fine jewelry ka kaam karta hai. Hamara maqsad logon tak asli pathar pohanchana hai, bina kisi dhoke ke. Har pathar Muhammad Afroz (Owner &amp; Gemologist) khud check karte hain aur aap ko us ka wazan, origin aur certificate ki details saaf saaf batayi jati hain.</p>
<p style="margin-top:10px;color:#777;font-size:.88rem">Qismat, sehat aur rizq ka maalik sirf Allah hai. Hum kisi pathar ke baare mein aisa koi daawa nahi karte.</p>
</div></section>
<section id="contact"><div class="wrap" style="max-width:640px;text-align:center"><div class="h2"><h2>Contact</h2></div>
<p>WhatsApp par message karein, pathar ki photo, video aur certificate bhej diye jayenge.</p>
<div style="margin-top:16px"><a class="btn btn-wa" href="{wa("Assalam o Alaikum, Mushtari Gemstone, mujhe maloomat chahiye.")}" target="_blank" rel="noopener">WhatsApp {PHONE}</a>
<a class="btn btn-tan" href="mailto:{EMAIL}">Email</a><button type="button" class="btn btn-tan app-install-btn" onclick="installMushtriApp()">📲 App Install</button></div>
</div></section>
{footer("/")}
{STONE_LIST_JS}{UI_JS}
<script>function pick(c){{document.querySelectorAll('#gridS .sc').forEach(function(a){{a.style.display=!c||a.dataset.c.split(' ').indexOf(c)>=0?'':'none'}});document.getElementById('gemstones').scrollIntoView();}}
(function(){{var q=new URLSearchParams(location.search).get('q');if(q){{var i=document.querySelector('.search input');i.value=q;goSearch(i.form);}}}})();</script>
{open(os.path.join(HERE, "part_finder.js.html")).read()}
{open(os.path.join(HERE, "part_app.html")).read()}
</body></html>'''
    return p + body

# ---------------------------------------------------------------- one page per stone
def stone_page(s):
    path = f"/gemstones/{s['slug']}/"
    title = f"{s['en']} Stone in Pakistan | {s['local']} {s['ur']} | Mushtari Gemstone"
    desc = f"{s['en']} ({s['local']}, {s['ur']}): pehchan, rang, sakhti (Mohs {s['mohs']}), kahan se aata hai aur asli nakli ka farq. Natural {s['local']} Pakistan mein, certificate ke saath. WhatsApp 0325-1556666."
    zl = ", ".join(f"{z} ({next(r for zz, r, u in ZOD if zz == z)})" for z in s.get("zodiac", []))
    faqs = [(f"{s['local']} ka asli pathar kaise pehchanein?", s["check"]),
            (f"{s['en']} kitna sakht hota hai?", f"Mohs scale par {s['mohs']}. {s['care']}"),
            (f"{s['local']} kahan se aata hai?", f"Mashhoor jagahein: {s['src']}."),
            (f"Kya Mushtari Gemstone {s['local']} Pakistan mein deliver karta hai?", f"Ji haan, poore Pakistan mein delivery hoti hai. Photo, video, wazan aur certificate ke liye WhatsApp {PHONE} par rabta karein.")]
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Gemstones", "item": SITE + "/#gemstones"},
              {"@type": "ListItem", "position": 3, "name": s["en"], "item": SITE + path}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
          {"@context": "https://schema.org", "@type": "Article", "headline": f"{s['en']} ({s['local']}) – pehchan aur maloomat",
           "image": SITE + f"/stones/{s['img']}.jpg", "author": {"@type": "Person", "name": "Muhammad Afroz"},
           "publisher": {"@type": "Organization", "name": "Mushtari Gemstone", "logo": {"@type": "ImageObject", "url": SITE + "/icon-512.png"}},
           "dateModified": TODAY, "mainEntityOfPage": SITE + path}]
    ldh = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    rows = [("Urdu naam", f'<span class="ur">{s["ur"]}</span> ({E(s["local"])})'), ("Khandan (Family)", E(s["family"])),
            ("Sakhti (Mohs)", E(s["mohs"])), ("Rang", E(s["shades"])), ("Kahan se aata hai", E(s["src"]))]
    if s.get("month"): rows.append(("Birthstone", f"{s['month']}"))
    if zl: rows.append(("Burj (riwayati nisbat)", E(zl)))
    facts = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    others = "".join(f'<a class="sc" href="../{o["slug"]}/"><span class="circ"><img loading="lazy" src="../../stones/t/{o["img"]}.jpg" alt="{E(o["en"])}"></span><span class="lbl">{E(o["en"])}</span></a>'
                     for o in [x for x in STONES if x["slug"] != s["slug"] and set(x["color"]) & set(s["color"])][:5] or STONES[:5])
    msg = f"Assalam o Alaikum, mujhe {s['en']} ({s['local']}) ke baare mein maloomat chahiye. Photo, video, wazan aur certificate bhej dein."
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faqs)
    return head(title, desc, path, f"<style>{CSS}</style>{ldh}") + f'''</head><body>
{header("/")}{drawer("/")}
<main class="wrap"><div class="crumb"><a href="/">Home</a> › <a href="/#gemstones">Gemstones</a> › {E(s["en"])}</div>
<div class="sp"><div class="pic"><img src="../../stones/{s["img"]}.jpg" alt="Natural {E(s["en"])} ({E(s["local"])}) gemstone" width="600" height="600"></div>
<div><h1>{E(s["en"])}</h1><div class="urn">{s["ur"]}</div>
<p>{E(s["about"])}</p>
<table class="facts">{facts}</table>
<p><b>Price:</b> WhatsApp karein. Har pathar ka wazan, rang aur certificate alag hota hai.</p>
<a class="btn btn-wa" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp par Poochein</a><a class="btn btn-tan" href="/#mystone">Aapka Pathar Kaun Sa Hai?</a>
</div></div>
<div class="txt" style="max-width:860px;margin:26px auto 0">
<h2 id="pehchan">Asli {E(s["local"])} ki pehchan</h2><p>{E(s["check"])}</p>
<div class="note">Kisi bhi qeemti pathar ke liye mustanad lab ka certificate lein. Mushtari Gemstone par har pathar ki photo, video aur certificate ki maloomat kharidne se pehle di jati hai.</div>
<h2>Dekh bhaal (Care)</h2><p>{E(s["care"])}</p>
<h2>Aam sawalat (FAQ)</h2>{faq_html}
<p style="font-size:.82rem;color:#888;margin-top:12px">Qismat, sehat aur rizq ka maalik sirf Allah hai; koi pathar inhein badalne ki zamanat nahi deta. Yeh page sirf pathar ki maloomat ke liye hai.</p>
</div>
<section><div class="h2"><h2>Aur Pathar</h2></div><div class="gridS">{others}</div></section>
</main>
{footer("/")}{STONE_LIST_JS}{UI_JS}</body></html>'''

def main():
    open(os.path.join(ROOT, "index.html"), "w").write(home())
    urls = [("/", "1.0")]
    for s in STONES:
        d = os.path.join(ROOT, "gemstones", s["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(stone_page(s)); urls.append((f"/gemstones/{s['slug']}/", "0.8"))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(urls), "pages")

if __name__ == "__main__":
    main()
