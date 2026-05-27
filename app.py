from flask import Flask

app = Flask(__name__)

@app.route('/')
def birthday_page():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Birthday Surprise</title>

<style>

body{
    margin:0;
    overflow:hidden;
    height:100vh;

    display:flex;
    justify-content:center;
    align-items:center;

    background:
    linear-gradient(
    -45deg,
    #ff0080,
    #7928ca,
    #00c6ff,
    #ff4d4d
    );

    background-size:400% 400%;

    animation:bgmove 12s ease infinite;

    font-family:Arial,sans-serif;
}

@keyframes bgmove{

    0%{
        background-position:0% 50%;
    }

    50%{
        background-position:100% 50%;
    }

    100%{
        background-position:0% 50%;
    }
}

.container{

    position:relative;

    width:90%;
    max-width:900px;

    padding:60px;

    border-radius:40px;

    background:
    rgba(255,255,255,0.12);

    backdrop-filter:blur(20px);

    border:
    2px solid rgba(255,255,255,0.3);

    box-shadow:
    0 0 30px rgba(255,255,255,0.2),
    0 0 80px rgba(255,0,150,0.5);

    text-align:center;

    overflow:hidden;
}

.container::before{

    content:'';

    position:absolute;

    width:300px;
    height:300px;

    background:
    radial-gradient(circle,
    rgba(255,255,255,0.5),
    transparent);

    top:-100px;
    left:-100px;

    animation:moveLight 8s linear infinite;
}

@keyframes moveLight{

    0%{
        transform:translate(0,0);
    }

    50%{
        transform:translate(200px,150px);
    }

    100%{
        transform:translate(0,0);
    }
}

h1{

    font-size:80px;

    color:white;

    text-shadow:
    0 0 10px white,
    0 0 30px #ff4da6,
    0 0 60px #ff4da6;

    margin-bottom:20px;

    animation:glowText 2s infinite alternate;
}

@keyframes glowText{

    from{
        text-shadow:
        0 0 10px white,
        0 0 30px #ff4da6;
    }

    to{
        text-shadow:
        0 0 20px white,
        0 0 60px #00c6ff;
    }
}

p{

    color:white;

    font-size:24px;

    line-height:1.7;

    margin-bottom:40px;
}

button{

    padding:18px 50px;

    border:none;

    border-radius:60px;

    font-size:24px;

    font-weight:bold;

    color:white;

    cursor:pointer;

    background:
    linear-gradient(
    45deg,
    #ff0080,
    #7928ca,
    #00c6ff
    );

    background-size:300% 300%;

    animation:buttonMove 5s ease infinite;

    box-shadow:
    0 0 20px rgba(255,255,255,0.4),
    0 0 50px #ff4da6;

    transition:0.4s;
}

button:hover{

    transform:scale(1.1);

    box-shadow:
    0 0 30px white,
    0 0 70px #00c6ff;
}

@keyframes buttonMove{

    0%{
        background-position:0% 50%;
    }

    50%{
        background-position:100% 50%;
    }

    100%{
        background-position:0% 50%;
    }
}

#surprise{
    display:none;
    position:fixed;
    width:100%;
    height:100vh;
    top:0;
    left:0;
    overflow:hidden;
}

.message{

    position:absolute;

    top:30px;
    width:100%;

    text-align:center;

    font-size:60px;

    font-weight:bold;

    color:white;

    z-index:100;

    text-shadow:
    0 0 20px #ff4da6,
    0 0 40px white;
}

.slider{

    position:absolute;

    width:100%;
    height:100vh;

    overflow:hidden;
}

.slider img{

    position:absolute;

    width:320px;
    height:420px;

    object-fit:cover;

    border-radius:25px;

    border:5px solid rgba(255,255,255,0.8);

    box-shadow:
    0 0 20px rgba(255,255,255,0.5),
    0 0 40px #ff4da6,
    0 0 80px #00c6ff;

    opacity:0;

    padding:6px;

    background:white;

    animation:randomShow 30s infinite;
}

.slider img:nth-child(1){

    top:10%;
    left:10%;

    transform:rotate(-8deg);

    animation-delay:0s;
}

.slider img:nth-child(2){

    top:15%;
    right:10%;

    transform:rotate(8deg);

    animation-delay:5s;
}

.slider img:nth-child(3){

    bottom:10%;
    left:15%;

    transform:rotate(-12deg);

    animation-delay:10s;
}

.slider img:nth-child(4){

    bottom:10%;
    right:12%;

    transform:rotate(10deg);

    animation-delay:15s;
}

.slider img:nth-child(5){

    top:25%;
    left:38%;

    transform:rotate(-5deg);

    animation-delay:20s;
}

