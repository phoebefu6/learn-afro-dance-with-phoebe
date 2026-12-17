from afro_figs import *
import math
R5=[("1 Feet only",[],[0,3,6,9],"no second voice",""),("2 Two over four",[0,6],[0,3,6,9],"meet 2 times","0 alone"),("3 Three over two",[0,4,8],[0,6],"meet once","2 alone"),("4 Three over four",[0,4,8],[0,3,6,9],"meet once","2 alone"),("5 Bell over four",BELL7,[0,3,6,9],"meet 2 times","5 alone")]
o=[];t=[]
for i,(n,u,f,a,b) in enumerate(R5):
    r,_=ring(110+165*i,132,58,12,u,f,num=False,dot=6); o+=r; t+=[T("L",110+165*i,60,n,"middle"),T("A",110+165*i,216,a,"middle"),T("B",110+165*i,233,b,"middle")]
f1 = fig("t5a", 280, "Five circles, one for each rung of the lab. Feet only. Two over four, meeting twice. Three over two, meeting once. Three over four, meeting once. Seven-stroke bell over four, meeting twice with five strokes alone.", "FIVE CIRCLES, FROM ONE VOICE TO TWO",
 o,t, "Outer dots: upper body. Inner dots: feet. A dark bar: both at once. Start at the top, go clockwise.", "count the dots with no bar: those are the moments when the top half is on its own")
f2 = fig("t5b", 278, "Three over four laid out flat on twelve pulses. Feet on 1, 4, 7 and 10. Shoulders on 1, 5 and 9. They meet only on 1 and then wait twelve pulses.", "THREE OVER FOUR, LAID FLAT: ONE MEETING, THEN A LONG WAIT",
 row(150,70,576,12,[0,4,8],True,34)+row(150,116,576,12,[0,3,6,9],False,34)+[box(147,62,54,96,"none",INK,8), ln("M206 174 H722",INK,2.2,arrow=True), D("ready",742,44,1.02)],
 [T("B",34,91,"shoulders: 3"),T("A",34,137,"feet: 4")]+[T("W",174+48*p,92,str(i+1),"middle") for i,p in enumerate([0,4,8])]+[T("W",174+48*p,138,str(i+1),"middle") for i,p in enumerate([0,3,6,9])]+[T("S",464,194,"twelve pulses before they land together again","middle"),T("L",150,222,"The shoulders arrive after the second step, then after the third, then home."),T("S",150,240,"Say: both - - step, shoulder - step - shoulder step - -")],
 "Each box is one pulse. At 80 beats a minute a pulse lasts a quarter of a second.", "the two parts drift apart, and the drift is the fun")
G=[[math.gcd(a,b) for b in (2,3,4,6)] for a in (2,3,4,6)]
f3 = fig("t5c", 300, "A table of how often two even rhythms meet in one circle. The number is the greatest common divisor. 2 and 3 meet once, 3 and 4 once, 4 and 6 twice, 3 and 6 three times.", "HOW OFTEN DO TWO EVEN RHYTHMS MEET?",
 [box(150+104*j,82+42*i,98,36,(TINT if G[i][j]>1 else CLAYT) if (2,3,4,6)[i]!=(2,3,4,6)[j] else "#FFFFFF",(PRI if G[i][j]>1 else CLAY) if (2,3,4,6)[i]!=(2,3,4,6)[j] else SOFT,7) for i in range(4) for j in range(4)]+[D("etighi_b",640,66,1.15,alt=True)],
 [T("A",199+104*j,72,f"{n} above","middle") for j,n in enumerate((2,3,4,6))]+[T("A",60,105+42*i,f"{n} steps") for i,n in enumerate((2,3,4,6))]+[T("V",199+104*j,107+42*i,str(G[i][j]),"middle") for i in range(4) for j in range(4)]+[T("S",60,262,"Orange cells meet only once: those pairs share no number except 1.")],
 "When both start together, the answer is the greatest common divisor. White cells are the same rhythm twice.", "3 with 2 and 3 with 4 are the interesting ones: one meeting each")
tu=[2,3,2,2,3,2,2,3,2,2,3,2]
f4 = fig("t5d", 284, "The seven-stroke bell started on each of twelve pulses over four steps. Meetings with the feet: 2, 3, 2, repeated four times.", "ROTATE THE BELL: SAME STROKES, TWELVE STARTS",
 [box(50+66*i,204-40*m,54,40*m,(PRI,CLAY)[m==3],(DEEP,CLAYI)[m==3],5) for i,m in enumerate(tu)]+[ln("M40 206 H846",INK,2)],
 [T("W",77+66*i,224-40*m,str(m),"middle") for i,m in enumerate(tu)]+[T("S",77+66*i,225,str(i+1),"middle") for i in range(12)]+[T("A",50,66,"meetings with four steps"),T("S",50,246,"pulse on which the bell pattern starts")],
 "Counted by the lab for the seven-stroke bell over four steps. It never meets all four and never misses all four.", "nothing in the bell has changed, and your feet have a new problem")
