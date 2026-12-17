"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-afro-dance-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six illustrated theory sessions on Afro dance for complete beginners: many countries and many dances, bell patterns, feet and shoulders in two rhythms, azonto, zanku and gwara gwara with their homes, a two-rhythm lab, and wedding manners. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Afro Dance with Phoebe">
<meta property="og:description" content="Many places, two rhythms, the body, the steps and the party. Afro dance explained for people who have never danced it.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Afro Dance with Phoebe">
<meta name="twitter:description" content="Many places, two rhythms, the body, the steps and the party.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn Afro Dance with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
from pagelib import D, T, INK, SOFT, TINT, CLAY, DEEP
S = [
 ("01-many-places-many-dances.html", "🌍", "Session 1 · foundations", "Many places, many dances", "There is no single African dance. Afrobeat and Afrobeats, highlife, azonto, kuduro and the plate dance that went round the world, each with a place and a date.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["Name the place", "Afrobeat or Afrobeats", "The label debate"]),
 ("02-more-than-one-rhythm.html", "🔔", "Session 2 · foundations", "More than one rhythm", "Three against two in your own hands, a seven-stroke bell with many names, the log drum, and what musicians in Mali can hear that others bend.", "#34D399", '<span class="pill">both, hand, foot, hand</span>', ["Three against two", "The bell", "Log drum"]),
 ("03-how-the-body-moves.html", "🦶", "Session 3 · foundations", "How the body moves", "Feet that keep the beat, shoulders that answer the bell, the azonto foot from above, and why one jumping dance spoils a famous generalisation.", "#34D399", '<span class="pill">one keeps, one talks</span>', ["Low or tall", "Two voices", "Call and answer"]),
 ("04-steps-and-where-they-live.html", "📍", "Session 4 · core", "Steps and where they live", "Azonto, kpanlogo, shaku shaku, zanku, etighi, shoki, gwara gwara, pantsula, gumboot, kuduro, ndombolo and coupé-décalé: what each looks like and whose it is.", "#FBBF24", '<span class="pill">drawn, named, placed</span>', ["Ghana and Nigeria", "South Africa", "Luanda to Paris"]),
 ("05-the-two-rhythm-lab.html", "🎛️", "Session 5 · lab night", "The two-rhythm lab", "Put one rhythm in the feet and another in the shoulders, see where they land together, then rotate the bell and watch an easy pattern become a new problem.", "#F87171", '<span class="pill amber">★ the lab</span>', ["Landings", "The wait", "Rotate the bell"]),
 ("06-names-credit-and-respect.html", "💌", "Session 6 · deeper", "Names, credit and respect", "When to join the circle, what to wear, what the law says about notes in the air, whose step it is, and a plan that fits in a jacket pocket.", "#FB923C", '<span class="pill amber">💌 your wedding plan</span>', ["Joining in", "Money and the law", "Say whose step"]),
]
_n = [("azonto_b",0),("shaku_a",1),("zanku_b",0),("gwara_b",1),("gum_a",0),("kud_b",1),("ndom_a",0)]
strip = '<svg viewBox="0 0 980 216" role="img" aria-label="Seven dancers in a row, each in a pose from a different dance: azonto, shaku shaku, zanku, gwara gwara, gumboot, kuduro and ndombolo" style="width:100%;display:block">' + "".join(f'<g fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{D(n,14+138*i,8,1.1,alt=bool(a))}</g><text x="{80+138*i}" y="202" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" fill="{DEEP}">{l}</text>' for i,((n,a),l) in enumerate(zip(_n,["Azonto","Shaku shaku","Zanku","Gwara gwara","Gumboot","Kuduro","Ndombolo"]))) + "</svg>"
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Dance</div>
    <h1>Learn <span class="accent">Afro Dance</span> with Phoebe</h1>
    <p class="sub">A bell plays one rhythm, a drum plays another, and somebody's aunt is calmly dancing both. Six illustrated sessions on the theory of Afro dance for people who have never danced it: which dance comes from which country, what the bell is doing, how feet and shoulders share the work, and how to be a good guest. Always name the place.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="12">12</b><span>dances by name</span></div>
      <div class="stat"><b data-count="6">6</b><span>countries named</span></div>
      <div class="stat"><b data-count="2">2</b><span>rhythms, one body</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div style="margin-top:28px;border:1px solid var(--hairline);border-radius:var(--radius);background:var(--indigo-50);padding:18px 18px 10px">{strip}</div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🥁 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from an invitation to the dance floor</span></h2>
      <p class="plede">The running case is <strong>Nell, a constructed wedding caterer</strong> who is going to a colleague's Nigerian-Ghanaian wedding in six weeks, as a guest for once. Nell, the couple and the wedding are invented for teaching, and every page says so. The dances, the people and the studies are real.</p>
      <p class="plede"><strong>Theory, not a dance class.</strong> You will understand what you see and be able to try the basics. A web page cannot see you, so for technique find a teacher from the tradition you like, and go where people dance together.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>lab night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can name a dance and its country, clap three against two, see which part keeps the beat, and join a wedding circle without worrying. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same party.</p>
      <div class="path"><b>💌 I am going to a wedding soon</b>
        {step(1)}{arr}
        {step(4)}{arr}
        {step(6)}
        <span style="font-size:.82rem;color:var(--muted)">the places, the steps, the manners</span>
      </div>
      <div class="path"><b>🎛️ I want to feel it first</b>
        {step(2)}{arr}
        {step(3)}{arr}
        {step(5)}
        <span style="font-size:.82rem;color:var(--muted)">hear two rhythms, split the body, play in the lab</span>
      </div>
      <div class="path"><b>🌍 The whole circle</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from no idea to a plan for the day</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is certain and what is argued 🧾</h2>
      <p class="plede">Dance history is passed on by people, so some of it disagrees. Here is how solid each big claim is.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"African dance is one style"</td><td><strong>Wrong.</strong> Fifty-four countries are members of the United Nations, and each has many dances. Session 1</td></tr>
      <tr><td>"Afrobeat and Afrobeats are the same"</td><td><strong>Wrong.</strong> Thirty years and a whole band apart. Session 1</td></tr>
      <tr><td>"The Jerusalema steps are South African"</td><td><strong>Argued.</strong> The song is. The famous video is from Angola, and the roots of the steps are disputed. Session 1</td></tr>
      <tr><td>"Some people are born with better rhythm"</td><td><strong>Not what a study found.</strong> Each group was best at the rhythms it had lived with. Session 2</td></tr>
      <tr><td>"African dancers always stay close to the ground"</td><td><strong>Wrong.</strong> One Maasai dance goes straight up. Session 3</td></tr>
      <tr><td>"We know who invented every step"</td><td><strong>No.</strong> Shoki has three claims, and gwara gwara has one that a lawyer questioned. Sessions 4 and 6</td></tr>
      <tr><td>"Three even beats over four meet once in each circle"</td><td><strong>Certain.</strong> It is arithmetic. Session 5</td></tr>
      <tr><td>"Throwing notes at a wedding is harmless"</td><td><strong>Not in Nigeria or Ghana.</strong> Both treat it as an offence. Session 6</td></tr>
    </table>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>If you wanted something else 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>I want someone to teach me to dance</td><td>a local teacher or studio; ask which country's dances "Afro" means on their timetable</td></tr>
        <tr><td>What are bounce, rock and isolation?</td><td><a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a></td></tr>
        <tr><td>I want gentle movement at home</td><td><a href="https://phoebefu6.github.io/learn-yoga-with-phoebe/">Yoga at Home ↗</a></td></tr>
        <tr><td>My legs give out before the song does</td><td><a href="https://phoebefu6.github.io/learn-strength-at-home-with-phoebe/">Strength at Home ↗</a></td></tr>
        <tr><td>Which muscle does what, and how do joints move?</td><td><a href="https://phoebefu6.github.io/learn-yoga-theory-with-phoebe/courses/05-functional-anatomy.html">Yoga Theory, session 5 ↗</a></td></tr>
        <tr><td><strong>I want to understand what I am watching.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
    </div>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-afro-dance-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-strength-at-home-with-phoebe/">Strength at Home ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-yoga-with-phoebe/">Yoga at Home ↗</a></span>
  </footer>
</main>
'''
labels = ["Many places,\nmany dances", "More than\none rhythm", "How the\nbody moves", "Steps and where\nthey live", "The two-\nrhythm lab", "Names, credit\nand respect"]
mm = {"title": "Afro\nDance", "centerColor": "#1D5000", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