.slider img:nth-child(6){

    top:35%;
    right:35%;

    transform:rotate(6deg);

    animation-delay:25s;
}

@keyframes floatphoto{

    0%{
        opacity:0;
        transform:translate(-50%,-50%) scale(0.8);
    }

    10%{
        opacity:1;
        transform:translate(-50%,-50%) scale(1);
    }

    20%{
        opacity:1;
        transform:translate(-50%,-50%) scale(1.05);
    }

    30%{
        opacity:0;
        transform:translate(-50%,-50%) scale(1.1);
    }

    100%{
        opacity:0;
    }
}

@keyframes floatPhoto{

    0%{
        margin-top:0;
    }

    50%{
        margin-top:-15px;
    }

    100%{
        margin-top:0;
    }
}

.hearts{

    position:fixed;

    top:100vh;

    animation:heartMove 5s linear forwards;

    z-index:999;

    pointer-events:none;
}

@keyframes heartMove{

    0%{
        transform:translateY(0) rotate(0deg);
        opacity:1;
    }

    100%{
        transform:translateY(-120vh) rotate(360deg);
        opacity:0;
    }
}

.clouds{

    position:fixed;

    width:100%;
    height:100vh;

    overflow:hidden;

    z-index:-1;
}

.cloud{

    position:absolute;

    background:rgba(255,255,255,0.25);

    border-radius:100px;

    filter:blur(10px);

    animation:moveClouds linear infinite;
}

.cloud::before,
.cloud::after{

    content:'';

    position:absolute;

    background:rgba(255,255,255,0.25);

    border-radius:50%;
}

.cloud::before{

    width:80px;
    height:80px;

    top:-40px;
    left:20px;
}

.cloud::after{

    width:100px;
    height:100px;

    top:-50px;
    right:20px;
}

.x1{

    width:220px;
    height:70px;

    top:10%;

    animation-duration:35s;
}

.x2{

    width:280px;
    height:80px;

    top:30%;

    animation-duration:50s;
}

.x3{

    width:200px;
    height:60px;

    top:55%;

    animation-duration:40s;
}

.x4{

    width:260px;
    height:75px;

    top:75%;

    animation-duration:60s;
}

@keyframes moveClouds{

    from{
        left:-30%;
    }

    to{
        left:130%;
    }
}

.particles{

    position:fixed;

    width:100%;
    height:100vh;

    background-image:
    radial-gradient(white 1px, transparent 1px);

    background-size:50px 50px;

    opacity:0.25;

    animation:particleMove 25s linear infinite;

    z-index:-2;
}

@keyframes particleMove{

    from{
        transform:translateY(0);
    }

    to{
        transform:translateY(-200px);
    }
}

body::after{

    content:'';

    position:fixed;

    width:600px;
    height:600px;

    background:
    radial-gradient(circle,
    rgba(255,255,255,0.25),
    transparent 70%);

    top:-200px;
    right:-200px;

    animation:lightMove 8s ease-in-out infinite alternate;

    z-index:-1;
}

@keyframes lightMove{

    from{
        transform:translate(0,0);
    }

    to{
        transform:translate(-100px,100px);
    }
}

.stars{

    position:fixed;

    width:100%;
    height:100vh;

    background-image:
    radial-gradient(white 1px, transparent 1px);

    background-size:80px 80px;

    opacity:0.6;

    animation:twinkle 4s infinite alternate;

    z-index:-3;
}

@keyframes twinkle{

    from{
        opacity:0.3;
    }

    to{
        opacity:0.8;
    }
}

.balloons{

    position:fixed;

    width:100%;
    height:100vh;

    overflow:hidden;

    z-index:-1;
}

.balloon{

    position:absolute;

    width:80px;
    height:100px;

    border-radius:50%;

    animation:floatBalloon linear infinite;

    opacity:0.7;
}

.balloon::after{

    content:'';

    position:absolute;

    width:2px;
    height:100px;

    background:white;

    left:50%;
    top:100px;
}

.b1{
    background:#ff4da6;
    left:10%;
    animation-duration:15s;
}

.b2{
    background:#00c6ff;
    left:35%;
    animation-duration:18s;
}

.b3{
    background:#ffd700;
    left:65%;
    animation-duration:20s;
}

.b4{
    background:#7cff6b;
    left:85%;
    animation-duration:17s;
}

@keyframes floatBalloon{

    from{
        bottom:-150px;
    }

    to{
        bottom:120%;
    }
}

body::before{

    content:'';

    position:fixed;

    width:100%;
    height:100vh;

    background:
    radial-gradient(circle at top left,
    rgba(255,255,255,0.2),
    transparent 40%),

    radial-gradient(circle at bottom right,
    rgba(255,0,150,0.2),
    transparent 40%);

    backdrop-filter:blur(8px);

    z-index:-2;
}