bench='''
  <section class="section" id="bench">
    <div class="section-kicker">
      <span class="klabel">The lab</span>
      <h2>Give one body two rhythms</h2>
    </div>
    <p class="lede">Choose a rung and press Play. The low drum and the inner dots are the feet. The bell and the outer dots are the upper body. Follow the hand round the circle and watch for the dark bars, where both land together. Then build your own.</p>
    <div id="dl-bench" class="dl-bench"><p class="dl-note">The lab needs JavaScript to run.</p></div>
  </section>
'''
page(5, 'The <span class="accent">two-rhythm lab</span>',
 "An interactive Afro dance rhythm lab: put one pattern in the feet and another in the shoulders or hands, see where they meet on a circle of pulses, and rotate a West African bell pattern.",
 "Put one rhythm in the feet and another in the shoulders, and see where they meet.",
 "Put one rhythm in the feet and another on top, and see where they meet.",
 "In session 2 you had two rhythms in two hands. In session 3 you put them in two parts of the body. Tonight you take the machine apart. How often do they meet? How long do you wait? And why can the same bell feel easy on Monday and impossible on Tuesday?",
 "Sound on, if you can", "Meetings, waits, rotation", "your own pattern",
 "Week five. Nell (constructed) can hold three over two with no trouble. Then Dele sends a song with a bell in it, and Nell's feet stop. \"It is the same speed,\" Nell writes. \"Yes,\" says Dele, \"but it does not start where you think it starts.\"",
 "The sound starts at a moderate level; check your volume first. If you step along, keep it small, hold on to something if you lose your balance, and stop if anything hurts.",
 "Two rhythms running in one body, a simple rule that tells you how often they will meet, and one surprise about starting points.",
 part(1, "meetings", "Where do they land together?",
  "Put any two patterns on the same circle and ask one question: on which pulses do both parts land? Those are the safe places. Everywhere else, the top half is on its own.", f1,
  card("What each rung adds", 3, ['<strong>Rung 1</strong> is feet only. <strong>Rung 2</strong> adds an upper voice that never leaves the feet, so it feels like one rhythm. <strong>Rung 3</strong>, three over two, is the first real split: one landing together, two alone. <strong>Rung 4</strong> keeps the three and makes the feet busier. <strong>Rung 5</strong> is the seven-stroke bell: two landings together and five alone.', 'Do not judge a pattern by how many strokes it has. Judge it by how long you are alone.'], open_=True),
  card("The rule for even rhythms", 3, [f3.strip(), 'If both rhythms are even and start together, the number of meetings is the biggest number that divides both. 4 and 6 share a 2, so they meet twice. 3 and 4 share nothing but 1, so they meet once, however hard you practise. This is arithmetic and true everywhere. What it feels like is another matter.'])) +
 part(2, "the wait", "Being alone for twelve pulses",
  "One meeting in a circle means a long wait. That wait is where beginners panic and where good dancers start to enjoy themselves.", f2,
  card("How to survive the wait", 2, ['Do not aim for the next meeting. Aim for the next step. The feet are always your friends: at 80 beats a minute they come back every three quarters of a second, and they never change their mind. Let the shoulders arrive late or early, and trust the circle to bring everybody home.']),
  card("Who uses these patterns?", 3, ['Three against two is described as a basic building block of much West and Central African music. The seven-stroke bell is used by many peoples, among them the Ewe of Ghana and Togo. Their dance agbadza, once linked to war songs, is now danced at weddings and parties, and everybody may join.', 'Names differ from place to place. The lab uses the names found in books, because those are the ones you can search for. In a class, use the teacher\'s name.'], live=False)) + bench +
 part(3, "rotation", "The same bell, somewhere else",
  "Now press the last button in the lab. It takes the pattern you have, changes nothing about it, and starts it on every pulse in turn.", f4,
  card("What just happened?", 3, ['The strokes are the same and the gaps are the same. Only the starting place has moved against the feet. From eight of the twelve starts the bell meets your steps twice. From the other four it meets them three times. The places where you are alone also move, and your body notices that at once.', 'Try it with the 16-pulse line 3-3-4-2-4. From some starts it <strong>never</strong> meets the four steps at all. Same five strokes, and nothing to hold on to.'], open_=True),
  card("Why this matters at a party", 2, ['A beginner hears the bell, decides that the first stroke they notice is "one", and starts walking from there. The pattern is now rotated against everybody else in the room. It is not bad rhythm. It is a good rhythm in the wrong place. Watch somebody\'s feet, wait for their step, and join on it.']),
  card("What the lab cannot show you", 2, ['The circle counts exactly and knows nothing about dancing. Its pulses are all equal. In a study of drum groups in Mali, some pieces used long and short pulses on purpose, and the players still landed within about a hundredth of a second of each other. And Agawu reminds us that a bell pattern has a dance, a language and a people around it. The lab has a drum machine.'], live=False),
  real("The rescue.", "You will be lost at some point on Saturday. Everyone is, sometimes. Stop your arms. Walk on the spot. Look at one pair of feet belonging to somebody over fifty. Three steps later you are home, and nobody noticed except the owner of the feet, who is smiling at you.")) +
 demo("Build a pattern you can keep", "Use the lab on one side and your own feet on the other. Nell does this with the kitchen door closed. The aim is one pair of rhythms that you can hold for a whole minute.", "",
  [("Start at rung 2.", "Play it and walk. Let your shoulders answer every other step.", "Nell's lab notes", "Rung 2: easy. Meets 2 times, 0 of 2 alone"),
   ("Go to rung 3.", "Two slow steps, three shoulders. Say \"both, shoulder, foot, shoulder\".", "rung 3", "Rung 3: one landing, 2 of 3 alone\nWait: 12 pulses. Fine after four rounds"),
   ("Make the feet busier.", "Rung 4. The shoulders do not change. Only the walk does.", "rung 4", "Rung 4: one landing, 2 of 3 alone\nTrick: do not listen to the bell, feel the drum"),
   ("Meet the bell.", "Rung 5 at tempo 60. Hands first, then shoulders. Then walk under it.", "rung 5, slowed down", "Bell over four: 2 landings, 5 of 7 alone\nLongest wait: 9 pulses"),
   ("Rotate it.", "Press the button and choose another start. Find one that feels easier and one that feels horrible.", "Nell's result (constructed)", "Start on pulse 1: 2 landings, all right\nStart on pulse 2: 3 landings, strangely harder!"),
   ("Now choose yours.", "One pair, one tempo, one minute. Write it down and use it on Saturday.", "your pair", "FEET: ______ steps    UPPER: ______________\nPART: shoulders / hands    TEMPO: ______\nLANDINGS: ____   ALONE: ____ of ____\nI HELD IT FOR ______ SECONDS ON (date) ________")],
  tip("More landings is not the same as easier.", "Nell found three landings harder than two. The count tells you where support is, not how it will feel. Your history with the pattern matters at least as much.")),
 [("One minute a day.", "Your chosen pair, the same tempo, all week."), ("Switch parts.", "Change shoulders to hands in the lab, then in your body. Which is easier for you?"), ("Try sixteen.", "Set the circle to 16 pulses and play 3-3-4-2-4 over four steps. Find it in a song."), ("Predict, then check.", "How often do 6 and 4 meet? And 6 and 3? Use the rule first and the lab second.")],
 [("Three even shoulder pulses over four even steps, starting together. How many landings in each circle?", ["One", "Three", "Four", "Twelve"], 0, "3 and 4 have no common divisor except 1, so they meet once, on the first pulse."),
  ("You rotate the bell pattern. What changes?", ["The number of strokes", "The gaps between strokes", "Which strokes land with your steps", "The tempo"], 2, "The pattern is the same. Only its position against the feet moves, and with it the landings."),
  ("You are lost in the middle of a song. What does this session suggest?", ["Move faster", "Stop the arms, walk, and join somebody else's step", "Leave the floor", "Clap louder"], 1, "The feet carry the main beat. Get them back first and let the second rhythm return later.")],
 [(0,"The lab","Exact counting, checked by a second program on 10,608 settings"),(0,"Wikipedia: Bell pattern, Clave, Cross-beat","The patterns and the many names for them"),(1,"Agawu 2006, Journal of the American Musicological Society (abstract)","Structure and rotation of the bell, set beside dance, language and values"),(1,"Polak, London and Jacoby 2016 (open access)","15 performances of three pieces in Mali; uneven pulses, players 6 to 12 thousandths of a second apart"),(0,"Wikipedia: Agbadza","War songs to weddings; everyone may join"),(0,"Nell's results","Constructed")],
 [("Landing","A pulse where both parts arrive."),("Even pairs","Meetings = biggest number that divides both."),("3 over 4","One landing, then wait 12 pulses."),("Bell over 4","Two landings, five strokes alone."),("Rotate","Same pattern, new start, new problem."),("Lost?","Arms off. Walk. Join a pair of feet.")],
 "Your feet can keep and your shoulders can talk. Session 6 is the week of the wedding: what to wear, when to join, what to do about money on the dance floor, and how to say whose step it is.",
 scripts="".join(f'<script src="../assets/{f}?v={V}"></script>\n' for f in ("dance-poses.js","dance-rig.js","dance-beat.js","dl-live.js")))
