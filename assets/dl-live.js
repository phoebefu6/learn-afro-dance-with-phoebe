/* dl-live.js - the Two-rhythm Lab for learn-afro-dance-with-phoebe (session 5)
 *
 * WHAT IS EXACT: a circle is cut into 12 or 16 equal pulses. The feet take one pattern, the upper body takes another.
 * Where they land together, how long the wait is between two meetings and how many upper strokes have no step under
 * them are counted, not estimated. Two even patterns that start together meet gcd(a, b) times in a circle.
 * NAMED PATTERNS: the seven-stroke bell is X.X.XX.X.X.X ("standard pattern" in the books; also bembe, key pattern,
 * time line). Its five-stroke relative has gaps 2-2-3-2-3. The sixteen-pulse line 3-3-4-2-4 is played on the
 * kpanlogo bell in Ghana and is called son clave in Cuba. Other communities use other names.
 * WHAT IS A MODEL: the dancer, who simply steps and pulses where the patterns say. Equal pulses are also a
 * simplification: drummers in Mali, for example, play some pieces with uneven ones. */
(function (root) {
  "use strict";
  var FEET = { 12: [2, 3, 4, 6], 16: [2, 4, 8] };
  var UP = {
    12: [["none", "Nothing"], ["e2", "2 even"], ["e3", "3 even"], ["e4", "4 even"], ["e6", "6 even"], ["bell5", "Bell, 5"], ["bell7", "Bell, 7"]],
    16: [["none", "Nothing"], ["e2", "2 even"], ["e4", "4 even"], ["e8", "8 even"], ["t332", "3-3-2 twice"], ["clave", "3-3-4-2-4"]]
  };
  var SET = { bell5: [0, 2, 4, 7, 9], bell7: [0, 2, 4, 5, 7, 9, 11], t332: [0, 3, 6, 8, 11, 14], clave: [0, 3, 6, 10, 12] };
  var LAPS = 8;
  var RUNGS = [
    { name: "1 Feet only", cycle: 12, feet: 4, upper: "none", rot: 0, bpm: 80, note: "Four even steps round the circle. One rhythm, one body. Get comfortable here first." },
    { name: "2 Two over four", cycle: 12, feet: 4, upper: "e2", rot: 0, bpm: 80, note: "The upper body answers on two of the four steps. It is easy because it never leaves the feet." },
    { name: "3 Three over two", cycle: 12, feet: 2, upper: "e3", rot: 0, bpm: 80, note: "Two slow steps, three even pulses above. They start together and then part." },
    { name: "4 Three over four", cycle: 12, feet: 4, upper: "e3", rot: 0, bpm: 80, note: "Four steps, three pulses above. Still one meeting, and now the feet are busier." },
    { name: "5 Bell over four", cycle: 12, feet: 4, upper: "bell7", rot: 0, bpm: 80, note: "The seven-stroke bell pattern over four steps. The gaps are uneven, so nothing is repeated inside the circle." }
  ];
  function even(n, N) { var o = [], i; for (i = 0; i < n; i++) o.push(i * N / n); return o; }
  function base(id, N) { return id === "none" ? [] : SET[id] || even(+id.slice(1), N); }
  function turn(p, r, N) { return p.map(function (v) { return (v + r) % N; }).sort(function (a, b) { return a - b; }); }
  function gaps(p, N) { return p.map(function (v, i) { return i + 1 < p.length ? p[i + 1] - v : p[0] + N - v; }); }
  function run(o) {
    var N = o.cycle, feet = even(o.feet, N), b = base(o.upper, N), up = turn(b, o.rot || 0, N);
    var meet = up.filter(function (v) { return feet.indexOf(v) >= 0; }), g = gaps(b, N);
    return { feet: feet, up: up, meet: meet, alone: up.length - meet.length, wait: meet.length ? Math.max.apply(null, gaps(meet, N)) : null,
      gaps: g, even: g.length > 0 && g.every(function (v) { return v === g[0]; }), pulseMs: 60000 / o.bpm / (N / 4) };
  }
  function turns(o) { var c = [], r; for (r = 0; r < o.cycle; r++) c.push(run({ cycle: o.cycle, feet: o.feet, upper: o.upper, rot: r, bpm: o.bpm }).meet.length); return c; }
  var DL = { rungs: RUNGS, feet: FEET, upper: UP, run: run, turns: turns };
  root.DL = DL;
  if (typeof module !== "undefined") module.exports = DL;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  var Rig = root.DanceRig;
  function el(t, c, x) { var e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; }
  function last(p, P, N) { /* index of the last stroke at or before P, pulses since it, pulses to the next one */
    var lap = Math.floor(P / N), q = P - lap * N, i = -1, k;
    for (k = 0; k < p.length; k++) if (p[k] <= q + 1e-9) i = k;
    if (i < 0) return { n: lap * p.length - 1, since: q + N - p[p.length - 1], to: p[0] - q };
    return { n: lap * p.length + i, since: q - p[i], to: (i + 1 < p.length ? p[i + 1] : p[0] + N) - q };
  }
  function mount(host) {
    var st = { rung: 0, voice: "shoulders", sound: true }, play = null, res, ui = {};
    host.innerHTML = "";
    var bar = el("div", "dl-bar"); host.appendChild(bar);
    RUNGS.forEach(function (r, i) { var b = el("button", "dl-rung", r.name); b.type = "button"; b.addEventListener("click", function () { DL.setRung(i); }); bar.appendChild(b); });
    var note = el("p", "dl-note"); host.appendChild(note);
    var split = el("div", "dl-split dl-duo"), stage = el("div", "dl-stage"), side = el("div", "dl-side"); split.appendChild(stage); split.appendChild(side); host.appendChild(split);
    var pics = el("div", "dl-pics"); stage.appendChild(pics);
    pics.innerHTML = '<svg viewBox="0 0 130 166" role="img" aria-label="A dancer. The feet follow one pattern and the upper body follows another"><path class="dl-floor" d="M8 157 H122"/><g class="dl-man" transform="translate(5 4)"></g></svg><svg class="dl-ring" viewBox="0 0 200 200" role="img" aria-label="A circle of pulses. Inner dots are steps, outer dots are the upper body, bars join them where they meet"></svg>';
    var man = pics.querySelector(".dl-man"), ring = pics.querySelector(".dl-ring");
    var btn = el("button", "dl-play", "▶ Play"); btn.type = "button"; stage.appendChild(btn);
    stage.appendChild(el("p", "dl-key", "Inner dots: feet. Outer dots: upper body. A bar: both at once."));
    function field(label, node) { var w = el("div", "dl-field"); w.appendChild(el("span", "dl-lab", label)); w.appendChild(node); side.appendChild(w); return node; }
    function range(label, lo, hi, step, set) {
      var i = el("input"), v = el("b", "dl-tv"), w = el("div", "dl-tempo"); i.type = "range"; i.min = lo; i.max = hi; i.step = step; i.setAttribute("aria-label", label);
      i.addEventListener("input", function () { set(+i.value); }); w.appendChild(i); w.appendChild(v); field(label, w); return { i: i, v: v };
    }
    function choice(opts, get, set) {
      var g = el("div", "dl-choice"); g.setAttribute("role", "group");
      opts.forEach(function (o) { var b = el("button", null, o[1]); b.type = "button"; b.dataset.v = o[0]; b.addEventListener("click", function () { set(o[0]); }); g.appendChild(b); });
      g.mark = function () { Array.prototype.forEach.call(g.children, function (b) { var on = b.dataset.v === String(get()); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }); };
      return g;
    }
    ui.cycle = field("Circle", choice([[12, "12 pulses"], [16, "16 pulses"]], function () { return st.cycle; }, function (v) { st.cycle = v; st.feet = 4; st.upper = v === 12 ? "bell7" : "clave"; st.rot = 0; own(); }));
    var fh = field("Feet", el("div")), uh = field("Upper body", el("div"));
    ui.start = range("Upper starts on", 0, 11, 1, function (v) { st.rot = v; own(); });
    ui.tempo = range("Tempo", 50, 130, 5, function (v) { st.bpm = v; own(); });
    ui.voice = field("Which part?", choice([["shoulders", "Shoulders"], ["hands", "Hands"]], function () { return st.voice; }, function (v) { st.voice = v; draw(); }));
    ui.sound = field("Sound", choice([[true, "On"], [false, "Off"]], function () { return st.sound; }, function (v) { st.sound = v; ui.sound.mark(); }));
    var read = el("div", "dl-read"); host.appendChild(read);
    var say = el("p", "dl-say"); say.setAttribute("aria-live", "polite"); host.appendChild(say);
    var rb = el("button", "dl-ramp", "Rotate the bell: same pattern, every start"); rb.type = "button"; host.appendChild(rb);
    var rout = el("div", "dl-rout"); host.appendChild(rout);
    rb.addEventListener("click", function () { if (st.upper === "none") { st.upper = st.cycle === 12 ? "bell7" : "clave"; own(); } showTurns(); });
    host.appendChild(el("p", "dl-rail", "Meetings, waits and gaps are counted exactly from the patterns. The dancer is a constructed model, and equal pulses are a simplification: real drummers may play them unevenly. The drum and bell are generated in your browser; no recording is used."));

    function own() { st.rung = -1; rout.innerHTML = ""; draw(); }
    function xy(p, r) { var a = p / st.cycle * 2 * Math.PI - Math.PI / 2; return [(100 + r * Math.cos(a)).toFixed(1), (100 + r * Math.sin(a)).toFixed(1)]; }
    function drawRing() {
      var o = '<circle class="dl-orbit" cx="100" cy="100" r="76"/><circle class="dl-orbit" cx="100" cy="100" r="50"/>', p, a, b, k;
      for (p = 0; p < st.cycle; p++) { a = xy(p, 93); o += '<text class="dl-num" x="' + a[0] + '" y="' + (+a[1] + 3.2) + '" text-anchor="middle">' + (p + 1) + "</text>"; }
      res.meet.forEach(function (m) { a = xy(m, 50); b = xy(m, 76); o += '<path class="dl-join" d="M' + a.join(" ") + " L" + b.join(" ") + '"/>'; });
      for (p = 0; p < st.cycle; p++) {
        a = xy(p, 76); k = res.up.indexOf(p) >= 0; o += '<circle class="' + (k ? "dl-u" : "dl-dot") + '" data-p="' + p + '" cx="' + a[0] + '" cy="' + a[1] + '" r="' + (k ? 7 : 2) + '"/>';
        a = xy(p, 50); k = res.feet.indexOf(p) >= 0; o += '<circle class="' + (k ? "dl-f" : "dl-dot") + '" data-p="' + p + '" cx="' + a[0] + '" cy="' + a[1] + '" r="' + (k ? 7 : 2) + '"/>';
      }
      ring.innerHTML = o + '<path class="dl-hand" d="M100 100 L100 62"/>';
    }
    function pose(P) {
      var N = st.cycle, f = last(res.feet, P, N), s = res.pulseMs / 1000, left = f.n % 2 === 0, t = f.since / (f.since + f.to), lift = 15 * Math.sin(Math.PI * Math.min(1, t));
      var settle = Math.min(1, f.since * s / .16), from = left ? 5 : -5, hx = 60 + from + (left ? -10 : 10) * settle, hy = 88 + 7 * Math.exp(-f.since * s * 6);
      var a = { hip: [hx, hy], lean: 0, head: [0, 0], side: 0, k: [1, -1], e: [1, -1], shoe: [-1, 1], feet: [[44, 145 - (left ? 0 : lift)], [76, 145 - (left ? lift : 0)]], hands: [[hx - 21, hy - 10], [hx + 21, hy - 10]] };
      if (res.up.length) {
        var u = last(res.up, P, N), v = Math.max(Math.exp(-u.since * s * 8), 1 - Math.min(1, u.to * s / .07));
        if (st.voice === "hands") { a.hands = [[hx - 26 + 22 * v, hy - 34], [hx + 26 - 22 * v, hy - 34]]; a.e = [1, -1]; }
        else { var d = (u.n + (u.to * s < .07 ? 1 : 0)) % 2 ? 1 : -1; a.lean = 12 * v * d; a.head = [-5 * v * d, 0]; a.hands = [[hx - 24, hy - 16 + 7 * v * d], [hx + 24, hy - 16 - 7 * v * d]]; }
      }
      man.innerHTML = Rig.svg(a);
    }
    function stat(k, v) { var d = el("div", "dl-stat"); d.appendChild(el("span", "dl-v", v)); d.appendChild(el("span", "dl-k", k)); read.appendChild(d); }
    function swap(h, opts, key) { h.innerHTML = ""; var g = choice(opts, function () { return st[key]; }, function (v) { st[key] = v; if (v === "none") st.rot = 0; own(); }); h.appendChild(g); g.mark(); }
    function verdict() {
      var n = res.up.length, m = res.meet.length;
      if (!n) return "One voice. The feet speak " + st.feet + " times in each circle and nothing answers.";
      if (!m) return "They never land together. From this start, every upper stroke falls between two steps.";
      if (!res.alone) return "Every upper stroke has a step under it. Two body parts are moving, but there is only one rhythm.";
      return "The upper body lands with a step on " + m + " of its " + n + " strokes and speaks alone on " + res.alone + ". That is two rhythms in one body.";
    }
    function draw() {
      res = run(st);
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === st.rung); });
      note.textContent = st.rung >= 0 ? RUNGS[st.rung].note : "Your own setting.";
      swap(fh, FEET[st.cycle].map(function (n) { return [n, n + " steps"]; }), "feet"); swap(uh, UP[st.cycle], "upper");
      ["cycle", "voice", "sound"].forEach(function (k) { ui[k].mark(); });
      ui.start.i.max = st.cycle - 1; ui.start.i.value = st.rot; ui.start.v.textContent = "pulse " + (st.rot + 1); ui.start.i.disabled = st.upper === "none";
      ui.tempo.i.value = st.bpm; ui.tempo.v.textContent = st.bpm + " bpm";
      drawRing(); read.innerHTML = "";
      var none = !res.up.length;
      stat("Landings together, each circle", none ? "-" : String(res.meet.length));
      stat("Longest wait between landings", none ? "-" : res.wait === null ? "never meet" : res.wait + " pulses");
      stat("Upper strokes with no step", none ? "-" : res.alone + " of " + res.up.length);
      stat(none ? "Upper gaps" : res.even ? "Upper gaps: even" : "Upper gaps: uneven", none ? "-" : res.gaps.join("-"));
      say.textContent = verdict();
      if (play) go(); else pose(0);
    }
    function showTurns() {
      var c = turns(st), lo = Math.min.apply(null, c), hi = Math.max.apply(null, c), row = el("div", "dl-turns"); rout.innerHTML = "";
      c.forEach(function (m, r) {
        var b = el("button", "dl-turn" + (r === st.rot ? " on" : "")); b.type = "button"; b.appendChild(el("i", null, "pulse " + (r + 1))); b.appendChild(el("b", null, m)); b.appendChild(el("i", null, m === 1 ? "meeting" : "meetings"));
        b.addEventListener("click", function () { st.rot = r; st.rung = -1; draw(); showTurns(); }); row.appendChild(b);
      });
      rout.appendChild(row);
      rout.appendChild(el("p", "dl-say", "The same strokes with the same gaps, begun on each pulse in turn. " + (lo === hi ? "Every start gives " + lo + (lo === 1 ? " meeting." : " meetings.") : "The feet and the upper body meet between " + lo + " and " + hi + " times, depending only on where the pattern starts.") + " Press a start to try it."));
    }
    function idle() { play = null; btn.textContent = "▶ Play"; Array.prototype.forEach.call(ring.querySelectorAll(".now"), function (e) { e.classList.remove("now"); }); var h = ring.querySelector(".dl-hand"); if (h) h.removeAttribute("transform"); pose(0); }
    function go() {
      if (play) { var old = play; play = null; old.stop(); }
      var hits = [], k = 4 / st.cycle, l;
      for (l = 0; l < LAPS; l++) { res.feet.forEach(function (p) { hits.push({ at: (p + l * st.cycle) * k, v: "kick" }); }); res.up.forEach(function (p) { hits.push({ at: (p + l * st.cycle) * k, v: "bell" }); }); }
      btn.textContent = "■ Stop";
      var me = root.DanceBeat.start({ bpm: st.bpm, beats: LAPS * 4, pattern: null, hits: hits, sound: function () { return st.sound; },
        onFrame: function (x) {
          var P = x / k, q = Math.floor(P) % st.cycle; pose(P);
          ring.querySelector(".dl-hand").setAttribute("transform", "rotate(" + (P / st.cycle * 360 % 360).toFixed(1) + " 100 100)");
          Array.prototype.forEach.call(ring.querySelectorAll(".dl-u, .dl-f"), function (e) { e.classList.toggle("now", +e.dataset.p === q); });
        }, onStop: function () { if (play === me) idle(); } });
      play = me;
    }
    btn.addEventListener("click", function () { if (play) { var p = play; p.stop(); } else go(); });
    DL.setRung = function (i) { var r = RUNGS[i]; st.rung = i; ["cycle", "feet", "upper", "rot", "bpm"].forEach(function (k) { st[k] = r[k]; }); rout.innerHTML = ""; draw(); };
    DL.setRung(0);
  }
  function boot() { var h = document.getElementById("dl-bench"); if (h) mount(h); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
