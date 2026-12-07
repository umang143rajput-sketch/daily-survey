from flask import Flask, render_template_string, request, jsonify
from datetime import datetime
import json

app = Flask(__name__)

HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Very Important Survey</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
*{box-sizing:border-box}body{margin:0;min-height:100vh;padding:20px;display:flex;align-items:center;justify-content:center;background:#f5f5f3;color:#292929;font-family:'DM Sans',sans-serif;transition:background 1s}
.container{width:100%;max-width:610px;padding:38px;background:white;border:1px solid #e9e9e9;box-shadow:0 12px 40px #0000000a}
.hidden{display:none!important}.top{display:flex;justify-content:space-between;font-size:10px;letter-spacing:1px;color:#999}.line{height:1px;background:#eee;margin:25px 0 32px}
h1{font-size:clamp(30px,7vw,43px);line-height:1.15;letter-spacing:-1.5px;margin:12px 0}p{color:#777;line-height:1.8;font-size:14px}.small{font-size:10px;letter-spacing:1.5px;color:#aaa}
button{cursor:pointer;padding:15px 22px;border:1px solid #292929;background:white;color:#292929;font-weight:700;font-size:12px;letter-spacing:1px;transition:.2s}button:hover{transform:translateY(-2px)}.primary{background:#292929;color:white}.start{width:100%;margin-top:25px}
.progress-area{margin:25px 0}.progress-label{display:flex;justify-content:space-between;font-size:10px;color:#999;margin-bottom:8px}.progress{height:4px;background:#eee}.progress-fill{height:4px;width:0;background:#292929;transition:width .4s}
.question{font-size:25px;line-height:1.4;margin:35px 0}.answers{display:flex;gap:12px}.answers button{flex:1}.message{min-height:25px;margin-top:24px;font-size:11px;color:#999}
body.romantic{background:#ffe6ef;overflow-x:hidden}body.romantic .container{max-width:760px;background:#fff9fb;border:2px solid #f8c9da;border-radius:25px;padding:35px;box-shadow:0 15px 60px #da6f9726;animation:appear 1s ease}
@keyframes appear{from{opacity:0;transform:translateY(25px) scale(.98)}to{opacity:1;transform:translateY(0) scale(1)}}
.subtitle{text-align:center;color:#d68aa5;letter-spacing:2px;font-size:10px}.confession-title{text-align:center;color:#cf648b;font-family:'Playfair Display',serif;font-size:clamp(30px,7vw,46px)}
.letter{white-space:pre-line;background:#fff0f5;border:1px solid #f5d0de;border-radius:18px;padding:25px;margin:25px 0;color:#775361;font-size:14px;line-height:2}
.question-final{color:#c9527e;font-family:'Playfair Display',serif;text-align:center;font-size:clamp(27px,6vw,39px);margin:25px 0}
.pink-button{display:block;width:100%;background:#e987ac;color:white;border:0;border-radius:30px;padding:17px;font-size:14px}.pink-button:hover{background:#d96e99}
.other-button{width:100%;margin-top:12px;background:white;border:1px solid #efb7cc;color:#bd6387;border-radius:30px}.signature{text-align:center;color:#d17d9d;font-size:12px;margin-top:25px}
.animals{position:relative;height:90px;overflow:hidden;margin:12px -10px 0}.runner{position:absolute;left:-100px;font-size:42px;animation:runAcross 7s linear infinite}.dog{top:4px}.cat{top:38px;animation-delay:1.2s}@keyframes runAcross{from{left:-80px}to{left:calc(100% + 80px)}}
.floating{position:fixed;pointer-events:none;color:#ec8bad;animation:floatUp 5s linear infinite;opacity:.7;z-index:5}@keyframes floatUp{from{transform:translateY(110vh) rotate(0);opacity:0}20%{opacity:.8}to{transform:translateY(-15vh) rotate(40deg);opacity:0}}
.popup-overlay{position:fixed;inset:0;background:#5a2d654d;display:flex;align-items:center;justify-content:center;padding:20px;z-index:20}.popup{background:#fff5f8;border:2px solid #f4bfd2;border-radius:23px;padding:30px;text-align:center;max-width:350px;width:100%;animation:appear .35s ease}.popup h2,.result h1{color:#cf648b;font-family:'Playfair Display',serif}.popup button{background:#e987ac;border:0;color:white;border-radius:25px;margin-top:15px}.result{text-align:center}
@media(max-width:500px){.container{padding:25px 20px}body.romantic .container{padding:23px 18px}.letter{padding:18px}.question{font-size:22px}}
</style>
</head>
<body>
<div class="container">
<div class="top"><span>GENERAL SURVEY</span><span>FORM NO. 004</span></div><div class="line"></div>
<section id="intro">
<div class="small">A SMALL ACADEMIC PROJECT</div><h1>Human Behaviour &amp; Everyday Decisions</h1>
<p>A very ordinary survey about everyday habits, random opinions and questionable human behaviour.</p>
<p>Estimated completion time: 2 minutes.<br>Your honest participation would be appreciated.</p>
<button class="primary start" onclick="startSurvey()">BEGIN SURVEY →</button>
</section>
<section id="survey" class="hidden">
<div class="progress-area"><div class="progress-label"><span>FORM COMPLETION</span><span id="counter">01 / 06</span></div><div class="progress"><div class="progress-fill" id="fill"></div></div></div>
<div class="small" id="category">SECTION 01</div><div class="question" id="question"></div>
<div class="answers"><button class="primary" onclick="answer('YES')">YES</button><button onclick="answer('NO')">NO</button></div><div class="message" id="message"></div>
</section>
<section id="intermission" class="hidden">
<div class="small">FORM SUCCESSFULLY SUBMITTED</div><h1>Well. That was pointless.</h1>
<p>Thank you for contributing your extremely valuable opinions to this very serious research.</p><p>Unfortunately, there is one final thing.</p>
<button class="primary start" onclick="reveal()">WHAT THING? →</button>
</section>
<section id="proposal" class="hidden">
<div class="subtitle">A VERY IMPORTANT ANNOUNCEMENT ♡</div><h1 class="confession-title">okay cutu, one last thing...</h1>
<div class="animals"><div class="runner dog">🐶</div><div class="runner cat">🐱</div></div>
<div class="letter">I honestly don't know how to put all of this into words, but I do know that you've become someone really special to me.

I still think about how things started between us — the late-night conversations, the flirting, the teasing, the silly little arguments, and all those random moments that somehow became my favourite part of the day.

I love how naturally we can talk about absolutely anything, how we can annoy each other over the smallest things, and how even the most ordinary conversations with you end up making me smile.

Somewhere between all the jokes, the long talks and the little moments, I realised that my feelings for you had become something more. I started looking forward to talking to you, wanting to tell you every random detail about my day, and imagining all the memories we could make together.

I don't want to make this unnecessarily dramatic (although making an entire website probably says otherwise 😭), but I genuinely like you, Cutu. I want to give this a real chance and see where it takes us.

I would love more late-night conversations, more laughter, more teasing, more silly arguments, and countless little memories with you.

So, after all this unnecessary website drama, I have one very simple question...</div>
<h2 class="question-final">Will you be my boyfriend? 🥹💕</h2>
<button class="pink-button" onclick="finish('YES')">YESSSS!! 💗</button>
<button class="other-button" onclick="showPopup('TIME')">I NEED TIME 😭</button>
<button class="other-button" onclick="showPopup('NO')">NO</button>
<div class="signature">— Umang ♡</div>
</section>
<section id="yesResult" class="hidden result">
<div style="font-size:55px">🐶💕🐱</div><h1>WAIT. REALLY?!</h1><h2 style="color:#d77c9d">THE CAT GOT THE DOG!!</h2>
<p>Best survey I've ever conducted.</p><p>I guess we're officially us now. 🥹</p>
<div class="animals"><div class="runner dog">🐶</div><div class="runner cat">🐱</div></div>
</section>
<section id="otherResult" class="hidden result">
<div style="font-size:55px">💗</div><h1 id="otherTitle">Thank you for being honest.</h1><p id="otherText"></p>
</section>
<audio id="song" src="/static/song.mp3" preload="auto"></audio>
</div>
<div id="popupOverlay" class="popup-overlay hidden"><div class="popup">
<div style="font-size:45px">🥺💗</div><h2 id="popupTitle">Take your time</h2><p id="popupText"></p>
<button onclick="closePopup()">I UNDERSTAND 💗</button>
</div></div>
<script>
const questions = [
"Have you ever opened the fridge and forgotten what you wanted?",
"Do you think Mondays are unnecessarily long?",
"Have you ever laughed at your own joke?",
"Do you believe naps should be a legal right?",
"Have you ever pretended to understand something when you didn't?",
"Do you think this website is a little pointless?"
];
const messages = [
"Response recorded. Nobody is impressed.","Interesting. Moving on.",
"Your participation is appreciated. Unfortunately.",
"This data will probably never be used.","Noted. Very scientific.",
"Thank you. We are almost done."
];
let current = 0, answers = [], popupChoice = null, submissionStarted = false, answerLocked = false;

function show(id) {
    document.querySelectorAll("section").forEach(s => s.classList.add("hidden"));
    document.getElementById(id).classList.remove("hidden");
}
function startSurvey() {
    current = 0; answers = []; answerLocked = false;
    show("survey"); displayQuestion();
}
function displayQuestion() {
    document.getElementById("question").innerText = questions[current];
    document.getElementById("counter").innerText = String(current + 1).padStart(2,"0") + " / 06";
    document.getElementById("category").innerText = "SECTION " + String(current + 1).padStart(2,"0");
    document.getElementById("fill").style.width = (current / questions.length * 100) + "%";
    document.getElementById("message").innerText = "";
    answerLocked = false;
}
function answer(value) {
    if (answerLocked) return;
    answerLocked = true;
    answers.push({question:questions[current], answer:value});
    document.getElementById("message").innerText = messages[current];
    current++;
    setTimeout(() => {
        if (current < questions.length) displayQuestion();
        else {
            document.getElementById("fill").style.width = "100%";
            show("intermission");
        }
    },650);
}
function reveal() {
    document.body.classList.add("romantic");
    show("proposal"); startHearts();
    window.scrollTo({top:0,behavior:"smooth"});
}
function startHearts() {
    for (let i=0;i<14;i++) {
        const heart=document.createElement("div");
        heart.className="floating"; heart.innerText=["♡","♥","✦","💕"][i%4];
        heart.style.left=Math.random()*100+"%";
        heart.style.animationDelay=Math.random()*5+"s";
        heart.style.fontSize=(13+Math.random()*15)+"px";
        document.body.appendChild(heart);
    }
}
function showPopup(choice) {
    popupChoice=choice;
    if (choice==="TIME") {
        document.getElementById("popupTitle").innerText="Of course. Take your time. 💗";
        document.getElementById("popupText").innerText="There's no pressure and no deadline for your answer. I just wanted you to know how I feel.";
    } else {
        document.getElementById("popupTitle").innerText="Thank you for being honest. 💗";
        document.getElementById("popupText").innerText="I was hoping for a yes, but your honest answer matters more. I respect how you feel.";
    }
    document.getElementById("popupOverlay").classList.remove("hidden");
}
function closePopup() {
    document.getElementById("popupOverlay").classList.add("hidden");
    const choice=popupChoice; popupChoice=null;
    if (choice) finish(choice);
}
async function finish(choice) {
    if (submissionStarted) return;
    submissionStarted=true;

    // Trigger audio directly from the YES click, before any network request.
    if (choice==="YES") {
        const song=document.getElementById("song");
        song.currentTime=0;
        const playAttempt=song.play();
        if (playAttempt && typeof playAttempt.catch==="function") {
            playAttempt.catch(error => {
                console.error("Audio playback failed:",error);
                alert("The song could not play. Check that static/song.mp3 exists and is a valid MP3.");
            });
        }
    }

    try {
        await fetch("/submit", {
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({answers:answers,final_choice:choice})
        });
    } catch(error) {
        console.error("Could not save response:",error);
    }

    if (choice==="YES") {
        show("yesResult"); startHearts();
    } else {
        show("otherResult");
        document.getElementById("otherTitle").innerText =
            choice==="TIME" ? "Take all the time you need. 💗" : "Thank you for being honest.";
        document.getElementById("otherText").innerText =
            choice==="TIME"
            ? "There's no deadline for this answer. I just wanted you to know how I feel."
            : "I respect your answer. No awkwardness or pressure from me.";
    }
    window.scrollTo({top:0,behavior:"smooth"});
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}
    record = {
        "date": datetime.now().isoformat(),
        "answers": data.get("answers", []),
        "final_choice": data.get("final_choice", "")
    }
    with open("responses.jsonl", "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True)