@keyframes randomShow{

    0%{
        opacity:0;
        transform:scale(0.5) rotate(0deg);
    }

    10%{
        opacity:1;
        transform:scale(1) rotate(var(--rotate));
    }

    20%{
        opacity:1;
        transform:scale(1.05) rotate(var(--rotate));
    }

    30%{
        opacity:0;
        transform:scale(1.2) rotate(var(--rotate));
    }

    100%{
        opacity:0;
    }
}

#fireworks{
    position:fixed;
    top:0;
    left:0;
    width:100%;
    height:100vh;
    pointer-events:none;
    z-index:999;
}

.spark{

    position:fixed;

    width:8px;
    height:8px;

    border-radius:50%;

    background:white;

    box-shadow:
    0 0 10px white,
    0 0 20px #ff4da6,
    0 0 40px #00c6ff;

    z-index:999;
}

</style>
</head>

<body>

<div class="clouds">

    <div class="cloud x1"></div>
    <div class="cloud x2"></div>
    <div class="cloud x3"></div>
    <div class="cloud x4"></div>

</div>

<div class="stars"></div>

<div class="balloons">

    <div class="balloon b1"></div>
    <div class="balloon b2"></div>
    <div class="balloon b3"></div>
    <div class="balloon b4"></div>

</div>

<div class="particles"></div>

<canvas id="fireworks"></canvas>

<div class="container" id="home">
    <h1>🎂 Happy Birthday My Love 🎉</h1>

    <p>
        Every moment with you is beautiful 💖<br>
        Today is your special day ✨
    </p>

    <button onclick="startSurprise()">
        Open Surprise 🎁
    </button>
</div>

<div id="surprise">

    <div class="message">
        Happy Birthday My Lovely Angle 💖
    </div>

    <div class="slider">
        <img src="/static/pic1.jpeg"/>

        <img src="/static/pic2.jpeg"/>

        <img src="/static/pic3.jpeg"/>

        <img src="/static/pic4.jpeg"/>

        <img src="/static/pic5.jpeg"/>

        <img src="/static/pic6.jpeg"/>
    </div>

    <audio id="music1">
        <source src="/static/Dheema.mp3" type="audio/mp3">
    </audio>

    <audio id="music2">
        <source src="/static/Naaloney.mp3" type="audio/mp3">
    </audio>

    <audio id="music3">
        <source src="/static/Athiloka.mp3" type="audio/mp3">
    </audio>

    </div>

<script>

async function startSurprise(){

    document.getElementById('home').style.display='none';

    document.getElementById('surprise').style.display='block';

    createHearts();

    createFirework();

    const songs = [

        document.getElementById('music1'),

        document.getElementById('music2'),

        document.getElementById('music3')

    ];

    let currentSong = 0;

    async function playSong(index){

        songs[index].currentTime = 0;

        try{

            await songs[index].play();

        }catch(error){

            console.log(error);
        }

        songs[index].onended = () => {

            songs[index].pause();

            currentSong++;

            if(currentSong >= songs.length){

                currentSong = 0;
            }

            playSong(currentSong);
        };
    }

    playSong(currentSong);
}

function createHearts(){
    setInterval(() => {
        let heart = document.createElement('div');
        heart.classList.add('hearts');
        heart.innerHTML = '💖';
        heart.style.left = Math.random()*100 + 'vw';
        heart.style.fontSize = Math.random()*30 + 20 + 'px';

        document.body.appendChild(heart);

        setTimeout(() => {
            heart.remove();
        },5000)

    },300)
}

const canvas = document.getElementById("fireworks");

const ctx = canvas.getContext("2d");

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

function createFirework(){

    for(let i=0;i<80;i++){

        let x = window.innerWidth/2;
        let y = window.innerHeight/2;

        let particle = document.createElement("div");

        particle.classList.add("spark");

        document.body.appendChild(particle);

        let angle = Math.random()*360;
        let distance = Math.random()*300;

        particle.style.left = x + "px";
        particle.style.top = y + "px";

        particle.animate([

            {
                transform:"translate(0,0)",
                opacity:1
            },

            {
                transform:`translate(
                ${Math.cos(angle)*distance}px,
                ${Math.sin(angle)*distance}px
                )`,
                opacity:0
            }

        ],{
            duration:2000
        });

        setTimeout(()=>{
            particle.remove();
        },2000);
    }
}

</script>

</body>
</html>
'''


if __name__ == '__main__':
    app.run(app.run(host="0.0.0.0", port=5000))
